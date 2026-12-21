"""Case 016: The Chicago Tylenol murders (1982). Each scene is (animation, narration lines). Edit style 2 (2.5D).
Facts: archival_record.md (Wikipedia, revision 1390745937); the Chicago History Museum; Chicago Tribune (2022 series); CBS Chicago; UPI (1982); Patch (2016, 2026);
Ada County Sheriff's Office release and Boise State Public Radio (Sept 2026); Hollywood Reporter (2026); FDA history pages; U.S. v. Lewis (Justia).
Written to the 2026-12-16 hook rules and the 2026-12-17 edit style 2.
No gore: the deaths are said in plain words, never described. The seven victims are named, and each one is shown as a person.
Told carefully: James Lewis was convicted only of extortion, never of the murders. Roger Arnold was never charged for them. The man in the 2026 Idaho story is NOT named as a suspect
by the police who found him; they say they cannot place him in Chicago at the time. The film says "possible connection", never "solved".
Left out because the sources disagree or are weak: how many days old Mary Reiner's baby was (5 or 6), the 12,000 tips figure, details of a 1978 case against Lewis that was dismissed."""

def S(k, **kw):
    return {"k": k, **kw}

E, M = "extra/", "../media/"
IMAGES = {
    "arnold": M + "01_Roger_Arnold_leaves_Chicago_court_Tylenol_investigation_1982.jpg", "surveillance": M + "02_TylenolKillerSuspect.png",
    "bottle": M + "03_Tylenol_bottle_closeup_loose_crop.jpg", "pills": M + "04_Ficheiro_Tylenol_rapid_release_pills.jpg",
    **{n: E + n + ".jpg" for n in ["arlington_hts", "boise_idaho", "cambridge_ma", "chicago_skyline", "cook_county_me", "elk_grove", "elk_grove_aerial", "elmhurst_il",
                                   "jj_headquarters", "old_town_chi", "pharmacy_aisle", "tylenol_bottle",
                                   "north_ave_l", "ohare_aerial", "busse_rd", "arlington_station", "elk_grove_park", "boise2"]},
}
OUT = "Chicago_Tylenol_full_documentary.mp4"
FOCUS = {"arnold": 0.3, "surveillance": 0.3}
STYLE = 2
TITLE = "The Chicago Tylenol Murders"
NOBG = ["arnold", "surveillance"]
MAPS = {}
FALLBACK = {"elk_grove": "elk_grove_aerial", "elk_grove_aerial": "chicago_skyline", "arlington_hts": "elk_grove_aerial", "elmhurst_il": "elk_grove_aerial",
            "old_town_chi": "chicago_skyline", "pharmacy_aisle": "chicago_skyline", "cook_county_me": "chicago_skyline", "jj_headquarters": "chicago_skyline",
            "boise_idaho": "chicago_skyline", "cambridge_ma": "chicago_skyline", "bottle": "tylenol_bottle", "tylenol_bottle": "pharmacy_aisle", "pills": "pharmacy_aisle",
            "arnold": "chicago_skyline", "surveillance": "old_town_chi"}
MONTAGE = ["tylenol_bottle", "pharmacy_aisle", "surveillance", "chicago_skyline", "bottle", "arnold", "old_town_chi", "boise_idaho", "pills"]
CREDIT_TAIL = ("Case pictures via Wikimedia Commons: the Roger Arnold photograph (public domain); the Walgreens surveillance photograph (CC0); "
               "Tylenol bottle and pills photographs (CC BY-SA 2.0); other place photos see sources.md.\n")

KEYS = """Tylenol Chicago Kellerman Janus Reiner McFarland Prince Jensen Donoghue Schaffer Pishos Johnson Burke Lewis Arnold Sinclair Stanisha Kaczynski Betkouski Dietz Cooper
Boise Toomey Elk Arlington Winfield Elmhurst Walgreens Jewel Osco Dominick's Cambridge Greene Douglas Nickell Excedrin""".split()

