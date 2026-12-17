"""Case 007: Jeffrey Dahmer. Each scene is (animation, narration lines).
Facts: archival_record.md (Wikipedia, revision 1389457946), FBI "Serial Killers, Part 7: Jeffrey Dahmer" (fbi.gov, archived 2017),
Deseret News / Associated Press reports of 26 Jul 1991, 2 Aug 1991, 13 Jan 1992, 16 Feb 1992, 17 Feb 1992, 28 Nov 1992, 28 Nov 1994.
Written to the 2026-12-16 hook rules and the 2026-12-17 edit style 2.
No gore: what was done to victims is said in plain words, never described in detail. Victims are named with respect."""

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
    "hs": M + "05_Jeffrey_Dahmer_HS_Yearbook.jpg", "army": M + "07_Jeffrey_L._Dahmer_during_his_army_deployment_to_Baumholder_West_German.jpg",
    "hughes": M + "02_Anthony_Hughes_1977.png", "columbia": M + "03_Columbia_Correctional_Institution_Wisconsin_with_guard_tower.jpg",
    **{n: E + n + ".jpg" for n in ["milwaukee", "bath", "westallis", "grandave", "marquette", "baumholder", "courthouse", "ohiostate"]},
}
OUT = "Jeffrey_Dahmer_full_documentary.mp4"
FOCUS = {"hs": 0.27, "hughes": 0.3}   # tall photos: keep the face in frame (0 = top of the photo)
STYLE = 2
TITLE = "Apartment 213"
MAPS = {}
# used when a location photo could not be downloaded (every chain ends at a case photo)
FALLBACK = {"milwaukee": "columbia", "bath": "hs", "westallis": "milwaukee", "grandave": "milwaukee", "marquette": "milwaukee",
            "baumholder": "army", "courthouse": "milwaukee", "ohiostate": "bath"}
MONTAGE = ["hs", "milwaukee", "army", "marquette", "hughes", "courthouse", "bath", "grandave", "columbia"]
CREDIT_TAIL = "Case photos via Wikimedia Commons: yearbook and Army photos public domain; Columbia Correctional Institution CC BY-SA 3.0 (see sources.md).\n"

KEYS = """Dahmer Milwaukee police Edwards handcuff Polaroids Bath Ohio Hicks Army Baumholder West Allis grandmother Tuomi Ambassador
Sinthasomphone Konerak Cleveland Balcerzak Gabrish probation Oxford 213 confession sane guilty insane life Scarver Columbia Portage
Doxtator Guerrero Sears Miller Straughter Lindsey Hughes Turner Weinberger Lacy Bradehoft Smith Thomas""".split()

