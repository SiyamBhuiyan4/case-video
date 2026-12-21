"""Case 010: Edmund Kemper, the Co-ed Killer. Each scene is (animation, narration lines). Edit style 2 (2.5D).
Facts: archival_record.md (Wikipedia, revision 1390361277); Biography.com; SF Weekly "Yesterday's Crimes" (archived); New York Post (10 Feb 2016);
Los Angeles Times (4 Jun 1985, 29 Jan 1987); KSBW (parole, July 2024); The Independent (July 2024); Ressler and Shachtman, "Whoever Fights Monsters" (via Murderpedia, for the FBI interviews).
Hook rules: shocking moment first, a promise, a cliffhanger at the end of every chapter, one question for the viewer.
No gore: the killings are said in plain words and never described. What was done to the bodies is not described at all.
Left out because the sources do not support it (the older case_study.md has them, no source we could open does): a detective named "Al Brouillette",
the claim that a victim's head was in the car trunk during the 1972 psychiatric visit, and "Allison Liu, 24" (Wikipedia says 20).
Dates that differ between sources and are not stated as exact: the call from Pueblo (April 23 or 24, 1973), the sentence ("eight concurrent life terms" or "seven years to life on each count, served together").
Disputed and said as disputed: the "I could screw your head off" story told by Robert Ressler (Kemper himself denies the tale)."""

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
    "kmug73": M + "01_Kempermugshot.jpg", "koo": M + "02_Aiko_Koo_1957-1972_in_1972_Anna_Heads_High_School_yearbook.png",
    "luchessa": M + "03_Anita_Luchessa_May_7_1972.jpg", "k73": M + "04_Edmund_Kemper_1973.jpg",
    "kmug64": M + "05_Edmund_Kemper_1964_Mugshot.jpg", "k2019": M + "06_Edmund_Kemper_2019_mugshot.jpg",
    "pesce": M + "07_Mary_Ann_Pesce_1953-1972_in_1971.png", "thorpeliu": M + "08_Rosalind_Thorpe_and_Alice_Helen_Liu_campus_cards.png",
    **{n: E + n + ".jpg" for n in ["berkeley", "boardwalk", "courthouse", "pueblo", "ucsc", "vacaville",
                                   "santacruz", "highway1", "atascadero", "aptos", "northfork",
                                   "helena", "motorcycle", "galaxie", "prison_corridor", "redwoods", "cabrillo", "nevada_hwy", "utah_hwy",
                                   "colorado_hwy", "microphone", "downtown_sc"]},
}
OUT = "Edmund_Kemper_full_documentary.mp4"
FOCUS = {"kmug73": 0.2, "k73": 0.2, "koo": 0.25, "pesce": 0.25, "k2019": 0.25}   # tall / portrait photos: keep the face in frame
STYLE = 2          # 2026-12-17 edit style (000_MUST_READ, Step 7)
TITLE = "Big Ed"
MAPS = {}
# used when a location photo is missing (every chain ends at a case photo)
FALLBACK = {"berkeley": "kmug73", "boardwalk": "berkeley", "courthouse": "boardwalk", "pueblo": "berkeley",
            "ucsc": "berkeley", "vacaville": "k2019", "santacruz": "boardwalk", "highway1": "berkeley", "atascadero": "vacaville",
            "aptos": "santacruz", "northfork": "highway1"}
MONTAGE = ["kmug73", "pueblo", "ucsc", "pesce", "koo", "k73", "thorpeliu", "berkeley", "vacaville"]
CREDIT_TAIL = ("Case pictures via Wikimedia Commons, public domain: Kemper police and prison photos (Santa Cruz County Sheriff 1973, California Department of Corrections 1973 and 2019, 1964 arrest photo), "
               "Aiko Koo (school yearbook, 1972), Anita Luchessa (US newspapers, May 1972), Mary Ann Pesce (1971), Rosalind Thorpe and Alice Liu (campus cards). See sources.md.\n")

