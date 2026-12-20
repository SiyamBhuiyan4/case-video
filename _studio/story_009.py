"""Case 009: David Berkowitz, the Son of Sam. Each scene is (animation, narration lines). Edit style 2 (2.5D).
Facts: archival_record.md (Wikipedia, revision 1390847420); Biography.com timeline; Associated Press via Las Vegas Sun (20 Sep 2019);
New York Post (28 May 2024); New York Daily News archive reprints (1977 articles); NBC News (5 Jun 2024); TIME (Son of Sam history);
Washington Post (9 May 1978) and New York Times (13 Jun 1978) read for checking only (not shown: paywalled).
Hook rules: shocking moment first, a promise, a cliffhanger at the end of every chapter, one question for the viewer.
No gore: what was done to victims is said in plain words, never described in detail.
Disputed and said as disputed: his 1990s claims of a Satanic cult and accomplices (never proven, no one else charged);
the 1976 Wendy Savino shooting (NYPD classified it as his in 2024; he was never charged with it).
Left out because the sources disagree: car colour, Virginia Voskerichian's age (19 or 20), Savino's location (Bronx or Queens),
the gun on the back seat (rifle or handgun), his exact first words at the arrest, which detective "cracked" the ticket clue."""

def S(k, **kw):
    return {"k": k, **kw}

def stage(title, *chips):
    return S("stage", title=title, chips=list(chips))

def big(lines, red=1, size=110, bg=None):
    return S("big", lines=lines, red=red, size=size, **({"bg": bg} if bg else {}))

def source(i, pub):
    return S("source", id=i, pub=pub)

E, M = "extra/", "../media/"
IMAGES = {
    "arrest": M + "01_David_Berkowitz_Arrested_August_10_1977_Mount_Vernon_Argus.jpg",
    "letter": M + "02_1st_Son_of_Sam_letter.jpg",
    "courtroom": M + "03_David_Berkowitz_screams_obscenities_as_guards_struggle_to_drag_him_fro.jpg",
    "stacy": M + "04_Stacy_Moscowitz_Son_of_Sam_Janesville_Gazette_Newspaper_August_11_1977.jpg",
    "nycmap": M + "05_USA_New_York_City_location_map.png",
    **{n: E + n + ".jpg" for n in ["nycnight", "coopcity", "pelhambay", "yonkers", "foresthills", "bathbeach", "shoreparkway", "bayside",
                                   "flushing", "floralpark", "hutch", "policeplaza", "dailynews", "brooklyncourt", "attica", "shawangunk",
                                   "coneyisland", "nyc70s"]},
}
OUT = "Son_of_Sam_full_documentary.mp4"
FOCUS = {"stacy": 0.27, "arrest": 0.2}   # tall / portrait photos: keep the face in frame (0 = top of the photo)
STYLE = 2          # 2026-12-17 edit style (000_MUST_READ, Step 7)
TITLE = "Son of Sam"
MAPS = {}
# used when a location photo is missing (every chain ends at a case photo)
FALLBACK = {"nycnight": "policeplaza", "policeplaza": "nycmap", "coopcity": "nycnight", "pelhambay": "hutch", "hutch": "nycnight",
            "yonkers": "nycnight", "foresthills": "nycnight", "bathbeach": "coneyisland", "coneyisland": "nycnight",
            "shoreparkway": "bathbeach", "bayside": "nycnight", "flushing": "nycnight", "floralpark": "nycnight",
            "dailynews": "nycnight", "nyc70s": "nycnight", "brooklyncourt": "courtroom", "attica": "courtroom", "shawangunk": "attica"}
MONTAGE = ["arrest", "letter", "nycnight", "stacy", "hutch", "yonkers", "bathbeach", "courtroom", "nyc70s"]
CREDIT_TAIL = ("Case pictures via Wikimedia Commons, public domain: arrest photo (Mount Vernon Argus, 1977), page of the first Son of Sam letter, "
               "Stacy Moskowitz (Janesville Gazette, 1977), courtroom drawing by Joseph W. Papin (Library of Congress, 1978). "
               "New York City location map CC BY 3.0 by Alexrk2.\n")

