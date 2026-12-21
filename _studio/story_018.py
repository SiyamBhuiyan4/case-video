"""Case 018: The Gilgo Beach serial killings. Each scene is (animation, narration lines). Edit style 2 (2.5D).
Facts: archival_record.md (Wikipedia); CNN (arrest 2023, planning document 2024, plea and sentencing 2026); CBS New York (sentencing, 17 June 2026); NBC News (911 tapes 2022, Mack 2024,
"Asian Doe" 2024); New York Post (Burke 2015, the Chevy 2023); the Nassau and Suffolk County district attorneys. Written to the 2026-12-16 hook rules and the 2026-12-17 edit style 2.
No gore: the victims were strangled and their remains hidden; the film says that and nothing more. The victims are named with respect and shown as people, with their families.
Told carefully: what prosecutors alleged before the plea is said as "prosecutors said"; the plea and the sentence (April and June 2026) are facts. Shannan Gilbert's death is disputed
and Heuermann was not charged with it. Two other cases found in the same area (Tanya Jackson, Tatiana Dykes) are said to be separate. "Asian Doe" is still unidentified.
Left out because the sources disagree or are not needed: the details of the bodies, the planning document's contents in detail, and the cause of Shannan Gilbert's death."""

def S(k, **kw):
    return {"k": k, **kw}

E, M = "extra/", "../media/"
IMAGES = {
    "parkway_aerial": M + "01_Ocean_Parkway_Road_on_Long_Island_2021.jpg", "causeway_sign": M + "04_Ficheiro_Robert_Moses_Parkway_Exit_on_the_Ocean_Pkwy.jpg",
    "scales": M + "05_Ficheiro_Scale_of_justice_gold.png",
    **{n: E + n + ".jpg" for n in ["clinton_big", "massapequa_preserve", "barrier_aerial", "parkway_lamps", "causeway_aerial", "parkway_wantagh", "fire_island_shoreline", "gilgo_beach_dunes", "gilgo_beach_wide", "hempstead_lake_park", "jones_beach_approach",
                                   "lirr_station", "manorville_pine_barrens", "massapequa_park_sign", "midtown_fifth_avenue", "oak_beach_road", "ocean_parkway_oak_beach",
                                   "penn_station_midtown", "riverhead_courthouse", "robert_moses_causeway", "south_shore_aerial_2025", "west_gilgo_parkway"]},
}
OUT = "Gilgo_Beach_full_documentary.mp4"
FOCUS = {}
STYLE = 2
TITLE = "The Gilgo Beach Serial Killings"
NOBG = ["scales"]
MAPS = {}
FALLBACK = {"oak_beach_road": "ocean_parkway_oak_beach", "ocean_parkway_oak_beach": "west_gilgo_parkway", "west_gilgo_parkway": "parkway_aerial", "parkway_aerial": "gilgo_beach_dunes",
            "gilgo_beach_dunes": "gilgo_beach_wide", "gilgo_beach_wide": "south_shore_aerial_2025", "south_shore_aerial_2025": "jones_beach_approach", "jones_beach_approach": "robert_moses_causeway",
            "robert_moses_causeway": "causeway_sign", "causeway_sign": "gilgo_beach_wide", "fire_island_shoreline": "gilgo_beach_wide", "hempstead_lake_park": "manorville_pine_barrens",
            "manorville_pine_barrens": "gilgo_beach_dunes", "lirr_station": "massapequa_park_sign", "massapequa_park_sign": "south_shore_aerial_2025", "midtown_fifth_avenue": "penn_station_midtown",
            "penn_station_midtown": "midtown_fifth_avenue", "riverhead_courthouse": "midtown_fifth_avenue", "clinton_big": "riverhead_courthouse", "scales": "riverhead_courthouse"}
MONTAGE = ["parkway_aerial", "gilgo_beach_dunes", "oak_beach_road", "massapequa_park_sign", "midtown_fifth_avenue", "manorville_pine_barrens", "riverhead_courthouse", "clinton_big", "gilgo_beach_wide"]
CREDIT_TAIL = ("Place photographs via Wikimedia Commons (CC BY, CC BY-SA, see credits list); the scales-of-justice image (public domain). No photographs of victims are used.\n")