C1 = [
    (S('night', date='SEPTEMBER 29, 1982, EARLY MORNING', place='Elk Grove Village, Illinois', cap=['Mary Kellerman, 12', 'A sore throat'], bg='elk_grove', tag='Elk Grove Village today'), [
        'September the twenty-ninth, 1982. Elk Grove Village, near Chicago. A twelve year old girl named Mary Kellerman wakes up with a sore throat and a runny nose. Her parents keep her home from school. And they give her a single capsule of Extra-Strength Tylenol.']),
    (S('big', lines=['A medicine', 'you could trust.'], red=1, size=118, bg='pharmacy_aisle'), [
        'In 1982, Tylenol was the best-selling pain reliever in America. It sat on every pharmacy shelf. Nobody thought twice about it. Nobody thought that a medicine from a shop could be a weapon.']),
    (S('counter', items=[[7, 'people died in Chicago'], [31, 'bottles recalled', {'suf': 'M'}], [0, 'people convicted of the murders']], title='The Chicago Tylenol murders · 1982', bg='pharmacy_aisle', bgs=['pharmacy_aisle', 'tylenol_bottle']), [
        'Seven people died. Thirty-one million bottles were pulled from shelves across America. And in all the years since, nobody has ever been convicted of the murders.']),
    (S('big', lines=['A letter.', 'A suspect.', 'A grave.'], red=3, size=116, bg='bottle', bgs=['bottle', 'pills']), [
        'By the end of this video, you will see three things. A letter demanding one million dollars. A trap set at a child\'s grave. And a man who died in a church in Idaho, that same year, whose name was only found in 2026.']),
    (S('stage', title='The question', chips=['Who put poison into the capsules?', 'Why has nobody been convicted?', 'And what is the new lead from Idaho?'], bg='tylenol_bottle'), [
        'And you will see the question that has never been answered. Who did this? And can a new lead, found forty-four years later, finally answer it?']),
    (S('chapter', n='CASE FILE 016', title='The Chicago Tylenol Murders', sub='Illinois · September 1982', bg='chicago_skyline'), [
        'This is the case of the Chicago Tylenol murders.']),
    (S('chapter', n=1, title='One morning, seven people', sub='September 28 to October 1, 1982', bg='arlington_hts'), [
        'Part one. One morning, seven people.']),
    (S('stage', title='Mary Kellerman, 12', chips=['Elk Grove Village', 'One capsule, from a bottle bought the day before', 'Taken to hospital, where she died'], bg='elk_grove_park', bgs=['elk_grove_park', 'elk_grove']), [
        'Mary collapsed in the bathroom at home, within minutes. She was rushed to hospital. The doctors thought of a stroke. She died. She was twelve years old.']),
    (S('night', date='SEPTEMBER 29, 1982', place='Arlington Heights, Illinois', cap=['Adam Janus, 27', 'A postal worker'], bg='arlington_hts', tag='Arlington Heights today'), [
        'That same morning, in Arlington Heights, a postal worker named Adam Janus, twenty-seven, came home with chest pain. He took two Extra-Strength Tylenol capsules. And he collapsed. At the hospital, the doctors thought it was a heart attack.']),
    (S('stage', title='A family in mourning', chips=['Stanley Janus, 25', 'Theresa "Terri" Janus, 19, married five months', 'Both took pills from the same bottle'], bg='arlington_station', bgs=['arlington_station', 'arlington_hts']), [
        'That afternoon, Adam\'s brother Stanley, twenty-five, and Stanley\'s wife Terri, nineteen, came to his house to mourn him. They both had headaches from the stress. They took Tylenol from the same bottle, on the kitchen counter. Stanley died that day. Terri, who had been married for only five months, died two days later.']),
    (S('stage', title='Mary Reiner, 27', chips=['Winfield, Illinois', 'A new mother, just days after her baby was born', 'Died September 30'], bg='tylenol_bottle'), [
        'In Winfield, Mary Reiner, twenty-seven, had just had a baby boy, a few days before. She took Tylenol at home, and collapsed. She died the next day.']),
    (S('stage', title='Mary McFarland, 31', chips=['Elmhurst, Illinois', 'A mother of two, working at the phone company', 'Took Tylenol at her desk'], bg='elmhurst_il'), [
        'Mary McFarland, thirty-one, a mother of two, worked at a telephone company office. She felt a headache, took Tylenol, and collapsed at her desk.']),
    (S('night', date='SEPTEMBER 29, 1982, EVENING', place='Old Town, Chicago', cap=['Paula Prince, 35', 'A flight attendant'], tag='Old Town, Chicago today', bg='north_ave_l', bgs=['north_ave_l', 'ohare_aerial']), [
        'And in Chicago, Paula Prince, thirty-five, a flight attendant, stopped at a Walgreens pharmacy on her way home, and bought Extra-Strength Tylenol. Her friend found her two days later.']),
    (S('photo', img='surveillance', tag='Real photo · Chicago Police · CC0', cap=['Paula Prince buying Tylenol at the Walgreens']), [
        'The store had a security camera, and this photograph was released by the Chicago police. It shows her at the moment she bought the bottle.']),
    (S('big', lines=['Seven people.', 'Five bottles.'], red=1, size=120, bg='pharmacy_aisle', bgs=['pharmacy_aisle', 'tylenol_bottle']), [
        'Seven people. Five bottles. And nobody yet knew that they were connected.']),
]

