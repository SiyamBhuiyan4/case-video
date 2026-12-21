"""Case 013: Ted Kaczynski (the Unabomber). Each scene is (animation, narration lines). Edit style 2 (2.5D).
Facts: archival_record.md (Wikipedia, revision 1389985424); NPR Fresh Air (2017, FBI profiler James Fitzgerald); The New York Times (5 May 1998);
BBC News (May 2012); The Guardian (22 June 2000, 11 June 2023); PBS NewsHour / AP (June 2023); NBC News (autopsy report); the manifesto's first sentence (The Anarchist Library copy, shown only as a source).
Written to the 2026-12-16 hook rules and the 2026-12-17 edit style 2.
No gore: the attacks are said in plain words and never described. The film is about the victims and the hunt, not his ideas: his arguments are not summarised or praised, and the
killings are said to be murder. His mental health is told as it is in the record: a diagnosis of 'paranoid schizophrenia' that is disputed.
Left out because the sources disagree or are thin: the Zodiac theory (no evidence), the 1966 episode, details of dog poisonings."""

def S(k, **kw):
    return {"k": k, **kw}

E, M = "extra/", "../media/"
IMAGES = {
    "mug": M + "01_Ted_Kaczynski_2_cropped.jpg", "prescott": M + "02_8_Prescott_St.jpg", "cabin": M + "03_Cabin_outside_1_0.jpg",
    "reward": M + "04_FBI_Reward_poster_Unabomber.jpg", "merit": M + "06_Kaczynski_merit_club.png", "crimemuseum": M + "08_National_Crime_Museum_9_19160492756.jpg",
    "fullmug": M + "10_Ted_Kaczynski_full_mugshot.jpg",
    **{n: E + n + ".jpg" for n in ["adx_florence", "auction_typewriter", "berkeley", "bomb_shrapnel", "cabin_triptych", "david_kaczynski", "dulles_airport",
                                   "fbi_sketch_1987", "fmc_butner", "lincoln_mt", "manifesto_book", "michigan", "newseum_cabin", "sacramento", "supermax_co", "unabomber_bomb",
                                   "lincoln_snow1", "lincoln_snow2", "improvised_gun", "berkeley_view"]},
}
OUT = "Ted_Kaczynski_full_documentary.mp4"
FOCUS = {"mug": 0.1, "fullmug": 0.05, "merit": 0.3}
STYLE = 2
TITLE = "The Unabomber"
NOBG = "mug fullmug merit reward fbi_sketch_1987".split()
MAPS = {}
FALLBACK = {"adx_florence": "supermax_co", "supermax_co": "mug", "fmc_butner": "supermax_co", "berkeley": "michigan", "michigan": "prescott", "prescott": "mug",
            "lincoln_mt": "cabin", "cabin": "cabin_triptych", "cabin_triptych": "mug", "newseum_cabin": "cabin", "sacramento": "dulles_airport", "dulles_airport": "bomb_shrapnel",
            "bomb_shrapnel": "unabomber_bomb", "unabomber_bomb": "mug", "manifesto_book": "mug", "david_kaczynski": "mug", "auction_typewriter": "manifesto_book",
            "crimemuseum": "newseum_cabin", "merit": "mug"}
MONTAGE = ["mug", "cabin", "reward", "fbi_sketch_1987", "unabomber_bomb", "manifesto_book", "cabin_triptych", "merit", "fullmug"]
CREDIT_TAIL = ("Case pictures via Wikimedia Commons: Kaczynski booking photos, the FBI reward poster, FBI sketch, FBI evidence photos, prison photos (U.S. government works, public domain); "
               "school yearbook page (public domain); other place and object photos see sources.md. Real recording: FBI (U.S. Government work, public domain).\n")

KEYS = """Kaczynski Ted Unabomber UNABOM Montana Lincoln Harvard Michigan Berkeley Chicago Evergreen Park David manifesto FBI Fitzgerald Turchie Douglas Scrutton Mosser Murray
Sacramento Salt Lake Northwestern Crist Percy Wood Gelernter Epstein Hauser cabin journals Florence Burrell Clarke Serra Murray Ellul Industrial Society""".split()

