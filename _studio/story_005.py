"""Case 005: Gary Ridgway, the Green River Killer. Each scene is (animation, narration lines). Facts come from the case files."""

def S(k, **kw):
    return {"k": k, **kw}

def stage(paint, title, *chips):
    return S("stage", paint=paint, title=title, chips=list(chips))

def big(lines, paint, red=1, size=120):
    return S("big", lines=lines, paint=paint, red=red, size=size)

E, M = "extra/", "../media/"
IMAGES = {
    "mug82": M + "01_Gary_Ridgway_1982_Mugshot.jpg", "sketch": M + "03_GreenRiverSuspect.jpg",
    "mug01": M + "04_Gary_Ridgway_Mugshot_11162001.jpg",
    **{n: E + n + ".jpg" for n in ["river", "seattle", "highway", "kent", "courthouse", "prison"]},
}
OUT = "Green_River_Killer_full_documentary.mp4"
TITLE = "The Green River Killer"
PAGE = "render5.html"
MAPS = {}
FALLBACK = {"river": "sketch", "seattle": "river", "highway": "seattle", "kent": "river", "courthouse": "seattle", "prison": "seattle"}
CREDIT_TAIL = "Case images via Wikimedia Commons (public domain).\n"

KEYS = """Ridgway police murder murders Green River DNA swab paint Kenworth Reichert Keppel Bundy Malvar polygraph arrested
guilty confessed forgiven families victims task force""".split()