KEYS = """Gilgo Beach Heuermann Shannan Gilbert Brainard-Barnes Barthelemy Waterman Costello Costilla Taylor Mack Vergata Burke Tierney Mazzei Avalanche Massapequa Manorville
Oak Ocean Parkway Suffolk Long Island Brewer Dannemora Bittrolff Jackson Dykes""".split()

C1 = [
    (S('night', date='MAY 1, 2010, 4:51 AM', place='Oak Beach, Long Island, New York', cap=['A call to 911', 'Shannan Gilbert, 24'], tag='Oak Beach road today', bg='oak_beach_road', bgs=['oak_beach_road', 'parkway_lamps']), [
        'May the first, 2010. Four fifty-one in the morning. A gated community at Oak Beach, on the south shore of Long Island. A young woman named Shannan Gilbert, twenty-four, calls 911. She says that someone is after her, and that they are trying to kill her. She does not say where she is.',
        'She runs out of the house, and into the night. She knocks on a neighbour\'s door, and screams for help. And then she is gone.']),
    (S('big', lines=['She was', 'the reason', 'they searched.'], red=1, size=110, bg='ocean_parkway_oak_beach', bgs=['ocean_parkway_oak_beach', 'parkway_aerial']), [
        'Police started to search for Shannan Gilbert. And they found something much larger. Along a quiet road, called Ocean Parkway, they found the remains of people that no one had been looking for.']),
    (S('counter', items=[[10, 'sets of remains found by April 2011'], [12, 'years until an arrest'], [8, 'women the killer admitted to murdering']], title='Long Island, New York · 1993 to 2026', bg='gilgo_beach_wide', bgs=['gilgo_beach_wide', 'barrier_aerial']), [
        'Ten sets of remains in four months. Twelve years before an arrest. And in the end, eight women, whose killer, in court, admitted what he did.']),
    (S('big', lines=['A pizza crust.', 'A green truck.', 'A police chief.'], red=3, size=108, bg='parkway_wantagh'), [
        'By the end of this video, you will see three things. A discarded pizza crust, that led to an arrest. A green truck, that had been seen from the very beginning. And a police chief who, according to reports, kept the FBI away.']),
    (S('stage', title='The question', chips=['How did one man hide for 17 years?', 'Why did it take so long?', 'And who were the women?'], bg='massapequa_park_sign'), [
        'And you will see the question that has haunted Long Island. How did a man, with a job, a wife and children, hide for so long? And who were the women he killed?']),
    (S('chapter', n='CASE FILE 018', title='The Gilgo Beach Serial Killings', sub='Long Island, New York · 1993 to 2026', bg='gilgo_beach_dunes'), [
        'This is the case of the Gilgo Beach serial killings.']),
    (S('chapter', n=1, title='A call in the night', sub='May to December 2010', bg='ocean_parkway_oak_beach'), [
        'Part one. A call in the night.']),
    (S('stage', title='Shannan Gilbert', chips=['24 years old', 'Working at a client\'s home in Oak Beach', 'She said "they" were trying to kill her'], bg='oak_beach_road'), [
        'Shannan Gilbert was a young woman who worked as an escort. That night, she was at a client\'s house, in the gated community of Oak Beach. In the 911 call, she told the dispatcher that someone was after her. She was last seen soon after, running into the dark.']),
    (S('source', id='02_nbc_911_2022', pub='NBC NEWS  ·  911 TAPES RELEASED, MAY 2022'), [
        'It took twelve years for the recording of that call to be made public. A court ordered it in 2020, and the police released it in 2022.']),
    (S('night', date='DECEMBER 2010', place='Ocean Parkway, near Gilgo Beach', cap=['The search for Shannan', 'A police dog finds something else'], tag='West Gilgo Beach today', bg='west_gilgo_parkway', bgs=['west_gilgo_parkway', 'parkway_aerial']), [
        'In December 2010, police were searching along Ocean Parkway for Shannan Gilbert. Instead, they found the remains of a woman. And then another. Four women, all within a short distance of each other, wrapped in burlap, along a stretch of the road.']),
    (S('stage', title='The Gilgo Four', chips=['Maureen Brainard-Barnes, 25', 'Melissa Barthelemy, 24', 'Megan Waterman, 22 · Amber Lynn Costello, 27'], bg='gilgo_beach_dunes'), [
        'They became known as the Gilgo Four. Maureen Brainard-Barnes, twenty-five, a mother of two from Connecticut. Melissa Barthelemy, twenty-four, from upstate New York. Megan Waterman, twenty-two, from Maine, who had a three year old daughter. And Amber Lynn Costello, twenty-seven, from West Babylon.']),
    (S('stage', title='What they had in common', chips=['Young, and small in build', 'Found clients through online ads', 'Several were mothers'], bg='fire_island_shoreline'), [
        'They were young, and small. They had each advertised online, and gone to meet a stranger. Some were mothers, trying to pay rent. Several were struggling with money. And in the weeks that followed, the police found more.']),
    (S('stage', title='2011', chips=['March and April 2011: more remains found', 'Some from years earlier', 'A search that stretched to the Nassau County line'], bg='manorville_pine_barrens', bgs=['manorville_pine_barrens', 'jones_beach_approach']), [
        'In March and April 2011, more remains were found. Along the same road, and in the woods of Manorville, further east, and as far west as Jones Beach. By the end of that search, police had found at least ten people. Some had been there for years. And some belonged to cases that nobody had connected.']),
    (S('big', lines=['More than', 'one person?', 'Nobody knew.'], red=2, size=104, bg='manorville_pine_barrens'), [
        'Was this one killer, or several? In 2011, nobody knew.']),
]

