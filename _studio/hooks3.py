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

# case 012 (Israel Keyes)
HOOKS["012"] = dict(page='ktre_lufkin_arrest', rects=[[15, 321.171875, 709.875, 46], [15, 367.359375, 659.625, 46]], pub='KTRE 9 LUFKIN  ·  13 AUGUST 2013',
                    quote='“Believed to have been involved in 11 murders.”', who='The FBI, on a carpenter from Alaska who was stopped in Texas in March 2012')
MAPS["012"] = [
    ('March the thirteenth, 2012. Lufkin, Texas.', 1, {'focus': 'lufkin', 'zoom': 10.6, 'pins': [['lufkin', 'Lufkin, Texas', 'March 13, 2012', False]]}),
    ('Israel Keyes was born on January the seventh', 1, {'focus': 'colville', 'from_': 'lufkin', 'zoom': 9.6, 'pins': [['lufkin', 'Texas', '', True], ['colville', 'Colville, Washington', 'from 1983', False]]}),
    ('In the summer of 1997 or 1998, he went to the Deschutes', 1, {'focus': 'maupin', 'from_': 'colville', 'zoom': 10.2, 'pins': [['colville', 'Colville', '', True], ['maupin', 'Deschutes River, Oregon', '1997 or 1998', False]]}),
    ('After the Army, he settled in Neah Bay', 1, {'focus': 'neahbay', 'from_': 'maupin', 'zoom': 10.0, 'pins': [['maupin', 'Oregon', '', True], ['neahbay', 'Neah Bay, Washington', '2001 to 2006', False]]}),
    ('In 2007 he drove through Canada to Alaska', 1, {'focus': 'anchorage', 'from_': 'neahbay', 'zoom': 8.4, 'pins': [['neahbay', 'Neah Bay', '', True], ['anchorage', 'Anchorage, Alaska', 'from 2007', False]]}),
    ('In April 2009 he flew from Alaska to the north-east', 1, {'focus': 'tupperlake', 'from_': 'anchorage', 'zoom': 9.4, 'pins': [['anchorage', 'Anchorage', '', True], ['tupperlake', 'Tupper Lake, New York', 'April 2009', False]]}),
    ('Debra Feldman was forty-eight years old.', 1, {'focus': 'hackensack', 'from_': 'tupperlake', 'zoom': 10.4, 'pins': [['tupperlake', 'Tupper Lake', '', True], ['hackensack', 'Hackensack, New Jersey', 'April 8, 2009', False]]}),
    ('June the eighth, 2011. Essex, Vermont', 1, {'focus': 'essex', 'from_': 'hackensack', 'zoom': 10.4, 'pins': [['hackensack', 'New Jersey', '', True], ['essex', 'Essex, Vermont', 'June 8, 2011', False]]}),
    ('February the first, 2012. Anchorage, Alaska.', 1, {'focus': 'tudor', 'from_': 'essex', 'zoom': 10.8, 'pins': [['essex', 'Vermont', '', True], ['tudor', 'Tudor Road, Anchorage', 'February 1, 2012', False]]}),
    ('Back to Lufkin, on the morning of March the thirteenth.', 1, {'focus': 'lufkin', 'from_': 'tudor', 'zoom': 10.6, 'pins': [['tudor', 'Anchorage', '', True], ['lufkin', 'Lufkin, Texas', 'March 13, 2012', False]]}),
    ('He told them where to look.', 1, {'focus': 'eagleriver', 'from_': 'lufkin', 'zoom': 10.2, 'pins': [['lufkin', 'Texas', '', True], ['eagleriver', 'Eagle River, Alaska', 'a second cache', False]]}),
]

# case 013 (Ted Kaczynski)
HOOKS["013"] = dict(page='npr_2017_fitzgerald', rects=[[536.78125, 540.0, 112.1875, 22]], pub='NPR FRESH AIR  ·  2017',
                    quote='“You can’t eat your cake and have it too.”', who='A sentence in the Unabomber’s manifesto that an FBI profiler noticed on a second reading')