C1 = [
    (S("night", date="JULY 22, 1991  ·  AROUND 11:30 PM", place="North 25th Street, Milwaukee", cap=[], bg="milwaukee", tag="Milwaukee today"), [
        "Monday, July the twenty-second, 1991. About half past eleven at night, in Milwaukee, Wisconsin.",
        "A man runs into the street and waves down a police car. A handcuff is hanging from one of his wrists."]),
    (source("fbi_handcuff", "FBI  ·  SERIAL KILLERS, PART 7"), [
        "His name is Tracy Edwards. He is thirty-two. He tells the two officers that a freak put the handcuff on him, and threatened him with a knife.",
        "The officers' keys do not fit the cuff. So Edwards leads them back to the building where it happened."]),
    (big(["Apartment", "213."], 1, 150, "milwaukee"), [
        "The Oxford Apartments, 924 North 25th Street. Apartment 213.",
        "A quiet, polite man with glasses opens the door and lets them in."]),
    (stage("Inside the apartment", "A bad smell", "A large knife under the bed", "A drawer full of Polaroid photos"), [
        "One officer goes into the bedroom to find the handcuff key. Under the bed, he sees a large knife.",
        "Then he opens a drawer. It is full of Polaroid photographs, taken in the very room he is standing in."]),
    (big(["“These are", "for real.”"], 1, 130, "milwaukee"), [
        "He walks back to his partner holding the photos. He says four words. These are for real.",
        "The man with glasses fights them. They pin him to the floor."]),
    (S("quote", text="For what I did I should be dead.", who="Jeffrey Dahmer, pinned to the floor by the arresting officers, July 22, 1991", bg="milwaukee"), [
        "Lying on the floor, the man turns his head and says quietly. For what I did I should be dead."]),
    (S("counter", items=[[17, "young men and boys killed"], [13, "years, 1978 to 1991"], [12, "killed in that apartment"]], bg="milwaukee"), [
        "His name was Jeffrey Dahmer. He had killed seventeen young men and boys over thirteen years. Twelve of them died in that one apartment."]),
    (big(["Police had been", "inside before."], 1, 112, "milwaukee"), [
        "By the end of this video, you will see something that still haunts Milwaukee.",
        "Two months before that night, other police officers had stood inside apartment 213. And they walked away."]),
    (S("chapter", n="CASE FILE 007", title="Apartment 213", sub="Ohio and Milwaukee · 1978 to 1991", bg="milwaukee"), [
        "This is the case of Jeffrey Dahmer."]),
    (stage("This film follows", "A lonely boy in Ohio", "Thirteen years of hidden murders", "A night police walked away", "The trial and the end"), [
        "It is the story of a lonely boy from Ohio, of thirteen years of murders nobody noticed, of a night when a child almost escaped, and of a city that asked how this could happen."]),
    (S("chapter", n=1, title="The boy from Bath", sub="1960 to 1978", bg="bath"), [
        "Part one. The boy from Bath."]),
    (S("photo", img="hs", name="Jeffrey Dahmer", tag="Real photo · high school yearbook, 1977–78", side=["Jeffrey Dahmer", "17 years old", "Senior year", "Revere High School, Ohio"]), [
        "Jeffrey Lionel Dahmer was born in Milwaukee on May the twenty-first, 1960. His father, Lionel, was a chemistry student who became a research chemist.",
        "When Jeffrey was six, the family moved to Ohio. In 1968 they settled in Bath Township, a quiet, wooded place near Akron."]),
    ({**stage("A strange hobby", "Animal bones", "Roadkill", "Remains kept in jars"), "bg": "bath"}, [
        "His parents argued constantly. His mother was often ill, and spent long days in bed. The boy was quiet, and alone a lot.",
        "From an early age he was drawn to dead animals. He collected bones and roadkill, and kept small remains in jars in a hut behind the house."]),
    (stage("Revere High School", "Drinking by age 14", "“My medicine”", "The class clown"), [
        "At high school he was an outsider. By fourteen he was drinking, even hiding liquor in his jacket in class. When a classmate asked why, he called it his medicine.",
        "He played the class clown. Inside, he later said, he was already having dark fantasies about controlling another person completely."]),
    ({**stage("Spring 1978", "His parents divorce", "His father moves out", "His mother leaves with his brother", "Jeffrey, 18, stays alone"), "bg": "bath"}, [
        "In 1978 his parents' marriage fell apart. His father moved into a motel. His mother left for Wisconsin with his younger brother, David.",
        "Jeffrey had just turned eighteen and finished high school. He was left alone in the family house."]),
    (S("night", date="JUNE 18, 1978", cap=["Bath Township, Ohio", "Steven Hicks, 18"], bg="bath", tag="Bath Township today", word=["“A FEW BEERS”", 1]), [
        "Three weeks after graduation, on June the eighteenth, he picked up a hitchhiker. Steven Hicks was eighteen, and on his way to a rock concert at Chippewa Lake Park.",
        "Dahmer invited him home for a few beers. After several hours, Hicks wanted to leave.",
        "Dahmer did not want him to leave. He struck Steven Hicks from behind with a dumbbell, and killed him."]),
    (stage("He hid everything", "Buried in the yard", "Later dug up", "Scattered in the woods"), [
        "He hid the body, and weeks later he destroyed what remained and scattered it in the woods behind the house. He threw Hicks's necklace into the river."]),
    (big(["Nobody came", "to his door."], 1, 120, "bath"), [
        "Steven Hicks never came home. Nobody connected him to the quiet young man in the house in the woods.",
        "For thirteen years, nobody would."]),
]

