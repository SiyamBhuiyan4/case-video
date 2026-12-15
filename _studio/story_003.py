"""Case 003: Dennis Rader (BTK). Each scene is (animation, narration lines). Facts come from the case files."""

def S(k, **kw):
    return {"k": k, **kw}

def source(i, pub):
    return S("source", id=i, pub=pub)

E, M = "extra/", "../media/"
IMAGES = {
    "letter": M + "01_BTKLetter2004.jpg", "chief": M + "02_BTK_Now_Call_the_Chief.png",
    "license": M + "03_BTK_victim_Vicki_Wegerle_s_license.jpg", "young": M + "04_Dennis_Rader_1963.jpg",
    "airman": M + "05_Dennis_Rader_Airman_Portrait.jpg", "interrogation": M + "06_Dennis_Rader_interrogation.jpg",
    "fox": M + "07_Nancy_Fox_BTK_victim.png", "otero": M + "08_Otero_family_-_BTK_victims.jpg",
    **{n: E + n + ".jpg" for n in ["wichita", "downtown", "university", "library", "courthouse", "prison", "parkcity"]},
}
OUT = "BTK_Killer_full_documentary.mp4"
TITLE = "BTK: Dennis Rader"
MAPS = {}
FALLBACK = {"downtown": "wichita", "university": "wichita", "library": "wichita", "courthouse": "wichita", "prison": "wichita", "parkcity": "wichita",
            "wichita": "letter"}

KEYS = """Rader BTK Wichita Kansas police floppy disk Otero Bright Vian Fox Hedge Wegerle Davis Landwehr DNA church Lutheran
Dennis letter arrested guilty murders killer alarm Rex""".split()

CNN_PLEA = "CNN  ·  27 June 2005"
CNN_SENT = "CNN  ·  August 2005"
FOX = "FOX NEWS  ·  27 February 2005"

