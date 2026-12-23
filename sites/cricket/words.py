"""Which headlines belong where on Cricket Khabar. See engine/README.md for what each name means."""
import re

SECTIONS = [
    ("women", r"women(?:['’]s)?|wpl|mandhana|harmanpreet|deepti sharma|jemimah|shafali|richa ghosh"),
    ("ipl", r"ipl(?: \d+)?|mega auction|mini auction|(?:chennai|kolkata|lucknow|delhi|punjab|gujarat|rajasthan|sunrisers|royal challengers|mumbai) (?:super kings|knight riders|super giants|capitals|kings|titans|royals|hyderabad|bengaluru|indians)|csk|rcb|kkr|srh|lsg|pbks"),
    ("domestic", r"ranji|vijay hazare|hazare trophy|duleep|syed mushtaq ali|irani cup|deodhar|under-?19|u-?19|india a|nca|centre of excellence|(?:karnataka|tamil nadu|mumbai|baroda|vidarbha|saurashtra|kerala|bengal) (?:beat|thumps?|cricketer)"),
    ("leagues", r"bbl|big bash|psl|pakistan super league|sa20|ilt20|cpl|mlc|the hundred|bpl|lpl|afghanistan premier league|t20 blast|major league cricket"),
    ("icc", r"icc|wtc|world test championship|world cup|champions trophy|asia cup|(?:test|odi|t20i) rankings?|associate nations?"),
    ("india", r"india(?:n|['’]s)?|ind(?= vs)|bcci|bgt|border-gavaskar|kohli|rohit|gill|bumrah|pant|jadeja|siraj|shami|hardik|suryakumar|sooryavanshi|jaiswal|kishan|samson|shreyas|rahul|kuldeep|axar|arshdeep|tilak varma|rinku|gambhir|ashwin|pujara|dhoni"),
    ("world", r"australia\w*|aus|england|eng|new zealand|nz|pakistan|pak|south africa|sri lanka\w*|sl|bangladesh|west indies|windies|zimbabwe|afghanistan|ireland|ashes|boxing day|proteas|black caps|(?:first|second|third|fourth|fifth) test"),
]
# Fantasy tips, quotes and drama. These are counted and thrown away.
BIN = r"""
    dream11|fantasy|predictions?|predicted|probable xi|pitch report|who will win|win probability|odds|slams?|blasts|bombshell|blunt|brutal|fumes|hits back|trolls?|trolled|mocks?|roasts?|
    warns?|reveals?|opens up|breaks silence|backs|bats for|urges|doubts|questions|questioned|defends|downplays|admits|recalls|feels|believes|wants|hopes|advice|message|reacts?|reaction|emotional|cryptic|
    wife|girlfriend|dating|net worth|viral|memes?|fans?|instagram|dark rooms|snub\w*|controversy|spat|feud"""


def BIN_IF(title, own):
    """Someone's opinion: "X says...", or a headline that opens with a quotation."""
    return bool(re.search(r"\b(?:says?|said|asks?|tells?|calls)\b|: ['‘“\"]", title, re.I) or re.match(r"['‘“\"]", title)
                or re.search(r": (?:[A-Z][\w.'’]*\s?){2,4}$", title))


NOISE = r"""
    live(?: updates?| score| blog| commentary)?|watch|\[watch\]|photos?|podcast|quiz|khelo india|football|fifa|hockey|tennis|badminton|olympics?|santosh trophy|chess|kabaddi|f1|formula|wrestling|athletics|para-?sport|wwe|
    boxing (?!day)\w+|maradona|argentina|jerseys?|takeaways|editorial|exclusive|catchin['’]|stamp duty|arrested|fir"""
SQUAD = r"squads?|xi|captain\w*|vice-captain|injur\w*|ruled out|out of|replac\w*|appointed|named|call(?:s|ed)?[- ]up|omit\w*|omission|overlook\w*|retires?|retirement|calls time|returns?|signs?|signed|set to sign|joins|reinforcements|fitness|sidelin\w*|hamstring|coach|picked|dropped|lead"
WHEN = r"schedule\w*|streaming|when and where|where to watch|fixtures?|postpon\w*|pushed back|resched\w*|venues?|tickets?|timings?|start(?:s|ing)? (?:on|from|time)|dates?|itinerary|points table|squads? and schedule|meet in|take on|eye"
RESULT = r"beat|beats|wins?|won|thrash\w*|thumps?|defeats?|clinch\w*|seal\w*|sew up|claims? \w+ (?:win|cliffhanger)|victory|draw|drawn|tied|whitewash|clean sweep|centur(?:y|ies)|hundreds?|tons?|fifty|wickets?|five-for|hat-?trick|record\w*|smash\w*|fastest|top-ranked|no\.? ?1|sweep|merry|crush\w*|edge"
PREVIEW = r"eyes? (?:\w+ ){0,2}(?:clean )?(?:sweep|win|series|title)|in focus as|ahead of"
KINDS = [("when", PREVIEW), ("result", RESULT), ("squad", SQUAD), ("when", WHEN)]
WEIGHT = {"result": 3, "squad": 2, "when": 2}
PLACES = [
    ("csk", r"csk|chennai super kings|dhoni"), ("mi", r"mi(?! cape| emirates| new york)|mumbai indians"), ("rcb", r"rcb|royal challengers"), ("kkr", r"kkr|kolkata knight riders"),
    ("srh", r"srh|sunrisers hyderabad"), ("rr", r"rajasthan royals"), ("dc", r"delhi capitals"), ("pbks", r"pbks|punjab kings"), ("lsg", r"lsg|lucknow super giants"), ("gt", r"gujarat titans"),
]
KEEP_DAYS = 6
PER_NAME = 2
NOT_NAMES = r"""
    india\w*|australia\w*|england|zealand|new|pakistan\w*|south|africa\w*|sri|lanka\w*|bangladesh|west|indies|windies|zimbabwe|afghan\w*|ireland|asia|
    chennai|kolkata|lucknow|delhi|punjab|gujarat|rajasthan|sunrisers|hyderabad|mumbai|bengaluru|royals?|challengers|super|kings|knight|riders|giants|capitals|titans|indians|
    vijay|hazare|ranji|duleep|syed|mushtaq|trophy|boxing|ashes|border-gavaskar|league|premier|big|bash|sultans|multan|stars|sixers|tests?|t20\w*|odis?|jan\w*|feb\w*|march|april|dec\w*"""
PER_SOURCE = 3
