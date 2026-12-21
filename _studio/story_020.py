"""Case 020: Russell Williams, the colonel (Canada, 2007 to 2010). Each scene is (animation, narration lines). Edit style 2 (2.5D).
Facts: archival_record.md (Wikipedia); CBC News (timeline 2010, Judge's comments, "Savvy detective", the Yukon tire database, the military cutting its links); BBC News (plea and uniform, 2010);
The Globe and Mail ("a man no one really knew", 2010); Global News (2010, 2016); Quinte News (Jessica Lloyd, 15 years later, 2025); the OPP interview (court exhibit, edited transcript, not quoted).
Written to the 2026-12-16 hook rules and the 2026-12-17 edit style 2.
No sexual or violent detail: the film says only that two women were murdered, that two others were attacked in their homes, and that there were 82 break-ins and thefts.
It does not describe the photographs or videos, and it never mentions the victims who were children. The two murdered women are named with respect.
Told carefully: the roadblock, the tire tread and the interview are the story; his confession is described only as a fact.
Left out because it adds nothing but horror: the content of the agreed statement of facts, and the 2016 lawsuit's details."""

def S(k, **kw):
    return {"k": k, **kw}

E, M = "extra/", "../media/"
IMAGES = {
    "roundel": M + "01_Maple_Leaf_from_roundel.png", "kingston_pen_media": M + "02_Datei_Kingston_Pen_1.jpg", "bromsgrove": M + "03_The_Strand_Bromsgrove_-_geograph.org.uk_-_6493592.jpg",
    "trenton_hercules": M + "05_CFB_Trenton.jpg",
    **{n: E + n + ".jpg" for n in ["belleville_on", "brighton_on", "cfb_trenton_base", "cfb_trenton_officers_mess", "highway37_actinolite", "highway_of_heroes", "kingston_pen",
                                   "kingston_pen_interior", "nissan_pathfinder", "nissan_pathfinder_alt", "ottawa_skyline", "port_cartier_qc", "rcaf_cc150_polaris", "tweed_on",
                                   "u_of_toronto", "belleville_water", "trenton_hangar1", "trenton_hangar2", "brighton_po"]},
}
OUT = "Russell_Williams_full_documentary.mp4"
FOCUS = {}
STYLE = 2
TITLE = "Russell Williams: The Colonel"
NOBG = ["roundel"]
MAPS = {}
FALLBACK = {"tweed_on": "highway37_actinolite", "highway37_actinolite": "belleville_on", "belleville_on": "tweed_on", "brighton_on": "belleville_on",
            "cfb_trenton_base": "trenton_hercules", "trenton_hercules": "rcaf_cc150_polaris", "rcaf_cc150_polaris": "cfb_trenton_base", "cfb_trenton_officers_mess": "cfb_trenton_base",
            "highway_of_heroes": "ottawa_skyline", "ottawa_skyline": "u_of_toronto", "u_of_toronto": "ottawa_skyline", "nissan_pathfinder": "nissan_pathfinder_alt",
            "nissan_pathfinder_alt": "highway37_actinolite", "kingston_pen": "kingston_pen_media", "kingston_pen_media": "kingston_pen_interior", "kingston_pen_interior": "kingston_pen",
            "port_cartier_qc": "kingston_pen", "bromsgrove": "u_of_toronto", "roundel": "cfb_trenton_base"}
MONTAGE = ["cfb_trenton_base", "nissan_pathfinder", "highway37_actinolite", "tweed_on", "belleville_on", "rcaf_cc150_polaris", "ottawa_skyline", "kingston_pen", "port_cartier_qc"]
CREDIT_TAIL = ("Place and aircraft photographs via Wikimedia Commons (public domain, CC0, CC BY, CC BY-SA, see credits list). No photograph of any victim or of Williams is used.\n")

KEYS = """Williams Trenton Tweed Belleville Lloyd Comeau Smyth OPP Giczi Highway Pathfinder Ottawa Brighton Scott Kingston Port-Cartier Yukon RCMP Colonel Wing Commander
Canadian Forces Bromsgrove Chalk River Toronto Upper Canada""".split()