KEYS = """Berkowitz Sam Son police murder murders letter letters .44 Bulldog Breslin Borrelli Keenan Falotico Justis Carr Davis ticket
hydrant Galaxie Yonkers Pine Bronx Queens Brooklyn Lauria Valenti Denaro DeMasi Lomino Freund Diel Voskerichian Esau Suriani Lupo
Placido Moskowitz Violante Savino Omega guilty parole cult Attica fires""".split()

C1 = [
    (S('night', date='AUGUST 10, 1977  ·  AROUND 10:00 PM', place='Pine Street, Yonkers', cap=['Just north of New York City'], bg='yonkers', tag='Yonkers today'), [
        'Wednesday, August the tenth, 1977. Around ten at night. Pine Street, in Yonkers, just north of New York City.',
        'For hours, detectives have been watching a Ford parked outside an apartment building. Through its window, they have already seen a gun.']),
    (S('stage', title='Inside the car', chips=['A duffel bag of ammunition', 'Maps of crime scenes', 'A letter to the task force']), [
        "Inside the car, they find a bag of ammunition. Maps of crime scenes. And a letter addressed to the inspector who leads the biggest manhunt in the city's history.",
        'Then a young man walks out of the building, carrying a paper bag, and gets in behind the wheel.']),
    (S('big', lines=['A gun', 'at the window.'], red=1, size=120, bg='yonkers'), [
        "A detective steps up to the driver's window and puts a gun to the man's head.",
        'In the paper bag on the seat beside him is a .44 caliber revolver.']),
    (S('source', id='bio_gotme', pub='BIOGRAPHY.COM'), [
        'And the man does not fight. He smiles. According to the arresting officers, he says four words. Well, you got me.']),
    (S('photo', img='arrest', name='David Berkowitz', tag='Real photo · Mount Vernon Argus, August 1977', side=['David Berkowitz', '24 years old', 'Postal worker', 'Arrested August 10, 1977']), [
        'His name was David Berkowitz. He was twenty-four years old, and he sorted letters at the post office.',
        'For a year, a city of millions had known him by another name. The Son of Sam.']),
    (S('counter', items=[[8, 'shootings'], [6, 'people killed'], [7, 'wounded']], title='The crimes he pleaded guilty to · 1976 to 1977', bg='policeplaza'), [
        'In eight shootings across three boroughs, he killed six people and wounded seven more. And he wrote letters to the police, and to a newspaper columnist, mocking them and promising more.',
        'A whole city changed how it lived because of him. Women cut and dyed their hair. Couples stopped parking at night.']),
    (S('big', lines=['A woman with a dog.', 'A phone call.', 'A parking ticket.'], red=3, size=100), [
        "Now here is the strange part. This was one of the biggest manhunts in the city's history. A special task force. Thousands of tips.",
        'And it ended with three small things. A woman walking her dog. A phone call that reached someone who knew him. And a parking ticket.']),
    (S('chapter', n='CASE FILE 009', title='Son of Sam', sub='New York City · 1976 to 1977', bg='nyc70s'), [
        'This is the case of David Berkowitz.']),
    (S('chapter', n=1, title='The adopted son', sub='1953 to 1976', bg='coopcity'), [
        'Part one. The adopted son.']),
    (S('stage', title='Brooklyn, 1953', chips=['Born Richard David Falco', 'June 1, 1953', 'Given up within days']), [
        "Let's go back to the beginning. He was born Richard David Falco, in Brooklyn, on June the first, 1953.",
        'His mother was a waitress. Within a few days of his birth, she gave him up for adoption.']),
    (S('stage', title='The Berkowitz family', chips=['Pearl and Nathan Berkowitz', 'A hardware store in the Bronx', 'Their only child']), [
        'He was adopted by Pearl and Nathan Berkowitz, a childless couple in the Bronx who ran a hardware store. They swapped his first and middle names. He became David Richard Berkowitz, their only child.']),
    (S('stage', title='A troubled boy', chips=['Bright, but lost interest in school', 'Small thefts', 'Starting fires']), [
        'He was bright, but he lost interest in school early. He stole small things, and he started fires. Neighbours and relatives later remembered him as difficult, and a bully.',
        'His parents took him to see a therapist. It did not change much.']),
    (S('photo', img='coopcity', tag='Co-op City today', cap=['Co-op City, the Bronx']), [
        'When he was fourteen, his adoptive mother died of cancer. Home became tense, and he lived with his father in an apartment in Co-op City, in the Bronx.']),
    (S('stage', title='The Army', chips=['Enlisted after high school, 1971', 'Fort Knox, Kentucky', 'South Korea', 'Honorable discharge, June 1974']), [
        'After high school, in 1971, he joined the United States Army. He served at Fort Knox, and with an infantry division in South Korea. He left the Army with an honorable discharge in June 1974.',
        'On paper, he was an ordinary young veteran.']),
    (S('big', lines=['He went looking', 'for his mother.'], red=1, size=120, bg='coopcity'), [
        'Back in New York, he went looking for his birth mother, and he found her.',
        'What she told him about his birth disturbed him deeply. One writer later called it the primary crisis of his life. It shattered his sense of who he was.']),
    (S('stage', title='1975 to 1976', chips=['Bronx Community College', 'Taxi driver', 'Later: letter sorter, U.S. Postal Service', 'Notebooks full of fires']), [
        'He tried college for a year, drove a taxi, and later sorted letters for the postal service. In secret, he kept notebooks. In them, he noted hundreds of fires around New York City.',
        'Remember those notebooks. They will matter later.']),
    (S('night', date='DECEMBER 24, 1975', place='Co-op City, the Bronx', cap=['Michelle Forman, 15, survives'], bg='coopcity'), [
        'On Christmas Eve 1975, he later said, he attacked two women with a knife near his home in Co-op City.',
        'One of them, fifteen year old Michelle Forman, was badly hurt and spent a week in hospital. The other was never identified. Nobody suspected him.']),
    (S('big', lines=['Then he', 'got a gun.'], red=1, size=130, bg='yonkers'), [
        'Soon afterwards, he moved to an apartment in Yonkers. And he got a gun, a heavy .44 caliber Bulldog revolver.',
        'Remember that detail, a .44. It is the thread that will tie everything together.']),
    (S('night', date='APRIL 9, 1976  ·  AROUND 11:00 PM', place='New York City', cap=['Wendy Savino, 38, survives'], bg='nycnight', tag='New York, 1970s · U.S. National Archives', word=['FIVE SHOTS', 1]), [
        'On a spring night in April 1976, a woman named Wendy Savino was sitting in her car outside a restaurant.',
        'A smiling young man walked up and fired five shots. She pretended to be dead until his footsteps faded, then rolled out of the car and got help.']),
    (S('headline', pub='NBC News', date='5 June 2024', title="'Son of Sam' killer's first victim recalls a smiling man, and then gunfire", mark=['first', 'victim'], bg='nycnight'), [
        'For almost fifty years, her shooting was never linked to the case. In 2024, the New York police classified her as the first victim of his shootings.',
        'He was never charged for it.']),
    (S('big', lines=['A paper bag.', 'A parked car.'], red=2, size=116, bg='pelhambay'), [
        'Three months later, on a warm night in July, he walked toward a parked car in the Bronx, carrying a paper bag.',
        'Inside the car, two friends were sitting and talking.']),
]