C1 = [
    (S('night', date='APRIL 3, 1996', place='Near Lincoln, Montana', cap=['A cabin in the woods', 'Theodore Kaczynski, 53'], bg='lincoln_mt', tag='Lincoln, Montana today'), [
        'April the third, 1996. A small wooden cabin, deep in the woods near Lincoln, Montana. FBI agents come to the door, and arrest a thin, unkempt man.',
        'He is Theodore Kaczynski. And the agents believe he is the man they have hunted for almost seventeen years.']),
    (S('stage', title='What was inside', chips=['Bomb parts', 'One live bomb', '40,000 handwritten journal pages'], bg='improvised_gun', bgs=['improvised_gun', 'cabin']), [
        'Inside the cabin, they find bomb parts, and one live bomb. They find improvised guns. And they find forty thousand pages of handwritten journals, which describe his experiments with bombs, and the crimes of the Unabomber.']),
    (S('photo', img='mug', name='Ted Kaczynski', tag='Real photo · U.S. government · public domain', side=['Theodore Kaczynski', '53 years old', 'Arrested April 3, 1996']), [
        'Between 1978 and 1995, someone had mailed or handed out sixteen bombs, across the United States. Three people were killed, and twenty-three were hurt. The longest and most expensive investigation in the history of the FBI had not been able to name the man who did it.']),
    (S('counter', items=[[3, 'people killed'], [23, 'people injured'], [17, 'years of hunting']], title='The Unabomber · 1978 to 1996', bg='cabin_triptych'), [
        'Three people killed. Twenty-three injured. And seventeen years, with no name.']),
    (S('big', lines=['No fingerprints.', 'False clues.', 'No name.'], red=3, size=104, bg='unabomber_bomb', bgs=['unabomber_bomb', 'bomb_shrapnel']), [
        'He was careful. He took extreme care not to leave fingerprints. He hid false clues in his bombs on purpose. And he picked his victims so that nothing linked them to him.',
        'So how did the FBI finally find him? By the end of this video, you will see three things.']),
    (S('big', lines=['A sketch.', 'An essay.', 'A sentence.'], red=3, size=108), [
        'A sketch of a stranger, which the whole country saw. An essay of thirty-five thousand words, which a newspaper printed because the FBI asked it to. And one sentence, which a profiler read twice.']),
    (S('stage', title='The question', chips=['How do you catch a man', 'who leaves no trail?', 'And who was he, before?']), [
        'And you will see the question that this case still raises. How does a brilliant boy become the most wanted man in America?']),
    (S('chapter', n='CASE FILE 013', title='The Unabomber', sub='United States · 1978 to 1996', bg='cabin'), [
        'This is the case of Ted Kaczynski.']),
    (S('chapter', n=1, title='A walking brain', sub='1942 to 1969', bg='michigan'), [
        'Part one. A walking brain.']),
    (S('stage', title='Chicago, 1942', chips=['Born May 22, 1942', 'A sausage maker\'s son', 'His brother David was born in 1949']), [
        'Theodore John Kaczynski was born in Chicago on May the twenty-second, 1942. His father, Theodore, was a sausage maker. His mother was Wanda. His brother, David, was born seven years later.']),
    (S('photo', img='merit', name='Ted Kaczynski', tag='Real photo · school page · public domain', cap=['A National Merit finalist, age 15']), [
        'His family moved to the suburb of Evergreen Park, Illinois. Tests put his IQ at one hundred and sixty-seven, and he skipped the sixth grade. He later said that this was a turning point. Before it, he had friends. Afterwards, he was a boy among older children, who bullied him.',
        'At high school he played the trombone, and joined the maths club. A classmate remembered that he was never really seen as a person. He was always regarded as a walking brain.']),
    (S('photo', img='prescott', tag='8 Prescott Street, Cambridge · today', cap=['Harvard, 1958. He was sixteen.']), [
        'He graduated at fifteen, and went to Harvard at sixteen, on a scholarship. He lived at 8 Prescott Street, in a house for the youngest, brightest students. A high school classmate said that they packed him up and sent him to Harvard before he was ready. He did not even have a driver\'s license.']),
    (S('source', id='guardian_2000_murray', pub='THE GUARDIAN  ·  22 JUNE 2000'), [
        'At Harvard he joined a psychology study. A professor named Henry Murray asked students to write about their beliefs. Then, a stranger would attack those beliefs, in what Murray himself called vehement, sweeping, and personally abusive attacks. Kaczynski spent two hundred hours in the study.']),
    (S('stage', title='Did it matter?', chips=['His lawyers blamed the study', 'He said it had no real effect', 'Nobody can prove either']), [
        'His lawyers later said the study explained his anger. Kaczynski said he resented the invasion of his privacy, but that it had no significant effect on his life. That is where the record stops.']),
    (S('source', id='bbc_2012_harvard', pub='BBC NEWS  ·  MAY 2012'), [
        'He graduated from Harvard in 1962, with a degree in mathematics. Fifty years later, he answered a reunion survey from prison.']),
    (S('photo', img='michigan', tag='University of Michigan · today', cap=['The University of Michigan, 1962 to 1967']), [
        'He went on to the University of Michigan, and finished his doctorate in 1967. His thesis won the prize for the best mathematics dissertation of the year. One member of his committee said that perhaps ten or twelve men in the whole country understood it.']),
    (S('photo', img='berkeley', tag='Berkeley · today', cap=['Berkeley, 1967']), [
        'In late 1967, aged twenty-five, he became an assistant professor at the University of California, Berkeley. He was the youngest in its history. But his students did not like him. He taught straight from the textbook, and would not answer questions.']),
    (S('big', lines=['Out of', 'the blue.'], red=1, size=128, bg='berkeley'), [
        'On June the thirtieth, 1969, he resigned. He gave no reason. His department chairman called it quite out of the blue, and wrote that Kaczynski seemed almost pathologically shy.',
        'And he disappeared from academic life. In two years, he would be living in a cabin with no electricity, and no running water.']),
]

