"""Which headlines belong where on Exam Khabar. See engine/README.md for what each name means."""

SECTIONS = [
    ("upsc", r"upsc|civil services (?:exam|mains|prelims|result)|ias exam|nda(?= (?:\d|exam|i\b|ii\b))|cds|capf|cms exam|ese"),
    ("ssc", r"ssc (?!(?:board|result maharashtra))\w+|ssc|staff selection|cgl|chsl"),
    ("rail", r"rrbs?|rrc|railways? (?:recruit\w*|jobs?|exam|board|group)|rrb ntpc|loco pilot|rpf"),
    ("bank", r"ibps|sbi (?:po|clerk|cbo|so|recruit\w*|junior)|rbi (?:grade|assistant|recruit\w*)|nabard|lic (?:aao|ado|hfl)|bank (?:po|clerk|jobs?|recruit\w*)|(?:bank|pnb|canara|union bank|bob|insurance) (?:\w+ ){0,3}(?:recruit\w*|vacanc\w*|apprentice\w*)"),
    ("teach", r"ctet|\w*tet|ugc[- ]?net|csir[- ]?net|kvs|nvs|teachers?(?=.*(?:recruit|exam|vacanc|posts|eligib|result))|b\.?ed|dsssb|set exam"),
    ("defence", r"police (?:constable|recruit\w*|si|exam|bharti|sub)|constables?|agniveer|agnipath|afcat|indian (?:army|navy|air force)(?=.*(?:recruit|apply|exam|vacanc|posts))|bsf|crpf|cisf|itbp|ssb|drdo|coast guard|sainik|rimc"),
    ("med", r"neet\w*|mbbs|bds|nmc|mcc|aiims|ini[- ]?cet|fmge|medical (?:seats?|colleges?|counselling|admissions?)|nursing|ayush|pharmacy"),
    ("eng", r"jee|jee (?:main|advanced)|gate \d*|bitsat|viteee|iits?|nits?|josaa|engineering|mht[- ]?cet|kcet|wbjee|comedk|eamcet|eapcet|polytechnic"),
    ("college", r"cuet\w*|cat \d*|xat|c?mat|snap|clat|ailet|nta|ca (?:final|inter|foundation|may|january|exam)|icai|cs (?:executive|professional)|icsi|cma|ugc|universit(?:y|ies)|admissions?|iims?|mba|phd|colleges?|du|jnu|ignou|law entrance|nift|nid"),
    ("board", r"cbse|cisce|icse|isc|nios|board exams?|class (?:10|12|x|xii|9|11)|(?:10th|12th)|bseb|upmsp|up board|bihar board|matric\w*|hsc|sslc|datesheet|half-yearly|school exams?"),
    ("jobs", r"recruitment|vacanc(?:y|ies)|\d[\d,]* posts?(?!-)|apprentic\w*|sarkari|govt jobs?|\w*psc|patwari|psu|isro|barc|ongc|ntpc|nlc|bhel|hal|esic|epfo|fci|high court (?:assistant|clerk)|group [abcd]|je|assistant (?:engineer|professor)"),
]
# Success stories and puzzles. These are counted and thrown away.
BIN = r"""
    ^meet|success story|toppers?(?! list)|air[- ]?\d+|cracked|cracks|inspiring|motivational|^who is|quit(?:s)? (?:\w+ ){0,3}job|brain teaser|optical illusion|puzzles?|quiz|iq test|quote of the day|thought of the day|
    highest package|lands ₹|crore job offer|daughter of|son of|celebrity|alma mater"""
NOISE = r"""
    live(?: updates?)?|photos?|suicide|dies|dead|death|killed|murder|assault\w*|rape\w*|beat\w*|sexual|harass\w*|protests?|marks? anniversary|school assembly|news headlines|holidays?|school closed|schools? (?:closed|shut|timings?)|winter (?:break|vacation)|
    us|uk|canada|australia\w*|harvard|stanford|oxford|mit|h-1b|trump|visa|abroad|homeschool\w*|podcast|essay|speech|deportation|green card|alum\w*|bjp|congress|ministers?|cm|pm|scams?|sit|arrest\w*|caught|impersonat\w*|polls?|elections?|mourn|crash|slaps|mega-ptm|seat[- ]sharing|aspirants in|anxiety|divided|refunded|leak|campus (?:hiring|recruitment|placements?)|recruitment (?:gaps|row)|bus|applauds|alleges|cheating|acquits"""
CARD = r"admit cards?|hall tickets?|city (?:intimation )?slips?|call letters?|exam city|e-admit"
RESULT = r"results?|answer keys?|cut-?offs?|merit list|score ?cards?|scores|selection list|final list|response sheets?|toppers list|percentile|seat allotment|allotment"
APPLY = r"registrations?|regist\w+|apply|application\w*|last date|deadline|correction window|notification|recruitment|vacanc\w+|posts?|begins?|counselling|admissions? (?:open|begin)"
DATES = r"exam dates?|dates announced|datesheet|date sheet|schedules?|time ?table|calendar|postpon\w*|resched\w*|exam pattern|syllabus|pattern|scheme|shifts|shift (?:\d|timings?)|exam (?:on|from|to)"
OTHER_KIND = None  # a headline that is none of these is left out
KINDS = [("card", CARD), ("result", RESULT), ("apply", APPLY), ("dates", DATES)]
WEIGHT = {"card": 4, "result": 3, "apply": 4, "dates": 3}
# Two reports with the same label that name the same one of these are usually one event.
SAME = r"""
    rrb (?:je|ntpc|alp|technician|group d)|ssc (?:cgl|chsl|mts|gd|je|cpo)|upsc cms|nda|cds|capf|afcat|agniveer|ibps (?:po|clerk|so|rrb)|sbi (?:po|clerk|cbo)|rbi (?:grade b|assistant)|ctet|ugc[- ]net|csir[- ]net|
    neet (?:ug|pg|mds|ss)|fmge|jee main|jee advanced|gate|bitsat|cuet (?:ug|pg)|cat|xat|cmat|clat|ailet|icai|icsi|rpsc ras"""
LAST_DATE = True
KEEP_DAYS = 10
FADE_HOURS = 30
PER_SECTION = 10
PER_SOURCE = 6