KEYS = """Kemper Edmund Santa Cruz Aptos Atascadero Big Ed Jury Room Clarnell Strandberg Hallett Pesce Luchessa Koo Schall Thorpe Liu
Mullin Berkeley Alameda Pueblo Vacaville Ressler Douglas FBI sticker hitchhiker Galaxie psychiatrist IQ torture sane parole
Maude grandparents North Fork Brauer Fort Cabrillo UCSC""".split()

C1 = [
    (S('night', date='APRIL 1973', place='A phone booth in Pueblo, Colorado', cap=['More than a thousand miles from home'], bg='pueblo', bgs=['pueblo', 'colorado_hwy'], tag='Pueblo today'), [
        'April, 1973. A phone booth in Pueblo, Colorado, more than a thousand miles from the California coast.',
        'A man six feet nine inches tall dials the Santa Cruz police department. And he says he has killed his mother and her best friend.']),
    (S('source', id='bio_biged', pub='BIOGRAPHY.COM'), [
        'He says something else, too. He says he is the man police have been hunting for a year. The Co-ed Killer.',
        'And at first, they do not believe him. Because the caller is a friend. Big Ed.']),
    (S('big', lines=['The police', 'knew him as', 'Big Ed.'], red=1, size=112, bg='downtown_sc', bgs=['downtown_sc', 'santacruz']), [
        'Big Ed drank at the Jury Room, a bar in Santa Cruz where off-duty detectives went. They liked him.',
        'Think about that for a moment. The men hunting the Co-ed Killer were drinking at the same bar as the Co-ed Killer.']),
    (S('photo', img='kmug73', name='Edmund Kemper', tag='Real photo · Santa Cruz County Sheriff, April 1973', side=['Edmund Kemper', '24 years old', '6 feet 9 inches', 'IQ 145']), [
        'His name was Edmund Kemper. He was twenty-four years old, and he was brilliant. His IQ was tested at one hundred and forty-five.',
        'And nine years earlier, he had already killed twice.']),
    (S('counter', items=[[10, 'people he killed'], [6, 'young women and girls'], [2, 'were his grandparents']], title='Edmund Kemper · 1964 to 1973', bg='highway1', bgs=['highway1', 'redwoods', 'santacruz']), [
        'In all, he killed ten people. Six of them were young women and girls, many of them hitchhiking near Santa Cruz. Two were his own grandparents.',
        'We will not describe what he did to them. This is a story about the people who missed him, and the people who might have stopped him.']),
    (S('big', lines=['A doctor said:', 'no danger', 'to anyone.'], red=2, size=112), [
        'By the end of this video, you will see three things. The report in which two psychiatrists called him a very well adjusted young man. A university parking sticker that opened every gate for him. And what happened when FBI agents sat down with him in prison.']),
    (S('stage', title='Why nobody stopped him', chips=['He had killed before, age 15', 'His record was wiped clean', 'The police were his friends', 'His mother worked at the university']), [
        'And you will see why it took the killer himself, on a telephone, to end it.']),
    (S('chapter', n='CASE FILE 010', title='Big Ed', sub='Santa Cruz · 1972 to 1973', bg='boardwalk'), [
        'This is the case of Edmund Kemper.']),
    (S('chapter', n=1, title='A very tall boy', sub='1948 to 1964', bg='northfork'), [
        'Part one. A very tall boy.']),
    (S('stage', title='Burbank, California', chips=['Born December 18, 1948', 'The only son', 'A head taller than the other kids at age 4']), [
        'Edmund Emil Kemper the Third was born in Burbank, California, on December the eighteenth, 1948. He was the middle of three children, and the only son.',
        'He was enormous from the start. By the age of four, he was a head taller than other children his age.']),
    (S('photo', img='helena', tag='Helena, Montana today', cap=['From California to Helena, Montana']), [
        'His parents fought, and divorced when he was a boy. His mother, Clarnell, took the children to Helena, Montana.',
        'Kemper later said she was a hard, angry woman, who belittled and humiliated him. She made him sleep in a locked basement, because she feared he might hurt his sisters.']),
    (S('stage', title='Warning signs', chips=['Cruel to animals', 'Strange games with his sisters', 'A boy who hid it well']), [
        'He was cruel to animals. He played dark games with his sisters, and lied to his family about what he did.',
        'Nobody did anything about it.']),
    (S('photo', img='northfork', tag='Sierra National Forest today', cap=['The Sierra Nevada, near North Fork']), [
        "At fourteen, he ran away to his father, but his father had a new family. So Kemper was sent to live with his father's parents, on a lonely ranch in the Sierra Nevada foothills, near the town of North Fork.",
        'He hated it. He later said his grandmother controlled him, and called his grandfather senile.']),
    (S('big', lines=['August 27, 1964.'], red=1, size=118, bg='northfork'), [
        'It was August the twenty-seventh, 1964. Edmund Kemper was fifteen years old. His grandmother, Maude, was in the kitchen. And he had a rifle.',
        'What happened next is the reason a boy this dangerous was ever allowed to walk free.']),
]