C1 = [
    (stage("river", "August 1982"), [
        "August 1982. A man on a raft is drifting down a quiet river south of Seattle.",
        "In the shallow water, he sees something that should not be there."]),
    (big(["Three women,", "a few yards apart"], "river", 1, 110), [
        "It is the body of a young woman. Then he finds two more, only yards apart."]),
    (stage("river", "Five in one month", "The Green River", "A name is born"), [
        "Within a month, five women had been pulled from the same river.",
        "Newspapers gave the unknown man a name. The Green River Killer."]),
    (S("counter", items=[[49, "murder convictions"], [19, "years to an arrest"], [14, "years a swab waited"]], paint="wall"), [
        "He would one day be convicted of forty-nine murders.",
        "It took nineteen years to arrest him.",
        "And the key to the case sat in a freezer for fourteen of those years."]),
    (S("photo", img="sketch", side=["1983", "A police sketch", "of the unknown man"]), [
        "Police drew sketches, and collected thousands of names."]),
    (stage("highway", "The question", "How did he last so long?", "Who were the women?", "What finally caught him?"), [
        "So how does a man kill so many people and go on painting trucks for almost twenty years?",
        "To answer that, we have to look at who he chose, what the police missed, and what one laboratory saved."]),
    (stage("desk", "A note on the victims", "Many were very young", "Many were struggling", "All had names"), [
        "Many of the women in this story were very young, and many were struggling to get by.",
        "Whatever they were doing to survive, not one of them chose what happened."]),
    (big(["His name", "was already", "in their files."], "desk", 2, 110), [
        "The strangest part is this. The man they wanted was already in their files.",
        "They had questioned him. They had tested him. And they had let him go."]),
    (stage("suburb", "An ordinary man", "A truck painter", "Three marriages", "Read the Bible aloud"), [
        "He did not look like anyone's idea of a monster.",
        "He painted trucks. He mowed his lawn. He read the Bible aloud."]),
    (S("chapter", n="CASE FILE 005", title="The Green River Killer", sub="King County, Washington · 1982 to 2001", bg="river"), [
        "This is the case of Gary Leon Ridgway."]),
    (stage("database", "This film follows", "The women and the river", "The clues that were missed", "A swab in a freezer", "A deal with a killer"), [
        "It is a story about women that too few people looked for, about warnings that were missed, about patient science, and about a deal that still divides opinion."]),
    (stage("highway", "Washington, early 1980s", "Just years after Ted Bundy", "A region afraid again"), [
        "Washington had already lived through one nightmare. Only a few years earlier, Ted Bundy had taken young women from the same region.",
        "Now it was happening again, on a far larger scale, and much more quietly."]),
    (S("chapter", n=1, title="The painter", sub="Who was Gary Ridgway?", bg="seattle"), [
        "Part one. The truck painter."]),
    (stage("suburb", "A troubled childhood", "Born 1949, Salt Lake City", "Grew up south of Seattle", "Dyslexia, held back at school"), [
        "Gary Ridgway was born on February the eighteenth, 1949, in Salt Lake City, the second of three sons.",
        "The family moved to the area south of Seattle, near the airport.",
        "He struggled at school. He was dyslexic, was held back a year, and his measured intelligence was well below average."]),
    (stage("desk", "At home", "A controlling mother", "A volatile marriage", "A father who drove a bus"), [
        "Relatives later described his mother as domineering and harsh with her sons.",
        "His parents' marriage was stormy. His father drove a bus, and often complained about the women who sold sex along his route."]),
    (stage("suburb", "What people remembered", "“Friendly but strange”", "A man who went unnoticed"), [
        "When people who knew him were asked, after the arrest, what he had been like, they often gave the same kind of answer. Friendly, but strange.",
        "Not strange enough for anyone to act."]),
    (stage("forest", "Age 16", "A six year old boy stabbed", "The boy survived", "No prosecution"), [
        "At sixteen, he led a six year old boy into some woods and stabbed him.",
        "The boy survived. Ridgway was not prosecuted for it."]),
    (stage("desk", "Signals in childhood", "Anger at home", "Trouble at school", "Violence nobody followed up"), [
        "Much later, psychologists and detectives would look back on that day.",
        "A violent attack on a child had happened, and nothing followed it."]),
    (stage("river", "The Navy", "Married his school sweetheart", "Served on a supply ship", "The marriage ends within a year"), [
        "He finished high school at twenty, married his girlfriend, and joined the Navy during the Vietnam War.",
        "He served on a supply ship. The marriage ended within about a year."]),
    (stage("desk", "The Navy years", "He paid women for sex", "He caught a disease", "He blamed them"), [
        "While he was away, he paid women for sex, and caught a disease.",
        "He blamed the women for it. He kept going back to them anyway."]),
    (stage("garage", "Kenworth, Renton", "A spray painter of trucks", "The same employer for about 30 years"), [
        "Back home, he took a job at the Kenworth truck factory in Renton, spraying paint on new trucks.",
        "He kept that job for about thirty years.",
        "Remember the paint. It matters later."]),
    (stage("garage", "A steady worker", "Same place, same shifts", "Lunch breaks and after work"), [
        "His employers saw a steady worker who turned up for his shift.",
        "Later, investigators would learn that he hunted around those shifts, before work, after work, and during breaks."]),
    (stage("phone", "Behind the routine", "Two divorces by 1981", "Deeply religious, and secretly not", "Obsessed with women on the street"), [
        "He married a second time, and had a son. That marriage ended too.",
        "For a while he became intensely religious, knocking on doors and crying over sermons.",
        "At the same time he kept paying women on the street, while saying that he hated them."]),
    (stage("phone", "A warning from a marriage", "His second wife, Marcia", "She says he put her in a chokehold"), [
        "His second wife, Marcia, later said that he had once put her in a chokehold.",
        "It was the same grip that he would use to kill."]),
]

