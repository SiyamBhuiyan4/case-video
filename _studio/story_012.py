"""Case 012: Israel Keyes. Each scene is (animation, narration lines). Edit style 2 (2.5D).
Facts: archival_record.md (Wikipedia, revision 1391328048); Alaska Public Media (5 Dec 2012, police account of the Koenig case); Anchorage Daily News (24 May and 2 Dec 2012);
ABC News (Feb 2013); KTRE 9 Lufkin (13 Aug 2013, FBI timeline); Vermont State Police (Currier case page); The Charley Project (Feldman); FBI audio (public domain);
FBI interview transcripts of 2012 (the landfill search). Written to the 2026-12-16 hook rules and the 2026-12-17 edit style 2.
No gore: the killings are said in plain words and never described.
Told carefully: only three murders are confirmed by name (Bill and Lorraine Currier, Samantha Koenig); Debra Feldman is "believed" by the FBI to be a victim;
the Washington State killings he claimed, and every other case he was asked about, are said to be unproven. The FBI number (eleven) is what the FBI believes, from what he told them.
Left out because the sources disagree: Bill Currier's age (49 or 50), the date of death (night of Dec 1, found Dec 2), details that only one secondary source gives."""

def S(k, **kw):
    return {"k": k, **kw}

E, M = "extra/", "../media/"
IMAGES = {
    "mug": M + "01_Israel_Keyes_FBI_mugshot.jpg", "commons": M + "02_Common_Grounds_Anchorage_Alaska.jpg",
    "matlake": M + "03_FBI_search_of_Matanuska_Lake.jpg", "cache1": M + "04_Israel_Keyes_Cache_1.jpg", "nykit": M + "05_Israel_Keyes_New_York_kill_kit.jpg",
    "alaskakit": E + "alaska_kill_kit.jpg", "cache2": E + "cache_2.jpg", "cache3": E + "cache_3.jpg", "foia": E + "military_foia.jpg",
    "adirondack": E + "adirondack_forest.jpg", "alcan": E + "alcan_highway.jpg", "anchorage": E + "anchorage_winter.jpg",
    "ancourt": E + "anchorage_courthouse.jpg", "eagle": E + "eagle_river_ak.jpg",
    "matahwy": E + "matanuska_highway.jpg", "essex": E + "essex_vermont.jpg", "tupper": E + "tupper_lake_ny.jpg",
    "deschutes": E + "deschutes_river_or.jpg", "crescent": E + "lake_crescent_wa.jpg", "colville": E + "colville_wa_woods.jpg",
    "hackensack": E + "hackensack_nj.jpg", "lufkin": E + "lufkin_texas.jpg", "neah": E + "neah_bay_wa.jpg",
    **{n: E + n + ".jpg" for n in ["adk_sign", "alaska_hwy2", "chugach", "eagle_park", "essex_brook"]},
}
OUT = "Israel_Keyes_full_documentary.mp4"
FOCUS = {"mug": 0.1}
STYLE = 2
TITLE = "The Phantom"
NOBG = "mug foia".split()
MAPS = {}
FALLBACK = {"alcan": "anchorage", "anchorage": "mug", "ancourt": "anchorage", "eagle": "alaskakit", "matahwy": "matlake",
            "essex": "adirondack", "tupper": "adirondack", "adirondack": "cache1", "deschutes": "colville", "crescent": "neah", "colville": "adirondack",
            "hackensack": "tupper", "lufkin": "commons", "neah": "crescent", "cache2": "cache1", "cache3": "cache1", "alaskakit": "nykit", "foia": "mug"}
MONTAGE = ["mug", "commons", "matlake", "cache1", "nykit", "alaskakit", "lufkin", "essex", "anchorage"]
CREDIT_TAIL = ("Case pictures via Wikimedia Commons, public domain (FBI): Israel Keyes photo, the Common Grounds coffee stand, the search of Matanuska Lake, "
               "the buried supply caches and the kill kits; Army record page by JAJN, CC BY-SA 4.0; other place photos see sources.md. "
               "Real recordings: FBI audio releases (U.S. Government works, public domain).\n")

