"""Case 008: John Wayne Gacy. Each scene is (animation, narration lines).
Facts: archival_record.md (Wikipedia, revision 1391223921), TIME (8 Jan 1979), Chicago Sun-Times (24 Jun 2016), Deseret News / AP (10 May 1994),
Crime+Investigation UK (trial article), Cook County Sheriff (29 Nov 2011), WCCO / CBS Minnesota (19 Jul 2017), ABC7 (25 Oct 2021), CBS News (26 Oct 2012).
v2 (2026-12-20): rewritten for attention. Strongest true moment first, one central puzzle (how was he missed for so long?), plain explanations of why each fact matters,
an open question at the end of every chapter, real photographs and documents instead of text cards wherever one exists. Extra facts from the Illinois Supreme Court opinion and the archival record.
No gore: what was done to the victims is said in plain words, never described. The focus is on the victims, the investigation and the trial."""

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
    "mug78": M + "01_John_Wayne_Gacy_1978_mugshot.jpg",
    "exhume": M + "02_8213_West_Sumerdale_exhumations_Frank_Hanes_Chicago_Tribune_December_2.jpg",
    "rivermap": M + "03_Des_Plaines_River.png",
    "diagram": M + "06_John_Gacy_Home_Diagram_Kokomo_Tribune_December_28_1978.jpg",
    "pogo": M + "07_John_Gacy_Pogo_December_1976_Martin_Zielinski.jpg",
    "waterloo67": M + "08_John_Gacy_with_First_Wife_Marlynn_Waterloo_Jaycees_1967.jpg",
    "carter": M + "09_John_Wayne_Gacy_Rosalynn_Carter_1978.jpg",
    "bonnin": M + "10_Michael_Bonnin_John_Wayne_Gacy_June_3_1976._Chicago_Tribune_13_March_1.jpg",
    "crawlsketch": M + "05_Gacycrawlspace.png",
    "unnamed": M + "04_Gacy_victims.jpg",
    **{n: E + n + ".jpg" for n in ["chicagonight", "desplaines", "snowstreet", "greyhound", "riverbridge", "desplainesriver",
                                   "courthouse", "stateville", "waterloo", "lakeshore", "uptown", "menard",
                                   "piest", "piestfamily", "mccoy", "mowery", "mazzara", "parole", "deathcert", "funeral81",
                                   "housesite", "arrestsite", "amirante", "norwood", "butler"]},
}
OUT = "John_Wayne_Gacy_full_documentary.mp4"
TITLE = "The Killer Clown"
MAPS = {}
# used when a location photo could not be downloaded or was deleted (every chain ends at a case photo)
FALLBACK = {"chicagonight": "exhume", "desplaines": "chicagonight", "snowstreet": "chicagonight", "greyhound": "chicagonight",
            "riverbridge": "desplainesriver", "desplainesriver": "rivermap", "courthouse": "chicagonight", "stateville": "mug78",
            "waterloo": "waterloo67", "lakeshore": "chicagonight", "uptown": "chicagonight", "menard": "stateville"}
MONTAGE = ["mug78", "piest", "exhume", "pogo", "carter", "diagram", "funeral81", "bonnin", "piestfamily", "desplainesriver"]
CREDIT_TAIL = "Case photos via Wikimedia Commons: public domain (police photos, 1976-1980 newspaper photos, White House photo, Iowa parole file, 1994 death certificate); Des Plaines River map CC BY-SA 3.0 (Kmusser); present-day site photos CC BY 2.0 (Stephen Hogan). See sources.md.\n"

KEYS = """Gacy Piest Robert Kozenczak Des Plaines Summerdale crawl space Pogo receipt warrant surveillance Rossi Cram Amirante
Rohde Butkovich Szyc Godzik Donnelly Rignall Torf Byers Kunkle Garippo Stateville DNA Bundy Haakenson Alexander Marino guilty death river""".split()

FALLBACK.update({"housesite": "chicagonight", "arrestsite": "chicagonight", "amirante": "chicagonight", "norwood": "chicagonight",
                 "butler": "mug78", "unnamed": "funeral81"})
NOBG = "piest piestfamily mccoy mowery mazzara parole deathcert funeral81 butler amirante arrestsite unnamed".split()
KEYS += "McCoy Mowery Mazzara Bonnin Godzik Hanley Menard Pogo bridge Voorhees Antonucci Genty Schultz Albrecht Hachmeister".split()