C1 = [
    (S("stage", paint="disk", title="February 2005"), [
        "February 2005. A small purple computer disk arrives at a television station in Wichita, Kansas.",
        "It comes from a killer who had haunted this city for more than thirty years."]),
    (S("quote", paint="desk", text="Can I communicate with Floppy and not be traced to a computer. Be honest.", who="A question the killer sent to police, January 2005"), [
        "Weeks earlier, he had asked the police a question.",
        "Can I communicate with a floppy disk, and not be traced to a computer? Be honest."]),
    (S("big", lines=["He asked", "the police", "to be honest"], size=130, red=2, paint="wall"), [
        "He asked the very people hunting him to tell him the truth.",
        "And he believed their answer."]),
    (S("counter", items=[[10, "people murdered"], [31, "years unsolved"], [175, "years, minimum sentence"]], paint="wall"), [
        "By then he had murdered ten people.",
        "He had stayed free for thirty-one years.",
        "He would be sentenced to at least one hundred and seventy-five years in prison."]),
    (S("photo", img="interrogation", cap=["Under questioning, 2005"], side=None), [
        "When detectives finally sat across from him, the man at the table was no drifter and no stranger."]),
    (S("stage", paint="suburb", title="The man next door", chips=["Husband and father of two", "Scout leader", "Church council president", "City compliance officer"]), [
        "He was a husband and a father of two.",
        "A scout leader.",
        "The president of his church council.",
        "And a city officer who checked how long his neighbors let their grass grow."]),
    (S("stage", paint="desk", title="What this film follows", chips=["The crimes", "The taunting letters", "The long silence", "One small disk"]), [
        "This film follows four things. What he did, how he taunted a city, why he went silent for so long, and the one small mistake that ended it."]),
    (S("chapter", n="CASE FILE 003", title="The BTK Killer", sub="Wichita and Park City, Kansas", bg="wichita"), [
        "This is the case of Dennis Rader, the man who named himself BTK."]),
    (S("big", lines=["BTK", "Bind. Torture. Kill."], size=150, red=1, paint="desk"), [
        "The letters stood for his own method. Bind, torture, kill."]),
    (S("stage", paint="suburb", title="Wichita, 1974", chips=["The “Air Capital of the World”", "Boeing, Cessna, Beechcraft", "A churchgoing city"]), [
        "In the early nineteen seventies, Wichita called itself the Air Capital of the World.",
        "Boeing, Cessna and Beechcraft gave people steady work. It was a churchgoing city, where families felt safe in their own homes.",
        "The big murder cases on the news seemed to belong to places far away."]),
    (S("chapter", n=1, title="The mask of an ordinary man", sub="Who was Dennis Rader?", bg="parkcity"), [
        "Part one. The mask of an ordinary man."]),
    (S("photo", img="young", side=["Senior year", "Wichita Heights", "High School", "1963"]), [
        "Dennis Lynn Rader was born on March the ninth, 1945, in Pittsburg, Kansas, the oldest of four sons.",
        "He grew up in Wichita. He liked comic books, fishing and the cub scouts."]),
    (S("stage", paint="suburb", title="An ordinary boy", chips=["Mother: a bookkeeper", "Father: a former Marine", "Bagged groceries to buy a car", "Left college after a year"]), [
        "His mother was a bookkeeper. His father had been a Marine, and worked for the Kansas gas service.",
        "In later years, he said he had felt neglected as a child.",
        "At high school he bagged groceries to save for a car. He tried college in Kansas, got average grades, and left after a year."]),
    (S("stage", paint="window", title="What nobody saw", chips=["Cruelty to animals", "Spying on women", "Secret violent fantasies"]), [
        "What nobody saw was the other side.",
        "He later admitted that as a boy he hurt animals, and spied on women who lived nearby.",
        "He carried violent fantasies that he told no one about."]),
    (S("photo", img="airman", side=["U.S. Air Force", "1966 to 1970", "Staff sergeant", "Honorable discharge"]), [
        "In 1966 he joined the United States Air Force.",
        "He served in Texas and Alabama, then overseas, including Japan.",
        "He left in 1970 as a staff sergeant, with an honorable discharge."]),
    (S("stage", paint="suburb", title="Back in Kansas", chips=["1971: marries Paula Dietz", "Assembler at the Coleman company", "Studies administration of justice"]), [
        "Back in Kansas, he married Paula Dietz in 1971.",
        "For a year he worked as an assembler at the Coleman company, a maker of camping equipment.",
        "Later he studied at Wichita State University. His degree was in the administration of justice."]),
    (S("big", lines=["His wife and children", "suspected nothing"], size=112, red=1, paint="suburb"), [
        "All of his known murders were committed while he was married.",
        "His wife and children never suspected him."]),
    (S("symbol", icon="house", label="Alarm installer, 1974 to 1988", sub="Many customers were frightened of BTK", size=84, paint="suburb"), [
        "And from 1974, he took a job installing burglar alarms for a security company called A D T.",
        "Many of the people who hired him wanted protection from the killer. The killer was in their home, fitting the alarm."]),
    (S("stage", paint="search", title="Factor X", chips=["His name for the hidden self", "Stalking notes", "A bag of tools", "Stolen keepsakes"]), [
        "Rader had a name for the thing inside him. He called it Factor X.",
        "He watched people and wrote down their routines.",
        "He kept a bag of tools ready.",
        "And from the people he attacked, he took things to keep."]),
    (S("stage", paint="desk", title="The rule keeper", chips=["Nicknamed the “blue book man”", "Scolded coworkers", "Followed every rule at work"]), [
        "At the alarm company, coworkers gave him a nickname. The blue book man.",
        "He followed the office rule book closely, and scolded people who did not.",
        "It is one of the strangest parts of this story. A man obsessed with rules, who broke the most basic one of all."]),
]

