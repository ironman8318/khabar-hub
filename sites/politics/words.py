"""Which headlines belong where on Political Khabar. See engine/README.md for what each name means.

Keep this list even-handed: every rule must apply the same way to every party and leader.
"""
import re

SECTIONS = [
    ("elections", r"""elections?|polls|bypolls?|by-?elections?|voters?|electoral|eci|election commission|evms?|vvpat|special intensive revision|
        seat[- ]sharing|manifesto|constituenc(?:y|ies)|nominations? papers?|poll (?:panel|dates?|schedule|body)|delimitation|one nation"""),
    ("laws", r"""parliament(?:ary)?|lok sabha|rajya sabha|bills?|ordinances?|(?:constitution(?:al)?|\d+(?:st|nd|rd|th)) amendment|jpc|standing committee|
        winter session|budget session|monsoon session|(?:assembly|legislature|legislative council)(?=.*(?:pass|resolution|session|bill|adjourn|speaker|disqualif))|speaker|adjourned"""),
    ("courts", r"""supreme court|sc|cji|constitution bench|collegium|
        (?:high court|hc)(?=.*(?:govt|government|centre|rules?|polic|quota|reservation|minister|mla|mp|commission|scheme|constitution|act|law|state|municipal|panchayat))"""),
    ("world", r"""^(?=.*\b(?:india\w*|jaishankar|mea|modi|new delhi)\b).*\b(?:foreign (?:minister|secretary|policy)|bilateral|jaishankar|mea|trade (?:deal|pact|agreement)|fta|diplomat\w*|embass(?:y|ies)|high commission(?:er)?|
        pakistan|pak|china|bangladesh|sri lanka|nepal|quad|brics|g20|saarc|united nations|indo-pacific|line of (?:actual )?control|lac|loc|h-1b|tariffs?)\b.*$"""),
    ("govt", r"""cabinet|govt|government|centre|union (?:minister|budget|home)|ministry|ministers?|chief secretary|schemes?|yojana|polic(?:y|ies)|census|pay commission|
        reservation|quotas?|ration cards?|welfare|niti aayog|governor|lokpal|cag|pmo|bureaucrats?|ias officers?|smart cit(?:y|ies)|subsid(?:y|ies)"""),
    ("parties", r"""bjp|congress|aap|tmc|trinamool|cpi(?:\(m\))?|cpm|left front|sp|samajwadi party|bsp|dmk|aiadmk|tvk|ntk|tdp|ysrcp?|jana sena|brs|jd\(?[us]\)?|rjd|rlm|ljp|ncp|shiv sena|mns|
        bjd|jmm|sad|akali|inld|jjp|iuml|aimim|ndp?p|npp|agp|nda|india bloc|opposition|party (?:chief|president|leader)|alliance|coalition|rebel m(?:la|p)s?|defect\w*|m(?:la|p)s?"""),
]
# Talk: attacks, praise and claims, whoever they come from. These are counted and thrown away.
BIN = r"""
    slams?|slammed|slamming|hits? (?:out|back)|hitting out|lash(?:es|ed)? out|(?:takes? (?:a )?)?(?:dig|jibe|swipe|potshots?) at|jibes?|mocks?|mocked|mocking|taunts?|barbs?|war of words|
    blasts|rips into|trashes|tears into|ridicules?|scoffs?|sneers?|fumes?|spars?|spat|face-?off|counters?|retorts?|fires back|rakes up|nepo|anti-national|tukde|
    praises?|praised|praising|lauds?|lauded|hails?|hailed|gets emotional|heaps|showers|flays|decries|dares|dared|calls (?:him|her|them)|insults?|insulted|abus(?:e|es|ive) (?:remark|word|language)s?|
    maligning|look within|woos|alleg(?:es|ed|ing|edly)|accus(?:es|ed|ing)|vows?|uproar|remarks?|demands? (?:\w+ ){0,4}(?:resignation|apology|dismissal|action)|seeks? (?:\w+ ){0,3}(?:resignation|apology|dismissal)|provocative|anarchy|
    viral video|reels to|takes? (?:a )?dig|reward for|slapping|stands for|targets (?:""" + dict(SECTIONS)["parties"] + r"""|centre|govt|government|pm|cm|rivals?)"""