C2 = [
    (S('chapter', n=2, title='Years of nothing', sub='2011 to 2022', bg='south_shore_aerial_2025'), [
        'Part two. Years of nothing.']),
    (S('stage', title='A dead end', chips=['Bodies of different ages and years', 'Not one witness', 'Not one clear suspect'], bg='south_shore_aerial_2025'), [
        'For years, the case went nowhere. There was no witness. There was no clear suspect. The women had been killed in different years, going back to the 1990s, and the remains had been left in different places.']),
    (S('stage', title='Shannan Gilbert\'s death', chips=['Her remains were found in December 2011, in a marsh', 'The medical examiner: accidental drowning (2012)', 'An independent autopsy: cause "undetermined"'], bg='barrier_aerial'), [
        'Shannan Gilbert\'s own remains were found in December 2011, in a marsh, about half a mile from where she was last seen. The county medical examiner said it was accidental drowning. A second, independent examiner found damage that suggested strangulation, but the official cause was left undetermined. Her mother, Mari Gilbert, never stopped saying that her daughter had been murdered. We should be clear: Gilbert was never charged as a victim of the same killer.']),
    (S('stage', title='A phone call from a stranger', chips=['July 2009: Melissa Barthelemy disappears', 'Her 15-year-old sister gets calls from her phone', 'A man mocks her, and says her sister is dead'], bg='midtown_fifth_avenue'), [
        'There was another detail, that is hard to hear. After Melissa Barthelemy disappeared in 2009, her fifteen year old sister began to receive calls from Melissa\'s phone. A man was on the line. His words were vulgar and mocking. He said that Melissa was dead. The police traced some of the calls to Midtown Manhattan and to Massapequa. But they could not identify him.']),
    (S('stage', title='The police chief', chips=['Suffolk County Police Chief James Burke', 'Reports said he kept the FBI out', 'Dec 2015: Burke is indicted'], bg='robert_moses_causeway'), [
        'And then there was a problem inside the police department itself. The Suffolk County police chief at that time was James Burke. According to reports in the New York Post, he did not want the FBI involved in the case. Federal agents had been looking into him over an assault.']),
    (S('source', id='01_nyp_burke_2015', pub='NEW YORK POST  ·  DECEMBER 2015'), [
        'In December 2015, Burke was indicted. The next day, the police commissioner announced that the FBI had officially joined the case. In 2016, Burke was sentenced to forty-six months in federal prison, for assault and conspiracy. It was a failure of trust, that cost years.']),
    (S('stage', title='A person of interest', chips=['2017: prosecutors named John Bittrolff', 'He had already been convicted of two other murders', 'His lawyer rejected the claim'], bg='causeway_aerial'), [
        'In 2017, a prosecutor said that a man named John Bittrolff, who had just been convicted of two other murders, might have committed some of the Gilgo Beach killings. His attorney rejected that. Nothing came of it.']),
    (S('stage', title='The belt', chips=['January 2020: police release photos of a belt', 'Letters "HM" or "WH" on the leather', 'Believed handled by the killer'], bg='parkway_lamps'), [
        'In January 2020, the police released a photograph of a belt, found near the parkway, with the letters HM or WH stamped on it. They believed the killer had handled it. It was a new clue, after ten years. But still, they had no name.']),
    (S('stage', title='Names for the nameless', chips=['2020: "Jane Doe No. 6" identified as Valerie Mack', '2023: "Fire Island Jane Doe" identified as Karen Vergata', 'Both identified through DNA'], bg='jones_beach_approach'), [
        'At the same time, the work to give names to the nameless continued. In 2020, remains found in 2000 and 2011 were identified as Valerie Mack, a young mother who had been in foster care, and who was never reported missing. In 2023, remains first found on Fire Island in 1996 were identified as Karen Vergata, who was thirty-four.']),
    (S('big', lines=['Twelve years.', 'No arrest.'], red=1, size=118, bg='gilgo_beach_wide'), [
        'Twelve years had gone by since the first four were found. And no arrest. Then, in 2022, something changed.']),
]