C2 = [
    (S("chapter", n=2, title="January 1974", sub="The Otero family", bg="wichita"), [
        "Part two. January 1974."]),
    (S("photo", img="otero", side=["The Otero family", "Joseph, 38", "Julie, 33", "Josephine, 11", "Joseph Junior, 9"]), [
        "Joseph Otero was a thirty-eight year old Air Force veteran. His wife Julie was thirty-three.",
        "They lived in Wichita with their five children."]),
    (S("stage", paint="suburb", title="Chosen at random", chips=["He noticed Julie on the school run", "Weeks of watching"]), [
        "Rader did not know them. After his arrest, he said he had noticed Julie taking the children to school.",
        "For two or three weeks, he watched the house and learned their mornings."]),
    (S("night", mode="prowl", date="JANUARY 15, 1974", cap=["He climbed the fence and cut the telephone line"]), [
        "On the morning of January the fifteenth, Rader walked up to their house.",
        "He climbed the fence and cut the telephone line."]),
    (S("night", mode="room", cap=["He claimed to be a wanted man who only needed food and a car"]), [
        "He forced his way inside with a pistol.",
        "He told the family he was wanted in California, and that he only needed food, money and a car.",
        "He had expected only the mother and the children. Joseph was at home too."]),
    (S("big", lines=["Four lives", "in one morning"], size=140, red=1, paint="suburb"), [
        "The family did what he asked, hoping he would leave.",
        "He did not. That morning he killed Joseph, Julie, and their two youngest children, Josephine and Joseph Junior."]),
    (S("symbol", icon="house", label="The older children came home", sub="Three of them found the scene after school", size=86, paint="suburb"), [
        "The three older children had been at school.",
        "It was they who came home and found their family."]),
    (S("stage", paint="suburb", title="He went back", chips=["He left in the family car", "A dropped knife", "He returned for it"]), [
        "He drove away in the family's own car and left it in a grocery store parking lot.",
        "Then he realized he had dropped a knife in their yard, and he went back to get it."]),
    (S("stage", paint="wall", title="Wrong turns", chips=["A man arrested, then cleared", "Three brothers confess falsely"]), [
        "The police had few answers.",
        "A man was arrested far away, and then cleared by his fingerprints.",
        "Later, three brothers in psychiatric care confessed to the crime. Their confession was false."]),
    (S("night", mode="room", date="APRIL 4, 1974", cap=["He broke in through a rear door and waited"]), [
        "Less than three months after the Oteros, on April the fourth, Rader broke into another home.",
        "It belonged to Kathryn Bright, who was twenty-one. She, too, had worked at the Coleman company.",
        "He waited inside for her to return."]),
    (S("symbol", icon="window", label="He called them “projects”", sub="He swept up the broken glass so she would not notice", size=92, paint="window"), [
        "He called her a project, as he would call the others.",
        "He even swept up the broken glass, so that she would suspect nothing when she walked in."]),
    (S("stage", paint="window", title="She was not alone", chips=["Her brother Kevin, 19"]), [
        "But Kathryn did not come home alone. Her nineteen year old brother Kevin was with her.",
        "At gunpoint, Rader separated the two."]),
    (S("night", mode="gunhand", shots=[[1, 1.6], [1, 2.6]], blood=True), [
        "Kevin broke free and fought him.",
        "Rader shot him in the head, more than once."]),
    (S("night", mode="chase", cap=["Kevin Bright escaped and ran for help"]), [
        "Somehow, Kevin survived. He lay still, waited for his chance, and ran into the street for help.",
        "By the time help arrived, his sister had been badly wounded. Kathryn died that day."]),
    (S("stage", paint="wall", title="A witness", chips=["Kevin Bright saw his face", "No arrest followed", "BTK stayed unknown"]), [
        "Kevin had seen the man's face. It was one of the best chances the police would have for many years.",
        "But his description did not lead them to anyone, and Rader went back to his ordinary life."]),
    (S("chapter", n=3, title="The man who wanted a name", sub="Letters, a phone call and a second wave", bg="downtown"), [
        "Part three. The man who wanted a name."]),
    (S("stage", paint="desk", title="October 1974", chips=["A letter for a newspaper", "Details only the killer knew", "“I did it by myself”"]), [
        "In October 1974, The Wichita Eagle was led to a letter.",
        "It described the Otero crime scene in details that had never been made public.",
        "I did it by myself, the writer said. He also suggested what he should be called."]),
    (S("stage", paint="phone", title="“B.T.K. Help is available”", chips=["A newspaper advertisement", "A phone number to call"]), [
        "A second Wichita newspaper, The Beacon, answered with a small advertisement. B T K, help is available. It gave a telephone number.",
        "Help was not what he wanted."]),
    (S("stage", paint="suburb", title="March 1977", chips=["Shirley Vian Relford", "Her three children locked in a bathroom", "The telephone rings"]), [
        "Then came nearly three quiet years. In that time, his first child was born.",
        "In March 1977, Rader followed a little boy home from a shop. The boy's mother was Shirley Vian Relford.",
        "He forced his way in with a gun, locked her three children in the bathroom, and killed her.",
        "When the family telephone rang, he fled. The children survived."]),
    (S("symbol", icon="file", label="The trick at the door", sub="He showed a boy a photo of his own wife and child", size=92, paint="suburb"), [
        "To get close, he had stopped the five year old boy and pretended to be a detective.",
        "He showed him a photograph and asked whether he knew the people in it. It was a picture of Rader's own wife and child."]),
    (S("photo", img="fox", side=["Nancy Jo Fox", "Twenty-five years old", "December 1977"]), [
        "On December the eighth of that year, he attacked Nancy Jo Fox, a young woman of twenty-five.",
        "He had cut her telephone line and was waiting inside when she came home from work. He killed her there."]),
    (S("stage", paint="phone", title="The next morning", chips=["A call from a phone booth", "The call was recorded"]), [
        "The next morning, the police took a call from a public telephone.",
        "A man calmly told them where they would find a body. The call was recorded.",
        "Two years later, police played that voice to the public. More than a hundred tips came in. None of them led to him."]),
    (S("stage", paint="desk", title="January 1978", chips=["A poem about Shirley Vian", "Traced to a copy machine", "At the university library"]), [
        "In January 1978, he mailed a poem about Shirley Vian.",
        "One of his letters was traced to a copy machine in the library of Wichita State University, where Rader was a student at the time.",
        "Thousands of people used that library. The clue led nowhere."]),
    (S("quote", paint="desk", text="How many do I have to kill, before I get a name in the paper or some national attention?", who="From a letter to KAKE television, February 1978"), [
        "In February 1978, he wrote to the television station KAKE.",
        "How many do I have to kill, before I get a name in the paper or some national attention?"]),
    (S("big", lines=["Wichita learns", "it has a serial killer"], size=104, red=1, paint="suburb"), [
        "Police now told the public the truth. There was a serial killer in Wichita.",
        "People checked their telephone lines when they came home, and many bought alarms."]),
]