KEYS = """Keyes Israel Colville Washington Alaska Anchorage Koenig Samantha Currier Bill Lorraine Essex Vermont Lufkin Texas Cotton Patch Henry Rayburn Goeden FBI
Parishville Blake Falls Eagle River Tupper Lake Feldman Hackensack Deschutes Army Neah Bay Matanuska Mindhunter Bundy Douglas Wells Fargo ransom
cache skulls eleven""".split()

C1 = [
    (S('night', date='MARCH 13, 2012', place='Lufkin, Texas', cap=['A routine traffic stop', 'Israel Keyes, 34'], bg='lufkin', tag='Lufkin, Texas today'), [
        'March the thirteenth, 2012. Lufkin, Texas. Police are watching the parking lots of hotels, looking for one particular rental car.',
        'When they find it, the driver is only going slightly over the speed limit. So they stop him, in the parking lot of a restaurant called the Cotton Patch Café.']),
    (S('stage', title='What the officers saw', chips=['Cash stained with bright ink', "An eighteen year old girl's bank card", 'Her mobile phone']), [
        'Inside the car, they notice cash stained with bright ink. It is the kind that a bank dye pack leaves behind, when it bursts during a robbery.',
        'And then they find a bank card, and a phone. They belong to an eighteen year old girl, who has been missing for six weeks.']),
    (S('photo', img='mug', name='Israel Keyes', tag='Real photo · FBI · public domain', side=['Israel Keyes', '34 years old', 'Arrested March 13, 2012']), [
        'The driver was Israel Keyes. He was thirty-four years old, a carpenter from Anchorage, Alaska. To the people who knew him, he was a quiet, hard-working man, and a father.']),
    (S('big', lines=['That stop was', 'only the', 'beginning.'], red=1, size=112, bg='lufkin'), [
        'What the police did not know yet was that this small stop in Texas had ended something that had run for more than ten years.',
        'Over the following months, he would tell the FBI that he had killed people in several states, and that he had buried weapons in the woods, years before he needed them.']),
    (S('source', id='ktre_lufkin_arrest', pub='KTRE 9 LUFKIN  ·  13 AUGUST 2013'), [
        'In the end, the FBI said it believed that Israel Keyes had killed eleven people.']),
    (S('counter', items=[[11, 'victims, says the FBI'], [3, 'confirmed by name'], [11, 'years, 2001 to 2012']], title='Israel Keyes', bg='alcan'), [
        'Eleven people, according to the FBI. But only three of them have ever been named for certain. The rest are still unknown.']),
    (S('big', lines=['A buried bucket.', 'A bank card.', 'His own voice.'], red=3, size=104), [
        'By the end of this video, you will see three things. A bucket, buried in the woods two years before it was used. A bank card, and the trail of cash machines that led the police to him.',
        'And the voice of Israel Keyes himself, on a real FBI recording.']),
    (S('stage', title='The question', chips=['How do you catch a killer', 'who follows no pattern?', 'And who is nobody to the police?']), [
        'And you will see the question that frightened investigators the most. How do you catch a killer who follows no pattern at all?']),
    (S('chapter', n='CASE FILE 012', title='The Phantom', sub='Alaska · 2001 to 2012', bg='anchorage'), [
        'This is the case of Israel Keyes.']),
    (S('chapter', n=1, title='The boy from Colville', sub='1978 to 1998', bg='colville'), [
        'Part one. The boy from Colville.']),
    (S('stage', title='Utah, 1978', chips=['Born January 7, 1978', 'Second of ten children', 'Raised near Colville, Washington'], bg='colville'), [
        'Israel Keyes was born on January the seventh, 1978, in Richmond, Utah. He was the second of ten children. In 1983, when he was five, the family moved to a remote piece of land near Colville, in Washington State.']),
    (S('photo', img='colville', tag='Colville National Forest · today', cap=['Near Colville, Washington']), [
        'They lived in a one-room cabin, with no electricity and no running water. Some of the children slept in a tent. The children hunted for their own food, chopped firewood, and worked on local farms.']),
    (S('stage', title='A closed world', chips=['Taught at home', 'A church that preached white supremacy', 'Cut off from other people'], bg='colville', bgs=['colville', 'crescent']), [
        'The children were taught at home. The family went to a church called The Ark, which followed a white supremacist ideology. Keyes later said it was like the Amish, a life without modern comforts.',
        'After his arrest, investigators said they suspected he had been abused by his father. That is as far as the record goes.']),
    (S('stage', title='A boy who hid it', chips=['Six foot two at fourteen', 'Hunted "anything with a heartbeat"', 'Fires in the woods, BB gun at neighbours\' houses'], bg='colville'), [
        'By fourteen he was six foot two. A classmate later said that his presence made her skin crawl. He hunted, he said, anything with a heartbeat. He shot at his neighbours\' houses with a BB gun, and he set fires in the woods.',
        'He later told investigators that he felt different from other people, and that he decided to keep it to himself.']),
    (S('stage', title='At sixteen', chips=['1994: arrested for shoplifting', 'Sold stolen guns', 'Built his first cabin']), [
        'In 1994 he was arrested for shoplifting, and given community service. He sold stolen guns to local people. And at sixteen, he built his first wooden cabin. He was becoming a very skilled carpenter. It was a skill that would later give him a respectable career, and a very good cover.']),
    (S('stage', title='He left the faith', chips=['The family moved to Maine', 'He told his parents he was an atheist', 'They threw him out']), [
        'The family later moved to Smyrna, in Maine. After an argument, Keyes told his parents that he no longer believed in God. They sent him away, and told his younger brothers and sisters never to speak to him again.',
        'He turned to Satanism. And, he later said, he planned a ritual murder.']),
    (S('photo', img='deschutes', tag='Deschutes River · today', cap=['The Deschutes River, Oregon']), [
        'In the summer of 1997 or 1998, he went to the Deschutes River, in Oregon, where a teenage girl was tubing with her friends. He attacked her. He had planned to kill her. But she begged for her life, and promised not to tell anyone, and he let her go.']),
    (S('big', lines=['"I wasn\'t', 'violent enough."'], red=2, size=120, bg='deschutes'), [
        'Years later, he told investigators what he thought of that day. I was too timid, he said. I wasn\'t violent enough. And he decided that he would not let that happen again.',
        'In April 1998, he enlisted in the Army. And for years afterwards, nobody who knew him had any idea what he had done.']),
]

