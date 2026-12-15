"""Case 004: Ted Bundy. Each scene is (animation, narration lines). Facts come from the case files."""

def S(k, **kw):
    return {"k": k, **kw}

def source(i, pub):
    return S("source", id=i, pub=pub)

def stage(paint, title, *chips):
    return S("stage", paint=paint, title=title, chips=list(chips))

def big(lines, paint, red=1, size=120):
    return S("big", lines=lines, paint=paint, red=red, size=size)

E, M = "extra/", "../media/"
IMAGES = {
    "head": M + "01_Ted_Bundy_headshot.jpg", "hagmaier": M + "02_Bundy_Hagmaier.jpg",
    "walkway": M + "04_Caryn_campbell_ted_bundy.jpg", "dental": M + "05_Dental_evidence_ted_bundy.jpeg",
    "wanted": M + "06_FBI-360-Ted_Bundy_FBI_10_most_wanted_photo.jpg", "kit": M + "07_FH000036.jpg",
    "hawkins": M + "08_Georgann_Hawkins_Ted_Bundy_June_1974.png",
    "leach": M + "09_Kimberly_Diane_Leach_Tampa_Tribune_22_February_1978.jpg",
    "aime": M + "10_Laura_Ann_Aime_Mt._Pleasant_Pyramid_Newspaper_Archives_December_5_1974.jpg",
    **{n: E + n + ".jpg" for n in ["seattle", "campus", "sammamish", "saltlake", "aspen", "courthouse", "tallahassee", "prison"]},
}
OUT = "Ted_Bundy_full_documentary.mp4"
TITLE = "Ted Bundy"
PAGE = "render4.html"
MAPS = {}
FALLBACK = {"campus": "seattle", "sammamish": "seattle", "saltlake": "seattle", "aspen": "courthouse", "courthouse": "seattle",
            "tallahassee": "seattle", "prison": "seattle", "seattle": "wanted"}

KEYS = """Bundy Ted police murder murders Seattle Washington Utah Colorado Florida Volkswagen Beetle DaRonch Keppel arrest
escaped jail court guilty death confessed witness Sammamish Chi Omega""".split()

