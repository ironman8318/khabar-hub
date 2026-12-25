"""Which headlines belong where on Scam Khabar. See engine/README.md for what each name means."""

# The headline must be about a trick played on ordinary people.
MUST = r"""
    scam\w*|fraud\w*|cheat(?:ed|ing|s)?|con(?:ned|man|men|artists?)|duped?|dupes|swindl\w+|phish\w*|vishing|smishing|cyber ?(?:crime|crooks?|criminals?|thie(?:f|ves)|fraudsters?|police)\w*|ponzi|
    digital arrests?|sextortion|impersonat\w+|money mules?|mule accounts?|malware|spyware|fake (?:\w+ ){0,3}(?:apps?|calls?|websites?|links?|messages?|sms|officers?|police|jobs?|profiles?|notes?|e-?challans?|offers?|customer care|loans?|trading|lottery|visas?|schemes?|cops?)|
    spoof\w*|spam calls?|juice jacking|deepfakes?|voice cloning|1930|i4c|sanchar saathi|loses (?:rs\.?|₹)"""
SECTIONS = [
    ("calls", r"digital arrests?|(?:fake )?call cent(?:re|er)s?|digitally arrested|(?:fake|posing as|posed as|impersonat\w+)(?=.*(?:police|cbi|ed|customs|officers?|official|cops?|judge|army|nia|trai|crpf|inspector))|courier|parcel|sextortion|extort\w*|video calls?|spam calls?|spoof\w*|phone calls?|call(?:er|ers|s)?|sim|kidnap\w*"),
    ("jobs", r"jobs?|recruit\w*|work[- ]from[- ]home|online tasks?|task(?:-based)?|visas?|abroad|overseas|admissions?|mbbs|medical seats?|cambodia|myanmar|cyber slav\w+|placements?|employment|students?|exams?|internships?|canada|migrat\w+"),
    ("invest", r"invest\w*|trading|traders?|crypto\w*|bitcoin|ponzi|stocks?|shares?|ipo|mlm|doubl\w+|high returns|returns|chit ?funds?|gold|forex|mutual funds?|pyramid|demat|broker\w*|deposit scheme|lottery|gam(?:e|ing)|betting"),
    ("chat", r"whatsapp|telegram|instagram|facebook|snapchat|social media|dating|matrimonial|romance|deepfakes?|voice cloning|ai|links?|apks?|apps?|malware|spyware|friend(?:ship)? request|x account|influencer|wedding invit\w+"),
    ("upi", r"upi|banks?|bank accounts?|accounts?|atm|cards?|credit cards?|debit|otps?|kyc|net ?banking|qr codes?|mules?|rbi|wallets?|phonepe|google pay|paytm|cheques?|loans?|emi|pan|aadhaar|pensioners?|fastag|transfers?"),
    ("shop", r"online shopping|shopping|e-commerce|refunds?|delivery|customer care|websites?|propert(?:y|ies)|flats?|rent\w*|housing|plots?|land|builders?|homebuyers?|electricity|gas|e-?challans?|challans?|travel|hotel|tickets?|darshan|donations?|insurance|olx|car|second-hand|puja|helicopter|used"),
]
# Company, government and political fraud cases, which readers can't protect themselves from.
NOISE = r"""
    live(?: updates?)?|government funds?|postal|tender|excise|liquor|coal|mining|teachers? recruitment scam|school jobs|(?:cr|crore) bank fraud|enforcement directorate|ed (?:attaches|raids|arrests|files|searches)|cbi (?:books|court|files|arrests|raids)|pmla|
    mlas?|mps?|minister|bjp|congress|aap|tmc|former officials?|bank manager|land scam|ration|mgnrega|vote|election|voter|film|actor|actress|cricket\w*|election|tax (?:fraud|evasion)|gst|corporate|insolvency|promoters?|
    sebi (?:order|bars)|audit|embezzl\w+|fugitives?|company officials|loan accounts|cooperative bank|bank of maharashtra|chargesheets|hacking kits|cyber criminals$|ukraine|russian|security testing|heist|hall ticket|fir against|municipal|panchayat|murder|suicide|sec|fbi|u\.s\.|us|uk|china|chinese|australia\w*|korea\w*|quiz|podcast|(?:bank|gold) loan fraud|loan fraud (?:case|probe)|pnb fraud|igst|h-1b|films|jails \d+ \w+ nationals|exam\b(?=.*\bcheating racket)|cheating racket\b(?=.*\bexam)|coloros"""
WARN = r"warn\w*|alerts?|advisor(?:y|ies)|caution\w*|beware|careful|avoid|new (?:rules?|scam|trick|fraud)|red flags?|don['’]t|never|rbi(?! (?:employee|official|officer|staff))|i4c|trai|dot|npci|(?:government|govt)(?! (?:\w+ )?(?:college|school|employee|official|servant)s?)|(?<!call )centre|rules?|block\w*|awareness|surge|rise|rising"
HOW = r"how to|what to do|safe\w*|protect\w*|tips|steps?|explained|explainer|signs|spot|recover|report|refund|check"
CAUGHT = r"(?<!digital )arrest\w*|held|nabbed?|bust\w*|jail\w*|convict\w*|sentenced|racket|crackdown|raids?|gang|detained|kingpin|nab|apprehend\w*|seiz\w+|frozen"
KINDS = [("how", HOW), ("warn", WARN), ("caught", CAUGHT)]
OTHER_KIND = "case"
WEIGHT = {"warn": 4, "how": 4, "case": 1}
KEEP_DAYS = 21
FADE_HOURS = 60
PER_SECTION = 8
