"""Case 006: Richard Ramirez, the Night Stalker. Each scene is (animation, narration lines).
Facts: archival_record.md (Wikipedia, revision 1389858996), Los Angeles Magazine (15 May 2017), LA Times (5 Sep 1985, 23 Oct 2009), CNN (7 Jun 2013).
Written to the 2026-12-16 hook rules: shocking moment first, a promise, a cliffhanger at the end of every chapter, one question for the viewer.
No gore: what was done to victims is said in plain words, never described in detail."""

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
    "mug84": M + "01_Richard_Ramirez_1984_mug_shot.jpg", "cdcr": M + "02_Richard_Ramirez_CDCR.jpg",
    "court": M + "03_Richard_Ramirez_escorted_by_sheriffs_from_court.jpg",
    **{n: E + n + ".jpg" for n in ["lanight", "sgvalley", "whittier", "montereypark", "glendale", "missionviejo", "goldengate", "tenderloin",
                                   "boyleheights", "eastla", "koreatown", "elpaso", "sanquentin", "courthouse", "greyhound", "freeway"]},
}
OUT = "Night_Stalker_full_documentary.mp4"
FOCUS = {"mug84": 0.27, "cdcr": 0.3}   # tall photos: keep the face in frame (0 = top of the photo)
STYLE = 2          # 2026-12-17 edit style (see 000_MUST_READ, Step 7): fast cuts, date chips, name tags, headline cards, light leaks
TITLE = "The Night Stalker"
MAPS = {}
# used when a location photo could not be downloaded (every chain ends at a case photo)
FALLBACK = {"lanight": "court", "sgvalley": "lanight", "whittier": "sgvalley", "montereypark": "sgvalley", "glendale": "lanight", "missionviejo": "sgvalley",
            "goldengate": "lanight", "tenderloin": "lanight", "boyleheights": "eastla", "eastla": "lanight", "koreatown": "lanight", "elpaso": "lanight",
            "sanquentin": "cdcr", "courthouse": "court", "greyhound": "lanight", "freeway": "lanight"}
MONTAGE = ["mug84", "lanight", "court", "missionviejo", "goldengate", "boyleheights", "cdcr", "freeway", "sanquentin"]
CREDIT_TAIL = "Case photos via Wikimedia Commons: mug shots public domain; court photo CC BY 4.0 (see sources.md).\n"

KEYS = """Ramirez police murder murders Stalker Avia fingerprint Toyota Romero Carrillo Salerno Feinstein Satan Hubbard Boyle Heights
Whittier Rosemead Monterey Glendale Mission Viejo Koreatown Tucson DNA guilty death San Quentin Leung Erickson Carns""".split()