C1 = [
    (stage("lake", "July 1974"), [
        "July 1974. A warm Sunday at a crowded lake outside Seattle.",
        "Thousands of people are there to swim and picnic in the sun."]),
    (big(["“My name", "is Ted.”"], "lake", 1, 150), [
        "A polite young man with his arm in a sling walks up to a woman.",
        "He says his name is Ted, and he asks for help with his sailboat."]),
    (stage("beetle", "That afternoon", "Two women vanish", "Hours apart", "In broad daylight"), [
        "By the end of that day, two young women had vanished from the park.",
        "Hours apart, in front of thousands of people."]),
    (S("counter", items=[[30, "murders confessed"], [7, "states"], [2, "jail escapes"]], paint="wall"), [
        "Years later, the man confessed to thirty murders.",
        "In seven states.",
        "And along the way, he escaped from custody twice."]),
    (S("photo", img="wanted", side=["FBI", "Ten Most Wanted", "1978"], stamps=["WANTED"]), [
        "By 1978, his face was on the list of the ten most wanted fugitives in America."]),
    (stage("suburb", "He did not look the part", "Studied psychology", "Law student", "Political campaign worker", "Crisis line volunteer"), [
        "What shocked people most was who he was.",
        "A graduate in psychology. A law student. A worker on political campaigns.",
        "He had even answered calls on a crisis line for people in despair."]),
    (S("chapter", n="CASE FILE 004", title="Ted Bundy", sub="Washington · Utah · Colorado · Florida", bg="seattle"), [
        "This is the case of Theodore Robert Bundy."]),
    (stage("wall", "How was he missed?", "His name reached police early", "States did not share records", "Two escapes"), [
        "And it is also the story of how he was missed.",
        "His name reached the police early. Police in different states did not share what they knew.",
        "And when he was finally locked up, he got out."]),
    (S("chapter", n=1, title="The charming student", sub="Who was Ted Bundy?", bg="campus"), [
        "Part one. The charming student."]),
    (stage("suburb", "A family secret", "Born 1946, Burlington, Vermont", "Raised as his mother’s brother", "Moved to Tacoma, 1950"), [
        "Theodore Robert Cowell was born on November the twenty-fourth, 1946, in Burlington, Vermont.",
        "His mother, Louise, was not married. To avoid shame, her parents raised the boy as their own son.",
        "He was told that his mother was his older sister.",
        "In 1950, Louise moved with him to Tacoma, Washington. She married Johnny Bundy, and Ted took his name."]),
    (stage("suburb", "A boy who kept apart", "Teased at school", "A keen skier with stolen gear", "Arrested as a teenager"), [
        "Johnny Bundy worked as a hospital cook. The couple had four more children, but Ted stayed distant from him.",
        "He later said that he never understood what made people want to be friends.",
        "In high school he was arrested at least twice, on suspicion of burglary and car theft. The record was later cleared, as was usual for a juvenile."]),
    (big(["The secret", "came out later"], "desk", 1, 120), [
        "As a young man he discovered the truth about his birth.",
        "Those who have studied him believe it left him with deep resentment."]),
    (stage("desk", "On paper, a success", "University of Washington", "Psychology degree, 1972", "Aide on the governor’s campaign"), [
        "On paper, he was a success.",
        "He graduated from the University of Washington with a degree in psychology in 1972.",
        "That same year he worked on the campaign to re-elect the governor of Washington, Daniel Evans."]),
    (stage("desk", "A rising young man", "Assistant to the state party chairman", "“A believer in the system”", "Accepted to law school"), [
        "Afterwards he became an assistant to the chairman of the state Republican Party.",
        "His boss described him as smart, aggressive and a believer in the system.",
        "His exam scores for law school were average. Strong letters from important people got him in."]),
    (stage("phone", "The crisis clinic", "Night shifts", "Beside Ann Rule, later an author", "She saw a kind friend"), [
        "At the Seattle crisis clinic he worked night shifts.",
        "Beside him sat a woman named Ann Rule, who later became a famous crime writer.",
        "She thought of him as a gentle and caring friend."]),
    (stage("window", "The hidden side", "Shoplifting", "Spying through windows", "Heavy drinking"), [
        "But there was another side.",
        "He stole from shops. He spied through windows. He drank heavily."]),
    (stage("desk", "A broken relationship", "A college girlfriend left him in 1968", "Long dark hair, parted in the middle"), [
        "In 1968, a young woman he was in love with ended their relationship.",
        "She wore her long dark hair parted in the middle. Many of the women he later attacked looked much like her."]),
    (stage("phone", "Two lives at once", "Elizabeth Kloepfer and her young daughter", "The old girlfriend returns in 1973", "January 1974: he cuts her off"), [
        "In 1969 he met Elizabeth Kloepfer, a secretary and single mother, and became part of her household.",
        "In 1973, his old girlfriend came back into his life, now impressed by him. They spoke of marriage. Neither woman knew about the other.",
        "Then in January 1974, without a word, he stopped answering her. That same month, the attacks began."]),
    (stage("suburb", "A different time", "Students hitchhiked", "Doors left unlocked", "Police files stayed local"), [
        "The early nineteen seventies were a trusting time.",
        "Students hitchhiked. Doors were often left unlocked. A polite stranger in a sweater seemed like one of them.",
        "And police work was local. A detective in one state had no easy way to know what was happening in another."]),
]