MAPS["013"] = [
    ('April the third, 1996. A small wooden cabin', 1, {'focus': 'lincolnmt', 'zoom': 10.6, 'pins': [['lincolnmt', 'Near Lincoln, Montana', 'April 3, 1996', False]]}),
    ('Theodore John Kaczynski was born in Chicago', 1, {'focus': 'chicago', 'from_': 'lincolnmt', 'zoom': 10.0, 'pins': [['lincolnmt', 'Montana', '', True], ['chicago', 'Chicago, Illinois', 'born 1942', False]]}),
    ('He graduated at fifteen, and went to Harvard', 1, {'focus': 'cambridge', 'from_': 'chicago', 'zoom': 10.6, 'pins': [['chicago', 'Chicago', '', True], ['cambridge', 'Harvard, Cambridge', '1958', False]]}),
    ('He went on to the University of Michigan', 1, {'focus': 'annarbor', 'from_': 'cambridge', 'zoom': 10.4, 'pins': [['cambridge', 'Cambridge', '', True], ['annarbor', 'Ann Arbor, Michigan', '1962 to 1967', False]]}),
    ('In late 1967, aged twenty-five', 1, {'focus': 'berkeley', 'from_': 'annarbor', 'zoom': 10.4, 'pins': [['annarbor', 'Michigan', '', True], ['berkeley', 'Berkeley, California', '1967 to 1969', False]]}),
    ('In 1971 he moved into a small cabin', 1, {'focus': 'lincolnmt', 'from_': 'berkeley', 'zoom': 10.6, 'pins': [['berkeley', 'Berkeley', '', True], ['lincolnmt', 'Lincoln, Montana', 'from 1971', False]]}),
    ('Late in 1985, in the parking lot of a computer store', 1, {'focus': 'sacramento', 'from_': 'lincolnmt', 'zoom': 10.4, 'pins': [['lincolnmt', 'Montana', '', True], ['sacramento', 'Sacramento, California', 'late 1985', False]]}),
    ('In February 1987, a bomb disguised', 1, {'focus': 'saltlake', 'from_': 'sacramento', 'zoom': 10.4, 'pins': [['sacramento', 'Sacramento', '', True], ['saltlake', 'Salt Lake City, Utah', 'February 1987', False]]}),
    ('On April the third, 1996, FBI agents arrested Kaczynski', 1, {'focus': 'lincolnmt', 'from_': 'saltlake', 'zoom': 10.6, 'pins': [['saltlake', 'Utah', '', True], ['lincolnmt', 'Lincoln, Montana', 'April 3, 1996', False]]}),
    ('Kaczynski was sent to ADX Florence', 1, {'focus': 'florence', 'from_': 'lincolnmt', 'zoom': 10.4, 'pins': [['lincolnmt', 'Montana', '', True], ['florence', 'ADX Florence, Colorado', 'from 1998', False]]}),
]

# case 014 (D.C. sniper)
HOOKS["014"] = dict(page='cnn_2002_letter', rects=[[144.265625, 540.0, 429.640625, 18], [144.265625, 558.0, 133.65625, 18]], pub='CNN.COM  ·  26 OCTOBER 2002',
                    quote='“Your children are not safe, anywhere, at any time.”', who='The sniper, in a letter to the police, October 2002')
