"""Case 002: the Golden State Killer. Each scene is (animation, narration lines). Facts come from the case files."""

def S(k, **kw):
    return {"k": k, **kw}

def source(i, pub):
    return S("source", id=i, pub=pub)

E, M = "extra/", "../media/"
IMAGES = {
    "mugshot": M + "01_Joseph_DeAngelo_mugshot.jpg", "mad_back": M + "02_EAR-ONS-_Mad_is_the_Word_Back.jpg",
    "mad_front": M + "03_EAR-ONS-_Mad_is_the_Word_Front.jpg", "pmap": M + "04_EAR-ONS-_Punishment_map.png",
    "pmap_back": M + "05_EAR-ONS-Back_of_Punishment_map.png", "maggiore": M + "06_EAR-ONS_Maggiore_Suspects_1978.jpg",
    "sketches": M + "07_EAR_Sketches.jpg", "attacks": M + "08_East_Area_Rapist_Attacks_Map.jpg",
    "police": M + "09_Joseph_James_DeAngelo.jpg", "composites": M + "10_ONS_composites.jpg",
    **{n: E + n + ".jpg" for n in ["suburb", "visalia", "exeter", "auburn", "sacramento", "goleta", "ventura", "danapoint",
                                   "irvine", "court", "canberra", "corcoran", "nightstreet", "lab"]},
}
OUT = "Golden_State_Killer_full_documentary.mp4"
TITLE = "The Golden State Killer"
MAPS = {"ca": "extra/map_ca"}
# used when a location photo could not be downloaded
FALLBACK = {"exeter": "visalia", "auburn": "sacramento", "goleta": "danapoint", "ventura": "danapoint", "irvine": "danapoint",
            "suburb": "nightstreet", "lab": "nightstreet", "canberra": "police", "court": "sacramento", "corcoran": "nightstreet", "visalia": "sacramento"}

# words shown in gold in the subtitles
KEYS = """DeAngelo police officer murders DNA GEDmatch genealogy Visalia Ransacker Snelling McGowen Sacramento Maggiore
Goleta Ventura Irvine Dana Point Holes guilty prison shoelaces flashlight dishes arrested killer Stalker Bonnie""".split()

BBC = "BBC NEWS  ·  29 June 2020"
NPR = "NPR  ·  21 August 2020"
GUARDIAN = "THE GUARDIAN  ·  15 June 2020"

C1 = [
    (S("night", mode="room", date="APRIL 6, 2001", sfx=[["ring", 0.3]]), [
        "April the sixth, 2001. In a home in California, the telephone rings.",
        "The woman who answers is a survivor. More than twenty years earlier, a masked man broke into her life."]),
    (S("big", lines=["“Remember", "when we played?”"], size=150, red=1, icon="phone"), [
        "Then she hears a voice from the past.",
        "He asks her one question. Remember when we played?"]),
    (S("counter", items=[[13, "murders"], [50, "rapes and more"], [120, "burglaries and more"]], plus=3, bg="nightstreet"), [
        "That voice belonged to a man responsible for thirteen murders.",
        "More than fifty rapes.",
        "And well over a hundred burglaries."]),
    (S("photo", img="composites", bg="nightstreet", cap=["Police sketches from across the years"], stamps=["NO NAME"]), [
        "Police drew his face again and again. They collected his DNA. They still did not have his name.",
        "For more than forty years, he was a ghost."]),
    (S("board", title="What this film follows", items=[
        {"label": "A thief in the night", "icon": "window"}, {"label": "A rapist who phoned survivors", "icon": "phone"},
        {"label": "A killer on the coast", "icon": "house"}, {"label": "A family tree that ended it", "icon": "tree"}]), [
        "To understand how he stayed hidden, we have to follow four stories.",
        "A thief who seemed more interested in trinkets than money.",
        "A rapist who telephoned the people he had attacked.",
        "A killer on the southern coast, and the unusual family tree that finally ended it."]),
    (S("big", lines=["And he had worn", "a police badge"], size=120, red=1, icon="badge", bg="auburn"), [
        "And when the truth finally came out, it held one more shock.",
        "During some of the worst of those crimes, the man they were hunting was a police officer."]),
    (S("chapter", n="CASE FILE 002", title="The Golden State Killer", sub="Visalia · Sacramento · Santa Barbara · Orange County", bg="sacramento"), [
        "This is the case of the Golden State Killer."]),
    (S("board", title="One man, many names", items=[
        {"label": "Visalia Ransacker", "icon": "window"}, {"label": "East Area Rapist", "icon": "flashlight"},
        {"label": "Original Night Stalker", "icon": "house"}, {"label": "Golden State Killer", "img": "sketches"}]), [
        "In one town he was called the Visalia Ransacker.",
        "In another, the East Area Rapist.",
        "On the southern coast, the Original Night Stalker.",
        "Years passed before anyone understood that all of them were one person."]),
    (S("chapter", n=1, title="The man nobody suspected", sub="Who was Joseph DeAngelo?", bg="suburb"), [
        "Part one. The man nobody suspected."]),
    (S("board", title="Early life", items=[
        {"label": "Born 1945, Bath, New York", "icon": "house"}, {"label": "Beaten as a child", "icon": "alert"},
        {"label": "Folsom High School", "icon": "file"}, {"label": "Early burglaries, say prosecutors", "icon": "window"}]), [
        "Joseph James DeAngelo Junior was born on November the eighth, 1945, in Bath, New York.",
        "His father was a military sergeant. Records describe a violent childhood, with beatings from both parents.",
        "The family later settled near Sacramento, where he attended Folsom High School.",
        "According to prosecutors, he was already breaking into homes and hurting animals as a teenager."]),
    (S("photo", img="canberra", cap=["USS Canberra, pictured in 1957", "He served 22 months on this ship and USS Piedmont"]), [
        "In 1964 he joined the United States Navy.",
        "He served for twenty two months during the Vietnam War, on two ships."]),
    (S("board", title="Before the badge", items=[
        {"label": "Engaged to a nursing student, 1970", "icon": "ring"}, {"label": "She ends it, 1971", "icon": "letter"},
        {"label": "He threatens her with a gun", "icon": "alert"}]), [
        "There had been an earlier engagement, to a nursing student named Bonnie.",
        "She ended it after he became controlling and abusive, and demanded that she help him cheat on a test.",
        "He then tried to force her to marry him, by threatening her with a gun. Remember her name."]),
    (S("timeline", title="Building a respectable life", items=[
        ["1968", "Studies police science"], ["1971", "Criminal justice degree course"], ["1973", "Marries a future lawyer"],
        ["1973", "Police officer in Exeter"]]), [
        "Back home, he studied police science, and graduated with honors.",
        "He went on to earn a degree in criminal justice at Sacramento State.",
        "In 1973 he married a woman who would become a lawyer.",
        "And the same year, he pinned on a police badge."]),
    (S("photo", img="police", bg="exeter", side=["Exeter Police", "1973 to 1976", "Burglary unit"]), [
        "This is DeAngelo as a young officer in Exeter, a small town in California's Central Valley.",
        "His special duty there was burglary. He was one of the people meant to stop it."]),
    (source("guardian_cop", GUARDIAN), [
        "News reports later confirmed it. He served in two small town police departments during the 1970s."]),
    (S("big", lines=["What he learned at work,", "he could use at night"], size=104, red=1, bg="nightstreet"), [
        "He knew how patrols moved, how officers searched, and what evidence they looked for.",
        "Keep that in mind, because ten miles away, something strange was happening."]),
]