def BIN_IF(title, own):
    """What someone merely said. Courts are exempt: what a judge says is the news."""
    if own == "courts":  # but "'No one can take away your rights': Some Leader to voters after HC order" is not a judge
        return bool(re.match(r"['‘\"“].*?['’\"”]: (?!.{0,30}\b(?:court|hc|sc|cji|judges?|justice|bench|tribunal)\b)", title, re.I))
    said = re.search(r"\b(?:says?|said|claims?|claimed|asserts?|urges?|calls? for|calls? it|tells?|recalls?|believes?|feels|speaks)\b", title, re.I)
    # "Alliance remains strong: Some Leader", or a headline that opens with a quotation.
    return bool(said or re.search(r": (?:[A-Z][\w.'’()]*\s?|\(\w+\)\s?){1,5}$", title) and not re.search(r": .*(?:Court|Government|Govt|Centre|Ministry|Commission|Reports?|Explained|Experts|Data|Survey)$", title) or re.search(r": (?:(?!(?:in|of|for|from) )\S+ ){0,3}(?:leader|(?:ex-|former )?(?:mla|mp|mlc)|spokesperson)$", title, re.I) or re.match(r"(?:exclusive\W+)?['‘\"“]", title, re.I))


NOISE = r"""
    british|us congress|sexual harassment|live(?: updates?| blog)?|photos?|in pics|watch|podcast|quiz|horoscope|cricket|ipl|film|actor|actress|bollywood|murder\w*|killed|kills|dead|dies|death toll|accident|collision|crash(?:es|ed)?|
    rape\w*|assault\w*|stabb\w+|shot|shooting|shooter|gangster|gang|suicide|robb\w+|theft|stolen|drugs?|smuggl\w+|fire (?:breaks|at)|cyclone|rainfall|fog|weather|air quality|aqi|cold wave|
    share price|stocks?|sensex|nifty|recruitment|admit card|cbse|neet|jee|who is|opinion|registrations open|call for papers|moot court|birthday|coffee-table|temple|farmers? leader|tiger|leopard|elephant|on fire|catch(?:es)? fire|burnt|arson|idol|news ?wrap"""