C2 = [
    (S("chapter", n=2, title="The Northwest", sub="January to July 1974", bg="seattle"), [
        "Part two. The Northwest."]),
    (stage("window", "January 4, 1974", "A basement room near the university", "A woman is badly hurt and survives"), [
        "In January 1974, a young university student was attacked while she slept in a basement room in Seattle.",
        "She survived, with lasting injuries."]),
    (stage("suburb", "Lynda Ann Healy, 21", "Student and radio announcer", "Vanished from her bedroom"), [
        "Less than a month later, Lynda Ann Healy, a student who read the weather report on the radio, vanished from her own bedroom.",
        "Investigators found blood on her bed."]),
    (stage("desk", "A city grows afraid", "About one woman a month", "No bodies, almost no evidence", "Hitchhiking drops sharply"), [
        "At first there was almost nothing to go on. No bodies, and very little evidence.",
        "Newspapers printed the faces of the missing. Young women stopped hitchhiking."]),
    (stage("wall", "One after another", "Donna Manson, 19", "Susan Rancourt, 18", "Roberta Parks", "Brenda Ball, 22"), [
        "Then young women began to disappear, one after another.",
        "Donna Manson, in March, at her college in Olympia.",
        "Susan Rancourt, in April, in Ellensburg.",
        "Roberta Parks, in May, in Oregon. Brenda Ball, on the first of June."]),
    (S("photo", img="hawkins", side=["Georgann Hawkins", "Eighteen", "June 11, 1974"]), [
        "On June the eleventh, eighteen year old Georgann Hawkins was walking along a brightly lit alley near her university.",
        "It was a short walk that she knew well. She never arrived."]),
    (stage("sling", "The man on crutches", "A leg cast and a briefcase", "He asked for help to his car"), [
        "Detectives searched that alley on their hands and knees, and found nothing.",
        "Then witnesses came forward. They had seen a man on crutches, asking for help to carry his briefcase to a light brown Volkswagen."]),
    (stage("sling", "The trick", "A sling or a cast", "A polite request for help", "A tan Volkswagen Beetle"), [
        "He had a method, and it depended on kindness.",
        "He wore a sling or a cast, or walked on crutches, and asked for a little help.",
        "Then he led the person to his car, a tan Volkswagen Beetle."]),
    (stage("desk", "Working beside the hunters", "Crime prevention job", "A rape prevention leaflet", "A state office that helped search"), [
        "While this was happening, he worked in Olympia for a crime prevention committee, and even wrote a leaflet telling women how to protect themselves.",
        "Later he worked at a state emergency office that was helping to search for the missing women."]),
    (S("photo", img="sammamish", cap=["Lake Sammamish State Park", "Washington"]), [
        "On July the fourteenth, he went to Lake Sammamish State Park, where about forty thousand people had gathered."]),
    (stage("sling", "July 14, 1974", "Several women say no", "Janice Ott, 23", "Denise Naslund, 19"), [
        "He wore white tennis clothes and a sling.",
        "Several women turned him down.",
        "Janice Ott, who was twenty-three, agreed to help. So did nineteen year old Denise Naslund, hours later.",
        "Neither came back."]),
    (stage("forest", "September 1974", "Remains found near Issaquah"), [
        "About two months later, their remains were found in wooded hills near the town of Issaquah."]),
    (stage("forest", "Taylor Mountain", "Found months later", "Four more victims"), [
        "Six months later, forestry students came across more remains on Taylor Mountain, a place where Bundy liked to hike.",
        "They belonged to four of the missing women."]),
    (big(["Police now had", "a name and a car:", "Ted. A Beetle."], "beetle", 2, 100), [
        "But the detectives now had something.",
        "Witnesses had heard a name, Ted, and seen a car, a Volkswagen Beetle."]),
    (stage("desk", "Thousands of leads", "Detectives Robert Keppel and Roger Dunn", "More than 3,000 tips"), [
        "Detectives Robert Keppel and Roger Dunn of King County were buried in leads.",
        "Thousands of tips came in, about men called Ted and about Volkswagens."]),
    (stage("database", "A primitive computer", "A county payroll machine", "Lists compared by hand and machine", "26 names on four lists"), [
        "The detectives tried something new for the time. They fed their lists into the county's payroll computer.",
        "Out of thousands of names, twenty-six appeared on four different lists. One of them was Bundy."]),
    (stage("phone", "His name came in", "His girlfriend, Elizabeth Kloepfer", "A former professor", "A coworker", "Ann Rule"), [
        "And among those tips, the name Ted Bundy came up again and again.",
        "His own girlfriend, Elizabeth Kloepfer, called the police more than once.",
        "A former professor, a coworker, and his friend Ann Rule also passed on his name."]),
    (big(["No criminal record.", "His file", "was set aside."], "desk", 2, 100), [
        "Police had to choose which tips to follow first. They began with men who had arrest records.",
        "Bundy was a clean cut student with no record. His file was set aside.",
        "By the time it mattered, he had left the state."]),
]