C2 = [
    (S('chapter', n=2, title='The .44 Caliber Killer', sub='July 1976 to March 1977', bg='pelhambay'), [
        'Part two. The .44 Caliber Killer.']),
    (S('night', date='JULY 29, 1976  ·  AROUND 1:10 AM', place='Pelham Bay, the Bronx', cap=['Donna Lauria, 18, is killed', 'Jody Valenti, 19, survives'], bg='pelhambay', tag='Pelham Bay today'), [
        'July the twenty-ninth, 1976, at about ten past one in the morning. In Pelham Bay, in the Bronx, two friends sat talking in a double-parked car.',
        'Donna Lauria was eighteen, an emergency medical technician. Jody Valenti was nineteen, a nurse.',
        'As Donna opened the door to leave, a man walked up with a paper bag. He pulled out a gun, crouched, and fired. Donna was killed. Jody was hit in the thigh and survived.']),
    (S('stage', title='What police had', chips=['A white man in his thirties', 'Short, dark, curly hair', 'A yellow compact car nearby', 'No motive']), [
        'Jody described a white man in his thirties, with short, dark, curly hair. Neighbours had seen an unfamiliar yellow car cruising the area for hours.',
        'There was no robbery and no motive. Police had nothing to go on.']),
    (S('night', date='OCTOBER 23, 1976', place='Flushing, Queens', cap=['Carl Denaro, 20, survives', 'Rosemary Keenan, 18, survives'], bg='flushing', tag='Bowne Park, Flushing, today'), [
        'Three months later, in Flushing, Queens, next to Bowne Park, Carl Denaro and Rosemary Keenan were sitting in a parked car when the windows burst.',
        'Carl was hit in the head and later needed a metal plate in his skull. Rosemary sped them away for help. Neither of them saw the shooter.']),
    (S('big', lines=['Different boroughs.', 'Different detectives.'], red=1, size=104, bg='flushing'), [
        'The bullets were all .44 caliber. But the shootings were in different boroughs, handled by different precincts, by different detectives.',
        'Each squad saw one strange case. Nobody saw the pattern.']),
    (S('night', date='NOVEMBER 27, 1976  ·  AFTER MIDNIGHT', place='Floral Park, Queens', cap=['Donna DeMasi, 16, survives', 'Joanne Lomino, 18, is paralysed'], bg='floralpark', tag='Floral Park today'), [
        'In November, two high school students, Donna DeMasi and Joanne Lomino, were talking on a porch after a movie.',
        'A man in military fatigues began to ask them for directions, then pulled out a revolver and shot them both. Donna recovered. Joanne was left paralysed.']),
    (S('night', date='JANUARY 30, 1977  ·  AROUND 12:40 AM', place='Forest Hills, Queens', cap=['Christine Freund, 26, is killed', 'John Diel, 30, survives'], bg='foresthills', tag='Forest Hills today'), [
        'On January the thirtieth, 1977, Christine Freund and her fiancé John Diel sat in his car near the Forest Hills train station, about to go dancing.',
        'Three shots came through the car. John had minor injuries. Christine died in hospital hours later.']),
    (S('headline', pub='New York Daily News', date='2017 reprint of its 31 January 1977 story', title='Son of Sam fires into a car, killing a woman sitting next to her boyfriend', mark=['fires', 'into', 'a', 'car'], bg='foresthills'), [
        'The next morning, the Daily News reported it.']),
    (S('source', id='dn_freund', pub='NEW YORK DAILY NEWS  ·  31 January 1977'), [
        'An unknown attacker, the paper wrote, had crept up and fired three shots through the window at close range.']),
    (S('stage', title='Police see a pattern', chips=['All .44 caliber bullets', 'Young women with long dark hair', 'Two different sketches']), [
        'Now police said in public what they feared. All the victims had been hit by .44 caliber bullets, and the shooter seemed to target young women with long, dark hair.',
        'But witnesses described two different men, so police released two different sketches. The hunt had a gun, but no face.']),
    (S('night', date='MARCH 8, 1977  ·  AROUND 7:30 PM', place='Forest Hills, Queens', cap=['Virginia Voskerichian is killed'], bg='foresthills'), [
        'Five weeks later, Virginia Voskerichian, a Columbia University student, was walking home in Forest Hills. She lived about a block from where Christine had been shot.',
        'A man with a gun stopped her. She lifted her textbooks to protect herself. She was killed.']),
    (S('stage', title='March 10, 1977', chips=['Mayor Abraham Beame', 'One gun', 'A .44 Bulldog', 'Task force: Operation Omega'], bg='policeplaza'), [
        'Two days later, Mayor Abraham Beame stood beside police chiefs and announced that the same .44 Bulldog revolver had killed Donna Lauria and Virginia Voskerichian.',
        'A special task force was set up. It would be called Operation Omega.']),
    (S('stage', title='A city reads every word', chips=['Daily News', 'New York Post', 'Front pages almost every day'], bg='nyc70s'), [
        "The city's two tabloids, the Daily News and the New York Post, covered the shootings almost every day. Sales soared.",
        'And every story was read by the man they were hunting.']),
    (S('big', lines=['Next time,', 'he would', 'write back.'], red=3, size=116, bg='nycnight'), [
        'Until now, the killer had been silent. He had left no message, no sign, no name.',
        'That was about to change.']),
]

