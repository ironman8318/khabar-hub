"""Which headlines belong where on Health Khabar. See engine/README.md for what each name means."""

SECTIONS = [
    ("outbreak", r"outbreaks?|flu|influenza|h\dn\d|dengue|malaria|chikungunya|nipah|mers|covid(?:-19)?|coronavirus|measles|polio|tb|tuberculosis|cholera|typhoid|hepatitis|rabies|zika|scrub typhus|leptospirosis|japanese encephalitis|gbs|virus|viral fever|infections?|epidemic|pandemic|water-?borne"),
    ("cancer", r"cancers?|tumou?rs?|oncolog\w+|leukaemia|leukemia|lymphoma|chemotherapy|car-t"),
    ("women", r"pregnan\w+|maternal|maternity|pcos|pmos|menstru\w+|period (?:leave|products|pain)|menopaus\w+|cervical|hpv|ivf|abortion|gynaec\w+|sanitary (?:pads?|napkins?)|surrogacy|anaemia|c-sections?|caesarean|oocyte|termination of"),
    ("kids", r"newborns?|infants?|baby (?:deaths?|swap|food)|babies|paediatric\w*|pediatric\w*|immuni[sz]ation|child(?:ren)?(?:['’]s)? (?:health|vaccin\w*|nutrition|hospital|obesity|deaths?|digital safety|sleep)|(?=.*child).*\b(?:hospital|vaccine|cough syrup|disease|malnutrition|doctors?)|midday meals?|adolescents?"),
    ("heart", r"(?<!in the )heart|cardiac|cardio\w*|blood pressure|hypertension|strokes?|cholesterol|diabet\w+|blood sugar|insulin|obesity|kidneys?|liver"),
    ("mental", r"mental (?:health|illness)|depress(?:ion|ed)|anxiety|autis\w+|adhd|dementia|alzheimer\w*|parkinson\w*|epilepsy|ptsd|psychiatr\w+|de-?addiction|addiction|tele-?manas|bipolar"),
    ("food", r"fssai|food (?:safety|poisoning|adulteration|label\w*|regulator|samples?)|adulterat\w+|ultra-processed|bottled water|packaged water|spurious (?:milk|liquor|paneer)|junk food|energy drinks?|warning labels?|trans fats?|contaminat\w+|bromate|coliform"),
    ("medicine", r"cdsco|medicines?|cough syrups?|spurious drugs?|(?:generic|cancer|new|anti-\w+|experimental) drugs?|drug (?:prices?|pricing|regulator|recall|controller|quality|trial)s?|antibiotics?|vaccines?|clinical trials?|pharmac(?:y|ies|ists?)|nppa|jan aushadhi|tablets?|pills?|tamiflu|medical devices?|usfda|us fda"),
    ("care", r"hospitals?|aiims|ayushman|pm-?jay|cghs|esic?|health insurance|cashless|doctors?(?=.*(?:strike|shortage|posts|recruit|safety|law|bill|government|govt))|nmc|health (?:ministry|minister|department|scheme|cards?|centres?|secretary)|pgimer|ambulances?|organ (?:donation|transplant)|transplants?|blood banks?|telemedicine|rare diseases?|homeopath\w*|primary health"),
]
# Miracle foods, "doctor shares 7 tips" lists and beauty advice. These are counted and thrown away.
BIN = r"""
    (?:doctors?|surgeon|paediatrician|dermatologist|nutritionist|dietician|dietitian|trainer|coach|\w+ologists?|expert) (?:\w+ ){0,2}?(?:shares?|lists?|explains?|reveals?|debunks?|answers?|recommends?|warns?|suggests?)|
    superfoods?|detox|home remed(?:y|ies)|hacks?|miracle|weight[- ]loss|los(?:e|ing) weight|belly fat|diet (?:plan|chart|tips)|gut-friendly|protein (?:habit|shake|cookies)|benefits of|good for you|boosts?|
    \d+ (?:[\w-]+ ){0,4}(?:habits?|foods?|ways|signs|tips|benefits|reasons|myths|drinks|fruits|exercises|things|questions|mistakes|teas|seeds)|hair|skin ?care|glow\w*|moisturi\w+|wrinkles|yoga (?:poses?|asanas?)|
    ayurved\w+|herbs?|horoscope|celebrit(?:y|ies)|actor|actress|secret|what to eat|should you (?:eat|drink|oil)|natural(?:ly)?|pediasure"""
NOISE = r"""
    live(?: updates?)?|warns youth|watch|quiz|podcast|photos?|nhs|england|uk|britain|scotland|shares?|stake|ipo|nifty|acquires?|bernstein|raises|q[1-4]|(?:₹|rs\.?) ?[\d,.k]+ ?(?:cr|crore|lakh|l)|capex|revenue|murder\w*|killed|suicide|
    rape\w*|assault\w*|shot|arrested|accident|crash|mowed down|bribe|dog|tiger|election|polls|cricket|film|opinion|clat|aspirants|graduates|convocation|nasa|spacex|hubble|apology|slogans?|jihad|prohibition|action-taken|defamatory|child marriage|acquisition"""
# A lobby that "warns of delays" is not a health warning.
ALERT = r"outbreaks?|warn\w*(?! of delays)|recall\w*|unsafe|spurious|contaminat\w+|adulterat\w+|alert|(?:new|fresh|\d+) cases?|cases? (?:rise|report\w*|confirmed)|(?<!lower )(?<!fewer )(?<!['’]s )deaths?(?! (?:fall|drop|decline)s?)|dies|died|non-compliant|spreads?|surge|high-?risk|banned|bans?|poisoning"
# A name after a colon only says who gave a figure: "Cancer cases rose 9.3%: Centre".
RULE = r"(?<!: )(?:govt|government(?! facilities)|(?<!care )(?<!research )centre(?! attributes)|nadda|minister|ministry|cdsco)|court|(?<!moves )hc|sc|rules?(?! out)|schemes?|bill|law|polic(?:y|ies)|approv\w+|nod|regulat\w+|notif\w+|orders?|cancels?|curbs|fssai|nmc|extends|launch\w*|commission(?!er)\w*|opens?|begin"
STUDY = r"study|research\w*(?! cent(?:re|er))|lancet|icmr(?! research cent)|trials?|survey|scientists?|(?<!seeks )report|finds?|found|data(?! exclusivity)|breakthrough|new hope"
EXPLAIN = r"explained|what|how|why|symptoms|should you|can(?!['’]t)(?! reopen)|is|are|need to know|here['’]s"
COURT = r"(?:supreme court|high court|sc|hc) (?:questions?|directs?|orders?|refuses|rejects|sets aside|allows)"  # a court asking about trials is not research
KINDS = [("alert", ALERT), ("rule", COURT), ("explain", EXPLAIN), ("study", STUDY), ("rule", RULE)]
WEIGHT = {"alert": 4, "rule": 2, "explain": 2, "study": 1}
KEEP_DAYS = 10
FADE_HOURS = 24
PER_SECTION = 8