C2 = [
    (S("chapter", n=2, title="The Strip", sub="Pacific Highway South, 1982", bg="highway"), [
        "Part two. The Strip."]),
    (stage("highway", "Pacific Highway South", "Cheap motels and neon", "Beside Seattle’s airport", "Young runaways"), [
        "Near Seattle's airport ran a long road of cheap motels, bars and fast food. People called it the Strip.",
        "Teenage runaways gathered there, and women who sold sex to survive."]),
    (stage("highway", "Why the Strip", "Strangers come and go", "Cars stop all night", "Easy to vanish"), [
        "Cars stopped there all night. Getting into a stranger's vehicle was part of the work.",
        "For someone who wanted to do harm without being noticed, it was a terrible opportunity."]),
    (big(["Too many people", "did not ask", "where they went."], "highway", 2, 100), [
        "Many of them used other names, and had little contact with their families.",
        "When one of them vanished, it could be weeks before anyone reported it. That silence protected the killer."]),
    (stage("desk", "“The less dead”", "A phrase criminologists use", "Victims society overlooks"), [
        "Criminologists have a painful phrase for people in this situation. The less dead.",
        "It does not describe their worth. It describes how little attention they are given."]),
    (stage("river", "July 15, 1982", "Wendy Coffield, 16", "Found by two boys on bicycles"), [
        "On July the fifteenth, 1982, two boys on bicycles crossing a bridge in the town of Kent saw a body in the water.",
        "It was Wendy Lee Coffield. She was sixteen."]),
    (stage("garage", "A clue in the paint", "Paint on clothing", "Not tested for 20 years"), [
        "On the clothing with her there were traces of a particular spray paint.",
        "It was not tested for twenty years. Had it been, it might have pointed toward a truck factory."]),
    (stage("river", "August 1982", "Debra Bonner, 23", "Marcia Chapman, 31", "Cynthia Hinds, 17", "Opal Mills, 16"), [
        "Four weeks later came Debra Bonner, twenty-three.",
        "Three days after that, the man on the raft found Marcia Chapman, Cynthia Hinds and Opal Mills.",
        "Opal Mills was sixteen. Cynthia Hinds was seventeen."]),
    (stage("suburb", "Daughters and sisters", "Families waiting", "Many had not been heard from"), [
        "Each of them had a family. Some had already been asking where she was.",
        "Within a single month, the county had five dead and no suspect."]),
    (stage("desk", "The first investigation", "A small team", "Little physical evidence", "Water washes clues away"), [
        "The first investigators had very little to work with. Water and weather had washed much of the evidence away."]),
    (stage("forest", "He changed places", "Police watched the river", "Wooded ravines and roadsides", "Bodies left in groups"), [
        "Police began to watch the river. So he stopped using it.",
        "He moved to thick woods, to the empty land around the airport, and to the sides of mountain highways.",
        "He often left several victims close together."]),
    (stage("database", "A killer who learned", "He watched what police did", "He changed his habits"), [
        "This was not a man acting without thought. He watched what the police did, and changed his habits to stay ahead of them."]),
    (stage("forest", "The pace", "Sometimes two or three in a week", "1983 and early 1984"), [
        "In 1983 and early 1984 the pace was terrifying. There were weeks in which two or three women disappeared.",
        "Many were not found until long after, when the weather and the forest had destroyed most of the evidence."]),
    (stage("pickup", "How he gained trust", "A pickup truck", "A photo of his young son", "He seemed harmless"), [
        "He looked for women along the Strip from his pickup truck.",
        "He sometimes showed them a photograph of his young son. A father, they might think, would not hurt anyone."]),
    (stage("pickup", "Once inside", "A quiet road or his own house", "He killed by strangling"), [
        "He drove them somewhere quiet, sometimes to his own house, and strangled them.",
        "Years later he told detectives, coldly, that it was what he did, and that he was good at it."]),
    (stage("database", "He tried to mislead", "Rubbish from other people", "Remains moved to Oregon"), [
        "He also tried to confuse the police.",
        "He scattered other people's rubbish where he left the bodies, and even carried some remains across the state line into Oregon."]),
    (big(["1982 to 1984:", "more than forty", "women gone"], "forest", 2, 110), [
        "Between 1982 and 1984, more than forty women and girls from the county were dead or missing."]),
    (S("chapter", n=3, title="The warnings", sub="1982 to 1987", bg="kent"), [
        "Part three. The warnings."]),
    (stage("arrest", "1982", "Arrested for soliciting", "An undercover officer"), [
        "The first warning came early. In 1982, Ridgway was arrested for trying to pay an undercover officer for sex.",
        "It was a minor matter, and it was soon forgotten."]),
    (stage("database", "One name among thousands", "A record that sat in a file"), [
        "But it put his name in a police file, months before the first body was found."]),
    (stage("pickup", "April 30, 1983", "Marie Malvar, 18", "Her boyfriend sees her get into a truck"), [
        "On April the thirtieth, 1983, eighteen year old Marie Malvar climbed into a pickup truck on the Strip.",
        "Her boyfriend watched it drive away. He never saw her again."]),
    (big(["Four days later,", "they found", "the truck."], "suburb", 2, 110), [
        "Four days later, her boyfriend and her father found that truck. It was parked outside a house.",
        "The house belonged to Gary Ridgway."]),
    (stage("badge", "At the door", "Police question him", "He says he never met her", "No grounds to search"), [
        "They called the police. An officer spoke to Ridgway at his door.",
        "He said he did not know her. There were not enough grounds to search, and the police left."]),
    (stage("desk", "Marie Malvar’s father", "He kept saying: that was the truck", "20 years to be proved right"), [
        "Marie's family were sure about what they had seen.",
        "It would take twenty years to prove that they had been right."]),
    (stage("phone", "More tips", "His name comes up again", "Coworkers call him “Green River Gary”"), [
        "His name kept coming up in other tips.",
        "At work, some people even called him Green River Gary, because of the jokes he made about the killings."]),
    (stage("suburb", "Other suspects", "A taxi driver", "Another man, watched for months", "The wrong trail"), [
        "Meanwhile, the police had other suspects who seemed more likely. A taxi driver named Melvin Foster was watched and searched.",
        "Later, attention turned to a man named William Stevens. Neither of them was the killer."]),
    (stage("polygraph", "May 1984", "A lie detector test", "He passes"), [
        "In May 1984, he agreed to take a lie detector test.",
        "He passed."]),
    (big(["The machine", "was wrong."], "polygraph", 1, 140), [
        "Investigators trusted that result, and moved him down the list.",
        "For years they spent their time on other men."]),
    (stage("polygraph", "Why lie detectors fail", "They measure stress, not truth", "Calm people can pass", "Nervous people can fail"), [
        "A lie detector does not detect lies. It measures things like breathing and heartbeat.",
        "A person who feels little can stay calm while lying, and a frightened innocent person can fail."]),
]