MAPS["014"] = [
    ('Just after midnight, on October the twenty-fourth', 1, {'focus': 'myersville', 'zoom': 10.4, 'pins': [['myersville', 'Rest stop, Interstate 70', 'October 24, 2002', False]]}),
    ('At 5:20 p.m. on Wednesday, October the second', 1, {'focus': 'aspenhill', 'from_': 'myersville', 'zoom': 10.8, 'pins': [['myersville', 'Myersville', '', True], ['aspenhill', 'Aspen Hill and Wheaton, Maryland', 'October 2, 2002', False]]}),
    ('That night, in Washington, D.C.', 1, {'focus': 'washingtondc', 'from_': 'aspenhill', 'zoom': 11.0, 'pins': [['aspenhill', 'Aspen Hill', '', True], ['washingtondc', 'Georgia Avenue, Washington, D.C.', 'October 3, 2002', False]]}),
    ('October the seventh, 8:09 in the morning.', 1, {'focus': 'bowie', 'from_': 'washingtondc', 'zoom': 10.8, 'pins': [['washingtondc', 'Washington, D.C.', '', True], ['bowie', 'Bowie, Maryland', 'October 7, 2002', False]]}),
    ('The shootings now covered a wider area', 1, {'focus': 'manassas', 'from_': 'bowie', 'zoom': 9.4, 'pins': [['bowie', 'Bowie', '', True], ['manassas', 'Manassas, Virginia', 'October 9, 2002', False], ['fredericksburg', 'Fredericksburg, Virginia', 'October 11, 2002', False]]}),
    ('On October the nineteenth, in Ashland, Virginia', 1, {'focus': 'ashland', 'from_': 'manassas', 'zoom': 9.8, 'pins': [['manassas', 'Manassas', '', True], ['ashland', 'Ashland, Virginia', 'October 19, 2002', False]]}),
    ('Detectives looked, and found it.', 1, {'focus': 'montgomeryal', 'from_': 'ashland', 'zoom': 9.6, 'pins': [['ashland', 'Virginia', '', True], ['montgomeryal', 'Montgomery, Alabama', 'September 21, 2002', False]]}),
    ('Ron Lantz told CNN that he was no hero', 1, {'focus': 'myersville', 'from_': 'montgomeryal', 'zoom': 10.4, 'pins': [['montgomeryal', 'Alabama', '', True], ['myersville', 'Rest stop near Myersville', 'October 24, 2002', False]]}),
    ('The arrest also helped police to link earlier crimes.', 1, {'focus': 'tacoma', 'from_': 'myersville', 'zoom': 8.6, 'pins': [['myersville', 'Maryland', '', True], ['tacoma', 'Tacoma, Washington', 'February 2002', False]]}),
]

# case 015 (D.B. Cooper)
HOOKS["015"] = dict(page='seattletimes_2001', rects=[[8, 279.4375, 553.53125, 37]], pub='THE SEATTLE TIMES  ·  22 NOVEMBER 2001',
                    quote='“Miss, you\'d better look at that note. I have a bomb.”', who='Said to a flight attendant, November 24, 1971, as reported to the FBI')
MAPS["015"] = [
    ('Thanksgiving Eve, 1971. Portland, Oregon.', 1, {'focus': 'portlandor', 'zoom': 10.4, 'pins': [['portlandor', 'Portland, Oregon', 'November 24, 1971', False]]}),
    ('At 5:46 in the evening, Flight 305 landed', 1, {'focus': 'seattle', 'from_': 'portlandor', 'zoom': 9.6, 'pins': [['portlandor', 'Portland', '', True], ['seattle', 'Seattle-Tacoma Airport', '5:46 PM', False]]}),
    ('At about eight o\'clock, a warning light', 1, {'focus': 'vancouverwa', 'from_': 'seattle', 'zoom': 9.6, 'pins': [['seattle', 'Seattle', '', True], ['vancouverwa', 'Near Portland, about 8:13 PM', 'The tail pitches up', False]]}),
    ('At 11:02, the plane landed at Reno', 1, {'focus': 'reno', 'from_': 'vancouverwa', 'zoom': 7.4, 'pins': [['vancouverwa', 'Where he left the plane', '', True], ['reno', 'Reno, Nevada', '11:02 PM', False]]}),
    ('The FBI\'s first estimate for where he came down', 1, {'focus': 'merwin', 'from_': 'reno', 'zoom': 9.6, 'pins': [['merwin', 'Lake Merwin and the Lewis River', 'First estimate', False], ['washougal', 'Washougal River', 'Later estimate', False]]}),
    ('February the tenth, 1980.', 1, {'focus': 'vancouverwa', 'from_': 'merwin', 'zoom': 10.8, 'pins': [['vancouverwa', 'Tena Bar, Columbia River', 'February 10, 1980', False]]}),
]