C2 = [
    (S('chapter', n=2, title="The doctors' verdict", sub='1964 to 1971', bg='atascadero'), [
        "Part two. The doctors' verdict."]),
    (S('photo', img='kmug64', name='Edmund Kemper', tag='Real photo · Police, 1964', side=['Edmund Kemper', '15 years old', 'Arrested August 27, 1964']), [
        'After an argument, Kemper shot his grandmother, Maude Kemper. When his grandfather came home, he shot him too, in the driveway.',
        'Then he telephoned his mother, who told him to call the police. He did, and waited for them to arrive.']),
    (S('quote', text='To see what it felt like.', who="Kemper's reason for shooting his grandmother, as reported by Biography.com (other reports word it a little differently)", bg='northfork'), [
        'Asked why he had killed his grandmother, the fifteen year old gave a short answer. To see what it felt like.']),
    (S('stage', title="A court's diagnosis", chips=['Paranoid schizophrenia', 'Sent to Atascadero State Hospital', 'A maximum-security hospital for the criminally insane']), [
        'Court psychiatrists decided that he was a paranoid schizophrenic. He was not sent to prison. He was sent to Atascadero State Hospital, a maximum-security hospital for the mentally ill.',
        'Other doctors there disagreed with that diagnosis. They saw no hallucinations, and no delusions.']),
    (S('photo', img='atascadero', tag='Atascadero City Hall today · file photo of the town', cap=['Atascadero, San Luis Obispo County']), [
        'What they did see was an unusually clever young man. His IQ was first measured at one hundred and thirty-six, and later at one hundred and forty-five.',
        'He became a model patient. He was even trained to give psychological tests to other patients.']),
    (S('big', lines=['He learned how', 'the tests work.'], red=1, size=112, bg='atascadero'), [
        'That was the problem. Years later, Kemper said that knowing how those tests worked helped him manipulate his own doctors. Polite, helpful and bright, he made them believe he had changed.',
        'Think about what that means. The system was asking one question. Is this man ill? And he had learned exactly how to look well.']),
    (S('photo', img='aptos', tag='Santa Cruz area today', cap=['Aptos, near Santa Cruz']), [
        'On December the eighteenth, 1969, his twenty-first birthday, he was released on parole. Against the advice of doctors at the hospital, he was sent to live with his mother.',
        'By then, Clarnell had remarried and divorced, and taken the name Strandberg. She lived in Aptos, near Santa Cruz, and worked at the University of California there.']),
    (S('photo', img='ucsc', tag='UC Santa Cruz today', cap=['The University of California, Santa Cruz']), [
        'Kemper took classes at a community college, and wanted to be a police officer. He was turned down, because he was far too tall.',
        'But he never lost his love of the police. He drank at the Jury Room, where the cops drank, and made friends.']),
    (S('headline', pub='SF Weekly · archived', date='2022 archive', title="Yesterday's Crimes: Big Ed Kemper the Coed Butcher", mark=['Big', 'Ed'], bg='santacruz'), [
        'They gave him the nickname Big Ed. He flattered them by saying he would have joined the force himself, if only he had not been too big.']),
    (S('stage', title='1971', chips=['A job with the state highways department', 'A motorcycle crash and a $15,000 settlement', 'A used Ford Galaxie', 'Handcuffs, a knife and a gun'], bg='motorcycle', bgs=['motorcycle', 'galaxie']), [
        'In 1971 he found a job with the state highways department. After a motorcycle accident, he won a fifteen thousand dollar settlement, and used some of it to buy a Ford Galaxie.',
        'In California in those years, many young people hitchhiked. Kemper noticed. And he began to keep handcuffs, knives, blankets and plastic bags in his car.']),
    (S('counter', items=[[150, 'hitchhikers he said he picked up and let go']], title='By his own account', bg='highway1', bgs=['highway1', 'galaxie', 'redwoods']), [
        'At first, he said, he only picked up young women, talked to them, and let them go. About a hundred and fifty of them.',
        'He said that was before the urges began.']),
    (S('big', lines=['The practice', 'was over.'], red=1, size=118, bg='redwoods'), [
        'And then, one afternoon in May 1972, the practice was over.',
        'From here, this story is about the young women who got into his car.']),
]

