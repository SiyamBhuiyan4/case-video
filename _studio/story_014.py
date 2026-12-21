"""Case 014: The D.C. sniper attacks. Each scene is (animation, narration lines). Edit style 2 (2.5D).
Facts: archival_record.md (Wikipedia, revision 1390051446); CNN (24 Oct, 26 Oct and 1 Nov 2002; 2009 and 2010 stories); VOA (22 Oct 2002); BBC News (2003);
NBC News (2006); OPB (2021); WTOP (2024, 2026); the FBI case page (evidence photographs). Written to the 2026-12-16 hook rules and the 2026-12-17 edit style 2.
No gore: the shootings are said in plain words. The victims are named with respect, and each is shown as a person, not as a number.
Told carefully: the killers' own words and plans are given only as testimony or as letters quoted by CNN; the motive is told as 'investigators suggested' and 'Malvo testified'.
Left out because the sources disagree: the total count (16 or 17 killed in all, depending on how earlier cases are counted), so the film says "ten people were killed in the October attacks".
"""

def S(k, **kw):
    return {"k": k, **kw}

E, M = "extra/", "../media/"
IMAGES = {
    "map": M + "01_Beltway_sniper_map.png", "moose": E + "moose_big.jpg", "caprice": M + "03_D.C._Sniper_1990_Chevrolet_Caprice.png",
    "trunk": E + "trunk_big.jpg", "rifle": M + "05_D.C._Sniper_Bushmaster_XM-15_Rifle.png",
    "rest": M + "06_D.C._Sniper_Rest_Area_Aerial_View.png", "rest2": M + "07_D.C._Sniper_Rest_Stop_Area_Aerial_View.png",
    "muhammad": M + "08_John_Allen_Muhammad.png", "irbrown": M + "09_Laura_Bush_visits_with_D.C._sniper_survivor_Iran_Brown_in_D.C._12_Dece.jpg",
    "memorial": M + "10_SniperMemorialViewOverPond.jpg",
    **{n: E + n + ".jpg" for n in ["bellingham_wa", "beltway_i495", "dc_skyline_night", "fredericksburg_street", "fredericksburg_va", "montgomery_al",
                                   "montgomery_woods", "rockville_md", "silver_spring_md", "tarot_card"]},
}
OUT = "DC_Sniper_full_documentary.mp4"
FOCUS = {"moose": 0.1, "muhammad": 0.1, "irbrown": 0.2}
STYLE = 2
TITLE = "The Beltway Sniper"
NOBG = "moose muhammad irbrown map caprice trunk rifle tarot_card".split()
MAPS = {}
FALLBACK = {"beltway_i495": "dc_skyline_night", "dc_skyline_night": "rest", "rockville_md": "silver_spring_md", "silver_spring_md": "beltway_i495",
            "fredericksburg_va": "fredericksburg_street", "fredericksburg_street": "beltway_i495", "montgomery_al": "montgomery_woods", "montgomery_woods": "beltway_i495",
            "bellingham_wa": "montgomery_woods", "memorial": "dc_skyline_night", "rest": "rest2", "rest2": "beltway_i495", "tarot_card": "caprice", "trunk": "caprice",
            "rifle": "caprice", "caprice": "beltway_i495", "map": "beltway_i495", "moose": "rockville_md", "muhammad": "caprice", "irbrown": "memorial"}
MONTAGE = ["trunk", "tarot_card", "beltway_i495", "moose", "rockville_md", "fredericksburg_va", "dc_skyline_night", "memorial", "muhammad"]
CREDIT_TAIL = ("Case pictures via Wikimedia Commons, public domain: the Chevrolet Caprice, its trunk, the rifle and the rest stop (FBI), the Tarot card (FBI), "
               "Charles Moose, John Allen Muhammad (U.S. Army), Laura Bush with Iran Brown (U.S. government); sniper attack map, CC BY-SA 3.0; "
               "memorial, CC BY 3.0; other place photos see sources.md.\n")

