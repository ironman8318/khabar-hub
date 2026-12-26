"""Which headlines belong where on Career Khabar. See engine/README.md for what each name means."""
import re

SECTIONS = [
    ("layoffs", r"lay(?:s|ing)?[ -]?offs?|laid[ -]off|job (?:cuts?|losses)|workforce reductions?|retrench\w*|downsiz\w+|pink slips?|(?:buyout|voluntary exit|voluntary separation) (?:offer|scheme)\w*|voluntary exits?|cutting jobs|(?:cuts?|cutting|slash(?:es|ing)?|axes|sheds?) (?:[\w,.]+ ){0,3}?(?:jobs|staff|roles|workers|employees|workforce)|cuts staff|displaced|hiring freezes?|(?:freez\w+|froze|pauses?) (?:\w+ )?hiring"),
    ("visa", r"h-?1b|h-1b1|work (?:visas?|permits?)|(?:us|uk|canada|german|skilled) (?:\w+ )?visas?|green cards?|visa (?:uncertainty|rules?|holders?|fee)|return home|back home|overseas jobs?|skilled migra\w+|stem opt"),
    ("law", r"labour (?:codes?|laws?|ministry|court)|posh act|provident fund|epfo?|unpaid (?:pf|salar\w+|dues)|notice period|non-compete|moonlight\w*|gig workers?|platform workers?|working hours|maternity leave|paternity leave|period leave|gratuity|wrongful(?:ly)? terminat\w+|minimum wages?|labou?r board|(?:trade|anti)[ -]unions?|employees['’]? unions?|contract workers?|salary delays?|delayed salar\w+|non-payment of salar\w+|full and final|nasscom.*law|sacked|unpaid leave"),
    ("pay", r"salar(?:y|ies)|pay (?:hikes?|rise|cuts?|commission|gap)|(?:wage|salary) hikes?|appraisals?|increments?|bonus(?:es)?|variable pay|esops?|ctc|packages?|compensation|second paycheck|paychecks?"),
    ("office", r"work[- ]from[- ]home|wfh|rto|return[- ]to[- ]office|back to office|hybrid work\w*|four-day|4-day|five-day|workweek|burnout|workplaces?|work-life|toxic(?! gas)|managers?(?=.*(?:employees?|team|work))|hr (?:head|leaders?|policy)|employee (?:wellbeing|engagement|benefits)|winter break|attrition"),
    ("skills", r"skills?|upskill\w*|reskill\w*|(?=.*\b(?:ai|automation)\b).*\b(?:jobs?|workers?|employees|workforce|talent|roles|careers?|techies)|certificate courses?|ai courses?|productivity"),
    ("hiring", r"hir(?:e|es|ing)|recruit(?:s|ing|ment)|jobs?|vacanc\w+|(?<!rocket )(?<!manufacturing )campus|placements?|job (?:market|seekers?|change)|talent|headcount|workforce|freshers?|graduates?|employers?|gccs?|global capability cent\w+|openings"),
]
# Viral posts, hustle quotes and success stories. These are counted and thrown away.
BIN_ANY = False  # only career talk is counted
BIN = r"""
    viral|linkedin post|reddit\w*|netizens|internet reacts|social media (?:post|reacts)|hustle|\d\d-hour|memes?|techie (?:shares|reveals|quits|says)|ceo['’]?s? (?:advice|message|tips?|mantra|post)|founder['’]?s? (?:advice|post|tips?)|
    success story|inspiring|turned (?:\S+ ){1,5}into|quits? (?:\w+ ){0,3}job|from (?:\w+ ){1,4}to (?:\w+ ){0,3}(?:ceo|google|microsoft|millionaire)|who is|meet|crorepati|net worth|books|side hustle|best husband|private chef|powerlift\w*|bosses?|horoscope"""


def BIN_IF(title, own):
    """Someone's opinion: "X says...", or a headline that opens with a quotation."""
    if own == "layoffs":
        return False
    return bool(re.search(r"\b(?:says?|said|believes?|feels|thinks)\b", title, re.I) and not re.search(r"\b(?:survey|report|study|court|hc)\b", title, re.I) or re.match(r"['‘“\"]", title))