PLACES = [
    ("up", r"uttar pradesh|(?-i:UP)|u\.p\.|lucknow|kanpur|varanasi|noida|ghaziabad|prayagraj|agra|meerut|ayodhya|gorakhpur|mathura"),
    ("mh", r"maharashtra|mumbai|bmc|pune|nagpur|nashik|thane|palghar|marathwada|vidarbha"),
    ("br", r"bihar|patna|gaya|muzaffarpur|bhagalpur"), ("wb", r"west bengal|bengal|kolkata|calcutta|siliguri|darjeeling"),
    ("mp", r"madhya pradesh|bhopal|indore|gwalior|jabalpur|ujjain"), ("tn", r"tamil nadu|tn|chennai|madurai|coimbatore"),
    ("rj", r"rajasthan|jaipur|jodhpur|udaipur|kota|ajmer"), ("ka", r"karnataka|bengaluru|bangalore|mysuru|mysore|hubballi|mangaluru"),
    ("gj", r"gujarat|ahmedabad|surat|vadodara|rajkot|gandhinagar"), ("ap", r"andhra|andhra pradesh|amaravati|vijayawada|visakhapatnam|vizag|tirupati"),
    ("od", r"odisha|bhubaneswar|cuttack|puri"), ("ts", r"telangana|hyderabad|ghmc|warangal"),
    ("kl", r"keralam?|thiruvananthapuram|kochi|kozhikode|sabarimala|wayanad"), ("jh", r"jharkhand|ranchi|jamshedpur|dhanbad"),
    ("as", r"assam|guwahati|dispur"), ("pb", r"punjab|ludhiana|amritsar|jalandhar|mohali"), ("cg", r"chhattisgarh|raipur|bastar|bilaspur"),
    ("hr", r"haryana|gurugram|gurgaon|faridabad|panipat|rohtak"), ("dl", r"delhi|mcd|delhi's"), ("jk", r"jammu|kashmir|j&k|srinagar|ladakh|leh"),
    ("uk", r"uttarakhand|dehradun|haridwar|nainital"), ("hp", r"himachal|shimla|dharamshala"),
    ("ne", r"manipur|imphal|meghalaya|shillong|mizoram|nagaland|tripura|arunachal|sikkim|northeast|aizawl|kohima|agartala|itanagar|gangtok"), ("ga", r"goa|panaji|panjim"),
]
EXPLAIN = r"explained|explainer|what (?:is|are|does|changes)|how|why|what|vs|all you need to know|decoded|analysis"
# Something settled. A case filed, an arrest, a bill just brought in or a planned protest is not.
DECIDED = r"""
    pass(?:es|ed)|(?<!not )approve[sd]|clear(?:s|ed)|notif(?:y|ies|ied)|reject(?:s|ed)|upholds?|upheld|strikes down|quash(?:es|ed)|orders|ordered|directs|directed|(?:court|hc|sc) rules|rules(?= (?:that|out|against|in favour|\w+ (?:court|hc)|sc|hc))|ruled|stays|allow(?:s|ed)|refus(?:es|ed)(?! to (?:reply|answer|comment|attend|meet|resign))|
    launch(?:es|ed)(?!.*\b(?:campaign|song|yatras?)\b)|(?<!to )signs?|signed|appoint(?:s|ed)|resigns?|resigned|elected(?! (?:cecs?|members?|representatives?|government|govt|bod(?:y|ies)|m(?:la|p)s?))|sworn in|wins|won(?!['’]t)|suspend(?:s|ed)(?! (?:leader|m(?:la|p)s?|minister|officer))|disqualif(?:ies|ied)|bans|banned|revok(?:es|ed)|withdraws|withdrawn|scrap(?:s|ped)|gives? nod|gets? nod|
    (?:releas|nam)(?:es|ed)(?=.*\bcandidates\b)|announc(?:es|ed)(?!.*\b(?:protest|march|rally|stir|bandh)\b)|declar(?:es|ed)|transfer(?:s|red)|sanction(?:s|ed)(?! (?:strength|posts))|extend(?:s|ed)|joins|quits|dismiss(?:es|ed)|summons|issues (?:\w+ ){0,2}(?:notices?|orders?|guidelines?|rules|norms|circulars?|advisor(?:y|ies)|directions?|warrants?|notifications?)|convict(?:s|ed)|barred|tweaks|(?<=: )(?:supreme court|sc|\w+ (?:high court|hc))$"""
# "To" only before something a government, court or party will do. "Visit to Asansol", "more time to submit" and a plea that "seeks" something are not coming up.
COMING = r"""
    (?<!unlikely )to (?:be|meet|move|hold|launch|unveil|stage|probe|lead|consult|introduce|table|visit|hear|shift|challenge|share|open|begin|start|roll out|test|come up|contest|field|release|announce|implement|build|vote|resume)|
    will|likely|(?<!action )plans?|proposes?|may|set to|soon|mulls?|considers?|eyes|begins?|from (?:january|february|march|april)|deadline|proposal|tables?|tabled|introduc(?:es|ed)"""
KINDS = [("explain", EXPLAIN), ("decided", DECIDED), ("coming", COMING)]
BIN_ANY = False  # only political talk is counted
WEIGHT = {"decided": 2, "explain": 2, "coming": 1}
KEEP_DAYS = 5
PER_SOURCE = 3  # no newsroom may lead a section