C2 = [
    (S("chapter", n=2, title="The Visalia Ransacker", sub="1974 to 1975", bg="visalia"), [
        "Part two. The Visalia Ransacker."]),
    (S("map", map="ca", zoom0=0.56, zoom=1.7, from_="sacramento", focus="visalia", date="1974",
       pins=[["exeter", "Exeter", "where he wore the badge", False], ["visalia", "Visalia", "where homes were ransacked", True]]), [
        "Exeter sits just a short drive from the city of Visalia.",
        "In March 1974, homes in Visalia began to be broken into."]),
    (S("night", mode="prowl", cap=["He came at night, over fences and along ditches"]), [
        "The burglar came at night. He climbed fences and moved along ditches, parks and trails.",
        "Before anything else, he often opened several windows and doors, so he had many ways out."]),
    (S("board", title="What he took", items=[
        {"label": "Coins and piggy banks", "icon": "coin"}, {"label": "Single earrings", "icon": "ring"},
        {"label": "Family photographs", "icon": "camera"}, {"label": "Guns and bullets", "icon": "alert"}]), [
        "What he stole made very little sense. Coins from a piggy bank. Trading stamps.",
        "A single earring, but not the pair. Cuff links. Medals.",
        "Photographs. He often ignored cash and valuables left in plain sight.",
        "But among the things that disappeared were six guns and ammunition."]),
    (S("board", title="The pattern", items=[
        {"label": "Gloves: no fingerprints", "icon": "fingerprint"}, {"label": "Window screens left on beds", "icon": "window"},
        {"label": "Clothes scattered", "icon": "file"}, {"label": "Photos rearranged", "icon": "camera"}]), [
        "He appears to have worn gloves, because no fingerprints were left.",
        "He removed window screens and left them on beds. He scattered underclothes around rooms.",
        "Sometimes he arranged family photographs, as if he wanted the owners to know he had been there."]),
    (S("symbol", icon="plate", label="His alarm system", sub="Dishes and bottles placed against doors", size=96, bg="nightstreet"), [
        "He left something else behind. Dishes and bottles balanced against doors and on door handles.",
        "If anyone came home, the noise would warn him."]),
    (S("counter", items=[[12, "break-ins on a single day"], [120, "burglaries, roughly"]], title="The scale of it", bg="visalia"), [
        "On one day in November 1974, there were twelve separate incidents.",
        "Over about twenty months, the count reached around one hundred and twenty."]),
    (S("night", mode="prowl", date="SEPTEMBER 11, 1975", lit=1), [
        "Then, in September 1975, the burglaries turned into something far worse.",
        "Claude Snelling was a journalism professor. Months earlier, he had chased a prowler away from his daughter's window."]),
    (S("night", mode="gunhand", shots=[[2, 2.0], [2, 2.6]], blood=True), [
        "At about two in the morning, strange noises woke him. He ran out of the open back door.",
        "In the carport, a man in a ski mask was trying to take his sixteen year old daughter.",
        "Snelling confronted him. He was shot twice, and he died. The gunman fled."]),
    (S("big", lines=["Claude Snelling, 45", "died protecting his daughter"], size=96, sub="Visalia, September 1975", bg="visalia"), [
        "He had saved his daughter. It cost him his life.",
        "The city offered a reward, and police began to watch houses where the prowler had been seen."]),
    (S("night", mode="stakeout", date="DECEMBER 1975", shots=[[1, 3.0], [2, 3.0]], cap=["Detective William McGowen waits in a garage", "“Don't shoot! I give up!”", "A hidden revolver"]), [
        "In December, Detective William McGowen was waiting inside a garage, when a masked man entered the back yard.",
        "McGowen moved to stop him and fired a warning shot. The man shrieked and seemed to give up.",
        "Then he climbed a fence, pulled a revolver, and fired past the detective's face, shattering his flashlight."]),
    (S("board", title="After the shooting", items=[
        {"label": "A stolen bicycle left nearby", "icon": "bike"}, {"label": "Hypnosis to recall details", "icon": "clock"},
        {"label": "A $4,000 reward", "icon": "coin"}, {"label": "Night stakeouts", "icon": "flashlight"}]), [
        "A stolen bicycle linked to the gunman was found nearby.",
        "Snelling's daughter agreed to hypnosis, in the hope of remembering more.",
        "A reward of four thousand dollars was posted.",
        "And at night, officers watched the houses the prowler had visited before. The break-ins continued."]),
    (S("board", title="Left behind", items=[
        {"label": "A broken flashlight", "icon": "flashlight"}, {"label": "Tennis shoe prints", "icon": "shoe"},
        {"label": "Dropped loot: stamps and coins", "icon": "coin"}]), [
        "Officers found tennis shoe tracks, and loot dropped in the escape.",
        "Blue Chip trading stamps, and a sock full of coins.",
        "But the man himself was gone."]),
    (S("symbol", icon="shoe", label="He had seen a face", sub="McGowen never forgot the man", size=92, bg="visalia"), [
        "Detective McGowen walked away from that night with something important.",
        "He had seen the man's face for a moment. It would matter to him for years."]),
    (S("big", lines=["An officer helping", "to search for himself"], size=110, red=1, icon="search", bg="exeter"), [
        "Here is the detail that sounds impossible.",
        "Records show that DeAngelo, the Exeter officer, assisted in the search for the Visalia Ransacker."]),
    (S("big", lines=["No DNA from Visalia", "but he pleaded guilty", "to Snelling's murder"], size=88, red=2, icon="gavel"), [
        "To be precise, no DNA ties him to the Visalia burglaries. Police say other evidence does.",
        "And in 2020, DeAngelo pleaded guilty to the murder of Claude Snelling.",
        "Back in 1976, none of that was known. He was about to move north."]),
]

