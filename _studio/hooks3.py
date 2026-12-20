"""Per case settings for build3.py: the opening line (taken from a source) and the places that get a satellite fly-in."""
HOOKS = {
    "002": dict(page="bbc_jerry", rects=[[266, 541, 381, 22]], pub="BBC NEWS  ·  29 June 2020",
                quote="“I destroyed all their lives.”", who="Joseph DeAngelo, alone in an interview room, as reported by prosecutors"),
    "003": dict(page="cnn_church", rects=[[199, 540, 264, 18]], pub="CNN  ·  18 August 2005",
                quote="He was the president of his church.", who="Dennis Rader, at the time of his arrest as the BTK killer"),
    "004": dict(page="bbc_30", rects=[[497, 517, 201, 21], [174, 542, 262, 21]], pub="BBC NEWS  ·  2026",
                quote="“Linked to at least 30 murders.”", who="Ted Bundy, across the United States"),
    "005": dict(page="cnn_hook", rects=[[179, 540, 369, 18], [138, 558, 52, 18]], pub="CNN  ·  5 November 2003",
                quote="“I killed so many women, I have a hard time keeping them straight.”", who="Gary Ridgway, in his statement to the court"),
    "006": dict(page="lamag_hook", rects=[[245, 540, 199, 24]], pub="LOS ANGELES MAGAZINE  ·  15 May 2017",
                quote="“He looked right at me.”", who="James Romero, 13, the night he saw the Night Stalker"),
}
# (text at the start of the narration line to cover, number of lines, map scene)
MAPS = {
    "002": [
        ("April the sixth, 2001.", 1, dict(focus="sacramento", zoom=8.2, pins=[["sacramento", "California", "April 6, 2001", False]])),
        ("Joseph James DeAngelo Junior was born", 1, dict(focus="bath", pins=[["bath", "Bath, New York", "born 1945", False]])),
        ("The family later settled near Sacramento", 1, dict(focus="sacramento", from_="bath", pins=[["sacramento", "Sacramento", "the family moves west", False]])),
    ],
    "003": [
        ("February 2005. A small purple", 1, dict(focus="wichita", pins=[["wichita", "Wichita, Kansas", "February 2005", False]])),
        ("He grew up in Wichita.", 1, dict(focus="wichita", zoom=11.0, pins=[["wichita", "Wichita", "where he grew up", False]])),
        ("In 1991 he became a dogcatcher", 1, dict(focus="parkcity", from_="wichita", zoom=11.0, pins=[["wichita", "Wichita", "", True], ["parkcity", "Park City", "1991: compliance officer", False]])),
    ],
    "004": [
        ("July 1974. A warm Sunday", 1, dict(focus="sammamish", pins=[["sammamish", "Lake Sammamish", "outside Seattle, July 1974", False]])),
        ("Theodore Robert Cowell was born", 1, dict(focus="burlington", pins=[["burlington", "Burlington, Vermont", "born 1946", False]])),
        ("In 1950, Louise moved", 1, dict(focus="tacoma", from_="burlington", pins=[["tacoma", "Tacoma, Washington", "1950", False]])),
        ("In January 1974, a young university student", 1, dict(focus="seattle", pins=[["seattle", "Seattle", "January 1974", False]])),
        ("In September 1974, Bundy moved", 1, dict(focus="saltlake", from_="seattle", pins=[["seattle", "Seattle", "", True], ["saltlake", "Salt Lake City", "September 1974", False]])),
        ("In early 1975, the disappearances", 1, dict(focus="aspen", from_="saltlake", zoom=9.6, pins=[["saltlake", "Salt Lake City", "", True], ["aspen", "Colorado", "early 1975", False]])),
        ("In early January 1978, he arrived", 1, dict(focus="tallahassee", from_="aspen", pins=[["tallahassee", "Tallahassee, Florida", "January 1978", False]])),
        ("Three weeks later, on February", 1, dict(focus="lakecity", from_="tallahassee", pins=[["tallahassee", "Tallahassee", "", True], ["lakecity", "Lake City", "February 9, 1978", False]])),
    ],
    "005": [
        ("August 1982. A man on a raft", 1, dict(focus="kent", pins=[["kent", "Green River, Kent", "August 1982", False]])),
        ("Gary Ridgway was born on", 1, dict(focus="saltlake", pins=[["saltlake", "Salt Lake City", "born 1949", False]])),
        ("The family moved to the area south", 1, dict(focus="seatac", from_="saltlake", pins=[["seatac", "South of Seattle", "near the airport", False]])),
        ("Back home, he took a job", 1, dict(focus="renton", from_="seatac", zoom=11.0, pins=[["renton", "Renton", "Kenworth truck factory", False]])),
        ("Near Seattle's airport ran", 1, dict(focus="seatac", zoom=11.2, pins=[["seatac", "The Strip", "Pacific Highway South", False]])),
        ("On July the fifteenth, 1982", 1, dict(focus="kent", from_="seatac", zoom=11.2, pins=[["seatac", "The Strip", "", True], ["kent", "Kent", "July 15, 1982", False]])),
        ("Ridgway is held at", 1, dict(focus="wallawalla", from_="seattle", pins=[["wallawalla", "Walla Walla", "Washington State Penitentiary", False]])),
    ],
    "006": [
        ("Saturday, August the thirty-first, 1985.", 1, dict(focus="boyleheights", zoom=10.4, pins=[["boyleheights", "East Los Angeles", "August 31, 1985", False]])),
        ("Ricardo Leyva Muñoz Ramirez was born", 1, dict(focus="elpaso", pins=[["elpaso", "El Paso, Texas", "born 1960", False]])),
        ("In 1982, at twenty-two, he moved", 1, dict(focus="losangeles", from_="elpaso", pins=[["elpaso", "El Paso", "", True], ["losangeles", "Los Angeles", "1982", False]])),
        ("On March the seventeenth, 1985, he waited", 1, dict(focus="rosemead", zoom=11.0, pins=[["rosemead", "Rosemead", "March 17, 1985", False]])),
        ("Then he went north. On August the eighteenth", 1, dict(focus="sanfrancisco", from_="losangeles", pins=[["losangeles", "Los Angeles", "", True], ["sanfrancisco", "San Francisco", "August 18, 1985", False]])),
        ("On August the twenty-fourth, he drove", 1, dict(focus="missionviejo", from_="losangeles", zoom=10.8, pins=[["losangeles", "Los Angeles", "", True], ["missionviejo", "Mission Viejo", "August 24, 1985", False]])),
        ("On August the thirtieth, Ramirez took a bus", 1, dict(focus="tucson", from_="losangeles", pins=[["losangeles", "Los Angeles", "", True], ["tucson", "Tucson, Arizona", "August 30, 1985", False]])),
    ],
}

