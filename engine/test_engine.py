import re
import time
import unittest

import collect as c

NOW = 1797900000
RSS = """<rss version="2.0"><channel><title>x</title>{}</channel></rss>"""
ITEM = "<item><title>{}</title><link>{}</link><pubDate>{}</pubDate><description>{}</description></item>"
W = {n: c.Words(n) for n in ("invest", "market", "politics", "scams", "exams", "cricket", "health", "careers")}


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
        self.check("invest", "bin", ["Gold prices face fresh pressure as Fed rate hike bets rise: Should Indian investors buy, hold or wait?", "Budget 2027: If STT Is Cut, Watch These Broker, Exchange And AMC Stocks", "Nifty may rally to 29,500 by December 2027: Emkay"])
        self.check("invest", "skip", ["Income tax deadlines in January 2027: Key dates for TDS, TCS deposits and filings", "MUFG Sees US Two-Year Yield at 3.75% in 2027 on Fed Rate Cuts"])  # not about FDs
        self.check("invest", ("fd", "move"), ["PNB revises FD rates: New 680-day fixed deposit offers 7% interest, up to 7.5% for senior citizens"])
        self.check("invest", ("bonds", "move"), ["India bonds boxed in; oil spike adds to caution"])

        self.check("invest", "noise", ["The Latest Fixed Deposit Interest Rates: Oct 30, 2026"])  # published on 25 December

        # A wish for the Budget is not a rule.
        self.check("invest", ("mf", "move"), ["Budget 2027: Mutual Fund Investors' Wishlist, From Debt Fund Tax To ELSS"])
        self.check("invest", ("retire", "learn"), ["Budget 2027: What Parents Want On Sukanya Samriddhi, PPF And Small Savings"])
        self.check("invest", ("retire", "move"), ["ICAI seeks higher gratuity tax exemption in Budget 2027, says ₹20 lakh limit no longer reflects rising salaries and cost"])
        self.check("invest", ("retire", "rule"), ["EPFO Amnesty Scheme For PF Trusts 2026 Extended By Six Months, New Deadline Set For June 2027"])
        self.check("invest", "noise", ["Indian-Origin Woman Charged With Murder In US Family Shooting; Bond Set At $1 Million"])

    def test_market(self):
        self.check("market", "bin", ["PSU stock under ₹100 jumps 13%: SJVN share price surges on heavy volumes; Navratna stock falls 23% in 2026 | Buy?",
            "Small-cap stock jumps 15%; do you own this auto stock which was once owned by ace investor Dolly Khanna?", "Religare picks HAL among 10 names for its 2027 portfolio. Do you own any?"])
        self.check("market", ("today", "down"), ["Sensex 300 points down, Nifty in red despite positive global cues", "Stock markets pare early gains on elevated domestic inflation reading, weak global trends"])
        self.check("market", ("today", "up"), ["Sensex snaps 3-day slide on buying in healthcare, bank stocks, optimism over EU trade deal"])
        self.check("market", ("money", "down"), ["Rupee falls 4 paise to close at 92.42 against US dollar"])
        self.check("market", ("money", "news"), ["Indian bonds tiptoe as oil, US yields turn higher", "India bonds find footing after supply fears trigger selloff",
            "India's 10-year G-sec yield may ease to 7.1% by December-end, 6.75-7% by March 2027: SBI"])
        self.check("market", ("world", "down"), ["Asian markets slip after continued rally at Wall Street; KOSPI down over 1%"])
        self.check("market", ("rules", "news"), ["Stock Market Holidays 2027: NSE, BSE Release Full List, Markets Shut On 10 Weekdays"])
        self.check("market", ("moves", "news"), ["Kotak Mahindra Bank plans to raise up to ₹50,000 crore in FY28", "Titan Company to raise Rs 2,500 crore through NCDs"])
        self.check("market", "noise", ["Ramayana Box Office Collection Day 48: Nitesh Tiwari's Epic Continues To Impress, Check Earnings"])
        self.check("market", "bin", ["HAL share price could go up to as high as ₹6,800 as 'structural overhang' begins easing"])
        self.check("market", "noise", ["Sold SIM cards, cleaned hotel rooms, and started OYO at 19: Ritesh Agarwal shares his story after IPO success"])
        self.check("market", "moves", ["Kross shares jump 19% in biggest rally since IPO; trading volumes surge. What triggered the sudden buying interest?"])
        self.check("market", "skip", ["Nvidia troubles spur shareholder push for board accountability and lobbying"])
        # A broker's favourites and an index target are tips too.
        self.check("market", "bin", ["TCS, Infosys, Wipro: Motilal Oswal Sees No Q3 Shock For IT Stocks, Prefers HCLTech, Tech Mahindra And Coforge", "ICICI Securities favours HAL, BEL on Tejas deliveries and expected order inflows",
            "Vedanta Aluminium buyback to be EPS accretive, says CLSA; sets ₹525 target", "Nifty 50 target 2027: Can index hit 36,500 by year-end? Smallcase managers bet on defence, AI, manufacturing and financials",
            "Telecom tariffs may rise 10% in 6 months; Axis Capital positive on Jio Platforms, Bharti Airtel"])
        self.check("market", ("moves", "news"), ["ONGC targets FY28 commercial gas production from Kankpul-1 discovery in Bengal", "BEL bags ₹440-crore Navy order for two indigenous electronic warfare systems"])
        self.check("market", "noise", ["AI Agents Find Love? OpenAI Shares Pictures Of Virtual Wedding Organised By 17 Bots", "iPhone 17 Pro At Rs 49,990? Check Reliance Digital Christmas Offer, Bank Discount And Exchange Bonus"])

        self.check("market", ("today", "up"), ["Markets snap second-day slide amid sharp fall in crude oil prices; Sensex up 134 points"])
        self.check("market", ("today", "down"), ["Nifty snaps three-day winning streak as banks weigh"])
        self.check("market", "noise", ["Want Better AI Results? Google Shares 70 Prompts Worth Trying", "SEBI recruitment 2027: Regulator invites applications for 184 Officer Grade A posts"])

        self.check("market", "noise", ["S Jaishankar Says Students Working Abroad Cannot Be Forced To Share Earnings With Parents In India"])
        self.check("market", ("money", "news"), ["Indian oil companies face rising debt risks in FY27 as crude costs, LPG losses and capex pile up"])

    def test_a_market_headline_can_name_several_companies(self):
        self.assertEqual(W["market"].place("IT stocks mayhem! Infosys, Wipro, LTM tumble up to 31% in 2026"), "infy wipro")
        self.assertIsNone(W["market"].place("Rupee may weaken, says SBI Research"))
        self.assertIsNone(W["market"].place("City Union Bank plans gold loan auctions for these four days"))

        self.assertIsNone(W["market"].place("Ahead of budget, finance minister calls for self reliance"))
        self.assertEqual(W["market"].place("Reliance to acquire 52% stake in Hathway"), "reliance")

    def test_politics(self):
        self.check("politics", "bin", [
            "PM Modi slams Congress’ poverty alleviation record, says it only raised slogans", "SP lauds home guards for ensuring public safety, election duty",
            "Opposition slams Keralam government over Sabarimala crisis, demands urgent intervention", "Congress using provocative language to create atmosphere of anarchy: Sanjay Jha",
            "Entire Opposition will be wiped out in 2027 U.P. Assembly election, says Amit Shah"])
        self.check("politics", ("laws", "decided"), ["Punjab Assembly passes Bill with strict provisions against acts of sacrilege"])
        self.check("politics", ("courts", "decided"), ["Kerala HC dismisses plea to disqualify MLA Mani C. Kappan amid cheque-bounce case convictions"])
        for t in ["Yusuf Pathan files defamation case before Delhi High Court against TMC MP Mahua Moitra", "Kallakurichi TVK MLA arrested on charges of harassing IAS officer",
                  "BJP announces Sabarimala protest march in Pandalam amid heavy pilgrim rush", "Supreme Court gets two new judges, reaches full sanctioned strength of 38",
                  "Bill introduced in RS to extend protection for certain encroachments in Capital", "Delhi GST Bill proposes faster refunds, simpler rules for traders"]:
            self.assertIn(W["politics"].judge(t)[1], ("news", "coming"), t)  # nothing was decided
        self.check("politics", ("courts", "decided"), ["Victim can challenge police closure report even if someone else filed FIR: Supreme Court"])
        self.check("politics", ("govt", "decided"), ["Foreigners barred from participating in protests against government as Centre tweaks immigration rules"])
        self.check("politics", "bin", ['Exclusive | "Will Win All 182 Seats": Gujarat\'s New BJP Chief Ajaybhai Brahmbhatt Sets Big Target For 2027 Polls'])
        self.check("politics", "noise", ["3 AAP-Linked Men Set Party MLA's Office On Fire To Frame Suspended Leader In Gujarat", "18th-C idol unearthed during house construction in MP’s Khargone"])
        self.check("politics", "elections", ["2027 Uttar Pradesh Assembly polls: BSP releases second list of 25 candidates"])
        self.check("politics", "bin", ["Pakistan occupied J&K will become part of India, displaced people will return home: Jammu RSS leader"])
        self.check("politics", "noise", ["Two dead as minister's convoy meets with accident"])
        self.assertEqual(W["politics"].place("Punjab Assembly passes Bill with strict provisions"), "pb")

        for t in ["Bengal mine blast: BJP workers sprinkle Gangaajal on road after Rahul Gandhi's visit to Asansol", "Bid to defame 'demolished': Congress shares 1982 news report on Sonia Gandhi's name deletion from voter roll",
                  "PIL before Supreme Court seeks SIT probe into West Bengal mine blast", "VDS in spotlight amid UDF’s decisive win, Congress’ internal strife", "INDIA bloc unlikely to meet during winter session amid Congress-allies rift",
                  "Parliament logjam ends as government agrees to discuss tribal issues", "Messi visit row: Kerala High Court grants interim protection to former Minister’s personal staff"]:
            self.assertEqual(W["politics"].judge(t)[1], "news", t)  # neither decided nor coming up
        for t in ["Union minister Mansukh Mandaviya to move National Anti-Doping (Amendment) Bill in Rajya Sabha today", "State cabinet to meet at Vaishali Buddhist complex on Dec 30", "Cong to unveil 5 guarantees for UP before manifesto"]:
            self.assertEqual(W["politics"].judge(t)[1], "coming", t)
        self.check("politics", ("govt", "decided"), ["Bengal mine tragedy: NHRC issues notices to coal ministry, state govt, ECL CMD, DG mines safety"])
        for t in ["BJP launches campaign song for Uttar Pradesh Assembly elections", "Anant refuses to reply to Speaker’s second notice", "Ladakh-Centre talks unlikely till reconstitution of MHA’s committee, with elected CECs as members"]:
            self.assertEqual(W["politics"].judge(t)[1], "news", t)
        self.check("politics", "bin", ["MNS announces Rs 1 lakh reward for slapping BJP MLA Amit Satam", "ED now stands for ‘Election Declared’: Punjab CM Bhagwant Mann targets BJP after raids at in-laws’ premises"])

        # A first list and a final list get the same label, whichever party releases it.
        self.check("politics", ("elections", "decided"), ["Congress announces first list of 51 candidates for Punjab Assembly election 2027", "AAP releases final list for Punjab polls, Bhagwant Mann’s OSD among 7 candidates", "2027 Uttar Pradesh Assembly polls: BSP releases second list of 25 candidates"])
        self.check("politics", "bin", ["YSRCP-backed candidates won many panchayats held by TDP members despite threats: ex-MLA", "'No one can take away your rights': Arvind Kejriwal to Punjab women after HC stays cash scheme",
            "Maharashtra government must act on Jarange's demands amid rising tensions: NCP(SP) MP", "Maharashtra government must act on Manoj Jarange's demands amid rising tensions: NCP (SP) MP Bajrang Sonwane"])
        self.check("politics", "courts", ["'Totally misleading, baseless': SC dismisses reports of guru, CM joining CJI Surya Kant on Tirupati visit"])
        self.assertEqual(W["politics"].judge("BJP launches regional yatras in poll-bound Uttar Pradesh from Ayodhya, Varanasi, Mathura")[1], "news")
        self.assertNotEqual(W["politics"].judge("Panchayat polls: Congress wins in MP")[0], "bin")

        self.assertEqual(W["politics"].place("Meghalaya mine blast: How many more before government wakes up, asks Rahul Gandhi"), "ne")
        self.assertEqual(W["politics"].place("BJP names MLC candidates in U.P. with focus on OBCs; SP also announces three names"), "up")
        self.assertEqual(W["politics"].place("Cong to unveil 5 guarantees for UP before manifesto"), "up")
        self.assertEqual(W["politics"].place("Keralam government extends darshan hours"), "kl")

    def test_politics_treats_every_party_the_same(self):
        parties = ["BJP", "Congress", "AAP", "TMC", "DMK", "AIADMK", "TDP", "YSRCP", "BRS", "RJD", "Samajwadi Party", "BSP", "Shiv Sena", "NCP", "CPI(M)", "TVK"]
        for text in ["{} slams rival over price rise", "{} hails its leader for new scheme", "{} joins alliance ahead of vote", "{} names new state president", "{} accuses rival of vote fraud", "{} government approves new housing scheme",
                     "{} announces protest march", "{} MLA arrested in land case", "{} MP files defamation case", "{} to unveil manifesto on Friday", "{} workers march after leader's visit to Delhi", "{} launches campaign song", "Chief minister targets {} after raids", "{} announces reward for slapping rival", "{} releases first list of 20 candidates for polls", "{}-backed candidates won despite threats: ex-MLA", 'Exclusive | "Will win every seat": {} chief sets target']:
            self.assertEqual(len({W["politics"].judge(text.format(p)) for p in parties}), 1, text)

    def test_scams(self):
        self.check("scams", "calls", ["Fake matrimonial call centre busted in Indore; Rs 40 lakh transactions traced", "Retired teacher loses ₹18 lakh in digital arrest scam"])
        self.check("scams", "upi", ["Five held for duping people using Aadhaar-linked mule account network"])
        self.check("scams", "noise", ["CBI Court Jails Two Postal Officials in ₹2.79 Crore Government Funds Fraud", "Tender scam: HC rejects bail plea of Rishu Shree"])
        self.check("scams", "noise", ["CBI registers Rs 100-crore loan fraud case against UAE-based Shrenuj Dubai Multi Commodities Centre and its Mumbai directors", "Rs 5.50 Crore Gold Loan Fraud Unearthed Across Four Canara Bank Branches in Lucknow",
            "11 Containers Declared to Carry 270 Tonnes of Goods Found with Just 26 Kg of Noodles, ₹2.78 Crore IGST Refund Fraud Unearthed at Mundra Port", "UP STF busts bluetooth-powered TGT exam cheating racket, arrests four in three districts", "PerfectVIPs CEO Pleads Guilty to Rs 48.98 Crore H-1B Visa Fraud Involving 85 Fake Applications and COVID Relief Loan Scam"])
        self.check("scams", ("chat", "warn"), ["Loan app fraud: Over 1.8 lakh complaints since 2023, Centre tells Rajya Sabha"])
        self.check("scams", ("calls", "case"), ["Digital arrest scam: Elderly Coimbatore man loses Rs 1.37 crore", "Retired RBI Employee Loses Rs 10 Lakh in Hyderabad Digital Arrest Scam"])  # nobody was caught
        self.check("scams", ("calls", "caught"), ["Fake matrimonial call centre busted in Indore; Rs 40 lakh transactions traced"])
        self.check("scams", "skip", ["RBI launches new app for retail investors"])

        self.check("scams", ("upi", "case"), ["₹2.3 crore siphoned from Karaikal govt agriculture college account after dental college scam"])

    def test_exams(self):
        self.check("exams", ("upsc", "apply"), ["UPSC CDS, NDA I Exam 2027: Last date to apply today at upsc.gov.in, exam to be held in April"])
        self.check("exams", ("ssc", "card"), ["SSC JE city intimation slip 2026 OUT: How to check exam city and download details"])
        self.check("exams", ("rail", "result"), ["RRB JE Result 2026 for CBT 1 declared, direct link to check here"])
        self.check("exams", ("board", "dates"), ["Bihar Board 10th timetable 2027: BSEB matric exam datesheet released, check schedule here"])
        self.check("exams", "noise", ["Recruitment gaps, pressure to meet targets, speeding expose gaps in DTC bus safety mechanism"])
        self.check("exams", "noise", ["JNU teachers' body seeks freeze on fresh recruitment, alleges norm violations by outgoing VC", "Exam Body Applauds Chandigarh Police For Helping Student Make It To UGC NET Exam On Time"])
        self.check("exams", "skip", ["Karnataka to shift government school built on Shikaripalya lake bed"])
        for t in ["Surat court acquits 11 in 2002 post-Godhra riots case citing lack of evidence", "UP teacher recruitment exam under scanner as STF busts cheating racket; four held"]:
            self.assertNotIn(W["exams"].judge(t)[0], W["exams"].IDS, t)
        self.check("exams", "bin", ["Meet Vraj Shroff, who worked at Google and Facebook, joined Harvard and chose entrepreneurship"])
        for t in ["NDA faces tough seat-sharing negotiations in Uttar Pradesh as partners eye substantial share", "IIT Madras Researchers Develop Desalination System To Produce High-Purity Freshwater"]:
            self.assertNotIn(W["exams"].judge(t)[0], W["exams"].IDS, t)

    def test_cricket(self):
        self.check("cricket", "bin", ["IPL riches won't distract Baker from England duties, says Root", "'Everyone is watching': Vaibhav Sooryavanshi in focus as first international match in India awaits", "India vs Sri Lanka 1st T20I pitch report today: How have the Indian team performed"])
        self.check("cricket", ("women", "result"), ["U-19 Women’s Asia Cup: India colts beat Sri Lanka by 65 runs to win title"])
        self.check("cricket", ("ipl", "squad"), ["Ben Stokes appointed Kolkata Knight Riders captain for IPL 2027"])
        self.check("cricket", ("world", "result"), ["New Zealand claim Adelaide cliffhanger for first test win over Australia in 15 years"])
        self.check("cricket", "noise", ["Judgement Day ! Argentina court to deliver verdict in Maradona homicide trial on Tuesday",
            "KIYG 2026: Her sisters stepped away from sports, but Deepika kept running to clinch Khelo India Youth Games gold medal"])
        self.assertEqual(W["cricket"].place("Pooran appointed LSG captain"), "lsg")

    def test_health(self):
        self.check("health", "bin", ["Surgeon shares 7 gut-friendly habits people adopted in 2026 for better health", "10 home remedies to avoid swine flu", "Doctor explains if papaya really helps with constipation, bloating and indigestion"])
        self.check("health", ("food", "alert"), ["FSSAI orders recall of India Gate basmati rice batch after fungicide found in sample"])
        self.check("health", ("care", "rule"), ["Maha passes Bill to regulate hospitals, curbs hidden charges"])
        self.check("health", ("outbreak", "alert"), ["China tells WHO of first MERS cases since 2015, including death"])
        self.check("health", "noise", ["Nadda demands apology from SP MP for anti-Modi slogans", "Tribal man mowed down by bus, pregnant wife injured"])
        self.check("health", ("heart", "study"), ["Preventive dose of statins means lower deaths and hospitalisation from cardiac disease: study"])
        self.check("health", ("cancer", "news"), ["Cancer care centre at Thengilakkadavu in Kozhikode in a state of neglect", "AstraZeneca scraps development of experimental cancer drug volrustomig"])
        self.check("health", "noise", ["Assam CM Sarma attributes rising kidney ailments to ‘fertilizer jihad’"])
        self.check("health", ("cancer", "news"), ["Punjab cancer cases rose 9.3% in 5 years: Centre to Seechewal"])
        self.check("health", ("mental", "rule"), ["Supreme Court questions age bar in proposed stem cell trials for autistic children"])
        self.check("health", ("care", "rule"), ["Centre adds five rare diseases to national policy, extends financial aid"])
        self.check("health", "skip", ["Modi on the banner, Charan Singh in the heart: Noorpur readies for PM’s visit"])
        self.check("health", "skip", ["CPI(M)’s M.A. Baby takes veiled dig at A. Vijayaraghavan"])

        self.check("health", ("care", "news"), ["Dr Phalke’s death exposes alleged procurement nexus in Maharashtra health department"])
        self.check("health", ("outbreak", "alert"), ["Death of Hyderabad-returned teenager sparks fears of Nipah transmission in A.P."])
        self.check("health", "noise", ["HC awards ₹50L to kin of private GP who died on Covid duty", "BJP seeks action-taken report on all scams, including oocyte racket", "Seven held over child marriage, sale of newborn"])

        # A minister's travels are not health news, and a lobby's warning is not a health alert.
        for h in ["Union Minister J.P. Nadda recalls former Prime Minister Atal Bihari Vajpayee’s close association with Bengaluru", "J.P. Nadda visits Kalighat temple ahead of Bengal BJP executive meet"]:
            self.assertNotIn(W["health"].judge(h)[0], W["health"].IDS, h)
        self.check("health", ("care", "rule"), ["Nadda likely to inaugurate PGIMER satellite centre at Ferozepur on Dec 31"])
        self.check("health", ("medicine", "news"), ["IPA opposes data exclusivity, warns of delays in affordable generic medicines"])
        self.check("health", ("kids", "news"), ["Ambulance driver allegedly abandons woman, newborn on ghat road in ASR district; CM seeks report, directs stern action"])
        self.check("health", ("food", "news"), ["Gauri Khan’s TORII can reopen after meeting food safety norms: Maharashtra food safety commissioner"])
        self.check("health", ("women", "rule"), ["‘A woman can’t be forced to continue pregnancy if harassed by husband’: Bombay high court"])

    def test_careers(self):
        self.check("careers", ("layoffs", "cuts"), ["Canva lays off over 1,200 people amid slowing growth", "Microsoft offers voluntary exits to 60,000 employees: What's in it, who qualifies"])
        self.check("careers", ("visa", "rule"), ["US tax rule hits H-1B families"])
        self.check("careers", ("law", "rule"), ["Maharashtra finds POSH Act compliance gaps at 672 workplaces, issues show-cause notices"])
        self.check("careers", ("hiring", "hire"), ["Black Box may hire 1,000 as data center orders grow"])
        self.check("careers", ("layoffs", "cuts"), ["Nike to freeze hiring, cut back on travel in effort to offset weak sales"])
        self.assertIsNone(W["careers"].place("Nike to freeze hiring, cut back on travel in effort to offset weak sales"))
        self.check("careers", "law", ["US labour board overturns Biden-era ban on mandatory anti-union meetings in a case involving UPS"])
        self.check("careers", ("hiring", "news"), ["Brutal job market hits Black women hardest, with long-term unemployment soaring"])
        self.check("careers", "noise", ["MSME trade receivables securitised for first time in India; Aditya Birla Capital buys certificates", "GCCs: The evolving role of the second line of defence in governance, risk and compliance"])
        self.check("careers", "bin", ["India’s Gen Z hustle for a second paycheck in booming economy"])
        self.check("careers", ("hiring", "news"), ["Young hires decline as IT workforce gets older", "Fewer offers, lower pay, longer bonds: Tech campus hiring falls up to 50% at Indian colleges amid AI shift"])
        self.check("careers", "law", ["SpiceJet employees stage protest in Gurugram over non-payment of salaries for six months", "SpiceJet employees protest at Gurugram headquarters over salary delays, demand pending dues"])
        self.check("careers", "noise", ["Shukra Medtech recommends 1:1 bonus issue"])
        self.check("careers", "noise", ["Wind turbine makers seek ₹4,700 crore support package in Budget 2027–28"])
        self.check("careers", "bin", ["He chose Himachal over Germany: How an architect turned a ₹15,000 salary into a ₹3 crore business"])
        # A row about hiring, or how people are screened, is not "Hiring", and no count of losses is not "Job cuts".
        self.check("careers", ("hiring", "learn"), ["What we know so far about the IIT-Accenture campus recruitment row"])
        self.check("careers", ("hiring", "news"), ["MeitY flags risks of AI-led recruitment, calls for transparency and human review", "Astrotalk brings ‘kundali’ screening into employee recruitment"])
        self.check("careers", ("layoffs", "rule"), ["Govt says AI creating new job opportunities; no data maintained on AI-related job losses"])
        self.check("careers", "skip", ["NDRF teams reach Meghalaya coal mine blast site, assess toxic gas levels before rescue operation", "India's first space unicorn Skyroot to build ₹400 crore rocket campus in Andhra Pradesh: What's inside?"])
        self.assertEqual(W["careers"].place("TCS to hire 80% of workforce with digital, AI skills"), "it")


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

    def test_a_corrected_word_list_reaches_saved_stories(self):
        old = {"stories": [{**c.make(t, f"https://a.test/{n}", s, NOW - 3600, "", own, "news", place), "also": []} for n, (t, s, own, place) in enumerate([
            ("City Union Bank enters agreement for $60 million loan", "a", "moves", "bob"), ("A quiet headline that names no section", "b", "ipo", None)])]}
        kept = lambda **extra: {s["title"][:4]: s["own"] for s in self.run_feeds({"b": None}, site="market", old=old, **extra)["stories"]}
        self.assertEqual(kept(), {})  # the saved section and company were wrong, and nothing else supports them
        self.assertEqual(kept(hint="ipo"), {"A qu": "ipo"})

    def test_last_dates(self):
        noon = 1797921000  # 22 December 2026 in India
        for want, title, text in [
            ("2026-12-22", "UPSC NDA 1 2027: Application window closes today for 394 vacancies, check direct link, eligibility and fee", ""),
            ("2026-12-22", "UPSC CDS, NDA I Exam 2027: Last date to apply today at upsc.gov.in, exam to be held in April", ""),
            ("2026-12-23", "CMAT 2027: Registration date extended till December 23, apply at cmat.nta.nic.in", ""),
            ("2027-01-25", "IIT Mandi begins admission for MBA in Data Science and Artificial Intelligence program, apply till January 25", ""),
            ("2026-12-24", "RPSC Special Education Lecturer Exam 2026: Answer key out for 121 posts, objections open until December 24", ""),
            ("2027-01-06", "NLC Apprentice Recruitment 2026: Registration for 544 posts begins tomorrow", "Applications open December 23 for 544 apprentice positions, with a deadline of January 6, 2027."),
            ("2027-01-11", "CUET PG 2027: Registration begins", "Applicants can submit forms by January 11 or pay a late fee through January 15."),
            ("2027-01-02", "DU Technical Assistant Recruitment 2026: Last date extended to January 2 for 112 posts", ""),
            ("2027-02-15", "IGNOU January 2027 admission begins, last date to apply February 15", ""),
            # A date that is not a last date to act.
            (None, "Odisha Police SI Admit Card 2026 out: Exam on December 26 and 27, check hall ticket download steps", ""),
            (None, "CAT 2026 result expected soon; check scorecard date", "The CAT 2026 result is expected by January 4."),
            (None, "Bihar Board 12th Exam 2027 Timetable released", "Class 12 exams are scheduled for February 1-12, 2027."),
            (None, "CMAT 2027 registration: earlier window ended", "Registration was to close on December 20."),
        ]:
            self.assertEqual(c.last_date(title, text, noon), want, title)

    def test_the_last_date_shows_until_it_has_passed(self):
        noon = 1797921000
        old = {"stories": []}
        for n, (t, s) in enumerate([("CMAT 2027 registration open: last date is December 22", "a"), ("CMAT 2027: registration date extended till December 23, apply now", "b"), ("RPSC Exam 2026: Answer key out, objections open until December 22", "a")]):
            own, kind = W["exams"].judge(t)
            old["stories"].append({**c.make(t, f"https://a.test/{n}", s, noon - 90000 + n, "", own, kind, None), "also": []})
        at = lambda day: {s["title"][:4]: s["end"] for s in self.run_feeds({"z": None}, site="exams", old=old, now=noon + day * 86400)["stories"]}
        self.assertEqual(at(0), {"CMAT": "2026-12-23", "RPSC": "2026-12-22"})  # the newer report knows about the extension
        self.assertEqual(at(2), {"RPSC": "2026-12-22"})  # too late to apply, but the answer key is still out

    def test_the_report_of_an_extension_leads(self):
        noon = 1797921000
        data = self.run_feeds({"a": None}, site="exams", now=noon + 86400, old={"stories": [{**c.make(t, f"https://{s}.test/1", s, when, "Text " + s, "upsc", "apply", None), "also": []} for t, s, when in [
            ("UPSC CDS, NDA I Exam 2027: Last date to apply today at upsc.gov.in, exam to be held in April", "a", noon), ("UPSC extends NDA 1, CDS 1 2027 application deadline, apply by December 24", "b", noon + 80000)]]})
        for d in (data, self.run_feeds({"a": None}, site="exams", now=noon + 90000, old=data)):  # and it stays that way at the next update
            s, = d["stories"]
            self.assertEqual((s["source"], s["end"], s["text"], [a["source"] for a in s["also"]]), ("b", "2026-12-24", "Text b", ["a"]))

    def test_reports_of_one_exam_step_join(self):
        def joined(*titles):
            made = [c.make(t, f"https://{n}.test/", f"s{n}", NOW + n, "", *W["exams"].judge(t), None) for n, t in enumerate(titles)]
            return len(c.group(made, W["exams"].SAME))
        self.assertEqual(joined("CUET PG 2027: Registration begins at nta.gov.in/exams/cuet-pg/, direct link, exam dates here", "CUET PG 2027 registration open: Check application deadline, exam schedule, fees and eligibility"), 1)
        self.assertEqual(joined("UPSC CDS, NDA I Exam 2027: Last date to apply today at upsc.gov.in, exam to be held in April", "UPSC NDA 1 2027: Application window closes today for 394 vacancies, check direct link, eligibility and fee"), 1)
        self.assertEqual(joined("CLAT 2027 counselling process on hold amid row over final answer key and results", "Delhi HC issues notice on plea seeking fresh CLAT-UG answer key, revised results"), 2)
        self.assertEqual(joined("CUET PG 2027 registration open: Check application deadline and fees", "CUET UG 2027 registration open: Check application deadline and fees"), 2)
        self.assertEqual(joined("GATE 2027 admit card released, direct link to check here", "JEE Main 2027 admit card released, direct link to check here"), 2)

    def test_a_publisher_does_not_repeat_itself(self):
        def cards(*reports):
            return len(c.group([c.make(t, f"https://{n}.test/", s, NOW + hours * 3600, "", *W["market"].judge(t), None) for n, (t, s, hours) in enumerate(reports)]))
        straive = ("EQT-Backed Straive Files DRHP For Rs 3,000 Crore IPO, Existing Investors To Sell Shares", "a", 0), ("EQT-backed Straive files DRHP with Sebi for Rs 3,000 crore IPO; issue to be entirely OFS", "b", 1)
        self.assertEqual(cards(*straive, ("EQT-backed Straive files DRHP for Rs 3,000 crore IPO", "b", 3)), 1)
        self.assertEqual(cards(*straive, ("EQT-backed Straive files DRHP for Rs 3,000 crore IPO", "b", 20)), 2)  # another day may bring something new
        self.assertEqual(cards(("Rupee falls 4 paise to close at 92.42 against US dollar", "a", 0), ("Rupee falls 21 paise to close at 93.00 against US dollar", "a", 5)), 2)

    def test_reports_about_one_employer_join(self):
        def joined(*titles):
            made = [c.make(t, f"https://{n}.test/", f"s{n}", NOW + n, "", *W["careers"].judge(t), None) for n, t in enumerate(titles)]
            return len(c.group(made, W["careers"].SAME))
        self.assertEqual(joined("SpiceJet employees protest at Gurugram headquarters over salary delays, demand pending dues", "SpiceJet employees stage protest in Gurugram over non-payment of salaries for six months"), 1)
        self.assertEqual(joined("Accenture deploys 22 AI agents, reports 50-60% productivity gains in software development", "Infosys deploys AI agents, reports productivity gains in software development"), 2)

    def test_one_player_does_not_fill_a_section(self):
        titles = ["Smriti Mandhana is back as No.1 in ODI rankings", "Mandhana hits a century as India sweep South Africa", "Smriti Mandhana sets world record for most hundreds", "New Zealand women win ODI series over Bangladesh", "Shafali named captain of Delhi Capitals for WPL"]
        data = self.run_feeds({f"s{n}": feed((t, f"https://s{n}.test/1", n + 1, "")) for n, t in enumerate(titles)}, site="cricket")
        self.assertEqual(sorted(s["title"] for s in data["stories"]), sorted(titles[:2] + titles[3:]))

    def test_a_state_keeps_stories_that_miss_the_main_sections(self):
        many = [(f"Bihar cabinet approves scheme number {n} for {w}", f"https://a.test/{n}", n, "") for n, w in enumerate("roads schools farms wells".split(), 1)]
        data = self.run_feeds({"a": feed(*many)}, site="politics")
        self.assertEqual(sum(s["top"] for s in data["stories"]), W["politics"].PER_SOURCE)
        self.assertEqual({s["place"] for s in data["stories"]}, {"br"})
        self.assertEqual(len(data["stories"]), 4)

    def test_a_story_naming_two_companies_is_kept_once(self):
        many = [(f"Infosys and Wipro win {w} contract number {n}", f"https://a.test/{n}", n, "") for n, w in enumerate("road school farm well port rail".split(), 1)]
        urls = [s["url"] for s in self.run_feeds({"a": feed(*many)}, site="market")["stories"]]
        self.assertEqual((len(urls), len(set(urls))), (5, 5))

    def test_one_event_in_different_words_is_one_story(self):
        mk = lambda n, t, own="x": {"title": t, "source": f"s{n}", "own": own, "time": NOW + n, "url": f"https://{n}.test/", "place": None}
        joined = lambda *titles: len(c.group([mk(n, t) for n, t in enumerate(titles)]))
        self.assertEqual(joined("Karnataka assembly rejects delimitation-linked Constitution Amendment Bill",
                                "Karnataka legislature passes resolution rejecting delimitation-linked Constitution amendment amid BJP protests"), 1)
        self.assertEqual(joined("Steve Smith set to sign with Multan Sultans in Pakistan Super League", "Steve Smith set to join PSL side Multan Sultans on Rs. 27 crore three-year deal: Reports"), 1)
        # Different exams and different banks must stay apart, however alike the headlines.
        self.assertEqual(joined("GATE 2027 admit card released, direct link to check here", "JEE Main 2027 admit card released, direct link to check here"), 2)
        self.assertEqual(joined("Bihar Board 12th Exam 2027 Timetable: BSEB Higher Secondary datesheet released, check schedule here", "Assam Board HS Exam 2027 Timetable: AHSEC Class 12 revised datesheet released, check schedule here",
                                "Bihar Board 10th timetable 2027: BSEB matric exam datesheet released, check schedule here"), 3)
        self.assertEqual(joined("Fixed deposit rates compared: Check latest FD interest rates of SBI, ICICI, PNB, Canara Bank and 7 others", "Bank of India launches Samriddhi Fixed Deposit: Interest rates, tenure explained"), 2)

    def test_a_report_joins_its_closest_match(self):
        titles = ["Karnataka assembly rejects delimitation law amid BJP protests; Oppn questions House's authority", "Karnataka assembly rejects delimitation-linked Constitution Amendment Bill",
                  "Karnataka legislature passes resolution rejecting delimitation-linked Constitution amendment amid BJP protests"]
        out = c.group([{"title": t, "source": f"s{n}", "own": "x", "time": NOW + n, "url": f"https://{n}.test/", "place": None} for n, t in enumerate(titles)])
        self.assertEqual([len(s["also"]) for s in out], [0, 1])

    def test_opposite_news_is_not_joined(self):
        mk = lambda s, t: {"title": t, "source": s, "own": "gold", "time": NOW}
        self.assertFalse(c.same_event(mk("a", "Gold price rises on Fed rate decision Monday"), mk("b", "Gold price falls on Fed rate decision Monday")))
        self.assertFalse(c.same_event(mk("a", "Supreme Court allows state quota law plea today"), mk("b", "Supreme Court rejects state quota law plea today")))


class Pages(unittest.TestCase):
    def test_page_and_word_list_name_the_same_sections_and_kinds(self):
        for name, w in W.items():
            page = (c.SITES / name / "site/index.html").read_text(encoding="utf-8")
            block = page[page.index("sections:{"):]
            self.assertEqual(set(re.findall(r"^ ?(\w+):\[['\"]", block[:block.index("\nart:")], re.M)), set(w.IDS), name)
            kinds = re.search(r"kinds:\{(.*?)\},\n", page, re.S)[1]
            self.assertEqual(set(re.findall(r"(\w+):\[", kinds)), {k for k, _ in w.KINDS} | ({w.OTHER_KIND} - {None}), name)
            if w.PLACES:
                self.assertEqual(set(re.findall(r'\["(\w+)", "', page)), {k for k, _ in w.PLACES}, name)


if __name__ == "__main__":
    unittest.main()