C1 = [
    (S("night", date="AUGUST 31, 1985", place="East Los Angeles", cap=[], bg="eastla", tag="East L.A. today"), [
        "Saturday, August the thirty-first, 1985. Early morning in East Los Angeles.",
        "A thin man dressed in black steps off a bus from Arizona and walks into a small store."]),
    (big(["His own face,", "on the front page."], 1, 116, "lanight"), [
        "On the rack by the counter are the morning papers. On the front page is his own face.",
        "Behind him, a group of older women begin to point. One word goes around the store in Spanish. El matador. The killer."]),
    (S("photo", img="mug84", name="Richard Ramirez", tag="Real photo · police, December 1984", side=["Richard Ramirez", "25 years old", "Police photo, December 1984", "Released to the public August 29, 1985"]), [
        "For months, a man had been slipping into homes across Los Angeles while families slept.",
        "Two days earlier, the police had finally put a name to him. Now everyone in California knew his face."]),
    (S("counter", items=[[13, "murders"], [5, "attempted murders"], [14, "months of fear"]], bg="sgvalley"), [
        "He would be convicted of thirteen murders and five attempted murders.",
        "For fourteen months, nobody knew who he was."]),
    (big(["A boy.", "A fingerprint.", "A street."], 2, 120), [
        "By the end of this video, you will see the three things that finally stopped him.",
        "A thirteen year old boy who would not go back to bed. A single fingerprint. And a street full of neighbours who would not let him go."]),
    (stage("Summer 1985", "A heat wave", "Windows left open at night", "Locks and window bars sold out", "Gun sales soared"), [
        "That summer, Southern California sweltered in a heat wave. Many homes had no air conditioning, so people slept with their windows open.",
        "By August, stores were selling out of deadbolts and window bars. Gun sales soared.",
        "The newspapers had a name for the man they feared. The Night Stalker."]),
    (S("chapter", n="CASE FILE 006", title="The Night Stalker", sub="Los Angeles and San Francisco · 1984 to 1985", bg="lanight"), [
        "This is the case of Richard Ramirez."]),
    (stage("This film follows", "A boy from El Paso", "Fourteen months of attacks", "A leak that nearly ruined the hunt", "The morning he ran out of places to hide"), [
        "It is the story of a boy from El Paso who became a predator, of the detectives who would not give up, of a mistake that almost let him escape, and of the morning he ran out of places to hide."]),
    (S("chapter", n=1, title="The boy from El Paso", sub="1960 to 1984", bg="elpaso"), [
        "Part one. The boy from El Paso."]),
    ({**stage("El Paso, Texas", "Born February 29, 1960", "Youngest of five children", "Parents from Mexico"), "bg": "elpaso"}, [
        "Ricardo Leyva Muñoz Ramirez was born in El Paso, Texas, on February the twenty-ninth, 1960.",
        "He was the youngest of five children of Mexican immigrants."]),
    ({**stage("A hard home", "A violent father who drank", "Knocked unconscious before age six", "Later: epilepsy"), "bg": "elpaso"}, [
        "His father worked on the railway. He drank, and he was violent at home.",
        "Before the age of six, the boy was knocked unconscious more than once. He later developed epilepsy."]),
    (stage("His cousin Miguel", "A soldier back from Vietnam", "Stories and photos of killing", "Taught him to move unseen"), [
        "At about twelve, he fell under the spell of an older cousin, Miguel, a soldier back from the Vietnam War.",
        "Ramirez later claimed that this cousin showed him photographs of women he had hurt and killed in the war, and taught him how to move without being seen."]),
    (big(["May 4, 1975."], 0, 130, "elpaso"), [
        "On May the fourth, 1975, when Ramirez was fifteen, he was in the room when that cousin shot his own wife dead during an argument.",
        "The cousin was found not guilty by reason of insanity. Ramirez later said that the killing fascinated him."]),
    ({**stage("The teenage years", "Drink and drugs from age ten", "Break-ins", "An interest in Satanism"), "bg": "elpaso"}, [
        "He had started drinking and smoking marijuana at ten.",
        "As a teenager he broke into homes, and he became fascinated by Satanism and the occult."]),
    (stage("A hotel job", "A master key", "Stealing from sleeping guests", "Charges dropped"), [
        "At a hotel job, he used a master key to steal from guests while they slept.",
        "He was caught attacking a woman in her room. The charges were dropped when the couple, who lived in another state, would not come back to testify."]),
    (stage("California, 1982", "Age 22", "Cocaine", "Cheap hotels in L.A. and San Francisco", "Stolen cars"), [
        "In 1982, at twenty-two, he moved to California.",
        "He drifted between cheap hotels in Los Angeles and San Francisco, took cocaine, and paid for it by stealing cars and breaking into houses."]),
    (big(["Nobody connected", "the first murder", "for 25 years."], 2, 100, "tenderloin"), [
        "On April the tenth, 1984, a nine year old girl named Mei Leung was killed in the basement of her building in San Francisco's Tenderloin district.",
        "For twenty-five years, nobody knew who had done it."]),
]

