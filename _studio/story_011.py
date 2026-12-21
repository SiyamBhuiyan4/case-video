"""Case 011: Aileen Wuornos. Each scene is (animation, narration lines). Edit style 2 (2.5D).
Facts: archival_record.md (Wikipedia, revision 1389880301); Capital Punishment in Context (the case pages: facts, trial, post-trial, mental illness);
CNN (9 Oct 2002); CBS News (20 Jul 2001); Clark County Prosecutor (Wuornos #805); Florida Supreme Court opinions (Wuornos v. State, 1994 to 1996);
Ms. Magazine (17 Jan 2021). Written to the 2026-12-16 hook rules and the 2026-12-17 edit style 2.
No gore: the killings are said in plain words and never described.
Told fairly: what Wuornos said about her childhood and about the men is given as what she said, and her own accounts changed several times.
Left out because the sources disagree: victims' ages (Spears 43 or 47, Antonio 61 or 62), the number of shots, Mallory's Maryland dates (1957 or 1958),
whether the jury could have heard about his record (the judge refused to admit the records; Dateline NBC found more in Nov 1992).
The 2001 words are from the CBS report of the hearing, the 2002 last words from CNN."""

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
    "mug": M + "01_Aileen_Wuornos_4x5_cropped.jpg", "lastresort": M + "02_The_Last_Resort_-_Port_Orange_FL_7113274795_cropped.jpg",
    **{n: E + n + ".jpg" for n in ["daytona", "deland_court", "fl_supct", "highway_night", "i75_fl", "i95_fl", "marion_court", "ormond", "raiford",
                                   "revolver_22", "troymi", "ocala", "portorange", "starke",
                                   "i95_signs", "i95_truck", "i95_daytona", "daytona_sign", "fl_pines", "volusia_marker", "marion_court2"]},
}
OUT = "Aileen_Wuornos_full_documentary.mp4"
FOCUS = {"mug": 0.2}   # portrait photo: keep the face in frame (0 = top of the photo)
STYLE = 2          # 2026-12-17 edit style (000_MUST_READ, Step 7)
TITLE = "Highway Killer"
MAPS = {}
# used when a location photo is missing (every chain ends at a case photo)
FALLBACK = {"daytona": "i95_fl", "i95_fl": "highway_night", "highway_night": "mug", "i75_fl": "highway_night", "deland_court": "marion_court",
            "marion_court": "fl_supct", "fl_supct": "mug", "ormond": "daytona", "raiford": "mug", "revolver_22": "highway_night",
            "troymi": "ormond", "ocala": "i75_fl", "portorange": "daytona", "starke": "raiford", "lastresort": "daytona"}
MONTAGE = ["mug", "highway_night", "lastresort", "ocala", "marion_court", "i95_fl", "deland_court", "daytona", "raiford"]
CREDIT_TAIL = ("Case pictures via Wikimedia Commons: Aileen Wuornos police photo (Florida Department of Corrections, public domain); "
               "The Last Resort, Port Orange, photo by RustyClark, CC BY 2.0; execution chamber photo, Florida Department of Corrections (public domain); "
               "other place photos see sources.md.\n")

KEYS = """Wuornos Aileen Moore Tyria Mallory Spears Carskaddon Siems Burress Humphreys Antonio Volusia Marion Daytona Florida Orange Springs
palm thumbprint pawn Horzepa Munster Last Resort Williams Blount Tanner Hutcheson Dateline Starke Raiford confessed self-defense
death sentence competent Bush execution Maryland Michigan Troy Rochester""".split()