C2 = [
    (S("chapter", n=2, title="The drifter", sub="1978 to 1989", bg="westallis"), [
        "Part two. The drifter."]),
    ({**stage("Autumn 1978", "Ohio State University", "Drunk most of the time", "Grade average: 0.45"), "bg": "ohiostate"}, [
        "That autumn, his father sent him to Ohio State University. He spent the term drinking. His grade average was zero point four five out of four. He dropped out after three months."]),
    (S("photo", img="army", tag="Real photo · fellow soldier, West Germany, 1979", side=["Private Dahmer", "19 years old", "U.S. Army combat medic", "Baumholder, West Germany"]), [
        "In January 1979, his father urged him to join the Army. He trained as a medic, and in July he was sent to Baumholder, in West Germany.",
        "At first he was an average soldier. But the drinking got worse, and in March 1981 the Army discharged him."]),
    (S("night", date="1981", place="Baumholder, West Germany", cap=["Years later, German police check unsolved cases"], bg="baumholder", tag="Baumholder today"), [
        "Years later, investigators would ask whether he had killed anyone while he was in Germany. No link was ever proven."]),
    ({**stage("1981", "A few months in Miami Beach", "Back to Ohio", "Arrested for being drunk"), "bg": "bath"}, [
        "He drifted to Miami Beach, worked at a sandwich shop, and was evicted for not paying rent. He phoned his father and came back to Ohio.",
        "Two weeks later he was arrested for being drunk and disorderly."]),
    (S("night", date="DECEMBER 1981", place="West Allis, Wisconsin", cap=["He moves in with his grandmother"], bg="westallis", tag="West Allis today"), [
        "In December 1981, the family sent him to live with his grandmother, Catherine, in West Allis, just outside Milwaukee. They hoped she could straighten him out.",
        "At first it seemed to work. He went to church with her and helped around the house."]),
    (stage("Warning signs", "1982: indecent exposure, fined", "1985: night shift at a chocolate factory", "1986: arrested near two boys", "Probation and counselling"), [
        "But the arrests kept coming. In 1982 he was fined for indecent conduct at the state fair. In 1985 he started working nights, mixing chocolate at the Ambrosia factory in Milwaukee.",
        "In 1986 he was arrested again for indecent conduct. He was given probation, and told to see a counsellor."]),
    (S("night", date="NOVEMBER 20, 1987", cap=["Ambassador Hotel, Milwaukee", "Steven Tuomi, 25"], bg="gen:city"), [
        "On November the twentieth, 1987, he met twenty-five year old Steven Tuomi at a bar, and took him to a room at the Ambassador Hotel.",
        "In the morning, Tuomi was dead. Dahmer later said he had no memory of killing him.",
        "He carried the body out in a suitcase. He was never charged with this death, because there was no evidence left except his own words."]),
    ({**stage("After that, he stopped fighting it", "James Doxtator, 14", "Richard Guerrero, 22", "Lured with money for photos"), "bg": "westallis"}, [
        "Dahmer later said that after Tuomi, he stopped trying to stop himself.",
        "In January 1988 he killed James Doxtator, who was only fourteen. In March, Richard Guerrero, twenty-two. He lured them to his grandmother's house with offers of money to pose for photographs, then drugged them."]),
    ({**stage("September 1988", "His own apartment", "Two days later: arrested", "A 13 year old boy, drugged"), "bg": "milwaukee"}, [
        "His grandmother complained about the smells, and the young men he brought home late at night. In September 1988 he moved into his own apartment in Milwaukee.",
        "Two days later, he was arrested. A thirteen year old boy had come to pose for photos. Dahmer drugged him. The boy made it home, and his parents went to the police."]),
    (S("night", date="MARCH 25, 1989", cap=["West Allis", "Anthony Sears, 24"], bg="westallis"), [
        "He pleaded guilty, and while he waited to be sentenced, he killed again. On March the twenty-fifth, 1989, twenty-four year old Anthony Sears, an aspiring model, was murdered at the grandmother's house."]),
    ({**stage("May 23, 1989", "Five years' probation", "One year in a correction house", "Allowed out to work", "Registered as a sex offender"), "bg": "courthouse"}, [
        "In May, the judge gave him five years' probation and one year in a house of correction, with permission to leave every day for work.",
        "Nobody knew that he had already killed five people."]),
    (big(["The boy had", "a little brother."], 1, 116, "milwaukee"), [
        "That thirteen year old boy came from a family who had moved to America from Laos.",
        "That boy had a younger brother. His name was Konerak."]),
]