C2 = [
    (S('chapter', n=2, title='The cabin', sub='1971 to 1979', bg='lincoln_mt'), [
        'Part two. The cabin.']),
    (S('photo', img='cabin', tag='Real photo · U.S. government · public domain', cap=['The cabin near Lincoln, Montana']), [
        'In 1971 he moved into a small cabin that he had built himself, outside Lincoln, Montana. It had no electricity, and no running water. He rode an old bicycle into town, and read in the library. Money came from odd jobs, and from his family.']),
    (S('stage', title='His reading', chips=['The Technological Society, by Jacques Ellul', '"Ted\'s Bible," said his brother', 'Sabotage near his cabin from 1975'], bg='lincoln_snow1'), [
        'He read about society and politics. One book mattered most. The Technological Society, by Jacques Ellul. His brother David later said it became Ted\'s Bible. And from 1975, he started to commit sabotage, with fires and traps, against building projects near his home.']),
    (S('quote', text='It was from that point on I decided that, rather than trying to acquire further wilderness skills, I would work on getting back at the system. Revenge.',
       who='Ted Kaczynski, in an interview after his arrest, about finding a road through a wild plateau in 1983', bg='lincoln_mt'), [
        'He later told an interviewer when he decided to turn to violence. In the summer of 1983, he went back to a remote plateau that he loved, and found that a road had been built through the middle of it. This is what he said.']),
    (S('big', lines=['This was', 'not protest.'], red=1, size=118, bg='cabin'), [
        'Let us be clear. Whatever he thought of the world, what he did next was murder. And the people he chose had done nothing to him.']),
    (S('night', date='MAY 25, 1978', place='University of Illinois at Chicago', cap=['A package in a parking lot'], bg='gen:city'), [
        'May the twenty-fifth, 1978. In a parking lot at the University of Illinois at Chicago, someone finds a package, with the return address of a professor at Northwestern University. It is sent back to him. He has not sent it, so he calls campus police.',
        'An officer, Terry Marker, opens the package. It explodes, and he is slightly injured. It was the first bomb.']),
    (S('photo', img='dulles_airport', tag='Dulles Airport · today', cap=['American Airlines Flight 444, 1979']), [
        'In 1979, a bomb was placed in the cargo hold of American Airlines Flight 444, flying from Chicago to Washington. It set off smoke, and the pilots made an emergency landing. Officials said that it was powerful enough to destroy the plane. It had failed. Years later, Kaczynski wrote that he was relieved, because the target had been too indiscriminate.']),
    (S('stage', title='Percy Wood', chips=['The president of United Airlines', 'Hurt, but he survived', 'Cuts and burns over most of his body']), [
        'His next bomb went to the president of United Airlines, Percy Wood. Wood was cut and burned over most of his body, but he lived.']),
    (S('photo', img='unabomber_bomb', tag='A Unabomber device · CC BY-SA 3.0', cap=['Parts made from scrap']), [
        'The bombs were made mostly from scrap, the kind of thing you can find almost anywhere. And that was one of the reasons nobody could trace them. Postal inspectors gave the unknown bomber a name. The Junkyard Bomber.']),
    (S('stage', title='The false clues', chips=['Metal plates stamped "FC"', 'Eugene O\'Neill stamps', 'Tree branches and wood'], bg='unabomber_bomb', bgs=['unabomber_bomb', 'bomb_shrapnel']), [
        'He also left clues, on purpose. Many bombs had a metal plate stamped with the letters F C, which he later said stood for Freedom Club. He often used one-dollar stamps with the face of the playwright Eugene O\'Neill. And again and again, he used wood, in the bombs, and in the names of his targets.',
        'The FBI came to believe that most of these clues were false, and that he hid them so well, to make them look real.']),
    (S('big', lines=['The bomber', 'was learning.'], red=1, size=116, bg='bomb_shrapnel'), [
        'With every bomb, he got more skilled. And the people hunting him did not even know who they were looking for.']),
]

