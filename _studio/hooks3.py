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