C3 = [
    (S("chapter", n=3, title="The East Area Rapist", sub="Sacramento, 1976 to 1979", bg="suburb"), [
        "Part three. The East Area Rapist."]),
    (S("map", map="ca", zoom0=1.0, zoom=1.9, from_="visalia", focus="rancho", date="JUNE 1976",
       pins=[["auburn", "Auburn", "police post from August", True], ["rancho", "Rancho Cordova", "June 18, 1976", False]]), [
        "In 1976, DeAngelo's life moved north, to the area around Sacramento.",
        "That June, the first known attack took place in Rancho Cordova. By August, he was a police officer in nearby Auburn."]),
    (S("night", mode="prowl", cap=["Days or weeks of watching", "Single-story homes near open ground"]), [
        "These were quiet suburbs, with one story homes and sliding glass doors.",
        "He chose houses near creeks, trails and open land, which gave him a fast way out."]),
    (S("board", title="He prepared in advance", items=[
        {"label": "Unlock a window", "icon": "window"}, {"label": "Unload the guns", "icon": "key"},
        {"label": "Hide shoelaces", "icon": "knot"}, {"label": "Phone to learn the routine", "icon": "phone"}]), [
        "Police came to believe that he studied a neighborhood long before he struck.",
        "He sometimes entered a home early, to unlock a window or empty a gun.",
        "He hid shoelaces or cord there, ready to tie people up later.",
        "And he often telephoned, sometimes for months, to learn when people were home."]),
    (S("night", mode="room", cap=["Ski mask. Blinding torch. A harsh whisper."]), [
        "Then one night, people woke to a bright flashlight in their eyes.",
        "Behind it stood a man in a ski mask, armed, speaking in a harsh whisper through clenched teeth.",
        "Victims were tied, blindfolded and gagged. Women and girls were sexually assaulted. One survivor was just fifteen."]),
    (S("quote", text="Do what I say or I'll kill you and be gone in the dark.", who="Words remembered by a survivor, attacked at fifteen, December 1976", bg="nightstreet"), [
        "That survivor was playing the piano when a masked man put a knife to her throat.",
        "She remembered his words. Do what I say, or I'll kill you, and be gone in the dark.",
        "Years later, those last words became the title of Michelle McNamara's book."]),
    (S("big", lines=["For survivors,", "the pain did not end", "when he left"], size=100, red=2, bg="suburb"), [
        "She later described how painful the questions and the medical examination were, at only fifteen.",
        "It felt, she said, like being harmed again. Many survivors carried that night for the rest of their lives."]),
    (S("photo", img="sketches", side=["The sketches", "Witnesses gave", "police a face", "but never a name"]), [
        "He was seen several times, and police produced sketches.",
        "Yet every time, he got away. Once, he shot and badly wounded a young man who chased him."]),
    (S("big", lines=["Newspapers said:", "he only attacks women alone", "Then he began attacking couples"], size=80, red=2, bg="nightstreet"), [
        "At first he chose women who were home alone.",
        "When the media reported that he only attacked women alone,",
        "he changed, and began to attack couples."]),
    (S("dishes", cap=["Plates stacked on the man's back", "If they rattled, he threatened to kill everyone"]), [
        "His method for controlling the man became the most frightening detail of the case.",
        "He laid the man face down and stacked dishes on his back, and said that if he heard them rattle, he would kill everyone in the house."]),
    (S("symbol", icon="house", label="He did not leave quickly", sub="He searched drawers, ate food and drank beer", size=82, bg="suburb"), [
        "He could stay for hours. He searched closets, ate from the kitchen and drank beer.",
        "Victims sometimes thought he had gone, until he came out of the darkness again."]),
    (S("board", title="Why was he not caught?", items=[
        {"label": "Police linked four attacks", "icon": "search"}, {"label": "The public was told later", "icon": "alert"},
        {"label": "Departments competed", "icon": "badge"}, {"label": "He wore a uniform himself", "icon": "key"}]), [
        "By September 1976, police had linked four attacks, but the public was not told until October.",
        "People who worked on the case later spoke of rivalry between departments, and of egos getting in the way.",
        "Many attacks fell on days when DeAngelo was off duty.",
        "And as a serving officer, he understood exactly how a search would be run."]),
    (S("counter", items=[[50, "rapes in Northern California, at least"], [7, "counties"]], title="1976 to 1979", bg="sacramento"), [
        "By 1979, the known attacks in Northern California numbered more than fifty.",
        "They stretched from Sacramento to Stockton, Modesto, Davis and the East Bay, across seven counties."]),
    (S("photo", img="attacks", bg="nightstreet", cap=["Map of known attacks, 1976 to 1986"]), [
        "Every dot on this map is a place where lives were changed.",
        "Families bought locks, dogs and guns. Many people no longer slept through the night."]),
    (S("quote", text="I'm the East Side Rapist and I have my next victim already stalked and you guys can't catch me.",
       who="A caller to the Sacramento County Sheriff, March 18, 1977. The call was not recorded.", bg="nightstreet"), [
        "In March 1977, the Sheriff's office received calls from a man who claimed to be the attacker.",
        "He said, I'm the East Side Rapist, and I have my next victim already stalked, and you guys can't catch me."]),
    (S("symbol", icon="phone", label="“You're never gonna catch me”", sub="A recorded call to Sacramento police, December 2, 1977", size=84, bg="sacramento"), [
        "Another call was recorded at the start of December. The caller mocked the police.",
        "You're never gonna catch me, he said, and warned that he would attack again that night."]),
    (S("night", mode="ride", date="DECEMBER 1977", cap=["“I am going to hit tonight. Watt Avenue.”"]), [
        "In December, police received a recorded call. I am going to hit tonight. Watt Avenue.",
        "Patrols flooded the area. Hours later, officers saw a masked man on a bicycle on Watt Avenue.",
        "He dropped the bicycle, ran, and escaped again."]),
    (S("big", lines=["“Excitement's Crave”", "A poem, sent to a newspaper,", "the mayor and a TV station"], size=80, red=0, icon="letter"), [
        "The same month, someone claiming to be him sent a poem called Excitement's Crave.",
        "It went to the Sacramento Bee, the mayor's office and a local television station.",
        "Whether he really wrote it has never been proven."]),
    (S("symbol", icon="phone", label="“It's me again”", sub="December 9, 1977", size=110, bg="nightstreet"), [
        "The telephone became another weapon. In December 1977, one survivor answered a call.",
        "A hoarse voice whispered. Merry Christmas. It's me again. She said she would never forget that voice."]),
    (S("quote", text="I have a problem. I need help because I don't want to do this anymore.",
       who="A caller claiming to be the East Area Rapist, to a counseling service, January 1978", bg="suburb"), [
        "In January 1978, a man claiming to be the attacker called a counseling service.",
        "He said he had a problem, and needed help, because he did not want to do this anymore.",
        "Then he accused them of tracing the call, and hung up."]),
]