C2 = [
    (S('chapter', n=2, title='The smell of almonds', sub='September 29 to 30, 1982', bg='arlington_hts'), [
        'Part two. The smell of almonds.']),
    (S('stage', title='A nurse notices', chips=['Helen Jensen, the town\'s only public health nurse', 'She finds the bottle and a receipt', 'Six capsules were missing'], bg='arlington_station'), [
        'It was a nurse who saw the pattern. Helen Jensen, the only public health official in Arlington Heights, went to the Janus home, and found a Tylenol bottle with a receipt showing it had been bought that same day. Six capsules were missing. She gave the bottle to an investigator, and told him what she suspected.']),
    (S('stage', title='A county medical examiner', chips=['Investigator Nick Pishos smells the bottle', 'Dr. Edmund Donoghue suspects cyanide', 'Toxicologist Michael Schaffer tests the capsules'], bg='cook_county_me'), [
        'The investigator called Dr. Edmund Donoghue, a deputy medical examiner at Cook County. Donoghue suspected cyanide, and asked him to smell the bottle. The investigator noticed an almond-like smell. And the county toxicologist, Michael Schaffer, tested the capsules.']),
    (S('counter', items=[[4, 'of the 44 capsules left had cyanide'], [3, 'times the fatal dose'], [1, 'bottle, bought the same day']], title='The Janus bottle', bg='tylenol_bottle'), [
        'Four of the forty-four capsules left in that bottle were filled with cyanide, almost three times the fatal amount.']),
    (S('big', lines=['Not a bad batch.', 'A poisoner.'], red=1, size=108, bg='pharmacy_aisle'), [
        'This was not a manufacturing accident. Someone had done it on purpose.']),
    (S('stage', title='Same lot, then not', chips=['Janus and Kellerman bottles: lot MC2880', 'Others came from other lots', 'Made in Pennsylvania and in Texas'], bg='bottle', bgs=['bottle', 'pills']), [
        'At first, the Janus bottle and Mary Kellerman\'s bottle were from the same lot, MC2880. Johnson and Johnson recalled that lot. But then the bottles of other victims turned out to be from other lots. And the tainted capsules had been made at two different factories, one in Pennsylvania and one in Texas.']),
    (S('big', lines=['Poisoned', 'after leaving', 'the factory.'], red=2, size=108, bg='elk_grove_aerial'), [
        'That could only mean one thing. The poison had been put in the capsules after they left the factories, in shops, somewhere in the Chicago area. By someone who walked in, and walked out again.']),
    (S('stage', title='Where the bottles came from', chips=['Jewel Foods in Arlington Heights and in Elk Grove Village', 'Osco Drug in Schaumburg · Walgreens and Dominick\'s in Chicago', 'Frank\'s Finer Foods in Winfield'], bg='pharmacy_aisle'), [
        'Investigators traced the bottles to different stores. Two Jewel supermarkets. An Osco drugstore. A Walgreens. A Dominick\'s. A Frank\'s Finer Foods. All across the Chicago area.']),
    (S('stage', title='The theory', chips=['Take bottles off the shelf', 'Fill some capsules with potassium cyanide', 'Put them back, to be bought by strangers'], bg='pills', bgs=['pills', 'bottle']), [
        'The police theory was simple, and frightening. Someone had taken bottles from shelves, opened some capsules, filled them with potassium cyanide, and put the bottles back, for strangers to buy.']),
    (S('stage', title='The eighth bottle', chips=['More poisoned bottles were found by testing', 'One woman bought one on September 29', 'She opened a capsule, but did not take it'], bg='tylenol_bottle'), [
        'Testing found more poisoned bottles. One woman in Wheaton, Linda Morgan, had bought one on September the twenty-ninth, the very day the first victims died. She opened a capsule to look at it, and she did not take it. She said she was very lucky.']),
]

