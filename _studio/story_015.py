"""Case 015: D.B. Cooper (Northwest Orient Flight 305). Each scene is (animation, narration lines). Edit style 2 (2.5D).
Facts: archival_record.md (Wikipedia, revision 1390375381); the FBI case page (8 July 2016); Seattle Times (22 Nov 2001); ABC News (2011 DNA);
Citizen Sleuths (tie particles); Hackaday and USA Today (tie particles); Fox 13 (2023); Cowboy State Daily (2024 and 2026); Numismatic News (ransom auction).
Written to the 2026-12-16 hook rules and the 2026-12-17 edit style 2.
No violence in this case: nobody was hurt. The film never says who Cooper was, because nobody knows.
Told carefully: every named suspect is shown as a theory, not as a finding. No suspect's face is drawn, and no suspect photo is used.
No recording of Cooper exists. The words in quotes are what the crew and passengers reported to the FBI, as quoted by Wikipedia; they are shown as quote cards.
Left out because the sources disagree: the exact amount of the 1980 money ($5,800 or $6,000: the film says "about six thousand dollars"), and Cooper's height (5 ft 9 to 6 ft)."""

def S(k, **kw):
    return {"k": k, **kw}

E, M = "extra/", "../media/"
IMAGES = {
    "composite_b": M + "01_CompositeB-FBI-1973.jpg", "n838n": M + "04_Boeing_727-51_N838N_Piedmont_ORD_30.09.79_edited-2.jpg",
    "composite_a": M + "06_Cooper_Composite_A.jpg", "crew": E + "crew_big.jpg", "money_found": E + "money_found.jpg",
    "composite_b2": M + "09_D.B._Cooper_Composite_Sketch_B.jpg", "poster": M + "10_DB_Cooper_Wanted_Poster.jpg",
    **{n: E + n + ".jpg" for n in ["flight305_ticket", "lewis_river", "nw_boeing727", "portland_airport", "reno_airport", "seattle_night", "tena_bar_money", "vancouver_wa",
                                   "cooper_age_progress"]},
    "weather": E + "weather_1971.png",
}
OUT = "DB_Cooper_full_documentary.mp4"
FOCUS = {"crew": 0.3, "composite_a": 0.3, "composite_b": 0.2, "composite_b2": 0.3, "cooper_age_progress": 0.3}
STYLE = 2
TITLE = "D.B. Cooper"
NOBG = "composite_a composite_b composite_b2 crew poster cooper_age_progress flight305_ticket weather tena_bar_money".split()
MAPS = {}
FALLBACK = {"seattle_night": "nw_boeing727", "portland_airport": "nw_boeing727", "reno_airport": "seattle_night", "lewis_river": "vancouver_wa", "vancouver_wa": "seattle_night",
            "n838n": "nw_boeing727", "nw_boeing727": "seattle_night", "crew": "reno_airport", "composite_a": "seattle_night", "composite_b": "seattle_night",
            "composite_b2": "seattle_night", "poster": "seattle_night", "flight305_ticket": "nw_boeing727", "tena_bar_money": "vancouver_wa",
            "weather": "seattle_night", "cooper_age_progress": "seattle_night"}
MONTAGE = ["nw_boeing727", "composite_a", "flight305_ticket", "seattle_night", "n838n", "tena_bar_money", "lewis_river", "poster", "composite_b2"]
CREDIT_TAIL = ("Case pictures via Wikimedia Commons: FBI composite sketches, the FBI wanted poster, the Flight 305 crew photograph (public domain); the Boeing 727 "
               "photograph (Piedmont, CC BY 3.0); FBI documents and evidence photographs (the ticket, the weather report, the recovered money, the sketch comparison; public domain); "
               "other place photos see sources.md.\n")

KEYS = """Cooper Dan Northwest Orient Flight Portland Seattle Tacoma Reno Mexico Mucklow Schaffner Scott Rataczak Anderson Hancock Nyrop McChord Himmelsbach Washougal
Columbia Ingram Tena Titanium Boeing Raleigh Weber McCoy Peterson Rackstraw Carr Milnes Manning Denver Merwin Mount St. Helens Castle Rock Lee Cossey Kaye""".split()