C3 = [
    (S('chapter', n=3, title='The hitchhikers', sub='May 1972 to February 1973', bg='berkeley'), [
        'Part three. The hitchhikers.']),
    (S('night', date='MAY 7, 1972', place='Berkeley, California', cap=['Mary Ann Pesce, 18', 'Anita Luchessa, 18'], bg='berkeley', tag='Berkeley today'), [
        'May the seventh, 1972. In Berkeley, two eighteen year old students from Fresno State, Mary Ann Pesce and Anita Luchessa, were hitchhiking to visit friends at Stanford.',
        'A big, friendly man in a Ford stopped, and offered them a ride.']),
    (S('photo', img='pesce', name='Mary Ann Pesce', tag='Real photo · 1971', side=['Mary Ann Pesce', '18 years old', 'Fresno State student']), [
        'He drove them in the wrong direction without them noticing, toward a wooded area. He killed them both.',
        "In August, Mary Ann's skull was found on Loma Prieta Mountain. Searchers never found a trace of Anita."]),
    (S('photo', img='luchessa', tag='Real photo · US newspapers, May 1972', cap=['Anita Luchessa, 18']), [
        'Anita Luchessa was an eighteen year old student, too. She was never found.',
        'On the way home that day, a police officer stopped Kemper for a broken tail light. He saw nothing, and let him go.']),
    (S('night', date='SEPTEMBER 14, 1972', place='Berkeley, California', cap=['Aiko Koo, 15'], bg='berkeley', tag='Berkeley today'), [
        'September the fourteenth, 1972. Fifteen year old Aiko Koo had missed her bus to a dance class in Berkeley. She decided to hitchhike.',
        'She never arrived. Her mother called the police, and put up hundreds of flyers. Nobody answered.']),
    (S('photo', img='koo', name='Aiko Koo', tag='Real photo · Anna Head School yearbook, 1972', side=['Aiko Koo', '15 years old', 'A dance student']), [
        'Aiko Koo was a dance student. A girl in a hurry to get to class.']),
    (S('call', who="Probation psychiatrists' last report on Kemper", when='Santa Cruz County · November 1972, as quoted by Wikipedia', bg='courthouse'), [
        "If I were to see this patient without having any history available, I would think that we're dealing with a very well-adjusted young man who had initiative, intelligence and who was free of any psychiatric illnesses.",
        'I would see no psychiatric reason to consider him to be of any danger to himself or to any member of society.']),
    (S('stage', title='November 29, 1972', chips=['His juvenile records are permanently sealed', 'No more flag on his name', 'Two months after Aiko Koo']), [
        "Those were the experts' words. And on the strength of reports like that, on November the twenty-ninth, 1972, his juvenile records were permanently sealed. Just two and a half months after Aiko Koo vanished.",
        'From that day, anyone who looked him up would find a clean name.']),
    (S('big', lines=['Santa Cruz was', 'already afraid.'], red=1, size=112, bg='santacruz'), [
        'Santa Cruz in those years was a place of sun, surf and fear. In 1970, a man named John Linley Frazier killed five people in the county.',
        'And from October 1972, another man, Herbert Mullin, a different killer with a different pattern, began killing people at random.']),
    (S('night', date='JANUARY 7, 1973', place='Cabrillo College, Aptos', cap=['Cindy Schall, 18'], bg='cabrillo', bgs=['cabrillo', 'aptos'], tag='Cabrillo College today'), [
        'On January the seventh, 1973, eighteen year old Cindy Schall was a student at Cabrillo College, near Santa Cruz. Kemper picked her up on the road.',
        "He killed her, and hid his crime in his own mother's house."]),
    (S('night', date='FEBRUARY 5, 1973', place='UC Santa Cruz campus', cap=['Rosalind Thorpe, 23', 'Alice Liu, 20'], bg='ucsc', tag='UC Santa Cruz today'), [
        'By now, students at the university had been warned. Only take a ride from a car with a university sticker.',
        "Kemper's mother worked at the university. She had got him one."]),
    (S('photo', img='thorpeliu', tag='Real photo · campus cards', cap=['Rosalind Thorpe, 23, and Alice Liu, 20']), [
        'On February the fifth, he drove onto the campus. Rosalind Thorpe, twenty-three, and Alice Liu, twenty, each got into the car, because of the sticker on the window.',
        'He killed them both, in the car.']),
    (S('stage', title='One account says', chips=['The university sticker', 'Waved through a security gate', 'With two bodies in the car'], bg='ucsc', bgs=['ucsc', 'galaxie']), [
        'One account says that, because of the sticker, he was waved through a security gate with the bodies still in the car.']),
    (S('stage', title='Stop and think like a detective', chips=['A man who knows the back roads', 'A university sticker', 'A friendly face at the police bar', 'A sealed juvenile record'], bg='galaxie', bgs=['galaxie', 'downtown_sc', 'redwoods']), [
        'Stop here and think like a detective. The killer drives a car that students trust. He drinks at the bar where the detectives drink. Nothing about his past can be found.',
        'Who would you have looked at first? Tell us in the comments. The answer is coming.']),
    (S('big', lines=['One more', 'woman had', 'to die.'], red=1, size=112, bg='aptos'), [
        'On February the thirteenth, 1973, police arrested Herbert Mullin for his own string of killings, and people in Santa Cruz hoped the nightmare was over. It was not. Mullin was a different man, and the hitchhiker killer was still out there. He was still drinking with the police.',
        'And in just two months, he would do something that no detective in Santa Cruz could have imagined.']),
]

