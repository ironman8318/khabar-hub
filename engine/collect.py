"""Collects news for every site that has a feeds.json, using that site's words.py to sort it.

Run:  python engine/collect.py [site ...]
See engine/README.md for the settings.
"""
import calendar
import datetime
import hashlib
import html
import importlib.util
import json
import os
import re
import sys
import time
import traceback
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

import feedparser

SITES = Path(__file__).parent.parent / "sites"
SNIPPET_CHARS = 180
IST = 19800  # India time, seconds ahead of UTC
USER_AGENT = "KhabarHubBot/1.0 (RSS news reader)"
DEFAULTS = {"MUST": None, "BIN": None, "BIN_IF": None, "NOISE": None, "KINDS": [], "OTHER_KIND": "news", "WEIGHT": {}, "DAILY_CAP": {},
            "BIN_ANY": True, "PLACES": [], "MANY": False, "PER_PLACE": 6, "KEEP_DAYS": 7, "PER_SECTION": 9, "PER_SOURCE": 4, "FADE_HOURS": 12, "SAME": None, "LAST_DATE": False, "PER_NAME": None, "NOT_NAMES": None}


def rx(pattern):
    body = "|".join(p.strip() for p in re.sub(r"\s*\n\s*", "", pattern.strip()).split("|"))
    return re.compile(rf"(?<!\w)(?:{body})(?!\w)", re.I)


PAID = re.compile(r"brought to you by|sponsored|partner content|advertorial|brand ?(?:connect|post|studio)|impact feature|why flexibility matters", re.I)
# Headlines that say opposite things are never the same story.
UP, DOWN = rx(r"ris(?:e|es)|rose|jumps?|surges?|gains?|up|higher|rally|rallies|recovers?"), rx(r"falls?|fell|slips?|slides?|sinks?|drops?|down|lower|crash(?:es)?|tumbles?|plunges?")
YES, NO = rx(r"approves?|allows?|passes|passed|upholds?|accepts?|clears?|grants?"), rx(r"reject(?:s|ed|ing)?|refus(?:es|ed|ing)|strikes down|quashes|stays|den(?:y|ies)|withdraws?|blocks?")
STOP = set("""a an the of to in on for and or with by at from is are be its it as how why what new says after over into can now has have will this
    that their your you we our more than but not up out about india indian check here know key top rs lakh crore 2026 2027
    direct link latest released exam admit card result results schedule datesheet timetable board class
    fd fixed deposit interest rate rates much week""".split())  # the last two lines are in most exam and deposit headlines, so they prove nothing