C1 = [
    (S('night', date='NOVEMBER 24, 1971, ABOUT 2:50 PM', place='Portland International Airport, Oregon', cap=['Northwest Orient Flight 305', 'Thanksgiving Eve'], bg='portland_airport', tag='Portland International Airport today'), [
        'Thanksgiving Eve, 1971. Portland, Oregon. A man in a dark suit and a thin black tie buys a one-way ticket for Flight 305, a short thirty-minute trip to Seattle. He pays in cash. On the ticket, he gives his name as Dan Cooper.',
        'He takes the very last row. Seat 18-E. He orders a bourbon and soda. And shortly after takeoff, he hands a note to a flight attendant.']),
    (S('photo', img='flight305_ticket', tag='FBI document · public domain', cap=['The ticket: "Dan Cooper", Portland to Seattle']), [
        'That is the ticket. Flight 305. Forty-two people on board, thirty-six passengers and six crew. And one of them was about to do something that nobody had done before, and nobody has been able to explain since.']),
    (S('quote', text='Miss, you\'d better look at that note. I have a bomb.', who='Reported by flight attendant Florence Schaffner, as quoted by Wikipedia from FBI records', bg='nw_boeing727'), [
        'The flight attendant, Florence Schaffner, assumed the note was a lonely businessman\'s phone number. She dropped it, unopened, into her purse. So the man leaned toward her, and whispered.']),
    (S('big', lines=['He asked for', '$200,000', 'and four parachutes.'], red=1, size=110, bg='nw_boeing727', bgs=['nw_boeing727', 'n838n']), [
        'The note, in neat capital letters, said he had a bomb in his briefcase. He opened the case to show her. What she saw was a battery, wires, and red cylinders that looked like dynamite. His demands were two hundred thousand dollars, in twenty dollar bills, and four parachutes, delivered to him in Seattle.']),
    (S('counter', items=[[42, 'people on the plane'], [200, 'dollars demanded', {'pre': '$', 'suf': 'K'}], [4, 'parachutes demanded']], title='Northwest Orient Flight 305 · November 24, 1971', bg='nw_boeing727'), [
        'Forty-two people on the plane. Two hundred thousand dollars demanded. Four parachutes demanded. Why four, when he was just one man?']),
    (S('big', lines=['The only unsolved', 'skyjacking', 'in US history.'], red=1, size=98), [
        'By the end of this video, you will understand why this is still the only documented unsolved case of air piracy in the history of commercial aviation. You will see the strange evidence he left on the plane, the tie, the cigarette butts, and the parachutes. And you will see the one place where his money did turn up, nine years later, in the hands of a boy.']),
    (S('stage', title='The question', chips=['Who was Dan Cooper?', 'Did he survive the jump?', 'And what did he leave behind?'], bg='tena_bar_money', bgs=['tena_bar_money', 'money_found']), [
        'And you will see the question that has kept thousands of people searching for more than fifty years. Who was he? And did he live?']),
    (S('chapter', n='CASE FILE 015', title='D.B. Cooper', sub='Northwest Orient Flight 305 · November 24, 1971', bg='nw_boeing727'), [
        'This is the case of D.B. Cooper.']),
    (S('chapter', n=1, title='The man in seat 18-E', sub='Portland to Seattle · 2:50 to 5:46 PM', bg='seattle_night'), [
        'Part one. The man in seat eighteen E.']),
    (S('stage', title='The people on the plane', chips=['Captain William Scott', 'First Officer William Rataczak · Flight Engineer Harold Anderson', 'Flight attendants Alice Hancock, Tina Mucklow, Florence Schaffner'], bg='crew'), [
        'There were six crew. Captain William Scott. First Officer William Rataczak. Flight engineer Harold Anderson. And three flight attendants, Alice Hancock, Tina Mucklow and Florence Schaffner.']),
    (S('photo', img='crew', tag='Real photo · public domain', cap=['The crew at Reno: Scott, Rataczak, Mucklow, Anderson']), [
        'Captain Scott sent the demands by radio to the airline. The president of Northwest, Donald Nyrop, did not hesitate. He authorised the payment, and ordered every employee to cooperate. Nobody was to be put at risk.']),
    (S('stage', title='Circling Puget Sound', chips=['About two hours in a holding pattern', 'Police and FBI gathering the money', 'Passengers told: "a minor mechanical difficulty"'], bg='seattle_night'), [
        'For about two hours, the plane circled over Puget Sound, while police and the FBI gathered the money and the parachutes. The passengers were told only that there was a minor mechanical difficulty.']),
    (S('stage', title='Tina Mucklow', chips=['Sat next to him as the go-between', 'He asked her where she was from', 'She stayed with him until the end'], bg='crew'), [
        'Tina Mucklow sat beside him, to pass his demands to the cockpit. She would spend more time with him than anyone, and she would be the last person to see him.']),
    (S('quote', text='Looks like Tacoma down there.', who='Cooper, as the plane crossed over Tacoma, reported by Mucklow (Wikipedia)', bg='seattle_night'), [
        'As the plane flew over Tacoma, he looked out of the window, and he said something that investigators noticed.']),
    (S('stage', title='A man who knew the area', chips=['He named Tacoma from the air', 'He knew McChord Air Base was 20 minutes away', 'Most civilians would not know that'], bg='nw_boeing727'), [
        'Later, when she told him the parachutes were coming from McChord Air Force Base, he correctly said that McChord was only a twenty minute drive from the airport. It is a detail most civilians would not have known.']),
    (S('quote', text='It\'s not because I have a grudge against your airline, it\'s just because I have a grudge.', who='Cooper to Tina Mucklow, as reported in FBI records and quoted by Wikipedia', bg='nw_boeing727'), [
        'She asked him why he chose Northwest Airlines. He laughed.']),
    (S('stage', title='Not what you expect', chips=['"He was not nervous"', '"He seemed rather nice"', '"He was not cruel or nasty"'], bg='n838n'), [
        'This is the strangest part of the story. Mucklow later described him as not nervous. She said he seemed rather nice, and was not cruel or nasty. He offered her a cigarette. He even tried to tip the flight attendants.']),
    (S('big', lines=['A calm man', 'with a bomb.'], red=1, size=112, bg='nw_boeing727'), [
        'A calm, polite man, with what looked like a bomb in his briefcase. And that calm is one of the reasons the case still fascinates people.']),
]

