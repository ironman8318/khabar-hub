"""Collects investment news from RSS feeds, throws out stock tips, sorts the rest by what people own.

Run:  python collect.py
Feeds are in feeds.json. The words that decide each section are in OWN below. Writes site/data/news.json.
"""
import calendar
import hashlib
import html
import json
import os
import re
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

import feedparser

ROOT = Path(__file__).parent
OUT = ROOT / "site" / "data" / "news.json"
KEEP_DAYS = 7
PER_SECTION = 9
SNIPPET_CHARS = 180
IST = 19800  # India time, seconds ahead of UTC
USER_AGENT = "KhabarHubBot/1.0 (RSS news reader)"


def rx(pattern):
    body = "|".join(p.strip() for p in re.sub(r"\s*\n\s*", "", pattern.strip()).split("|"))
    return re.compile(rf"(?<!\w)(?:{body})(?!\w)", re.I)


# What people own. The headline must name it. The first match wins, so the narrow ones come first.
OWN = [
    ("crypto", rx(r"crypto\w*|bitcoin|btc|ethereum|ether|stablecoins?|virtual digital assets?|vdas?|binance|coinbase|blockchain")),
    ("ipo", rx(r"ipos?|fpos?|anchor (?:book|investors?)|drhp|public (?:issue|offer)|listing (?:gains?|date|day)|share allotment|allotment (?:status|date)")),
    ("gold", rx(r"gold|silver|sgbs?|sovereign gold bonds?|bullion|jewell?ery")),
    ("retire", rx(r"ppf|epf|epfo|eps|nps|pfrda|provident fund|pension(?:s|ers?)?|retire(?:e|es|ment|d)?|gratuity|annuit(?:y|ies)|atal pension")),
    ("mf", rx(r"mutual funds?|mfs?|sips?|swps?|stps?|nfos?|amcs?|fund houses?|etfs?|index funds?|elss|sifs?|amfi|expense ratios?|(?:flexi|small|mid|large|multi)[- ]?caps? (?:mfs?|funds?)|(?:debt|equity|hybrid|liquid) funds?|specialised investment funds?")),
    ("bonds", rx(r"bonds?|g-?secs?|debentures?|ncds?|treasury bills?|t-bills?|(?:bond|10-year) yields?|rbi retail direct")),
    ("fd", rx(r"fds?|fixed deposits?|(?:term|bank|recurring) deposits?|deposit (?:rates?|insurance)|deposits|small savings|post office|scss|nsc|kvp|ssy|sukanya samriddhi|savings (?:accounts?|schemes?)|repo rate|rate (?:cut|hike)s?")),
    ("stocks", rx(r"sensex|nifty(?: \d+)?|stock markets?|share markets?|markets? (?:close|open|crash|rally|holiday)s?|d-street|dalal street|fiis?|fpis?|diis?|demat|brokers?|f&o|futures and options|t\+[01]|stt|securities transaction tax|equit(?:y|ies)|bse|nse|sebi|circuit limits?|dividend tax|buybacks? tax|retail investors?")),
]
IDS = [k for k, _ in OWN]
# Tips and predictions. These are counted and thrown away.
TIPS = rx(r"""
    stocks? (?:to|for) \w+|stocks? picks?|top picks?|(?:shares?|stocks?) to (?:buy|sell|watch|hold|avoid)|(?:buy|sell|hold|accumulate)(?:['’"]| rating| call| or | on | this | these )|
    buy,? sell|target prices?|price targets?|targets?, stop-?loss|stop-?loss|(?:check|technical|price) targets?|upsides?|multi-?baggers?|brokerages?|day trading|intraday|trading (?:guide|ideas?|strategy|setup)|
    predictions?|technical (?:view|picks?|analysis|charts?)|supports? (?:at|ahead|levels?)|resistances?|key levels?|breakout|bullish|bearish|bulls?|bears?|
    top gainers?|gainers and losers|hot stocks|stocks in (?:news|focus)|buzzing stocks|should you (?:buy|sell|hold|subscribe|invest|apply|book)|
    (?:to )?subscribe or (?:not|avoid|skip)|gmp|grey market|santa rally|probability|(?:\d+)x returns?|outlook today|futures:|call options?|put options?|option chain|
    experts? (?:recommend|suggest|picks?|see)|analysts? (?:recommend|see|raise|cut)|best (?:\w+ ){0,3}stocks?|which (?:\w+ ){0,3}stocks?|money-?making|portfolio picks?|(?:do you )?own any|broker['’]s call|vwap|rsi|\d+-dma|
    have you invested|in your portfolio|are any in|top \d+ (?:\w+[- ]){0,4}(?:funds?|mfs|sifs?|stocks?|performers?|shares?|holdings)|
    (?:these|among) (?:top )?\d+ (?:\w+[- ]){0,5}(?:funds?|mfs|sifs?|stocks?|categories)|\d+ (?:\w+[- ]){0,4}(?:stocks?|funds?|mfs) (?:that|with|mutual funds)|
    bought and sold|outperform\w*|bottom-performing|top returns|top-performing|biggest winner|how do portfolios compare|should you bet|windfall|\d[\d,.]*% returns?""")