KEYS = """Muhammad Malvo Moose Montgomery Maryland Virginia Washington Beltway Caprice Bushmaster Tarot God Brown Bowie Tasker Hopper Ashland Franklin Johnson Meyers
Bridges Charlot Martin Buchanan Walekar Ramos Lewis-Rivera Seawell Myersville Donahue Smith Lantz Roper Mildred Tacoma Tucson Gaeta Parker Adams""".split()

C1 = [
    (S('night', date='AROUND 12:15 AM, OCTOBER 24, 2002', place='A rest stop off Interstate 70, near Myersville, Maryland', cap=['A phone call to 911', 'Ron Lantz, truck driver'], bg='rest', tag='Aerial view · FBI · public domain'), [
        'Just after midnight, on October the twenty-fourth, 2002. A rest stop on Interstate 70, in western Maryland. A truck driver named Ron Lantz is looking at a car.',
        'It is a dark blue Chevrolet Caprice, with New Jersey license plates. He has just heard on the news that police are looking for a car exactly like it. He talks it over with another driver. And then he calls 911.']),
    (S('stage', title='What the country was afraid of', chips=['Three weeks of shootings', 'Ten people killed', 'A white box truck, the police said'], bg='dc_skyline_night', bgs=['dc_skyline_night', 'beltway_i495']), [
        'For three weeks, the Washington area had lived in fear. Ten people had been shot dead in the October attacks, and three more were critically wounded. People crouched down as they pumped gas. Parents kept their children inside school.',
        'And police had spent all that time looking for the wrong vehicle. A white box truck.']),
    (S('photo', img='caprice', tag='Real photo · FBI · public domain', cap=['The blue 1990 Chevrolet Caprice']), [
        'The real car was this one. A worn blue Caprice, which had been a police car years before. And the police had already come across it, and checked its plates, several times.']),
    (S('big', lines=['They had', 'already seen', 'the car.'], red=2, size=112, bg='beltway_i495'), [
        'Think about that. The car that was behind the most frightening weeks in the history of the Washington area had been in front of the police, again and again. And they let it go.']),
    (S('counter', items=[[10, 'people killed in October'], [3, 'critically wounded'], [3, 'weeks of fear']], title='Washington area · October 2002', bg='dc_skyline_night'), [
        'Ten dead. Three critically wounded. And three weeks in which nobody in the capital region felt safe.']),
    (S('big', lines=['A tarot card.', 'A modified trunk.', 'A trucker\'s truck.'], red=3, size=100), [
        'By the end of this video, you will see three things. A tarot card, left at a school. A car trunk that had been turned into a hiding place for a rifle. And a truck driver who helped to close the trap.']),
    (S('stage', title='The question', chips=['Who would shoot strangers', 'at gas stations and schools?', 'And why did nobody stop them?']), [
        'And you will see the question that haunted this case. Why would anyone do this? And why did it take three weeks to find them?']),
    (S('chapter', n='CASE FILE 014', title='The Beltway Sniper', sub='Washington, D.C. area · October 2002', bg='beltway_i495'), [
        'This is the case of the D.C. sniper attacks.']),
    (S('chapter', n=1, title='Two days in October', sub='October 2 and 3, 2002', bg='rockville_md'), [
        'Part one. Two days in October.']),
    (S('night', date='OCTOBER 2, 2002', place='Aspen Hill and Wheaton, Maryland', cap=['A shot through a shop window', 'James Martin, 55'], bg='silver_spring_md', tag='Silver Spring, Maryland today'), [
        'At 5:20 p.m. on Wednesday, October the second, a bullet comes through the window of a craft store in Aspen Hill, Maryland. It narrowly misses a cashier, Ann Chapman. Nobody is hurt, so people think it is random, and nobody worries.',
        'An hour later, a man named James Martin, fifty-five, is shot and killed, in the parking lot of a grocery store in Wheaton. He was a program analyst at NOAA.']),
    (S('stage', title='October 3: the morning', chips=['7:41 am · James "Sonny" Buchanan, 39', '8:12 am · Prem Kumar Walekar, 54', '8:37 am · Sarah Ramos, 34', '9:58 am · Lori Ann Lewis-Rivera, 25'], bg='silver_spring_md', bgs=['silver_spring_md', 'rockville_md']), [
        'The next morning, four more people are shot dead, in about two hours. Sonny Buchanan, a landscaper, was mowing the grass at a car dealership. Prem Kumar Walekar, a taxi driver, was putting gas in his cab. Sarah Ramos, a babysitter, was sitting on a bench, reading a book. And Lori Ann Lewis-Rivera was vacuuming her van at a gas station.']),
    (S('night', date='OCTOBER 3, 2002, 9:20 PM', place='Georgia Avenue, Washington, D.C.', cap=['Pascal Charlot, 72'], bg='dc_skyline_night', tag='Washington, D.C. at night'), [
        'That night, in Washington, D.C., a seventy-two year old retired carpenter named Pascal Charlot was walking along Georgia Avenue. He was shot. He died less than an hour later.',
        'Six people were dead in about fifteen hours.']),
    (S('stage', title='A pattern, at last', chips=['One bullet each', 'Shot from a distance', 'The killer vanished each time'], bg='beltway_i495'), [
        'In every case, there was a single shot, fired from a distance. And in every case, the killer was gone before anyone could see. Police had not even seen it as a pattern until after the last shooting on October the third.']),
    (S('stage', title='Code blue', chips=['Schools kept children inside', 'No recess, no outdoor sport', 'Parents picked up their children early'], bg='rockville_md'), [
        'The police chief of Montgomery County, Charles Moose, told parents that schools were on code blue alert, with children kept indoors. Many parents picked up their children early. Schools across the area locked down, with no recess and no outdoor classes.']),
    (S('photo', img='moose', name=None, tag='Real photo · public domain', cap=['Chief Charles Moose, Montgomery County']), [
        'Moose became the face of the hunt. Dozens of agencies helped him, the FBI, the ATF, the Secret Service, the US Marshals, and police from several states. But the first clues were weak.']),
    (S('stage', title='What police had', chips=['A white box truck, seen leaving', 'Then witnesses saw a blue Caprice', 'A .223 rifle, they thought'], bg='beltway_i495', bgs=['beltway_i495', 'dc_skyline_night']), [
        'After the first shooting, a witness had heard a popping noise and seen a white box truck leaving. After the shooting in Washington, others saw a blue Chevrolet Caprice. Police believed that all the killings were carried out with a .223 caliber rifle.']),
    (S('big', lines=['The shooting', 'was only', 'starting.'], red=1, size=114, bg='rockville_md'), [
        'By Friday night, October the fourth, ballistics showed that seven shootings were linked to the same gun. And then the shooters moved on, to other places, and a new kind of target.']),
]