C3 = [
    (S("chapter", n=4, title="The hunt", sub="The Green River Task Force", bg="seattle"), [
        "Part four. The hunt."]),
    (stage("wall", "January 1984", "The Green River Task Force", "More than 50 people at its peak", "Dave Reichert"), [
        "In January 1984, King County formed the Green River Task Force.",
        "At its height, more than fifty people worked on it.",
        "Among them was Dave Reichert, who had been at the river in the first days, and who would one day become sheriff."]),
    (stage("database", "Drowning in names", "More than 18,000 suspects", "Tens of thousands of tips"), [
        "They were buried under information. More than eighteen thousand names were recorded, and tens of thousands of tips.",
        "Computers then were slow and primitive."]),
    (stage("forest", "The families and the press", "New names every few weeks", "A killer no one could find"), [
        "Every few weeks brought another name, or more remains in the woods.",
        "Families begged for answers. The public began to believe that the man might never be found."]),
    (stage("cell", "October 1984", "A letter from death row", "Ted Bundy offers help"), [
        "Then came an unexpected offer.",
        "Ted Bundy, waiting on death row in Florida, wrote to say that he could help them understand this killer."]),
    (stage("desk", "The Riverman", "Detectives Keppel and Reichert", "“He goes back”", "Watch a fresh site"), [
        "Detectives Robert Keppel and Dave Reichert went to hear him. Bundy called the unknown man the Riverman.",
        "He predicted that the killer was going back to the places where he left the women.",
        "He advised them that when they found a fresh site, they should keep quiet and watch it.",
        "Much of what he said turned out to be true. But none of it gave them a name."]),
    (stage("phone", "A profile", "FBI agent John Douglas", "A picture of a type, not a name"), [
        "The FBI helped too. Special Agent John Douglas wrote a profile of the kind of man to look for.",
        "A profile can narrow a search. It cannot put a name on a face."]),
    (stage("freezer", "April 1987", "A search warrant", "Hair samples", "A saliva swab on gauze"), [
        "In April 1987, detectives came back to Ridgway with a search warrant. They searched his home and his trucks.",
        "They took hair samples. And they asked him to chew on a small piece of gauze.",
        "That wet square of cloth was sealed and put into cold storage."]),
    (stage("freezer", "A decision that mattered", "No test could use it yet", "They stored it anyway"), [
        "On that day, it looked like one more dead end."]),
    (big(["In 1987, DNA testing", "was not ready."], "lab", 1, 100), [
        "DNA testing was then very new. It needed large, fresh samples.",
        "The traces from the first victims were tiny and damaged. Nothing could be compared."]),
    (stage("freezer", "Kept anyway", "Small swabs from 1982", "A square of gauze from 1987", "Waiting"), [
        "But somebody did something very important. They did not throw anything away.",
        "Small swabs from the first victims, and the piece of gauze, stayed frozen, year after year."]),
    (stage("suburb", "He walks free", "1985: meets Judith Mawson", "1988: they marry", "The killing slows"), [
        "So he went home.",
        "In 1985 he began a relationship with Judith Mawson, and in 1988 they married.",
        "She said later that he was gentle with her, and that she suspected nothing.",
        "He said the killings slowed while he was with her. But they did not stop."]),
    (stage("desk", "Judith remembered", "A house with no carpet", "Early starts, “for overtime”"), [
        "Looking back, she remembered that when she first moved into his house, there was no carpet. Detectives later told her why that might be.",
        "He also left very early some mornings, saying that it was for overtime."]),
    (stage("forest", "The later victims", "Patricia Barczak, 1986", "Marta Reeves, 1990", "Patricia Yellowrobe, 1998"), [
        "Patricia Barczak was killed in 1986. Marta Reeves in 1990.",
        "Patricia Yellowrobe, in 1998, is the last victim he was convicted of killing."]),
    (big(["By 1990:", "one detective."], "desk", 1, 130), [
        "Meanwhile the task force had melted away. By 1990, a single detective, Tom Jensen, was left to keep the files alive."]),
]