# case 007 (from 007_USA_Jeffrey_Dahmer/video/hooks_entry.json)
HOOKS["007"] = dict(page='fbi_handcuff', rects=[[107.0625, 540.0, 385.90625, 20]], pub='FBI  ·  SERIAL KILLERS, PART 7', quote='“A handcuff could be seen dangling from his wrist.”', who="The FBI's account of the night Jeffrey Dahmer was caught, July 22, 1991")
MAPS["007"] = [
    ('Monday, July the twenty-second, 1991.', 1, {'focus': 'milwaukee', 'zoom': 10.8, 'pins': [['milwaukee', 'Milwaukee, Wisconsin', 'July 22, 1991', False]]}),
    ('Jeffrey Lionel Dahmer was born in Milwaukee', 1, {'focus': 'bath', 'from_': 'milwaukee', 'pins': [['milwaukee', 'Milwaukee', 'born 1960', True], ['bath', 'Bath Township, Ohio', '1968', False]]}),
    ('In December 1981, the family sent him', 1, {'focus': 'westallis', 'from_': 'bath', 'zoom': 10.6, 'pins': [['bath', 'Ohio', '', True], ['westallis', 'West Allis', 'December 1981', False]]}),
    ('After that, the killing came faster.', 1, {'focus': 'chicago', 'from_': 'milwaukee', 'zoom': 8.4, 'pins': [['milwaukee', 'Milwaukee', '', True], ['chicago', 'Chicago', 'June 30, 1991', False]]}),
    ('Dahmer went to the Columbia Correctional Institution', 1, {'focus': 'portage', 'from_': 'milwaukee', 'zoom': 9.0, 'pins': [['milwaukee', 'Milwaukee', '', True], ['portage', 'Portage, Wisconsin', '1992 to 1994', False]]}),
]