C3 = [
    (S('chapter', n=3, title='The green truck', sub='2022 to 2023', bg='massapequa_park_sign'), [
        'Part three. The green truck.']),
    (S('stage', title='A description from 2010', chips=['Amber Costello\'s roommate saw her client', 'A dark green Chevrolet Avalanche', 'A tip that "came in very early"'], bg='massapequa_preserve', bgs=['massapequa_preserve', 'massapequa_park_sign']), [
        'The break came from something that had been known since the very beginning. In 2010, Amber Costello\'s roommate told police about the man who had called her, and offered her two and a half thousand dollars. She described the man, and the truck he drove. A dark green, first generation Chevrolet Avalanche.']),
    (S('source', id='04_nyp_chevy_2023', pub='NEW YORK POST  ·  JULY 2023'), [
        'That tip was in the file from the beginning. But it took until March 2022 for investigators to match that kind of truck to a registered owner. His name was Rex Heuermann.']),
    (S('photo', img='massapequa_park_sign', tag='Massapequa Park, New York · CC BY-SA 4.0', cap=['Massapequa Park, where Heuermann lived']), [
        'Rex Heuermann was an architect, who worked in Manhattan. He lived in Massapequa Park, on Long Island, about fifteen minutes from where the bodies were found, in the house where he grew up. He had a wife, and two children. And he drove a green Avalanche that, it turned out, had been parked outside his home for years, even visible on online street maps.']),
    (S('stage', title='What investigators did', chips=['Cell phone records tied to three of the women', 'Burner phones, prosecutors said', 'A man who watched, without being seen'], bg='penn_station_midtown', bgs=['penn_station_midtown', 'lirr_station']), [
        'Investigators began to watch him. They found that a phone linked to him had contacted three of the victims. They found that he had used burner phones. And prosecutors said that an email account linked to him had been used to search for information about the investigation itself.']),
    (S('stage', title='January 2023', chips=['Outside his office in Manhattan', 'He threw away a pizza box', 'Investigators took the crust'], bg='midtown_fifth_avenue'), [
        'In January 2023, investigators collected a pizza crust that he had thrown away in the trash outside his office in Manhattan, and sent it to a laboratory.']),
    (S('big', lines=['DNA.', 'On a crust.', 'On a hair.'], red=1, size=116, bg='midtown_fifth_avenue'), [
        'The DNA on the pizza crust, they said, was a potential match to DNA from a hair found on the burlap that had wrapped one of the victims. They also said that hair found on or near three of the victims was a potential match to his wife, using bottles from the trash outside the house. Investigators said that his wife and children were out of state when the killings are believed to have taken place.']),
    (S('source', id='03_cnn_arrest_2023', pub='CNN  ·  JULY 2023'), [
        'On July the thirteenth, 2023, agents arrested Rex Heuermann near his office in Midtown Manhattan.']),
    (S('stage', title='The charges, step by step', chips=['July 2023: murders of Barthelemy, Waterman, Costello', 'January 2024: Brainard-Barnes', 'June and December 2024: Taylor, Costilla, Mack'], bg='south_shore_aerial_2025'), [
        'At first, he was charged with the murders of three women. Then, in January 2024, a fourth. And in June, and December 2024, three more, Jessica Taylor, Sandra Costilla and Valerie Mack. Sandra Costilla had been killed in 1993, which made the case much older than anyone had thought.']),
    (S('stage', title='The wife', chips=['His wife filed for divorce in 2023', 'She was not charged', 'The couple had two children'], bg='massapequa_park_sign'), [
        'His wife, Asa Ellerup, filed for divorce in 2023. She has not been charged with anything.']),
    (S('big', lines=['"I didn\'t', 'do this."'], red=1, size=122, bg='riverhead_courthouse'), [
        'After his arrest, in tears, he told his lawyer that he did not do this. And the case went to court.']),
]