C4 = [
    (S("chapter", n=4, title="Clues and warnings", sub="What he may have left behind", bg="nightstreet"), [
        "Part four. Clues and warnings."]),
    (S("doc", img="mad_front", title="Found near the scene of an attack, December 1978", marks=[[0.06, 0.012, 0.88, 0.040], [0.06, 0.038, 0.88, 0.072]]), [
        "In December 1978, after an attack in Danville, investigators found three sheets of notebook paper.",
        "They lay near a spot where a suspicious vehicle had been parked. One page begins, Mad is the word."]),
    (S("doc", img="mad_back", title="The other side: a childhood grudge", marks=[[0.04, 0.835, 0.96, 0.875], [0.04, 0.875, 0.96, 0.915]]), [
        "The writer describes a sixth grade teacher who made him copy sentences for hours.",
        "He says the anger from that year will scar his memory for life."]),
    (S("photo", img="pmap", cap=["A hand-drawn neighborhood"], bg="nightstreet"), [
        "The third page was a detailed map of a neighborhood, drawn by hand.",
        "No one has ever identified the place. One detective believes it is imaginary."]),
    (S("photo", img="pmap_back", circle=[0.47, 0.48, 0.43, 0.34], cap=["On the back of the map: one word"], bg="nightstreet"), [
        "On the back, someone had scrawled a single word. Punishment.",
        "Investigators believe he dropped these pages by accident."]),
    (S("board", title="The hunters", items=[
        {"label": "Richard Shelby", "icon": "badge"}, {"label": "Carol Daly", "icon": "badge"},
        {"label": "Larry Crompton", "icon": "search"}, {"label": "Stakeouts and patrols", "icon": "car"}]), [
        "Detectives did not give up easily. In Sacramento, investigators including Richard Shelby and Carol Daly worked the case.",
        "In Contra Costa, Larry Crompton joined the hunt. There were stakeouts, patrols and surveillance operations.",
        "Still, the man seemed to stay one step ahead."]),
    (S("board", title="A warning that was dismissed", items=[
        {"label": "Visalia detective McGowen", "icon": "badge"}, {"label": "Same rituals, same trinkets", "icon": "coin"},
        {"label": "Sacramento is not convinced", "icon": "alert"}]), [
        "Meanwhile, one man had seen a pattern. In May 1977, Detective McGowen travelled to Sacramento.",
        "He believed the Visalia Ransacker and the East Area Rapist could be the same person.",
        "His warning was largely dismissed, and police agencies continued to work apart."]),
    (S("night", mode="chase", date="FEBRUARY 2, 1978", shots=[[2, 3.2], [2, 3.9]], blood=True, cap=["Brian and Katie Maggiore were walking their dog"]), [
        "On the second of February 1978, a young couple took their dog for a walk in Rancho Cordova.",
        "Brian Maggiore was twenty one, and served at Mather Air Force Base. Katie was twenty.",
        "There was a confrontation in the street. They ran. They were chased down and shot dead."]),
    (S("photo", img="maggiore", side=["Two men", "police wanted", "to find", "1978"]), [
        "A shoelace was found nearby, like the ones used to tie up victims.",
        "Police released these sketches. Decades later, the FBI said it was confident the East Area Rapist was responsible."]),
    (S("big", lines=["Visalia was accused", "of looking for publicity"], size=104, red=1, sub="Sacramento County denied any link", icon="alert", bg="sacramento"), [
        "After the double murder, Visalia investigators raised the link again.",
        "The Sacramento County Sheriff's Office firmly denied it, and accused them of looking for publicity."]),
    (S("big", lines=["“I hate you, Bonnie”", "Bonnie was his former fiancée"], size=100, red=0, bg="nightstreet"), [
        "That same year, during one attack, the man was heard repeating the words, I hate you, Bonnie.",
        "Bonnie was the name of a woman who had broken off her engagement with DeAngelo. No one made that link for decades."]),
    (S("symbol", icon="hammer", label="July 1979", sub="Caught shoplifting a hammer and dog repellent", size=104, bg="suburb"), [
        "Then, in July 1979, DeAngelo was arrested in a store for shoplifting.",
        "The items were a hammer and a can of dog repellent. Tools a prowler might want."]),
    (S("board", title="The arrest of an officer", items=[
        {"label": "Fights store security", "icon": "alert"}, {"label": "Fakes a heart attack", "icon": "badge"},
        {"label": "Six months probation", "icon": "gavel"}, {"label": "Fired by Auburn police", "icon": "file"}]), [
        "He fought with security, faked a heart attack and acted as if he had lost his mind.",
        "Then he admitted it was an act.",
        "He was given six months of probation.",
        "In October, he lost his job. A shoplifting officer drew no suspicion for anything worse."]),
    (S("night", mode="prowl", cap=["His former police chief's daughter saw a torch at her window"]), [
        "There was one more warning. His daughter, the police chief later said, saw a man shine a flashlight into her room.",
        "DeAngelo even told a therapist he had gone to the chief's house meaning to kill him. It was not taken seriously."]),
]