C3 = [
    (S('chapter', n=3, title='The recall', sub='October 1982', bg='jj_headquarters'), [
        'Part three. The recall.']),
    (S('stage', title='Warning the public', chips=['Authorities held a press conference', 'People were told not to take Tylenol', 'Hospitals and distributors were warned'], bg='chicago_skyline'), [
        'Authorities held a press conference, and told people not to take Tylenol. Johnson and Johnson warned hospitals and distributors, and stopped production and advertising.']),
    (S('photo', img='jj_headquarters', tag='Johnson & Johnson headquarters · CC BY-SA 4.0', cap=['Johnson & Johnson, New Brunswick, New Jersey']), [
        'Then more incidents followed. Strychnine was reported in Tylenol bottles in California. On October the fifth, Johnson and Johnson recalled every Tylenol product across the country.']),
    (S('counter', items=[[31, 'million bottles in circulation'], [100, 'million dollars of value, or more'], [35, 'percent market share at first']], title='The Tylenol recall · October 5, 1982', bg='pharmacy_aisle'), [
        'About thirty-one million bottles. More than a hundred million dollars. One of the largest pharmaceutical recalls ever. The company also offered to exchange every capsule that people had bought for solid tablets.']),
    (S('stage', title='A country on edge', chips=['Customs officers abroad asked travelers about Tylenol', 'Some towns discouraged trick-or-treating', 'Halloween candy sales fell by more than 20%'], bg='ohare_aerial', bgs=['ohare_aerial', 'busse_rd']), [
        'The fear spread everywhere. Airports outside the United States asked visitors if they were carrying Tylenol. Some communities discouraged children from trick-or-treating that Halloween. American grocery stores said candy sales were down by more than twenty percent.']),
    (S('stage', title='What the company did', chips=['It put safety before sales', 'It worked with the police, the FBI and the FDA', 'It was honest with the public'], bg='jj_headquarters'), [
        'Johnson and Johnson was praised for how it behaved. It told the public the truth. It worked with the Chicago police, the FBI and the FDA. A newspaper said it had shown how a major business ought to handle a disaster. Its market share fell from thirty-five percent to eight percent. But it came back in less than a year.']),
    (S('stage', title='A trap at a grave', chips=['Early 1983: FBI analyst John Douglas', 'Mary Kellerman\'s address and grave were published', 'With her family\'s consent'], bg='elk_grove_park'), [
        'Meanwhile, the FBI tried a clever trap. In early 1983, an FBI analyst, John Douglas, suggested that a killer might visit the home, or the grave, of the youngest victim. With the Kellerman family\'s consent, the Chicago Tribune columnist Bob Greene printed the address and the grave location.']),
    (S('big', lines=['24 hours a day.', 'For months.', 'Nobody came.'], red=2, size=108, bg='elk_grove'), [
        'Both places were watched by video cameras, day and night, for several months. The killer never came.']),
    (S('photo', img='surveillance', tag='Real photo · Chicago Police · CC0', cap=['A bearded man stands behind Paula Prince']), [
        'There was one other clue. In the Walgreens photograph, a bearded man stands a few feet behind Paula Prince. Police suggested that he might be the killer. But he has never been identified.']),
]