C2 = [
    (S('chapter', n=2, title='Call me God', sub='October 4 to 22, 2002', bg='tarot_card'), [
        'Part two. Call me God.']),
    (S('night', date='OCTOBER 7, 2002, 8:09 AM', place='Benjamin Tasker Middle School, Bowie, Maryland', cap=['Iran Brown, 13'], bg='silver_spring_md', tag='Maryland today'), [
        'October the seventh, 8:09 in the morning. Bowie, Maryland. A thirteen year old boy, Iran Brown, arrives at Benjamin Tasker Middle School. He is shot in the chest, and critically wounded. He survived, and later testified at the trial.']),
    (S('photo', img='tarot_card', tag='Real FBI photo · public domain', cap=['The Death card, left at the school']), [
        'At the scene, police found a shell casing, and something else. A tarot card, the Death card. On the front, it said, call me God. On the back, on three lines, it said, for you mister police. Code, call me God. Do not release to the press.']),
    (S('big', lines=['"Call me God."'], red=1, size=128, bg='tarot_card'), [
        'The shooter wanted a conversation with the police. And that fact would make the case stranger, and more dangerous.']),
    (S('stage', title='Spreading out', chips=['Oct 4: Caroline Seawell, wounded', 'Oct 9: Dean Meyers, 53, killed', 'Oct 11: Kenneth Bridges, 53, killed'], bg='fredericksburg_va', bgs=['fredericksburg_va', 'fredericksburg_street']), [
        'The shootings now covered a wider area, with two or three days between them. On October the fourth, Caroline Seawell was wounded in Spotsylvania, Virginia. On October the ninth, Dean Meyers was shot dead at a gas station near Manassas. On October the eleventh, Kenneth Bridges was shot dead at a gas station off Interstate 95, near Fredericksburg.']),
    (S('photo', img='fredericksburg_street', tag='Fredericksburg, Virginia · today', cap=['Fredericksburg, Virginia']), [
        'Gas stations began to hang tarps to hide their customers. Some people crouched as they pumped. Others waited in their cars. A whole region changed how it lived.']),
    (S('stage', title='October 14', chips=['Linda Franklin, 47, an FBI analyst', 'Shot at a Home Depot, Falls Church', 'A false witness misled police'], bg='beltway_i495'), [
        'On October the fourteenth, Linda Franklin, an FBI intelligence analyst, was shot dead in a parking lot at a Home Depot in Falls Church, Virginia. Police thought they had a good lead from a witness. But the witness was lying, and he was later convicted of interfering with the investigation.']),
    (S('stage', title='Ashland, Virginia', chips=['Oct 19: Jeffrey Hopper, 37, shot', 'He survived', 'A four-page letter in the woods']), [
        'On October the nineteenth, in Ashland, Virginia, Jeffrey Hopper was shot outside a steakhouse. His wife Stephanie called out to passersby, who phoned for an ambulance, and he survived. In the woods nearby, police found a letter of four pages.']),
    (S('source', id='cnn_2002_letter', pub='CNN.COM  ·  26 OCTOBER 2002'), [
        'The letter demanded ten million dollars. And it contained a threat, in which the writer spoke directly to the police, about the children of the region.']),
    (S('source', id='voa_2002_ashland', pub='VOICE OF AMERICA  ·  22 OCTOBER 2002'), [
        'Chief Moose read part of it in public. Your children are not safe, anywhere, at any time. After that, more schools cancelled field trips and outdoor sport, and some schools closed for the day.']),
    (S('stage', title='A mistake', chips=['Oct 21: two men arrested near Richmond', 'A white van, no link to the shooter', 'They were deported'], bg='dc_skyline_night'), [
        'The pressure was enormous, and police made mistakes. On October the twenty-first, officers arrested two men with a white van at a gas station near Richmond. They had nothing to do with the shootings. They were held in federal custody, and later deported.']),
    (S('night', date='OCTOBER 22, 2002, 5:56 AM', place='Grand Pre Road, Aspen Hill, Maryland', cap=['Conrad Johnson, 35'], bg='rockville_md', tag='Montgomery County today'), [
        'On October the twenty-second, at 5:56 in the morning, a bus driver named Conrad Johnson, thirty-five, was standing on the steps of his bus, in Aspen Hill. He was shot. He died of his injuries. Ballistics experts later confirmed him as the tenth person to die in the Beltway shootings.']),
    (S('big', lines=['Ten people.', 'Three weeks.'], red=2, size=118, bg='beltway_i495'), [
        'Ten people had been killed. And the investigators were running out of time. But behind the scenes, they were closer than anyone knew.']),
]

