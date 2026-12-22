import re
import time
import unittest

import collect as c

NOW = 1797900000
RSS = """<rss version="2.0"><channel><title>x</title>{}</channel></rss>"""
ITEM = "<item><title>{}</title><link>{}</link><pubDate>{}</pubDate><description>{}</description></item>"
W = {n: c.Words(n) for n in ("invest", "politics", "scams", "exams")}


def feed(*items):
    stamp = lambda age: time.strftime("%a, %d %b %Y %H:%M:%S +0000", time.gmtime(NOW - age * 3600))
    return RSS.format("".join(ITEM.format(t, u, stamp(age), d) for t, u, age, d in items)).encode()


class Sorting(unittest.TestCase):
    """Real headlines from December 2026."""

    def check(self, site, want, titles):
        for t in titles:
            got = W[site].judge(t)
            self.assertEqual(got[0] if isinstance(want, str) else got, want, t)

    def test_invest(self):
        self.check("invest", "bin", [
            "Stocks to buy: Jefferies lists HDFC Bank, Groww among its 10 top stock picks for 2027", "Gold, silver price prediction: Forecast 2027 by financial firm ING",
            "Sagar Defence's Rs 3,410 cr IPO opens for subscription. Should you apply or skip?", "Broker’s Call: Syrma SGS Technology (Buy)",
            "Top 7 flexicap MFs deliver double-digit returns in 2026. Are any in your portfolio?", "SBI and Quant Mutual Fund among 7 mutual funds to exit 16 smallcap stocks in November"])
        self.check("invest", "noise", ["Sensex today | Stock Market Live: Sensex down by 500 points", "Today’s Gold Rate in India December 22: Gold prices down in Delhi", "Chiranjeevi Says He Wants To Retire At 71"])
        self.check("invest", ("retire", "rule"), ["PPF, Sukanya Samriddhi Account holders alert: Govt to share PAN and ITR details with DEA"])
        self.check("invest", ("gold", "move"), ["Gold hits near three-week low; US inflation data in focus"])
        self.check("invest", ("bonds", "learn"), ["InvITs vs bonds: What investors need to know before investing"])

    def test_politics(self):
        self.check("politics", "bin", [
            "PM Modi slams Congress’ poverty alleviation record, says it only raised slogans", "SP lauds home guards for ensuring public safety, election duty",
            "Opposition slams Keralam government over Sabarimala crisis, demands urgent intervention", "Congress using provocative language to create atmosphere of anarchy: Sanjay Jha",
            "Entire Opposition will be wiped out in 2027 U.P. Assembly election, says Amit Shah"])
        self.check("politics", ("laws", "decided"), ["Punjab Assembly passes Bill with strict provisions against acts of sacrilege"])
        self.check("politics", ("courts", "decided"), ["Kerala HC dismisses plea to disqualify MLA Mani C. Kappan amid cheque-bounce case convictions"])
        self.check("politics", "elections", ["2027 Uttar Pradesh Assembly polls: BSP releases second list of 25 candidates"])
        self.check("politics", "noise", ["Two dead as minister's convoy meets with accident"])
        self.assertEqual(W["politics"].place("Punjab Assembly passes Bill with strict provisions"), "pb")

    def test_politics_treats_every_party_the_same(self):
        parties = ["BJP", "Congress", "AAP", "TMC", "DMK", "AIADMK", "TDP", "YSRCP", "BRS", "RJD", "Samajwadi Party", "BSP", "Shiv Sena", "NCP", "CPI(M)", "TVK"]
        for text in ["{} slams rival over price rise", "{} hails its leader for new scheme", "{} joins alliance ahead of vote", "{} names new state president", "{} accuses rival of vote fraud", "{} government approves new housing scheme"]:
            self.assertEqual(len({W["politics"].judge(text.format(p)) for p in parties}), 1, text)

    def test_scams(self):
        self.check("scams", "calls", ["Fake matrimonial call centre busted in Indore; Rs 40 lakh transactions traced", "Retired teacher loses ₹18 lakh in digital arrest scam"])
        self.check("scams", "upi", ["Five held for duping people using Aadhaar-linked mule account network"])
        self.check("scams", "noise", ["CBI Court Jails Two Postal Officials in ₹2.79 Crore Government Funds Fraud", "Tender scam: HC rejects bail plea of Rishu Shree"])
        self.check("scams", "skip", ["RBI launches new app for retail investors"])

    def test_exams(self):
        self.check("exams", ("upsc", "apply"), ["UPSC CDS, NDA I Exam 2027: Last date to apply today at upsc.gov.in, exam to be held in April"])
        self.check("exams", ("ssc", "card"), ["SSC JE city intimation slip 2026 OUT: How to check exam city and download details"])
        self.check("exams", ("rail", "result"), ["RRB JE Result 2026 for CBT 1 declared, direct link to check here"])
        self.check("exams", ("board", "dates"), ["Bihar Board 10th timetable 2027: BSEB matric exam datesheet released, check schedule here"])
        self.check("exams", "bin", ["Meet Vraj Shroff, who worked at Google and Facebook, joined Harvard and chose entrepreneurship"])
        for t in ["NDA faces tough seat-sharing negotiations in Uttar Pradesh as partners eye substantial share", "IIT Madras Researchers Develop Desalination System To Produce High-Purity Freshwater"]:
            self.assertNotIn(W["exams"].judge(t)[0], W["exams"].IDS, t)