C2 = [
    (S('chapter', n=2, title='The jump', sub='5:46 to 8:13 PM · November 24, 1971', bg='n838n'), [
        'Part two. The jump.']),
    (S('night', date='5:46 PM, NOVEMBER 24, 1971', place='Seattle-Tacoma International Airport', cap=['The plane lands', 'The money arrives'], bg='seattle_night', tag='Seattle at night today'), [
        'At 5:46 in the evening, Flight 305 landed at Seattle-Tacoma, and was parked on a partly lit runway, away from the terminal. The money came in a bag of about nineteen pounds. Ten thousand unmarked twenty dollar bills, as he had asked. The FBI photographed every one of them on microfilm, to record the serial numbers.']),
    (S('stage', title='A trade', chips=['Money and parachutes for the passengers', 'All 36 passengers walked off', 'Two flight attendants left too'], bg='nw_boeing727'), [
        'Cooper kept his word. He let all the passengers leave. Two of the flight attendants left too, when he said, whatever you girls would like. Only Tina Mucklow had to stay.']),
    (S('stage', title='The parachutes', chips=['Two from a skydiving school', 'Two from a stunt pilot', 'One of them was a training dummy'], bg='n838n'), [
        'The parachutes came from two places. Two of them from a skydiving school. And two from a local pilot. And one of the two from the school was a dummy, a training parachute, with its canopy sewn shut, only for classroom demonstrations. It would not open.']),
    (S('big', lines=['He did not ask', 'for help.'], red=1, size=114, bg='seattle_night'), [
        'Mucklow brought him instruction sheets for the parachutes. Cooper said he did not need them.']),
    (S('stage', title='His plan for the flight', chips=['Fly toward Mexico City', 'Slow, low, with the landing gear down', 'Cabin not pressurised, and a stop in Reno'], bg='n838n'), [
        'And then he gave the crew his instructions. Fly south east, toward Mexico City. At the lowest speed possible without stalling. At no more than ten thousand feet. With the landing gear down, and the wing flaps set to fifteen degrees, and the cabin not pressurised.',
        'First Officer Rataczak told him that the plane could not fly that far without another stop. So they agreed on Reno, Nevada.']),
    (S('stage', title='The weather', chips=['Dark, overcast, light rain', 'Cloud base about 2,500 feet', 'A 15°F wind at 10,000 feet'], bg='lewis_river'), [
        'Outside it was night, overcast, with light rain. And at ten thousand feet, the wind was freezing.']),
    (S('photo', img='weather', tag='FBI weather report, 29 November 1971 · public domain', cap=['The FBI\'s weather record for that night']), [
        'The FBI later recorded the weather hour by hour, to calculate where a man might have come down.']),
    (S('stage', title='Takeoff, 7:40 PM', chips=['Two F-106 fighters follow, hidden from view', 'A T-33 trainer follows too', 'Cooper, Mucklow and three crew aboard'], bg='n838n'), [
        'At about 7:40 in the evening, Flight 305 took off again, with only five people aboard. Cooper, Tina Mucklow, and the three men of the cockpit. Two F-106 fighters, and a trainer, followed from behind, always out of his view.']),
    (S('quote', text='Please, please take the bomb with you.', who='Tina Mucklow to Cooper, as quoted by Wikipedia from FBI records', bg='nw_boeing727'), [
        'Cooper told Mucklow to go to the cockpit, to close the curtain, and not to return. Before she left, she begged him.']),
    (S('big', lines=['The last', 'time anyone', 'saw him.'], red=2, size=108, bg='nw_boeing727'), [
        'As she turned to close the curtain, she saw him standing in the aisle, tying what looked like the money bag around his waist. That was the last time anyone saw him.']),
    (S('stage', title='8:00 to 8:13 PM', chips=['A warning light: the rear stairs are open', 'The pilots ask if he needs help. He says no.', 'At 8:13 the tail suddenly pitches up'], bg='n838n'), [
        'At about eight o\'clock, a warning light told the pilots that the rear stairs were down. They asked on the intercom if he needed any help. He said no. And at about 8:13, the plane\'s tail suddenly lifted, and the pilots had to level it. First Officer Rataczak said that happened near the northern suburbs of Portland.']),
    (S('big', lines=['And then,', 'nothing.'], red=1, size=128, bg='lewis_river'), [
        'Then, nothing. Mucklow called to him, again and again, as they came toward Reno. Nobody answered.']),
    (S('stage', title='Reno, 11:02 PM', chips=['FBI, state troopers and police surround the plane', 'The rear stairs are still down', 'Nobody dares to approach'], bg='reno_airport'), [
        'At 11:02, the plane landed at Reno, with the stairs still down. Police and the FBI surrounded it, afraid that the man and his bomb were still aboard. After a while, they went in. The cabin was empty.']),
    (S('photo', img='reno_airport', tag='Reno-Tahoe International Airport today', cap=['Reno-Tahoe International Airport']), [
        'Forty-two people had started the flight. Forty-one of them had stepped off safely. And the forty-second was gone, with two hundred thousand dollars.']),
]