C3 = [
    (S("chapter", n=4, title="The silence", sub="1979 to 1991", bg="university"), [
        "Part four. The silence."]),
    (S("photo", img="chief", side=["A hidden message", "Flashed during", "a TV newscast", "1978"]), [
        "Investigators tried something unusual. They knew he watched the local news.",
        "So for a split second, during a broadcast, they flashed a message on the screen. Now call the chief.",
        "Beside it was a drawing of a pair of glasses, taken from one of the scenes.",
        "He did not call."]),
    (S("stage", paint="lab", title="Too early for DNA", chips=["No DNA testing yet", "No database to search", "Evidence kept for later"]), [
        "In those years, there was no DNA testing and no database to search.",
        "The evidence was stored. It would take science a long time to catch up with it."]),
    (S("night", mode="room", date="APRIL 1979", cap=["He waited for hours. She came home late."]), [
        "In 1979, he broke into the home of a sixty-three year old woman named Anna Williams, and waited.",
        "She had been out visiting friends, and she came home late. By then, he had given up and left."]),
    (S("big", lines=["“Why didn't", "you appear?”"], size=140, red=1, paint="desk"), [
        "Two months later, she received a letter. It asked why she had not appeared.",
        "It was signed BTK."]),
    (S("symbol", icon="shoe", label="Then, nothing", sub="The letters stopped. The city hoped he was gone.", size=96, paint="suburb"), [
        "After that, BTK seemed to vanish.",
        "Many detectives came to believe he was dead, in prison, or locked in a hospital.",
        "They were wrong."]),
    (S("stage", paint="suburb", title="April 1985", chips=["Marine Hedge, 53", "His own neighbor", "A scout outing as an alibi"]), [
        "In April 1985, Marine Hedge disappeared. She was fifty-three, and lived just a few doors from Rader.",
        "That night he had been away with his cub scouts. He slipped away from the outing, saying he had a headache.",
        "He broke into her home and waited. Then he killed her."]),
    (S("symbol", icon="file", label="He used his own church", sub="He had keys to the building", size=90, paint="church"), [
        "What he did next shows how far the two lives had crossed.",
        "He took her body to his own church, where he had keys, and took photographs there."]),
    (source("cnn_sent", CNN_SENT), [
        "Years later, a sheriff's investigator described this to the court."]),
    (S("stage", paint="window", title="September 1986", chips=["Vicki Wegerle, 28", "He posed as a telephone repairman"]), [
        "In September 1986, he chose Vicki Wegerle, a twenty-eight year old mother.",
        "He had heard her playing the piano. He arrived dressed as a telephone repairman.",
        "Once inside, he drew a gun and killed her. She fought hard, and scratched his face."]),
    (S("big", lines=["Her husband", "was suspected", "for eighteen years"], size=104, red=2, paint="court"), [
        "He drove away in her car, and passed her husband Bill on the road.",
        "For eighteen years, some police and neighbors believed that Bill had killed his own wife."]),
    (S("stage", paint="suburb", title="1989 to 1991", chips=["U.S. Census supervisor", "Dogcatcher and compliance officer", "Known for strictness"]), [
        "Life went on. In 1989 he supervised workers for the United States Census.",
        "In 1991 he became a dogcatcher and compliance officer in Park City.",
        "Neighbors remember a man with a tape measure, checking the height of their grass."]),
    (S("stage", paint="suburb", title="What women reported", chips=["Harassment of single women", "Restraining orders filed"]), [
        "Some neighbors remember worse. He seemed to enjoy bullying women who lived alone.",
        "Some women filed restraining orders against him, and one moved away to avoid him.",
        "Still, nothing connected the difficult dogcatcher to a killer."]),
    (S("night", mode="prowl", date="JANUARY 1991", cap=["A cold night", "He left a scout camp and returned before morning"]), [
        "In January 1991, on a freezing night, he left a scout camp once again.",
        "He threw a concrete block through the glass door of Dolores Davis, who was sixty-two.",
        "He killed her and left her body under a bridge. It was found weeks later by a teenage boy."]),
    (S("timeline", title="Ten murders", items=[["1974", "Six dead or wounded in two homes"], ["1977", "Vian and Fox"], ["1985", "Hedge"], ["1986", "Wegerle"], ["1991", "Davis"]]), [
        "That was the tenth and last known murder.",
        "Seven came in the nineteen seventies, when the city knew the name BTK.",
        "Three came later, and nobody connected them to him."]),
    (S("stage", paint="wall", title="The hunt", chips=["A task force called the Ghostbusters", "Hundreds of samples compared", "All but seven cleared"]), [
        "The police had not given up. In the nineteen eighties, a task force nicknamed the Ghostbusters started again.",
        "They compared blood and saliva from as many as two hundred and twenty-five suspects.",
        "All but seven were ruled out. Rader was never on the list."]),
    (S("stage", paint="desk", title="Theories", chips=["A former FBI agent’s guess", "1998: mapping where he struck"]), [
        "A former FBI agent, Robert Ressler, suggested that the killer was a graduate student of criminal justice. Rader had in fact studied exactly that.",
        "In 1998, investigators even tried to locate him by mapping where he had struck.",
        "Novelists took notice too. The writer Thomas Harris has said the villain of Red Dragon was partly based on the unknown BTK."]),
    (S("big", lines=["For thirteen years,", "no word from BTK"], size=110, red=1, paint="suburb"), [
        "After 1991, the trail went completely cold.",
        "A whole generation grew up without knowing the name."]),
]