# case 016 (Chicago Tylenol murders)
HOOKS["016"] = dict(page='chicagohistory_tylenol', rects=[[545.40625, 540.0, 84.46875, 34]], pub='CHICAGO HISTORY MUSEUM',
                    quote='“To this day, the perpetrator of the murders has not been identified or apprehended by authorities.”', who='Chicago History Museum')
MAPS["016"] = [
    ('September the twenty-ninth, 1982. Elk Grove Village', 1, {'focus': 'elkgrove', 'zoom': 10.6, 'pins': [['elkgrove', 'Elk Grove Village, Illinois', 'Mary Kellerman, 12', False]]}),
    ('That same morning, in Arlington Heights', 1, {'focus': 'arlingtonheights', 'from_': 'elkgrove', 'zoom': 10.8, 'pins': [['elkgrove', 'Elk Grove Village', '', True], ['arlingtonheights', 'Arlington Heights, Illinois', 'Adam Janus, 27', False]]}),
    ('In Winfield, Mary Reiner', 1, {'focus': 'winfield', 'from_': 'arlingtonheights', 'zoom': 10.2, 'pins': [['arlingtonheights', 'Arlington Heights', '', True], ['winfield', 'Winfield, Illinois', 'Mary Reiner, 27', False], ['elmhurst', 'Elmhurst, Illinois', 'Mary McFarland, 31', False]]}),
    ('And in Chicago, Paula Prince', 1, {'focus': 'oldtownchi', 'from_': 'winfield', 'zoom': 10.4, 'pins': [['winfield', 'Winfield', '', True], ['oldtownchi', 'Old Town, Chicago', 'Paula Prince, 35', False]]}),
    ('Then more incidents followed.', 1, {'focus': 'newbrunswick', 'from_': 'oldtownchi', 'zoom': 7.6, 'pins': [['oldtownchi', 'Chicago', '', True], ['newbrunswick', 'Johnson & Johnson, New Brunswick, N.J.', 'Recall, October 5, 1982', False]]}),
    ('In 2009, federal agents searched his home in Cambridge', 1, {'focus': 'cambridge', 'from_': 'newbrunswick', 'zoom': 9.0, 'pins': [['newbrunswick', 'New Jersey', '', True], ['cambridge', 'Cambridge, Massachusetts', '2009', False]]}),
    ('December the fourth, 1982. Boise, Idaho.', 1, {'focus': 'boise', 'from_': 'cambridge', 'zoom': 6.4, 'pins': [['cambridge', 'Massachusetts', '', True], ['boise', 'Sacred Heart Church, Boise, Idaho', 'December 4, 1982', False]]}),
]

# case 017 (Black Dahlia)
HOOKS["017"] = dict(page='wirb_2026_mann', rects=[[50, 134, 631.5, 37], [50, 172.40625, 301.296875, 37]], pub='WASHINGTON INDEPENDENT REVIEW OF BOOKS  ·  5 FEBRUARY 2026',
                    quote='“We\'re right back where we started. We\'ve got nothing.”', who='Detective Harry Hansen, a week into the investigation, January 1947')