NOISE = r"""
    live(?: updates?)?|watch|podcast|photos?|share price|shares|nifty|sensex|stocks?|ipo|drhp|raises|series [a-f]|cricket|film|actor|murder\w*|rape\w*|killed|suicide|election|polls|bjp|congress|mla|mlas|
    admit card|exam\w*|neet|jee|madhyamik|scholarship|sicily|insurance cover|export controls|package for|package deliver\w+|bailout|(?:relief|support) package|board pulls|smuggling|theft|fraud|tourists?|insolvency|held over|antitrust|receivables|bonus (?:issue|shares?)|seed round|lines? of defen[cs]e"""
CUTS = r"^(?!.*\bno data\b).*\b(?:lay(?:s|ing)?[ -]?offs?|laid[ -]off|job (?:cuts?|losses)|retrench\w*|downsiz\w+|cutting jobs|(?:cuts?|axes|sheds?) (?:[\w,.]+ ){0,3}?(?:jobs|staff|roles|workers|employees|workforce)|displaced|buyouts?|voluntary exits?|sacked|hiring freezes?|(?:freez\w+|froze|pauses?) (?:\w+ )?hiring)\b.*$"
# Less hiring, a row about hiring, or how people are screened is not "Hiring".
HIRE = r"^(?!.*\b(?:declines?|falls?|fell|drops?|slows?|slump\w*|fewer|shift from|row|risks?|screening|ai-led)\b).*\b(?:hir(?:e|es|ing)|recruit\w*|to add|new jobs|jobs to be created|to create|openings|vacanc\w+|placements?|expansion|may hire|freshers?)\b.*$"
RULE = r"court|hc|sc|codes?|laws?|rules?|act|govt|government|epfo|ministry|notice|notices|visas?|h-?1b|compliance|tax|dgca|bill"
LEARN = r"explained|what|how|why|survey|report|study|trends?|should|need to know|guide|outlook"
KINDS = [("cuts", CUTS), ("hire", HIRE), ("rule", RULE), ("learn", LEARN)]
WEIGHT = {"cuts": 4, "hire": 3, "rule": 3, "learn": 1}
PLACES = [
    ("it", r"tcs|infosys|wipro|hcl\w*|cognizant|accenture|tech mahindra|ltm|ltimindtree|persistent|coforge|capgemini|it (?:firms?|services|companies|sector|middle class|staff)|indian it|techies"),
    ("tech", r"google|microsoft|amazon|meta|apple|oracle|intel|nvidia|openai|salesforce|spotify|netflix|canva|uber|vanta|flock|squarespace|big tech|tech (?:giants?|firms?|companies|campus|jobs?|professionals|workers)|silicon valley"),
    ("start", r"start-?ups?|unicorns?|byju\w*|ola|swiggy|zomato|zepto|blinkit|meesho|flipkart|paytm|phonepe|razorpay|cred|oyo|unacademy"),
    ("bank", r"banks?|banking|bfsi|nbfcs?|insurers?|insurance|fintech|quant firms?|hdfc|icici|sbi|goldman|citi|jpmorgan|mutual fund"),
    ("make", r"manufactur\w+|factor(?:y|ies)|plants?|auto|automobiles?|tata motors|maruti|mahindra|volkswagen|ford|steel|textiles?|foxconn|semiconductor|engineering|construction"),
    ("air", r"spicejet|indigo|air india|akasa|airlines?|aviation|pilots?|hotels?|hospitality|travel (?:firms?|compan\w+|industry|sector|portals?)|tourism"),
    ("med", r"pharma\w*|hospitals?|healthcare|nurses?|doctors?|medical"),
    ("shop", r"retail\w*|e-?commerce|quick commerce|fmcg|unilever|p&g|nestle|gig workers?|delivery"),
    ("media", r"media|broadcast\w*|newspaper|telecom|airtel|jio|vodafone|disney|warner|advertis\w+"),
]
# Two reports with the same label that name the same one of these are usually one event.
SAME = r"spicejet|air india|indigo|oracle|microsoft|google|amazon|meta|intel|accenture|tcs|infosys|wipro|cognizant"
KEEP_DAYS = 12
FADE_HOURS = 36