C3 = [
    (S('chapter', n=3, title='The search', sub='1971 to 1980', bg='lewis_river'), [
        'Part three. The search.']),
    (S('stage', title='What they found aboard', chips=['66 latent fingerprints', 'A black clip-on tie and a tie clip', 'Two of the four parachutes'], bg='flight305_ticket'), [
        'In the plane, the FBI found sixty-six latent fingerprints. A black clip-on tie, with a tie clip. And two of the four parachutes. One reserve parachute had been opened, and three of its cords cut away.']),
    (S('photo', img='composite_a', name=None, tag='FBI sketch · public domain', cap=['FBI composite sketch A, November 1971']), [
        'They built a sketch from the memories of the flight crew. Mucklow said it looked almost a hundred percent like him. But other passengers disagreed about the nose, and about his skin.']),
    (S('stage', title='The name that was wrong', chips=['He gave the name "Dan Cooper"', 'CBS said "D. A. Cooper"', 'A reporter wrote "D. B. Cooper"']), [
        'And here is a detail that surprises many people. He never called himself D. B. Cooper. He gave the name Dan Cooper. A newspaper reporter in Portland, rushing to meet a deadline, wrote D. B. Cooper by mistake. A wire service republished the error. And the name stuck.']),
    (S('stage', title='A real man named D. B. Cooper', chips=['A Portland resident, found by police', 'A minor police record', 'He was ruled out quickly']), [
        'Police even found a real man in Portland named D. B. Cooper. He had a minor record. He was ruled out quickly.']),
    (S('stage', title='The search', chips=['Planes and helicopters along the flight path', 'Boats on Lake Merwin and Yale Lake', 'Soldiers from Fort Lewis in spring 1972'], bg='lewis_river', bgs=['lewis_river', 'vancouver_wa']), [
        'The FBI searched from the air along the flight path, and on foot, and by boat on the lakes, and house to house. In the spring of 1972, about two hundred soldiers helped to search. On December the sixth, 1971, the FBI director approved a Blackbird spy plane to photograph the route. It did not work, because of poor visibility.']),
    (S('photo', img='lewis_river', tag='Lake Merwin, Washington · CC BY-SA 2.0', cap=['Lake Merwin and the Lewis River area']), [
        'They never found him, or his parachute, or the money bag.']),
    (S('stage', title='Where did he land?', chips=['First guess: near Lewis River and Battle Ground', 'Later: probably Washougal', '1980: Mount St. Helens may have erased clues'], bg='lewis_river'), [
        'The FBI\'s first estimate for where he came down was near the Lewis River, north of Battle Ground. Later, using information from the pilot of another plane that flew behind Flight 305, they moved it east, toward the Washougal River. And in 1980, the eruption of Mount Saint Helens may have destroyed whatever was left.']),
    (S('stage', title='The money', chips=['Serial numbers sent worldwide', 'Newspapers offered rewards', 'None of the $20 bills turned up'], bg='money_found'), [
        'The FBI sent the serial numbers of all ten thousand bills to banks, casinos and police forces. Newspapers offered rewards. In all those years, no genuine bill was ever found spent.']),
    (S('big', lines=['If he lived,', 'why did the money', 'never appear?'], red=2, size=100, bg='money_found', bgs=['money_found', 'vancouver_wa']), [
        'Think about that. If a man had got away with two hundred thousand dollars, you would expect some of it to appear. It never did. Until one day in 1980.']),
]