C1 = [
    (S("night", date="DECEMBER 11, 1978  ·  AROUND 9:00 PM", cap=["Nisson Pharmacy, Des Plaines", "Robert Piest, 15"], bg="desplaines"), [
        "Monday, December the eleventh, 1978. Des Plaines, a quiet suburb north-west of Chicago.",
        "Inside a pharmacy, a mother is waiting by the counter. It is her birthday, and she has come to drive her fifteen year old son, Robert, home for the family party."]),
    (source("time_hook", "TIME  ·  8 January 1979"), [
        "Robert is working his shift. He looks up, and says something every parent has heard. Mom, wait a minute. I've got to talk to a contractor about a summer job."]),
    (big(["He never", "came back."], 1, 130, "snowstreet"), [
        "He walks out into the cold, and promises he will be right back.",
        "Elizabeth Piest will never see her son alive again."]),
    (S("photo", img="piest", side=["Robert Piest, 15", "Maine West High School", "Chicago Tribune, December 1978"]), [
        "This is Robert Piest. Keep his face in mind, because this whole story begins with him."]),
    (S("photo", img="mug78", side=["John Wayne Gacy", "Des Plaines police photo", "December 1978"]), [
        "The contractor he went to meet was one of the most trusted men in the neighbourhood. He threw summer parties for hundreds of people. He worked for the Democratic Party. He dressed up as a clown to cheer up sick children.",
        "His name was John Wayne Gacy."]),
    (S("counter", items=[[33, "young men and boys"], [29, "buried at his own house"], [4, "pulled from a river"]], bg="chicagonight"), [
        "Within weeks, the world would learn what was under his floor. He would be convicted of thirty-three murders, more than any person in American legal history up to that time.",
        "Twenty-nine of the victims were found buried at his own house. Four more were taken out of a river."]),
    (big(["Not who.", "How?"], 1, 150, "chicagonight"), [
        "Now, this story has a puzzle at the centre, and it is not who did it. Police knew his name within a day.",
        "The puzzle is how. How does a man get reported by survivors, questioned by police, and named by frightened parents, again and again, and stay free for six years?"]),
    (big(["A receipt.", "A smell.", "A confession."], 2, 116), [
        "And then, in just ten days, a handful of suburban detectives broke the case. They did it with three small things. A paper receipt from a photo counter. A smell coming out of a heating vent. And, at the very end, a man who could not stop talking."]),
    (S("chapter", n="CASE FILE 008", title="The Killer Clown", sub="Chicago · 1972 to 1978", bg="chicagonight"), [
        "This is the case of John Wayne Gacy."]),
    (S("chapter", n=1, title="A man people trusted", sub="1942 to 1971", bg="chicagonight"), [
        "Part one. A man people trusted."]),
    (stage("Chicago, Illinois", "Born March 17, 1942", "Second of three children", "The only son"), [
        "John Wayne Gacy was born in Chicago on March the seventeenth, 1942. He was the second of three children, and the only son."]),
    (stage("A hard father", "He drank", "Beat and belittled his son", "Called him dumb and stupid"), [
        "His father drank, and was violent at home. He called his son dumb and stupid, and compared him badly with his sisters.",
        "The boy was overweight, and often ill. He had a heart condition and blackouts, and spent long stretches in hospital. Later in life he said he was never good enough in his father's eyes. Remember that, because it explains something about the man he became. He needed to be liked."]),
    (stage("Starting over", "Las Vegas, 1962", "Business college", "A shoe company in Springfield", "The Jaycees"), [
        "At twenty he drove to Las Vegas, then came home and went to business college.",
        "He sold shoes in Springfield, Illinois, married a co-worker, and threw himself into the Jaycees, a young men's civic club. Gacy volunteered for everything, and gave the club long hours. And he was very good at being liked."]),
    (S("photo", img="waterloo67", cap=["Waterloo Courier, December 1967: Gacy (second from left) at a Jaycees event"]), [
        "In 1966 the couple moved to Waterloo, Iowa, where his father-in-law had bought three fried chicken restaurants. Gacy ran them.",
        "He had a son and a daughter. He was named outstanding vice-president of the local Jaycees. From the outside, it looked like the perfect American life."]),
    (stage("Waterloo, 1968", "A 15-year-old boy reports him", "Gacy pays a worker to beat the boy", "Guilty: ten years"), [
        "Then, in 1968, a fifteen year old boy told his father that Gacy had assaulted him. Gacy was charged.",
        "He paid one of his employees to beat the boy up, to stop him testifying. It did not work. Gacy was sentenced to ten years in prison."]),
    (stage("Doctors' report, 1968", "Antisocial personality", "Unlikely to benefit from treatment", "Likely to clash with society again"), [
        "Two doctors examined him. They warned that he had an antisocial personality, was unlikely to change, and would probably come into conflict with society again and again.",
        "Hold on to that warning. It was written ten years before Robert Piest."]),
    (S("photo", img="parole", cap=["Gacy's Iowa parole file: sentenced December 3, 1968, ten years; first parole date June 18, 1970"]), [
        "But inside prison, Gacy did what he always did. He made himself useful. He became head cook. He took the inmates' Jaycees chapter from fifty members to six hundred and fifty in under two years.",
        "To the parole board, he was a model prisoner. His wife divorced him, and he never saw his children again. But he was released after just eighteen months of a ten year sentence."]),
    (stage("Chicago, 1970 to 1971", "Back with his mother", "Accused again in 1971", "The boy did not come to court", "Iowa records sealed"), [
        "He moved back to Chicago. In 1971 another teenage boy accused him of a violent attack. The case was dropped when the boy did not come to court.",
        "Iowa's parole board never heard about it. That autumn, his parole ended, and his Iowa records were sealed."]),
    (S("photo", img="housesite", cap=["The site of 8213 West Summerdale Avenue today. The house was later demolished and rebuilt."]), [
        "With his mother's help, he bought a ranch-style house in Norwood Park Township, just outside Chicago. 8213 West Summerdale Avenue.",
        "A quiet street. Neat lawns. And under the house, a crawl space. For the next seven years, nobody would look inside it."]),
]