C4 = [
    (S('chapter', n=4, title='Good Friday', sub='April 1973', bg='aptos'), [
        'Part four. Good Friday.']),
    (S('stage', title='Aptos, California', chips=['April 20, 1973: Good Friday', 'Clarnell, his mother', 'Another argument'], bg='aptos'), [
        'In April 1973, Kemper was living with his mother again. They fought all the time. The neighbours could hear them.',
        'Kemper himself later said he often went looking for victims right after an argument with her. Psychiatrists believe the young women were stand-ins, for a woman he could not bring himself to hurt.']),
    (S('night', date='APRIL 20, 1973', place='Aptos, California', cap=['Clarnell Strandberg'], bg='aptos', tag='Aptos today'), [
        "On the night of April the twentieth, Good Friday, his mother came home from a party. She saw him in her doorway, and said, I suppose you're going to want to sit up all night and talk now.",
        'He said no, good night. And he waited for her to fall asleep.']),
    (S('big', lines=['He killed his', 'own mother.'], red=1, size=116, bg='aptos'), [
        'Then he killed her, in her sleep. What he did afterwards to her body, we will not describe.',
        'He later said it seemed appropriate, after all the years that she had screamed at him.']),
    (S('night', date='APRIL 21, 1973', place='Aptos, California', cap=['Sally Hallett, 59'], bg='aptos', tag='Aptos today'), [
        'He hid her body, and went to a bar for a drink. When he came back, he telephoned her best friend, fifty-nine year old Sally Hallett, and invited her over for dinner and a film.',
        'As soon as she walked in, he killed her too.']),
    (S('quote', text='No need for her to suffer any more at the hands of this horrible “murderous Butcher”. It was quick—asleep—the way I wanted it.', who='Note Kemper left for the police, April 21, 1973, as quoted by Wikipedia', bg='aptos'), [
        'He left a note for the police, calling himself a murderous butcher. He wrote that it was quick, asleep, the way he wanted it.']),
    (S('night', date='APRIL 1973', place='Driving east', cap=['Nevada, Utah, Colorado'], bg='nevada_hwy', bgs=['nevada_hwy', 'utah_hwy', 'colorado_hwy'], tag='The highways east, today'), [
        "Then he took Hallett's car, with three guns and hundreds of rounds of ammunition, and drove east. Nevada, Utah, Colorado. More than a thousand miles, on caffeine pills.",
        'On the radio, he listened for the news of a manhunt.']),
    (S('photo', img='pueblo', tag='Pueblo today', cap=['Pueblo, Colorado']), [
        'There was no news. In Pueblo, Colorado, still nothing. Nobody in California knew the two women were dead.',
        'The more time passed, the less point he saw in running.']),
    (S('quote', text="The original purpose was gone... Emotionally, I couldn't handle it much longer.", who='Edmund Kemper, on why he turned himself in, in a later interview, as quoted by Wikipedia', bg='pueblo'), [
        'Later, he explained why he stopped. The original purpose was gone, he said. Emotionally, he could not handle it much longer.']),
    (S('source', id='nyp_call', pub='NEW YORK POST  ·  10 February 2016'), [
        'He pulled over at a telephone booth and called the police. They did not believe him, and told him to call back.',
        'Several hours later, he called again. This time he asked for an officer he knew.']),
    (S('photo', img='pueblo', tag='Pueblo today', cap=['He waited by the telephone']), [
        "He stayed beside the telephone, while the police in Santa Cruz sent an officer to his mother's house. They found what he had told them they would find.",
        'Police in Pueblo arrested him there.']),
    (S('big', lines=['He told them', 'about six more.'], red=1, size=116, bg='pueblo'), [
        'Back in California, Kemper did not stay silent. He told the police everything. Not just about his mother and Sally Hallett. He told them about six more young women.',
        'And now the question was, what would a court make of a man like this?']),
]