C2 = [
    (S('chapter', n=2, title='Two lives', sub='1998 to 2011', bg='alcan'), [
        'Part two. Two lives.']),
    (S('stage', title='The soldier', chips=['Enlisted April 22, 1998', 'Fort Lewis, Fort Hood, the Sinai', 'Honourably discharged, 2001']), [
        'Keyes joined the United States Army on April the twenty-second, 1998. He served in the infantry, at Fort Lewis in Washington, at Fort Hood in Texas, and on a peacekeeping mission in the Sinai desert. He earned an Army Achievement Medal, and was honourably discharged in 2001.']),
    (S('photo', img='foia', tag='His Army record page · CC BY-SA 4.0', cap=['His military record']), [
        'Former soldiers remember a quiet man who kept to himself, and who drank heavily on weekends. In the Sinai, he once told another soldier that he would like to kill him.']),
    (S('photo', img='neah', tag='Cape Flattery, Neah Bay · today', cap=['Neah Bay, Washington']), [
        'After the Army, he settled in Neah Bay, on the Makah Indian Reservation, on the far north-western tip of the country. He met a girlfriend on the internet, and they had a daughter. They split up in 2004.']),
    (S('photo', img='crescent', tag='Lake Crescent · today', cap=['Lake Crescent, Washington']), [
        'Keyes later said that between 2001 and 2006 he killed several people in Washington State, and that he put some of them in lakes. But no one has ever confirmed who those people were, and no killing in Washington has been proved to be his.']),
    (S('stage', title='Alaska, 2007', chips=['Drove to Alaska in March 2007', 'Keyes Construction', 'A handyman, a builder, a father'], bg='alaska_hwy2', bgs=['alaska_hwy2', 'alcan']), [
        'In 2007 he drove through Canada to Alaska, and started a small business called Keyes Construction. To his clients, he was a handyman and a builder. To the people around him, he was a quiet man with a young daughter.']),
    (S('photo', img='anchorage', tag='Anchorage · today', cap=['Anchorage, Alaska']), [
        'On the outside, it was an ordinary life. But Keyes was running a second one, and he ran it like a business. He saved up air miles. And several times a year, he left Alaska, alone.']),
    (S('big', lines=['It was a', 'system.'], red=1, size=122, bg='alcan'), [
        'And this is what frightened investigators the most. Because it was a system.']),
    (S('stage', title='His rules', chips=['Fly to a far-away city', 'Rent a car, pay in cash', 'Phone switched off']), [
        'He would fly to a city, rent a car, and drive for hundreds of miles. He paid with cash. On the trips where he meant to kill, he kept his mobile phone turned off, so that no tower could place it near a crime. Then he flew home to Alaska.']),
    (S('clip', file='sfx/keyes_two_people.mp3', start=0.0, dur=21.5, bg='mug',
       said="Now, there is no one who knows me, or who has ever known me, who knows anything about me, really. They're going to tell you something that does not line up with anything I tell you, because I'm two different people, basically, and the only person who knows about what I'm telling you is me.",
       who='Israel Keyes, in an interview with the FBI, 2012', tag='Real recording · FBI · public domain'), [
        'This is how he described himself, in a real FBI recording.']),
    (S('stage', title='No pattern', chips=['Strangers, chosen at random', 'Not close to home', 'Nothing for a computer to match']), [
        'Remember that sentence. Two different people. Investigators said Keyes had no victim profile. He told them that he chose people at random. And that was what made him so hard to find. Police look for a pattern. Keyes had made sure that there was none.']),
    (S('photo', img='cache1', tag='FBI evidence photo · public domain', cap=['A cache buried near Blake Falls Reservoir']), [
        'And he prepared. Years before he needed them, he travelled to remote places, and buried supplies in containers. Investigators called them kill kits.']),
    (S('photo', img='nykit', tag='FBI evidence photo · public domain', cap=['A bucket hidden under rocks, New York']), [
        'One of them was a bucket, hidden under rocks beside a reservoir in the Adirondack woods, in upstate New York. Inside were a pistol, a silencer, spare magazines and ammunition.']),
    (S('stage', title='Where the kits were found', chips=['Blake Falls, New York', 'Eagle River, Alaska', 'More, he hinted, in Wyoming and Washington'], bg='eagle_park', bgs=['eagle_park', 'eagle']), [
        'The FBI recovered two kits, one in New York, and one near Eagle River, in Alaska. Keyes hinted at more, near Green River in Wyoming, and near Port Angeles in Washington. The FBI said that more caches may still exist.']),
    (S('stage', title='April 2009', chips=['A bank robbery in Tupper Lake, New York', 'Supplies buried in the woods', 'A woman vanishes from New Jersey'], bg='tupper', bgs=['tupper', 'adk_sign']), [
        'In April 2009 he flew from Alaska to the north-east. On that trip he robbed a bank in Tupper Lake, New York. And in the same days, a woman disappeared from her home in New Jersey.']),
    (S('photo', img='hackensack', tag='Hackensack · today', cap=['Hackensack, New Jersey']), [
        'Debra Feldman was forty-eight years old. She was last seen at her home in Hackensack on April the eighth, 2009. Keyes told the FBI that on that trip he took a woman from the east coast, and buried her near Tupper Lake.',
        'When agents showed him a photograph of Debra Feldman, he paused. I don\'t want to talk about her yet, he said. He never did.']),
    (S('source', id='charley_debra_feldman', pub='THE CHARLEY PROJECT  ·  MISSING PERSONS'), [
        'Her entry in a missing persons database says only this. She has never been heard from again.']),
    (S('quote', text="I probably know every single serial killer that's ever been written about. It's kind of a hobby of mine.",
       who="Israel Keyes, as quoted in J. T. Hunter's book 'Devil in the Darkness'", bg='adirondack'), [
        'Keyes studied other killers the way some people study a trade. As a young man he read Mindhunter, the book by the FBI profiler John Douglas. He admired Ted Bundy. And he learned from their mistakes. As he once put it, he knew every serial killer who had ever been written about.']),
    (S('big', lines=['Nobody was', 'looking', 'for him.'], red=3, size=116, bg='adirondack'), [
        'And in all those years, as far as anyone can tell, no police department in America had his name.',
        'In June 2011, he went to collect a kit that he had buried two years before.']),
]