C2 = [
    (S("chapter", n=2, title="Fourteen months", sub="June 1984 to August 1985", bg="sgvalley"), [
        "Part two. Fourteen months."]),
    (S("night", date="JUNE 28, 1984", cap=["Glassell Park, Los Angeles", "Jennie Vincow, 79"], bg="lanight", tag="Los Angeles today", word=["A FINGERPRINT", 1]), [
        "On June the twenty-eighth, 1984, seventy-nine year old Jennie Vincow was found murdered in her apartment in Glassell Park, Los Angeles.",
        "The killer had come in through an open window. He left a fingerprint on the window screen. In 1984, nobody could match it."]),
    (stage("December 1984", "Arrested for car theft", "Photographed", "Fingerprinted"), [
        "Months later, in December, Ramirez was arrested for stealing a car.",
        "Police took his photograph and his fingerprints. Remember that photograph. It matters later."]),
    (S("night", date="MARCH 17, 1985", cap=["Rosemead", "Maria Hernandez, 22, survives", "Dayle Okazaki, 34, is killed"], bg="gen:city"), [
        "On March the seventeenth, 1985, he waited in the garage of a condominium in Rosemead.",
        "He shot twenty-two year old Maria Hernandez. The bullet struck the keys she had raised to protect her face, and she survived.",
        "Inside, he shot her roommate, Dayle Okazaki, who was thirty-four. She died instantly."]),
    (S("night", date="MARCH 17, 1985  ·  ONE HOUR LATER", cap=["Monterey Park", "Veronica Yu, 30"], bg="montereypark", tag="Monterey Park today"), [
        "Less than an hour later, in Monterey Park, he pulled thirty year old Tsai-Lian Yu, known as Veronica, from her car and shot her. She died on the way to hospital."]),
    (stage("The press gives him names", "The Walk-In Killer", "The Valley Intruder", "Curly hair, rotting teeth"), [
        "Two murders and an attempted third in one day. The press called the unknown man the Walk-In Killer, and the Valley Intruder.",
        "Survivors described curly hair, staring eyes, and badly rotting teeth."]),
    (S("night", date="MARCH 27, 1985  ·  AROUND 2:00 AM", cap=["Outside Whittier", "Vincent Zazzara, 64", "Maxine Zazzara, 44"], bg="gen:city"), [
        "Ten days later, at about two in the morning, he entered a home just outside Whittier.",
        "He killed Vincent Zazzara, who was sixty-four, and his wife Maxine, who was forty-four. What he did to her was so savage that police knew they were dealing with something new."]),
    (big(["A shoe print", "in the flower bed."], 1, 112, "whittier"), [
        "But outside, in the soft earth of a flower bed, he left a clear shoe print.",
        "Police photographed it and made a cast. It came from a sneaker made by a company called Avia."]),
    (stage("May 1985", "Monterey Park: Bill Doi, 66, killed", "Monrovia: Mabel Bell, 83", "and Florence Lang, 81", "A pentagram drawn on the wall"), [
        "In May, he shot Bill Doi, sixty-six, in Monterey Park. Doi died in hospital. His wife Lillian survived.",
        "Two weeks later, in Monrovia, he attacked two elderly sisters, Mabel Bell and Florence Lang, with a hammer. Both later died.",
        "This time he drew a pentagram, the symbol of Satanism, on the walls."]),
    (stage("July 1985", "Arcadia: Mary Louise Cannon, 75", "Sierra Madre: Whitney Bennett, 16, survives", "Monterey Park: Joyce Nelson, 60"), [
        "In July the pace became frantic. Mary Louise Cannon, seventy-five, was killed in Arcadia.",
        "Sixteen year old Whitney Bennett was beaten in her bed in Sierra Madre. She survived.",
        "Joyce Nelson, sixty, was beaten to death in Monterey Park. Again, police found the print of an Avia shoe."]),
    (big(["“Swear", "on Satan.”"], 1, 130, "lanight"), [
        "To the women he let live, he said the same strange words.",
        "He made them swear on Satan that they were not hiding anything from him."]),
    (stage("July 20, 1985", "Glendale: Maxon and Lela Kneiding", "Sun Valley: Chainarong Khovananth", "Somkid Khovananth survives"), [
        "On July the twentieth, he killed Maxon and Lela Kneiding in Glendale.",
        "The same night, in Sun Valley, he shot Chainarong Khovananth in his sleep, and attacked his wife Somkid while their eight year old son was in the house."]),
    (S("night", date="AUGUST 8, 1985  ·  AFTER 2:30 AM", cap=["Diamond Bar", "Elyas Abowath, 35, is killed", "Sakina Abowath, survives"], bg="gen:highway"), [
        "Two days after another couple in Northridge survived his bullets, he entered a house in Diamond Bar.",
        "He killed Elyas Abowath in his sleep, and attacked his wife Sakina. Their three year old son was the one who ran to the neighbours for help."]),
    ({**stage("A city afraid", "Porch lights on all night", "Big dogs adopted", "Windows nailed shut in the heat"), "bg": "lanight"}, [
        "Los Angeles changed. People left porch lights on all night. Animal shelters reported a run on large dogs.",
        "Families nailed their windows shut and lay awake in the heat."]),
    (big(["He was reading", "every word."], 1, 120, "lanight"), [
        "And all the while, the killer was following the news. He read every word written about him.",
        "Soon, someone would tell him exactly what the police knew."]),
]