C3 = [
    (S("chapter", n=3, title="Utah and Colorado", sub="September 1974 to June 1975", bg="saltlake"), [
        "Part three. Utah and Colorado."]),
    (stage("suburb", "Salt Lake City", "Law school, September 1974", "Disappearances stop in Washington", "They begin in Utah"), [
        "In September 1974, Bundy moved to Salt Lake City to study law at the University of Utah.",
        "The disappearances in Washington stopped. Soon, very similar ones began in Utah."]),
    (stage("desk", "The law student", "He found the classes beyond him", "A second life after dark"), [
        "Law school went badly. He later said the other students had an ability that he did not.",
        "He called Elizabeth back in Seattle often, while dating other women in Utah."]),
    (stage("forest", "October 1974", "Nancy Wilcox, 16", "Melissa Smith, 17", "Laura Aime, 17"), [
        "Nancy Wilcox, sixteen, disappeared.",
        "Then Melissa Smith, seventeen, the daughter of a police chief.",
        "Then Laura Aime, also seventeen, on the last night of October."]),
    (S("photo", img="aime", side=["Laura Aime", "A newspaper picture", "December 1974"]), [
        "Her picture appeared in local newspapers as her family searched for her."]),
    (source("bbc_dna", "BBC NEWS  ·  2026"), [
        "Bundy would confess to both killings. But it was not until 2026 that DNA testing confirmed that Laura Aime and Melissa Smith were among his victims."]),
    (stage("badge", "November 8, 1974", "A shopping mall in Murray", "“Officer Roseland”", "Carol DaRonch, 18"), [
        "On November the eighth, at a shopping mall in Murray, Utah, a man approached eighteen year old Carol DaRonch.",
        "He said he was a police officer, Officer Roseland, and that someone had broken into her car.",
        "He persuaded her to come with him to the police station."]),
    (stage("beetle", "Something was wrong", "He drove the wrong way", "A handcuff on one wrist"), [
        "But he drove away from the station.",
        "He stopped, and snapped a handcuff onto one of her wrists."]),
    (big(["She fought,", "opened the door,", "and jumped."], "beetle", 2, 110), [
        "Carol DaRonch fought with everything she had.",
        "She got the door open, and threw herself out of the car. She was alive.",
        "Her escape would become the most important moment of the case."]),
    (stage("forest", "The same night", "Debra Kent, 17", "A school in Bountiful", "A small handcuff key"), [
        "He did not go home. That same night he drove north to Bountiful, where seventeen year old Debra Kent disappeared from a school.",
        "In the school parking lot, police found a small handcuff key.",
        "It fitted the handcuff on Carol DaRonch's wrist."]),
    (stage("phone", "She calls again", "November: Kloepfer phones Seattle police", "December: she phones Utah", "No hard evidence yet"), [
        "In Seattle, Elizabeth Kloepfer read about the missing women near Salt Lake City, and called the police again. Then she called Utah.",
        "Bundy's name went on another list. There was still no evidence to hold him."]),
    (stage("wall", "1975: across the mountains", "Colorado", "Idaho", "Young women and a 12 year old girl"), [
        "In early 1975, the disappearances reached the ski towns of Colorado, and crossed into Idaho.",
        "Among the victims were Julie Cunningham, Denise Oliverson, Melanie Cooley, and Lynette Culver, who was only twelve."]),
    (S("photo", img="walkway", side=["Wildwood Lodge", "Snowmass Village", "Colorado"]), [
        "In January 1975, a young nurse named Caryn Campbell was on holiday at this lodge in Snowmass Village.",
        "She walked along this open walkway to fetch something from her room. She never reached it."]),
    (big(["Three states.", "Three police forces.", "No shared picture."], "wall", 2, 100), [
        "Three states now had missing and murdered women.",
        "Each police force saw its own piece. No one yet saw the whole picture."]),
    (S("chapter", n=4, title="The traffic stop", sub="August 1975", bg="saltlake"), [
        "Part four. The traffic stop."]),
    (stage("beetle", "2:30 a.m., August 16, 1975", "Sergeant Bob Hayward", "A tan Beetle in a quiet street"), [
        "Early one morning in August 1975, Sergeant Bob Hayward of the Utah Highway Patrol noticed a tan Beetle on a quiet street.",
        "He followed it. The driver tried to get away, and then stopped."]),
    (stage("beetle", "Inside the car", "Front passenger seat removed", "Handcuffs", "Ski mask", "Crowbar and ice pick"), [
        "The front passenger seat had been taken out.",
        "In the car were handcuffs, a ski mask, a mask made from pantyhose, a crowbar, an ice pick and rubbish bags."]),
    (stage("desk", "His explanations", "“The ski mask is for skiing”", "Handcuffs “found in a bin”", "Released"), [
        "He had an answer for everything. The ski mask was for skiing. He said he had found the handcuffs in a rubbish bin.",
        "At first, there was not enough to keep him. But Detective Jerry Thompson remembered a tan Volkswagen, and a woman who got away."]),
    (S("photo", img="kit", side=["The kit", "found in his car", "Photo by author", "Kevin Sullivan"]), [
        "These are the items, photographed many years later by an author who wrote about the case."]),
    (stage("desk", "His apartment", "A Colorado ski guide, one hotel marked", "A leaflet for a school play in Bountiful", "Crutches and plaster, his girlfriend says"), [
        "In his apartment, police found a guide to Colorado ski resorts, with a mark beside the lodge where Caryn Campbell vanished.",
        "They also found a leaflet for the school play in Bountiful, the night Debra Kent disappeared.",
        "Elizabeth told them she had once found crutches and a bag of plaster among his things."]),
    (stage("wall", "Now the pieces fit", "Jerry Thompson, Utah", "Robert Keppel, Washington", "Mike Fisher, Colorado", "Fuel receipts"), [
        "Now detectives began to talk. Jerry Thompson in Utah, Keppel in Washington, and Mike Fisher in Colorado compared their notes.",
        "Receipts from his petrol card showed where he had been, and when.",
        "The dates and towns matched the disappearances."]),
    (stage("lab", "The car gives him away", "Police seize the Beetle", "FBI laboratory", "Hairs match three women"), [
        "He sold the Beetle. Police seized it, and the FBI took it apart.",
        "Inside were hairs that matched three women who had never met each other. An FBI specialist called it a coincidence of mind boggling rarity."]),
    (stage("lineup", "October 2, 1975", "A police lineup", "Carol DaRonch points to him"), [
        "In October, Carol DaRonch stood in front of a police lineup, and picked him out."]),
    (big(["Guilty of", "kidnapping.", "March 1976"], "court", 2, 120), [
        "In March 1976, he was convicted of kidnapping her, and sentenced to between one and fifteen years.",
        "Colorado then charged him with the murder of Caryn Campbell."]),
]

