"""Case 017: The Black Dahlia (Elizabeth Short, 1947). Each scene is (animation, narration lines). Edit style 2 (2.5D).
Facts: archival_record.md (Wikipedia); BBC News (2017); Washington Independent Review of Books (5 Feb 2026, on William J. Mann's book); Santa Barbara Independent (2018);
New York Daily News (2016); LA Daily Mirror (Dillon); Rolling Stone (Eatwell); the FBI case page; L.M. Harnisch on the myths. Written to the 2026-12-16 hook rules and the 2026-12-17 edit style 2.
No gore: the film does not describe what was done to her body. It says only that she was found murdered, in a way that shocked the country.
This is the story of a young woman, more than of her death: who she was, how the press treated her and her family, and how the case was lost.
Told carefully: every suspect is a theory. The rumours about her private life are shown as unproven, and as the way the press shaped her image.
Left out because the sources disagree: where she was in the "missing week", the exact origin of the name "Black Dahlia", and every claim of a "solution"."""

def S(k, **kw):
    return {"k": k, **kw}

E, M = "extra/", "../media/"
IMAGES = {
    "bulletin": M + "01_Elizabeth_Short_photo_from_police_bulletin.jpg", "mugshot": M + "02_Black_Dahlia_Mugshot.jpg", "grave": M + "03_ElizabethShortGrave.jpg",
    "certificate": M + "04_Elizabeth_Short_death_certificate.png", "kingsbury": M + "05_Kingsbury_Run_investigations_sept_1936.jpg", "skyline": M + "06_LA_Skyline_Mountains2.jpg",
    "bluedahlia_film": M + "07_Lake-ladd-trailer.jpg",
    **{n: E + n + ".jpg" for n in ["biltmore_exterior", "biltmore_galleria", "biltmore_lobby", "blue_dahlia_1946", "hollywood_and_vine", "hollywood_cbs_1940s", "la_city_hall_night",
                                   "la_times_1939", "leimert_park_houses", "leimert_park_map", "long_beach_1940s", "mountain_view_cem", "south_norton_ave",
                                   "fbi_card", "sowden", "biltmore_hall", "leimert_plaza"]},
    "police_bulletin": E + "police_bulletin_short.png",
}
OUT = "Black_Dahlia_full_documentary.mp4"
FOCUS = {"bulletin": 0.2, "mugshot": 0.2, "bluedahlia_film": 0.3}
STYLE = 2
TITLE = "The Black Dahlia"
NOBG = ["bulletin", "mugshot", "certificate", "police_bulletin", "bluedahlia_film", "kingsbury", "leimert_park_map", "blue_dahlia_1946", "la_times_1939", "grave"]
MAPS = {}
FALLBACK = {"biltmore_exterior": "biltmore_lobby", "biltmore_lobby": "biltmore_galleria", "biltmore_galleria": "la_city_hall_night", "la_city_hall_night": "skyline",
            "skyline": "hollywood_and_vine", "hollywood_and_vine": "hollywood_cbs_1940s", "hollywood_cbs_1940s": "la_city_hall_night", "leimert_park_houses": "south_norton_ave",
            "south_norton_ave": "leimert_park_houses", "long_beach_1940s": "skyline", "mountain_view_cem": "grave", "grave": "mountain_view_cem",
            "bulletin": "la_city_hall_night", "mugshot": "la_city_hall_night", "certificate": "la_city_hall_night", "police_bulletin": "la_city_hall_night",
            "kingsbury": "la_city_hall_night", "bluedahlia_film": "hollywood_and_vine", "blue_dahlia_1946": "hollywood_and_vine", "la_times_1939": "la_city_hall_night",
            "leimert_park_map": "south_norton_ave"}
MONTAGE = ["bulletin", "biltmore_exterior", "hollywood_and_vine", "south_norton_ave", "la_city_hall_night", "police_bulletin", "skyline", "mountain_view_cem", "mugshot"]
CREDIT_TAIL = ("Case pictures via Wikimedia Commons: the 1947 LAPD bulletin photograph, the 1943 booking photograph, the death certificate, the Kingsbury Run photograph, "
               "and the 1946 film still (public domain); the Biltmore, Leimert Park and Hollywood place photographs (CC BY and CC BY-SA, see sources.md).\n")