C2 = [
    (S("chapter", n=2, title="The double life", sub="1972 to 1978", bg="snowstreet"), [
        "Part two. The double life."]),
    (S("photo", img="diagram", cap=["Kokomo Tribune, December 28, 1978: the house and the crawl space"]), [
        "To his neighbours, Gacy was the best kind of neighbour. He lent out his tools. He cleared snow from their paths, for free.",
        "Every summer he threw a themed party. Up to four hundred people came."]),
    (stage("PDM Contractors", "Painting, Decorating and Maintenance", "Many workers: teenage boys", "Over $200,000 a year by 1978"), [
        "He started a building firm, PDM Contractors. It grew fast. By 1978 it earned more than two hundred thousand dollars a year. And many of his workers were high school boys and young men."]),
    (S("photo", img="pogo", side=["Pogo the Clown", "December 1976", "Photo: Martin Zielinski"]), [
        "In 1975 he joined a clown club. He made up two characters, Pogo and Patches, and performed at parties, parades and children's hospitals.",
        "Years later, this is why the world would call him the Killer Clown."]),
    (S("photo", img="carter", side=["May 1978", "With First Lady Rosalynn Carter", "Polish Constitution Day Parade"]), [
        "He became a Democratic precinct captain, and ran Chicago's Polish Constitution Day Parade.",
        "In May 1978, he was photographed shaking hands with the First Lady, Rosalynn Carter, wearing a pin that showed he had been cleared by the Secret Service."]),
    (big(["Behind the", "front door."], 1, 120, "snowstreet"), [
        "Behind that front door, he was killing young men and boys.",
        "He lured them with offers of work, money, drink or a ride. Sometimes he pretended to be a policeman. Inside, he tricked them into handcuffs, using the excuse of a magic trick, and strangled them."]),
    (S("night", date="JANUARY 3, 1972", cap=["The Greyhound bus station, Chicago", "Timothy McCoy, 16"], bg="greyhound"), [
        "His first known victim was sixteen year old Timothy McCoy. He was waiting at Chicago's Greyhound station, on his way to his father's home in Omaha, Nebraska.",
        "Gacy offered him a bed for the night. He buried him under the house."]),
    (S("photo", img="mccoy", side=["Timothy McCoy, 16", "January 3, 1972", "Known for years as the \"Greyhound Bus Boy\""]), [
        "Nobody in Chicago knew his name. For the next fourteen years, Timothy McCoy was just a nameless boy from a bus station."]),
    (stage("July 31, 1975", "John Butkovich, 18", "A PDM worker owed two weeks' pay", "His car found with the keys inside"), [
        "In July 1975, one of his own workers, eighteen year old John Butkovich, vanished after arguing with Gacy about unpaid wages.",
        "Over the next three years, Butkovich's parents called the police more than one hundred times, asking them to look harder at Gacy."]),
    (stage("1976", "Gacy is divorced", "He now lives alone", "Most of the killings begin"), [
        "In March 1976 his second wife divorced him. Now he lived alone. Most of the murders happened in the next two and a half years.",
        "Neighbours noticed lights on at odd hours, and a car coming and going before dawn."]),
    (S("photo", img="bonnin", side=["Michael Bonnin, 17", "Disappeared June 3, 1976", "Chicago Tribune, 1980"]), [
        "They were boys on their way somewhere. Michael Bonnin, seventeen, was travelling from Chicago to Waukegan.",
        "Samuel Stapleton, fourteen, was walking home from his sister's apartment. Gregory Godzik, seventeen, had worked for PDM for less than three weeks."]),
    (big(["“Dig trenches", "for drain tiles.”"], 1, 110, "snowstreet"), [
        "Before he disappeared, Godzik told his family that Gacy had him digging trenches in the crawl space, for drain pipes.",
        "Other young workers dug those trenches too. Gacy looked in to check that they dug exactly where he had marked. They had no idea what the trenches were for."]),
    (S("photo", img="mowery", side=["John Mowery, 19", "A former U.S. Marine", "September 1977"]), [
        "By the autumn of 1977, the missing were arriving faster. John Mowery, nineteen, a former Marine, left his mother's house one evening and never came back."]),
    (S("quote", text="Do you know how easy it would be to get one of my guns and kill you, and how easy it would be to get rid of the body?", who="What Gacy once said to an employee, according to the archival record of the case", bg="chicagonight"), [
        "Some of his workers heard threats. Gacy once asked an employee a chilling question. Do you know how easy it would be to get one of my guns and kill you, and how easy it would be to get rid of the body?"]),
    (stage("Warning signs", "1977: Szyc's car traced to Gacy", "Jan 1978: Donnelly reports an attack", "Police believe Gacy"), [
        "In 1977, police traced the car of missing nineteen year old John Szyc to Gacy's house. Gacy said Szyc had sold it to him. Police accepted that, and left it there.",
        "In January 1978, a college student, Robert Donnelly, reported that Gacy had kidnapped and attacked him. Gacy said it was all consensual. The police believed him. No charges were filed."]),
    (stage("Jeffrey Rignall", "Attacked March 1978", "Police did not investigate", "He found the car himself"), [
        "In March, Jeffrey Rignall, twenty-six, was drugged and attacked, and left in a Chicago park. He survived.",
        "The police did not look into Gacy. So Rignall and two friends staked out an expressway exit until, in April, he spotted the black Oldsmobile, and followed it home. Gacy was charged with battery in July, and released on bail."]),
    (S("photo", img="desplainesriver", cap=["The Des Plaines River"]), [
        "By mid-1978 there was no more room under the house. So Gacy began throwing his victims from an Interstate 55 bridge into the Des Plaines River."]),
    (stage("Look at the list", "Iowa: records sealed", "Chicago police: two complaints", "A car traced to his door", "A pending charge"), [
        "Now look at that list. Iowa had sealed his records. Chicago police had two complaints. A missing boy's car had been traced to his home. A battery charge was waiting for trial.",
        "Different reports, in different files, in different offices. Nobody had laid them side by side."]),
    (big(["Still free."], 1, 150, "chicagonight"), [
        "He had been reported, questioned, traced, and charged. And he was still free.",
        "Then, one December afternoon, he walked into a pharmacy in Des Plaines."]),
]

