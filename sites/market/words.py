"""Which headlines belong where on Market Khabar. See engine/README.md for what each name means."""
import runpy
from pathlib import Path

# The big companies a reader can follow. MANY: a headline can name several of them.
MANY = True
PLACES = [
    ("reliance", r"(?<!self )(?<!self-)reliance(?: industries| jio| retail)?(?! power| infra)|ril|jio(?!\w)"), ("tcs", r"tcs|tata consultancy"), ("hdfcb", r"hdfc bank"), ("icici", r"icici bank"), ("sbi", r"sbi(?! (?:research|securities|caps?|report|mutual|funds?|life|cards?|general))|state bank of india"),
    ("infy", r"infosys"), ("airtel", r"airtel|bharti airtel"), ("itc", r"itc(?! (?:hotels|refunds?|claims?|under|rules?))"), ("lt", r"l&t|larsen"), ("hul", r"hul|hindustan unilever"), ("axis", r"axis bank"), ("kotak", r"kotak mahindra bank|kotak bank"),
    ("bajfin", r"bajaj finance|bajaj finserv"), ("maruti", r"maruti(?: suzuki)?"), ("mm", r"m&m|mahindra & mahindra|mahindra and mahindra"), ("tatam", r"tata motors"), ("tatas", r"tata steel"), ("sun", r"sun pharma"),
    ("hcl", r"hcl ?tech(?:nologies)?"), ("wipro", r"wipro"), ("titan", r"titan(?: company)?"), ("adani", r"adani \w+|adani"), ("ntpc", r"ntpc"), ("ongc", r"ongc"), ("coal", r"coal india"), ("hal", r"hal|hindustan aeronautics"),
    ("bel", r"bel|bharat electronics"), ("eternal", r"eternal (?:shares?|stock|q[1-4]|ltd)|zomato"), ("swiggy", r"swiggy"), ("paytm", r"paytm|one ?97"), ("vedanta", r"vedanta(?: aluminium)?|hindustan zinc"), ("yes", r"yes bank"), ("suzlon", r"suzlon"),
    ("irfc", r"irfc|rvnl|ircon|irctc"), ("indigo", r"indigo|interglobe"), ("jsw", r"jsw \w+|jsw"), ("tatap", r"tata power"), ("bob", r"bank of baroda|pnb|punjab national bank|canara bank|(?<!city )union bank"), ("lic", r"lic(?! (?:housing|mf))"), ("nse", r"nse shares?|bse shares?|nse(?= ipo|['’]s market)"),
]

SECTIONS = [
    ("ipo", r"(?<!since )ipos?|fpos?|anchor (?:book|investors?)|drhp|public (?:issue|offer)|listing (?:gains?|day)|allotment|price band"),
    ("rules", r"sebi|f&o (?:rules?|ban|curbs?)|stt|t\+[01]|(?:market|trading|stock market|bse|nse) holidays?|holiday calendar|circuit (?:rules?|limits?)|margin rules?|surveillance|insider trading|sat|muhurat trading|settlement"),
    ("world", r"wall street|us (?:stocks?|markets?|indices)|nasdaq|dow(?: jones)?|s&p 500|nikkei|hang seng|kospi|asian (?:stocks?|shares|markets?)|asia(?:n)? shares|european (?:stocks?|shares|markets?)|ftse|global (?:markets|stocks|shares)|chinese (?:stocks|shares)|(?:alphabet|nvidia|tesla|apple|microsoft|meta|amazon) (?:shares?|stock)"),
    ("today", r"sensex|nifty(?: \d+| bank| it)?|stock markets?|share markets?|dalal street|d-street|markets? (?:close|open|crash|rally|end|settle)s?|(?:indian|benchmark) (?:stocks|shares|indices|markets?)|equity (?:indices|markets?)|f(?:p|i)is?|diis?|foreign (?:investors?|portfolio|funds?)|(?:mid|small)caps?|(?:it|bank|banking|psu|pharma|auto|metal|defence|fmcg|realty|energy|oil|solar) stocks|investor wealth|market cap(?:italisation)?"),
    ("results", r"q[1-4](?:fy\d+)?|(?:quarterly|quarter) (?:results?|earnings?|profit)|net (?:profit|loss)|(?:standalone|consolidated) (?:profit|revenue)|earnings|pat|ebitda|(?<!excise )revenue (?:rises?|falls?|grows?|up|down)|profit (?:rises?|falls?|jumps?|drops?|up|down)|guidance"),
    ("money", r"rupee|paise|forex|crude|brent|oil prices?|opec|rbi|repo|monetary policy|inflation|cpi|wpi|gdp|core sector|bond yields?|10-year|g-?secs?|us fed|fed|fomc|current account|trade deficit|fiscal deficit|gst collections?|(?:system|banking) liquidity|cash crunch|(?:india|indian) bonds?|dollar (?:index|holds?|slips?|rises?|falls?|gains?|off)"),
    ("moves", r"(?:shares?|stock)|buy-?backs?|dividends?|bonus issue|stock split|record date|demerg\w+|merg(?:er|es|ing)|acqui(?:res?|sition|red)|stake|block deals?|bulk deals?|open offer|qip|rights issue|orders? (?:worth|win|from)|bags?|(?:₹|rs\.? ?)[\d,.]+ ?(?:cr|crore)[- ]?(?:order|deal|contract)|ncds?|delisting|promoters?|deregistration|nclt|insolvency|" + "|".join(p for _, p in PLACES)),
]
# Tips and predictions: the same list Investment Khabar uses. These are counted and thrown away.
BIN = runpy.run_path(str(Path(__file__).parent.parent / "invest" / "words.py"))["BIN"] + r"""|
    buy or sell|buy\?|do you own(?: any| this)?|should you|(?:stock|share) (?:under|below) (?:₹|rs\.? ?)[\d,]+!?|last chance to buy|ace investor|portfolio stock|(?:preferred|top) (?:bets?|picks?|themes)|downgrades?|turns (?:cautious|bullish|bearish)|valuations|earnings upgrade|(?:could|may|can) (?:go|rise|climb|surge) (?:up )?to (?:as high as )?(?:₹|rs\.?) ?[\d,]+|for high-risk investors|stocks? to watch|multibagger\w*"""