C4 = [
    (S("chapter", n=5, title="The return", sub="2004: the letters begin again", bg="library"), [
        "Part five. The return."]),
    (S("stage", paint="desk", title="January 2004", chips=["Thirty years since the Oteros", "A newspaper story", "A new book"]), [
        "In January 2004, thirty years after the Otero murders, The Wichita Eagle looked back at the unsolved case.",
        "A local lawyer, Robert Beattie, was writing a book about it, because so many young people had never heard of BTK.",
        "Rader read the story. He later said he was kind of bored, and decided to come back."]),
    (S("photo", img="letter", side=["March 19, 2004", "A letter to", "The Wichita Eagle", "from “Bill Thomas Killman”"]), [
        "On March the nineteenth, a letter reached the newspaper. The sender called himself Bill Thomas Killman.",
        "Inside were photographs of a crime scene, and something else."]),
    (S("photo", img="license", cap=["Vicki Wegerle's driver's license", "Taken in 1986"]), [
        "A copy of Vicki Wegerle's driver's license, missing since the day she died.",
        "It proved three things. BTK was alive. He was nearby. And he had killed Vicki Wegerle."]),
    (S("big", lines=["Her husband", "was innocent"], size=140, red=1, paint="suburb"), [
        "After eighteen years of suspicion, Bill Wegerle had his answer."]),
    (S("counter", items=[[1300, "DNA samples taken"], [11, "months of messages"]], paint="lab"), [
        "Police now had something precious. DNA from under her fingernails.",
        "They swabbed more than thirteen hundred men.",
        "And for the next eleven months, the killer kept sending messages."]),
    (S("stage", paint="letter", title="May and June 2004", chips=["Fake identity cards", "A word puzzle", "A package on a stop sign"]), [
        "In May, the station KAKE received fake identity cards and a word puzzle.",
        "In June, a package was found taped to a stop sign, with writings about the Otero murders."]),
    (S("stage", paint="desk", title="The drops", chips=["Word puzzles", "Chapters of “The BTK Story”", "Dolls", "Items taken from victims"]), [
        "There were word puzzles.",
        "There were chapter titles for a book about himself.",
        "There were dolls, tied up to stand for the people he had killed.",
        "And there were things he had taken from them, including Nancy Fox's driver's license."]),
    (S("stage", paint="package", title="Where he left them", chips=["Taped to a stop sign", "A library return slot", "A park", "A store parking lot"]), [
        "One package was taped to a stop sign.",
        "One was dropped into the return slot of a public library.",
        "One was left in a park.",
        "He was turning the whole city into his stage."]),
    (S("stage", paint="letter", title="Truth and lies", chips=["True: served in the military", "True: fascinated by trains", "False: born in 1939"]), [
        "His messages mixed truth and lies.",
        "He said he had been in the military, and that he loved trains. Both were true.",
        "He claimed he was born in 1939. That was false.",
        "He even claimed he had killed a young man that summer. It was not true. That death was ruled a suicide."]),
    (S("symbol", icon="alert", label="He planned to kill again", sub="He later admitted he had chosen a date", size=92, paint="search"), [
        "It was not only a game.",
        "After his arrest, Rader admitted that he had been watching another woman, and had set a date in October 2004."]),
    (S("stage", paint="desk", title="The strategy", chips=["Lieutenant Ken Landwehr", "FBI behavioral profilers", "Keep him talking"]), [
        "The man leading the hunt was Lieutenant Ken Landwehr. BTK even sent a poem threatening him.",
        "Working with profilers from the FBI, Landwehr chose a patient plan.",
        "Treat him as a worthy opponent. Keep him talking. Wait for a mistake."]),
    (S("stage", paint="cereal", title="January 2005", chips=["A cereal box in a pickup truck", "Thrown away, later recovered", "A black Jeep on camera"]), [
        "In January 2005, he left a cereal box in the back of a pickup truck at a Home Depot store.",
        "The owner threw it away. When the killer asked what had happened to it, police recovered it from the trash.",
        "The store's security cameras had caught a distant figure, driving a black Jeep Cherokee."]),
    (S("quote", paint="desk", text="Can I communicate with Floppy and not be traced to a computer. Be honest.", who="Signed “Rex”, January 2005"), [
        "Then he asked his question, signing himself Rex.",
        "Can I communicate with a floppy, and not be traced to a computer? Be honest.",
        "He asked police to answer through a small advertisement in the newspaper."]),
    (S("stage", paint="news", title="The answer"), [
        "The advertisement appeared in the Eagle. It was short.",
        "Rex, it will be ok."]),
]