C4 = [
    (S('chapter', n=4, title='What he left behind', sub='The tie, the cigarettes and a river', bg='tena_bar_money'), [
        'Part four. What he left behind.']),
    (S('night', date='FEBRUARY 10, 1980', place='Tena Bar, on the Columbia River near Vancouver, Washington', cap=['Brian Ingram, 8', 'A family picnic'], bg='vancouver_wa', tag='Vancouver, Washington today'), [
        'February the tenth, 1980. A family picnic beside the Columbia River, near Vancouver, Washington. An eight year old boy, Brian Ingram, is raking the sand to make a campfire. And his rake finds three bundles of twenty dollar bills, still held together with rubber bands.']),
    (S('photo', img='tena_bar_money', tag='FBI evidence photo · public domain', cap=['The recovered ransom bills']), [
        'The bills had rotted, but the FBI matched the serial numbers. About six thousand dollars of the ransom, the only part ever found.']),
    (S('stage', title='A new puzzle', chips=['Did the river carry them there?', 'The rubber bands should have rotted', 'Dredging in 1974 may have moved the sand'], bg='tena_bar_money', bgs=['tena_bar_money', 'money_found']), [
        'It made the case even harder. If the river had washed the bundles down, the rubber bands should have rotted away within a couple of years. Geologists suggested the bills reached the beach after 1974, when the river was dredged. And a study of tiny algae on the bills, published in 2020, found only springtime kinds, which suggests the money entered the water months after the hijacking.']),
    (S('stage', title='The tie', chips=['A black clip-on, sold only at JCPenney', 'Discontinued in 1968', 'A mother-of-pearl tie clip'], bg='nw_boeing727'), [
        'And then there is the tie. Cooper left his black clip-on tie behind, on his seat. It had been sold only at JCPenney stores, and had been discontinued in 1968. By 2007, the FBI had built a partial DNA profile from it. But an FBI agent warned that the tie may have been borrowed, or bought used, so the DNA may not be his.']),
    (S('source', id='citizensleuths_titanium', pub='CITIZEN SLEUTHS  ·  TIE PARTICLE STUDY'), [
        'In 2009, a team of volunteers, with scientists and a museum paleontologist, began to study the tie under an electron microscope. They found tiny particles of pure titanium, and other metals.']),
    (S('source', id='hackaday_2024_particles', pub='HACKADAY  ·  23 JANUARY 2024'), [
        'In the 1970s, pure titanium was rare, and was used mostly in aircraft factories and special chemical plants. In 2024, researchers reanalysed about a hundred and eighty thousand particles from one sample. These metals suggest that Cooper may have worked in aerospace, or in a metal factory. But that is a suggestion, not a proof.']),
    (S('stage', title='Lost evidence', chips=['A hair from his seat: lost by 2002', '8 Raleigh cigarette butts: destroyed', 'DNA was never found for either'], bg='money_found'), [
        'Some other evidence was lost. The FBI had one hair from Cooper\'s headrest. When they tried to build a DNA profile in 2002, they found the hair had been lost. They also had eight Raleigh cigarette butts. When they tried again in 1998, they found that those had been destroyed.']),
    (S('stage', title='The parachute clues', chips=['One reserve parachute was a dummy', 'It was missing from the plane', 'Did he use its case as a money bag?'], bg='lewis_river'), [
        'And the parachutes tell a strange story too. The dummy reserve parachute was not found on the plane. The rigger who packed them, Earl Cossey, thought that Cooper had cut away the sewn canopy, and used the empty case as an extra bag for the money. Tina Mucklow confirmed that she saw him packing money into a parachute container.']),
    (S('stage', title='Experienced, or not?', chips=['Mucklow: "He put it on as though he did so every day"', 'But he took the dummy and no helmet', 'And jumped into a freezing wind at night']), [
        'Was Cooper an experienced parachutist? Mucklow said he put on his parachute as though he did so every day. But he did not wear a helmet. He jumped in the dark, into a freezing wind, over thick forest, in the rain. That is why some investigators, including the case agent Larry Carr, came to think that he probably did not survive.']),
    (S('stage', title='A secret of the 727', chips=['The rear stairs could be lowered in flight', 'One switch, at the back, could not be overridden', 'Few people knew that'], bg='n838n', bgs=['n838n', 'nw_boeing727']), [
        'And one more detail. The Boeing 727 had rear stairs that could be lowered in flight, with a switch at the back that the cockpit could not override. Few people outside the industry knew that. Cooper did.']),
    (S('photo', img='n838n', tag='The same aircraft, later N838N · CC BY 3.0', cap=['The hijacked 727, in Piedmont colours, 1979']), [
        'The hijacked plane flew on for years, under other airlines, and was scrapped in 1996. Nobody ever found the man who left that tie in seat 18-E.']),
]