C4 = [
    (S('chapter', n=4, title='The letter and the suspects', sub='October 1982 to 2023', bg='cambridge_ma'), [
        'Part four. The letter and the suspects.']),
    (S('stage', title='October 1982', chips=['A letter reaches Johnson & Johnson', 'It claims the killings', 'It demands $1 million to stop them'], bg='jj_headquarters'), [
        'In October 1982, a letter reached Johnson and Johnson. It claimed responsibility for the deaths, and demanded one million dollars to stop them.']),
    (S('stage', title='James William Lewis', chips=['Also known as Robert Richardson', 'Traced through a bank account', 'Arrested in New York, December 1982'], bg='north_ave_l'), [
        'The FBI traced the letter, through a bank account, to a man named James William Lewis, who also used the name Robert Richardson. He was arrested in New York in December 1982.']),
    (S('stage', title='What he said', chips=['He admitted writing the letter', 'He said the claim was false', 'He denied the poisonings']), [
        'Lewis admitted that he had written the letter. But he said that the claim in it was false. His lawyers said he only wanted to turn the authorities toward his wife\'s former employer. He always denied poisoning anyone.']),
    (S('stage', title='The verdict', chips=['Convicted of extortion', 'Sentenced to 10 years', 'Never charged with the murders']), [
        'He was convicted of extortion, and sentenced to ten years. He was never charged with the murders, because there was not enough evidence.']),
    (S('source', id='justia_us_v_lewis', pub='U.S. COURT OF APPEALS  ·  UNITED STATES v. LEWIS'), [
        'But the story did not end there. In 2007, authorities found that the letter was postmarked on October the first, 1982. If Lewis had been telling the truth, when he said he worked on it for three days, that would mean he began writing it before the news of the poisonings. When he was confronted with this, he changed his timeline.']),
    (S('stage', title='2009 to 2010', chips=['Federal agents search his home in Cambridge', 'He gives DNA and fingerprints', 'No match to DNA from the bottles']), [
        'In 2009, federal agents searched his home in Cambridge, Massachusetts. In 2010, he and his wife gave DNA and fingerprints. Lewis said, if the FBI plays it fair, I have nothing to worry about. His DNA did not match anything recovered from the bottles.']),
    (S('source', id='abc7_2023_lewis', pub='ABC7 CHICAGO  ·  JULY 2023'), [
        'James Lewis died on July the ninth, 2023, at the age of seventy-six. He never admitted to the poisonings. And the Department of Justice, in court documents released in 2009, was said to have concluded that he was responsible. But it did not have enough evidence to charge him.']),
    (S('photo', img='arnold', name=None, tag='Real photo · public domain', cap=['Roger Arnold leaving court, 1982']), [
        'There was a second man. Roger Arnold, a dock worker at a Jewel store. A bar owner told police that Arnold had talked about killing people with a white powder, and that he had become erratic after his marriage ended. Police found a book on poisons in his home. He told them he had once possessed potassium cyanide.']),
    (S('stage', title='Never charged', chips=['Held by police several times', 'Never charged for the poisonings', 'In 1983 he killed an innocent man']), [
        'Arnold was held by police several times, but was never charged. In the summer of 1983, he shot and killed a man named John Stanisha, an innocent father of three, whom he mistook for the person who had reported him. Arnold went to prison for it. He died in 2008. In 2010, his body was exhumed for DNA testing, and it did not match.']),
    (S('stage', title='And a third name', chips=['May 2011: the FBI asked for a DNA sample', 'Ted Kaczynski, the Unabomber', 'He denied ever possessing cyanide']), [
        'In 2011, the FBI even asked the Unabomber, Ted Kaczynski, for a DNA sample, because his parents had a home near Chicago in 1982. He denied ever having potassium cyanide. No link to the case has ever been shown.']),
    (S('big', lines=['Three names.', 'No proof.'], red=1, size=122, bg='north_ave_l'), [
        'Three names. And not one of them has ever been proven.']),
]