MAPS["017"] = [
    ('January the fifteenth, 1947. A cold morning in Leimert Park', 1, {'focus': 'leimert', 'zoom': 11.4, 'pins': [['leimert', 'Leimert Park, Los Angeles', 'January 15, 1947', False]]}),
    ('Elizabeth Short was born on July the twenty-ninth', 1, {'focus': 'medford', 'from_': 'leimert', 'zoom': 9.4, 'pins': [['leimert', 'Los Angeles', '', True], ['medford', 'Medford, Massachusetts', 'Her childhood home', False]]}),
    ('In late 1942, her mother received a letter', 1, {'focus': 'vallejo', 'from_': 'medford', 'zoom': 8.4, 'pins': [['medford', 'Massachusetts', '', True], ['vallejo', 'Vallejo, California', 'December 1942', False]]}),
    ('She worked at an army base store.', 1, {'focus': 'santabarbara', 'from_': 'vallejo', 'zoom': 8.8, 'pins': [['vallejo', 'Vallejo', '', True], ['santabarbara', 'Santa Barbara', 'September 1943', False]]}),
    ('In July 1946, she came to Los Angeles', 1, {'focus': 'hollywood', 'from_': 'santabarbara', 'zoom': 10.6, 'pins': [['santabarbara', 'Santa Barbara', '', True], ['hollywood', 'Hollywood', 'July 1946', False]]}),
    ('January the ninth, 1947. A salesman', 1, {'focus': 'biltmore', 'from_': 'hollywood', 'zoom': 11.2, 'pins': [['hollywood', 'Hollywood', '', True], ['biltmore', 'The Biltmore Hotel', 'January 9, 1947', False]]}),
    ('Elizabeth Short is buried at Mountain View Cemetery', 1, {'focus': 'oaklandmtn', 'from_': 'leimert', 'zoom': 9.0, 'pins': [['leimert', 'Los Angeles', '', True], ['oaklandmtn', 'Mountain View Cemetery, Oakland', '', False]]}),
]

# case 018 (Gilgo Beach)
HOOKS["018"] = dict(page='03_cnn_arrest_2023', rects=[[48, 72, 915.984375, 61]], pub='CNN  ·  JULY 2023',
                    quote='“Burner phones. Pizza crust. DNA on burlap.”', who='CNN headline on the arrest of Rex Heuermann')
MAPS["018"] = [
    ('May the first, 2010. Four fifty-one', 1, {'focus': 'oakbeach', 'zoom': 11.4, 'pins': [['oakbeach', 'Oak Beach, Long Island', 'May 1, 2010', False]]}),
    ('In December 2010, police were searching', 1, {'focus': 'gilgo', 'from_': 'oakbeach', 'zoom': 11.6, 'pins': [['oakbeach', 'Oak Beach', '', False], ['gilgo', 'Gilgo Beach', 'Ocean Parkway · December 2010', True]]}),
    ('In March and April 2011, more remains were found.', 1, {'focus': 'manorville', 'from_': 'gilgo', 'zoom': 9.8, 'pins': [['gilgo', 'Gilgo Beach', '', True], ['manorville', 'Manorville', 'Remains found 2000 and 2011', False]]}),
    ('There was another detail, that is hard to hear.', 1, {'focus': 'midtownny', 'from_': 'manorville', 'zoom': 9.6, 'pins': [['midtownny', 'Midtown Manhattan', 'Where some calls were traced', False], ['massapequapark', 'Massapequa', '', False]]}),
    ('Rex Heuermann was an architect', 1, {'focus': 'massapequapark', 'from_': 'midtownny', 'zoom': 10.8, 'pins': [['midtownny', 'His office, Manhattan', '', True], ['massapequapark', 'Massapequa Park', 'His home', False], ['gilgo', 'Gilgo Beach', '', True]]}),
    ('And then, on April the eighth, 2026', 1, {'focus': 'riverhead', 'from_': 'massapequapark', 'zoom': 9.6, 'pins': [['massapequapark', 'Massapequa Park', '', True], ['riverhead', 'Riverhead courthouse', 'April 8, 2026', False]]}),
    ('On June the seventeenth, 2026, he was sentenced.', 1, {'focus': 'dannemora', 'from_': 'riverhead', 'zoom': 6.6, 'pins': [['riverhead', 'Riverhead', '', True], ['dannemora', 'Clinton Correctional Facility, Dannemora', 'Life without parole', False]]}),
]

# case 019 (Pickton)
HOOKS["019"] = dict(page='bbc_2017_shenher_magazine', rects=[[62, 484, 646.234375, 52], [62, 532, 377.3125, 52]], pub='BBC NEWS  ·  2017',
                    quote='“My mantra was you have to either rule him in or rule him out.”', who='Detective Lorimer Shenher, Vancouver Police, on a tip in July 1998')