C3 = [
    (S('chapter', n=3, title='Son of Sam', sub='April to July 1977', bg='hutch'), [
        'Part three. Son of Sam.']),
    (S('night', date='APRIL 17, 1977  ·  AROUND 3:00 AM', place='Hutchinson River Parkway, the Bronx', cap=['Valentina Suriani, 18, is killed', 'Alexander Esau, 20, is killed'], bg='hutch', tag='The parkway today'), [
        'April the seventeenth, 1977, around three in the morning. Valentina Suriani, eighteen, and Alexander Esau, twenty, sat in a car near her home in the Bronx, a few blocks from where Donna Lauria had died.',
        'A neighbour heard four shots. Both of them were killed.']),
    (S('photo', img='letter', tag='Real letter · page 2, April 1977', cap=['Found near the car', 'Addressed to Captain Joseph Borrelli'], word=['MR. MONSTER', 1]), [
        'Near the car, police found a handwritten letter, addressed to Captain Joseph Borrelli of the task force.',
        'In it, the killer gave himself a name for the first time. He signed it, Mr. Monster.',
        'Pay attention to what happens next, because this letter changes the hunt.']),
    (S('source', id='nyp_monster', pub='NEW YORK POST  ·  28 May 2024'), [
        'This is how he described himself, in his own words, in that letter.',
        'Not a sketch. Not a witness. His own words.']),
    (S('call', who='The killer, as "Son of Sam"', when='Letter left at the Bronx scene · April 17, 1977', bg='hutch'), [
        'But I am a monster. I am the Son of Sam. I am a little brat.',
        'Attention all police: Shoot me first, shoot to kill, or else. Keep out of my way or you will die!']),
    (S('stage', title='The letter', chips=['Kept from the public', 'Parts leaked to the press', 'A new name: Son of Sam']), [
        'Police kept the letter secret, but parts of it reached the newspapers. From then on, the whole city called him the Son of Sam.']),
    (S('stage', title='May 30, 1977', chips=['A letter to Jimmy Breslin', 'Daily News columnist', 'Posted in Englewood, New Jersey'], bg='dailynews'), [
        'Then he wrote to someone else. On May the thirtieth, the Daily News columnist Jimmy Breslin received a letter, posted that morning in Englewood, New Jersey.']),
    (S('source', id='bio_breslin', pub='BIOGRAPHY.COM'), [
        'It named his first victim. It told Breslin not to forget Donna Lauria. Then it said that Sam was a thirsty lad, who would not let him stop killing until he got his fill of blood.']),
    (S('big', lines=['“What will you have', 'for July twenty-ninth?”'], red=2, size=96, bg='dailynews'), [
        'It asked Breslin what he would have for July the twenty-ninth. That was the date of the first killing, one year before.',
        'And it mocked the detectives directly.']),
    (S('source', id='ap_shoes', pub='ASSOCIATED PRESS  ·  20 September 2019'), [
        "These are the killer's own words to the detectives, from that letter."]),
    (S('call', who='The killer, as "Son of Sam"', when='Letter to columnist Jimmy Breslin · May 30, 1977', bg='dailynews'), [
        'Please inform all the detectives working the case that I wish them the best of luck.',
        'Keep Em digging, drive on, think positive, get off your butts, knock on coffins, etc.',
        'Upon my capture I promise to buy all the guys working on the case a new pair of shoes if I can get up the money.']),
    (S('counter', items=[[1.1, 'copies sold that day', {'suf': ' million', 'dec': 1}]], title='The Daily News prints the letter', bg='dailynews'), [
        "When the Daily News printed the letter, more than one point one million copies were sold. It was the paper's best selling edition yet.",
        'Police got thousands of tips. None of them helped.']),
    (S('stage', title='A city in fear', chips=['Women cut their long dark hair', 'Bright dyes and wigs', 'Couples stay out of parked cars']), [
        'Because the victims had long, dark hair, thousands of women cut their hair short or dyed it bright colours. Shops ran short of wigs.',
        'The fear was working exactly as the killer wanted. And the police had still not found him.']),
    (S('night', date='JUNE 26, 1977  ·  AROUND 3:00 AM', place='Bayside, Queens', cap=['Salvatore Lupo, 20, survives', 'Judy Placido, 17, survives'], bg='bayside', tag='Bayside today'), [
        'On June the twenty-sixth, Salvatore Lupo and Judy Placido left a disco in Bayside, Queens, and sat in his parked car.',
        'Lupo later told police they had been talking about the Son of Sam only moments before three shots came through the car. Both of them survived.']),
    (S('headline', pub='New York Daily News', date='2017 reprint of its 27 June 1977 story', title='Son of Sam wounds couple near Queens discotheque', mark=['wounds', 'couple'], bg='bayside'), [
        "The next day's paper said what everyone feared. The killer who called himself Son of Sam had struck again."]),
    (S('stage', title='July 29, 1977', chips=['One year since the first killing', 'A huge police dragnet', 'Queens and the Bronx']), [
        'As the anniversary of the first killing came closer, police flooded the old hunting grounds in Queens and the Bronx.',
        'July the twenty-ninth came and went. Nothing happened.']),
    (S('big', lines=['He did not go', 'to Queens.'], red=1, size=120, bg='shoreparkway'), [
        'Two nights later, he struck again. Not in Queens. Not in the Bronx.',
        'He drove to Brooklyn, and parked his car next to a fire hydrant.']),
]