KEYS = """Elizabeth Short Beth Betty Dahlia Black Biltmore Leimert Norton Hollywood Examiner Richardson Hansen Manley Bersinger Underwood Phoebe Donahue Brown Dillon Hodel
Steve Bayley Eatwell Mann Ellroy Harnisch Gangster Medford Boston Vallejo Oakland Cleveland Torso Field Newbarr""".split()

C1 = [
    (S('night', date='JANUARY 15, 1947, MORNING', place='South Norton Avenue, Leimert Park, Los Angeles', cap=['Betty Bersinger', 'Out for a walk with her daughter'], tag='South Norton Avenue today', bg='south_norton_ave', bgs=['south_norton_ave', 'leimert_park_houses']), [
        'January the fifteenth, 1947. A cold morning in Leimert Park, Los Angeles, a neighbourhood that was mostly empty lots at the time. A woman named Betty Bersinger is walking down the street with her young daughter. At the side of the road, she sees something white in the grass, and she thinks it is a broken shop mannequin. It is not.']),
    (S('big', lines=['She was', '22 years old.'], red=1, size=124, bg='la_city_hall_night'), [
        'The young woman in that lot was twenty-two years old. Her name was Elizabeth Short. And in the weeks that followed, newspapers across the United States would give her another name, which they would never let her escape.']),
    (S('counter', items=[[750, 'investigators put on the case'], [500, 'people have confessed since'], [0, 'arrests for the murder']], title='Los Angeles · 1947 to today', bg='la_city_hall_night', bgs=['la_city_hall_night', 'skyline']), [
        'Seven hundred and fifty investigators. More than five hundred false or doubtful confessions over the years. And not one arrest for the murder, in nearly eighty years.']),
    (S('big', lines=['A mother.', 'A lie.', 'A letter.'], red=3, size=116), [
        'By the end of this video, you will see three things. A phone call in which reporters lied to her mother. A package of her belongings, sent to a newspaper by someone who may have been her killer. And a note from a detective, one week into the case, that sums up what happened next.']),
    (S('stage', title='The question', chips=['Who was Elizabeth Short?', 'Why was the case never solved?', 'And what did the press do to her story?']), [
        'And you will see the questions that this case still asks. Who was she, really? Why was the case never solved? And how much of what you have heard about her is true?']),
    (S('chapter', n='CASE FILE 017', title='The Black Dahlia', sub='Los Angeles · January 1947', bg='skyline'), [
        'This is the case of the Black Dahlia.']),
    (S('chapter', n=1, title='Beth', sub='1924 to 1946', bg='bulletin'), [
        'Part one. Beth.']),
    (S('photo', img='mugshot', name=None, tag='Booking photo, Santa Barbara, 1943 · public domain', cap=['Elizabeth Short, 1943']), [
        'Elizabeth Short was born on July the twenty-ninth, 1924, in Boston, the third of five sisters. Her friends called her Beth, or Betty. She grew up in Medford, Massachusetts.']),
    (S('stage', title='A family that lost its father', chips=['1929: the father loses his savings', '1930: his car is found on a bridge', 'Everyone believes he has drowned']), [
        'In 1930, her father\'s car was found abandoned on a bridge over the Charles River, and the family assumed that he had jumped. Her mother went to work as a bookkeeper to feed five daughters. Elizabeth suffered from asthma and bronchitis, and at fifteen she had lung surgery. Doctors advised her to spend winters in a warmer place, so she went to Florida.']),
    (S('night', date='DECEMBER 1942', place='Vallejo, California', cap=['Beth, 18', 'A letter from a father she thought was dead'], bg='long_beach_1940s', tag='Southern California coast today'), [
        'In late 1942, her mother received a letter from her husband. He was not dead. He had started a new life in California. At eighteen, Beth went to live with him in Vallejo. They quarrelled, and in a few weeks she moved out.']),
    (S('stage', title='1943 to 1945', chips=['A job at an Army base near Lompoc', 'Arrested in Santa Barbara for underage drinking', 'Her fingerprints went on file']), [
        'She worked at an army base store. In September 1943, police in Santa Barbara arrested her for drinking in a bar while underage. That arrest would matter later, because it put her fingerprints on file with the FBI.']),
    (S('stage', title='A love, and a loss', chips=['Florida, 1944 to 1945', 'Major Matthew Gordon, a decorated pilot', 'He died in a plane crash, August 10, 1945']), [
        'In Florida, she met a decorated Army Air Force pilot, Major Matthew Gordon. She told friends that he had proposed. He was killed in a plane crash on August the tenth, 1945. She had loved a man who did not come home from the war.']),
    (S('night', date='JULY 1946', place='Los Angeles', cap=['Beth, 21', 'Looking for a new start'], bg='hollywood_and_vine', tag='Hollywood and Vine today'), [
        'In July 1946, she came to Los Angeles, to visit a friend stationed near Long Beach. She spent the last six months of her life in Southern California. She worked as a waitress, and she rented a room behind a Hollywood nightclub. Many people have called her an aspiring actress. But she had no known acting jobs, and no film credits.']),
    (S('stage', title='A young woman in a hard city', chips=['No steady home', 'No steady job', 'Many friends, few who knew her well'], bg='hollywood_and_vine', bgs=['hollywood_and_vine', 'hollywood_cbs_1940s']), [
        'She moved from one cheap room to another. She had many acquaintances, and few close friends. She was a young woman, alone, with very little money, in a city full of people who had come to Los Angeles to be discovered.']),
]