C1 = [
    (S('night', date='JANUARY 14, 1991', place='Volusia County Jail, Florida', cap=['A telephone call', 'Aileen Wuornos, 34'], tag='Daytona Beach today', bg='daytona', bgs=['daytona', 'daytona_sign']), [
        'January, 1991. A county jail in Florida. A prisoner is called to the telephone.',
        'On the line is her girlfriend, Tyria Moore, and she is crying. Tyria says the police are trying to blame her for the murders, and that she is afraid they will arrest her.']),
    (S('stage', title='What the prisoner does not know', chips=['The police are listening', 'Tyria is working with them', 'She was promised immunity']), [
        'What the prisoner does not know is that every word is being recorded. Tyria is working with the police. She has been promised that she will not be charged.']),
    (S('source', id='clark_jail', pub='CLARK COUNTY PROSECUTOR  ·  WUORNOS #805'), [
        "The prisoner listens. And then she says the words the police are waiting for. I'm not going to let you go to jail. Listen, if I have to confess, I will."]),
    (S('big', lines=['And two days', 'later, she did.'], red=1, size=118, bg='daytona'), [
        'Two days later, on the morning of January the sixteenth, 1991, she did confess. She confessed to the killings. And Tyria, she said, had nothing to do with it.']),
    (S('photo', img='mug', name='Aileen Wuornos', tag='Real photo · Florida Department of Corrections', side=['Aileen Wuornos', '34 years old', 'Arrested January 9, 1991']), [
        'Her name was Aileen Wuornos. She was thirty-four years old, and she worked the highways of central Florida as a prostitute.',
        'Between November 1989 and November 1990, seven men, aged forty to sixty-five, were shot along those roads.']),
    (S('counter', items=[[7, 'men were killed'], [12, 'months'], [6, 'death sentences']], title='Florida · 1989 to 1990', bg='highway_night', bgs=['highway_night', 'i95_signs', 'fl_pines']), [
        'Seven men, in twelve months. She would be sentenced to death six times. And from the first day, she said that the men had attacked her.',
        'So, was she a cold killer who preyed on men who stopped to help? Or a woman fighting for her life on the road? As you will see, the truth is more complicated than either side wants it to be.']),
    (S('big', lines=['A palm print.', 'A thumbprint.', 'A secret.'], red=3, size=112), [
        'By the end of this video, you will see three things. A palm print on a car door. A thumbprint on a pawn shop ticket.',
        'And a secret about her first victim, which the jury never heard.']),
    (S('stage', title='The question', chips=['Was she a predator?', 'Or a survivor?', 'Or both?']), [
        'And you will see why, even now, people who study this case cannot agree on who she was.']),
    (S('chapter', n='CASE FILE 011', title='Highway Killer', sub='Florida · 1989 to 2002', bg='highway_night'), [
        'This is the case of Aileen Wuornos.']),
    (S('chapter', n=1, title='A girl no one kept', sub='1956 to 1986', bg='troymi'), [
        'Part one. A girl no one kept.']),
    (S('stage', title='Rochester, Michigan', chips=['Born February 29, 1956', 'Raised in Troy, Michigan', 'Her mother left when she was almost four']), [
        'Aileen Carol Pittman was born on February the twenty-ninth, 1956, in Rochester, Michigan. Her mother was sixteen. Her father went to prison, and she never met him.',
        'In January 1960, when Aileen was almost four, her mother left her and her brother with their grandparents, and never came back.']),
    (S('photo', img='troymi', tag='Troy, Michigan today', cap=['She grew up in Troy, a suburb of Detroit']), [
        'The grandparents, Lauri and Britta Wuornos, adopted the two children. At first, the children believed that their grandparents were their parents. They only learned the truth when Aileen was eleven.',
        "Both of the grandparents drank. A childhood friend said she saw Aileen's grandfather beat her with a belt. Aileen said he hurt her in other ways, too."]),
    (S('stage', title='What she said, and what friends said', chips=['Trading favours for cigarettes and food at 11', 'Pregnant at 14, she said after a rape', 'A son, given up for adoption, March 1971', 'Thrown out of the house at 15']), [
        'By eleven, she was already trading favours for cigarettes and food. At fourteen she was pregnant, after what she said was an attack by an adult.',
        'She gave birth to a boy in a home for unwed mothers, and her grandfather made her give him up. Soon after, her grandmother died, and her grandfather threw her out. She was fifteen.']),
    (S('stage', title='On her own', chips=['Living in the woods near home', 'Selling sex to survive', '1976: hitchhiking to Florida', 'A marriage that lasted nine weeks'], bg='i95_signs', bgs=['i95_signs', 'i95_truck']), [
        'She lived in the woods, and survived on the street. In 1976 she hitchhiked to Florida, married a sixty-nine year old yacht club president, and was in trouble with the police within weeks.',
        'The marriage was annulled after nine weeks.']),
    (S('stage', title='The next ten years', chips=['1981: armed robbery of a convenience store', 'Prison, 1982 to 1983', 'Forged checks, car theft, a stolen gun', 'Arrested again and again']), [
        'Over the next ten years she was arrested again and again. For a robbery of a convenience store, for which she served a year in prison. For forged checks, car theft, and carrying a gun.']),
    (S('photo', img='daytona', tag='Daytona Beach today', cap=['Daytona Beach, where Aileen met Tyria Moore']), [
        'In 1986, in a bar in Daytona Beach, thirty year old Aileen met twenty-four year old Tyria Moore, a motel maid.',
        'They moved in together. Aileen supported them both, by working the highways.']),
    (S('quote', text='It was love beyond imaginable. Earthly words cannot describe how I felt about Tyria.', who='Aileen Wuornos, at her trial, as quoted by Wikipedia', bg='daytona'), [
        'At her trial, Aileen said of Tyria, it was love beyond imaginable.']),
    (S('big', lines=['November 30,', '1989.'], red=1, size=120, bg='i95_fl', bgs=['i95_fl', 'i95_truck']), [
        'By the end of 1989, she was drinking heavily, and living from motel to motel. And on November the thirtieth, a man in a car stopped for her on a highway near Daytona Beach.']),
]