C5 = [
    (S('chapter', n=5, title='Death by torture', sub='1973 to today', bg='courthouse'), [
        'Part five. Death by torture.']),
    (S('photo', img='courthouse', tag='Santa Cruz County Courthouse today', cap=['Santa Cruz County, October 1973']), [
        'Kemper was charged with eight counts of first degree murder. His lawyer had only one defence left. That he was legally insane.',
        'His trial began on October the twenty-third, 1973.']),
    (S('stage', title='The question for the court', chips=['Did he know what he was doing?', 'Did he know it was wrong?', 'Three psychiatrists: legally sane']), [
        'Under California law then, the question was simple. Did he know what he was doing, and did he know it was wrong?',
        'Three court psychiatrists said yes. They found him legally sane. One of them said Kemper seemed to enjoy the idea of being famous for his crimes.']),
    (S('photo', img='k73', name='Edmund Kemper', tag='Real photo · California Department of Corrections, November 1973', side=['Edmund Kemper', '24 years old', 'Convicted November 8, 1973']), [
        'On the stand, Kemper said he had killed the women because he wanted them for himself, like possessions. He said two beings lived in his body.',
        'On November the eighth, 1973, a jury of six men and six women took five hours. Sane, and guilty, on all counts.']),
    (S('quote', text='Death by torture.', who='Kemper, when asked what punishment he thought he deserved, November 1973', bg='courthouse'), [
        'Kemper asked for the death penalty. Asked what punishment he wanted, he said, death by torture.']),
    (S('stage', title='Why not death?', chips=['California had suspended the death penalty', 'Eight counts of murder', 'Life sentences, served together', 'California Medical Facility, Vacaville']), [
        'But California had suspended executions. So instead, the judge gave him a life sentence, with the chance of parole, on each count, to be served together.',
        'He was sent to the California Medical Facility in Vacaville, a prison hospital, where he has been ever since.']),
    (S('photo', img='vacaville', tag='California Medical Facility today', cap=['California Medical Facility, Vacaville']), [
        "In prison, Kemper turned into a model inmate. He made ceramic cups, and was put in charge of other prisoners' appointments with psychiatrists.",
        'He also gave something back, in a way that is hard to judge.']),
    (S('headline', pub='Los Angeles Times', date='29 January 1987', title='Blind Couple See Only Good, Not the Guilt of the Helpers', mark=['Blind', 'Guilt', 'Helpers'], bg='microphone'), [
        'He volunteered for a program that records books for the blind. By 1987, he had spent more than five thousand hours in a recording booth, and read more books onto tape than any other prisoner.']),
    (S('stage', title='The FBI comes to Vacaville', chips=['Robert Ressler and John Douglas', '36 killers interviewed in prison', 'Kemper: among the brightest', 'Organized and disorganized killers']), [
        'In the late 1970s, FBI agents Robert Ressler and John Douglas began interviewing imprisoned killers, to learn how they think. Kemper was one of thirty-six men who agreed to talk.',
        'Douglas called him one of the brightest prisoners he ever met. He said Kemper had a rare insight into what he had done, and why.']),
    (S('quote', text="There's somebody out there that is watching this and hasn't done that—hasn't killed people, and wants to, and rages inside and struggles with that feeling... They need to talk to somebody about it.", who='Kemper, in the 1984 documentary "Murder: No Apparent Motive", as quoted by Wikipedia', bg='vacaville'), [
        'Kemper said he gave the interviews to help stop other people like him. At the end of one, he said there might be someone watching who wanted to kill, and needed to talk to somebody first.']),
    (S('stage', title='A story the FBI told: disputed', chips=['Ressler says the guard was gone', 'Ressler says Kemper made a threat', 'Kemper: it was a joke', 'FBI agents now interview in pairs'], bg='prison_corridor'), [
        'Ressler told one story about those years. He said that in one interview, the guard went away, and Kemper calmly told him how easily he could hurt him. Kemper later said it was a joke.',
        'Whatever happened in that room, the FBI changed its rules. Agents now interview killers in pairs.']),
    (S('headline', pub='Los Angeles Times', date='4 June 1985', title='The State - News from June 4, 1985', mark=['waived', 'parole', 'hearing'], bg='vacaville'), [
        'Kemper was first eligible for parole in 1979. He was turned down in 1979, 1980, 1981 and 1982. Then, in 1985, he waived his right to a hearing, and told the board he was not suitable for release.']),
    (S('quote', text="Society is not ready in any shape or form for me. I can't fault them for that.", who='Edmund Kemper, parole hearing, 1988, as quoted by Wikipedia', bg='vacaville'), [
        'In 1988, he told a parole board that society was not ready for him. He was turned down again in 1988, 1991, 1994 and 2007, and in 2017.']),
    (S('headline', pub='KSBW', date='July 2024', title='Parole denied for California serial killer', mark=['denied', 'parole'], img='k2019', who='Edmund Kemper', whoSub='Prison photo, 2019', bg='vacaville'), [
        'In July 2024, at seventy-five years old, he was denied parole again. He did not attend the hearing.']),
    (S('source', id='ind_2031', pub='THE INDEPENDENT  ·  July 2024'), [
        'The Santa Cruz district attorney said he was one of the most depraved serial killers in the country, and still untreated. His next hearing will be in 2031.']),
    (S('stage', title='Remember them', chips=['Maude Kemper · Edmund Kemper Sr.', 'Mary Ann Pesce · Anita Luchessa', 'Aiko Koo · Cindy Schall', 'Rosalind Thorpe · Alice Liu', 'Clarnell Strandberg · Sally Hallett']), [
        'Remember the people, not the nickname. Maude Kemper and her husband, Edmund. Mary Ann Pesce. Anita Luchessa. Aiko Koo. Cindy Schall.',
        'Rosalind Thorpe. Alice Liu. Clarnell Strandberg. And Sally Hallett.']),
    (S('big', lines=['He was never', 'hiding.'], red=1, size=120, bg='santacruz'), [
        'Edmund Kemper was never hiding. He sat in a bar with the police, and doctors signed papers saying he was fine.',
        'So who failed these young women? The doctors, the system, or all of us? Tell us in the comments, and follow for the next case.']),
]

CHAPTERS = [C1, C2, C3, C4, C5]