C2 = [
    (S('chapter', n=2, title='Six days', sub='January 9 to 15, 1947', bg='biltmore_exterior'), [
        'Part two. Six days.']),
    (S('night', date='JANUARY 9, 1947', place='The Biltmore Hotel, Los Angeles', cap=['Beth is dropped off', 'Robert "Red" Manley, 25'], tag='The Biltmore lobby today', bg='biltmore_lobby', bgs=['biltmore_lobby', 'biltmore_hall']), [
        'January the ninth, 1947. A salesman named Robert Red Manley, twenty-five, and married, has driven Beth back to Los Angeles from San Diego. He later told police that he left her at the Biltmore Hotel, in downtown Los Angeles, where she was to meet one of her sisters. Some hotel staff recalled seeing her use the lobby telephone.']),
    (S('stage', title='The last sighting', chips=['Manley left about 7 p.m.', 'A doorman saw her leave alone at about 10 p.m.', 'After that: nothing reliable'], bg='biltmore_exterior', bgs=['biltmore_exterior', 'biltmore_hall']), [
        'A doorman said he saw her leave the hotel alone, at about ten that night. After that, there is no reliable sighting of Elizabeth Short alive.']),
    (S('big', lines=['Six days.', 'Nobody knows', 'where she was.'], red=2, size=108, bg='biltmore_hall'), [
        'Six days passed. Police and the district attorney checked every reported sighting during this time, and ruled each one out. Some were just other women, who looked like her. Where she was in that week, nobody knows.']),
    (S('photo', img='south_norton_ave', tag='South Norton Avenue today · CC BY-SA 3.0', cap=['South Norton Avenue, Leimert Park']), [
        'On the morning of January the fifteenth, Betty Bersinger found her. The police were called, and the crime scene was closed. The doctors said she had been dead for about ten hours.']),
    (S('big', lines=['The crime was so', 'shocking that the', 'city could not look away.'], red=1, size=92, bg='leimert_park_houses'), [
        'We will not describe what was done to her. It is enough to say that it shocked the police, and it shocked the country.']),
    (S('stage', title='Cause of death', chips=['Autopsy: a cerebral hemorrhage', 'Newspapers said she was tortured for hours', 'The police let the story spread'], bg='certificate', bgs=['certificate', 'la_city_hall_night']), [
        'The autopsy said that she died of a cerebral hemorrhage. But the newspapers wrote that she had been tortured for hours. That was false. The police let the story circulate, to keep her real cause of death secret.']),
    (S('photo', img='fbi_card', tag='Real record · FBI fingerprint card · public domain', cap=['Her fingerprints, on file with the FBI']), [
        'To find out who she was, police needed her name. They took her fingerprints, and sent them to the FBI. And because she had been arrested in Santa Barbara in 1943, the FBI had them on file.']),
    (S('night', date='JANUARY 15, 1947', place='Medford, Massachusetts', cap=['Phoebe Short', 'A phone call from a reporter'], bg='skyline', tag='Los Angeles today'), [
        'Then came one of the worst moments of the case. The Los Angeles Examiner, a Hearst newspaper, wanted to be first with the story. A reporter telephoned her mother, Phoebe Short, in Boston. He told her that her daughter had won a beauty contest.']),
    (S('stage', title='What the reporters did', chips=['He told her: a beauty contest', 'He asked her for personal details', 'Only then: "she has been murdered"'], bg='la_times_1939'), [
        'He asked about her daughter\'s school days, and took notes. Another reporter later said he was still appalled. Only after they had learned everything they wanted did the reporters tell Phoebe the truth.']),
    (S('stage', title='A newspaper hides her mother', chips=['The Examiner offered to fly her to Los Angeles', 'It kept her away from police and other reporters', 'To protect its exclusive'], bg='la_times_1939'), [
        'The newspaper then offered to pay for her to come to Los Angeles. But it kept her away from the police, and from other reporters, to protect its scoop.']),
]