C2 = [
    (S('chapter', n=2, title='Seven men', sub='November 1989 to November 1990', bg='i75_fl'), [
        'Part two. Seven men.']),
    (S('night', date='NOVEMBER 30, 1989', place='Near Daytona Beach, Florida', cap=['Richard Mallory, 51'], bg='ormond', tag='Ormond, Florida · 1898 photo'), [
        'Richard Mallory was fifty-one, and owned an electronics repair shop in Clearwater.',
        'On November the thirtieth, 1989, Aileen Wuornos got into his car.']),
    (S('stage', title='What happened next: two stories', chips=['Aileen: he attacked her, she shot in self-defense', 'Police: she shot him and robbed him', 'Found December 13, in the woods', 'Shot several times'], bg='fl_pines'), [
        "Two days later, a deputy found Mallory's car, abandoned. On December the thirteenth, his body was found in a wooded area, several miles away. He had been shot several times.",
        'Aileen said Mallory had beaten and raped her, and that she shot him to save herself. Tyria Moore said Aileen never told her that.',
        'Two stories. One dead man. And only one person left alive who knew what had happened.']),
    (S('photo', img='i75_fl', tag='Florida highway today', cap=['Interstate 75 and U.S. 19']), [
        'Six months passed. Then, in the spring and summer of 1990, six more men died.']),
    (S('stage', title='1990', chips=['David Spears: missing May 19, a construction worker', 'Charles Carskaddon: May 31, a part-time rodeo worker', 'Peter Siems: June, a retired merchant seaman', 'Troy Burress: July, a sausage salesman'], bg='i95_daytona'), [
        'David Spears, a construction worker. Charles Carskaddon, who worked part-time in rodeos. Peter Siems, sixty-five, a retired merchant seaman, who set out from Jupiter, Florida, to visit relatives, and was never seen again.',
        'Troy Burress, a salesman who drove a sausage route near Ocala.']),
    (S('stage', title='Autumn 1990', chips=['Charles Humphreys: a retired Air Force major', 'Former police chief, child-abuse investigator', 'Walter Antonio: trucker and reserve police officer', 'November 1990'], bg='fl_pines'), [
        'Charles Humphreys, a retired Air Force major, who had been a police chief and a state child abuse investigator. And in November, Walter Antonio, a truck driver, security guard and reserve police officer.',
        'All seven were between forty and sixty-five. The six whose bodies were found had all been shot.']),
    (S('photo', img='i95_fl', tag='Interstate 95 today', cap=['Highways of central Florida']), [
        'Most had been robbed. Their cars were abandoned, and some of their belongings began turning up in pawn shops.']),
    (S('stage', title='A hard case to see', chips=['Bodies in several counties', "Several sheriff's offices", 'A killer with a gun and a car', 'Nobody was looking for a woman'], bg='i95_signs'), [
        "The bodies lay in several different counties, each with its own sheriff's office. It took time for anyone to see one pattern.",
        'And when they did, they were looking for a man.']),
    (S('stage', title='Stop and think like a detective', chips=['Two women ran from a crashed car', 'A palm print inside the car', 'Pawn tickets with a thumbprint and a false name', "A missing man's belongings"]), [
        "Stop here and think like a detective. A missing man's car is found crashed in a ditch. Two women run from it. Inside, a palm print. In pawn shops across the county, tickets with a thumbprint, and false names.",
        'Which clue would you follow first? Tell us in the comments. The answer is coming.']),
    (S('big', lines=['July 4, 1990.'], red=1, size=130, bg='i75_fl', bgs=['i75_fl', 'fl_pines']), [
        "It was July the fourth, 1990, Independence Day, when the missing seaman's car crashed on a country road in Orange Springs."]),
]