C3 = [
    (S("chapter", n=3, title="Apartment 213", sub="May 1990 to May 1991", bg="milwaukee"), [
        "Part three. Apartment 213."]),
    (S("night", date="MAY 14, 1990", place="924 North 25th Street, Milwaukee", cap=["Apartment 213 · $300 a month"], bg="milwaukee", tag="Milwaukee today"), [
        "On May the fourteenth, 1990, Dahmer moved into apartment 213 of the Oxford Apartments, on Milwaukee's west side. It was furnished, close to his job, and cost three hundred dollars a month.",
        "He was still on probation. His probation officer was supposed to keep watch on him."]),
    (stage("1990", "Raymond Smith, 32", "Edward Smith, 27", "Ernest Miller, 22", "David Thomas, 22"), [
        "Within a week, he killed Raymond Smith, thirty-two, who was also known as Ricky Beeks.",
        "In June, Edward Smith, twenty-seven. In September, Ernest Miller, a twenty-two year old dance student from Chicago, and David Thomas, a twenty-two year old father, whom he met at the Grand Avenue Mall."]),
    (S("photo", img="grandave", tag="Grand Avenue mall · recent photo", cap=["Where he met some of the men"]), [
        "The pattern was always the same. He met young men at bars, at bus stops, or at the mall, and offered them money to pose for photographs, or just to have a drink.",
        "In the apartment, he gave them a drink laced with sleeping pills."]),
    (stage("What he kept", "Photographs", "Skulls", "Remains in the freezer"), [
        "He took Polaroid photos of the dead. He kept some of their skulls and remains. Later, he would admit that he ate parts of some of them."]),
    (stage("The neighbours complained", "A terrible smell", "Things falling at night", "The sound of a saw"), [
        "The other tenants complained to the building manager about a terrible smell from apartment 213, and noises at night, even the sound of a saw.",
        "Dahmer had excuses. His freezer had broken. His tropical fish had died. He would take care of it."]),
    (S("photo", img="marquette", tag="Marquette University today", cap=["1991: Curtis Straughter, 17", "Errol Lindsey, 19"]), [
        "In February 1991, he met seventeen year old Curtis Straughter at a bus stop near Marquette University. In April, nineteen year old Errol Lindsey, who was on his way to get a key cut."]),
    (S("photo", img="hughes", tag="Real photo · school yearbook, 1977", side=["Tony Hughes", "31 years old", "Killed May 1991", "Former student, Wisconsin School for the Deaf"]), [
        "On May the twenty-fourth, he met Tony Hughes, thirty-one, an aspiring model. Hughes was deaf, so the two men talked by writing notes.",
        "Dahmer drugged and killed him in the apartment. For days, the body lay in the bedroom."]),
    (big(["Then he went", "out again."], 1, 120, "milwaukee"), [
        "Two days later, with that body still in his bedroom, Dahmer went out again.",
        "On Wisconsin Avenue, he stopped a fourteen year old boy, and offered him money to pose for pictures."]),
]