C3 = [
    (S('chapter', n=3, title='Essex, Vermont', sub='June 2011', bg='essex'), [
        'Part three. Essex, Vermont.']),
    (S('night', date='JUNE 8, 2011', place='Essex, Vermont', cap=['Bill and Lorraine Currier'], bg='essex', tag='Essex, Vermont today'), [
        'June the eighth, 2011. Essex, Vermont, a quiet town near Burlington, on the other side of the continent from Alaska. Bill and Lorraine Currier are at home for the evening. They are a married couple, in their fifties, and they have never heard of Israel Keyes.']),
    (S('stage', title='How he found them', chips=['Flew from Alaska to Chicago', 'Rented a car, drove 1,000 miles', 'Collected a kit buried in 2009'], bg='essex', bgs=['essex', 'adirondack']), [
        'A few days earlier, Keyes had flown from Alaska to Chicago. He rented a car, and drove about a thousand miles to the east. He had a kill kit that he had buried two years before, and he went to collect it.']),
    (S('stage', title='No reason', chips=['He had never met them', 'Nothing connected them to him', 'Chosen at random'], bg='essex_brook', bgs=['essex_brook', 'essex']), [
        'He had never met the Curriers. Nothing connected them to him, or to Alaska. He told the FBI that he chose their home at random.']),
    (S('big', lines=['That night,', 'they vanished.'], red=1, size=118, bg='essex'), [
        'That night, Bill and Lorraine Currier disappeared. The next day, neither of them showed up for work, and their families reported them missing.']),
    (S('source', id='charley_lorraine_currier', pub='THE CHARLEY PROJECT  ·  MISSING PERSONS'), [
        'The police found a home that told them something was very wrong. The Vermont State Police say that the evidence there showed the couple did not leave of their own free will.']),
    (S('stage', title='What happened', chips=['We will not describe it', 'He told the FBI he killed them both', 'Their bodies have never been found']), [
        'We will not describe what happened to them. Keyes later told the FBI that he took them both, and killed them. Their bodies have never been found.']),
    (S('stage', title='The landfill', chips=['The abandoned house was torn down', 'Its rubble went to a landfill', 'The FBI searched for ten to twelve weeks'], bg='essex'), [
        'Keyes had left them in an abandoned house. By the time he confessed, the house had been demolished, and its rubble taken to a landfill. The FBI searched that landfill for ten to twelve weeks. It could not find them.']),
    (S('quote', text='Their murders were a random act of violence that occurred in our community. There is nothing the Curriers did in their personal lives that contributed to their deaths.',
       who='T. J. Donovan, Chittenden County prosecutor, July 2012, on the Vermont State Police page', bg='essex'), [
        'In July 2012, a prosecutor in Vermont stood in front of the public and said something that mattered, for the families of Bill and Lorraine.']),
    (S('stage', title='Stop and think like a detective', chips=['A couple taken from their home', 'No motive, no link to anyone', 'The killer lives on the other side of the continent'], bg='essex_brook', bgs=['essex_brook', 'essex']), [
        'Stop here and think like a detective. A couple is taken from a quiet town in Vermont. There is no motive, and no suspect. The killer lives in Alaska, paid in cash, and kept his phone off. Where would you even begin? Tell us in the comments. The answer is coming.']),
    (S('big', lines=['No one linked it', 'to Alaska.'], red=1, size=114, bg='anchorage'), [
        'For eight months, nobody did. There was nothing to link. And then, in February 2012, in the city where he lived, Israel Keyes broke his own rule.']),
]