C3 = [
    (S("chapter", n=3, title="The leak", sub="The detectives and the shoe", bg="gen:fog"), [
        "Part three. The leak."]),
    (stage("The detectives", "Gil Carrillo, L.A. County Sheriff", "Frank Salerno, Hillside Strangler case", "One man behind it all?"), [
        "Two sheriff's detectives led the hunt. Gil Carrillo, the younger of the two, and Frank Salerno, who had helped solve the Hillside Strangler case.",
        "The attacks were spread across many towns and many police forces. At first, not everyone believed that one man was behind them all."]),
    (stage("What tied the cases", "Bullets from the same guns", "The same shoe print", "Survivors' descriptions"), [
        "But bullets from different scenes matched each other. And the same shoe print kept appearing."]),
    (S("counter", items=[[6, "pairs in that size"], [5, "sent to Arizona"], [1, "sent to Los Angeles"]], title="The Avia sneaker, men's size 11½", bg="lanight"), [
        "The detectives went to the shoe company. In that model and in men's size eleven and a half, only six pairs had been made.",
        "Five had gone to Arizona. Just one pair had gone to a store in Los Angeles.",
        "The killer was wearing it."]),
    (stage("Holdback evidence", "Details only the killer knows", "Used to test confessions", "Kept out of the news"), [
        "Detectives guard details like this. They call it holdback evidence: facts only the killer could know.",
        "If the killer does not know that police have it, he keeps the shoes. And the shoes can convict him."]),
    (S("night", date="AUGUST 18, 1985", cap=["San Francisco", "Peter Pan, 66, is killed", "Barbara Pan, 62, survives"], bg="tenderloin", tag="San Francisco today"), [
        "Then he went north. On August the eighteenth, in San Francisco, he shot Peter Pan, sixty-six, in his sleep.",
        "His wife Barbara was attacked and shot, but survived. On the wall, the killer wrote the words Jack the Knife, and drew a pentagram.",
        "He left the same shoe print. The case was now in two cities."]),
    (big(["The mayor", "told everyone."], 1, 120, "tenderloin"), [
        "When the evidence was linked, San Francisco's mayor, Dianne Feinstein, spoke at a televised press conference.",
        "She revealed details the detectives had kept secret, including the caliber of the gun."]),
    (stage("The detectives' fear", "He watches the news", "He will destroy the evidence"), [
        "The detectives were furious. They knew the killer was watching."]),
    (S("night", date="AUGUST 1985  ·  THAT NIGHT", place="The Golden Gate Bridge", cap=["The shoes go into the water"], bg="gen:fog"), [
        "They were right. That same night, Ramirez walked onto the Golden Gate Bridge and dropped his sneakers into the water."]),
    (stage("Your turn", "The shoe", "The gun", "The face survivors described", "Which would you keep secret?"), [
        "Stop for a moment and think like a detective.",
        "You have three clues. A rare shoe. The size of the gun. And a face that survivors described.",
        "Which would you tell the public, to warn them, and which would you keep secret, to catch him? Tell us in the comments."]),
    (big(["Their trap", "was gone."], 1, 130), [
        "Their best trap was gone.",
        "But six days later, he would make a mistake in front of a thirteen year old boy."]),
]