# case 008 (John Wayne Gacy)
HOOKS["008"] = dict(page='time_hook', rects=[[347.734375, 540.0, 296.859375, 16]], pub='TIME  ·  8 January 1979', quote='“I’ve got to talk to a contractor about a summer job…”', who="Robert Piest, 15, to his mother at Nisson Pharmacy, December 11, 1978, as reported by TIME")
MAPS["008"] = [
    ('Monday, December the eleventh, 1978.', 1, {'focus': 'desplaines', 'zoom': 10.8, 'pins': [['desplaines', 'Des Plaines, Illinois', 'December 11, 1978', False]]}),
    ('John Wayne Gacy was born in Chicago', 1, {'focus': 'chicago', 'from_': 'desplaines', 'zoom': 9.4, 'pins': [['desplaines', 'Des Plaines', '', True], ['chicago', 'Chicago', 'born 1942', False]]}),
    ('In 1966 the couple moved to Waterloo, Iowa', 1, {'focus': 'waterloo', 'from_': 'chicago', 'pins': [['chicago', 'Chicago', '', True], ['waterloo', 'Waterloo, Iowa', '1966', False]]}),
    ("With his mother's help, he bought a ranch-style house", 1, {'focus': 'norwood', 'from_': 'waterloo', 'zoom': 10.8, 'pins': [['waterloo', 'Iowa', '', True], ['norwood', 'Norwood Park Township', '1971', False]]}),
    ('On April the ninth, 1979, a man walking a towpath', 1, {'focus': 'grundy', 'from_': 'norwood', 'zoom': 9.6, 'pins': [['norwood', 'Gacy\'s house', '', True], ['grundy', 'Des Plaines River, Grundy County', 'April 9, 1979', False]]}),
    ('He was executed by lethal injection at Stateville', 1, {'focus': 'statevillemap', 'from_': 'grundy', 'zoom': 10.2, 'pins': [['grundy', 'Grundy County', '', True], ['statevillemap', 'Stateville prison, Crest Hill', 'May 10, 1994', False]]}),
]

# case 009 (from 009_USA_David_Berkowitz/video/hooks_entry.json)
HOOKS["009"] = {'page': 'ap_keenan', 'rects': [[65.578125, 540.0, 146.59375, 19]], 'pub': 'ASSOCIATED PRESS  ·  20 September 2019', 'quote': '“I am the Son of Sam.”', 'who': 'David Berkowitz to Chief of Detectives John Keenan, August 1977'}
MAPS["009"] = [('Wednesday, August the tenth, 1977.', 1, {'focus': 'yonkers', 'zoom': 11.0, 'pins': [['yonkers', 'Pine Street, Yonkers', 'August 10, 1977', False]]}), ('July the twenty-ninth, 1976, at about ten past one', 1, {'focus': 'pelhambay', 'from_': 'yonkers', 'zoom': 11.2, 'pins': [['yonkers', 'Yonkers', '', True], ['pelhambay', 'Pelham Bay, the Bronx', 'July 29, 1976', False]]}), ('Three months later, in Flushing, Queens', 1, {'focus': 'flushing', 'from_': 'pelhambay', 'zoom': 11.0, 'pins': [['pelhambay', 'Pelham Bay', '', True], ['flushing', 'Flushing, Queens', 'October 23, 1976', False]]}), ('On January the thirtieth, 1977, Christine Freund', 1, {'focus': 'foresthills', 'from_': 'flushing', 'zoom': 11.2, 'pins': [['flushing', 'Flushing', '', True], ['foresthills', 'Forest Hills, Queens', 'January 30, 1977', False]]}), ('Early on July the thirty-first, Stacy Moskowitz', 1, {'focus': 'bathbeach', 'from_': 'bayside', 'zoom': 10.6, 'pins': [['bayside', 'Bayside', '', True], ['bathbeach', 'Bath Beach, Brooklyn', 'July 31, 1977', False]]}), ('On August the ninth, Detective James Justis', 1, {'focus': 'yonkers', 'from_': 'bathbeach', 'zoom': 10.2, 'pins': [['bathbeach', 'Brooklyn', '', True], ['yonkers', 'Yonkers', 'August 9, 1977', False]]})]