C5 = [
    (S("chapter", n=5, title="The Original Night Stalker", sub="Southern California, 1979 to 1986", bg="goleta"), [
        "Part five. The Original Night Stalker."]),
    (S("map", map="ca", zoom0=1.3, zoom=1.15, from_="rancho", focus="goleta", date="OCTOBER 1979",
       route=["rancho", "goleta"], pins=[["rancho", "Sacramento area", "attacks stop, July 1979", False], ["goleta", "Goleta", "October 1979", True]]), [
        "After July 1979, the attacks around Sacramento stopped.",
        "Hundreds of miles south, in the town of Goleta, they started again."]),
    (S("night", mode="ride", date="OCTOBER 1, 1979", cap=["The couple escape. He flees on a bicycle."]), [
        "On the first of October, a man tied up a couple in their home. They heard him say he would kill them.",
        "They fought to get away, and the woman screamed. A neighbor, who was an FBI agent, ran out.",
        "The intruder escaped on a bicycle and then on foot. That couple were the only ones to survive him there."]),
    (S("big", lines=["December 30, 1979", "Dr. Robert Offerman", "Dr. Debra Manning"], size=92, red=0, bg="goleta"), [
        "Three months later, Doctor Robert Offerman, a surgeon, and Doctor Debra Manning, a psychologist, were found shot dead.",
        "From now on, he would leave no witnesses."]),
    (S("board", title="Clues at the Goleta scene", items=[
        {"label": "Paw prints of a large dog", "icon": "dog"}, {"label": "Leftover turkey eaten", "icon": "plate"},
        {"label": "A stolen bicycle", "icon": "bike"}, {"label": "Neighbors heard shots", "icon": "alert"}]), [
        "Police found the paw prints of a large dog, which was later found to have been stolen.",
        "The killer had eaten leftover Christmas turkey from the refrigerator.",
        "He had also taken a bicycle from a neighboring home. Neighbors had heard the shots."]),
    (S("big", lines=["Northern detectives called south", "and were turned away"], size=92, red=1, icon="phone", bg="goleta"), [
        "Detectives in Northern California suspected the same man. They telephoned Santa Barbara.",
        "They say they were told there was no connection. The two halves of one case stayed apart."]),
    (S("map", map="ca", zoom0=1.7, zoom=2.2, from_="goleta", focus="socal", route=["goleta", "ventura", "irvine", "danapoint"], date="1980 to 1981",
       pins=[["ventura", "Ventura", "March 1980", True], ["danapoint", "Dana Point", "August 1980", True], ["irvine", "Irvine", "February 1981", False]]), [
        "In March 1980, in Ventura, the lawyer Lyman Smith and his wife Charlene were beaten to death in their bedroom.",
        "In August, in Dana Point, Keith and Patrice Harrington, married just three months, were killed in their home.",
        "In February 1981, in Irvine, Manuela Witthuhn was murdered while her husband was in hospital."]),
    (S("symbol", icon="knot", label="The diamond knot", sub="An unusual knot, also seen in Northern California", size=100, bg="ventura"), [
        "At the Smith home, police noticed an unusual knot, called a diamond knot.",
        "The same knot had appeared in the attacks up north. For a time he was called the Diamond Knot Killer."]),
    (S("big", lines=["July 1981", "Cheri Domingo", "Gregory Sanchez"], size=96, red=0, bg="goleta"), [
        "In July 1981, he struck in Goleta again. Cheri Domingo and Gregory Sanchez were murdered.",
        "Sanchez fought hard. One investigator later suggested that this struggle may have frightened the killer."]),
    (S("big", lines=["Then silence", "for almost five years"], size=130, red=1, icon="clock"), [
        "After that night, the killings stopped. Months passed, then years."]),
    (S("night", mode="room", date="MAY 1986", cap=["Janelle Cruz, 18"]), [
        "In May 1986, eighteen year old Janelle Cruz was alone at her family home in Irvine. Her family was on holiday.",
        "She was attacked and killed. She is the last known victim."]),
    (S("board", title="Lives damaged by suspicion", items=[
        {"label": "David Witthuhn: suspected for years", "icon": "person"}, {"label": "Joe Alsip: charged, then cleared", "icon": "gavel"},
        {"label": "Gregory Gonzalez: arrested, then cleared", "icon": "bars"}, {"label": "DNA and blood tests freed them", "icon": "dna"}]), [
        "The harm did not end with the victims. David Witthuhn was suspected of killing his own wife, until DNA cleared him years later.",
        "A business partner of Lyman Smith was charged, and later cleared by DNA.",
        "Another man was arrested over the death of Janelle Cruz, until a blood test showed he was innocent.",
        "Science freed people that suspicion had trapped."]),
    (S("big", lines=["He used to talk about", "the East Area Rapist"], size=104, red=1, sub="According to his brother-in-law", bg="suburb"), [
        "Looking back, there were strange moments. His brother in law said DeAngelo would casually bring up the East Area Rapist in conversation.",
        "At the time, it meant nothing."]),
    (S("board", title="An ordinary life", items=[
        {"label": "Citrus Heights, near Sacramento", "icon": "house"}, {"label": "Truck mechanic, 1990 to 2017", "icon": "car"},
        {"label": "Three daughters", "icon": "person"}]), [
        "And the real killer? He was living an ordinary life near Sacramento.",
        "From 1990 to 2017 he repaired trucks at a supermarket distribution center.",
        "He raised three daughters. His family say they never suspected anything."]),
    (S("big", lines=["He lived among", "the people he had terrorised"], size=104, red=1, bg="nightstreet"), [
        "Neighbors remembered loud, angry outbursts. But a bad temper is not evidence.",
        "His house was in the same area where, years before, people had been afraid to sleep."]),
    (S("symbol", icon="phone", label="“Remember when we played?”", sub="April 6, 2001", size=92, bg="nightstreet"), [
        "But he had not entirely let go. A survivor reported a call in 1982, and another in 1991.",
        "Then came April 2001. The Sacramento Bee reported that the two crime sprees were linked.",
        "The very next day, a survivor answered her phone, and heard, remember when we played?"]),
]