class Words:
    """One site's word lists, compiled."""

    def __init__(self, name):
        spec = importlib.util.spec_from_file_location(f"words_{name}", SITES / name / "words.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        for key, value in DEFAULTS.items():
            setattr(self, key, getattr(module, key, value))
        self.SECTIONS = [(k, rx(p)) for k, p in module.SECTIONS]
        self.PLACES = [(k, rx(p)) for k, p in self.PLACES]
        self.KINDS = [(k, rx(p)) for k, p in self.KINDS]
        self.MUST, self.BIN, self.NOISE, self.SAME, self.NOT_NAMES = (rx(p) if p else None for p in (self.MUST, self.BIN, self.NOISE, self.SAME, self.NOT_NAMES))
        self.IDS = [k for k, _ in self.SECTIONS]

    def judge(self, title, hint=None):
        """('bin' | 'noise' | 'skip' | section, kind). Only the headline is judged: snippets mislead."""
        if self.MUST and not self.MUST.search(title):
            return "skip", None
        own = next((k for k, r in self.SECTIONS if r.search(title)), hint)
        if (own or self.BIN_ANY) and (self.BIN and self.BIN.search(title) or self.BIN_IF and self.BIN_IF(title, own)):
            return "bin", None
        if self.NOISE and self.NOISE.search(title):
            return "noise", None
        if not own:
            return "skip", None
        kind = next((k for k, r in self.KINDS if r.search(title)), self.OTHER_KIND)
        return (own, kind) if kind else ("skip", None)

    def place(self, title, hint=None):
        found = [k for k, r in self.PLACES if r.search(title)]
        return " ".join(found if self.MANY else found[:1]) or hint


def clean_text(raw):
    text = re.sub(r"<(script|style)\b.*?</\1>", " ", raw or "", flags=re.S | re.I)
    # Feeds often escape twice, so unescape before and after removing tags.
    text = html.unescape(re.sub(r"<[^>]+>", " ", html.unescape(text)))
    return re.sub(r"\s+", " ", re.sub(r"[<>]", " ", text)).strip()


def snippet(raw):
    text = clean_text(raw)
    return text if len(text) <= SNIPPET_CHARS else text[:SNIPPET_CHARS].rsplit(" ", 1)[0].rstrip(" ,.;:-") + "…"


def clean_url(url):
    parts = urlsplit((url or "").strip())
    if parts.scheme not in ("http", "https") or not parts.netloc:
        return None
    query = [(k, v) for k, v in parse_qsl(parts.query) if not re.match(r"utm_|fbclid|gclid|ref$|from$", k)]
    return urlunsplit((parts.scheme, parts.netloc.lower(), parts.path, urlencode(query), ""))


@lru_cache(20000)
def words(title):
    out = set()
    for w in re.findall(r"[\d.,]*\d|\w+", re.sub(r"['’]s\b", "", title.lower())):
        if w not in STOP and len(w) > 1:
            out.add(re.sub(r"(ing|ed|es|s)$", "", w) if len(w) > 4 else w)
    return frozenset(out)


def named(names, story):
    return {n.lower() for n in names.findall(story["title"])} if names else set()


def same_event(a, b, names=None):
    """How alike two headlines are, from 0 (different news) to 1. Two that share one of `names`, such as an exam, and a label need less in common."""
    if a["source"] == b["source"] or a["own"] != b["own"] or abs(a["time"] - b["time"]) > 2 * 86400:
        return 0
    ta, tb = a["title"], b["title"]
    x, y = words(ta), words(tb)
    both = len(x & y)
    na, nb = named(names, a), named(names, b)
    if na and nb and not na & nb:  # CUET PG and CUET UG
        return 0
    alike = a.get("kind") == b.get("kind") and both >= 3 and bool(na & nb)
    if not alike and (both < 4 or both / min(len(x), len(y)) < (0.6 if both == 4 else 0.5)):
        return 0
    nums = lambda t: set(re.findall(r"\d[\d,.]*\d|\d", t)) - {"2026", "2027"}  # a shared year proves nothing
    if nums(ta) and nums(tb) and not nums(ta) & nums(tb):
        return 0
    # "Passes a resolution rejecting X" and "rejects X" agree, so a headline with both sides clashes with neither.
    clash = any(p.search(ta) and q.search(tb) and not q.search(ta) and not p.search(tb) for p, q in ((UP, DOWN), (DOWN, UP), (YES, NO), (NO, YES)))
    return 0 if clash else both / min(len(x), len(y))


def group(articles, names=None):
    """Joins reports of one event from different publishers. The earliest leads. A publisher's own near copy within 12 hours is left out."""
    stories = []
    for a in sorted(articles, key=lambda a: (a["time"], a["url"])):
        repeats = lambda s: a["source"] in {s["source"], *(x["source"] for x in s["also"])} and 0 <= a["time"] - s["time"] < 12 * 3600 and same_event({**s, "source": ""}, a, names) >= 0.9
        if any(repeats(s) for s in stories):
            continue
        free = [s for s in stories if a["source"] not in {s["source"], *(x["source"] for x in s["also"])}]
        home = max(free, key=lambda s: same_event(s, a, names), default=None)
        if home and same_event(home, a, names):
            home["also"].append({k: a[k] for k in ("source", "url", "title", "time", "end") if k in a})
            home["place"] = home["place"] or a["place"]
        else:
            stories.append({**a, "also": []})
    return stories


MONTHS = "jan feb mar apr may jun jul aug sep oct nov dec".split()
MONTH = rf"({'|'.join(MONTHS)})[a-z]*\.?"
CLOSES = r"\b(?:till|until|(?<!declared )(?<!released )(?<!announced )(?<!expected )by|before|close[sd]? on|closes?|clos(?:e|ing) date(?: is)?|ends? on|deadline (?:of|is)|last date (?:is|(?:is )?extended to|to \w+(?: online)?(?: is)?))"
LAST = re.compile(rf"{CLOSES} (?:{MONTH} (\d{{1,2}})\b|(\d{{1,2}})(?:st|nd|rd|th)? {MONTH})(?:,? (20\d\d))?", re.I)
LAST_TODAY = re.compile(r"\blast (?:date|day)\b[^.:;]*\btoday\b|\b(?:closes?|ends?) today\b|\btoday is the last (?:date|day)\b", re.I)
FORMS = re.compile(r"\b(?:appl(?:y|ications?)|regist\w+|forms?|objections?|deadline|last date)\b", re.I)


def india_day(stamp):
    return datetime.datetime.fromtimestamp(stamp + IST, datetime.timezone.utc).date()


def last_date(title, text, when):
    """The last date to act that a report gives, as "2026-12-23", or None. Only a sentence about applying or objecting counts."""
    day = india_day(when)
    for sentence in [title, *re.split(r"(?<=[a-z\d]\.) ", text)]:
        if not FORMS.search(sentence):
            continue
        if LAST_TODAY.search(sentence):
            return day.isoformat()
        for m in LAST.finditer(sentence):
            month, number = MONTHS.index((m[1] or m[4]).lower()) + 1, int(m[2] or m[3])
            try:
                ends = [datetime.date(y, month, number) for y in ([int(m[5])] if m[5] else [day.year, day.year + 1])]
            except ValueError:  # 31 February
                continue
            end = next((d for d in ends if 0 <= (d - day).days < 120), None)  # a date already gone was the old one
            if end:
                return end.isoformat()
    return None


def people(stories, w):
    """{link: the names in its headline}, for a site with PER_NAME. A name is a word never seen without its capital letter."""
    if not w.PER_NAME:
        return {}
    usual = set(re.findall(r"(?<![\w-])[a-z][\w-]+", " ".join(f"{s['title']} {s['text']}" for s in stories)))
    names = lambda title: {n for n in re.findall(r"(?<!\w)[A-Z][a-z][\w-]{2,}", title) if n.lower() not in usual and not (w.NOT_NAMES and w.NOT_NAMES.fullmatch(n))}
    return {s["url"]: names(s["title"]) for s in stories}


def pick(stories, now, w):
    """The best few per section, then the best few per place. Publishers and repetitive kinds are capped."""
    soon = {india_day(now + d * 86400).isoformat() for d in (0, 1)}
    rank = lambda s: 6 * (s.get("end") in soon) + 3 * len(s["also"]) + w.WEIGHT.get(s["kind"], 0) - (now - s["time"]) / (w.FADE_HOURS * 3600)
    ordered, out, taken = sorted(stories, key=lambda s: -rank(s)), [], set()
    names = people(stories, w)
    for own in w.IDS:
        used, days, count, seen = {}, {}, 0, {}
        for s in (s for s in ordered if s["own"] == own):
            caps, day = w.DAILY_CAP.get(s["kind"]), (s["kind"], (s["time"] + IST) // 86400)
            if caps and days.get(day, 0) >= caps.get(own, caps["*"]):
                continue
            if any(seen.get(n, 0) >= w.PER_NAME for n in names.get(s["url"], ())):  # one player must not fill a section
                continue
            if used.get(s["source"], 0) < w.PER_SOURCE and count < w.PER_SECTION:
                used[s["source"]], days[day], count = used.get(s["source"], 0) + 1, days.get(day, 0) + 1, count + 1
                taken.add(s["url"])
                out.append({**s, "top": 1})
                for n in names.get(s["url"], ()):
                    seen[n] = seen.get(n, 0) + 1
    for place, _ in w.PLACES:
        local = [s for s in ordered if place in (s["place"] or "").split()][: w.PER_PLACE]
        out += [{**s, "top": 0} for s in local if s["url"] not in taken]
        taken.update(s["url"] for s in local)
    return out


def make(title, url, source, when, text, own, kind, place):
    return {"id": hashlib.sha1(url.encode()).hexdigest()[:10], "title": title, "url": url, "source": source,
            "time": when, "text": text, "own": own, "kind": kind, "place": place}


def parse(feed, raw, now, w):
    entries = feedparser.parse(raw).entries
    if not entries:
        raise ValueError("no stories in feed")
    good, binned = [], []
    for e in entries:
        try:
            title, url = clean_text(e.get("title")), clean_url(e.get("link"))
        except ValueError:
            continue
        stamp = e.get("published_parsed") or e.get("updated_parsed")
        if not title or not url or not stamp or PAID.search(title):
            continue
        when = min(calendar.timegm(stamp), now)
        if when < now - w.KEEP_DAYS * 86400:
            continue
        own, kind = w.judge(title, feed.get("hint"))
        if own == "bin":
            binned.append((url, when))
        elif own in w.IDS:
            good.append(make(title, url, feed["source"], when, snippet(e.get("summary")), own, kind, w.place(title, feed.get("place"))))
    good.sort(key=lambda a: -a["time"])
    return good[: feed.get("max", 80)], binned


@lru_cache(None)
def download(url):  # several sites share a feed, so each is fetched once
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/rss+xml, application/xml, */*"})
    with urllib.request.urlopen(req, timeout=20) as res:
        return res.read(12_000_000)


def collect(feeds, w, old=None, now=None, get=download):
    now, old = now or int(time.time()), old or {}

    def one(feed):
        try:
            return *parse(feed, get(feed["url"]), now, w), None
        except Exception as err:  # one broken feed must never stop the others
            return [], [], f"{type(err).__name__}: {err}"[:120]

    with ThreadPoolExecutor(6) as pool:
        results = list(pool.map(one, feeds))
    arts = {}
    # A saved section or place is trusted only if this publisher's feed sets it. Otherwise a corrected word list would never reach saved stories.
    hints, places = ({(f["source"], f.get(k)) for f in feeds} for k in ("hint", "place"))
    trust = lambda known, a, value: value if (a["source"], value) in known else None
    for s in old.get("stories", []):  # keep stories that have dropped out of the feeds, judged afresh
        for a in [s, *s.get("also", [])]:
            own, kind = w.judge(a["title"], trust(hints, a, s["own"]))
            if own in w.IDS and now - a["time"] < w.KEEP_DAYS * 86400:
                arts[a["url"]] = make(a["title"], a["url"], a["source"], a["time"], s["text"] if a is s else "", own, kind, w.place(a["title"], trust(places, a, s.get("place"))))
    for good, _, _ in results:
        for a in good:
            if a["url"] in arts:  # the same story in a national and a city feed
                a["place"] = a["place"] or arts[a["url"]]["place"]
            arts[a["url"]] = a
    binned = {url for _, b, _ in results for url, when in b if now - when < 86400}
    if w.LAST_DATE:
        for s in old.get("stories", []):  # a date from a summary that is no longer saved
            for a in [s, *s.get("also", [])]:
                if a.get("end") and a["url"] in arts:
                    arts[a["url"]]["end"] = a["end"]
        for a in arts.values():
            a["end"] = last_date(a["title"], a["text"], a["time"]) or a.get("end")
    stories = group(arts.values(), w.SAME)
    if w.LAST_DATE:
        today = india_day(now).isoformat()
        for s in stories:
            newest = max((a for a in [s, *s["also"]] if a["end"]), key=lambda a: a["time"], default=s)  # it knows about an extension
            if newest["end"] != s["end"] and s["end"]:  # the older headline may still say "last date today", so the newest one leads
                lead = {k: s[k] for k in ("source", "url", "title", "time", "end")}
                s["also"] = [lead if a is newest else a for a in s["also"]]
                s.update({k: arts[newest["url"]][k] for k in ("id", *lead, "text")})
            s["end"] = newest["end"]
        stories = [s for s in stories if s["kind"] != "apply" or not s["end"] or s["end"] >= today]  # too late to apply
        extended = lambda s, n: n["kind"] == s["kind"] == "apply" and s["end"] and n["end"] and n["end"] > s["end"] and n["time"] > s["time"] and named(w.SAME, s) & named(w.SAME, n)
        stories = [s for s in stories if not any(extended(s, n) for n in stories)]
    status = [{"source": f["source"], "url": f["url"], "ok": r[2] is None, "error": r[2]} for f, r in zip(feeds, results)]
    return {"updated": now, "binned": len(binned), "total": len(stories), "feeds": status, "stories": pick(stories, now, w)}


def run(name):
    folder = SITES / name
    out = folder / "site" / "data" / "news.json"
    feeds = json.loads((folder / "feeds.json").read_text(encoding="utf-8"))
    data = collect(feeds, Words(name), json.loads(out.read_text(encoding="utf-8")) if out.exists() else {})
    bad = [f for f in data["feeds"] if not f["ok"]]
    for f in bad:
        print("  FAILED", f["source"], f["url"], f["error"])
    if len(bad) == len(feeds):
        print(f"{name}: every feed failed, so the existing news was left as it is")
        return len(feeds), len(bad)
    stories = data.pop("stories")
    out.parent.mkdir(parents=True, exist_ok=True)
    # One story per line keeps the hourly commits small.
    out.write_text(json.dumps(data, ensure_ascii=False)[:-1] + ',\n"stories": [\n' + ",\n".join(json.dumps(s, ensure_ascii=False) for s in stories) + "\n]}\n", encoding="utf-8")
    print(f"{name}: {len(stories)} stories shown of {data['total']}, {data['binned']} binned, {len(feeds) - len(bad)} of {len(feeds)} feeds working")
    return len(feeds), len(bad)


def main(names):
    total = down = 0
    for name in names or sorted(p.parent.name for p in SITES.glob("*/feeds.json")):
        try:
            feeds, bad = run(name)
        except Exception:  # one site's mistake must not stop the others
            traceback.print_exc()
            feeds = bad = 1
        total, down = total + feeds, down + bad
    if "GITHUB_OUTPUT" in os.environ:
        with open(os.environ["GITHUB_OUTPUT"], "a") as f:
            f.write(f"many_down={'yes' if down > total / 3 else 'no'}\n")


if __name__ == "__main__":
    main(sys.argv[1:])