C3 = [
    (S('chapter', n=3, title='The Black Dahlia', sub='The press, the letters, the dead end', bg='la_times_1939'), [
        'Part three. The Black Dahlia.']),
    (S('stage', title='A name for the headlines', chips=['"Black Dahlia", from the film The Blue Dahlia', 'Newspapers called her an "adventuress"', 'They wrote "sex fiend slaying"'], bg='blue_dahlia_1946'), [
        'The newspapers gave her a name. The Black Dahlia. It may have been a joke on the film The Blue Dahlia, which had come out the year before. Reporters called her an adventuress, who prowled Hollywood Boulevard. And they wrote words like sex fiend slaying. They were selling newspapers. They were not describing a young woman.']),
    (S('photo', img='bluedahlia_film', name=None, tag='Film still, The Blue Dahlia, 1946 · public domain', cap=['The Blue Dahlia, 1946']), [
        'Where the name came from is disputed. One story is that people at a drugstore in Long Beach nicknamed her that, as a joke, in 1946. Another is that a reporter invented it. Nobody can prove either story.']),
    (S('stage', title='January 21 to 24', chips=['A caller phones the Examiner\'s editor', '"Expect some souvenirs of Beth Short in the mail"', 'A package arrives, cleaned with gasoline'], bg='la_times_1939'), [
        'On January the twenty-first, a man phoned the Examiner\'s editor, and claimed to be Short\'s killer. He told the editor to expect some souvenirs in the mail. Three days later, a package arrived, with words cut from newspapers, saying, here is Dahlia\'s belongings, letter to follow.']),
    (S('stage', title='Inside the package', chips=['Her birth certificate and photographs', 'An address book with "Mark Hansen" on the cover', 'Cleaned with gasoline, with partial fingerprints'], bg='police_bulletin'), [
        'Inside were her birth certificate, business cards, photographs, and an address book, with the name Mark Hansen on the cover. The package had been cleaned with gasoline, but some partial fingerprints were found.']),
    (S('quote', text='Here it is. Turning in Wed., Jan. 29, 10 am. Had my fun at police. Black Dahlia Avenger.', who='A letter to the Los Angeles Examiner, January 26, 1947, as quoted by Wikipedia', bg='la_city_hall_night'), [
        'On January the twenty-sixth, a handwritten letter arrived at the Examiner.']),
    (S('stage', title='He did not come', chips=['Police waited at the place named', 'On Jan 29, he did not appear', 'Another letter: "Have changed my mind"'], bg='la_city_hall_night'), [
        'Police waited at the place that was named, on the morning of January the twenty-ninth. Nobody came. At one o\'clock, another letter arrived at the Examiner, saying, have changed my mind. You would not give me a square deal.']),
    (S('stage', title='The people the police checked', chips=['Mark Hansen: a nightclub owner who knew her · cleared', 'Over 150 men interviewed', 'Manley: questioned hard, then cleared']), [
        'The police looked at Mark Hansen, a wealthy nightclub and theater owner, who had let Short stay at his home. He was cleared. They interviewed more than a hundred and fifty men. Red Manley was questioned hard, and he was cleared too.']),
    (S('stage', title='The hunt', chips=['400 sheriff\'s deputies and 250 state patrol officers', 'Storm drains and the Los Angeles River searched', 'A $10,000 reward'], bg='skyline', bgs=['skyline', 'leimert_park_houses']), [
        'Seven hundred and fifty investigators worked on the case at first. They searched storm drains, empty buildings and the Los Angeles River. A city councilman offered a ten thousand dollar reward. People came forward with confessions. Most were dismissed. Several of the false confessors were charged with obstruction of justice.']),
    (S('big', lines=['We\'ve got', 'nothing.'], red=1, size=128, bg='la_city_hall_night'), [
        'About a week into the investigation, the head detective, Harry Hansen, told reporters, we\'re right back where we started. We\'ve got nothing.']),
]