C4 = [
    (S("chapter", n=4, title="The night police walked away", sub="May 27, 1991", bg="milwaukee"), [
        "Part four. The night police walked away."]),
    (S("night", date="MAY 26, 1991", cap=["Wisconsin Avenue, Milwaukee", "Konerak Sinthasomphone, 14"], bg="marquette"), [
        "The boy was Konerak Sinthasomphone. He was fourteen.",
        "Dahmer did not know it, but Konerak was the younger brother of the boy he had molested three years earlier.",
        "In the apartment, Dahmer drugged him and hurt him. Then he left the boy there and went out to a bar to drink."]),
    (S("night", date="MAY 27, 1991  ·  EARLY MORNING", place="25th and State Street", cap=["Three young women call 911"], bg="milwaukee", word=["NAKED · DAZED · 14", 1]), [
        "In the early hours of May the twenty-seventh, Konerak got out. He was found sitting on a street corner, naked and dazed, speaking in Lao.",
        "Three young women stood around him. They were frightened for him, and they called 911."]),
    (stage("Dahmer arrives", "“He's my friend”", "“He's 19”", "“He drank too much”"), [
        "Dahmer walked up and tried to lead the boy away by the arm. The women would not let him.",
        "When two police officers arrived, John Balcerzak and Joseph Gabrish, Dahmer was calm. He said the boy was his nineteen year old boyfriend, who had drunk too much after an argument."]),
    (big(["“Butt out.”"], 0, 150, "milwaukee"), [
        "The women tried to tell the officers that the boy was a child, that he was bleeding, that he had been struggling to get away.",
        "One officer told one of them to butt out, and to shut up."]),
    (stage("Inside apartment 213", "Three officers", "Two Polaroids of the boy", "A smell in the air", "Tony Hughes in the bedroom"), [
        "The officers walked Dahmer and the boy back to apartment 213. Dahmer showed them two Polaroids of Konerak, to prove they were together.",
        "One officer later said he noticed a strange smell. It came from the body of Tony Hughes, in the next room. Nobody looked properly."]),
    (stage("The report", "“Domestic dispute”", "No background check", "Dahmer was on probation", "For molesting a boy"), [
        "The officers left. They wrote it up as a domestic dispute.",
        "They did not run a background check. If they had, they would have found that the calm man was on probation, for molesting a boy. Konerak's own brother."]),
    (source("ds_police", "ASSOCIATED PRESS · DESERET NEWS  ·  2 August 1991"), [
        "Soon after, a neighbour, Glenda Cleveland, called the police to ask about the boy. Her daughter and niece had been with him.",
        "On a police tape released later, an officer assured her the boy was an adult. It's an intoxicated boyfriend of another boyfriend, he said."]),
    (stage("Your turn", "A child who could not speak", "Three witnesses saying he was a boy", "A smell in the apartment", "What would you have checked?"), [
        "Stop for a moment and put yourself in that apartment.",
        "You have a dazed boy who cannot speak English. Three witnesses saying he is a child. And a smell you cannot place.",
        "What is the one thing you would have checked before you left? Tell us in the comments. The answer comes in a few minutes."]),
    (big(["He was killed", "after they left."], 1, 116, "milwaukee"), [
        "As soon as the officers were gone, Dahmer killed Konerak Sinthasomphone."]),
    (stage("Summer 1991", "Matt Turner, 20", "Jeremiah Weinberger, 23", "Oliver Lacy, 24", "Joseph Bradehoft, 25"), [
        "After that, the killing came faster. On June the thirtieth he met Matt Turner, twenty, in Chicago. Days later, Jeremiah Weinberger, twenty-three, also from Chicago.",
        "On July the fifteenth, Oliver Lacy, twenty-four. Then, on July the nineteenth, Joseph Bradehoft, twenty-five, a father of three from Minnesota who had come to Milwaukee to look for work."]),
    (big(["Four men", "in three weeks."], 1, 120, "milwaukee"), [
        "That same week, he was fired from the chocolate factory for missing work.",
        "Three days later, at the Grand Avenue Mall, he started talking to a man named Tracy Edwards."]),
]