C4 = [
    (S("chapter", n=5, title="The freezer", sub="2001: science catches up", bg="kent"), [
        "Part five. The freezer."]),
    (stage("freezer", "2001", "Sheriff Reichert looks again", "Old evidence, new tests"), [
        "In 2001, Dave Reichert, now the county sheriff, ordered the old evidence to be examined again.",
        "Science had changed."]),
    (stage("lab", "A new kind of DNA test", "It copies tiny traces", "Works on damaged samples"), [
        "A newer method could copy a tiny amount of DNA many times over, until there was enough to read.",
        "Traces that had been useless for almost twenty years could now speak."]),
    (stage("lab", "How sure is a DNA match?", "Odds against chance: enormous", "Far stronger than a lie detector"), [
        "When such a profile matches, the chance that it belongs to some other, unrelated person is extremely small.",
        "It is a very different thing from a lie detector."]),
    (stage("lab", "Washington State Patrol lab", "Forensic scientist Beverly Himick", "Opal Mills", "Marcia Chapman", "Cynthia Hinds"), [
        "At the Washington State Patrol laboratory, forensic scientist Beverly Himick took samples saved from three of the women found in August 1982.",
        "Opal Mills. Marcia Chapman. Cynthia Hinds.",
        "Then she compared them with the gauze from 1987."]),
    (big(["September 2001:", "a match."], "lab", 1, 150), [
        "On September the fourth, 2001, she had her answer. It was him.",
        "A fourth woman, Carol Christensen, was soon added."]),
    (stage("desk", "After 19 years", "A detective who stayed", "Tom Jensen"), [
        "For Tom Jensen, who had kept the files through the empty years, it was the answer to nearly two decades of work."]),
    (stage("garage", "The paint", "Tiny spheres on the clothing", "A specialist: Skip Palenik", "A paint used at Kenworth"), [
        "There was more. Many victims had no usable DNA. But on their clothing were tiny round drops of paint, almost too small to see.",
        "A specialist named Skip Palenik studied them.",
        "They matched a spray paint used at the Kenworth factory, at the very time those women died."]),
    (stage("lab", "Evidence you cannot see", "Smaller than dust", "Carried home on clothes"), [
        "He carried his workplace with him without knowing it. The paint mist from his job had travelled from the factory to his victims."]),
    (stage("arrest", "November 30, 2001", "Leaving work in Renton", "Arrested"), [
        "On November the thirtieth, 2001, Ridgway walked out of the factory at the end of his shift.",
        "Detectives were waiting."]),
    (stage("phone", "Calls to families", "News after 19 years", "Relief and grief together"), [
        "For many families, the news brought relief and grief at the same moment."]),
    (S("photo", img="mug01", side=["2001", "Booking photograph", "Charged with", "four murders"]), [
        "He was charged with four murders. Three more were added after the paint was identified."]),
    (big(["Seven charges.", "Dozens of families", "without answers."], "court", 2, 90), [
        "Prosecutors planned to ask for the death penalty.",
        "But seven charges left dozens of families with nothing. Many did not even know where their daughters were."]),
]