C3 = [
    (S("chapter", n=3, title="The missing boy", sub="Des Plaines, December 1978", bg="desplaines"), [
        "Part three. The missing boy."]),
    (S("photo", img="piestfamily", side=["Robert's family", "at the Gacy trial, 1980", "Pittsburgh Press"]), [
        "Robert Piest was fifteen. He went to Maine West High School, and worked part-time at Nisson Pharmacy, saving for a car. His family was close."]),
    (stage("December 11, afternoon", "Gacy visits the owner, Phil Torf", "He talks about a remodeling job", "His firm pays $5 an hour"), [
        "That afternoon, Gacy had come into the pharmacy to talk to the owner, Phil Torf, about remodeling the store.",
        "Within earshot of Robert, he mentioned that his firm often hired teenage boys, at five dollars an hour. Almost double what Robert earned. Robert heard every word."]),
    (S("night", date="DECEMBER 11, 1978  ·  AROUND 9:00 PM", cap=["Des Plaines", "Robert leaves the store"], bg="snowstreet"), [
        "At nine that evening, Robert told his mother a contractor wanted to talk to him about a job, and walked out.",
        "Gacy killed him at his house, that same night."]),
    (stage("A family that would not wait", "A missing person report that night", "Torf names the contractor", "Gacy"), [
        "His family reported him missing that night. Police asked the pharmacy owner who the contractor was. Phil Torf gave them a name. John Gacy."]),
    (stage("Lieutenant Joseph Kozenczak", "Des Plaines police", "His son: same high school", "Not a runaway"), [
        "In those days, police often treated missing teenagers as runaways. A boy goes missing, he probably ran off, he will be back in a day or two.",
        "But the lieutenant who took the case, Joseph Kozenczak, had a son at the same school as Robert. And his wife later said a loving mother waiting at the counter was a big red flag. This was not a boy who had run away. Kozenczak decided to find out about Gacy."]),
    (stage("A records check", "Pending battery charge in Chicago", "Prison in Iowa", "Sodomy of a 15-year-old"), [
        "A records check showed that Gacy had a pending battery charge in Chicago. And that he had been to prison in Iowa for a sex crime against a fifteen year old boy.",
        "Suddenly, a polite local contractor looked very different."]),
    (S("night", date="DECEMBER 12, 1978  ·  EVENING", cap=["8213 West Summerdale Avenue", "Police knock on the door"], bg="snowstreet"), [
        "The next evening, Kozenczak and two officers knocked on Gacy's door. He denied offering Robert a job.",
        "He said he could not come to the station right away, because his uncle had just died."]),
    (S("quote", text="You guys are very rude. Don't you have any respect for the dead?", who="John Gacy to Lieutenant Kozenczak, December 12, 1978, as recorded in the archival account of the case", bg="snowstreet"), [
        "You guys are very rude, he told them. Don't you have any respect for the dead?"]),
    (S("night", date="DECEMBER 13, 1978  ·  AROUND 3:20 AM", cap=["Des Plaines police station", "Gacy arrives covered in mud"], bg="chicagonight"), [
        "He finally arrived at the police station at three twenty in the morning, covered in mud. He said he had been in a car accident.",
        "Detectives would later learn what he had really been doing that night. He had been on the Interstate 55 bridge."]),
    (stage("First search warrant", "December 13, 1978", "Police badges, handcuffs", "Several driver's licences", "A class ring: J.A.S.", "A photo receipt in the trash"), [
        "That day, police got a warrant and searched his house. They did not find Robert.",
        "They found police badges, handcuffs, driver's licences in other people's names, a high school class ring engraved J.A.S., and, in a kitchen trash can, a receipt from a photo counter."]),
    (stage("Round the clock", "Two teams of two officers", "12-hour shifts", "His car impounded"), [
        "There was not enough to arrest him. So Des Plaines police did the next best thing. They put him under watch, around the clock. Two officers at a time, in twelve-hour shifts."]),
    (big(["“My", "bodyguards.”"], 1, 130, "chicagonight"), [
        "And this is where the case becomes strange. Gacy treated the surveillance like a game. He introduced the officers to his friends as his bodyguards. He invited them to breakfast and dinner.",
        "He broke traffic laws in front of them, and more than once lost them on the road."]),
    (source("candi_clowns", "CRIME + INVESTIGATION UK  ·  trial article"), [
        "Over one of those meals, he talked about his business, his marriages and his clowning. Then he said, you know, clowns can get away with murder."]),
    (S("night", date="DECEMBER 17, 1978", cap=["Gacy's Oldsmobile", "Three search dogs"], bg="snowstreet"), [
        "On December the seventeenth, police brought in three trained search dogs, to check whether Robert had ever been in Gacy's car. One of them lay down on the passenger seat. Its handler called it a death reaction."]),
    (stage("Your turn", "A class ring: J.A.S.", "A photo receipt", "Workers who dug trenches", "Which clue would you follow?"), [
        "Stop here and think like a detective.",
        "You have a class ring with someone else's initials. A paper receipt from the pharmacy. And young workers who say they dug trenches under his house.",
        "Which clue would you chase first to get a second warrant? Tell us in the comments. The answer is coming."]),
    (big(["The receipt", "was the key."], 1, 120, "desplaines"), [
        "One of those clues was about to put Robert Piest inside that house."]),
]