MAPS["019"] = [
    ('July 1998. Vancouver, British Columbia.', 1, {'focus': 'dtesvan', 'zoom': 11.2, 'pins': [['dtesvan', 'Downtown Eastside, Vancouver', 'July 1998', False]]}),
    ('Robert William Pickton was born on October', 1, {'focus': 'portcoquitlam', 'from_': 'dtesvan', 'zoom': 10.8, 'pins': [['dtesvan', 'Vancouver', '', True], ['portcoquitlam', 'Port Coquitlam', 'The Pickton farm', False]]}),
    ('In the end, the search happened by accident.', 1, {'focus': 'portcoquitlam', 'from_': 'dtesvan', 'zoom': 11.2, 'pins': [['portcoquitlam', 'Pickton farm, Port Coquitlam', 'February 6, 2002', False], ['dtesvan', 'Vancouver', '', True]]}),
    ('The trial began on January the thirtieth, 2006', 1, {'focus': 'newwestminster', 'from_': 'portcoquitlam', 'zoom': 11.4, 'pins': [['portcoquitlam', 'Port Coquitlam', '', True], ['newwestminster', 'New Westminster', 'Trial, 2006 to 2007', False]]}),
    ('After Pickton lost his last appeal', 1, {'focus': 'victoriabc', 'from_': 'newwestminster', 'zoom': 9.2, 'pins': [['newwestminster', 'New Westminster', '', True], ['victoriabc', 'Victoria, British Columbia', 'The inquiry, 2012', False]]}),
    ('In 2018, Pickton was moved to a prison', 1, {'focus': 'portcartier', 'from_': 'victoriabc', 'zoom': 5.4, 'pins': [['victoriabc', 'British Columbia', '', True], ['portcartier', 'Port-Cartier, Quebec', '2018 to 2024', False]]}),
]

# case 020 (Williams)
HOOKS["020"] = dict(page='bbc_2010_uniform_burned', rects=[[228.703125, 410, 194.546875, 52]], pub='BBC NEWS  ·  2010',
                    quote='“It’s a smart man being outsmarted by a smarter man.”', who='Det. Insp. Chris Nicholas, OPP, on the ten-hour interview (CBC News)')
MAPS["020"] = [
    ('February the fourth, 2010. Ontario, Canada.', 1, {'focus': 'bellevilleon', 'zoom': 10.6, 'pins': [['bellevilleon', 'Highway 37, near Belleville', 'The roadblock, February 4, 2010', False], ['tweedon', 'Tweed', '', True]]}),
    ('On the twenty-fifth of November, 2009', 1, {'focus': 'brightonon', 'from_': 'trentonon', 'zoom': 11.2, 'pins': [['trentonon', 'CFB Trenton', '', True], ['brightonon', 'Brighton', 'November 25, 2009', False]]}),
    ('Tweed is a small town north of Belleville.', 1, {'focus': 'tweedon', 'from_': 'bellevilleon', 'zoom': 11.0, 'pins': [['bellevilleon', 'Belleville', '', True], ['tweedon', 'Tweed', 'September 2009', False]]}),
    ('And there was a tool that made it possible.', 1, {'focus': 'whitehorse', 'from_': 'ottawaon', 'zoom': 4.6, 'pins': [['ottawaon', 'Ottawa', '', True], ['whitehorse', 'Whitehorse, Yukon', 'The tire-tread database', False]]}),
    ('At three in the afternoon, Colonel Russell Williams', 1, {'focus': 'ottawaon', 'from_': 'bellevilleon', 'zoom': 9.6, 'pins': [['bellevilleon', 'Belleville', '', True], ['ottawaon', 'Ottawa police headquarters', 'February 7, 2010', False]]}),
    ('Williams was held at Kingston Penitentiary', 1, {'focus': 'portcartier', 'from_': 'ottawaon', 'zoom': 5.2, 'pins': [['ottawaon', 'Ottawa', '', True], ['portcartier', 'Port-Cartier, Quebec', 'Maximum security', False]]}),
]