C3 = [
    (S('chapter', n=3, title='The clues they missed', sub='October 17 to 24, 2002', bg='montgomery_al'), [
        'Part three. The clues they missed.']),
    (S('stage', title='A phone call', chips=['The shooter calls the police', 'He boasts about a killing in "Montgomery"', 'The call is traced to a pay phone in Virginia']), [
        'The shooter, or one of them, had called the police. The call was traced to a pay phone at a gas station in Henrico County, Virginia. Police arrived a few minutes too late, and detained the people in a van at another phone at the same junction.',
        'But during the call, the caller boasted about his cleverness, and mentioned an earlier, unsolved murder, in Montgomery.']),
    (S('photo', img='montgomery_al', tag='Montgomery, Alabama · today', cap=['Montgomery, Alabama']), [
        'Detectives looked, and found it. In Montgomery, Alabama, on September the twenty-first, a liquor store clerk named Claudine Parker had been shot and killed in a robbery. Her coworker, Kellie Adams, was critically wounded, and survived.']),
    (S('big', lines=['One', 'fingerprint.'], red=1, size=124, bg='montgomery_woods'), [
        'On October the seventeenth, authorities said they matched a fingerprint from the liquor store to one found at the school in Bowie, Maryland. It belonged to a seventeen year old named Lee Boyd Malvo, who had been fingerprinted in an earlier arrest in Washington State.']),
    (S('stage', title='Who is Malvo?', chips=['Fingerprinted in Washington State', 'Close to John Allen Muhammad', 'Muhammad: a former soldier, then 41'], bg='bellingham_wa'), [
        'When detectives looked into Malvo, they found a close tie to a man named John Allen Muhammad. Muhammad was forty-one years old. He had served in the army. His ex-wife, who had a protective order against him, lived near the Beltway, in Clinton, Maryland.']),
    (S('photo', img='muhammad', name=None, tag='Real photo · U.S. Army · public domain', cap=['John Allen Muhammad, in the Army']), [
        'Investigators also found out about a car that Muhammad had bought in New Jersey. A 1990 Chevrolet Caprice.']),
    (S('stage', title='Missed three times', chips=['Oct 3: stopped in Washington for stop signs', 'Oct 8: a man asleep in the car, Baltimore', 'The plates were checked near shootings'], bg='trunk'), [
        'And here is the part that is hard to believe. Police found that the Caprice\'s plates had been checked several times, near shooting scenes, in several places. On October the third, police in Washington stopped the car for running two stop signs. That was two hours before Pascal Charlot was shot.',
        'On October the eighth, officers in Baltimore found the Caprice parked, with a man asleep inside. They saw that his license was from Washington State, and the car was registered in New Jersey. But they did not question him much, and they did not search the car.']),
    (S('big', lines=['Nobody put', 'it together.'], red=1, size=116, bg='dc_skyline_night'), [
        'Nobody put it together. The computers did not show the car as connected to any crime. And everybody was looking for a white van.']),
    (S('stage', title='Stop and think like a detective', chips=['Witnesses: a white box truck', 'Other witnesses: a blue sedan', 'A fingerprint from Alabama'], bg='tarot_card', bgs=['tarot_card', 'trunk']), [
        'Stop here and think like a detective. You have a white truck, a blue sedan, a tarot card, a call from a pay phone, and a fingerprint from Alabama. Which clue would you follow first? Tell us in the comments. The answer is coming.']),
    (S('quote', text='You have indicated that you want us to do and say certain things. You have asked us to say, "We have caught the sniper like a duck in a noose." We understand that hearing us say this is important to you.',
       who='Chief Charles Moose, speaking to the shooter through the press, October 23, 2002 (Wikipedia)', bg='rockville_md'), [
        'On October the twenty-third, Chief Moose spoke directly to the shooter, through the news cameras. He had a message for him.']),
    (S('big', lines=['Midnight.', 'A new alert.'], red=1, size=118, bg='beltway_i495'), [
        'And around midnight, authorities told the public to look for something completely different. A dark blue 1990 Chevrolet Caprice, with New Jersey plates. At last, they asked the public to look for the right car.']),
]

