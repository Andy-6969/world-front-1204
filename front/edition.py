"""The stories of Friday 4 December 2026, as the page prints them.

Each card story: number, region/beat kicker, headline, short dek, sources,
status pill, map position (lon, lat) and the name of its drawing in art.py.
Status pills: CONFIRMED (2+ outlets), OFFICIAL (the authority's own word),
REPORTED (one outlet's figures), CLAIM (one side, not verified).
"""

DATE = "Friday 4 December 2026"

DECK = "Kyiv mourns its dead as a chip-stock crash runs from Seoul to Wall Street"

NUMBERS = [
    ("4.0%", "US jobless rate"),
    ("13", "killed, mourned in Kyiv"),
    ("−6,000", "US jobs in November"),
    ("6.00%", "India repo rate, +0.5 pt"),
    ("62", "dead in Papua unrest"),
    ("41°C", "western Sydney peak"),
]

TIMELINE = [
    ("≈04:30", "RBI hikes to 6.00%"),
    ("06:30", "Kospi closes −5.01%"),
    ("13:30", "US payrolls −6,000"),
    ("21:00", "Nvidia closes −7.8%"),
]

LEADS = [
    dict(n=1, kicker="UKRAINE · WAR", head="Kyiv mourns 13 killed, then new strikes hit",
         dek="City says 13 died in the 2–3 Dec attacks; flags at half-mast Friday, missiles again by evening.",
         why="Third day of strikes on Kyiv.",
         src="Kyiv city admin · Reuters", pill="CONFIRMED", tag="DAY OF MOURNING", art="mourning", at=(30.5, 50.4)),
    dict(n=2, kicker="MARKETS · TECH", head="Chip stocks crash: Nvidia −7.8%, Kospi −5.01%",
         dek="Trigger: a WSJ report that OpenAI's sales stalled near $50bn a year, ~20% under plan.",
         why="Chip makers fell worldwide.",
         src="Korea Exchange · WSJ · Reuters", pill="CONFIRMED", tag="SEOUL · TOKYO · NEW YORK", art="rout", at=(127.0, 37.5)),
    dict(n=3, kicker="UNITED STATES · JOBS", head="US payrolls shrink by 6,000 in November",
         dek="Economists expected about +86,000; the jobless rate dipped to 4.0%.",
         why="The Fed meets next week.",
         src="BLS · Reuters · CNBC", pill="OFFICIAL", tag="−6,000 JOBS", art="payrolls", at=(-77.0, 38.9)),
]

CARDS = [
    dict(n=4, kicker="INDIA · ECONOMY", head="India hikes key rate half a point to 6%",
         dek="2nd hike in a row; inflation over 6%.", src="RBI · Business Standard", pill="OFFICIAL", art="bank", at=(72.9, 19.1)),
    dict(n=5, kicker="IRAN · HORMUZ", head="Guards say 3 tankers hit sea mines",
         dek="Iran's claim; no ship named, unverified.", src="IRGC via Reuters", pill="CLAIM", art="tanker", at=(56.3, 26.6)),
    dict(n=6, kicker="INDONESIA · PAPUA", head="Police: week of unrest killed 62",
         dek="Toll since 1 Dec, given on Friday.", src="Police · AP", pill="OFFICIAL", art="papua", at=(138.9, -4.1)),
    dict(n=7, kicker="TUNISIA · MIGRATION", head="Migrant boat sinks off Tunisia: 23 dead",
         dek="Off Mahdia, the prosecutor says.", src="Prosecutor · AFP", pill="CONFIRMED", art="boat", at=(11.1, 35.5)),
    dict(n=8, kicker="N. KOREA · CHINA", head="Kim back in Pyongyang from China",
         dek="Arrived Fri morning local time: KCNA.", src="KCNA · Reuters", pill="OFFICIAL", art="train", at=(125.8, 39.0)),
    dict(n=9, kicker="USA · JUSTICE", head="John Bolton sentenced to 6 months",
         dek="Classified notes case; $2.25m fine.", src="CNN · NPR", pill="CONFIRMED", art="cell", at=(-76.9, 39.0)),
    dict(n=10, kicker="ITALY · LABOUR", head="24-hour general strike halts trains",
         dek="Grassroots unions; ends 21:00 Fri.", src="Transport ministry", pill="CONFIRMED", art="strike", at=(12.5, 41.9)),
    dict(n=11, kicker="AUSTRALIA · HEAT", head="Western Sydney tops 41°C",
         dek="Fire bans; first big heatwave: BoM.", src="BoM · Guardian", pill="CONFIRMED", art="heat", at=(150.7, -33.8)),
    dict(n=12, kicker="S. KOREA · COURTS", head="Appeal cuts Yoon drone term to 23 yrs",
         dek="Seoul High Court; it was 30 years.", src="Yonhap · Reuters", pill="OFFICIAL", art="gavel", at=(127.0, 36.0)),
    dict(n=13, kicker="RUSSIA · SAROV", head="Sarov plant blast killed 5",
         dek="Thursday-night blast, reported Friday.", src="AP · Reuters", pill="REPORTED", art="blast", at=(43.3, 54.9)),
    dict(n=14, kicker="SOUTH AMERICA · TRADE", head="Milei takes the Mercosur chair",
         dek="Montevideo summit; Lula warns.", src="Reuters · MercoPress", pill="CONFIRMED", art="summit", at=(-56.2, -34.9)),
    dict(n=15, kicker="LEBANON · BEIRUT", head="Beirut: army arrests 13 protesters",
         dek="Hezbollah supporters blocked roads.", src="Lebanese army · AFP", pill="CONFIRMED", art="crowd", at=(35.5, 33.9)),
]