C3 = [
    (S('chapter', n=3, title='The crash and the thumbprint', sub='July 1990 to January 1991', bg='portorange'), [
        'Part three. The crash and the thumbprint.']),
    (S('night', date='JULY 4, 1990', place='Orange Springs, Marion County', cap=["Peter Siems's car"], bg='ocala', tag='Ocala area today'), [
        'On July the fourth, a Pontiac ran off a road in Orange Springs, in Marion County, and ended up in a ditch.',
        'Rhonda Bailey, who saw the crash, told police that two women got out and walked away. She described them to the police.']),
    (S('stage', title='What the police found', chips=['Sketches of two women, shown on TV', 'A palm print on the door handle', 'Pawn shop tickets with a thumbprint', 'Aliases: Lori Grody, Susan Blahovec']), [
        'Police put out drawings of the two women. Inside the car, they found a palm print on the door handle.',
        'And in pawn shops around Daytona Beach, they found ticket after ticket for objects that had belonged to dead men, each ticket signed with a false name, and marked with a thumbprint.']),
    (S('source', id='cpic_facts', pub='CAPITAL PUNISHMENT IN CONTEXT  ·  THE CASE OF AILEEN WUORNOS'), [
        "A receipt for an item that had belonged to Richard Mallory carried Aileen Wuornos's thumbprint."]),
    (S('big', lines=['The prints', 'matched.'], red=1, size=120, bg='portorange'), [
        'She had been arrested in Florida before, so her prints were on file. The palm print in the car matched the print on the pawn ticket.',
        'The police now knew who they were looking for. They did not have to look far.']),
    (S('photo', img='lastresort', tag='Real photo · The Last Resort, Port Orange · RustyClark, CC BY 2.0', cap=['The Last Resort, a biker bar in Port Orange']), [
        'On January the ninth, 1991, undercover officers arrested Aileen at The Last Resort, a biker bar in Port Orange, Florida.',
        'The reason given was an old warrant for carrying a concealed weapon, issued in the name of Lori Grody. By then, they already believed she was the killer.']),
    (S('stage', title='The second woman', chips=['January 10: police find Tyria Moore in Pennsylvania', 'She agrees to help in return for immunity', 'A police-guided motel room, many phone calls', 'Three days of calls']), [
        'Police found Tyria Moore the next day in Pittston, Pennsylvania. She agreed to help them in return for immunity.',
        'They flew her back to Florida, put her in a motel, and guided her phone calls to the jail. For three days she called, begging for help. On the third day, Aileen gave in.']),
    (S('call', who='Aileen Wuornos, to Tyria Moore', when='Recorded jail telephone call · January 1991', bg='deland_court'), [
        "Just go ahead and let them know what you need to know, what they want to know or anything, and I will cover for you, because you're innocent.",
        "I'm not going to let you go to jail. Listen, if I have to confess, I will."]),
    (S('stage', title='January 16, 1991', chips=['Confession to Larry Horzepa and Bruce Munster', 'She says Moore was not involved', 'She says: self-defense, every time']), [
        'On January the sixteenth she confessed to two detectives, Larry Horzepa and Bruce Munster. She said, over and over, that Tyria Moore was not involved in any way.',
        'She also said that each of the men had attacked, or tried to attack her, and that she had acted in self-defense.']),
    (S('big', lines=['Seven killings.', 'One claim.'], red=1, size=112, bg='fl_pines', bgs=['fl_pines', 'highway_night']), [
        'The police did not believe her. Six of the men had been found dead in woods and by roads. Their cars had been abandoned, and their belongings were in pawn shops.',
        'And a jury would have to decide if the first man, Richard Mallory, had been one of those she shot to save her own life.']),
]