class Collect(unittest.TestCase):
    def run_feeds(self, pages, site="invest", old=None, now=NOW, **extra):
        def get(url):
            page = pages[url.split("/")[2].removesuffix(".test")]
            if page is None:
                raise OSError("down")
            return page
        return c.collect([{"source": s, "url": f"https://{s}.test/rss", **extra} for s in pages], W[site], old, now, get)

    def test_groups_reports_counts_tips_and_survives_a_broken_feed(self):
        data = self.run_feeds({
            "a": feed(("SEBI tightens expense ratio rules for mutual funds", "https://a.test/1", 2, "x"), ("Stocks to buy today: ABC", "https://a.test/2", 1, "")),
            "b": feed(("SEBI tightens mutual funds expense ratio rules", "https://b.test/1?utm_source=rss", 1, "y")), "z": None})
        self.assertEqual((len(data["stories"]), data["binned"]), (1, 1))
        self.assertEqual(data["stories"][0]["also"][0]["url"], "https://b.test/1")
        self.assertEqual([f["ok"] for f in data["feeds"]], [True, True, False])

    def test_one_market_move_a_day(self):
        data = self.run_feeds({s: feed((f"Gold {w} as dollar moves {s}", f"https://{s}.test/1", 1, "")) for s, w in [("a", "slips"), ("b", "eases"), ("d", "sinks")]})
        self.assertEqual(len(data["stories"]), 1)

    def test_old_stories_stay_and_unsafe_links_go(self):
        first = self.run_feeds({"a": feed(("New nomination rules for demat accounts", "https://a.test/1", 100, ""), ("New KYC rules for demat accounts now", "javascript:alert(1)", 1, ""))})
        self.assertEqual(len(first["stories"]), 1)
        new = {"a": feed(("PPF rules explained", "https://a.test/9", 1, ""))}
        self.assertEqual(len(self.run_feeds(new, old=first)["stories"]), 2)
        self.assertEqual([s["url"] for s in self.run_feeds(new, old=first, now=NOW + 4 * 86400)["stories"]], ["https://a.test/9"])

    def test_a_state_keeps_stories_that_miss_the_main_sections(self):
        many = [(f"Bihar cabinet approves scheme number {n} for {w}", f"https://a.test/{n}", n, "") for n, w in enumerate("roads schools farms wells".split(), 1)]
        data = self.run_feeds({"a": feed(*many)}, site="politics")
        self.assertEqual(sum(s["top"] for s in data["stories"]), W["politics"].PER_SOURCE)
        self.assertEqual({s["place"] for s in data["stories"]}, {"br"})
        self.assertEqual(len(data["stories"]), 4)

    def test_opposite_news_is_not_joined(self):
        mk = lambda s, t: {"title": t, "source": s, "own": "gold", "time": NOW}
        self.assertFalse(c.same_event(mk("a", "Gold price rises on Fed rate decision Monday"), mk("b", "Gold price falls on Fed rate decision Monday")))
        self.assertFalse(c.same_event(mk("a", "Supreme Court allows state quota law plea today"), mk("b", "Supreme Court rejects state quota law plea today")))


class Pages(unittest.TestCase):
    def test_page_and_word_list_name_the_same_sections_and_kinds(self):
        for name, w in W.items():
            page = (c.SITES / name / "site/index.html").read_text(encoding="utf-8")
            block = page[page.index("sections:{"):]
            self.assertEqual(set(re.findall(r"^ ?(\w+):\['", block[:block.index("\nart:")], re.M)), set(w.IDS), name)
            kinds = re.search(r"kinds:\{(.*?)\},\n", page, re.S)[1]
            self.assertEqual(set(re.findall(r"(\w+):\[", kinds)), {k for k, _ in w.KINDS} | ({w.OTHER_KIND} - {None}), name)
            if w.PLACES:
                self.assertEqual(set(re.findall(r'\["(\w\w)", "', page)), {k for k, _ in w.PLACES}, name)


if __name__ == "__main__":
    unittest.main()