C4 = [
    (S('chapter', n=4, title='The rest stop', sub='October 24, 2002', bg='rest2'), [
        'Part four. The rest stop.']),
    (S('source', id='cnn_2002_trucker', pub='CNN.COM  ·  24 OCTOBER 2002'), [
        'Ron Lantz told CNN that he was no hero, and that he planned to share any reward money with the victims of the attacks. Other accounts also name a refrigerator mechanic, Whitney Donahue, who called 911 from the same rest stop. Either way, ordinary people on a long night shift did what any of us hope we would do.']),
    (S('photo', img='rest', tag='Aerial view of the rest stop · FBI · public domain', cap=['The rest stop on Interstate 70']), [
        'A Maryland state trooper, D. Wayne Smith, was the first to arrive. He used his unmarked car to block the exit, by parking it sideways between two tractor-trailers. As more troopers came, they quietly sealed the rest area at both ends. The two men inside did not know.']),
    (S('stage', title='The roadblock', chips=['A truck driver, Ron Lantz, had spotted the car', 'His truck blocked the exit', 'The exit was sealed'], bg='beltway_i495'), [
        'At the scene, someone suggested that Lantz move his truck to block the exit, and he did. Together with the troopers, it completed the roadblock. About fifteen or twenty minutes later, he said, the place was full of FBI.']),
    (S('big', lines=['3:19 a.m.'], red=1, size=140, bg='rest2'), [
        'At 3:19 in the morning, with the escape routes sealed, SWAT officers moved in. They found John Allen Muhammad and Lee Boyd Malvo sleeping in the car. They were arrested on federal weapons charges.']),
    (S('photo', img='rifle', tag='Real FBI photo · public domain', cap=['The Bushmaster XM-15 rifle']), [
        'In a bag in the car, they found a stolen Bushmaster rifle, with a bipod. Ballistics tests later linked it to eleven of the fourteen shootings, including one in which nobody was hurt.']),
    (S('photo', img='trunk', tag='Real FBI photo · public domain', cap=['The trunk of the Caprice']), [
        'And then they saw the trunk. It had been modified, to turn the car into what investigators called a rolling sniper\'s nest. The back seat could be moved, so that a person could climb through, and lie in the trunk, and shoot through a small hole near the license plate.']),
    (S('stage', title='The way they worked', chips=['A rifle with a sight for 300 metres', 'A shooter hidden inside the car', 'A planned route away from each scene'], bg='trunk'), [
        'The rifle had a holographic sight, effective at up to three hundred metres. The shooter could stay hidden, with the car parked, and nobody would notice. It helps to explain why witnesses saw so little.']),
    (S('stage', title='Before October', chips=['Feb 2002: Keenya Cook, 21, Tacoma', 'Mar 2002: Jerry Taylor, 60, Tucson', 'Sept 2002: shootings in Maryland, Georgia, Alabama, Louisiana'], bg='montgomery_al'), [
        'The arrest also helped police to link earlier crimes. In February 2002, a young woman named Keenya Cook was shot at her aunt\'s door in Tacoma, Washington. In March, Jerry Taylor was shot on a golf course in Tucson, Arizona. In September, there were more shootings, in Maryland, Atlanta, Montgomery and Baton Rouge. Some people were killed. Some survived.']),
    (S('big', lines=['The sniper', 'was a team.'], red=1, size=118, bg='rest'), [
        'And now police could say what the world had not known. There was not one sniper, but two. A man of forty-one, and a boy of seventeen.']),
]