C4 = [
    (S("chapter", n=4, title="The boy and the fingerprint", sub="Mission Viejo, August 1985", bg="missionviejo"), [
        "Part four. The boy and the fingerprint."]),
    (S("night", date="AUGUST 24, 1985", cap=["Mission Viejo, Orange County", "The Romero family comes home"], bg="gen:highway"), [
        "On August the twenty-fourth, he drove a stolen orange Toyota south to Mission Viejo, in Orange County.",
        "That evening, the Romero family had come home from a camping trip in Mexico. It was too hot to sleep."]),
    (source("lamag_plate", "LOS ANGELES MAGAZINE  ·  15 May 2017"), [
        "Thirteen year old James Romero was still awake after midnight. He went outside to fetch a pillow from the family truck."]),
    (stage("After midnight", "A rustling in the dark", "A minibike in the garage", "Footsteps on the gravel"), [
        "In the backyard he heard a rustling. He thought it was an animal, and went into the garage to work on his minibike.",
        "Then he heard footsteps on the gravel path outside. They stopped right by the garage wall."]),
    (big(["Someone was", "watching him."], 1, 120, "missionviejo"), [
        "Someone had been watching him from the shadows, and had followed him around the house.",
        "James ran inside, and from his bedroom window he saw a tall man dressed in black walk right past."]),
    (stage("He did not go back to bed", "He woke his father", "He ran into the street", "An orange Toyota", "Part of the licence plate"), [
        "He woke his father, shouting that there was a prowler, and ran back out into the street.",
        "The man drove past him in an orange Toyota, and looked right at him. James memorised part of the licence plate and wrote it down."]),
    (stage("A routine report", "Deputies come and go", "Just another prowler"), [
        "Sheriff's deputies came, took the piece of paper, and left. As far as anyone knew, it was just another prowler."]),
    (S("night", date="AUGUST 24, 1985  ·  THE SAME NIGHT", cap=["Mission Viejo", "Bill Carns, 30, survives", "Inez Erickson, 29, survives"], bg="gen:city", word=["“THE NIGHT STALKER WAS HERE”", 1]), [
        "But the man did not leave Mission Viejo. He broke into another home, and shot Bill Carns three times in the head as he slept.",
        "He attacked Carns's fiancée, Inez Erickson. Before he left, he told her, tell them the Night Stalker was here.",
        "Both of them survived. Erickson gave police a detailed description."]),
    (S("night", date="AUGUST 28, 1985", cap=["Koreatown, Los Angeles", "The orange Toyota is found"], bg="koreatown", tag="Koreatown today", word=["ONE FINGERPRINT", 1]), [
        "On August the twenty-eighth, the orange Toyota was found abandoned in Koreatown, Los Angeles.",
        "He had wiped the car clean. But on the rear-view mirror, technicians found a single fingerprint."]),
    (stage("A brand new computer", "California's fingerprint database", "Recently installed", "Only people born after January 1, 1960"), [
        "California had only just installed a new computer system that could search fingerprints automatically.",
        "And it held the prints only of people born after the first of January, 1960."]),
    (big(["Born February 29, 1960.", "Two months inside."], 1, 96, "lanight"), [
        "Richard Ramirez was born on February the twenty-ninth, 1960. Two months inside the limit.",
        "The computer found him. Investigators later called it a near miracle."]),
    (S("photo", img="mug84", side=["The match", "Richard Ramirez", "25, a drifter from Texas", "Car theft, December 1984"]), [
        "The print belonged to a twenty-five year old drifter from Texas, arrested months earlier for stealing a car.",
        "Police had his photograph. Remember it? This is it."]),
    (S("quote", text="We know who you are now, and soon everyone else will. There will be no place you can hide.", who="Police press conference, August 29, 1985", bg="lanight"), [
        "On August the twenty-ninth, police gave that photograph to every newspaper and television station.",
        "At the press conference, they had a message for the killer. We know who you are now, and soon everyone else will. There will be no place you can hide."]),
    (big(["He had", "no idea."], 1, 140, "greyhound"), [
        "He had no idea.",
        "He was on a bus to Arizona."]),
]