C3 = [
    (S('chapter', n=3, title='UNABOM', sub='1979 to 1995', bg='reward'), [
        'Part three. UNABOM.']),
    (S('stage', title='The task force', chips=['The FBI named the case UNABOM', 'University and Airline Bombing', '125 agents, in 1979'], bg='reward'), [
        'The FBI named the case UNABOM, for University and Airline Bombing. In 1979, a task force was formed, with one hundred and twenty-five agents from the FBI, the ATF and the Postal Inspection Service. In time, it would grow past one hundred and fifty people.']),
    (S('stage', title='Who is he?', chips=['1980: a profile from John Douglas', 'A clever man, linked to universities', '1983: a rival theory, a blue-collar mechanic']), [
        'In 1980, the FBI agent John Douglas and his team wrote a profile. It said the bomber was very intelligent, and had links to universities. But in 1983, the profile was dropped. A different theory said that, from the physical evidence, he must be a blue-collar airplane mechanic.',
        'Think about that. For years, the FBI went back and forth between two portraits of the same man. And the first one turned out to be closer to the truth.']),
    (S('photo', img='reward', tag='Real poster · FBI · public domain', cap=['The reward: one million dollars']), [
        'The task force opened a hotline, and offered a reward of one million dollars. But the investigators found little to work with. The victims, they later learned, had been picked at random, from library research.']),
    (S('stage', title='1981 to 1985', chips=['A bomb found at the University of Utah, 1981', 'Vanderbilt, 1982: a secretary injured', 'Berkeley, 1982 and 1985: two more people hurt'], bg='bomb_shrapnel'), [
        'The bombs kept coming. In 1981, a package was found at the University of Utah, and defused. In 1982, a secretary at Vanderbilt University, Janet Smith, was hurt when she opened a package meant for a professor. Then two more bombs at Berkeley. In 1985, an Air Force captain and student, John Hauser, lost four fingers, and the sight in one eye.']),
    (S('night', date='LATE 1985', place='Sacramento, California', cap=['Hugh Scrutton, 38'], bg='sacramento', tag='Sacramento today'), [
        'Late in 1985, in the parking lot of a computer store in Sacramento, a bomb packed with nails killed the store owner, Hugh Scrutton. He was thirty-eight years old. He was the first person the Unabomber killed.']),
    (S('photo', img='fbi_sketch_1987', name=None, tag='Real FBI sketch · 1987 · public domain', cap=['The sketch that went across America']), [
        'In February 1987, a bomb disguised as a piece of lumber was left in the parking lot of a computer store in Salt Lake City. It injured Gary Wright. This time, someone saw the bomber planting it. And the FBI made a sketch from what was seen, and showed it to the whole country.']),
    (S('big', lines=['Then,', 'nothing.'], red=1, size=128, bg='bomb_shrapnel'), [
        'And then, for six years, nothing. Many people thought he was gone. He was not.']),
    (S('stage', title='1993', chips=['Charles Epstein, San Francisco', 'David Gelernter, Yale', 'Two bombs in one weekend']), [
        'In 1993, after the pause, he mailed two bombs on the same weekend. One went to the home of a geneticist, Charles Epstein, who lost several fingers. The other went to a Yale computer scientist, David Gelernter, who lost the sight in one eye, hearing in one ear, and part of a hand.']),
    (S('clip', file='sfx/inside_fbi_unabomber.mp3', start=193.5, dur=20.8, bg='reward',
       said="He said, when do you think you can be here? How quickly can you get up to San Francisco from Palo Alto, which was in the South Bay? I said, well Ed, I have a number of things to wrap up, of course, so how about a couple of weeks? He said, how about this afternoon at about two or three o'clock?",
       who='FBI Special Agent Terry Turchie, on being asked to lead the Unabomber task force, FBI podcast "Inside the FBI"', tag='Real recording · FBI · public domain'), [
        'By 1994, the investigation had stalled. The FBI chose a new leader. In a real recording from an FBI podcast, he remembers the phone call that put him in charge.']),
    (S('stage', title='1994 and 1995', chips=['Thomas Mosser, a New Jersey executive', 'Gilbert Murray, a timber lobbyist', 'Three murders']), [
        'In 1994, a public relations executive in New Jersey, Thomas Mosser, was killed by a bomb that came in the mail to his home. The Unabomber later wrote to The New York Times that he had chosen him because of his work for the company behind the Exxon Valdez oil spill.',
        'In 1995, a bomb killed Gilbert Murray, the president of a timber industry association. It was addressed to a man who had held his job before. Three people were dead.']),
    (S('stage', title='Stop and think like a detective', chips=['A brilliant bomber, who uses scrap', 'No fingerprints, no pattern in victims', 'Two profiles, both a little wrong'], bg='lincoln_snow2', bgs=['lincoln_snow2', 'cabin']), [
        'Stop here and think like a detective. The bomber makes his bombs from scrap, and leaves false clues. He picks victims from library books. He has been silent for years. What would you check first? Tell us in the comments. The answer is coming.']),
    (S('big', lines=['Then he', 'wrote a letter.'], red=1, size=114, bg='reward'), [
        'And then, in 1995, the Unabomber did something that nobody expected. He started to write to the newspapers. And he made an offer.']),
]