C5 = [
    (S("chapter", n=6, title="The purple disk", sub="Twelve days that ended thirty-one years", bg="downtown"), [
        "Part six. The purple disk."]),
    (S("stage", paint="disk", title="February 16, 2005", chips=["A purple Memorex floppy disk", "Sent to KSAS television"]), [
        "On February the sixteenth, a purple floppy disk arrived at the television station KSAS.",
        "Rader trusted the advertisement. He had used a computer at his church to write a short note."]),
    (S("stage", paint="diskinfo", title="What was on it"), [
        "Police examiners did not stop at the files they could see.",
        "On the disk was a document that had been deleted, an old church meeting agenda.",
        "Hidden inside it were two clues. The name Christ Lutheran Church.",
        "And the person who last changed it. Dennis."]),
    (S("stage", paint="web", title="A web search"), [
        "A detective only had to search the internet.",
        "The church's website listed the president of its council.",
        "His name was Dennis Rader."]),
    (S("stage", paint="suburb", title="Park City", chips=["A black Jeep Cherokee in the driveway"]), [
        "Investigators drove past his house.",
        "In the driveway stood a black Jeep Cherokee."]),
    (S("symbol", icon="alert", label="Not enough yet", sub="They needed proof without warning him", size=96, paint="wall"), [
        "It was strong, but it was not proof. And if they warned him, he might destroy evidence, or worse."]),
    (S("stage", paint="lab", title="The last test", chips=["A court order", "A medical sample from his daughter", "A family match"]), [
        "So they went to a judge.",
        "With a court order, they obtained an old medical sample from his daughter, taken at a university clinic.",
        "She did not know. Scientists compared it with the DNA from Vicki Wegerle's fingernails.",
        "It showed that the killer was her father."]),
    (S("night", mode="ride", date="FEBRUARY 25, 2005", cap=["Driving home for lunch"]), [
        "On February the twenty-fifth, Rader was driving home for lunch."]),
    (S("stage", paint="arrest", title="The arrest", chips=["“Oh, I have suspicions why.”"]), [
        "Police stopped his car near his house.",
        "An officer asked whether he knew why he was being taken in.",
        "Oh, he replied, I have suspicions why."]),
    (source("fox_arrest", FOX), [
        "News of an arrest in the BTK case travelled across the country."]),
    (S("quote", paint="cell", text="How come you lied to me?", who="Rader to Lieutenant Landwehr, during questioning"), [
        "In the interview room, one thing seemed to upset him most.",
        "He asked Landwehr a question. How come you lied to me?"]),
    (S("big", lines=["He thought", "they had a", "relationship"], size=128, red=2, paint="wall"), [
        "After months of messages, he had come to believe that the two of them had an understanding.",
        "Landwehr's job was never to keep a promise to a killer. It was to stop one."]),
    (S("photo", img="interrogation", side=["About thirty hours", "of questioning", "He confessed", "to ten murders"]), [
        "Then his pride took over.",
        "Over about thirty hours, he described ten murders, including the three nobody had linked to him."]),
    (S("stage", paint="desk", title="What the searches found", chips=["Driver's licenses", "Keepsakes", "Drawings", "Newspaper clippings"]), [
        "Searches of his home and office uncovered his hidden collection.",
        "Driver's licenses, keepsakes, drawings and newspaper clippings."]),
    (S("stage", paint="court", title="Charged", chips=["Ten counts of murder", "Bail: 10 million dollars", "“BTK” written on his cup"]), [
        "A few days after the arrest, he was charged with ten counts of murder, and bail was set at ten million dollars.",
        "Even in custody, the name mattered to him. He once asked an officer to write B T K on the lid of his cup, instead of his own name."]),
]