C4 = [
    (S('chapter', n=4, title='The parking ticket', sub='Brooklyn, July and August 1977', bg='bathbeach'), [
        'Part four. The parking ticket.']),
    (S('night', date='JULY 31, 1977  ·  EARLY MORNING', place='Bath Beach, Brooklyn', cap=['Stacy Moskowitz, 20', 'Robert Violante, 20'], bg='bathbeach', tag='Bath Beach today', bgs=['bathbeach', 'shoreparkway']), [
        'Early on July the thirty-first, Stacy Moskowitz and Robert Violante, both twenty, were on their first date.',
        'They parked under a streetlight near a park in Bath Beach, Brooklyn, a part of the city the killer had never struck.']),
    (S('photo', img='stacy', name='Stacy Moskowitz', tag='Real photo · Janesville Gazette, August 11, 1977', side=['Stacy Moskowitz', '20 years old', 'Secretary']), [
        'A man walked up to within three feet of the car and fired four times. Both of them were hit in the head.',
        'Robert survived, but lost his left eye. Stacy died of her injuries. She was the only blonde victim.']),
    (S('photo', img='coneyisland', tag='Coney Island today', cap=['60th Precinct, Coney Island', 'Detective John Falotico']), [
        'That night, Detective John Falotico was woken at home and sent to the station house in Coney Island.',
        'He was given two weeks to solve it as an ordinary murder. After that, it would go to the Son of Sam task force.']),
    (S('night', date='JULY 31, 1977  ·  THAT NIGHT', place='Bath Beach, Brooklyn', cap=['Cacilia Davis walks her dog'], bg='bathbeach', word=['A PARKING TICKET', 1]), [
        'Nearby that night, a local woman named Cacilia Davis was out walking her dog.',
        'She watched a police officer write a ticket for a car parked next to a fire hydrant.']),
    (S('big', lines=['He looked', 'right at her.'], red=1, size=120, bg='bathbeach'), [
        'Moments after the officer left, a young man walked past her from the direction of that car. He seemed to study her. He was holding something dark in his hand.',
        'She hurried home. Then she heard shots behind her in the street.']),
    (S('stage', title='Your turn', chips=['A car ticketed by a hydrant', 'A man holding something dark', 'A yellow car near the first killing', 'Which clue would you chase?']), [
        'Stop here, and think like a detective. You have a car ticketed beside a hydrant. A man who walked past a witness with something dark in his hand. And reports of a yellow car near the very first killing.',
        'Thousands of tips are coming in. Which one clue would you chase first? Tell us in the comments, then keep watching.']),
    (S('stage', title='Four days of silence', chips=['She is afraid', 'Then she goes to the police']), [
        'For four days, Cacilia Davis said nothing. Then she went to the police.']),
    (S('source', id='bio_ticket', pub='BIOGRAPHY.COM'), [
        'She told them that police officers had been writing parking tickets in that same area, that same night. One of them was patrol officer Michael Cataneo.',
        'So detectives pulled every ticket written there, and checked every car.']),
    (S('photo', img='shoreparkway', tag='Brooklyn today', cap=['Every ticket from that night', 'Every car checked']), [
        'One of the tickets had gone on a Ford Galaxie. It was registered to a David Berkowitz, of Pine Street, Yonkers.',
        'If you chose the parking ticket, you chose the clue that broke the case. But it still needed one more piece.']),
    (S('night', date='AUGUST 9, 1977', place='Yonkers Police Department', cap=['A routine phone call'], bg='yonkers'), [
        "On August the ninth, Detective James Justis telephoned the Yonkers police, to set up a routine interview with the car's owner.",
        'The dispatcher who answered was a woman named Wheat Carr.']),
    (S('big', lines=['“I know him.', 'He lives right', 'behind me.”'], red=1, size=110, bg='yonkers'), [
        'When she heard the name, she said, let me tell you about him. I know him. He lives right behind me.',
        'She told the detective that Berkowitz had shot and wounded a black Labrador that belonged to her father.']),
    (S('big', lines=["Her father's name", 'was Sam.'], red=2, size=120, bg='yonkers'), [
        "Her father's name was Sam Carr.",
        'When Justis heard the name Sam, he had a strong feeling that this was the man they had been looking for for a year.']),
    (S('stage', title='Yonkers police', chips=['Their own suspicions', 'Strange crimes in their town', 'Mentioned in a Son of Sam letter'], bg='yonkers'), [
        'Yonkers detectives had their own suspicions about Berkowitz, over strange crimes in their town. They told Justis he might be the killer.',
        'The next day, New York detectives drove north to Pine Street.']),
]