C5 = [
    (S("chapter", n=5, title="Hubbard Street", sub="August 31, 1985", bg="boyleheights"), [
        "Part five. Hubbard Street."]),
    (stage("August 30, 1985", "A bus to Tucson", "His brother is not home", "Back to Los Angeles"), [
        "On August the thirtieth, Ramirez took a bus to Tucson, Arizona, to visit his brother. His brother was not home.",
        "So early the next morning, he rode back to Los Angeles. His face was now on almost every front page in California."]),
    ({**stage("The bus station", "Police watch the terminal", "He walks right past them"), "bg": "lanight"}, [
        "Police were watching the bus terminal, in case he tried to leave the city. He walked right past them."]),
    (big(["“El matador!”"], 0, 140, "eastla"), [
        "In a store in East Los Angeles, the women recognised him. On the front page of the Spanish language paper La Opinión was his face, under the headline Invasor Nocturno. Night Invader.",
        "He ran."]),
    (S("night", date="AUGUST 31, 1985  ·  AROUND 7:45 AM", place="Boyle Heights, Los Angeles", cap=["Across the Santa Ana Freeway"], bg="eastla", tag="The area today", bgs=["eastla", "boyleheights"]), [
        "He sprinted across the Santa Ana Freeway, into the neighbourhood of Boyle Heights.",
        "He tried to steal a Ford Mustang. Two residents, Faustino Pinon and Jose Burgoin, pulled him out of it."]),
    ({**stage("Hubbard Street", "He grabs at a woman's car keys", "Manuel De La Torre", "A metal fence post"), "bg": "boyleheights"}, [
        "He ran across the street and tried to grab the car keys of a woman named Angelina De La Torre.",
        "Her husband, Manuel, saw it, and went after him with a metal fence post."]),
    (big(["More than ten", "neighbours", "chased him."], 2, 116, "boyleheights"), [
        "More than ten residents, among them Jose Burgoin's sons, chased him down Hubbard Street.",
        "They caught him, held him down, and did not let go."]),
    (source("cnn_neighbors", "CNN  ·  7 June 2013"), [
        "At around eight in the morning, sheriff's deputies arrived and took a badly beaten Richard Ramirez into custody."]),
    ({**stage("Ordinary people", "No badges", "No guns", "They would not let him go"), "bg": "boyleheights"}, [
        "After fourteen months of terror, the Night Stalker was caught by people with no badges and no guns. Just neighbours who would not let him go."]),
    (S("chapter", n=6, title="The trial", sub="1988 to 2013", bg="courthouse"), [
        "Part six. The trial."]),
    (S("photo", img="court", cap=["Escorted from court after a preliminary hearing"]), [
        "In court, he seemed to enjoy the attention. At his first appearance he raised a hand with a pentagram drawn on it, and shouted, Hail Satan."]),
    ({**stage("A long trial", "Jury selection: July 22, 1988", "A metal detector at the door", "A juror shot by her boyfriend"), "bg": "courthouse"}, [
        "Jury selection began in July 1988. A metal detector was installed after jail staff overheard a plan to smuggle in a gun.",
        "During the trial, a juror, Phyllis Singletary, was shot dead by her boyfriend. It had nothing to do with Ramirez, but the jury was terrified."]),
    (S("counter", items=[[43, "charges"], [13, "murders"], [19, "death sentences"]], title="September 20, 1989: guilty on every count", bg="courthouse"), [
        "On September the twentieth, 1989, he was found guilty of all forty-three charges, including thirteen murders.",
        "He was sentenced to death. The judge spoke of cruelty, callousness and viciousness beyond any human understanding."]),
    (source("lamag_disney", "LOS ANGELES MAGAZINE  ·  15 May 2017"), [
        "After he was sentenced to death, he told reporters this."]),
    (S("call", who="Richard Ramirez", when="To reporters, after the death sentence · 1989", bg="courthouse"), [
        "Big deal. Death always went with the territory. See you in Disneyland."]),
    (S("counter", items=[[1.8, "the cost of the trial", {"pre": "$", "suf": "M", "dec": 1}]], title="California's most expensive murder trial, until O.J. Simpson", bg="courthouse"), [
        "The trial cost one point eight million dollars, the most expensive murder trial in California's history at the time, until the O.J. Simpson case."]),
    (S("photo", img="sanquentin", cap=["San Quentin State Prison"]), [
        "He went to death row at San Quentin. Strangers wrote him letters. In 1996, he married one of them in the prison."]),
    (S("headline", pub="Los Angeles Times", date="23 October 2009", title="DNA links 'Night Stalker' to girl's 1984 slaying, S.F. police say",
       mark=["DNA", "links", "1984", "slaying"], bg="tenderloin"), [
        "Then, in 2009, San Francisco police matched his DNA to the 1984 murder of Mei Leung. Twenty-five years later, her family had a name."]),
    (big(["A second person's DNA.", "Still no name."], 1, 100, "tenderloin"), [
        "Years after that, officials revealed DNA from a second, unnamed person at that scene, a question that is still open."]),
    (S("headline", pub="CNN", date="7 June 2013", title="Serial killer Richard Ramirez, known as ‘Night Stalker,’ dead at 53",
       mark=["dead", "at", "53"], img="cdcr", who="Richard Ramirez", whoSub="Prison photo", bg="sanquentin"), [
        "He was never executed. On June the seventh, 2013, Richard Ramirez died of cancer in hospital, at fifty-three, after more than twenty years on death row."]),
    (stage("What changed", "Computer fingerprint searches", "Guarding holdback evidence", "The public as witnesses"), [
        "The case changed policing. It showed what computers could do with a single fingerprint, and why police must guard what only the killer knows."]),
    (S("headline", pub="Los Angeles Magazine", date="15 May 2017", title="How a 13-Year-Old Boy Brought Down L.A.’s Most Notorious Serial Killer",
       mark=["13-Year-Old", "Boy"], bg="boyleheights"), [
        "And it showed how much ordinary people can do, from a boy with a pencil to a street full of neighbours."]),
    (stage("Remember them", "Dayle Okazaki", "Veronica Yu", "Vincent and Maxine Zazzara", "Bill Doi", "Mei Leung"), [
        "Remember the people, not the nickname. Jennie Vincow. Dayle Okazaki. Veronica Yu. Vincent and Maxine Zazzara. Bill Doi. Mabel Bell and Florence Lang.",
        "Mary Louise Cannon. Joyce Nelson. Maxon and Lela Kneiding. Chainarong Khovananth. Elyas Abowath. Peter Pan. Mei Leung.",
        "And the survivors, who lived to tell police what they saw."]),
    (big(["Should police", "share the clues?"], 1, 110, "lanight"), [
        "One question is still argued about in police colleges. When a killer is free, should the public be told what the police know?",
        "Tell us what you think in the comments, and follow for the next case."]),
]

CHAPTERS = [C1, C2, C3, C4, C5]