# Not tips, but not worth a reader's time: live blogs, city price lists, one company's shares.
NOISE = rx(r"""
    live(?: updates?)?|today['’]?s gold rate|prices? today|retail rates|gold (?:and silver )?(?:rate|price)s? today|gold prices? (?:down|up) in|check (?:rates?|prices?) in|horoscope|quiz|web stories|photos?|
    share price (?:history|crashes?|jumps?|falls?|rises?)|q[1-4] results?|(?:block|bulk) deals?|opening bell|closing bell|early trade|ahead of market|podcast|
    paise|rupee|highlights|price in|8th pay|fitment|annual increment|social security|pensioners?|kerala pension|pension payments?|wants to retire|korean?|jitters|morning brief|
    (?:shares?|stock) (?:jumps?|falls?|slides?|slips?|tumbles?|plunges?|recovers?|surges?|skyrockets?|crashes?|rebounds?)|bank stock|bribery|crude|oil prices?|natural gas|mcx|alumini?um|copper""")
PAID = re.compile(r"brought to you by|sponsored|partner content|advertorial|brand ?(?:connect|post|studio)|impact feature|why flexibility matters", re.I)
RULE = rx(r"""
    rules?|norms?|regulations?|regulatory|guidelines|circular|(?<!pre-)tax(?:es|ed|ation|able)?|tds|ltcg|stcg|stt|itr|pan|deadlines?|last date|mandatory|kyc|
    nomin(?:ee|ees|ation)|budget|bans?|banned|notif(?:y|ies|ied)|from (?:january|april) 1|compliance|frauds?|scams?|ponzi|cautions?|warns?""")
LEARN = rx(r"""
    how|what|why|which|when|where|who|should|can|vs|versus|explained|things|guide|steps?|need to know|you|your|mistakes?|calculat\w+|compared?|comparison|eligibility|key changes|outlook""")
# Headlines that say opposite things are never the same story.
UP, DOWN = rx(r"ris(?:e|es)|rose|jumps?|surges?|gains?|up|higher|rally|rallies|recovers?"), rx(r"falls?|fell|slips?|slides?|sinks?|drops?|down|lower|crash(?:es)?|tumbles?|plunges?")
STOP = set("""a an the of to in on for and or with by at from is are be its it as how why what new says after over into can now has have will this
    that their your you we our more than but not up out about india indian check here know key top rs lakh crore 2026 2027""".split())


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


def judge(title, hint=None):
    """('tip' | 'noise' | 'skip' | section, kind). Only the headline is judged: snippets mislead."""
    if TIPS.search(title):
        return "tip", None
    if NOISE.search(title):
        return "noise", None
    own = next((k for k, r in OWN if r.search(title)), hint)
    if not own:
        return "skip", None
    kind = "rule" if RULE.search(title) else "learn" if LEARN.search(title) else "move"
    return own, kind


def words(title):
    out = set()
    for w in re.findall(r"[\d.,]*\d|\w+", re.sub(r"['’]s\b", "", title.lower())):
        if w not in STOP and len(w) > 1:
            out.add(re.sub(r"(ing|ed|es|s)$", "", w) if len(w) > 4 else w)
    return out


def same_event(a, b):
    if a["source"] == b["source"] or a["own"] != b["own"] or abs(a["time"] - b["time"]) > 2 * 86400:
        return False
    x, y = words(a["title"]), words(b["title"])
    nums = lambda t: set(re.findall(r"\d[\d,.]*\d|\d", t))
    if nums(a["title"]) and nums(b["title"]) and not nums(a["title"]) & nums(b["title"]):
        return False
    ta, tb = a["title"], b["title"]
    if UP.search(ta) and DOWN.search(tb) and not DOWN.search(ta) or DOWN.search(ta) and UP.search(tb) and not DOWN.search(tb):
        return False
    return len(x & y) >= 4 and len(x & y) / min(len(x), len(y)) >= 0.6


def group(articles):
    """Joins reports of one event from different publishers. The earliest leads."""
    stories = []
    for a in sorted(articles, key=lambda a: (a["time"], a["url"])):
        home = next((s for s in stories if a["source"] not in {s["source"], *(x["source"] for x in s["also"])} and same_event(s, a)), None)
        if home:
            home["also"].append({k: a[k] for k in ("source", "url", "title", "time")})
        else:
            stories.append({**a, "also": []})
    return stories