C1 = [
    (S('night', date='FEBRUARY 4, 2010', place='Highway 37, near Belleville, Ontario', cap=['An OPP roadblock', '7 p.m. to 6 a.m.'], bg='highway37_actinolite', tag='Highway 37 today'), [
        'February the fourth, 2010. Ontario, Canada. Just after seven in the evening, the Ontario Provincial Police set up a roadblock on a highway near Belleville. Through the night, until six in the morning, officers check the vehicles that pass, looking at the tires.']),
    (S('stage', title='What the police were looking for', chips=['A tire tread, left in the snow', 'A woman, 27, missing for a week', 'Jessica Lloyd'], bg='highway37_actinolite', bgs=['highway37_actinolite', 'belleville_on']), [
        'They are looking for a pattern. A tire tread, left in the snow beside the home of a young woman named Jessica Lloyd. She is twenty-seven. She disappeared a week earlier. Her family and the whole town are searching for her.']),
    (S('stage', title='A vehicle that does not fit', chips=['A 2001 Nissan Pathfinder', 'Not the BMW he usually drove', 'An officer noticed the tread'], bg='nissan_pathfinder', bgs=['nissan_pathfinder', 'nissan_pathfinder_alt']), [
        'And at one point in that night, a Nissan Pathfinder comes through the roadblock. An officer notices the tires.']),
    (S('big', lines=['The driver was', 'the commander of', 'Canada\'s busiest air base.'], red=2, size=92, bg='trenton_hangar1', bgs=['trenton_hangar1', 'cfb_trenton_base']), [
        'The man behind the wheel was Colonel Russell Williams. The commanding officer of Canadian Forces Base Trenton, the largest air base in the country. A man who had flown the Queen. A man who was, by every account, a model officer.']),
    (S('counter', items=[[23, 'years in the Canadian Forces'], [82, 'break-ins and thefts'], [2, 'women murdered']], title='Ontario, Canada · 2007 to 2010', bg='cfb_trenton_base', bgs=['cfb_trenton_base', 'trenton_hangar2']), [
        'Twenty-three years of distinguished service. Eighty-two break-ins. And two women murdered.']),
    (S('big', lines=['A tire track.', 'A roadblock.', 'A ten-hour interview.'], red=3, size=100, bg='nissan_pathfinder'), [
        'By the end of this video, you will see three things. A tire track in the snow. A roadblock that caught him. And a ten-hour interview that police have called one of the best they have ever seen.']),
    (S('stage', title='The question', chips=['How did a model officer hide a second life?', 'Who were the women?', 'And what did Canada do with his honours?'], bg='cfb_trenton_officers_mess'), [
        'And you will see the question that shocked the whole country. How does a man like that live a double life, for years, without anyone knowing?']),
    (S('chapter', n='CASE FILE 020', title='Russell Williams', sub='Ontario, Canada · 2007 to 2010', bg='cfb_trenton_base'), [
        'This is the case of Colonel Russell Williams.']),
    (S('chapter', n=1, title='The model officer', sub='1963 to 2009', bg='rcaf_cc150_polaris'), [
        'Part one. The model officer.']),
    (S('photo', img='bromsgrove', tag='Bromsgrove, England · CC BY-SA 2.0', cap=['Bromsgrove, where he was born']), [
        'David Russell Williams was born on March the seventh, 1963, in Bromsgrove, England. His family moved to Canada in 1968, to Chalk River, Ontario, where his father worked as a metallurgist at a nuclear laboratory. His parents divorced when he was six. His mother remarried, and he took his stepfather\'s name, Sovka, for a while.']),
    (S('stage', title='A clever, serious student', chips=['Upper Canada College, Toronto', 'Elected a prefect in his last year', 'A degree in economics and political science'], bg='u_of_toronto'), [
        'He went to one of Canada\'s best boys\' schools, Upper Canada College, in Toronto. In his final year, his classmates elected him a prefect. He studied economics and political science at the University of Toronto. People who knew him say that nothing in his past explains what came later. His stepfather said, I can\'t figure out what went wrong.']),
    (S('stage', title='A pilot', chips=['1987: joined the Canadian Forces', '1990: earned his wings', 'Flew VIPs: the Queen, a Prime Minister'], bg='rcaf_cc150_polaris', bgs=['rcaf_cc150_polaris', 'trenton_hangar2']), [
        'In 1987, he joined the Canadian Forces. He earned his pilot\'s wings in 1990. He flew transport aircraft, and then VIP planes, carrying Queen Elizabeth, Prince Philip, the Governor General, and the Prime Minister.']),
    (S('stage', title='A rising star', chips=['2004: Master of Defence Studies', '2005 to 2006: commanded Camp Mirage', 'January 2009: promoted to colonel'], bg='rcaf_cc150_polaris'), [
        'He earned a master\'s degree in defence studies in 2004. He commanded a secret logistics base supporting the war in Afghanistan. And in 2009 he was promoted to colonel.']),
    (S('photo', img='highway_of_heroes', tag='The Highway of Heroes, Ontario · CC BY 2.0', cap=['The Highway of Heroes']), [
        'On July the fifteenth, 2009, he became the Wing Commander of CFB Trenton. The base was the arrival point for the bodies of every Canadian soldier killed in Afghanistan, and the start of the Highway of Heroes. He was regarded as a model officer. That was the image the country knew.']),
]