C5 = [
    (S('chapter', n=5, title='Who was he?', sub='Theories, suspects and what changed', bg='composite_b'), [
        'Part five. Who was he?']),
    (S('photo', img='composite_b2', name=None, tag='FBI sketch · public domain', cap=['FBI composite B, the final likeness']), [
        'The FBI made a second sketch in 1972, and a final version on January the second, 1973. Tina Mucklow said it was a very close resemblance. But after more than fifty years, nobody has put a name to that face.']),
    (S('stage', title='Three clues in the profile', chips=['He knew the Seattle area', 'He may have been military or aviation-trained', 'He was probably desperate for money'], bg='vancouver_wa'), [
        'The FBI\'s profile was this. A man in his mid-forties, who knew Seattle. Who probably had military or aviation experience. And, according to the agent Ralph Himmelsbach, who probably needed money urgently, because otherwise the crime was not worth the risk.']),
    (S('stage', title='Suspects: never proven', chips=['Many names proposed over the years', 'Each one rejected, or never proven', 'The FBI has never named him']), [
        'Over the years, many names have been proposed. None has been proven. Here are four of them, and what happened to each.']),
    (S('stage', title='Duane Weber', chips=['Said to his wife: "I am Dan Cooper"', 'A deathbed remark, in 1995', 'Fingerprints and DNA did not match']), [
        'Duane Weber, a former convict, told his wife three days before he died, in 1995, I am Dan Cooper. She went to the library, and found things that seemed to fit. But the FBI compared his fingerprints in 1998, and they did not match. Later, his DNA did not match the tie either.']),
    (S('stage', title='Richard McCoy', chips=['A real copycat, in April 1972', 'Hijacked a United 727 and jumped', 'The FBI does not consider him a suspect']), [
        'Richard McCoy hijacked a United Airlines plane in April 1972, in almost the same way, and parachuted out. But he was arrested two days later, with the money. He was twenty-nine, and Cooper was thought to be in his mid forties. The FBI does not consider him a suspect.']),
    (S('stage', title='Sheridan Peterson', chips=['A Boeing employee and former smokejumper', 'He teased the press about it', 'A DNA test said: not a match']), [
        'Sheridan Peterson worked for Boeing, and had once been a smokejumper. He liked to tease reporters about whether he was Cooper. He said he was in Nepal at the time. A TV program reported that a DNA comparison with the tie did not match him.']),
    (S('stage', title='Robert Rackstraw', chips=['A former Army helicopter pilot', 'Named by a 2016 TV program and book', 'The FBI declined to comment']), [
        'Robert Rackstraw, a former army pilot, was named in a 2016 TV program and book. He denied it. The FBI declined to comment further.']),
    (S('big', lines=['Not one name', 'has been proven.'], red=1, size=108, bg='seattle_night'), [
        'Every one of these names is a theory. None has been confirmed.']),
    (S('headline', pub='ABC News', date='2011', title="D.B. Cooper DNA Results: 'Not A Match'", mark=['DNA', 'Not', 'Match'], bg='portland_airport'), [
        'In 2011, the family of another man, Lynn Cooper, put him forward. The FBI compared the DNA from the tie with his daughter\'s, and said it was not a match. But the agent also said the tie DNA might not be the hijacker\'s at all.']),
    (S('stage', title='Did he live?', chips=['Agent Milnes (1976): "he got away with it"', 'Agent Manning (1980): he drowned in Lake Merwin', 'Agent Carr (2007): he probably did not survive'], bg='lewis_river'), [
        'Did he live? The FBI has never taken an official position. In 1976, the head of the Seattle office, Earl Milnes, said he thought Cooper got away with it. In 1980, the agent who ran the ground searches, Thomas Manning, thought he drowned in Lake Merwin. And in 2007, the case agent Larry Carr said, he probably never even got his chute open.']),
    (S('stage', title='What changed', chips=['1972: 31 hijackings in US airspace', '1973: every passenger and bag searched', 'The "Cooper vane" on every 727'], bg='nw_boeing727', bgs=['nw_boeing727', 'portland_airport']), [
        'What did change is the way we fly. In 1972, there were thirty-one hijackings in U.S. airspace. And many copied Cooper. In early 1973, the airlines began to search every passenger and bag. And the FAA required that every Boeing 727 be fitted with a small device, which people called the Cooper vane, that keeps the rear stairs from being lowered in flight.']),
    (S('headline', pub='FBI', date='8 July 2016', title='Update on Investigation of 1971 Hijacking by D.B. Cooper', mark=['Cooper'], bg='seattle_night'), [
        'On July the eighth, 2016, after forty-five years, the FBI suspended its active investigation. The reason was that its resources were needed for more urgent issues. A sixty-six volume file was kept, open to the public.']),
    (S('stage', title='The people who were there', chips=['Tina Mucklow: lived privately, a few interviews since 2021', 'Captain Scott: died in 2001', 'Rataczak: died in 2025'], bg='crew'), [
        'Of the people who were there, Captain William Scott died in 2001. First Officer Rataczak died in 2025. Tina Mucklow lived privately, and has given only a few interviews, since 2021.']),
    (S('headline', pub='Numismatic News', date='Heritage Auctions', title='Ransom fragment sells for $134,200', mark=['$134,200'], bg='tena_bar_money'), [
        'And the mystery still has a price. A partial twenty dollar bill from the ransom has sold at Heritage Auctions for a hundred and thirty-four thousand, two hundred dollars, far above its estimate.']),
    (S('big', lines=['Who was he,', 'and did he', 'live?'], red=3, size=112, bg='n838n', bgs=['n838n', 'seattle_night']), [
        'A calm man in a dark suit, who knew the 727, knew Seattle, and left behind a tie, a few cigarette butts, and a river full of questions. Who do you think he was? Tell us in the comments, and follow for the next case.']),
]

CHAPTERS = [C1, C2, C3, C4, C5]