C4 = [
    (S("chapter", n=4, title="Ten days", sub="December 13 to 22, 1978", bg="chicagonight"), [
        "Part four. Ten days."]),
    (stage("The ring", "J.A.S.", "John Alan Szyc", "Missing since January 1977"), [
        "On December the fifteenth, the class ring was traced to John Alan Szyc, the young man whose car had turned up at Gacy's house a year before.",
        "The same day, Gacy's former wife told detectives about John Butkovich, the worker who had vanished in 1975. The pattern was starting to show."]),
    (stage("The receipt", "Traced December 18", "Kimberly Byers, 17", "She borrowed Robert's parka", "Left the receipt in the pocket"), [
        "Then, the photo receipt. Detectives traced it to a seventeen year old co-worker of Robert, Kimberly Byers.",
        "She had borrowed Robert's parka that evening, put the receipt in the pocket, and handed the jacket back to him just before he walked out."]),
    (source("court_receipt", "ILLINOIS SUPREME COURT  ·  People v. Gacy (court opinion)"), [
        "Customer receipt number thirty-six one one nine, from a film developing envelope. It is in the court record."]),
    (source("suntimes_receipt", "CHICAGO SUN-TIMES  ·  24 June 2016"), [
        "Kozenczak later wrote that he ran down the hall to the evidence bag, and there it was. The bright red receipt he had taken from Gacy's garbage.",
        "It was the first proof that Robert Piest had been in the house on Summerdale."]),
    (stage("Michael Rossi", "A PDM worker", "Summer 1977", "Ten bags of lime in the crawl space"), [
        "That same evening, a young employee, Michael Rossi, told detectives that in the summer of 1977, Gacy had him spread ten bags of lime in the crawl space."]),
    (S("night", date="DECEMBER 19, 1978", cap=["Inside Gacy's house", "Officer Robert Schultz"], bg="snowstreet"), [
        "On December the nineteenth, Gacy invited the officers watching him inside his house again.",
        "Officer Robert Schultz asked to use the bathroom. The heating came on, and a smell came out of the vent."]),
    (source("court_odor", "ILLINOIS SUPREME COURT  ·  People v. Gacy (court opinion)"), [
        "In the words of the court record, an odor similar to that of a putrefied human body."]),
    (source("deseret_duct", "DESERET NEWS / ASSOCIATED PRESS  ·  10 May 1994"), [
        "The first search had missed it, because the house had been cold. Now the furnace was running, and the smell was coming from a heating duct."]),
    (stage("December 20", "David Cram: trenches, 2 ft wide", "6 ft long, 2 ft deep", "The size of graves"), [
        "The next day, another worker, David Cram, told detectives about the trenches he had dug under the house.",
        "Two feet wide, six feet long and two feet deep. The size of graves."]),
    (S("photo", img="amirante", cap=["The building that housed Sam Amirante's law office, where Gacy confessed on December 20 (photo of the site today)"]), [
        "That night, Gacy drove to his lawyers' office in Park Ridge, unshaven and anxious, and asked for a drink. He was suing the Des Plaines police to make them stop following him.",
        "His lawyer, Sam Amirante, put a newspaper on the desk, open to the story about Robert Piest. Gacy pointed at it. According to his lawyer, these were his words."]),
    (S("call", who="John Wayne Gacy", when="To his lawyers · December 20, 1978", bg="chicagonight"), [
        "This boy is dead. He's dead. He's in a river."]),
    (stage("A rambling confession", "Through the night", "“At least thirty”", "He falls asleep midway"), [
        "He talked into the early morning. He said he had killed at least thirty people, and buried most of them under his house.",
        "Then, in the middle of the confession, he fell asleep, from the alcohol. His lawyer arranged a psychiatrist's appointment for the morning. When Gacy woke up, he shook his head, and said, I can't think about this right now. I've got things to do."]),
    (source("candi_rohde", "CRIME+INVESTIGATION  ·  The trial of John Wayne Gacy"), [
        "So he spent his last day of freedom saying goodbye. He drove to see a friend, a fellow contractor named Ronald Rohde. Rohde later told the court that Gacy hugged him and cried. These are his words, as recorded."]),
    (S("call", who="John Wayne Gacy", when="To his friend Ronald Rohde · December 21, 1978", bg="snowstreet"), [
        "I've been a bad boy. I killed thirty people, give or take a few."]),
    (stage("December 21", "A rosary on the expressway", "His father's grave", "A bag of cannabis for the police"), [
        "The officers watching him saw him drive along the expressway holding a rosary to his chin. He visited his father's grave.",
        "At a gas station, he handed a small bag of cannabis to the attendant, who passed it straight to the surveillance officers."]),
    (S("photo", img="arrestsite", cap=["In front of this McDonald's in Des Plaines, December 21, 1978, 12:15 pm: five detectives pull Gacy over (photo of the site today)"]), [
        "Five detectives pulled him over, and arrested him on a minor drug charge. It was all they had. But they feared he might hurt someone else, or himself, before they could get the search warrant. At last, they could hold him."]),
    (S("night", date="DECEMBER 21, 1978  ·  4:30 PM", cap=["Second search warrant granted", "The crawl space"], bg="snowstreet"), [
        "At four thirty that afternoon, a judge signed the second search warrant. This time, it was for the crawl space."]),
    (stage("The crawl space", "Flooded: the pump unplugged", "28 by 38 feet", "Evidence technician Daniel Genty"), [
        "The crawl space was flooded. Gacy had unplugged the pump. Police plugged it back in and waited for the water to drain.",
        "Then evidence technician Daniel Genty crawled in, and began to dig. Within minutes, he found human remains."]),
    (big(["“I think this place", "is full of kids.”"], 1, 104, "snowstreet"), [
        "He shouted up to the investigators that they could charge Gacy with murder.",
        "I think this place is full of kids, he said."]),
    (big(["But Robert", "was not there."], 1, 124, "desplainesriver"), [
        "The remains they found had been there for a long time. They were not Robert Piest.",
        "So where was he?"]),
]