NOISE = r"""
    live(?: updates?)?|share earnings|highlights|early trade|opening bell|closing bell|ahead of market|photos?|podcast|watch|quiz|today['’]?s gold rate|gold rate|prices? today|check (?:rates?|prices?) in|
    vwap|share price history|earnings schedule|results date|schedule, share price|allotment today|subscription status|day [123]|sme ipo|mutual funds?|sips?|bitcoin|crypto\w*|cricket|film|box office|recipe|horoscope|
    \d+:\d+ \||recharge|(?:prepaid|postpaid|data) plans?|smart talk|candlestick|doji|technicals?|opinion|editorial|\d+-year-old|meet|(?:his|her|their) story|top stories|shares (?:pictures|photos|videos?|\d+ (?:prompts|tips|tricks))|recruitment|web traffic|internet (?:sends|reacts)|exchange bonus|bank discount|biryanis?|mba"""
UPS = r"ris(?:e|es)|rising(?! (?:\w+ )?(?:debt|risks?|costs?|threats?))|rose|jumps?|surges?|soars?|gains?|gained|climbs?|rally|rallies|rebounds?|recovers?|zooms?|advances?|up(?! to)|higher|record high|snaps? (?:[\w-]+ ){0,2}(?:slide|losing|fall|decline|loss)|tops|strengthens?|shoots? up|spurts?|widens? lead"
DOWNS = r"pares?|snaps? (?:[\w-]+ ){0,2}(?:winning|gaining|rally|gains)|falls?|fell|drops?|slips?|slides?|sinks?|tanks?|plunges?|crash(?:es|ed)?|tumbles?|slumps?|sheds?|loses?|lower|down|declines?|weakens?|dips?|cracks?|nosedives?|low|sell-?off|drags?|losing"


def first(words, others):
    """The headline opens with one of `words`. "Bonds steady as oil rises" is not a rise, and "may fall" is not a fall."""
    return rf"^(?:(?!\b(?:as|on|after|despite|amid|may|could|will|plans?|if|{others})\b|;).){{0,55}}?\b(?:{words})\b.*$"


KINDS = [("explain", r"why|what|how|explained|reasons?|need to know|factors|triggers|vs"), ("down", first(DOWNS, UPS)), ("up", r"^(?!.*sell-?off)" + first(UPS, DOWNS)[1:])]
WEIGHT = {"explain": 1, "down": 1, "up": 1}
PER_PLACE = 5
KEEP_DAYS = 4
FADE_HOURS = 6
PER_SECTION = 9
DAILY_CAP = {"up": {"today": 2, "*": 4}, "down": {"today": 2, "*": 4}, "explain": {"today": 2, "*": 4}}  # one falling market is one story, not ten