C4 = [
    (S('chapter', n=4, title='The manifesto', sub='1995 to 1996', bg='manifesto_book'), [
        'Part four. The manifesto.']),
    (S('stage', title='The offer', chips=['1995: letters to the media', 'A 35,000 word essay', '"Desist from terrorism"']), [
        'In 1995, Kaczynski sent letters to the media. He demanded that a major newspaper print, word for word, an essay of thirty-five thousand words, called Industrial Society and Its Future. If it did, he said, he would desist from terrorism.']),
    (S('photo', img='manifesto_book', tag='The manifesto · FBI photo · public domain', cap=['"Industrial Society and Its Future"']), [
        'Should they print it? It was a terrible choice. Printing it meant giving a killer what he wanted. Not printing it meant more bombs. The attorney general, Janet Reno, and the FBI director, Louis Freeh, recommended that it be published, for public safety, and in the hope that a reader would recognise the author.']),
    (S('quote', text='The Industrial Revolution and its consequences have been a disaster for the human race.', who='Industrial Society and Its Future, opening sentence, as printed by The Washington Post, September 1995', bg='manifesto_book'), [
        'In September 1995, The Washington Post printed it. It begins with this claim. That the Industrial Revolution and its consequences have been a disaster for the human race. We will not go through his arguments. What matters for this story is that thousands of people read it, and one of them was David Kaczynski\'s wife, who read it, and thought of her husband\'s brother.']),
    (S('stage', title='The wife\'s suspicion', chips=['The FBI had asked the public for help', 'Excerpts were published first', 'She urged her husband to read it'], bg='berkeley_view', bgs=['berkeley_view', 'berkeley']), [
        'The FBI had told the public where it thought the bomber came from. Chicago, Salt Lake City, and later the San Francisco Bay Area. Parts of the essay were published first. And they made David Kaczynski\'s wife wonder. She urged him to read it.']),
    (S('photo', img='david_kaczynski', tag='David Kaczynski · later photo', cap=['David Kaczynski, Ted\'s brother']), [
        'David did not believe it, at first. But he read the manifesto a week after it was published. And he found something that frightened him. He searched old family papers, and found letters that Ted had written to newspapers in the 1970s. They used the same kind of phrasing.']),
    (S('stage', title='A hard choice', chips=['David hired a private investigator', 'A lawyer, Tony Bisceglie, kept it secret', 'They feared a deadly raid']), [
        'David hired a private investigator in Chicago, and a lawyer in Washington. His family wanted to protect Ted. They were afraid of a violent raid, like the ones at Ruby Ridge and Waco. They tried to approach the FBI quietly.']),
    (S('stage', title='The experts compare', chips=['A former FBI profiler, Clint Van Zandt', 'Better than a 60 percent chance', 'February 1996: an essay reaches the FBI']), [
        'In early 1996, a former FBI profiler, Clinton Van Zandt, compared the manifesto with copies of Ted\'s letters. He thought that it was more than sixty percent likely that one person had written both. A second team found it even more likely. In February 1996, the lawyer gave the FBI an essay that Ted had written in 1971.']),
    (S('source', id='npr_2017_fitzgerald', pub='NPR FRESH AIR  ·  2017  ·  FBI PROFILER JAMES FITZGERALD'), [
        'And an FBI profiler, James Fitzgerald, read the manifesto twice. The second time, he noticed one short sentence. It ended, you can\'t eat your cake and have it too.']),
    (S('big', lines=['"Eat your cake', 'and have it too."'], red=2, size=108, bg='manifesto_book'), [
        'It is a small thing. But Americans do not say it like that. We say, you can\'t have your cake and eat it too. Fitzgerald said that the author had somehow transposed the verbs. Then he compared it with the essay from 1971.']),
    (S('stage', title='A case built on words', chips=['Similar phrasing in the manifesto and the 1971 essay', 'Linguistic analysis, with the life facts', 'An affidavit for a search warrant']), [
        'Fitzgerald found similarities in the way the two texts were written. The head of the investigation, Terry Turchie, used that analysis, together with facts from the bombings and from Kaczynski\'s life, in a sworn statement to ask a judge for a search warrant.',
        'But even then, not everyone at the FBI was sure. The warrant itself said that several experts believed someone else had written the manifesto.']),
    (S('stage', title='A leak', chips=['David wanted to stay anonymous', 'His name leaked to CBS News', 'Dan Rather called the FBI director'], bg='lincoln_snow1', bgs=['lincoln_snow1', 'lincoln_snow2']), [
        'David had been promised that his name would stay secret. But in early April 1996, it leaked to CBS News. The anchorman, Dan Rather, called the FBI director, who asked for twenty-four hours before the story went on air. The FBI hurried to get a warrant from a federal judge in Montana.']),
    (S('stage', title='What would you do?', chips=['Your brother may be a killer', 'You are not sure', 'Three people are dead']), [
        'Stop for a moment, and think about David. If you thought that your own brother might be the killer, and you could be wrong, what would you do? Tell us in the comments.']),
    (S('big', lines=['He went', 'to the FBI.'], red=1, size=118, bg='david_kaczynski'), [
        'David chose to tell the truth, though he feared what it would do to his family. On April the third, 1996, the FBI went to the cabin.']),
]