C5 = [
    (S("chapter", n=5, title="Names, not numbers", sub="1978 to today", bg="exhume"), [
        "Part five. Names, not numbers."]),
    (S("photo", img="butler", cap=["Gacy in custody, December 1978"]), [
        "In the early hours of December the twenty-second, with his lawyers present, Gacy confessed to killing about thirty young men.",
        "He admitted luring Robert Piest to his house and killing him, and then throwing his body from the Interstate 55 bridge into the Des Plaines River."]),
    (S("photo", img="exhume", cap=["Chicago Tribune, December 23, 1978: removing remains from 8213 West Summerdale"]), [
        "Gacy drew a map of the crawl space for police. Day after day, as Chicago watched on live television, victims were carried out of the house in the snow."]),
    (S("counter", items=[[26, "in the crawl space"], [3, "elsewhere on the property"], [4, "from the river"]], bg="exhume"), [
        "Twenty-six young men and boys in the crawl space. Three more elsewhere on the property. Four recovered from the Des Plaines River.",
        "Gacy had planned to cover the whole crawl space in concrete in January 1979."]),
    (S("photo", img="rivermap", cap=["The Des Plaines River, south-west of Chicago"]), [
        "On April the ninth, 1979, a man walking a towpath in Grundy County found a body in the roots at the edge of the river.",
        "Dental records showed it was Robert Piest. His family could finally bury him."]),
    (S("photo", img="courthouse", cap=["Chicago, February 1980: the trial begins"]), [
        "The trial began on February the sixth, 1980, before Judge Louis Garippo. The jury came from Rockford, because so much had been written about the case in Chicago."]),
    (stage("The defence", "Not guilty by reason of insanity", "“Bad Jack”, he claimed", "Prosecution: sane and in control"), [
        "His lawyers argued he was insane. Gacy claimed to have other personalities, among them a policeman he called Bad Jack, who had committed the crimes.",
        "He had spent more than three hundred hours with doctors before the trial. Defence doctors said he was a paranoid schizophrenic. The prosecution's doctors said he was sane, and showed how carefully he had planned, and how hard he had worked not to be caught."]),
    (stage("The witnesses", "Survivors Donnelly and Rignall", "Workers Cram and Rossi", "Families of the victims"), [
        "Survivors testified, and broke down on the stand. Cram and Rossi told the jury about the trenches and the lime. Mothers told the court about their sons."]),
    (big(["The trap door."], 1, 130, "courthouse"), [
        "In his closing argument, prosecutor William Kunkle took down the photographs of the identified victims from a display board.",
        "He asked the jury to show Gacy the same pity he had shown them, and threw the photos into the open trap door of the crawl space, which stood in the courtroom as evidence."]),
    (S("counter", items=[[33, "murder convictions"], [1, "hour and 50 minutes"], [12, "death sentences"]], title="March 1980: guilty", bg="courthouse"), [
        "The jury took one hour and fifty minutes. On March the twelfth, 1980, Gacy was found guilty of thirty-three murders.",
        "He was sentenced to death for each murder committed after Illinois brought back the death penalty in 1977."]),
    (S("photo", img="stateville", cap=["Stateville Correctional Center, Illinois"]), [
        "He spent fourteen years on death row. He painted pictures, about two and a half thousand of them, gave interviews, and took back his confession. He lost every appeal.",
        "He was executed by lethal injection at Stateville prison, just after midnight on May the tenth, 1994.",
        "Over a thousand people gathered outside. Some wore T-shirts that said, no tears for the clown."]),
    (source("deseret_kunkle", "DESERET NEWS / ASSOCIATED PRESS  ·  10 May 1994"), [
        "Prosecutor William Kunkle, who watched the execution, said Gacy got a much easier death than any of his victims."]),
    (S("photo", img="deathcert", cap=["Gacy's death certificate, May 1994"]), [
        "The man who had told so many stories about himself never admitted anything, to the end. He was cremated. The place of his ashes has never been made public."]),
    (stage("A law for missing children", "1984: Missing Child Recovery Act", "No more 72-hour wait", "Later: the Amber Alert network"), [
        "Something good did come from the case. In 1978, Illinois police had to wait seventy-two hours before searching for a missing child.",
        "Gacy's own lawyer, Sam Amirante, wrote the rules that ended that wait in 1984. Other states followed, and the network grew into today's Amber Alerts."]),
    (S("photo", img="funeral81", cap=["June 1981: nine unidentified victims are buried, in nine identical caskets"]), [
        "But when the trial ended, many of his victims still had no names. In June 1981, nine of them were buried in identical caskets, donated by Chicago funeral directors. Nine young people, laid to rest as strangers."]),
    (S("photo", img="mccoy", side=["Timothy McCoy", "Named on May 9, 1986", "Through dental records"]), [
        "One of them was the Greyhound Bus Boy. In 1986, a forensic orthodontist matched the unusual fillings in his teeth with dental records. Timothy McCoy had a name again, fourteen years after he went missing."]),
    (source("sheriff_bundy", "COOK COUNTY SHERIFF'S OFFICE  ·  29 November 2011"), [
        "In 2011, Cook County Sheriff Tom Dart reopened the search, and asked families of young men missing in the 1970s to give DNA.",
        "Within weeks, Victim nineteen had a name. William Bundy, nineteen, a construction worker. His mother had tried to identify him in 1979, but his dentist had destroyed his records."]),
    (source("cbsmn_haak", "WCCO / CBS MINNESOTA  ·  19 July 2017"), [
        "In 2017, a sister's DNA identified James Haakenson, sixteen, from Minnesota. He had phoned his mother from Chicago on August the fifth, 1976. Then, no word for forty years."]),
    (source("abc7_alexander", "ABC7  ·  25 October 2021"), [
        "In 2021, genetic genealogy named Victim number five. Francis Wayne Alexander, from North Carolina. He was twenty-one or twenty-two."]),
    (source("cbs_marino", "CBS NEWS  ·  26 October 2012"), [
        "Not every answer has been clear. Michael Marino's mother always doubted that the body buried as her fourteen year old son was really him.",
        "In 2012, a private DNA test said it was not. The orthodontist who made the original identification stands by it. It remains disputed."]),
    (S("photo", img="unnamed", cap=["Facial reconstructions made in 1979 from the skulls of unidentified victims"]), [
        "Five of Gacy's victims are still unidentified. Experts made reconstructions of their faces from their skulls. Somewhere, there may be families who never learned where their sons went."]),
    (stage("Remember them", "Timothy McCoy", "John Butkovich", "Gregory Godzik", "John Szyc", "Robert Piest"), [
        "Remember them by name. Timothy McCoy. John Butkovich. Darrell Samson. Randall Reffett. Samuel Stapleton. Michael Bonnin. William Carroll. James Haakenson. Rick Johnston.",
        "Kenneth Parker. Michael Marino. William Bundy. Francis Alexander. Gregory Godzik. John Szyc. Jon Prestidge. Matthew Bowman. Robert Gilroy. John Mowery.",
        "Russell Nelson. Robert Winch. Tommy Boling. David Talsma. William Kindred. Timothy O'Rourke. Frank Landingin. James Mazzara. And Robert Piest.",
        "And the five young men who are still waiting for their names."]),
    (big(["How was he", "missed for so long?"], 1, 106, "chicagonight"), [
        "So, back to the puzzle. Parents called. Survivors reported him. Police traced a missing boy's car to his door. And he was free for six years.",
        "In the end, it took one lieutenant, who refused to believe a boy had simply run away. Tell us what you think in the comments, and follow for the next case."]),
]

CHAPTERS = [C1, C2, C3, C4, C5]