C4 = [
    (S('chapter', n=4, title='Theories, never answers', sub='1947 to today', bg='la_city_hall_night'), [
        'Part four. Theories, never answers.']),
    (S('stage', title='The front page', chips=['35 days on the front page of the Examiner', 'Leads leaked to reporters', 'Detectives blamed the press'], bg='la_times_1939'), [
        'For thirty-five days, the case was on the front page of the Examiner. One of the lead detectives, Sergeant Finis Brown, later blamed the press for damaging the case, by digging up details and printing unverified reports.']),
    (S('stage', title='Did a doctor do it?', chips=['Detectives suspected someone with medical skill', 'USC medical students were checked', 'No match was found'], bg='leimert_plaza'), [
        'Police wondered if the killer might have had medical skills. They asked a medical school near the scene for a list of its students. Background checks followed. They led nowhere.']),
    (S('stage', title='1949', chips=['A grand jury looks at the LAPD', 'More than a dozen unsolved killings of women', 'Between 1943 and 1949'], bg='la_city_hall_night'), [
        'By 1949, a grand jury was asking why the Los Angeles police had failed to solve so many killings of women and children. Over a dozen unsolved cases involved young women, between 1943 and 1949. Authorities wondered at the time if one person was responsible for some of them. They never proved it.']),
    (S('stage', title='Suspects, and what is known', chips=['Dozens of names proposed since 1947', 'Some cleared by police at the time', 'None has ever been charged']), [
        'Over the years, authors and amateur investigators have proposed many names. Let us look at a few of them. Remember: these are theories. None of these men was ever charged.']),
    (S('stage', title='Leslie Dillon', chips=['A bellhop, and a true-crime fan', 'Police questioned him, then cleared him', 'A 2017 book argues he was involved']), [
        'Leslie Dillon was a bellhop who wrote to a police psychiatrist, offering ideas about the case. Police investigated, and cleared him. A 2017 book, Black Dahlia, Red Rose, argues that he was involved. Others say there is no proof.']),
    (S('source', id='ladailymirror_dillon', pub='LA DAILY MIRROR  ·  5 REASONS DILLON DID NOT KILL ELIZABETH SHORT'), [
        'The historian behind the LA Daily Mirror blog, a former Los Angeles Times editor, published five reasons why Dillon did not do it. That is how divided the people who study this case are.']),
    (S('stage', title='Dr. George Hodel', chips=['A Los Angeles physician', 'Named by his son, a former LAPD detective', 'Never charged'], bg='sowden'), [
        'And there is Dr. George Hodel, a Los Angeles physician. After he died, his own son, Steve Hodel, a retired LAPD homicide detective, accused him of the murder. George Hodel was never charged with it.']),
    (S('quote', text='Supposin\' I did kill the Black Dahlia. They couldn\'t prove it now. They can\'t talk to my secretary because she\'s dead.', who='From a 1950 police wiretap of George Hodel\'s home, as reported by Wikipedia from grand jury notes', bg='la_city_hall_night'), [
        'In 2003, grand jury notes showed that investigators had bugged Hodel\'s home. One recorded remark became famous.']),
    (S('stage', title='Careful with that quote', chips=['An unidentified visitor was in the room', 'We do not have the full recording', 'Hodel was never charged'], bg='sowden'), [
        'But be careful. We only have notes of what was recorded. We do not know the context. And a remark like that is not proof. Experts disagree about what it means.']),
    (S('photo', img='kingsbury', tag='Kingsbury Run, Cleveland, 1936 · public domain', cap=['Cleveland, 1936: the Torso murders']), [
        'Some authors have linked the case to the Cleveland Torso Murders of the 1930s. The Los Angeles police studied that idea in 1947, and decided there was no connection.']),
    (S('stage', title='False confessions', chips=['60 confessions in the first weeks', 'More than 500 since then', 'Some people were not even born in 1947'], bg='la_city_hall_night'), [
        'And there have been confessions. Sixty in the first weeks. More than five hundred since then. Some by people who had not even been born in 1947. One detective said it was amazing how many people offered up a relative as the killer.']),
    (S('big', lines=['Many names.', 'No proof.'], red=1, size=126, bg='la_city_hall_night'), [
        'Many names. No proof. Not one has been confirmed.']),
]