C4 = [
    (S('chapter', n=4, title='The trial', sub='1992 to 1993', bg='deland_court'), [
        'Part four. The trial.']),
    (S('photo', img='deland_court', tag='Volusia County, DeLand today', cap=['DeLand, Florida · January 1992']), [
        'Wuornos was tried first for the murder of Richard Mallory, in DeLand, in January 1992. Her defense was self-defense.',
        'Under a Florida rule, called the Williams rule, the jury was also allowed to hear about her six other killings, to show a pattern.']),
    (S('stage', title='The Williams rule', chips=['Normally, other crimes are kept out', 'Florida lets them in to show a pattern', 'Six more shootings put before the jury', 'A self-defense claim, seven times?'], bg='volusia_marker'), [
        'That made her story very hard to believe. It is difficult to claim you were attacked seven times, by seven strangers, and shot each of them, and then took their cars.',
        'Tyria Moore also testified for the state.']),
    (S('headline', pub='Capital Punishment in Context', date='The trial', title='Aileen Wuornos - The Trial', mark=['less', 'than', 'two', 'hours'], bg='deland_court'), [
        'The jury was out for less than two hours. On January the twenty-seventh, 1992, they found her guilty of first degree murder.']),
    (S('quote', text='I was raped! I hope you get raped. Scumbags of America!', who='Aileen Wuornos, in court, as the guilty verdict was read, January 27, 1992 (Capital Punishment in Context)', bg='deland_court'), [
        'As the verdict was read, Wuornos shouted at the jury. That she was raped, and she hoped they would be too.']),
    (S('stage', title='The sentence', chips=['The jury recommended death', 'Judge Uriel Blount agreed', 'January 31, 1992', 'Her defense: she was mentally ill'], bg='deland_court', bgs=['deland_court', 'volusia_marker']), [
        'At the sentencing, defense psychiatrists said she was mentally unstable, with borderline and antisocial personality disorders.',
        'Four days after the verdict, the judge sentenced her to death.']),
    (S('headline', pub='Capital Punishment in Context', date='The post-trial period', title='Aileen Wuornos - The Post-Trial Period', mark=['Mallory', 'violent', 'rape'], bg='marion_court'), [
        'Then, in November 1992, a reporter for Dateline NBC, Michele Gillen, found out something about Richard Mallory.']),
    (S('source', id='cpic_posttrial', pub='CAPITAL PUNISHMENT IN CONTEXT  ·  POST-TRIAL PERIOD'), [
        "He had served ten years in prison in another state, for a violent rape. The detectives had earlier said there was no evidence for Wuornos's claims."]),
    (S('stage', title="Richard Mallory's record", chips=['Maryland: assault with intent to rape', 'Committed for treatment 1958 to 1962', 'The judge refused to admit the records', 'Never put before the jury']), [
        'Records from a Maryland institution showed that Mallory was committed there from 1958 to 1962, after a charge of assault with intent to rape. Her lawyers tried to put them before the jury. The judge refused.',
        'Her story about Mallory was not proved by this. But it was no longer easy to dismiss.']),
    (S('source', id='clark_prosecutor_805', pub='CLARK COUNTY PROSECUTOR  ·  WUORNOS #805'), [
        'There was another scandal. Within two weeks of her arrest, Wuornos and her lawyer had sold the movie rights to her story.']),
    (S('headline', pub='Capital Punishment in Context', date='The post-trial period', title='Aileen Wuornos - The Post-Trial Period', mark=['Tyria', 'Moore', 'detectives', 'book', 'movie', 'deals'], bg='marion_court2'), [
        'After the trial it came out that Tyria Moore, and three of the detectives on the case, had also made book and movie deals. The detectives later resigned.']),
    (S('quote', text="I wanted to confess to you that Richard Mallory did violently rape me as I've told you; but these others did not. [They] only began to start to.", who='Aileen Wuornos, no contest plea, March 31, 1992 (Wuornos v. State, via Wikipedia)', bg='marion_court'), [
        'On March the thirty-first, 1992, she pleaded no contest to three more murders, saying she wanted to get right with God. Mallory had raped her, she told the court. But the others had not.']),
    (S('stage', title='Six death sentences', chips=['Humphreys, Burress, Spears: May 1992', 'Carskaddon: November 1992', 'Antonio: February 1993', 'Siems: never charged, no body'], bg='marion_court2', bgs=['marion_court2', 'marion_court']), [
        'She pleaded to the other killings one by one. By February 1993, she had six death sentences. She was never charged with the murder of Peter Siems, because his body was never found.']),
    (S('big', lines=['Her story', 'was about to', 'change again.'], red=1, size=108, bg='marion_court'), [
        'And on death row, Aileen Wuornos began to tell the story differently.']),
]