C4 = [
    (S('chapter', n=4, title='The planning document', sub='2024 to 2026', bg='riverhead_courthouse'), [
        'Part four. The planning document.']),
    (S('source', id='07_cnn_hk2002_2024', pub='CNN  ·  2024'), [
        'In 2024, prosecutors told the court that investigators had found a document on a computer hard drive in his basement. A Word file, created in 2000, and changed over several years. Prosecutors described it as a blueprint, with headings for supplies, and problems, and what to do after. We will not describe it further. CNN said it had not seen the document itself.']),
    (S('stage', title='An architect\'s habits', chips=['Prosecutors: a detailed written plan', 'Recovered from a hard drive', 'The defense: the DNA is not reliable'], bg='riverhead_courthouse'), [
        'His defense said that the DNA evidence was not reliable. And that is what the fight in court was about. In 2025, a judge held hearings on a new kind of DNA testing, called whole genome sequencing, used on the hair evidence. It was a fight about science.']),
    (S('stage', title='The judge\'s ruling', chips=['2025: the court admits the new DNA evidence', 'The key evidence could go to a jury', 'A major fight lost by the defense']), [
        'The judge ruled that the evidence could be used at trial. The ruling was described as monumental, because it decided whether the key DNA could be used. After that, the pressure on the defense grew.']),
    (S('night', date='APRIL 8, 2026', place='Riverhead, Suffolk County Courthouse', cap=['1,000 days after his arrest', 'A guilty plea'], bg='riverhead_courthouse', tag='Riverhead courthouse today'), [
        'And then, on April the eighth, 2026, exactly one thousand days after his arrest, Rex Heuermann stood in a packed courtroom in Riverhead. He was asked if he was pleading guilty, voluntarily, of his own free will. He said yes.']),
    (S('stage', title='What he admitted', chips=['Seven murder charges: guilty', 'An eighth woman: Karen Vergata', 'He said he strangled all eight women'], bg='riverhead_courthouse'), [
        'He pleaded guilty to seven murders. And he admitted to an eighth, the murder of Karen Vergata. He said that he had strangled all eight women, and hidden their remains on Long Island, between 1993 and 2010. His lawyer said that at one point, he told his team that he wanted to plead guilty.']),
    (S('source', id='14_cnn_sentencing_2026', pub='CNN  ·  17 JUNE 2026'), [
        'On June the seventeenth, 2026, he was sentenced. Three terms of life without parole, and four terms of twenty-five years to life. The maximum. He is now held at Clinton Correctional Facility, in Dannemora, New York.']),
    (S('quote', text='I assume you are a little bit sorry for the eight women you strangled. Eight that we know of.', who='Judge Timothy Mazzei to Heuermann at sentencing, June 17, 2026 (CBS New York)', bg='riverhead_courthouse'), [
        'Heuermann said very little. The judge did not.']),
    (S('stage', title='The families', chips=['More than a dozen relatives spoke', '"I never knew what it was like to have a mother."', 'Liliana Waterman, daughter of Megan Waterman'], bg='gilgo_beach_dunes'), [
        'More than a dozen relatives spoke, some of them in tears. Joanne Mack, Valerie\'s mother, said that what he had done was beyond what words can express. Liliana Waterman, the daughter of Megan Waterman, said, I never knew what it was like to have a mother.']),
    (S('stage', title='Remembered as people', chips=['Valerie Mack: "a fire inside of her"', 'Jessica Taylor: "pure sunshine"', 'Their families made them three-dimensional'], bg='fire_island_shoreline'), [
        'The families wanted the world to see them as more than a grainy photograph and a short description. Valerie Mack had a fire inside of her that lit up the world around her, her sister said. Jessica Taylor, who would have turned forty-three that day, was pure sunshine, her cousins said.']),
]

