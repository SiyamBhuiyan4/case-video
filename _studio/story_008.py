"""Case 008: John Wayne Gacy. Each scene is (animation, narration lines).
Facts: archival_record.md (Wikipedia, revision 1391223921), TIME (8 Jan 1979), Chicago Sun-Times (24 Jun 2016), Deseret News / AP (10 May 1994),
Crime+Investigation UK (trial article), Cook County Sheriff (29 Nov 2011), WCCO / CBS Minnesota (19 Jul 2017), ABC7 (25 Oct 2021), CBS News (26 Oct 2012).
Written to the 2026-12-16 hook rules: strongest true moment first, a promise, a cliffhanger at the end of every chapter, one question for the viewer.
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
    **{n: E + n + ".jpg" for n in ["chicagonight", "desplaines", "snowstreet", "greyhound", "riverbridge", "desplainesriver",
                                   "courthouse", "stateville", "waterloo", "lakeshore", "uptown", "menard"]},
}
OUT = "John_Wayne_Gacy_full_documentary.mp4"
TITLE = "The Killer Clown"
MAPS = {}
# used when a location photo could not be downloaded or was deleted (every chain ends at a case photo)
FALLBACK = {"chicagonight": "exhume", "desplaines": "chicagonight", "snowstreet": "chicagonight", "greyhound": "chicagonight",
            "riverbridge": "desplainesriver", "desplainesriver": "rivermap", "courthouse": "chicagonight", "stateville": "mug78",
            "waterloo": "waterloo67", "lakeshore": "chicagonight", "uptown": "chicagonight", "menard": "stateville"}
MONTAGE = ["mug78", "exhume", "pogo", "carter", "diagram", "snowstreet", "bonnin", "desplainesriver", "stateville"]
CREDIT_TAIL = "Case photos via Wikimedia Commons: public domain (police photo, 1976-1980 newspaper photos, White House photo); Des Plaines River map CC BY-SA 3.0 (Kmusser). See sources.md.\n"

KEYS = """Gacy Piest Robert Kozenczak Des Plaines Summerdale crawl space Pogo receipt warrant surveillance Rossi Cram Amirante
Rohde Butkovich Szyc Godzik Donnelly Rignall Torf Byers Kunkle Garippo Stateville DNA Bundy Haakenson Alexander Marino guilty death river""".split()

C1 = [
    (S("night", date="DECEMBER 11, 1978  ·  AROUND 9:00 PM", cap=["Nisson Pharmacy, Des Plaines", "Robert Piest, 15"], bg="desplaines"), [
        "Monday, December the eleventh, 1978. A pharmacy in Des Plaines, a suburb north-west of Chicago.",
        "It is Elizabeth Piest's birthday. She has come to drive her fifteen year old son, Robert, home for the family party."]),
    (source("time_hook", "TIME  ·  8 January 1979"), [
        "Just as they are about to leave, Robert stops. Mom, wait a minute, he says. I've got to talk to a contractor about a summer job."]),
    (big(["He never", "came back."], 1, 130, "snowstreet"), [
        "He walks out of the store into the cold. He promises to be back soon.",
        "That was the last time his mother saw him."]),
    (S("photo", img="mug78", side=["John Wayne Gacy", "Des Plaines police photo", "December 1978"]), [
        "The contractor was a well-known local businessman. A party host, a political volunteer, a man who dressed up as a clown for sick children.",
        "His name was John Wayne Gacy."]),
    (S("counter", items=[[33, "young men and boys"], [29, "found on his property"], [4, "found in a river"]], bg="chicagonight"), [
        "He would be convicted of murdering thirty-three young men and boys. At the time, more murders than anyone in American legal history.",
        "Twenty-nine of them were found buried at his own house."]),
    (big(["A receipt.", "A smell.", "A ten-day watch."], 2, 116), [
        "By the end of this video, you will see the three things that brought him down.",
        "A small paper receipt from a photo counter. A smell from a heating vent. And ten days in which detectives never let him out of their sight."]),
    (stage("Seven years", "Reported by survivors", "Questioned by police", "Called by worried parents", "Still free"), [
        "And you will see how many times he could have been stopped before that night, and was not."]),
    (S("chapter", n="CASE FILE 008", title="The Killer Clown", sub="Chicago · 1972 to 1978", bg="chicagonight"), [
        "This is the case of John Wayne Gacy."]),
    (S("chapter", n=1, title="A man people trusted", sub="1942 to 1971", bg="chicagonight"), [
        "Part one. A man people trusted."]),
    (stage("Chicago, Illinois", "Born March 17, 1942", "Second of three children", "The only son"), [
        "John Wayne Gacy was born in Chicago on March the seventeenth, 1942. He was the second of three children, and the only son."]),
    (stage("A hard father", "He drank", "Beat and belittled his son", "Called him dumb and stupid"), [
        "His father drank, and was violent at home. He called his son dumb and stupid, and compared him badly with his sisters.",
        "The boy was overweight, often ill, and spent long stretches in hospital. He later said he was never good enough in his father's eyes."]),
    (stage("Starting over", "Las Vegas, 1962", "Business college", "A shoe company in Springfield", "The Jaycees"), [
        "At twenty, he drove to Las Vegas, then came back and went to business college.",
        "He sold shoes in Springfield, Illinois, married a co-worker, and threw himself into the Jaycees, a young men's civic club. He was very good at being liked."]),
    (S("photo", img="waterloo67", cap=["Waterloo Courier, December 1967: Gacy (second from left) at a Jaycees event"]), [
        "In 1966 the couple moved to Waterloo, Iowa, where his father-in-law had bought three fried chicken restaurants. Gacy ran them.",
        "He had a son and a daughter. He was named outstanding vice-president of the local Jaycees."]),
    (stage("Waterloo, 1968", "A 15-year-old boy reports him", "Gacy pays a worker to beat the boy", "Guilty: ten years"), [
        "Then, in 1968, a fifteen year old boy told his father that Gacy had assaulted him. Gacy was charged.",
        "He paid one of his employees to beat the boy up, to stop him testifying. It did not work. Gacy was sentenced to ten years in prison."]),
    (stage("Doctors' report, 1968", "Antisocial personality", "Unlikely to benefit from treatment", "Likely to clash with society again"), [
        "Two doctors examined him. They found an antisocial personality, a man unlikely to change, and likely to come into conflict with society again and again."]),
    (S("photo", img="waterloo", cap=["Waterloo, Iowa"]), [
        "His wife divorced him. He never saw her or their children again.",
        "In prison he was a model inmate. He was released on parole after just eighteen months."]),
    (stage("Chicago, 1970 to 1971", "Back with his mother", "Accused again in 1971", "The boy did not come to court", "Iowa records sealed"), [
        "He moved back to Chicago. In 1971 another teenage boy accused him of a violent attack. The case was dropped when the boy did not come to court.",
        "His parole board in Iowa never heard about it. That autumn, his parole ended, and his Iowa records were sealed."]),
    (big(["8213 West", "Summerdale Avenue."], 1, 104, "snowstreet"), [
        "With his mother's help, he bought a ranch-style house in Norwood Park Township, just outside Chicago. 8213 West Summerdale Avenue.",
        "Under that house was a crawl space. Nobody would look inside it for seven years."]),
]

C2 = [
    (S("chapter", n=2, title="The double life", sub="1972 to 1978", bg="snowstreet"), [
        "Part two. The double life."]),
    (S("photo", img="diagram", cap=["Kokomo Tribune, December 28, 1978: the house and the crawl space"]), [
        "To his neighbours, Gacy was a helpful man. He lent out his tools and plowed snow from their paths for free.",
        "Every summer he threw a themed party. Up to four hundred people came."]),
    (stage("PDM Contractors", "Painting, Decorating and Maintenance", "Many workers: teenage boys", "Over $200,000 a year by 1978"), [
        "He started a building firm, PDM Contractors. It grew fast. Many of his workers were high school boys and young men."]),
    (S("photo", img="pogo", side=["Pogo the Clown", "December 1976", "Photo: Martin Zielinski"]), [
        "In 1975 he joined a clown club. He made up two characters, Pogo and Patches, and performed at parties, parades and children's hospitals.",
        "Years later, this is why the world would call him the Killer Clown."]),
    (S("photo", img="carter", side=["May 1978", "With First Lady Rosalynn Carter", "Polish Constitution Day Parade"]), [
        "He became a Democratic precinct captain and ran Chicago's Polish Constitution Day Parade.",
        "In 1978 he was photographed with the First Lady, Rosalynn Carter, wearing a pin that showed he had been cleared by the Secret Service."]),
    (big(["Behind the", "front door."], 1, 120, "snowstreet"), [
        "Behind that front door, he was killing young men and boys.",
        "He lured them with offers of work, money, drink or a ride. Sometimes he pretended to be a policeman. Inside, he tricked them into handcuffs, then strangled them."]),
    (S("night", date="JANUARY 3, 1972", cap=["The Greyhound bus station, Chicago", "Timothy McCoy, 16"], bg="greyhound"), [
        "His first known victim was sixteen year old Timothy McCoy. He was waiting for a bus at Chicago's Greyhound station, on his way to Omaha, Nebraska.",
        "Gacy offered him a bed for the night. He buried him under the house."]),
    (stage("July 31, 1975", "John Butkovich, 18", "A PDM worker owed two weeks' pay", "His car found with the keys inside"), [
        "In July 1975, one of his own workers, eighteen year old John Butkovich, vanished after arguing with Gacy about unpaid wages.",
        "Over the next three years, Butkovich's parents called the police more than one hundred times, asking them to look harder at Gacy."]),
    (stage("1976", "Gacy is divorced", "He now lives alone", "Most of the killings begin"), [
        "In March 1976 his second wife divorced him. Now he lived alone. Most of the murders happened in the next two and a half years."]),
    (S("photo", img="bonnin", side=["Michael Bonnin, 17", "Disappeared June 3, 1976", "Chicago Tribune, 1980"]), [
        "They were boys on their way somewhere. Michael Bonnin, seventeen, was travelling from Chicago to Waukegan.",
        "Samuel Stapleton, fourteen, was walking home from his sister's apartment. Gregory Godzik, seventeen, had worked for PDM for less than three weeks."]),
    (big(["“Dig trenches", "for drain tiles.”"], 1, 110, "snowstreet"), [
        "Before he disappeared, Godzik told his family that Gacy had him digging trenches in the crawl space, for drain pipes.",
        "Other young workers dug those trenches too. They had no idea what they were for."]),
    (stage("Warning signs", "1977: Szyc's car traced to Gacy", "Jan 1978: Donnelly reports an attack", "Police believe Gacy"), [
        "In 1977, police traced the car of missing nineteen year old John Szyc to Gacy's house. Gacy said Szyc had sold it to him. Police left it there.",
        "In January 1978, a college student, Robert Donnelly, reported that Gacy had kidnapped and attacked him. Gacy said it was all consensual. No charges were filed."]),
    (stage("Jeffrey Rignall", "Attacked March 1978", "Police did not investigate", "He found the car himself"), [
        "In March, Jeffrey Rignall, twenty-six, was drugged and attacked, and left in a Chicago park.",
        "The police did not look into it. So Rignall and two friends watched an expressway exit until they spotted the black Oldsmobile, and followed it home. Gacy was charged with battery, and released on bail."]),
    (S("photo", img="desplainesriver", cap=["The Des Plaines River"]), [
        "By 1978 there was no more room under the house. Gacy began throwing his victims from an Interstate 55 bridge into the Des Plaines River."]),
    (big(["Still free."], 1, 150, "chicagonight"), [
        "He had been reported, questioned, traced, and charged. He was still free.",
        "Then, one December afternoon, he walked into a pharmacy in Des Plaines."]),
]

C3 = [
    (S("chapter", n=3, title="The missing boy", sub="Des Plaines, December 1978", bg="desplaines"), [
        "Part three. The missing boy."]),
    (stage("Robert Piest", "15, Maine West High School", "Part-time job at Nisson Pharmacy", "Saving for a car"), [
        "Robert Piest was fifteen. He went to Maine West High School and worked part-time at Nisson Pharmacy."]),
    (stage("December 11, afternoon", "Gacy visits the owner, Phil Torf", "He talks about a remodeling job", "He says his firm pays $5 an hour"), [
        "That afternoon, Gacy had come in to talk to the owner, Phil Torf, about remodeling the store.",
        "Within earshot of Robert, he said his firm often hired teenage boys, at five dollars an hour. Almost double what Robert earned."]),
    (S("night", date="DECEMBER 11, 1978  ·  AROUND 9:00 PM", cap=["Des Plaines", "Robert leaves the store"], bg="snowstreet"), [
        "At nine that evening, Robert told his mother that some contractor wanted to talk to him about a job, and walked out. He did not come back.",
        "Gacy killed him at his house that same night."]),
    (stage("A family that would not wait", "A missing person report that night", "Torf names the contractor", "Gacy"), [
        "His family reported him missing. When police asked who the contractor was, Phil Torf named John Gacy."]),
    (stage("Lieutenant Joseph Kozenczak", "Des Plaines police", "His son: same high school", "Not a runaway"), [
        "In those days, police often treated missing teenagers as runaways. But Lieutenant Joseph Kozenczak's own son went to Maine West, the same school as Robert.",
        "His wife later said a loving mother waiting at the counter was a big red flag. This boy had not run away."]),
    (stage("A records check", "Pending battery charge in Chicago", "Prison in Iowa", "Sodomy of a 15-year-old"), [
        "A records check showed Gacy had a pending battery charge, and had been to prison in Iowa for a sex crime against a fifteen year old boy."]),
    (S("night", date="DECEMBER 12, 1978  ·  EVENING", cap=["8213 West Summerdale Avenue", "Police knock on the door"], bg="snowstreet"), [
        "The next evening, Kozenczak and two officers came to Gacy's door. He denied offering Robert a job.",
        "He said he could not come to the station right away, because his uncle had just died. You guys are very rude, he told them. Don't you have any respect for the dead?"]),
    (S("night", date="DECEMBER 13, 1978  ·  AROUND 3:20 AM", cap=["Des Plaines police station", "Gacy arrives covered in mud"], bg="chicagonight"), [
        "He finally arrived at the police station at three twenty in the morning, covered in mud. He said he had been in a car accident."]),
    (stage("First search warrant", "December 13, 1978", "Police badges, handcuffs", "Several driver's licences", "A class ring: J.A.S.", "A photo receipt in the trash"), [
        "That day, police got a warrant and searched his house. They did not find Robert.",
        "They found police badges, handcuffs, driver's licences in other people's names, a high school class ring engraved J.A.S., and, in a kitchen trash can, a receipt from a photo counter."]),
    (stage("Round the clock", "Two teams of two officers", "12-hour shifts", "His car impounded"), [
        "There was not enough to arrest him. So Des Plaines police put him under watch, around the clock. Two officers at a time, in twelve-hour shifts."]),
    (big(["“My", "bodyguards.”"], 1, 130, "chicagonight"), [
        "Gacy treated it like a game. He introduced the officers to his friends as his bodyguards, and invited them to breakfast and dinner.",
        "He broke traffic laws in front of them, and more than once lost them on the road."]),
    (source("candi_clowns", "CRIME + INVESTIGATION UK  ·  trial article"), [
        "Over one of those meals, he talked about his business, his marriages and his clowning. Then he said, you know, clowns can get away with murder."]),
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
        "The same day, Gacy's former wife told detectives about John Butkovich, the worker who had vanished in 1975."]),
    (stage("The receipt", "Traced December 18", "Kimberly Byers, 17", "She borrowed Robert's parka", "Left the receipt in the pocket"), [
        "Then the photo receipt was traced to a seventeen year old co-worker of Robert, Kimberly Byers.",
        "She had borrowed Robert's parka that evening, put the receipt in the pocket, and handed the jacket back to him just before he walked out."]),
    (source("suntimes_receipt", "CHICAGO SUN-TIMES  ·  24 June 2016"), [
        "Kozenczak later wrote that he ran down the hall to the evidence bag, and there it was. The bright red receipt he had taken from Gacy's garbage.",
        "It was the first proof that Robert Piest had been in the house on Summerdale."]),
    (stage("Michael Rossi", "A PDM worker", "Summer 1977", "Ten bags of lime in the crawl space"), [
        "That same evening, a young employee, Michael Rossi, told detectives that in the summer of 1977, Gacy had him spread ten bags of lime in the crawl space."]),
    (S("night", date="DECEMBER 19, 1978", cap=["Inside Gacy's house", "Officer Robert Schultz"], bg="snowstreet"), [
        "On December the nineteenth, Gacy invited the officers watching him inside his house again.",
        "Officer Robert Schultz used the bathroom. The heating came on, and a smell came out of the vent."]),
    (source("deseret_duct", "DESERET NEWS / ASSOCIATED PRESS  ·  10 May 1994"), [
        "He caught a scent like rotting flesh coming from a heating duct. The first search had missed it, because the house had been cold."]),
    (stage("December 20", "David Cram: trenches, 2 ft wide", "6 ft long, 2 ft deep", "The size of graves"), [
        "The next day, another worker, David Cram, told detectives about the trenches he had dug under the house.",
        "Two feet wide, six feet long and two feet deep. The size of graves."]),
    (S("night", date="DECEMBER 20, 1978  ·  EVENING", cap=["His lawyers' office, Park Ridge", "Sam Amirante"], bg="chicagonight"), [
        "That night, Gacy went to his lawyers' office, unshaven and drinking. He was suing the Des Plaines police to make them stop following him.",
        "His lawyer, Sam Amirante, put the newspaper on the desk. Gacy pointed to the story about Robert Piest. According to his lawyer, these were his words."]),
    (S("call", who="John Wayne Gacy", when="To his lawyers · December 20, 1978", bg="chicagonight"), [
        "This boy is dead. He's dead. He's in a river."]),
    (stage("A rambling confession", "Through the night", "“At least thirty”", "Most under the house"), [
        "He talked until the early morning. He said he had killed at least thirty people, and buried most of them under his house."]),
    (source("candi_rohde", "CRIME+INVESTIGATION  ·  The trial of John Wayne Gacy"), [
        "The next morning he drove to see a friend, a fellow contractor named Ronald Rohde. Rohde later told the court that Gacy hugged him and cried. These are his words, as recorded."]),
    (S("call", who="John Wayne Gacy", when="To his friend Ronald Rohde · December 21, 1978", bg="snowstreet"), [
        "I've been a bad boy. I killed thirty people, give or take a few."]),
    (stage("December 21", "A rosary on the expressway", "His father's grave", "Fear he will kill himself"), [
        "The officers watched him drive along the expressway holding a rosary to his chin. He visited his father's grave.",
        "Fearing he might take his own life, police arrested him on a minor drug charge, to keep him in custody."]),
    (S("night", date="DECEMBER 21, 1978  ·  4:30 PM", cap=["Second search warrant granted", "The crawl space"], bg="snowstreet"), [
        "At four thirty that afternoon, a judge signed the second search warrant. The next morning, Gacy's lawsuit against the police was due in court."]),
    (stage("The crawl space", "Flooded: the pump unplugged", "28 by 38 feet", "Evidence technician Daniel Genty"), [
        "The crawl space was flooded. Gacy had unplugged the pump. Police plugged it back in and waited for the water to drain.",
        "Then evidence technician Daniel Genty crawled in and began to dig. Within minutes, he found human remains."]),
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
    (stage("December 22, 1978", "A formal statement", "About thirty young men", "Robert: “in the river”"), [
        "In the early hours of December the twenty-second, with his lawyers present, Gacy confessed to killing about thirty young men.",
        "He admitted luring Robert Piest to his house and killing him, then throwing his body from the Interstate 55 bridge into the Des Plaines River."]),
    (S("photo", img="exhume", cap=["Chicago Tribune, December 23, 1978: removing remains from 8213 West Summerdale"]), [
        "Gacy drew a map of the crawl space for police. Day after day, as Chicago watched on live television, victims were carried out of the house in the snow."]),
    (S("counter", items=[[26, "in the crawl space"], [3, "elsewhere on the property"], [4, "from the river"]], bg="exhume"), [
        "Twenty-six young men and boys in the crawl space. Three more elsewhere on the property. Four recovered from the Des Plaines River.",
        "Gacy had planned to cover the whole crawl space in concrete in January 1979."]),
    (S("photo", img="rivermap", cap=["The Des Plaines River, south-west of Chicago"]), [
        "On April the ninth, 1979, a man walking a towpath in Grundy County found a body in the roots at the edge of the river.",
        "Dental records showed it was Robert Piest. His family could finally bury him."]),
    (S("photo", img="courthouse", cap=["Cook County Criminal Court Building, Chicago"]), [
        "The trial began on February the sixth, 1980, before Judge Louis Garippo. The jury came from Rockford, because so much had been written about the case in Chicago."]),
    (stage("The defence", "Not guilty by reason of insanity", "“Bad Jack”, he claimed", "Prosecution: sane and in control"), [
        "His lawyers argued he was insane. Gacy claimed another personality, a policeman he called Jack, had committed the crimes.",
        "Prosecutors showed how carefully he had planned, and how hard he had worked not to be caught."]),
    (stage("The witnesses", "Survivors Donnelly and Rignall", "Workers Cram and Rossi", "Families of the victims"), [
        "Survivors testified, and broke down on the stand. Cram and Rossi told the jury about the trenches and the lime. Mothers told the court about their sons."]),
    (big(["The trap door."], 1, 130, "courthouse"), [
        "In his closing argument, prosecutor William Kunkle took down the photographs of the identified victims from a display board.",
        "He asked the jury to show Gacy the same pity he had shown them, and threw the photos into the open trap door of the crawl space, which stood in the courtroom as evidence."]),
    (S("counter", items=[[33, "murder convictions"], [1, "hour and 50 minutes"], [12, "death sentences"]], title="March 1980: guilty", bg="courthouse"), [
        "The jury took less than two hours. On March the twelfth, 1980, Gacy was found guilty of thirty-three murders.",
        "The next day he was sentenced to death, for each murder committed after Illinois brought back the death penalty in 1977."]),
    (S("photo", img="stateville", cap=["Stateville Correctional Center, Illinois"]), [
        "He spent fourteen years on death row. He painted pictures, gave interviews, and took back his confession. He lost every appeal.",
        "He was executed by lethal injection at Stateville prison, just after midnight on May the tenth, 1994."]),
    (source("deseret_kunkle", "DESERET NEWS / ASSOCIATED PRESS  ·  10 May 1994"), [
        "Outside, relatives of his victims kept vigil. Prosecutor William Kunkle, who watched the execution, said Gacy got a much easier death than any of his victims."]),
    (stage("A law for missing children", "1984: Missing Child Recovery Act", "No more 72-hour wait", "Later: the Amber Alert network"), [
        "Something good did come from the case. In 1978, Illinois police had to wait seventy-two hours before searching for a missing child.",
        "Gacy's own lawyer, Sam Amirante, wrote the rules that ended that wait in 1984. Other states followed, and the network grew into today's Amber Alerts."]),
    (stage("The unnamed", "Eight victims without names", "Dental records only", "Some records lost forever"), [
        "But when the trial ended, eight of his victims still had no names. In 1979, investigators had only dental records and X-rays. For some families, those records no longer existed."]),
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
    (stage("Still unnamed", "Body 10", "Body 13", "Body 21", "Body 26", "Body 28"), [
        "Five of Gacy's victims are still unidentified. Somewhere, there may be families who never learned where their sons went."]),
    (stage("Remember them", "Timothy McCoy", "John Butkovich", "Gregory Godzik", "John Szyc", "Robert Piest"), [
        "Remember them by name. Timothy McCoy. John Butkovich. Darrell Samson. Randall Reffett. Samuel Stapleton. Michael Bonnin. William Carroll. James Haakenson. Rick Johnston.",
        "Kenneth Parker. Michael Marino. William Bundy. Francis Alexander. Gregory Godzik. John Szyc. Jon Prestidge. Matthew Bowman. Robert Gilroy. John Mowery.",
        "Russell Nelson. Robert Winch. Tommy Boling. David Talsma. William Kindred. Timothy O'Rourke. Frank Landingin. James Mazzara. And Robert Piest.",
        "And the five young men who are still waiting for their names."]),
    (big(["How was he", "missed for so long?"], 1, 106, "chicagonight"), [
        "One question still haunts this case. Parents called. Survivors reported him. Police traced a missing boy's car to his door. How was he missed for so long?",
        "Tell us what you think in the comments, and follow for the next case."]),
]

CHAPTERS = [C1, C2, C3, C4, C5]
