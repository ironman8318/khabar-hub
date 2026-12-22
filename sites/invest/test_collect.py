import time
import unittest

import collect as c

NOW = 1797900000
RSS = """<rss version="2.0"><channel><title>x</title>{}</channel></rss>"""
ITEM = "<item><title>{}</title><link>{}</link><pubDate>{}</pubDate><description>{}</description></item>"


def feed(*items):
    stamp = lambda age: time.strftime("%a, %d %b %Y %H:%M:%S +0000", time.gmtime(NOW - age * 3600))
    return RSS.format("".join(ITEM.format(t, u, stamp(age), d) for t, u, age, d in items)).encode()


class Judge(unittest.TestCase):
    def test_tips_are_thrown_out(self):
        for title in ["Stocks to buy: Jefferies lists HDFC Bank, Groww among its 10 top stock picks for 2027",
                      "Gold, silver price prediction: Forecast 2027 by financial firm ING",
                      "Sagar Defence's Rs 3,410 cr IPO opens for subscription. Should you apply or skip?",
                      "Broker’s Call: Syrma SGS Technology (Buy)",
                      "Top 7 flexicap MFs deliver double-digit returns in 2026. Are any in your portfolio?",
                      "SBI and Quant Mutual Fund among 7 mutual funds to exit 16 smallcap stocks in November",
                      "Laurus Labs shares jump 5% as Jefferies upgrades pharma stock to Buy; check target price"]:
            self.assertEqual(c.judge(title)[0], "tip", title)

    def test_useful_news_is_kept_and_sorted(self):
        for title, own, kind in [
            ("PPF, Sukanya Samriddhi Account holders alert: Govt to share PAN and ITR details with DEA", "retire", "rule"),
            ("RBI updates government securities rules: What changes for retail investors and bond market participants?", "bonds", "rule"),
            ("Sebi rationalises remuneration disclosure norms for mutual funds' executives", "mf", "rule"),
            ("Gold hits near three-week low; US inflation data in focus", "gold", "move"),
            ("HDFC Bank FD Rate Hike: Senior citizens to earn up to 7.50%, see new rates", "fd", "move"),
            ("InvITs vs bonds: What investors need to know before investing", "bonds", "learn"),
            ("Sensex tumbles 673 points, Nifty snaps 4-day rally as Fed's hawkish stance weighs", "stocks", "move"),
            ("Retirement corpus calculator: Do you really need Rs 1 crore? 5 formulas to calculate your target", "retire", "learn")]:
            self.assertEqual(c.judge(title), (own, kind), title)

    def test_noise_is_dropped(self):
        for title in ["Sensex today | Stock Market Live: Sensex down by 500 points", "Today’s Gold Rate in India December 22: Gold prices down in Delhi",
                      "Chiranjeevi Says He Wants To Retire At 71", "HDFC Bank Q3 results date 2026"]:
            self.assertEqual(c.judge(title)[0], "noise", title)


class Collect(unittest.TestCase):
    def run_feeds(self, pages, old=None):
        feeds = [{"source": s, "url": f"https://{s}.test/rss"} for s in pages]
        def get(url):
            page = pages[url.split("/")[2].removesuffix(".test")]
            if page is None:
                raise OSError("down")
            return page
        return c.collect(feeds, old, NOW, get)

    def test_groups_reports_counts_tips_and_survives_a_broken_feed(self):
        data = self.run_feeds({
            "a": feed(("SEBI tightens expense ratio rules for mutual funds", "https://a.test/1", 2, "x"), ("Stocks to buy today: ABC", "https://a.test/2", 1, "")),
            "b": feed(("SEBI tightens mutual funds expense ratio rules", "https://b.test/1?utm_source=rss", 1, "y")), "z": None})
        self.assertEqual((len(data["stories"]), data["tips"]), (1, 1))
        self.assertEqual(data["stories"][0]["also"][0]["url"], "https://b.test/1")
        self.assertEqual([f["ok"] for f in data["feeds"]], [True, True, False])

    def test_one_market_move_a_day(self):
        data = self.run_feeds({s: feed((f"Gold {w} as dollar moves {s}", f"https://{s}.test/1", 1, "")) for s, w in [("a", "slips"), ("b", "eases"), ("d", "sinks")]})
        self.assertEqual(len(data["stories"]), 1)

    def test_old_stories_stay_a_week_and_unsafe_links_go(self):
        first = self.run_feeds({"a": feed(("New nomination rules for demat accounts", "https://a.test/1", 100, ""), ("New KYC rules for demat accounts now", "javascript:alert(1)", 1, ""))})
        self.assertEqual(len(first["stories"]), 1)
        again = self.run_feeds({"a": feed(("PPF rules explained", "https://a.test/9", 1, ""))}, first)
        self.assertEqual(len(again["stories"]), 2)
        self.assertEqual([s["url"] for s in c.collect([{"source": "a", "url": "https://a.test/rss"}], first, NOW + 4 * 86400, lambda u: feed(("PPF rules explained", "https://a.test/9", 1, "")))["stories"]], ["https://a.test/9"])

    def test_opposite_moves_are_not_joined(self):
        mk = lambda s, t: {"title": t, "source": s, "own": "gold", "time": NOW}
        self.assertFalse(c.same_event(mk("a", "Gold price rises on Fed rate decision Monday"), mk("b", "Gold price falls on Fed rate decision Monday")))


if __name__ == "__main__":
    unittest.main()