C5 = [
    (S('chapter', n=5, title='Death row', sub='1993 to 2002', bg='raiford'), [
        'Part five. Death row.']),
    (S('stage', title='Her accounts changed', chips=['1991: confession: self-defense, every time', '1992: Mallory raped her, the others did not', '2001: "I am a serial killer"', '2002: "A raped woman got executed"']), [
        'Over the years, Aileen Wuornos told several versions of what had happened. In 1991, self-defense. In 1992, only Mallory. And in 2001, something else again.']),
    (S('quote', text="No. I thought to myself: those men are out of control. I'm sick and tired of those men out there thinking they can control us and do whatever they damn well please.", who="Aileen Wuornos, to Dateline NBC's Michele Gillen, as quoted by Wikipedia", bg='marion_court'), [
        'In one interview, a reporter from Dateline NBC asked if she had ever told herself that she was out of control. This was her answer.']),
    (S('headline', pub='CBS News', date='20 July 2001', title='Female Serial Killer Wants Death', mark=['Serial', 'Killer', 'Wants', 'Death'], bg='fl_supct'), [
        'In July 2001, she asked to fire her lawyers and end all her appeals. She said she wanted to be executed, and be at peace with God.']),
    (S('call', who='Aileen Wuornos, on the witness stand', when='Competency hearing, Florida · July 20, 2001 (CBS News)', bg='fl_supct'), [
        'I am a serial killer. I would kill again.',
        'I wanted to clear all the lies and let the truth come out.']),
    (S('headline', pub='CNN', date='9 October 2002', title="CNN.com - Wuornos' last words: 'I'll be back' - Oct. 9, 2002", mark=['last', 'words'], bg='raiford'), [
        "In a letter to the Florida Supreme Court, she wrote, I killed those men, robbed them as cold as ice. And I'd do it again, too. I have hate crawling through my system."]),
    (S('stage', title='Was she fit to decide?', chips=['Her lawyers: she was not competent', 'A judge and three psychiatrists: she was', 'In prison, she said guards poisoned her food', 'She spoke of "sonic pressure" in her head']), [
        'Her lawyers said she was not well enough to make such a choice. A judge, and a panel of psychiatrists, decided that she was.',
        'In her last year, she wrote that guards put dirt and spit in her food, and that sound waves crushed her head.']),
    (S('quote', text='A raped woman got executed, and was used for books and movies...', who='Aileen Wuornos, in her last filmed interview with Nick Broomfield, October 8, 2002', bg='raiford'), [
        'On the eve of her execution, she told a film maker that the system had railroaded her. A raped woman got executed, she said, and was used for books and movies.']),
    (S('photo', img='starke', tag='Starke, Florida today', cap=['Florida State Prison, Starke · October 9, 2002']), [
        'On the morning of October the ninth, 2002, she was taken to the execution chamber at Florida State Prison in Starke. She had turned down a last meal, and asked only for a cup of coffee.']),
    (S('source', id='cnn_2002_exec_live', pub='CNN  ·  9 October 2002'), [
        'She was executed by lethal injection. She was pronounced dead at nine forty-seven in the morning. She was forty-six years old.']),
    (S('stage', title='After her death', chips=['Cremated', 'Ashes scattered in Michigan', 'A song played at her funeral']), [
        'After her death, she was cremated. Her childhood friend, Dawn Botkins, scattered her ashes beneath a tree in her home state of Michigan.',
        "At Aileen's request, a song she had listened to again and again on death row, Carnival, by Natalie Merchant, was played at her funeral."]),
    (S('stage', title='Her story on screen', chips=['Nick Broomfield: two documentaries', 'Monster, 2003', 'Charlize Theron: Best Actress']), [
        'Her life has been told many times. The film maker Nick Broomfield made two documentaries about her, in 1992 and in 2003.',
        'And in 2003, the film Monster starred Charlize Theron as Wuornos. Theron won the Academy Award for Best Actress.']),
    (S('stage', title='What the experts say', chips=['Psychopathy Checklist: 32 out of 40', 'A traumatic childhood', 'Both are in the record']), [
        'Experts still disagree about her. One assessment scored her thirty-two out of forty on the Psychopathy Checklist, above the cut-off of thirty.',
        'Other specialists point to her childhood, to the mother who left, and to the abuse she described, as the roots of her violence. These things are not opposites. The record holds all of them.']),
    (S('quote', text='I\'d just like to say I\'m sailing with the Rock and I\'ll be back like "Independence Day" with Jesus, June 6, like the movie, big mother ship and all. I\'ll be back.', who='Aileen Wuornos, last statement, October 9, 2002 (CNN)', bg='raiford'), [
        "Her last words were strange, a mix of religion and a science fiction film. I'll be back, she said."]),
    (S('stage', title='What changed', chips=['Detectives may not sell their stories', "The courts argued about an unwell prisoner's choice", 'Women who kill strangers: a new question for experts', 'She was the second woman executed in Florida']), [
        'She was the second woman executed in Florida, and the tenth in the United States since the death penalty returned in 1976.',
        'The case left questions that have not gone away. About police officers who sold their stories while the case was open. About a prisoner who was not well, and chose to die. And about a woman who said she was a victim, and killed seven men.']),
    (S('photo', img='highway_night', tag='Florida highway at night', cap=['Seven men never reached home']), [
        'Whatever you believe about her, seven men never reached home. Richard Mallory. David Spears. Charles Carskaddon. Peter Siems.',
        'Troy Burress. Charles Humphreys. And Walter Antonio. Their families went on living with their loss.']),
    (S('big', lines=['Predator,', 'survivor,', 'or both?'], red=3, size=118, bg='highway_night'), [
        'She was a woman who was hurt very badly as a child, and a woman who took the lives of seven men. Both things are in the record.',
        'Which do you think is the truth? Tell us in the comments, and follow for the next case.']),
]

CHAPTERS = [C1, C2, C3, C4, C5]