C5 = [
    (S("chapter", n=5, title="These are for real", sub="July 1991 to November 1994", bg="courthouse"), [
        "Part five. These are for real."]),
    (S("night", date="JULY 22, 1991", place="Apartment 213", cap=["Tracy Edwards, 32, escapes"], bg="milwaukee"), [
        "Dahmer offered Edwards a hundred dollars to come back to his apartment. Inside, he snapped a handcuff on his wrist, and held a knife to him.",
        "For hours, Edwards stayed calm. He kept talking, kept telling Dahmer he was his friend. When Dahmer looked away for a moment, Edwards punched him, and ran out of the door."]),
    (stage("What police found", "Photographs", "Skulls", "Remains of many people", "A blue 57-gallon drum"), [
        "That is how the officers came to apartment 213. When detectives searched it, they found skulls, remains, and a large blue drum full of chemicals.",
        "The chief medical examiner later said it was more like dismantling someone's museum than an actual crime scene."]),
    (source("fbi_handcuff", "FBI  ·  SERIAL KILLERS, PART 7"), [
        "The FBI sent its laboratory and its profilers to help Milwaukee identify the dead."]),
    (S("counter", items=[[60, "hours of interviews"], [178, "pages of confession"], [17, "victims named"]], title="The confession", bg="courthouse"), [
        "Dahmer did not ask for a lawyer. Over two weeks, he talked to detectives for more than sixty hours. They wrote down a confession of one hundred and seventy-eight pages.",
        "He said he had created this horror, and that it only made sense to do everything to end it."]),
    (source("ds_charged", "ASSOCIATED PRESS · DESERET NEWS  ·  26 July 1991"), [
        "Within days he was in court. Police told the judge the remains of eleven men had been found in the apartment, and that Dahmer had admitted killing them."]),
    ({**stage("A city in anger", "Three officers suspended", "Fourteen victims from minority backgrounds", "A lawsuit over race"), "bg": "milwaukee"}, [
        "Then the city learned about the night of May the twenty-seventh. The three officers were suspended. Milwaukee was furious.",
        "Fourteen of the seventeen victims were from minority backgrounds. The mother of Oliver Lacy sued the city, saying the officers had not taken it seriously because the boy was Laotian and the women who called were Black."]),
    (stage("August 5, 1991", "A candlelight vigil", "More than 400 people", "Families, neighbours, community leaders"), [
        "On August the fifth, more than four hundred people came to a candlelight vigil, to share their pain and anger."]),
    (stage("Back in Ohio", "Bone fragments in the woods", "Two teeth and a vertebra", "Steven Hicks identified"), [
        "In Ohio, investigators searched the woods behind the old family house in Bath. In September they identified two teeth and a piece of bone. Steven Hicks had finally been found."]),
    (S("headline", pub="Deseret News · Associated Press", date="13 January 1992", title="DAHMER PLEADS GUILTY BUT INSANE",
       mark=["GUILTY", "BUT", "INSANE"], bg="courthouse"), [
        "In January 1992, Dahmer pleaded guilty but insane to fifteen murders. He did not deny the killings. The only question left for the jury was his mind."]),
    (stage("The trial", "Defence: a sickness he did not choose", "Prosecution: a calculating man", "He drank to overcome his inhibitions"), [
        "His lawyer, Gerald Boyle, called it a sickness he discovered, not chose.",
        "The prosecutor, Michael McCann, said Dahmer was in full control, a man who planned every murder and worked hard to avoid being caught."]),
    (S("headline", pub="Deseret News · Associated Press", date="16 February 1992", title="DAHMER IS FOUND SANE IN SLAYINGS OF 15 MEN, BOYS",
       mark=["FOUND", "SANE"], bg="courthouse"), [
        "On February the fifteenth, the jury decided. Dahmer was sane. On each count, ten of the twelve jurors agreed."]),
    (source("ds_sentence", "ASSOCIATED PRESS · DESERET NEWS  ·  17 February 1992"), [
        "Two days later, before he was sentenced, Dahmer stood at a lectern and read a statement to the court."]),
    (S("call", who="Jeffrey Dahmer", when="Statement to the court, Milwaukee · February 17, 1992", bg="courthouse"), [
        "I hope that God can forgive me. I know the families cannot forgive me.",
        "I feel so bad for what I did to those poor families. I understand their rightful hate."]),
    (S("counter", items=[[15, "life terms in Wisconsin"], [1, "more in Ohio"], [0, "chance of parole"]], title="Wisconsin has no death penalty", bg="courthouse"), [
        "The judge gave him fifteen life sentences, one after the other. Wisconsin had abolished the death penalty in 1853.",
        "In May, in Ohio, he pleaded guilty to killing Steven Hicks and received a sixteenth life sentence."]),
    (big(["One background", "check."], 1, 120, "milwaukee"), [
        "Remember the question from the night of May the twenty-seventh?",
        "One background check on the calm man would have shown he was on probation for molesting a boy. Konerak's brother."]),
    (S("headline", pub="Deseret News · Associated Press", date="28 November 1992", title="2 OFFICERS IN DAHMER CASE LOSE BID TO REGAIN POLICE JOBS",
       mark=["2", "OFFICERS", "LOSE", "BID"], bg="milwaukee"), [
        "Officers Balcerzak and Gabrish were fired. In November 1992 they lost their appeal.",
        "But in 1994, a judge ordered them back to work, with back pay. Balcerzak later became president of the city's police union."]),
    (stage("November 1992", "Apartment building demolished", "Today: an empty lot"), [
        "In November 1992, the Oxford Apartments were torn down. The site is still an empty lot."]),
    (S("photo", img="columbia", tag="Columbia Correctional Institution, Portage", cap=["Where Dahmer served his sentence"]), [
        "Dahmer went to the Columbia Correctional Institution in Portage, Wisconsin. In prison he became a born-again Christian, and was baptised in 1994.",
        "In July 1994, another inmate tried to cut his throat in the prison chapel. He was barely hurt."]),
    (S("headline", pub="Deseret News · Associated Press", date="28 November 1994", title="SERIAL KILLER DAHMER SLAIN IN PRISON ATTACK",
       mark=["SLAIN", "IN", "PRISON"], bg="columbia"), [
        "On the morning of November the twenty-eighth, 1994, Dahmer was cleaning a prison bathroom. Another inmate, Christopher Scarver, attacked him with a metal bar. He died within an hour. He was thirty-four.",
        "Another inmate, Jesse Anderson, was also killed."]),
    (stage("Remember them", "Steven Hicks", "Steven Tuomi", "James Doxtator", "Richard Guerrero", "Anthony Sears", "Konerak Sinthasomphone"), [
        "Remember the people, not the killer. Steven Hicks. Steven Tuomi. James Doxtator. Richard Guerrero. Anthony Sears. Raymond Smith. Edward Smith. Ernest Miller. David Thomas.",
        "Curtis Straughter. Errol Lindsey. Tony Hughes. Konerak Sinthasomphone. Matt Turner. Jeremiah Weinberger. Oliver Lacy. Joseph Bradehoft.",
        "And Tracy Edwards, who ran, and the three young women who would not walk away from a frightened boy."]),
    (big(["Who should", "have been believed?"], 1, 110, "milwaukee"), [
        "One question still hangs over this case. On that night in May, the police believed the calm man, and not the women who were trying to help.",
        "Why do you think that happened? Tell us in the comments, and follow for the next case."]),
]

CHAPTERS = [C1, C2, C3, C4, C5]