C6 = [
    (S("chapter", n=6, title="Caught by family", sub="DNA, a family tree and a discarded tissue", bg="lab"), [
        "Part six. Caught by family."]),
    (S("dna", match=True, left="Northern California", right="Southern California", stamp="SAME MAN", cap=["2001: DNA links two hunts"]), [
        "The first great breakthrough came in 2001.",
        "DNA from the northern rapes was compared with DNA from the southern murders. It was the same man."]),
    (S("symbol", icon="search", label="No match in the database", sub="His DNA had never been taken", size=88, bg="lab"), [
        "Investigators ran the profile through the national DNA database. There was no match.",
        "His 1979 arrest came long before California began collecting that kind of DNA. So he was invisible."]),
    (S("big", lines=["One brother's answer:", "collect DNA from every felon"], size=92, red=1, sub="California Proposition 69", icon="dna", bg="lab"), [
        "Keith Harrington's brother, Bruce, spent close to two million dollars supporting a new law.",
        "Proposition 69 allowed California to collect DNA from all felons. It helped solve many other cases."]),
    (S("board", title="Keeping the case alive", items=[
        {"label": "Michelle McNamara names him", "icon": "file"}, {"label": "Her book, I'll Be Gone in the Dark", "icon": "letter"},
        {"label": "2016: FBI offers $50,000", "icon": "coin"}, {"label": "Detective Paul Holes keeps going", "icon": "badge"}]), [
        "Years went by. The crime writer Michelle McNamara gave him a new name, the Golden State Killer.",
        "Her book was published in 2018, after her death, and brought fresh attention.",
        "In 2016 the FBI had announced a national campaign, with a fifty thousand dollar reward.",
        "And investigator Paul Holes refused to let the case go."]),
    (S("big", lines=["What if his relatives", "could lead us to him?"], size=110, red=1, icon="tree"), [
        "Then came a new idea. Even if his DNA was in no police database, some of his relatives might have shared theirs."]),
    (S("board", title="Names that were ruled out", items=[
        {"label": "Brett Glasby: dead before the last murder", "icon": "file"}, {"label": "Paul Schneider: cleared by DNA", "icon": "dna"},
        {"label": "Thousands of hours of work", "icon": "clock"}]), [
        "Over the years, many names were checked and crossed off.",
        "One suspect had died in Mexico before the final murder. Another was cleared by a DNA test.",
        "DNA could say who it was not. It still could not say who it was."]),
    (S("symbol", icon="bars", label="A request refused", sub="The team found another sample", size=104, bg="irvine"), [
        "Late in 2017, Paul Holes and an FBI lawyer, Steve Kramer, began a new search.",
        "They hit a wall when a district attorney refused to release one DNA sample. So they looked for another."]),
    (S("dna", left="Preserved evidence, Ventura 1980", cap=["A new kind of DNA profile", "Uploaded to the genealogy website GEDmatch"]), [
        "Ventura's medical examiner had kept a second, untouched sample from the Smith murders.",
        "From it, investigators made a new kind of profile, and uploaded it to a public genealogy website called GEDmatch."]),
    (S("tree", title="Working forward from the 1800s", cap=["10 to 20 distant relatives", "Family trees of about 1,000 people", "Age, place and sex narrow the list", "One name remains"]), [
        "The site found ten to twenty distant relatives, who shared ancestors with the killer going back to the 1800s.",
        "A team working with the genealogist Barbara Rae-Venter built large family trees from those links.",
        "Then they removed people one by one, using age, sex and where each person had lived.",
        "Finally, one name remained. Joseph James DeAngelo."]),
    (source("bbc_tree", BBC), [
        "As the BBC reported, investigators created a family tree dating back to the 1800s to identify him as a suspect."]),
    (S("board", title="Proof", items=[
        {"label": "Swab from his car door", "icon": "car"}, {"label": "A tissue from his rubbish", "icon": "file"},
        {"label": "Both match the evidence", "icon": "dna"}]), [
        "A family tree is a lead, not proof. So officers quietly followed him.",
        "They took DNA from the handle of his car door, and later from a tissue in his rubbish bin.",
        "Both matched the crime scenes."]),
    (source("npr_dna", NPR), [
        "NPR reported that police confirmed the link with DNA from his car door and a discarded tissue."]),
    (S("photo", img="mugshot", bg="sacramento", side=["ARRESTED", "April 24, 2018", "Age 72"], stamps=[]), [
        "On the twenty fourth of April 2018, deputies arrested him at his home.",
        "The retired mechanic was seventy two years old."]),
    (source("bbc_jerry", BBC), [
        "Alone in an interview room, he spoke of someone called Jerry, who made him do it.",
        "Prosecutors doubted it. They noted that he had once faked illness when caught shoplifting."]),
    (S("big", lines=["13 murder charges", "13 kidnapping charges"], size=110, red=1, sub="The time limit for rape charges had run out", icon="gavel", bg="sacramento"), [
        "He could not be charged with the rapes. The legal time limit had run out.",
        "So prosecutors charged thirteen murders, and thirteen counts of kidnapping, which let many survivors be part of the case."]),
    (source("bbc_guilty", BBC), [
        "On June the twenty ninth, 2020, DeAngelo admitted thirteen murders, in a deal that spared him the death penalty."]),
    (S("big", lines=["161 more crimes admitted", "against 61 more people"], size=104, red=0, sub="Court hearing held in a university ballroom", icon="gavel"), [
        "He also admitted one hundred and sixty one crimes he had not been charged with, involving sixty one more victims.",
        "Because of the pandemic, the hearing was held in a large university ballroom."]),
    (S("counter", items=[[10, "years a trial was expected to last"], [20, "million dollars, the estimated cost"]], title="What the guilty plea avoided", bg="court"), [
        "Before the deal, prosecutors expected a trial could take ten years.",
        "They estimated it could cost twenty million dollars, while survivors and witnesses grew old."]),
    (source("npr_free", NPR), [
        "In August, survivors and families spoke for days.",
        "One district attorney said he must never again walk this earth as a free man."]),
    (S("quote", text="I've listened to all your statements, each one of them, and I'm truly sorry to everyone I've hurt.",
       who="Joseph DeAngelo, August 2020", bg="court"), [
        "Then DeAngelo spoke briefly.",
        "I've listened to all your statements, each one of them, and I'm truly sorry to everyone I've hurt."]),
    (S("symbol", icon="bars", label="Life without parole", sub="August 21, 2020", size=110, bg="corcoran"), [
        "He was sentenced to multiple life terms, with no possibility of parole."]),
    (S("board", title="What the case changed", items=[
        {"label": "Hundreds of cold cases reopened", "icon": "search"}, {"label": "A debate about privacy", "icon": "alert"},
        {"label": "New rules for DNA searches", "icon": "file"}, {"label": "Time limits questioned", "icon": "clock"}]), [
        "The method that caught him has since helped solve hundreds of cold cases.",
        "It also started a serious debate. Should police search DNA that people shared to find their relatives?",
        "Genealogy sites added choices for users, and in 2019 the Justice Department set limits on these searches.",
        "And the case added weight to calls to remove time limits on prosecuting sexual crimes."]),
    (S("big", lines=["He thought time", "was on his side"], size=130, red=1, bg="nightstreet"), [
        "For forty years he believed that time would protect him.",
        "Instead, science caught up, and the survivors lived to hear him say the word guilty."]),
]