C2 = [
    (S('chapter', n=2, title='A second life', sub='2007 to January 2010', bg='tweed_on'), [
        'Part two. A second life.']),
    (S('stage', title='Break-ins', chips=['September 2007 to November 2009', '82 break-ins and attempts', 'Around Tweed, Brighton, Ottawa and Belleville'], bg='tweed_on', bgs=['tweed_on', 'belleville_on']), [
        'In September 2007, while he was a senior officer, he began to break into homes. Over two years, he made at least eighty-two break-ins and attempts, around Tweed, Ottawa and the Belleville area, where he and his wife had properties. He stole personal items. He kept notes. The court later called it a progression.']),
    (S('photo', img='tweed_on', tag='Tweed, Ontario · public domain', cap=['Tweed, Ontario']), [
        'Tweed is a small town north of Belleville. In September 2009, two women there were attacked in their homes, in the middle of the night. Both survived. Nobody knew who had done it.']),
    (S('night', date='NOVEMBER 2009', place='Brighton, Ontario', cap=['Corporal Marie-France Comeau', 'A military traffic technician, CFB Trenton'], tag='Brighton, Ontario today', bg='brighton_on', bgs=['brighton_on', 'brighton_po']), [
        'On the twenty-fifth of November, 2009, Corporal Marie-France Comeau, a military traffic technician at CFB Trenton, was found dead in her home in Brighton, Ontario. She worked on the base that he commanded. She was buried at the National Cemetery in Ottawa on December the fourth.']),
    (S('stage', title='Her death was ruled a homicide', chips=['No arrest', 'No suspect', 'The base mourned her'], bg='cfb_trenton_officers_mess', bgs=['cfb_trenton_officers_mess', 'trenton_hangar1']), [
        'Her death was ruled a homicide. There was no suspect. The base, and the family, mourned her.']),
    (S('night', date='JANUARY 28, 2010, 10:36 PM', place='Highway 37, near Belleville, Ontario', cap=['Jessica Lloyd, 27', 'A text message to a friend'], bg='belleville_on', tag='Belleville today'), [
        'On January the twenty-eighth, 2010, at 10:36 at night, Jessica Lloyd, twenty-seven, sent a text message to a family friend. The next day, she did not show up for work. Her family knew that it was not like her.']),
    (S('stage', title='Who she was', chips=['Witty, very social, easy to get along with', 'Well known across the Quinte region', 'Friends in many circles'], bg='belleville_water'), [
        'Her brother Andy later described her as witty, very social, and someone who was easy to get along with. She was well known across the Quinte region, with friends in many circles.']),
    (S('stage', title='The search', chips=['Posters and search parties for more than a week', 'A helicopter over Belleville', 'A Facebook group with 34,000 members'], bg='belleville_on', bgs=['belleville_on', 'belleville_water']), [
        'The search started at once. Family and friends, first responders, volunteers. Police asked people to call them, rather than post tips on Facebook, because a group to find Jessica had more than thirty-four thousand members.']),
    (S('big', lines=['The town', 'was looking', 'for her.'], red=1, size=114, bg='tweed_on'), [
        'A whole region was looking for Jessica Lloyd. And the police had one piece of physical evidence.']),
]