C4 = [
    (S("chapter", n=5, title="Two escapes", sub="Colorado, 1977", bg="aspen"), [
        "Part five. Two escapes."]),
    (stage("court", "Aspen, 1977", "He acts as his own lawyer", "No shackles", "A law library upstairs"), [
        "In 1977, he was taken to Aspen, Colorado, to face the murder charge.",
        "He chose to act as his own lawyer. Because of that, he was allowed to move about without shackles.",
        "During a break, he was left in a law library on the second floor of the courthouse."]),
    (stage("jump", "June 7, 1977", "An open window", "A jump of about 25 feet"), [
        "On June the seventh, he opened a window, and jumped.",
        "It was about twenty-five feet to the ground. He hurt his ankle, and ran."]),
    (stage("forest", "Lost on the mountain", "He breaks into a cabin", "He loses the trail", "He breaks into a trailer"), [
        "He broke into a cabin on Aspen Mountain and took food, clothes and a rifle.",
        "Then he lost his way, and wandered for days, missing the trails that could have led him out."]),
    (stage("forest", "Six days in the mountains", "Searchers and roadblocks", "Caught in a stolen car"), [
        "For six days, searchers hunted for him in the mountains.",
        "Cold, hungry and limping, he was caught driving a stolen car back into Aspen."]),
    (stage("cell", "Glenwood Springs jail", "He loses more than 30 pounds", "A smuggled hacksaw blade"), [
        "He was moved to a jail in the town of Glenwood Springs.",
        "He ate little, and lost more than thirty pounds.",
        "With a smuggled hacksaw blade, he cut a small square in the ceiling, around a light."]),
    (stage("cell", "Warnings ignored", "A floor plan of the jail", "500 dollars smuggled in", "Noises in the ceiling"), [
        "He had a plan of the building, and five hundred dollars that visitors had slipped to him.",
        "An informant reported movement in the ceiling at night. Nobody investigated."]),
    (stage("ceiling", "December 30, 1977", "Through the ceiling", "Into the jailer’s home", "Out of the front door"), [
        "On the night of December the thirtieth, he squeezed up into the space above.",
        "He crawled until he was over the jailer's own apartment, and waited for the jailer to go out.",
        "Then he dropped down, changed into ordinary clothes, and walked out of the front door."]),
    (big(["He was not missed", "for 17 hours."], "cell", 1, 110), [
        "He had piled books under his blanket to look like a sleeping man.",
        "Nobody noticed he was gone for seventeen hours."]),
    (stage("wall", "A head start", "Chicago", "Ann Arbor", "Atlanta", "Tallahassee, Florida"), [
        "By then he was far away. He travelled by air and road and rail, through Chicago, Ann Arbor and Atlanta.",
        "In early January 1978, he arrived in Tallahassee, Florida, and called himself Chris Hagen."]),
    (stage("suburb", "A new name", "A rented room near the university", "He says he meant to stay quiet", "Stealing wallets"), [
        "He later said he had meant to find work and live quietly. But a job required identification, and he had none.",
        "He went back to stealing."]),
    (S("chapter", n=6, title="Florida", sub="January and February 1978", bg="tallahassee"), [
        "Part six. Florida."]),
    (stage("window", "3 a.m., January 15, 1978", "Chi Omega sorority house", "A broken door lock"), [
        "Two weeks after his escape, in the middle of the night, he entered the Chi Omega sorority house near Florida State University.",
        "A lock on a back door did not work."]),
    (big(["Four women attacked", "in about", "15 minutes"], "suburb", 2, 100), [
        "In about fifteen minutes, he attacked four young women as they slept.",
        "Margaret Bowman, twenty-one, and Lisa Levy, twenty, were killed.",
        "Karen Chandler and Kathy Kleiner survived, with terrible injuries."]),
    (stage("suburb", "A witness", "Nita Neary", "She saw a man leave by the front door"), [
        "As he left, another student, Nita Neary, was coming home. She saw a man holding a club go out of the front door."]),
    (stage("suburb", "A few streets away", "Cheryl Thomas survives", "Neighbors hear the noise"), [
        "A few streets away, the same night, he broke into the apartment of a dance student, Cheryl Thomas, and badly injured her.",
        "Neighbors heard the noise, and he fled. She survived."]),
    (stage("desk", "Thirty witnesses, no alarm", "Under 15 minutes", "Headlights may have saved two lives"), [
        "More than thirty people were within earshot inside the sorority house. None of them heard the attacks.",
        "One survivor, Kathy Kleiner, later said the headlights of a car lit up her room, and frightened the attacker away."]),
    (S("photo", img="leach", side=["Kimberly Leach", "Twelve years old", "Tampa Tribune", "February 1978"]), [
        "Three weeks later, on February the ninth, a twelve year old girl named Kimberly Leach disappeared from her school in Lake City.",
        "She was his last victim."]),
    (stage("forest", "Seven weeks of searching", "Found near Suwannee River State Park"), [
        "Searchers looked for seven weeks before they found her body, in an old animal shed near a state park."]),
    (stage("beetle", "1:30 a.m., February 15, 1978", "Officer David Lee, Pensacola", "A stolen Beetle"), [
        "Six days later, in Pensacola, Officer David Lee checked the licence plate of an orange Volkswagen.",
        "The car was stolen."]),
    (stage("arrest", "A struggle", "Two warning shots", "He is pinned down and arrested"), [
        "When Lee tried to arrest him, the man kicked his legs from under him and ran.",
        "The officer fired warning shots, caught him, and after a fight for the gun, held him down."]),
    (S("quote", paint="cell", text="I wish you had killed me.", who="Bundy to a Pensacola officer after his arrest"), [
        "For two days he would not say who he was.",
        "When he did, he told a detective, I wish you had killed me."]),
]