# Scenery, picked by the first words of each scene's narration. Cards become moving scenes; their points appear as chips.
SCENERY = {
    "To understand how he stayed hidden": "wall", "In one town he was called": "wall", "Joseph James DeAngelo Junior": "suburb",
    "There had been an earlier engagement": "phone", "That voice belonged": "desk", "Then she hears a voice": "phone",
    "And when the truth finally": "arrest", "He knew how patrols": "suburb",
    "What he stole made very little": "search", "He appears to have worn gloves": "search", "He left something else": "window",
    "On one day in November": "suburb", "He had saved his daughter": "suburb", "A stolen bicycle linked": "desk",
    "Officers found tennis shoe": "desk", "Detective McGowen walked": "suburb", "Here is the detail": "wall", "To be precise, no DNA": "court",
    "Police came to believe": "window", "That survivor was playing": "suburb", "She later described": "suburb",
    "At first he chose women": "suburb", "He could stay for hours": "search", "By September 1976": "wall", "By 1979, the known attacks": "wall",
    "In March 1977": "phone", "Another call was recorded": "phone", "The same month, someone": "desk", "The telephone became another": "phone",
    "In January 1978, a man": "phone",
    "Detectives did not give up": "desk", "Meanwhile, one man had seen": "wall", "After the double murder": "desk",
    "That same year, during one": "suburb", "Then, in July 1979": "store", "He fought with security": "store",
    "Three months later, Doctor": "coast", "Police found the paw prints": "coast", "Detectives in Northern California": "phone",
    "At the Smith home": "coast", "In July 1981, he struck": "coast", "After that night, the killings": "coast",
    "The harm did not end": "court", "And the real killer": "garage", "Looking back, there were": "garage",
    "Neighbors remembered loud": "suburb", "But he had not entirely": "phone",
    "Investigators ran the profile": "computer", "Keith Harrington's brother": "lab", "Years went by": "desk",
    "Then came a new idea": "computer", "Over the years, many names": "desk", "Late in 2017": "lab",
    "Ventura's medical examiner": "lab", "A family tree is a lead": "car", "He could not be charged": "court",
    "He also admitted one hundred": "court", "Before the deal": "court", "Then DeAngelo spoke": "court",
    "He was sentenced to multiple": "cell", "The method that caught": "computer", "For forty years he believed": "cell",
}
EXTRA_SHOTS = {"A family tree is a lead": {"split": ("car", "trash")}}
for _chapter in (C1, C2, C3, C4, C5, C6):
    for _n, (_spec, _lines) in enumerate(_chapter):
        _mode = next((m for k, m in SCENERY.items() if _lines[0].startswith(k)), None)
        if not _mode:
            continue
        if _spec["k"] == "board":
            _chapter[_n] = (S("stage", paint=_mode, title=_spec.get("title"), chips=[i["label"] for i in _spec["items"]]), _lines)
        else:
            _spec["paint"] = _mode
    # the swab from the car and the tissue from the bin are two separate scenes
    for _n, (_spec, _lines) in enumerate(_chapter):
        if _lines[0].startswith("A family tree is a lead"):
            _chapter[_n:_n + 1] = [(S("stage", paint="car", title="Proof", chips=["A swab from his car door handle"]), _lines[:2]),
                                   (S("stage", paint="trash", chips=["A tissue from his bin", "Both match the crime scenes"]), _lines[2:])]
            break

CHAPTERS = [C1, C2, C3, C4, C5, C6]

if __name__ == "__main__":
    n = 0
    for i, c in enumerate(CHAPTERS, 1):
        w = sum(len(l.split()) for _, ls in c for l in ls); n += w; print(f"chapter {i}: {w} words, {len(c)} scenes")
    print("total", n)