C4 = [
    (S('chapter', n=4, title='Samantha', sub='February 2012', bg='commons'), [
        'Part four. Samantha.']),
    (S('night', date='FEBRUARY 1, 2012', place='Tudor Road, Anchorage, Alaska', cap=['Samantha Koenig, 18'], bg='commons', tag='Common Grounds, after the crime'), [
        'February the first, 2012. Anchorage, Alaska. It is dark and bitterly cold. Eighteen year old Samantha Koenig is working at Common Grounds, a small drive-through coffee stand on Tudor Road. It is almost closing time.']),
    (S('photo', img='commons', tag='Real photo · after the kidnapping · public domain', cap=['Common Grounds, Tudor Road']), [
        'Keyes had picked this coffee stand in advance, after looking at others. He chose it because of where it stood, and because it stayed open later than the rest. He had never met Samantha before.']),
    (S('big', lines=['This time,', 'it was his', 'own city.'], red=3, size=114, bg='anchorage'), [
        'And this was his mistake. For years he had kept his crimes far from home. That was the first rule. This time, he took a young woman from the city where he lived.']),
    (S('stage', title='Samantha Koenig', chips=['Eighteen years old', 'Worked at the coffee stand', 'Never met him']), [
        'Officials later said that Samantha showed great courage and resolve. She did not survive.']),
    (S('stage', title='The cruise', chips=['A family cruise, booked long before', 'Flew to New Orleans', 'Back in Anchorage on February 18']), [
        'A few days later, Keyes flew to New Orleans for a cruise with his family, which he had booked long before. He came home to Anchorage on February the eighteenth.']),
    (S('stage', title='The ransom', chips=['A staged photograph with a newspaper', '$30,000', 'To be paid into her own bank account'], bg='anchorage', bgs=['anchorage', 'chugach']), [
        'When he came back, he made a plan to get money. He staged a photograph, with a newspaper from February the thirteenth, to make people believe that Samantha was still alive. And he demanded thirty thousand dollars, to be paid into her own bank account.']),
    (S('big', lines=['A bank account', 'can be watched.'], red=1, size=108, bg='ancourt'), [
        'It was greedy, and it was careless. Because money paid into a bank account can be watched. The police and the FBI could see every time her card was used, and where.']),
    (S('photo', img='matlake', tag='FBI photo · public domain', cap=['The FBI searches Matanuska Lake']), [
        'Keyes had put Samantha\'s remains in Matanuska Lake, north of Anchorage. After he led the FBI there, divers recovered them, in the spring.']),
    (S('headline', pub='Alaska Public Media', date='5 December 2012', title='Police release detailed account of Koenig murder', mark=['detailed', 'account'], bg='commons'), [
        'In December 2012, officials released a detailed account of what happened to her. They said they hoped it would help with the other murders that Keyes had committed.']),
    (S('stage', title='The money trail', chips=['February 24: the first withdrawal, in Anchorage', 'A camera: a man in a heavy coat and dark glasses', 'Early March: more withdrawals, from Arizona to Texas'], bg='chugach', bgs=['chugach', 'anchorage']), [
        'On February the twenty-fourth, her card was used at a cash machine in Anchorage. A camera showed a man in a heavy coat and dark glasses. Then he flew south. In the first ten days of March, her card was used again and again, along a route through Arizona and across Texas.']),
    (S('stage', title='The alert', chips=['An alert for a rental car', 'Sent to police along the route', 'Officers check hotel parking lots'], bg='lufkin'), [
        'The FBI sent an alert to police along that route, describing the car that had been seen at the cash machines. Officers began to check the parking lots of hotels, looking for an out-of-state rental car that matched.']),
    (S('big', lines=['It all came down', 'to one stop.'], red=1, size=110, bg='lufkin'), [
        'And in the end, it came down to one stop, on one morning, on a road in East Texas.']),
]