C5 = [
    (S('chapter', n=5, title='What was true', sub='Myths, and what the case changed', bg='mountain_view_cem'), [
        'Part five. What was true.']),
    (S('stage', title='The myths', chips=['"She was a prostitute"', '"She was tortured for hours"', '"She worked at the Hollywood Canteen"']), [
        'A great deal of what people think they know about Elizabeth Short is not true, or is not proven. The rumor that she was a prostitute. The historian Larry Harnisch says that the grand jury found no evidence. The story that she was tortured for hours. The autopsy does not show it. The story that she worked at the Hollywood Canteen. Harnisch says she did not even live in Los Angeles until after it closed.']),
    (S('stage', title='A legend, built on rumor', chips=['She was a prostitute', 'She was pregnant', 'She was a lesbian', 'None of it is established']), [
        'One writer counted the rumors. She was a prostitute. She was pregnant. She was a lesbian. And somehow, instead of fading away over time, the legend just kept getting bigger. Most of it came from newspapers, and from authors, not from evidence.']),
    (S('source', id='wirb_2026_mann', pub='WASHINGTON INDEPENDENT REVIEW OF BOOKS  ·  5 FEBRUARY 2026'), [
        'In 2026, the author William J. Mann published a new book, Black Dahlia. It focuses less on the killer, and more on her last months. A reviewer wrote that it shows her as both a symbol, and a victim, of her time. And that even with all his research, Mann has no more idea of who murdered her than the police did.']),
    (S('stage', title='What the case changed', chips=['Feb 2, 1947: a bill for a sex offender registry', 'California became the first state to require it', 'The press and police: a very different relationship']), [
        'There was one lasting change. On February the second, 1947, just two weeks after her death, a California assemblyman, C. Don Field, introduced a bill to create a registry of sex offenders. California became the first state to make registration mandatory.']),
    (S('stage', title='The family', chips=['Her mother Phoebe moved to Oakland', 'To be near her daughter\'s grave', 'She returned east in the 1970s, and died in 1992'], bg='mountain_view_cem'), [
        'Her mother, Phoebe, moved to Oakland, California, to be near her daughter\'s grave. In the 1970s, she returned to the East Coast. She died in 1992, at the age of ninety-four.']),
    (S('photo', img='grave', tag='Mountain View Cemetery, Oakland · CC BY 2.5', cap=['Elizabeth Short\'s grave, Oakland']), [
        'Elizabeth Short is buried at Mountain View Cemetery in Oakland.']),
    (S('stage', title='The legend', chips=['1987: James Ellroy\'s novel "The Black Dahlia"', '2006: the film', 'Books, shows, games: none are the true story'], bg='hollywood_and_vine'), [
        'Since then, she has been the subject of countless books, films and television shows. The most famous, James Ellroy\'s novel, and the 2006 film based on it, are fiction. They bear little relation to the real case.']),
    (S('photo', img='bulletin', name=None, tag='1947 LAPD bulletin photo · public domain', cap=['Elizabeth Short, 1947']), [
        'Behind all of that was a real person. A young woman, from a family of five sisters, from Massachusetts, who loved a pilot who did not come home, and who went west to start again.']),
    (S('big', lines=['Her name', 'was Elizabeth.'], red=1, size=122, bg='mountain_view_cem'), [
        'Her name was Elizabeth Short. Her friends called her Beth. The nickname that the papers gave her is the one the world remembers. Who do you think killed her? Or do you think we will ever know? Tell us in the comments, and follow for the next case.']),
]

CHAPTERS = [C1, C2, C3, C4, C5]