C5 = [
    (S("chapter", n=6, title="The deal", sub="2003: the truth for a life", bg="courthouse"), [
        "Part six. The deal."]),
    (stage("court", "2003", "His lawyers make an offer", "Spare his life", "He will tell everything"), [
        "In 2003, his lawyers made an offer. Spare his life, and he would tell what he had done, and show where the missing were."]),
    (stage("court", "Secret talks", "Lawyers Anthony Savage and Mark Prothero", "Months of discussion"), [
        "His lawyers, Anthony Savage and Mark Prothero, carried the offer to the prosecutor."]),
    (stage("desk", "The prosecutor’s choice", "Norm Maleng", "Punishment or answers?"), [
        "The county prosecutor, Norm Maleng, faced a terrible choice.",
        "Seek his death for seven murders, or let him live and learn the truth about dozens more."]),
    (stage("desk", "What a trial could prove", "Seven counts, at most", "Doubt about all the rest"), [
        "Maleng said that they could go to trial with seven counts, and that was all they could ever hope to solve.",
        "Whatever the result, there would be lasting doubt about all the others."]),
    (S("quote", paint="court", text="The mercy provided by today's resolution is directed not at Ridgway, but toward the families who have suffered so much.", who="Prosecutor Norm Maleng, 2003"), [
        "He chose the truth. He said that Ridgway did not deserve mercy.",
        "The mercy provided by today's resolution is directed not at Ridgway, but toward the families who have suffered so much."]),
    (stage("forest", "Five months of interviews", "Videotaped confessions", "Led detectives into the woods", "Remains recovered"), [
        "For about five months, detectives questioned him on videotape.",
        "In chains, he led them into the woods.",
        "Remains that had been missing for twenty years were found. Among them was Marie Malvar, whose family had pointed at his house."]),
    (stage("desk", "Listening to him", "Flat voice, few feelings", "He could not remember their faces or names"), [
        "Detectives Tom Jensen, Sue Peters and Randy Mullinax heard it day after day.",
        "He often could not remember the names of the women, or their faces, though he could remember places."]),
    (stage("database", "What he said", "48 confessions accepted", "42 were on the police list", "Later he claimed 71"), [
        "Of the forty-eight murders in the agreement, forty-two were already on the police list. Others nobody had linked to him.",
        "He first gave a number of sixty-five. Later he claimed seventy-one."]),
    (stage("court", "November 5, 2003", "Guilty, 48 times"), [
        "On November the fifth, 2003, he stood in court and pleaded guilty to forty-eight murders."]),
    (S("quote", paint="court", text="I killed so many women I have a hard time keeping them straight.", who="From Ridgway's written statement, 2003"), [
        "In a written statement, he said this.",
        "I killed so many women I have a hard time keeping them straight."]),
    (stage("court", "December 18, 2003", "Families speak for hours", "He barely reacts"), [
        "At his sentencing, the families spoke, one after another. Some shouted. Some wept.",
        "Ridgway sat almost without expression."]),
    (S("quote", paint="court", text="There are people here that hate you. I'm not one of them... You are forgiven, sir.", who="Robert Rule, father of 16 year old Linda Rule"), [
        "Then Robert Rule stepped forward. His daughter Linda had been sixteen.",
        "He said, there are people here who hate you. I'm not one of them. You are forgiven, sir."]),
    (stage("court", "Two answers to pain", "Anger", "Forgiveness"), [
        "Not every family felt that way, and no one had to. Each of them was answering a loss that could not be repaired."]),
    (big(["For the first time,", "he cried."], "court", 1, 120), [
        "For the first time that day, Ridgway broke down and wept."]),
    (S("counter", items=[[48, "life sentences"], [480, "extra years"]], paint="cell"), [
        "Judge Richard Jones gave him forty-eight life sentences, one after another, with no parole.",
        "And four hundred and eighty more years for tampering with evidence."]),
    (stage("forest", "2011", "Rebecca Marrero, 20", "A 49th life sentence"), [
        "In 2011, the remains of Rebecca Marrero, missing since 1982, were identified. He pleaded guilty again. It was his forty-ninth conviction."]),
    (stage("forest", "Still being found", "2005: a hiker", "Tracy Winston, 19"), [
        "The forest kept giving back. In 2005, a man hiking found the skull of Tracy Winston, who had vanished from a shopping mall at nineteen."]),
    (stage("lab", "Names returned", "2023: Lori Anne Razpotnik, 15", "2024: Tammie Liles"), [
        "For years, some victims had no names at all.",
        "In 2023, DNA identified one of them as Lori Anne Razpotnik, a fifteen year old runaway.",
        "In early 2024, another was identified by the family name Liles."]),
    (stage("prison", "Today", "Washington State Penitentiary", "2024: briefly moved to help a search"), [
        "Ridgway is held at the Washington State Penitentiary in Walla Walla.",
        "In 2024 he was moved for a few days to help search for more remains.",
        "He has claimed far more victims than the courts could prove, and a former sheriff has called him a man who cannot tell truth from lie."]),
    (stage("database", "What it changed", "Keep the evidence", "Do not trust a lie detector", "Every missing person counts"), [
        "The case left three lessons.",
        "Keep the evidence, even when you cannot test it yet.",
        "Never clear a suspect because a machine says so.",
        "And treat every missing person as someone who matters."]),
    (stage("wall", "The debate", "Did the deal serve justice?", "Answers for families", "Life for a man who killed dozens"), [
        "And one question stays open. Was it right to let him live?",
        "Some say the worst crimes deserve the worst sentence. Others say that families had a right to know where their daughters were."]),
    (big(["A swab waited", "14 years.", "Families waited", "longer."], "freezer", 3, 90), [
        "A small square of gauze waited fourteen years in the cold.",
        "Many families waited far longer."]),
    (stage("river", "Remember them", "Wendy Coffield", "Debra Bonner", "Marcia Chapman", "Cynthia Hinds", "Opal Mills"), [
        "So remember the women, not the river, and not the man.",
        "Wendy Coffield. Debra Bonner. Marcia Chapman. Cynthia Hinds. Opal Mills. Marie Malvar.",
        "And many more, who deserved to be looked for."]),
]

CHAPTERS = [C1, C2, C3, C4, C5]