C5 = [
    (S('chapter', n=5, title='The man in the church', sub='December 1982 to 2026', bg='boise_idaho'), [
        'Part five. The man in the church.']),
    (S('night', date='DECEMBER 4, 1982', place='Sacred Heart Catholic Church, Boise, Idaho', cap=['An unknown man', 'A typed note, signed "Wm. L. Toomey"'], bg='boise_idaho', tag='Boise, Idaho today'), [
        'December the fourth, 1982. Boise, Idaho. A man sits in the Sacred Heart Catholic Church before a confession service. He is found dead. He carries no identification. Only about nineteen hundred dollars, and a typed note, signed Wm. L. Toomey. The note asks that the money be used for his funeral and cremation, and the rest given to the church.']),
    (S('stage', title='The Unknown Wanderer', chips=['Cause of death: cyanide poisoning', 'Sketches sent to newspapers across the country', 'Featured on Unsolved Mysteries in 1990'], bg='boise2'), [
        'He died of cyanide poisoning. For nearly forty years, he was known only as the Unknown Wanderer. Sketches were sent to newspapers across the country. He appeared on a television show in 1990. Thousands of tips came in. Nobody knew who he was.']),
    (S('stage', title='A key from 30 keys', chips=['2019: Detective Tim Cooper reopens the case', 'One key was engraved with a street name', 'It led to Jacksonville, Florida'], bg='boise_idaho', bgs=['boise_idaho', 'boise2']), [
        'In 2019, a cold case detective in Ada County, Tim Cooper, reopened the case. Among thirty keys found on the man, one was engraved with a street name, in Jacksonville, Florida. That led to a man who disappeared in 1982, and was later declared dead.']),
    (S('source', id='bspr_2026_betkouski', pub='BOISE STATE PUBLIC RADIO  ·  24 SEPTEMBER 2026'), [
        'His brother gave DNA. And in September 2026, the sheriff\'s office announced his name. Dr. Mathew Betkouski, a chemist.']),
    (S('stage', title='Why police looked at the Tylenol case', chips=['He had worked in two drugstores as a student', 'Colleagues said he spoke of a "perfect crime" with cyanide', 'Maps and photos of Chicago, from December 1981']), [
        'Why did this have anything to do with Tylenol? Detectives said that Betkouski had worked in drugstores as a student. That colleagues remembered him talking about a perfect crime, and about cyanide as a way to kill without detection. That they found maps of Chicago among his things, and photos of him in Chicago, believed to be from December 1981, nine months before the killings. A colleague also recalled a comment, years before, about how poison could be put into over-the-counter capsules.']),
    (S('big', lines=['"A possible', 'connection."'], red=1, size=122, bg='boise_idaho'), [
        'But the officials were very careful, and so are we. They did not name him as a suspect. They said they cannot put him in a Chicago pharmacy in 1982. They said the cyanide he used cannot be traced to Chicago pharmacies. And they shared everything with Chicago police.']),
    (S('stage', title='What experts said', chips=['Dr. Park Dietz, forensic psychiatrist, backs the lead', 'Arlington Heights police: still an active investigation', 'FBI Chicago: past claimed links remain unsubstantiated']), [
        'The forensic psychiatrist Dr. Park Dietz, who had advised the FBI in 1982, presented the findings to groups of experts. He said they overwhelmingly regarded Betkouski as a viable suspect, and a few were convinced. The Arlington Heights police, who lead the case, said it remains an active investigation. And the FBI in Chicago said that repeated claims of links to the case over forty-four years have remained unsubstantiated.']),
    (S('stage', title='What the killer changed', chips=['Tamper-evident seals on medicines', 'Powder capsules replaced by solid caplets', 'Tampering became a federal crime in 1983'], bg='bottle', bgs=['bottle', 'pills']), [
        'Whoever he was, the person who did this changed the world of medicine. Medicines now have seals, and caplets, instead of powder capsules that were easy to open and refill. And in 1983, tampering with consumer products became a federal crime.']),
    (S('stage', title='The copycats', chips=['Hundreds of copycat attacks followed', '1986: Diane Elsroth, 23, died in New York', '1986: a Washington wife was convicted of murder'], bg='pharmacy_aisle'), [
        'And the copycats came. Hundreds of them, in the months after. In 1986, a young woman, Diane Elsroth, died in New York from poisoned Tylenol. That same year, in Washington state, a woman named Stella Nickell was convicted for poisoning Excedrin capsules, which killed two people. She received ninety years.']),
    (S('stage', title='The families', chips=['Seven families lost someone in 1982', 'In 1991, Johnson & Johnson settled', 'The police files are still open'], bg='arlington_station'), [
        'Seven families lost someone in 1982. In 1991, Johnson and Johnson settled the lawsuits from the families. The police have never closed the case.']),
    (S('big', lines=['Seven people.', 'One killer.', 'Still unnamed.'], red=3, size=108, bg='chicago_skyline'), [
        'Mary Kellerman. Adam Janus. Stanley Janus. Theresa Janus. Mary Reiner. Mary McFarland. Paula Prince. Seven people, who only wanted to treat a headache. Do you think the man in the church was the killer? Tell us in the comments, and follow for the next case.']),
]

CHAPTERS = [C1, C2, C3, C4, C5]