C5 = [
    (S('chapter', n=5, title='Eleven skulls', sub='March 2012 to today', bg='lufkin'), [
        'Part five. Eleven skulls.']),
    (S('photo', img='lufkin', tag='Lufkin · today', cap=['Lufkin, Texas · March 13, 2012']), [
        'Back to Lufkin, on the morning of March the thirteenth. Texas Highway Patrol Corporal Bryan Henry and Texas Ranger Steven Rayburn were there, with the FBI agent Deb Rose. They had a lookout bulletin for his car, and they had noticed the dye-stained cash. When they found Samantha\'s bank card and her phone, they knew what they had.']),
    (S('stage', title='A first story', chips=['Taken to Alaska', 'He said someone threw the card in his car', 'Charged with fraud'], bg='chugach', bgs=['chugach', 'ancourt']), [
        'Keyes was taken back to Alaska. At first, he said that someone had thrown the card and the phone through his open car window. He was charged with fraud. Then he confessed to the murder of Samantha Koenig.']),
    (S('stage', title='A bargain', chips=['More than forty hours of interviews', 'He wanted a fast death sentence', 'And no publicity'], bg='ancourt'), [
        'Over the next months, he spoke to investigators for more than forty hours. He said he wanted to be executed within a year. FBI Special Agent Jolene Goeden said what he really wanted. You can hear her say it.']),
    (S('clip', file='sfx/goeden_death_penalty.mp3', start=12.9, dur=15.4, bg='mug',
       said='But big picture, what he wanted, he wanted to avoid trials. He wanted to avoid publicity and media. He wanted to avoid being taken from jurisdiction to jurisdiction and tried in multiple places. And ultimately, he wanted the death penalty. And he wanted it quickly.',
       who='FBI Special Agent Jolene Goeden, on Israel Keyes', tag='Real recording · FBI · public domain'), [
        'Here is part of what she said, in a real FBI recording.']),
    (S('photo', img='eagle', tag='Eklutna Lake, Eagle River · today', cap=['Eagle River, Alaska']), [
        'He told them where to look. The FBI dug up the kill kit near Blake Falls, in New York. It found another cache near Eagle River, in Alaska. He also told them about the Curriers, whom nobody had linked to him. Investigators could check much of what he said, and most of it proved true.']),
    (S('photo', img='alaskakit', tag='FBI evidence photo · public domain', cap=['An Alaska kill kit']), [
        'But they also believed that he was lying, or leaving things out, at times. They said he knew what he would say before every interview.']),
    (S('headline', pub='Anchorage Daily News', date='24 May 2012', title='Courtroom erupts as defendant tries to flee Alaska barista trial', mark=['tries', 'flee'], bg='ancourt'), [
        'On May the twenty-third, 2012, at a routine court hearing, Keyes tried to escape. He had used wood shavings from a pencil to pick the lock of his handcuffs. US marshals stopped him with a Taser.',
        'He had studied Ted Bundy, who had once escaped from a courtroom. He had copied him, and he failed.']),
    (S('stage', title='He stops talking', chips=['His name reached the media', 'He had asked for no publicity', 'He largely stopped cooperating'], bg='ancourt', bgs=['ancourt', 'anchorage']), [
        'Then he found out that his name, and his story, had reached the news. He had asked for no publicity, to protect his daughter and his family. After that, he largely stopped co-operating. He never named most of his victims.']),
    (S('source', id='adn_suicide_2012', pub='ANCHORAGE DAILY NEWS  ·  2 DECEMBER 2012'), [
        'On the night of December the first, 2012, in his cell at the Anchorage Correctional Complex, Israel Keyes took his own life. He had hidden a razor blade. It is still not clear how he got it.']),
    (S('headline', pub='ABC News', date='6 February 2013', title="Serial Killer Israel Keyes' Suicide Letter Is Creepy Ode to Murder", mark=['Creepy', 'Ode', 'Murder'], bg='ancourt'), [
        'He left a note of four pages. One reporter called it a creepy ode to murder. It gave no clear clue about who his other victims were.']),
    (S('stage', title='Eleven skulls', chips=['Found in his cell, July 24, 2012', 'Twelve drawings, in his own blood', 'Eleven skulls, and the words "WE ARE ONE"']), [
        'The FBI had found something else in his cell, months earlier, on July the twenty-fourth. Twelve drawings, in his own blood. They showed eleven skulls, each with an inverted cross on its forehead. Under one of them he had written, we are one.']),
    (S('clip', file='sfx/goeden_11_victims.mp3', start=0.0, dur=7.1, bg='cache2',
       said="We believe there are 11 victims total, and that is based primarily on what he's told us.",
       who='FBI Special Agent Jolene Goeden', tag='Real recording · FBI · public domain'), [
        'The FBI thought that the skulls stood for his victims. This is how Special Agent Goeden explained the number.']),
    (S('stage', title='What was never proved', chips=['Julie Harris, Colville, 1996', 'Cassie and Marlene Emerson, Colville, 1997', 'Boca Raton, 2007 · Mount Enterprise, 2012']), [
        'Many families have asked whether their loved one was one of his. He was questioned about the murder of twelve year old Julie Harris, in Colville, in 1996. He was once a suspect in the Emerson murders, also in Colville. People have asked about crimes in Florida in 2007, and a man who vanished in Texas in 2012.',
        'But he has never been proved to be involved in any of them. In December 2024, a different man was arrested for the Emerson murders.']),
    (S('stage', title='August 2013', chips=['The FBI published his travel timeline', 'It asked the public for help', 'Cold cases across the country'], bg='alcan', bgs=['alcan', 'alaska_hwy2']), [
        'In August 2013, the FBI did something unusual. It published a timeline of Keyes\'s known travel, and asked the public for help, in the hope that someone would recognise a date, a place, or a missing person.']),
    (S('stage', title='What the case taught', chips=['A careful killer can beat the patterns', 'But money leaves a trail', 'A bank card caught him']), [
        'What did the case teach? That a careful killer can defeat the patterns that police rely on, place, and type of victim. But money leaves a trail. In the end, it was a bank card, and a camera at a cash machine, that caught a man the police had never heard of.']),
    (S('stage', title='Remember them', chips=['Samantha Koenig, 18', 'Bill and Lorraine Currier', 'Debra Feldman, believed to be a victim']), [
        'Remember the people. Samantha Koenig, who was eighteen. Bill and Lorraine Currier, whose bodies have never been found. And Debra Feldman, whom the FBI believes was a victim, and who has never been found. And the others, whose names we still do not know.']),
    (S('big', lines=['Two different', 'people.'], red=1, size=120, bg='anchorage'), [
        'Israel Keyes told the FBI that he was two different people. A friendly carpenter, and a killer whom nobody saw. For eleven years, nobody saw the second one. Who do you think should have noticed? Tell us in the comments, and follow for the next case.']),
]

CHAPTERS = [C1, C2, C3, C4, C5]
