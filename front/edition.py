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
    ("04:30", "RBI hikes to 6%"),
    ("06:30", "Kospi closes −5%"),
    ("13:30", "US jobs report"),
    ("14:00", "Chess Game 9"),
    ("21:00", "Wall Street closes lower"),
]

LEADS = [
    dict(n=1, kicker="UKRAINE · WAR", head="Kyiv mourns 13 killed, then new strikes hit",
         dek="Flags at half-mast for victims of the 2–3 Dec strikes; missiles hit again on Friday night.",
         why="Third day of strikes on Kyiv.",
         src="Kyiv city admin · Reuters", pill="CONFIRMED", tag="DAY OF MOURNING", art="mourning", at=(30.5, 50.4)),
    dict(n=2, kicker="MARKETS · TECH", head="Chip stocks crash: Nvidia −7.8%, Kospi −5.01%",
         dek="WSJ: OpenAI's sales stalled near $50bn a year, about 20% under plan.",
         why="Chip makers fell worldwide.",
         src="Korea Exchange · WSJ · Reuters", pill="CONFIRMED", tag="SEOUL · TOKYO · NEW YORK", art="rout", at=(127.0, 37.5)),
    dict(n=3, kicker="UNITED STATES · JOBS", head="US payrolls shrink by 6,000 in November",
         dek="Economists expected about +86,000; the jobless rate dipped to 4.0%.",
         why="The Fed meets next week.",
         src="BLS · Reuters · CNBC", pill="OFFICIAL", tag="−6,000 JOBS", art="payrolls", at=(-77.0, 38.9)),
]

CARDS = [
    dict(n=4, kicker="INDIA · ECONOMY", head="India hikes key rate half a point to 6%",
         src="RBI · Business Standard", pill="OFFICIAL", art="bank", at=(72.9, 19.1)),
    dict(n=5, kicker="IRAN · HORMUZ", head="Guards say 3 tankers hit sea mines",
         src="IRGC via Reuters", pill="CLAIM", art="tanker", at=(56.3, 26.6)),
    dict(n=6, kicker="INDONESIA · PAPUA", head="Police: week of unrest killed 62",
         src="Police · AP", pill="OFFICIAL", art="papua", at=(138.9, -4.1)),
    dict(n=7, kicker="TUNISIA · MIGRATION", head="Boat sinks off Mahdia: 23 dead",
         src="Prosecutor · AFP", pill="CONFIRMED", art="boat", at=(11.1, 35.5)),
    dict(n=8, kicker="N. KOREA · CHINA", head="Kim home by train after China state visit",
         src="KCNA · Reuters", pill="OFFICIAL", art="train", at=(125.8, 39.0)),
    dict(n=9, kicker="USA · JUSTICE", head="Bolton gets 6 months over classified notes",
         src="CNN · NPR", pill="CONFIRMED", art="cell", at=(-76.9, 39.0)),
    dict(n=10, kicker="ITALY · LABOUR", head="24-hour general strike halts trains",
         src="Transport ministry", pill="CONFIRMED", art="strike", at=(12.5, 41.9)),
    dict(n=11, kicker="AUSTRALIA · HEAT", head="Western Sydney tops 41°C; fire bans",
         src="BoM · Guardian", pill="CONFIRMED", art="heat", at=(150.7, -33.8)),
    dict(n=12, kicker="S. KOREA · COURTS", head="Appeal cuts Yoon drone term to 23 years",
         src="Yonhap · Reuters", pill="OFFICIAL", art="gavel", at=(127.0, 36.0)),
    dict(n=13, kicker="RUSSIA · SAROV", head="Blast at nuclear-city plant kills 5",
         src="AP · Reuters", pill="REPORTED", art="blast", at=(43.3, 54.9)),
    dict(n=14, kicker="SOUTH AMERICA · TRADE", head="Argentina's Milei takes Mercosur chair",
         src="Reuters · MercoPress", pill="CONFIRMED", art="summit", at=(-56.2, -34.9)),
    dict(n=15, kicker="LEBANON · BEIRUT", head="Hezbollah 'day of rage': army holds 13",
         src="Lebanese army · AFP", pill="CONFIRMED", art="crowd", at=(35.5, 33.9)),
]

ALSO = [
    ("PHILIPPINES", "VP Sara Duterte testifies", "Inquirer"),
    ("CHESS", "Game 9 drawn; Sindarov 5½–3½", "FIDE"),
    ("FAITH", "Hanukkah begins at sundown", "Hebcal"),
    ("CANADA", "Jobs +23,900; jobless 6.4%", "StatCan"),
    ("OECD", "World growth view up to 3.2%", "OECD"),
    ("PARIS", "40 nations target shadow fleet", "Reuters"),
    ("SAUDI", "Houthi missile shot down", "SPA"),
    ("PAKISTAN", "Offers to host US–Iran talks", "Reuters"),
    ("GAZA", "Girl, 3, killed by Israeli fire", "Reported"),
    ("DR CONGO", "Army: drones killed 12", "Claim"),
    ("MADAGASCAR", "Warrant for ex-leader Rajoelina", "Reuters"),
    ("UGANDA", "Requiem for singer Chameleone", "Monitor"),
    ("GAMBIA", "Vote eve: Barrow seeks 3rd term", "AFP"),
    ("COLOMBIA", "3 held over Cali radio bombings", "Reuters"),
    ("TAIWAN", "TSMC pledges $100bn more in US", "Reuters"),
    ("SPACE", "Falcon 9 lifts CHORUS satellites", "SpaceX"),
    ("SYRIA", "Israel says it killed 6 gunmen", "IDF"),
    ("CRICKET", "Italy beat Nepal in first ODI", "ICC"),
]

DATE_CHECK = "Left out as 3 Dec news: González in Caracas · Kyiv mall strike."
