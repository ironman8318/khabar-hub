"""Which headlines belong where on Investment Khabar. See engine/README.md for what each name means."""

# What people own. The headline must name it. The first match wins, so the narrow ones come first.
SECTIONS = [
    ("crypto", r"crypto\w*|bitcoin|btc|ethereum|ether|stablecoins?|virtual digital assets?|vdas?|binance|coinbase|blockchain"),
    ("ipo", r"ipos?|fpos?|anchor (?:book|investors?)|drhp|public (?:issue|offer)|listing (?:gains?|date|day)|share allotment|allotment (?:status|date)"),
    ("gold", r"gold|silver|sgbs?|sovereign gold bonds?|bullion|jewell?ery"),
    ("retire", r"ppf|epf|epfo|eps|nps|pfrda|provident fund|pension(?:s|ers?)?|retire(?:e|es|ment|d)?|gratuity|annuit(?:y|ies)|atal pension"),
    ("mf", r"mutual funds?|mfs?|sips?|swps?|stps?|nfos?|amcs?|fund houses?|etfs?|index funds?|elss|sifs?|amfi|expense ratios?|(?:flexi|small|mid|large|multi)[- ]?caps? (?:mfs?|funds?)|(?:debt|equity|hybrid|liquid) funds?|specialised investment funds?"),
    ("bonds", r"bonds?|g-?secs?|debentures?|ncds?|treasury bills?|t-bills?|(?:bond|10-year) yields?|rbi retail direct"),
    ("fd", r"fds?|fixed deposits?|(?:term|bank|recurring) deposits?|deposit (?:rates?|insurance)|(?<!cash )(?<!tcs )deposits|small savings|post office|scss|nsc|kvp|ssy|sukanya samriddhi|savings (?:accounts?|schemes?)|repo rate|^(?!.*\bfed\b).*\brate (?:cut|hike)s?\b.*$"),
    ("stocks", r"sensex|nifty(?: \d+)?|stock markets?|share markets?|markets? (?:close|open|crash|rally|holiday)s?|d-street|dalal street|fiis?|fpis?|diis?|demat|brokers?|f&o|futures and options|t\+[01]|stt|securities transaction tax|equit(?:y|ies)|bse|nse|sebi|circuit limits?|dividend tax|buybacks? tax|retail investors?"),
]

# Tips and predictions. These are counted and thrown away.
BIN = (r"""
    stocks? (?:to|for) \w+|stocks? picks?|top picks?|(?:shares?|stocks?) to (?:buy|sell|watch|hold|avoid)|(?:buy|sell|hold|accumulate)(?:['’"]| rating| call| or | on | this | these )|
    buy,? sell|target prices?|price targets?|targets?, stop-?loss|stop-?loss|(?:check|technical|price) targets?|upsides?|multi-?baggers?|brokerages?|day trading|intraday|trading (?:guide|ideas?|strategy|setup)|
    predictions?|technical (?:view|picks?|analysis|charts?)|supports? (?:at|ahead|levels?)|resistances?|key levels?|breakout|bullish|bearish|bulls?|bears?|
    top gainers?|gainers and losers|hot stocks|stocks in (?:news|focus)|buzzing stocks|should you (?:buy|sell|hold|subscribe|invest|apply|book)|
    (?:to )?subscribe or (?:not|avoid|skip)|gmp|grey market|santa rally|probability|(?:\d+)x returns?|outlook today|futures:|call options?|put options?|option chain|
    experts? (?:recommend|suggest|picks?|see)|analysts? (?:recommend|see|raise|cut)|best (?:\w+ ){0,3}stocks?|which (?:\w+ ){0,3}stocks?|money-?making|portfolio picks?|(?:do you )?own any|broker['’]s call|vwap|rsi|\d+-dma|
    have you invested|in your portfolio|are any in|top \d+ (?:\w+[- ]){0,4}(?:funds?|mfs|sifs?|stocks?|performers?|shares?|holdings)|
    (?:these|among) (?:top )?\d+ (?:\w+[- ]){0,5}(?:funds?|mfs|sifs?|stocks?|categories)|\d+ (?:\w+[- ]){0,4}(?:stocks?|funds?|mfs) (?:that|with|mutual funds)|
    bought and sold|outperform\w*|bottom-performing|top returns|top-performing|biggest winner|how do portfolios compare|should you bet|windfall|\d[\d,.]*% returns?|
    prefers|favou?rs|positive on|thumbs-up|best pick|winning (?:sectors|stocks)|watch these (?:[\w,]+ ){0,6}stocks?|on \d+ (?:\w+ )?stocks|value in (?:\w+ )?stocks|q[1-4] (?:results? )?preview|theme offers|returns comparison|top schemes|leads (?:\S+ ){0,2}returns|
    entry point|opportunity to buy|buy,? hold or \w+|stock picking|valuation premium|ipo pricey|revises targets|(?:₹|rs\.? ?)[\d,.]+ target|(?:nifty|sensex)(?: 50)? (?:target|(?:may|could|can|to) (?:rally|rise|climb|hit|reach|touch|fall|slip)(?: to)? \d[\d,]*)""")

# Not tips, but not worth a reader's time: live blogs, city price lists, one company's shares.
NOISE = (r"""
    live(?: updates?)?|interest rates: \w+ \d+, 20\d\d|today['’]?s gold rate|prices? today|retail rates|gold (?:and silver )?(?:rate|price)s? today|gold prices? (?:down|up) in|check (?:rates?|prices?) in|horoscope|quiz|web stories|photos?|
    share price (?:history|crashes?|jumps?|falls?|rises?)|q[1-4] results?|(?:block|bulk) deals?|opening bell|closing bell|early trade|ahead of market|podcast|
    murder|shooting|bond set at|paise|rupee|highlights|price in|8th pay|fitment|annual increment|social security|pensioners?|kerala pension|pension payments?|wants to retire|cash schemes?|korean?|jitters|morning brief|
    (?:shares?|stock) (?:jumps?|falls?|slides?|slips?|tumbles?|plunges?|recovers?|surges?|skyrockets?|crashes?|rebounds?)|bank stock|bribery|crude|oil prices?|natural gas|mcx|alumini?um|copper""")
# What people hope the Budget will bring is not a rule yet.
WISH = r"^(?!.*\b(?:wish ?lists?|wants?|seeks? (?:higher|lower|more|tax|relief)|hopes?)\b)(?!(?=.*\bbudget\b).*\b(?:may|could|likely|expect\w*|demands?|should)\b).*\b(?:"
RULE = (r"""
    rules?|norms?|regulations?|regulatory|guidelines|circular|(?<!pre-)tax(?:es|ed|ation|able)?|tds|ltcg|stcg|stt|itr|pan|deadlines?|last date|mandatory|kyc|
    nomin(?:ee|ees|ation)|budget|bans?|banned|notif(?:y|ies|ied)|from (?:january|april) 1|compliance|frauds?|scams?|ponzi|cautions|warns?""")
LEARN = (r"""
    how|what|why|which|when|where|who|should|can|vs|versus|explained|things|guide|steps?|need to know|you|your|mistakes?|calculat\w+|compared?|comparison|eligibility|key changes|outlook""")

KINDS = [("rule", WISH + RULE + r")\b.*$"), ("learn", LEARN)]
OTHER_KIND = "move"
WEIGHT = {"rule": 3, "move": 1}
DAILY_CAP = {"move": {"ipo": 3, "*": 1}}  # one market move per section per day