def rank(s, now):
    return 3 * len(s["also"]) + {"rule": 3, "move": 1, "learn": 0}[s["kind"]] - (now - s["time"]) / 43200


def pick(stories, now):
    """The best few per section: one market move a day (three for IPOs) and at most 4 from one publisher."""
    out = []
    for own in IDS:
        used, days, chosen = {}, {}, []
        for s in sorted((s for s in stories if s["own"] == own), key=lambda s: -rank(s, now)):
            day = (s["time"] + IST) // 86400
            if s["kind"] == "move" and days.get(day, 0) >= (3 if own == "ipo" else 1):
                continue
            if used.get(s["source"], 0) < 4 and len(chosen) < PER_SECTION:
                days[day] = days.get(day, 0) + (s["kind"] == "move")
                used[s["source"]] = used.get(s["source"], 0) + 1
                chosen.append(s)
        out += chosen
    return out


def parse(feed, raw, now):
    entries = feedparser.parse(raw).entries
    if not entries:
        raise ValueError("no stories in feed")
    good, tips = [], []
    for e in entries:
        try:
            title, url = clean_text(e.get("title")), clean_url(e.get("link"))
        except ValueError:
            continue
        stamp = e.get("published_parsed") or e.get("updated_parsed")
        if not title or not url or not stamp or PAID.search(title):
            continue
        when = min(calendar.timegm(stamp), now)
        if when < now - KEEP_DAYS * 86400:
            continue
        own, kind = judge(title, feed.get("hint"))
        if own == "tip":
            tips.append({"title": title, "url": url, "time": when})
        elif own in IDS:
            good.append({"id": hashlib.sha1(url.encode()).hexdigest()[:10], "title": title, "url": url, "source": feed["source"],
                         "time": when, "text": snippet(e.get("summary")), "own": own, "kind": kind})
    good.sort(key=lambda a: -a["time"])
    return good[: feed.get("max", 80)], tips


def download(url):
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/rss+xml, application/xml, */*"})
    with urllib.request.urlopen(req, timeout=20) as res:
        return res.read(12_000_000)


def collect(feeds, old=None, now=None, get=download):
    now, old = now or int(time.time()), old or {}

    def one(feed):
        try:
            return *parse(feed, get(feed["url"]), now), None
        except Exception as err:  # one broken feed must never stop the others
            return [], [], f"{type(err).__name__}: {err}"[:120]

    with ThreadPoolExecutor(6) as pool:
        results = list(pool.map(one, feeds))
    arts = {}
    for s in old.get("stories", []):  # keep yesterday's stories that have dropped out of the feeds, judged afresh
        for a in [s, *s.get("also", [])]:
            own, kind = judge(a["title"], s["own"])
            if own in IDS and now - a["time"] < KEEP_DAYS * 86400:
                arts[a["url"]] = {"id": hashlib.sha1(a["url"].encode()).hexdigest()[:10], "text": s["text"] if a is s else "", **{k: a[k] for k in ("title", "url", "source", "time")}, "own": own, "kind": kind}
    for good, _, _ in results:
        arts |= {a["url"]: a for a in good}
    tips = {t["url"] for _, ts, _ in results for t in ts if now - t["time"] < 86400}
    status = [{"source": f["source"], "url": f["url"], "ok": r[2] is None, "error": r[2]} for f, r in zip(feeds, results)]
    return {"updated": now, "tips": len(tips), "feeds": status, "stories": pick(group(arts.values()), now)}


def main():
    feeds = json.loads((ROOT / "feeds.json").read_text(encoding="utf-8"))
    old = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}
    data = collect(feeds, old)
    bad = [f for f in data["feeds"] if not f["ok"]]
    for f in data["feeds"]:
        print("ok    " if f["ok"] else "FAILED", f["source"], f["url"], f["error"] or "")
    if "GITHUB_OUTPUT" in os.environ:
        with open(os.environ["GITHUB_OUTPUT"], "a") as out:
            out.write(f"many_down={'yes' if len(bad) > len(feeds) / 3 else 'no'}\n")
    if len(bad) == len(feeds):
        sys.exit("Every feed failed, so the existing news was left as it is.")
    stories = data.pop("stories")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, ensure_ascii=False)[:-1] + ',\n"stories": [\n' + ",\n".join(json.dumps(s, ensure_ascii=False) for s in stories) + "\n]}\n", encoding="utf-8")
    print(f"{len(stories)} stories, {data['tips']} tips thrown out")


if __name__ == "__main__":
    main()