C5 = [
    (S('chapter', n=5, title='Pine Street', sub='August 10, 1977, and after', bg='yonkers'), [
        'Part five. Pine Street.']),
    (S('night', date='AUGUST 10, 1977', place='35 Pine Street, Yonkers', cap=['The Ford Galaxie'], bg='yonkers'), [
        'The car was parked outside his building at thirty-five Pine Street. Through the window, detectives saw a gun on the back seat.',
        'They searched the car and found the bag of ammunition, the maps, and the letter to Inspector Timothy Dowd of the task force.']),
    (S('stage', title='They waited', chips=['A narrow hallway', 'No search warrant yet', 'Let him come out']), [
        "They did not go in after him. A fight in the building's narrow hallway was too dangerous, and they wanted a search warrant first.",
        "The warrant had still not arrived at about ten o'clock, when Berkowitz came out and got into his car."]),
    (S('night', date='AUGUST 10, 1977  ·  AROUND 10:00 PM', place='Pine Street, Yonkers', cap=['Detective John Falotico', 'Detective Sgt. William Gardella'], bg='yonkers', word=['.44 BULLDOG', 1]), [
        "Detective John Falotico came up on the driver's side and pointed his gun at Berkowitz's head. Sergeant William Gardella covered the passenger side.",
        'Next to Berkowitz was a paper bag. In it was a .44 caliber Bulldog revolver.']),
    (S('photo', img='arrest', tag='Real photo · Mount Vernon Argus, August 1977', cap=['David Berkowitz under arrest, August 1977']), [
        'He smiled. The accounts differ slightly on his exact words. But in every version, he told them who he was.',
        'According to the police, he said, Well, you got me. How come it took you such a long time?']),
    (S('source', id='ap_keenan', pub='ASSOCIATED PRESS  ·  20 September 2019'), [
        'Chief of Detectives John Keenan was there to confront him. Berkowitz recognised him. When Keenan asked who he was, he answered, I am the Son of Sam.']),
    (S('quote', text='The people of the City of New York can rest easy because of the fact that the police have captured a man whom they believe to be the Son of Sam.', who='Mayor Abraham Beame, August 11, 1977', bg='policeplaza'), [
        'At about one in the morning, Mayor Beame came to the police station to see the suspect for himself. Then he told the city it could rest easy.']),
    (S('stage', title='The confession', chips=['About thirty minutes', 'All the shootings', "A demon, he said, in a neighbour's dog"]), [
        'Berkowitz confessed to all the shootings in about thirty minutes.',
        "He said that Sam Carr's black Labrador was possessed by an ancient demon, which ordered him to kill.",
        'He told police the dog was a demon that ordered him to kill. He would later take that back.']),
    (S('source', id='time_glory', pub='TIME'), [
        'He also told investigators what he had planned next. A nightclub in the Hamptons, a rifle, and to go down in a blaze of glory.']),
    (S('stage', title='His apartment', chips=['Writing on the walls', 'Notebooks kept since age 21', 'Hundreds of fires recorded']), [
        'In his apartment, police found writing on the walls, and his notebooks, full of notes on hundreds of fires around the city.',
        'Prosecutors later said he might have set as many as two thousand fires, calling himself the Phantom of the Bronx.']),
    (S('photo', img='courtroom', tag='Courtroom drawing · Joseph W. Papin, May 22, 1978', cap=['Guards drag Berkowitz from the courtroom']), [
        'Three examinations found him fit to stand trial. He refused to plead insanity, and on May the eighth, 1978, he calmly pleaded guilty.',
        'At his sentencing two weeks later, he tried to climb out of a seventh floor courtroom window, and shouted that he would kill them all again.']),
    (S('counter', items=[[6, 'murders'], [25, 'years to life for each']], title='June 12, 1978', bg='brooklyncourt'), [
        'On June the twelfth, 1978, he was sentenced to twenty-five years to life for each murder.']),
    (S('big', lines=['The demon dog', 'was a hoax.'], red=1, size=120, bg='attica'), [
        'In February 1979, at a press conference, he admitted that the demon dog story was a hoax.',
        'He later told a psychiatrist that he had long wanted revenge on a world he felt had rejected him.']),
    (S('stage', title='Son of Sam laws', chips=['No profit from telling the story', 'Struck down in 1991, rewritten in 1992', 'Similar laws in 41 states']), [
        'Rumours that publishers would pay him for his story led New York to pass a new law. Criminals could not profit from books or films about their crimes.',
        'The Supreme Court struck the first version down in 1991, and New York rewrote it a year later. Forty-one states and the federal government now have such laws.']),
    (S('stage', title='A later claim: UNPROVEN', chips=['A Satanic cult, he said in the 1990s', 'Other shooters, he said', 'No one else was ever charged']), [
        'In the 1990s, Berkowitz changed his story. He claimed he had been part of a Satanic cult, and that other members fired some of the shots.',
        "The two men he named were Sam Carr's sons. Both were already dead. Yonkers police reopened the case in 1996. No one else was ever charged, and the inquiry was suspended."]),
    (S('stage', title='Believers and skeptics', chips=['Some officials doubted one shooter', 'Breslin: "He\'s the guy"', 'FBI profiler: a loner']), [
        'Some officials and survivors still believe he did not act alone. But none of it has been proven.',
        'Jimmy Breslin said Berkowitz remembered every step, and that he was the guy. FBI profiler John Douglas called him a loner, not capable of group activity.']),
    (S('photo', img='shawangunk', tag='Prison today', side=['In prison since 1977', 'Evangelical Christian since 1987', 'Calls himself "Son of Hope"', 'Parole denied, 12th time, May 2024']), [
        'In prison, he survived a throat slashing in 1979. In 1987, he said he had become an evangelical Christian, and asked to be called the Son of Hope.',
        'He has been eligible for parole since 2002. He has been turned down at every hearing, for the twelfth time in May 2024.']),
    (S('headline', pub='New York Post', date='28 May 2024', title='‘Son of Sam’ killer David Berkowitz denied parole in 12th attempt', mark=['denied', 'parole'], img='arrest', who='David Berkowitz', whoSub='Arrest photo, 1977', bg='attica'), [
        'Before that hearing, he told the New York Post that he knew he had no chance.']),
    (S('source', id='nyp_parole', pub='NEW YORK POST  ·  28 May 2024'), [
        'He said he attends anyway, to openly apologise for his past crimes and to express his remorse.']),
    (S('stage', title='Remember them', chips=['Donna Lauria', 'Christine Freund', 'Virginia Voskerichian', 'Valentina Suriani', 'Alexander Esau', 'Stacy Moskowitz']), [
        'Remember the people, not the nickname. Donna Lauria. Christine Freund. Virginia Voskerichian. Valentina Suriani. Alexander Esau. Stacy Moskowitz.',
        'And the survivors, who carried their injuries for the rest of their lives. Wendy Savino. Jody Valenti. Carl Denaro. Rosemary Keenan. Donna DeMasi. Joanne Lomino. John Diel. Salvatore Lupo. Judy Placido. Robert Violante.']),
    (S('big', lines=['One parking ticket.'], red=1, size=120, bg='bathbeach'), [
        'A year of fear, a city on edge, thousands of tips.',
        'In the end, it came down to a woman with a dog, a dispatcher who knew his name, and one parking ticket.',
        'Did he act alone, or is the case still open for you? Tell us in the comments, and follow for the next case.']),
]

CHAPTERS = [C1, C2, C3, C4, C5]