C5 = [
    (S('chapter', n=5, title='The trials', sub='2003 to today', bg='memorial'), [
        'Part five. The trials.']),
    (S('stage', title='Virginia, fall 2003', chips=['Trials moved to Chesapeake and Virginia Beach', 'Muhammad: death sentence', 'Malvo: life without parole']), [
        'The first trials were held in the fall of 2003, in the Virginia cities of Chesapeake and Virginia Beach, more than a hundred miles from the nearest attack. Both men were found guilty. The jury recommended death for Muhammad. For Malvo, who was a minor, the jury recommended life in prison, and the judges agreed.']),
    (S('source', id='bbc_2003_guilty', pub='BBC NEWS  ·  2003'), [
        'At the trial, Iran Brown, the youngest victim, took the stand. He had been thirteen years old when he was shot.']),
    (S('stage', title='The law changes', chips=['March 2005: Roper v. Simmons', 'No execution for crimes under 18', 'Malvo would never face death']), [
        'In March 2005, the Supreme Court ruled, in a different case, that people cannot be executed for crimes committed when they were under eighteen. Malvo had been seventeen. After that, he could never face a death sentence.']),
    (S('stage', title='What was the motive?', chips=['Investigators: a plan to kill his ex-wife', 'Malvo testified: a plan for terror and money', 'Muhammad made no last statement'], bg='bellingham_wa'), [
        'Why did they do it? Investigators suggested that Muhammad wanted to kill his ex-wife, Mildred, whom he blamed for losing contact with his children, and that the other shootings were to hide that motive. Mildred herself said she was the intended target.',
        'Malvo, in court, told a very different story. He said the aim was to extort money from the government, and to start a camp to train boys to terrorize cities. Muhammad made no last statement.']),
    (S('source', id='nbc_2006_malvo_phases', pub='NBC NEWS  ·  2006'), [
        'In May 2006, in Maryland, Malvo took the stand against Muhammad. He said that he had lied at the Virginia trial, when he said he had been the shooter every time, in order to protect Muhammad. He said Muhammad had made him into a monster. And he said that he wanted to do what he could for the families, by letting the full story be told.']),
    (S('stage', title='Maryland, 2006', chips=['Muhammad: six life terms', 'Malvo: six life terms', 'Muhammad represented himself'], bg='rockville_md'), [
        'On May the thirtieth, 2006, a Maryland jury found Muhammad guilty of six murders. He had represented himself at the trial. He was sentenced to six life terms without parole. Malvo pleaded guilty to the same six murders, and was sentenced to life as well.']),
    (S('headline', pub='CNN', date='November 2009', title="D.C. sniper's execution met with grief, bitterness", mark=['execution', 'grief'], bg='dc_skyline_night'), [
        'On November the tenth, 2009, John Allen Muhammad was executed by lethal injection, at the Greensville Correctional Center, in Virginia. When he was asked if he had any last words, he said nothing. Twenty-seven people watched, including family members of victims.']),
    (S('headline', pub='CNN', date='2010', title="Sniper's apology brings closure, no justice", mark=['apology', 'closure'], bg='memorial'), [
        'In 2010, Lee Boyd Malvo wrote a letter of apology to one of the survivors, John Gaeta, who had been shot in the neck in Louisiana. The headline said it brought closure, but no justice.']),
    (S('photo', img='irbrown', name=None, tag='Real photo · White House · public domain', cap=['Iran Brown, who survived, with First Lady Laura Bush']), [
        'Some people lived. Iran Brown, who was thirteen. Caroline Seawell. Jeffrey Hopper. Kellie Adams. Paul LaRuffa. And others. Their lives changed for ever.']),
    (S('stage', title='A long afterlife', chips=['2017: his Virginia sentence overturned on appeal', '2021: Chief Moose died at 68', '2024: Malvo moved from a supermax prison']), [
        'The case has not ended. In 2017, Malvo\'s Virginia sentence was overturned on appeal. In 2021, Chief Charles Moose died, at sixty-eight. In 2024, Malvo was moved from Virginia\'s supermax prison.']),
    (S('stage', title='What changed', chips=['Computers did not link the car and the crimes', 'Agencies learned to share information', 'A region learned how fear spreads'], bg='memorial'), [
        'What did this case teach? That when many police forces work on one case, the most important clue can fall between them. A car can be checked three times, and still not be stopped. And a region of millions can be paralysed by two people and a car.']),
    (S('photo', img='memorial', tag='Brookside Gardens memorial · CC BY 3.0', cap=['A memorial built in 2004']), [
        'Remember the people. James Martin. Sonny Buchanan. Prem Kumar Walekar. Sarah Ramos. Lori Ann Lewis-Rivera. Pascal Charlot. Dean Meyers. Kenneth Bridges. Linda Franklin. Conrad Johnson. And all the others who were shot, and everyone who loved them.']),
    (S('big', lines=['Which clue', 'should they', 'have followed?'], red=3, size=108, bg='beltway_i495'), [
        'The sniper attacks of 2002 were solved by a stranger who made a phone call. But the car had already been in front of police several times. Which clue should they have followed? Tell us in the comments, and follow for the next case.']),
]

CHAPTERS = [C1, C2, C3, C4, C5]