C3 = [
    (S('chapter', n=3, title='The tire track', sub='January 28 to February 7, 2010', bg='highway37_actinolite'), [
        'Part three. The tire track.']),
    (S('stage', title='In the snow', chips=['Distinctive tire tracks near her home', 'About 100 metres from the house', 'Along the north tree line'], bg='highway37_actinolite'), [
        'The police had one piece of physical evidence. Distinctive tire tracks in the snow, along the trees about a hundred metres north of Jessica Lloyd\'s home.']),
    (S('stage', title='A database from the Yukon', chips=['Cpl. Jim Giczi, RCMP, Whitehorse', 'He built a tire-tread database, in 2007', 'It now holds more than 1,100 tires'], bg='nissan_pathfinder_alt'), [
        'And there was a tool that made it possible. A police officer in the Yukon, Corporal Jim Giczi of the RCMP, had built a database of tire treads. It started with three hundred tires, in 2007. It has since grown to more than eleven hundred. Thanks to that database, the police could name the make and model of the tire.']),
    (S('stage', title='The roadblock', chips=['February 4 · 7 p.m. to 6 a.m.', 'Every vehicle on the highway was checked', 'Only one tire pattern matched'], bg='highway37_actinolite'), [
        'That is why the roadblock was possible. On the night of February the fourth, the police stopped every motorist on the highway near her home, and looked for that tire tread. And then, one matched.']),
    (S('photo', img='nissan_pathfinder', tag='A Nissan Pathfinder · public domain', cap=['A Nissan Pathfinder (a similar vehicle, not the actual one)']), [
        'It was a 2001 Nissan Pathfinder. That day, Colonel Williams was driving it, instead of the BMW that he usually drove. An officer noticed the similarity of the tires. Later, the tread was matched to the tracks at Jessica Lloyd\'s home.']),
    (S('big', lines=['An ordinary', 'tire,', 'on an ordinary night.'], red=1, size=104, bg='highway37_actinolite'), [
        'An ordinary tire. On an ordinary night, at a roadblock. That was how it started to end.']),
    (S('stage', title='Sunday, February 7', chips=['Ottawa police call him in for questioning', 'He had been at his newly built house in Westboro', 'He agreed to come'], bg='ottawa_skyline'), [
        'Three days later, on Sunday, February the seventh, Ottawa police called Williams, and asked him to come in for questioning. He was at his new house in Westboro, in Ottawa. He agreed to come.']),
]

C4 = [
    (S('chapter', n=4, title='The interview', sub='February 7 to 8, 2010', bg='ottawa_skyline'), [
        'Part four. The interview.']),
    (S('night', date='FEBRUARY 7, 2010, 3:00 PM', place='Ottawa police headquarters', cap=['Detective Sergeant Jim Smyth, OPP', 'The interview begins'], bg='ottawa_skyline', tag='Ottawa today'), [
        'At three in the afternoon, Colonel Russell Williams sat down in an interview room at Ottawa police headquarters. Across the table was Detective Sergeant James Smyth, of the Ontario Provincial Police, a behavioural specialist.']),
    (S('stage', title='How Smyth began', chips=['He offered Williams access to a lawyer', 'He earned his trust with general questions', 'He asked for a DNA sample and a boot imprint'], bg='ottawa_skyline'), [
        'Smyth began slowly. He offered him access to a lawyer. He asked general questions. He built trust. And step by step, he got Williams to agree to give a DNA sample, and an imprint of his boots.']),
    (S('stage', title='Closing in', chips=['The tire tread', 'The boot impressions at the house', 'Williams was shown the evidence'], bg='nissan_pathfinder'), [
        'Then he put the evidence in front of him. The tire tread. The boot impressions. A reporter who watched the video said that Smyth began circling in, and in, and in.']),
    (S('big', lines=['7:45 p.m.', 'He begins', 'to confess.'], red=1, size=108, bg='ottawa_skyline'), [
        'By a quarter to eight that evening, Williams had begun to confess. Over about ten hours, he told the police about the murder of Jessica Lloyd. About the murder of Corporal Marie-France Comeau. And about many other crimes.']),
    (S('stage', title='What he told police', chips=['Where to find Jessica Lloyd', 'Where evidence was hidden in his home', 'A map, and the early morning'], bg='ottawa_skyline'), [
        'He told them where evidence was hidden in his Ottawa home. And he showed police, on a map, where he had left Jessica Lloyd. Early the next morning, February the eighth, he led them to the place, off Cary Road, near Tweed. It was a week after the night she vanished. Her family had been watching the Super Bowl when they heard the news.']),
    (S('quote', text='It was an excellent piece of police work on behalf of Detective Sergeant Jim Smyth, who conducted this interview — one of the best interviews I\'ve ever seen.', who='Det. Insp. Chris Nicholas, OPP, February 2010 (CBC News)', bg='ottawa_skyline'), [
        'A senior police officer said later that the interview was a masterpiece.']),
    (S('stage', title='The charges', chips=['Two counts of first-degree murder', 'Two sexual assaults, two forcible confinements', 'Later, 82 counts of break-ins and attempts'], bg='belleville_on'), [
        'Williams was charged with two counts of first-degree murder, and with two sexual assaults and two forcible confinements, for the attacks in Tweed. In April, police added eighty-two more charges for the break-ins.']),
    (S('stage', title='The country reacts', chips=['The Forces announced a new commander', 'Other police forces reopened cold cases', 'He tried to take his own life in April'], bg='trenton_hangar1', bgs=['trenton_hangar1', 'cfb_trenton_base']), [
        'The Canadian Forces announced that day that he would be replaced as commander. Police forces across the country reopened unsolved cases, in places where he had been stationed. In April, he was put on suicide watch at the Quinte Detention Centre. In June, his wife said that she was devastated.']),
]