C5 = [
    (S("chapter", n=7, title="On trial", sub="Miami 1979, Orlando 1980", bg="courthouse"), [
        "Part seven. On trial."]),
    (stage("tv", "Miami, June 1979", "Shown on national television", "He questions witnesses himself"), [
        "His trial for the sorority house murders was moved to Miami, because of the publicity.",
        "It was one of the first murder trials to be shown on television across the country.",
        "Bundy had lawyers, but he insisted on taking part himself, and questioned witnesses."]),
    (stage("court", "A deal refused", "Offer: plead guilty, avoid death", "He accepts, then refuses"), [
        "Before the trial, there had been a chance to save his own life. He could plead guilty and receive seventy-five years.",
        "At the last moment he refused. One of his lawyers said he could not stand up in front of the world and say that he was guilty."]),
    (S("photo", img="dental", side=["Dental evidence", "Dr. Richard Souviron", "Shown to the court"]), [
        "There were no fingerprints to place him in the bedrooms.",
        "Instead, a dentist, Dr. Richard Souviron, compared bite marks on one victim with a cast of Bundy's crooked teeth.",
        "He told the jury they matched."]),
    (big(["A warning", "for later:", "bite marks are weak"], "court", 2, 100), [
        "That evidence helped convict him, together with the eyewitness.",
        "But decades later, scientific reviews found that matching bite marks on skin is not reliable. Other people have been wrongly convicted with it."]),
    (stage("court", "July 24, 1979", "Under seven hours of deliberation", "Guilty on all counts", "Two death sentences"), [
        "On July the twenty-fourth, after less than seven hours, the jury found him guilty of two murders and three attempted murders.",
        "He received two death sentences."]),
    (S("quote", paint="court", text="Take care of yourself, young man... It's a tragedy for this court to see such a total waste of humanity.", who="Judge Edward Cowart, at sentencing, 1979"), [
        "The judge, Edward Cowart, then said something people still remember.",
        "Take care of yourself, young man. It is a tragedy for this court to see such a total waste of humanity."]),
    (stage("lab", "Orlando, 1980", "Fibers from his jacket", "Matched the van and her clothes", "Witnesses at the school"), [
        "In 1980, a jury in Orlando heard the case of Kimberly Leach.",
        "Fibers from his jacket matched fibers in a stolen van and on her clothing.",
        "Witnesses had seen him leading her to that van.",
        "He was convicted, and received a third death sentence."]),
    (stage("court", "February 1980", "A third death sentence", "“Tell the jury they were wrong!”"), [
        "As that sentence was read, he reportedly stood up and shouted, tell the jury they were wrong."]),
    (stage("court", "A wedding in court", "Carole Ann Boone", "Proposal from the witness stand", "A daughter is born in 1982"), [
        "During that trial came a strange scene.",
        "He called a supporter, Carole Ann Boone, to the witness stand, and proposed to her. Under an old Florida rule, that counted as a marriage.",
        "They later had a daughter, and divorced."]),
    (S("chapter", n=8, title="The last days", sub="1980 to 1989", bg="prison"), [
        "Part eight. The last days."]),
    (stage("cell", "Death row", "Years of appeals", "He says he is innocent"), [
        "For almost ten years, he filed appeals, and said he was innocent."]),
    (stage("cell", "Plans to escape again", "1984: hacksaw blades found", "A window bar already sawn through"), [
        "He had not given up on escaping. In 1984, guards found hacksaw blades in his cell, and a window bar that had been cut and glued back."]),
    (stage("desk", "A strange consultant", "Washington detectives visit", "He offers ideas about another killer"), [
        "While he waited, Detective Keppel came to see him about another series of murders, near Seattle.",
        "Bundy offered his ideas on how that killer might think. That other case is the Green River Killer."]),
    (S("photo", img="hagmaier", side=["Death row, 1989", "With FBI agent", "Bill Hagmaier"]), [
        "Then, with his execution only days away, he began to confess.",
        "He spoke with Keppel, and with an FBI agent, Bill Hagmaier."]),
    (big(["Confessions", "to buy", "more time"], "cell", 2, 130), [
        "He hoped that giving answers slowly would delay the sentence."]),
    (source("bbc_30", "BBC NEWS  ·  2026"), [
        "He confessed to thirty murders in seven states, and pointed to places no one had known about.",
        "Some investigators believe the true number was higher."]),
    (stage("desk", "Families say no", "Asked to support a delay", "“They didn’t need his confession”"), [
        "His supporters asked the families of victims to request a delay, so that he could say more. Every family refused.",
        "As one of his own lawyers wrote, the families already believed that Ted had killed them. They did not need his confession."]),
    (big(["It did not", "delay a thing."], "court", 1, 130), [
        "The plan failed."]),
    (stage("prison", "January 24, 1989", "Florida State Prison", "Pronounced dead at 7:16 a.m."), [
        "On January the twenty-fourth, 1989, shortly after seven in the morning, Ted Bundy was executed in the electric chair.",
        "Across the road, a crowd of several hundred people cheered."]),
    (stage("database", "What changed", "1985: the FBI’s ViCAP database", "Crimes compared across states"), [
        "The case changed American policing.",
        "Police in four states had not seen that they were hunting one man.",
        "In 1985, the FBI created a national program, called ViCAP, to compare violent crimes across state lines."]),
    (stage("desk", "Lessons", "Listen to people close to a suspect", "Secure the courtroom and the jail", "Test forensic science"), [
        "It left other lessons too. Listen when people close to a suspect speak up.",
        "Guard a dangerous prisoner, even one who is his own lawyer.",
        "And test forensic science before trusting it."]),
    (big(["He looked", "trustworthy.", "That was the weapon."], "suburb", 2, 110), [
        "People remember him as charming. But charm was not a quality to admire. It was the tool he used."]),
    (stage("wall", "Remember them", "Lynda Healy", "Georgann Hawkins", "Janice Ott and Denise Naslund", "Margaret Bowman, Lisa Levy, Kimberly Leach"), [
        "So remember the women, not the man.",
        "Lynda Healy. Georgann Hawkins. Janice Ott. Denise Naslund.",
        "Margaret Bowman. Lisa Levy. Kimberly Leach.",
        "And many more, whose families never stopped waiting."]),
]

CHAPTERS = [C1, C2, C3, C4, C5]

CREDIT_TAIL = ("Case images via Wikimedia Commons; most are public domain. The photo of the items from the car is by Kevin M. Sullivan, "
               "CC BY-SA 3.0. News screenshots: BBC News.\n")