C5 = [
    (S('chapter', n=5, title='Life without parole', sub='1996 to 2023', bg='supermax_co'), [
        'Part five. Life without parole.']),
    (S('photo', img='cabin_triptych', tag='FBI photos of the cabin · public domain', cap=['The cabin, April 1996']), [
        'On April the third, 1996, FBI agents arrested Kaczynski at his cabin. A search found bomb parts, improvised guns, and one live bomb. They found what appeared to be the original typed manuscript of the manifesto. And forty thousand handwritten journal pages, some of them written in two code systems that he had made himself.',
        'The investigation had cost the FBI more than fifty million dollars.']),
    (S('photo', img='fullmug', name='Ted Kaczynski', tag='Real photo · U.S. government · public domain', side=['Theodore Kaczynski', '1996', 'Ten counts, June 1996']), [
        'In June 1996, a federal grand jury charged him with ten counts of illegally transporting, mailing and using bombs. His court-appointed lawyers wanted to argue that he was insane, to save him from the death penalty. He refused.']),
    (S('stage', title='January 1998', chips=['He asked to fire his lawyers', 'A psychiatrist: "paranoid" schizophrenia', 'Experts disagreed'], bg='sacramento'), [
        'On January the eighth, 1998, he asked to dismiss them. When that failed, he tried to kill himself the next day. A prison psychiatrist, Sally Johnson, found that he had paranoid schizophrenia. But she also found that he was fit to stand trial. Another expert, Park Dietz, said he was not psychotic. Years later, Kaczynski said two prison psychologists had told him that they saw no sign of the illness. The diagnosis is still disputed.']),
    (S('big', lines=['January 22,', '1998.'], red=1, size=120, bg='supermax_co'), [
        'On January the twenty-second, 1998, with the death penalty still possible, Ted Kaczynski pleaded guilty to all charges, in return for life in prison, with no chance of parole.']),
    (S('source', id='nyt_1998_sentence', pub='THE NEW YORK TIMES  ·  5 MAY 1998'), [
        'The New York Times reported the sentence. Four life sentences. Outside the courthouse stood his younger brother, David, who had first raised the suspicion.']),
    (S('photo', img='adx_florence', tag='ADX Florence, Colorado · Bureau of Prisons', cap=['ADX Florence, a supermax prison']), [
        'Kaczynski was sent to ADX Florence, the federal supermax prison in Colorado. He wrote to hundreds of people. In 2012, when the Harvard Alumni Association asked for the class of 1962\'s news, he wrote that his occupation was prisoner, and that he had won eight life sentences.']),
    (S('photo', img='auction_typewriter', tag='U.S. Marshals photo · public domain', cap=['Items from the cabin, sold in 2011']), [
        'In 2006, a judge ordered that items from his cabin be sold, to pay the fifteen million dollars he owed his victims. In 2011 the auction ran for two weeks. It raised more than two hundred and thirty thousand dollars. His cabin itself was displayed for years at the Newseum, and then at an FBI museum.']),
    (S('headline', pub='NBC News', date='Autopsy report', title="'Unabomber' Ted Kaczynski had late-stage rectal cancer and was 'depressed' before prison suicide", mark=['cancer', 'depressed'], bg='fmc_butner'), [
        'In 2021, he was found to have cancer, and was moved to a prison hospital in North Carolina. In 2023, he stopped his treatment. A doctor wrote in May that he seemed depressed.']),
    (S('source', id='guardian_2023_suicide', pub='THE GUARDIAN  ·  11 JUNE 2023'), [
        'At twenty-three minutes past midnight on June the tenth, 2023, he was found in his cell, with no pulse. He had taken his own life. He was pronounced dead at 8:07 that morning. He was eighty-one years old.']),
    (S('stage', title='What the case changed', chips=['Linguistic analysis helped win a search warrant', 'A hotline and a reward, with 150 people', 'A family member chose to speak']), [
        'What did the case change? It made the FBI take seriously the idea that how a person writes can be a clue. It showed how hard it is to catch a patient offender who leaves no pattern. And it showed what it can cost a family to tell the truth.']),
    (S('stage', title='His legacy', chips=['Online followers call him "Uncle Ted"', 'A manifesto copied by a Norwegian killer', 'Experts warn about spreading it']), [
        'Today, some people online admire him. Others have copied his words. The Norwegian killer, Anders Breivik, copied parts of the manifesto into his own, in 2011. Scholars have asked if it is right to spread his ideas at all. But remember what he did. He used bombs, against people who had no part in any of it.']),
    (S('photo', img='sacramento', tag='Sacramento today', cap=['Remember them']), [
        'Remember the people. Hugh Scrutton, thirty-eight, killed in Sacramento. Thomas Mosser, killed at his home in New Jersey. Gilbert Murray, killed by a bomb sent to his timber industry association. And twenty-three people who were hurt, and who have lived with it ever since.']),
    (S('big', lines=['Would you', 'have told?'], red=1, size=124, bg='david_kaczynski'), [
        'Ted Kaczynski had left no fingerprints, and no pattern. In the end, he was caught by a brother who loved him, and who read his words. Would you have done what David did? Tell us in the comments, and follow for the next case.']),
]

CHAPTERS = [C1, C2, C3, C4, C5]