C5 = [
    (S('chapter', n=5, title='What is left', sub='Unanswered questions', bg='gilgo_beach_dunes'), [
        'Part five. What is left.']),
    (S('stage', title='Still unidentified', chips=['"Asian Doe", found in 2011', 'A young person, 17 to 23, likely of Chinese ancestry', 'Wearing women\'s clothing · a possible sex worker'], bg='gilgo_beach_wide'), [
        'Not every victim has been named. One person found at Gilgo Beach in 2011 is still known only as Asian Doe. A young person, aged between seventeen and twenty-three, who may have been a transgender woman, and who was killed at least five years before the remains were found. In 2024, prosecutors released new facial reconstructions, hoping that someone would recognize them.']),
    (S('source', id='08_nbc_asiandoe_2024', pub='NBC NEWS  ·  2024'), [
        'Heuermann has not been charged with that death. If you know anything, the Suffolk County District Attorney\'s office wants to hear from you.']),
    (S('stage', title='Two victims from a different case', chips=['Tanya Jackson, a US Army veteran, and her 2-year-old daughter Tatiana Dykes', 'Found in the same area, in 1997 and 2011', 'Police: not connected to the Long Island killings'], bg='jones_beach_approach'), [
        'And there are two more people found in the same area, who are not part of this case. Tanya Jackson, an army veteran, and her two year old daughter, Tatiana Dykes, disappeared in 1997. They were identified in 2025. Police no longer believe their deaths are connected to the Long Island serial killings. In December 2025, Tatiana\'s father was arrested and charged with their murders.']),
    (S('stage', title='Shannan Gilbert', chips=['Her death: still officially "undetermined"', 'Heuermann was not charged in her death', 'Her mother, Mari Gilbert, has since died'], bg='oak_beach_road'), [
        'And Shannan Gilbert, the woman whose disappearance started it all. Her death is still listed as undetermined. Heuermann was not charged in it. Her mother, who fought for years to be heard, has since died.']),
    (S('stage', title='What went wrong', chips=['The truck tip was not matched until 2022', 'A police chief kept the FBI out', 'Some women were never reported missing'], bg='causeway_aerial', bgs=['causeway_aerial', 'robert_moses_causeway']), [
        'What went wrong? A tip about a green truck, that was known in 2010, was not matched to a name until 2022. A police chief, according to reports, kept the FBI away. And, above all, some of these women were never reported missing. Nobody was looking for them.']),
    (S('photo', img='ocean_parkway_oak_beach', tag='Ocean Parkway, Long Island · CC BY-SA 4.0', cap=['Ocean Parkway']), [
        'Today, Ocean Parkway is a quiet road along the beach, just like before.']),
    (S('big', lines=['Eight women.', 'Eight names.'], red=1, size=118, bg='gilgo_beach_wide'), [
        'Sandra Costilla. Karen Vergata. Valerie Mack. Jessica Taylor. Maureen Brainard-Barnes. Melissa Barthelemy. Megan Waterman. Amber Lynn Costello.']),
    (S('big', lines=['Who should', 'have looked sooner?'], red=1, size=112, bg='gilgo_beach_dunes'), [
        'The case is closed in court, but not in memory. Who should have looked sooner? Tell us in the comments, and follow for the next case.']),
]

CHAPTERS = [C1, C2, C3, C4, C5]