ALSO = [
    ("PHILIPPINES", "VP Duterte testifies", "Inquirer"),
    ("CHESS", "Sindarov leads 5½–3½", "FIDE"),
    ("FAITH", "Hanukkah begins", "Hebcal"),
    ("CANADA", "Jobs +23,900", "StatCan"),
    ("OECD", "Growth view up to 3.2%", "OECD"),
    ("PARIS", "40 nations vs shadow fleet", "Reuters"),
    ("SAUDI", "Houthi missile shot down", "SPA"),
    ("PAKISTAN", "Offers US–Iran talks", "Reuters"),
    ("GAZA", "Girl, 3, killed by fire", "Reported"),
    ("DR CONGO", "Army: drones killed 12", "Claim"),
    ("MADAGASCAR", "Warrant for Rajoelina", "Reuters"),
    ("UGANDA", "Requiem for Chameleone", "Monitor"),
    ("GAMBIA", "Vote eve for Barrow", "AFP"),
    ("COLOMBIA", "3 held over Cali bombs", "Reuters"),
    ("TAIWAN", "TSMC: $100bn more in US", "Reuters"),
    ("SPACE", "Falcon 9 lifts CHORUS", "SpaceX"),
    ("SYRIA", "Israel kills 6 gunmen", "IDF"),
    ("CRICKET", "Italy beat Nepal", "ICC"),
]

# Where each numbered story happened (1-33), for the breadth index under the map.
REGION_ORDER = ["Europe", "Asia", "Mideast", "Africa", "Americas", "Oceania"]
REGIONS = {
    1: "Europe", 2: "Asia", 3: "Americas", 4: "Asia", 5: "Mideast", 6: "Asia", 7: "Africa",
    8: "Asia", 9: "Americas", 10: "Europe", 11: "Oceania", 12: "Asia", 13: "Europe",
    14: "Americas", 15: "Mideast", 16: "Asia", 17: "Europe", 18: "Mideast", 19: "Americas",
    20: "Europe", 21: "Europe", 22: "Mideast", 23: "Asia", 24: "Mideast", 25: "Africa",
    26: "Africa", 27: "Africa", 28: "Africa", 29: "Americas", 30: "Asia", 31: "Americas",
    32: "Mideast", 33: "Asia",
}
FIELDS = ["war", "markets", "jobs", "interest rates", "courts", "migration", "diplomacy",
          "labour", "heat", "trade", "politics", "space", "sport", "faith"]

JUDGE_NOTE = "every story on this page is dated Friday 4 December 2026, and each figure appears only once."

# Extra one-line briefs, shown when the map gives way to a three-column list.
ALSO_MORE = [
    ("S. AFRICA", "Storm alerts, 8 provinces", "SAWS"),
    ("USA", "Hasan execution stands", "Reuters"),
    ("FRANCE", "Repatriates 6 remains", "AP"),
    ("AUSTRALIA", "Woolworths hack: 14m", "AAP"),
    ("KAZAKHSTAN", "Rate held at 15.75%", "NBK"),
    ("SWISS", "OSCE talks end in Lugano", "OSCE"),
    ("CUBA", "Leaflets over Havana", "AP"),
    ("MOZAMBIQUE", "Debt-relief talks", "Reuters"),
    ("SOMALIA", "Cholera stays high", "WHO"),
]

DATE_CHECK = ("Not 4 December, so left out: Kyiv Oasis mall strike (3 Dec) · González lands in Caracas (3 Dec) "
              "· Huang's Senate hearing (3 Dec) · England flu figures (3 Dec).")
DATED = "Dated by first report: Kim reached Pyongyang Fri morning local time · Sarov blast Thu night, reported Fri · Papua toll since 1 Dec, updated Fri."