C5 = [
    (S('chapter', n=5, title='Canada\'s bright shining lie', sub='October 2010 and after', bg='kingston_pen'), [
        'Part five. Canada\'s bright shining lie.']),
    (S('night', date='OCTOBER 18, 2010', place='Ontario Superior Court, Belleville', cap=['He pleads guilty to all charges', '88 charges in all'], bg='belleville_on', tag='Belleville today'), [
        'On October the eighteenth, 2010, in Belleville, Williams pleaded guilty to every charge against him. Two counts of first-degree murder. Two sexual assaults. Two forcible confinements. And eighty-two break-ins and attempts.']),
    (S('stage', title='Two days of evidence', chips=['The Crown read an agreed statement of facts', 'It was too disturbing to describe here', 'The families heard it all'], bg='belleville_water'), [
        'For two days, the Crown read an agreed statement of facts. It was hard to listen to, and we will not repeat it. The families of Marie-France and Jessica heard all of it.']),
    (S('stage', title='October 21, 2010', chips=['Two life sentences', 'No parole for 25 years', 'Ten years for each sexual assault, served at the same time'], bg='belleville_on'), [
        'On October the twenty-first, 2010, Justice Robert Scott sentenced him to two terms of life in prison, with no chance of parole for twenty-five years. Because he was convicted of two murders, he cannot use the faint hope clause.']),
    (S('quote', text='Russell Williams lived a charmed life — a leader of men and women, a respected rising star in our beloved armed forces. His double life fooled most people. He may be best described as "Canada\'s bright shining lie".', who='Justice Robert F. Scott, sentencing, October 21, 2010 (CBC News)', bg='belleville_on'), [
        'The judge spoke to the court.']),
    (S('quote', text='Marie-France did not have to die. Jessica did not have to die. May all of you find the peace that you desperately deserve.', who='Justice Robert F. Scott, to the families, October 21, 2010 (CBC News)', bg='belleville_on'), [
        'And then he spoke to the families.']),
    (S('source', id='bbc_2010_uniform_burned', pub='BBC NEWS  ·  2010'), [
        'The Governor General took away his commission, his rank and his medals. And in a ceremony that the military said was similar to a degradation, his uniform was burned, his medals were cut into pieces, and his commission scroll was shredded. His Nissan Pathfinder was crushed.']),
    (S('stage', title='Where he is now', chips=['Kingston Penitentiary, in segregation', 'Moved to Port-Cartier, Quebec', 'His wife filed for divorce in December 2010'], bg='kingston_pen', bgs=['kingston_pen', 'kingston_pen_interior']), [
        'Williams was held at Kingston Penitentiary, and later moved to a maximum security prison at Port-Cartier, Quebec. His wife began divorce proceedings in December 2010.']),
    (S('stage', title='What changed', chips=['Tire-tread database now used across Canada', 'Questions about how the Forces missed the signs', 'Tweed lost its sense of safety'], bg='highway37_actinolite'), [
        'Some things changed. The tire database from the Yukon is now used by police forces across Canada. The military was asked hard questions about how it had missed the signs. And the people of Tweed said that they had lost their innocence, and their sense of safety.']),
    (S('source', id='quinte_2025_jessica_lloyd', pub='QUINTE NEWS  ·  JANUARY 2025'), [
        'In January 2025, fifteen years after she disappeared, her brother said that the anniversary is not about Williams or his crimes. It is to remember a vibrant and loving person, and all his victims.']),
    (S('big', lines=['Marie-France Comeau.', 'Jessica Lloyd.'], red=1, size=108, bg='tweed_on', bgs=['tweed_on', 'belleville_water']), [
        'Marie-France Comeau. Jessica Lloyd. Two women who did not have to die.']),
    (S('big', lines=['Who could', 'have seen it?'], red=1, size=118, bg='cfb_trenton_base'), [
        'In every case like this, people ask, how did nobody see it? What do you think? Could anyone have seen it? Tell us in the comments, and follow for the next case.']),
]

CHAPTERS = [C1, C2, C3, C4, C5]