C6 = [
    (S("chapter", n=7, title="Judgment", sub="Court, sentence and what came after", bg="courthouse"), [
        "Part seven. Judgment."]),
    (S("stage", paint="court", title="June 27, 2005", chips=["Ten counts of murder", "Guilty", "He calls them “projects”"]), [
        "On June the twenty-seventh, 2005, the day his trial was due to begin, Rader pleaded guilty to ten counts of murder.",
        "Then he described each killing to the judge, live on television.",
        "He spoke without visible remorse, and called the people he had killed his projects."]),
    (source("cnn_plea", CNN_PLEA), [
        "The words from that hearing are still on the record."]),
    (S("stage", paint="court", title="August 18, 2005", chips=["Families speak", "A long, rambling apology"]), [
        "In August, the families of the victims stood and spoke.",
        "Rader answered with a rambling speech of about half an hour. The prosecutor compared it to an awards acceptance."]),
    (S("stage", paint="desk", title="A psychologist’s view", chips=["Narcissistic", "Obsessive-compulsive", "Antisocial", "No empathy"]), [
        "A psychologist hired by his own defense found narcissistic, obsessive compulsive and antisocial personality disorders.",
        "He described a man who believed he was special, who needed attention and order, and who showed no empathy."]),
    (S("counter", items=[[10, "consecutive life terms"], [175, "years before parole"]], paint="cell"), [
        "The judge gave him ten life sentences, one after another.",
        "He cannot be considered for parole for at least one hundred and seventy-five years."]),
    (S("symbol", icon="gavel", label="Why not the death penalty?", sub="Kansas restored it in 1994, after his last known murder", size=84, paint="court"), [
        "He could not be sentenced to death.",
        "Kansas brought back the death penalty in 1994, after his last known killing. A law cannot reach backward."]),
    (S("stage", paint="cell", title="El Dorado Correctional Facility", chips=["Kansas", "Held apart from others"]), [
        "He was sent to the El Dorado Correctional Facility in Kansas, where he has been held apart from other prisoners."]),
    (S("stage", paint="wall", title="Were there more?", chips=["Old cases re-examined", "Nearby states checked", "None proven"]), [
        "After the arrest, police in Kansas and nearby states went back through their unsolved cases.",
        "They found no other murder that could be proven to be his. Police do believe he watched and studied many more people.",
        "In his own words, there were a lot of lucky people."]),
    (S("stage", paint="suburb", title="The family he left", chips=["Divorce granted in July 2005", "The house demolished in 2007", "His daughter writes a book"]), [
        "His wife was granted an emergency divorce within weeks.",
        "The family house was later torn down.",
        "His daughter, Kerri Rawson, spent years coming to terms with what she had learned. In 2019 she published a book about it."]),
    (S("stage", paint="wall", title="August 2023", chips=["Oklahoma reopens old cases", "Cynthia Kinney, missing since 1976", "He denies it. No charges."]), [
        "In 2023, a sheriff in Oklahoma named him a prime suspect in the disappearance of Cynthia Kinney, a sixteen year old girl missing since 1976.",
        "Rader has denied it. A district attorney said he was not in a position to file charges.",
        "He has not been charged, and that case remains unsolved."]),
    (S("stage", paint="diskinfo", title="What the case changed", chips=["Hidden file data", "Computer forensics units", "Family DNA and privacy"]), [
        "The BTK case taught police, and criminals, that a file can remember far more than it shows.",
        "Police departments invested in computer forensics.",
        "And the use of a daughter's medical sample started a debate about privacy that still matters."]),
    (S("big", lines=["Not a loner.", "A neighbor."], size=150, red=1, paint="suburb"), [
        "It also broke a comfortable idea, that a killer like this must be a lonely outsider.",
        "Dennis Rader had a family, a job, and a seat at the head of his church council."]),
    (S("counter", items=[[4, "Oteros"], [6, "more lives"]], paint="suburb"), [
        "Remember the people, not the three letters.",
        "Joseph, Julie, Josephine and Joseph Junior Otero. Kathryn Bright. Shirley Vian Relford.",
        "Nancy Fox. Marine Hedge. Vicki Wegerle. Dolores Davis."]),
    (S("big", lines=["He wanted", "to be remembered.", "A disk gave him away."], size=96, red=2, paint="disk"), [
        "He wanted so badly to be remembered that he could not stay silent.",
        "And that need is what finally locked the door."]),
]

CHAPTERS = [C1, C2, C3, C4, C5, C6]

CREDIT_TAIL = ("Case images via Wikimedia Commons. Most are public domain; the 2004 BTK envelope and the hidden TV message image are listed as fair use "
               "and are shown for commentary.\n")

PAGE = "render3.html"