# case 010 (Edmund Kemper)
HOOKS["010"] = dict(page='bio_biged', rects=[[233.765625, 540.0, 427.953125, 23], [71, 568.796875, 185.265625, 23]], pub='BIOGRAPHY.COM', quote='“At first, they did not believe that the guy they knew as ‘Big Ed’ was a killer.”', who="Biography.com, on the telephone call from Pueblo, Colorado, April 1973")
MAPS["010"] = [
    ('April, 1973. A phone booth in Pueblo, Colorado', 1, {'focus': 'pueblo', 'zoom': 10.6, 'pins': [['pueblo', 'Pueblo, Colorado', 'April 1973', False]]}),
    ('Edmund Emil Kemper the Third was born in Burbank', 1, {'focus': 'burbank', 'from_': 'pueblo', 'zoom': 10.4, 'pins': [['burbank', 'Burbank, California', 'born 1948', False]]}),
    ('At fourteen, he ran away to his father', 1, {'focus': 'northfork', 'from_': 'burbank', 'zoom': 9.6, 'pins': [['burbank', 'Burbank', '', True], ['northfork', 'North Fork, California', '1964', False]]}),
    ('Court psychiatrists decided that he was a paranoid schizophrenic.', 1, {'focus': 'atascadero', 'from_': 'northfork', 'zoom': 9.6, 'pins': [['northfork', 'North Fork', '', True], ['atascadero', 'Atascadero State Hospital', '1964 to 1969', False]]}),
    ('On December the eighteenth, 1969, his twenty-first birthday', 1, {'focus': 'aptos', 'from_': 'atascadero', 'zoom': 10.2, 'pins': [['atascadero', 'Atascadero', '', True], ['aptos', 'Aptos, near Santa Cruz', 'December 1969', False]]}),
    ('May the seventh, 1972. In Berkeley', 1, {'focus': 'berkeley', 'from_': 'aptos', 'zoom': 9.4, 'pins': [['aptos', 'Aptos', '', True], ['berkeley', 'Berkeley', 'May 7, 1972', False]]}),
    ("Then he took Hallett's car", 1, {'focus': 'pueblo', 'from_': 'aptos', 'zoom': 6.2, 'pins': [['aptos', 'Aptos', 'April 21, 1973', True], ['pueblo', 'Pueblo, Colorado', 'more than 1,000 miles', False]]}),
    ('He was sent to the California Medical Facility', 1, {'focus': 'vacaville', 'from_': 'pueblo', 'zoom': 10.0, 'pins': [['pueblo', 'Pueblo', '', True], ['vacaville', 'Vacaville, California', 'since 1973', False]]}),
]

# case 011 (Aileen Wuornos)
HOOKS["011"] = dict(page='clark_jail', rects=[[892.03125, 540, 198.34375, 17], [8, 558, 22.21875, 17]], pub='CLARK COUNTY PROSECUTOR  ·  WUORNOS #805', quote='“Listen, if I have to confess, I will.”', who="Aileen Wuornos, to Tyria Moore on a recorded jail call, January 1991")
MAPS["011"] = [
    ('January, 1991. A county jail in Florida.', 1, {'focus': 'daytona', 'zoom': 9.6, 'pins': [['daytona', 'Volusia County, Florida', 'January 1991', False]]}),
    ('Aileen Carol Pittman was born on February', 1, {'focus': 'troymi', 'from_': 'daytona', 'zoom': 9.6, 'pins': [['daytona', 'Florida', '', True], ['troymi', 'Rochester and Troy, Michigan', 'born 1956', False]]}),
    ('In 1986, in a bar in Daytona Beach', 1, {'focus': 'daytona', 'from_': 'troymi', 'zoom': 10.2, 'pins': [['troymi', 'Michigan', '', True], ['daytona', 'Daytona Beach', '1986', False]]}),
    ('Six months passed.', 1, {'focus': 'ocala', 'from_': 'daytona', 'zoom': 7.6, 'pins': [['daytona', 'Daytona Beach', 'Mallory, 1989', True], ['ocala', 'Central Florida', '1990', False]]}),
    ('On July the fourth, a Pontiac ran off a road', 1, {'focus': 'orangesprings', 'from_': 'ocala', 'zoom': 10.8, 'pins': [['orangesprings', 'Orange Springs, Marion County', 'July 4, 1990', False]]}),
    ('On January the ninth, 1991, undercover officers', 1, {'focus': 'portorange', 'from_': 'orangesprings', 'zoom': 10.8, 'pins': [['orangesprings', 'Orange Springs', '', True], ['portorange', 'Port Orange', 'January 9, 1991', False]]}),
    ('Wuornos was tried first for the murder of Richard Mallory', 1, {'focus': 'deland', 'from_': 'portorange', 'zoom': 10.8, 'pins': [['portorange', 'Port Orange', '', True], ['deland', 'DeLand, Volusia County', 'January 1992', False]]}),
    ('On the morning of October the ninth, 2002', 1, {'focus': 'starke', 'from_': 'deland', 'zoom': 9.8, 'pins': [['deland', 'DeLand', '', True], ['starke', 'Florida State Prison, Starke', 'October 9, 2002', False]]}),
]
