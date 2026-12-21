"""Case 019: Robert Pickton and the missing women of Vancouver. Each scene is (animation, narration lines). Edit style 2 (2.5D).
Facts: archival_record.md (Wikipedia); BBC News (2007 trial; 2017, Det. Lorimer Shenher); CBC News (2012 inquiry, 2007 trial, 2024 and 2025 reports); CTV News (2025);
Global News (April 2026); the Globe and Mail (2004); the Report of the Missing Women Commission of Inquiry, "Forsaken" (Nov 2012); the Supreme Court of Canada, 2010 SCC 32.
Written to the 2026-12-16 hook rules and the 2026-12-17 edit style 2.
No gore: the film never describes what was done to the women or how their remains were hidden. It says only that the DNA of 33 women was found on the farm.
This is above all the story of the women, and of the failure to look for them. The six women Pickton was convicted of killing are named. The photo of Pickton marked "Fair use" is NOT used.
Told carefully: "at least 26" is what he is believed to have killed (Wikipedia); the 49 is what he reportedly said to an undercover officer; neither is a court finding. The court found him guilty of six.
Left out because they add nothing but horror: the farm's slaughterhouse details and the 2004 health warning about pork from the farm."""

def S(k, **kw):
    return {"k": k, **kw}

E, M = "extra/", "../media/"
IMAGES = {
    "dtes_dusk": M + "03_Downtown_Eastside_dusk_view_2018.jpg", "crab_park": M + "04_Crab_park.jpg",
    **{n: E + n + ".jpg" for n in ["bc_legislature_victoria", "coquitlam_river_bc", "crab_park_memorial", "dtes_aerial", "dtes_carnegie_centre", "dtes_east_hastings",
                                   "dtes_memorial_march", "east_hastings_street", "fraser_river_bc", "heart_of_community_mural", "new_westminster_courts",
                                   "new_westminster_skyline", "port_cartier_pano", "port_cartier_quebec", "port_coquitlam_yard", "rcmp_bc_patrol", "supreme_court_canada", "cpr_yard1", "cpr_yard2", "cobalt_hotel", "hastings_old", "scc_sign",
                                   "vpd_vancouver_police"]},
}
OUT = "Pickton_full_documentary.mp4"
FOCUS = {}
STYLE = 2
TITLE = "Robert Pickton and the Missing Women"
NOBG = []
MAPS = {}
FALLBACK = {"dtes_dusk": "dtes_aerial", "dtes_aerial": "east_hastings_street", "east_hastings_street": "dtes_east_hastings", "dtes_east_hastings": "dtes_carnegie_centre",
            "dtes_carnegie_centre": "heart_of_community_mural", "heart_of_community_mural": "dtes_dusk", "dtes_memorial_march": "crab_park_memorial", "crab_park_memorial": "crab_park",
            "crab_park": "dtes_aerial", "coquitlam_river_bc": "fraser_river_bc", "fraser_river_bc": "dtes_aerial", "port_coquitlam_yard": "coquitlam_river_bc",
            "new_westminster_courts": "new_westminster_skyline", "new_westminster_skyline": "dtes_aerial", "vpd_vancouver_police": "dtes_aerial", "rcmp_bc_patrol": "port_coquitlam_yard",
            "bc_legislature_victoria": "dtes_aerial", "supreme_court_canada": "bc_legislature_victoria", "port_cartier_quebec": "port_cartier_pano", "port_cartier_pano": "fraser_river_bc"}
MONTAGE = ["dtes_dusk", "east_hastings_street", "port_coquitlam_yard", "new_westminster_courts", "crab_park_memorial", "dtes_memorial_march", "heart_of_community_mural",
           "dtes_aerial", "fraser_river_bc"]
CREDIT_TAIL = ("Place photographs via Wikimedia Commons (public domain, CC0, CC BY, CC BY-SA, see credits list). No photograph of any victim or of Pickton is used.\n")

KEYS = """Pickton Shenher Vancouver Downtown Eastside Port Coquitlam Oppal Forsaken Abotsway Wilson Joesbury Wolfe Papin Frey Vries Eistetter RCMP LePard Charest Williams
Westminster Ottawa Missing Women Commission Indigenous Aboriginal Canada Port-Cartier""".split()

C1 = [
    (S('night', date='JULY 1998', place='Vancouver Police Department, British Columbia', cap=['A phone call', 'Detective Lorimer Shenher'], bg='vpd_vancouver_police', tag='Vancouver police today'), [
        'July 1998. Vancouver, British Columbia. A police detective named Lorimer Shenher has been in his new job, running the missing persons unit, for two days. And an anonymous caller gives him a name. Willie Pickton.']),
    (S('stage', title='What the caller said', chips=['Women\'s handbags and IDs on a farm in Port Coquitlam', 'Pickton "talked about a meat grinder"', 'Shenher: "rule him in or rule him out"'], bg='port_coquitlam_yard', bgs=['port_coquitlam_yard', 'cpr_yard1']), [
        'The caller said that women\'s handbags, and identity cards, could be seen at Pickton\'s pig farm. Shenher thought it would be simple. Get a search warrant. Question the man. Rule him in, or rule him out.']),
    (S('big', lines=['Four years.', 'It took four years', 'to search the farm.'], red=1, size=104, bg='port_coquitlam_yard', bgs=['port_coquitlam_yard', 'cpr_yard2']), [
        'It took four more years. When police finally searched the farm, in 2002, on an unrelated charge, at least fourteen more women had been killed.']),
    (S('counter', items=[[17, 'women missing, when Shenher took the job'], [33, 'women\'s DNA found on the farm'], [6, 'murder convictions']], title='Vancouver, British Columbia · 1990s to 2007', bg='dtes_aerial', bgs=['dtes_aerial', 'dtes_east_hastings']), [
        'Seventeen women were on the missing list when Shenher took over. Investigators later found the DNA of thirty-three women on the farm. And in court, Robert Pickton was convicted of killing six.']),
    (S('big', lines=['The women', 'nobody', 'was looking for.'], red=2, size=108, bg='dtes_carnegie_centre'), [
        'By the end of this video, you will see why this case is above all a story about the women who disappeared, and about what an official inquiry called blatant failures by the police. You will also see how a woman who survived an attack on the farm in 1997 was judged too unreliable to testify, and what an undercover officer said Pickton told him.']),
    (S('stage', title='The question', chips=['Why was nobody looking?', 'Why did police not act for years?', 'And what has changed?'], bg='dtes_east_hastings', bgs=['dtes_east_hastings', 'cobalt_hotel']), [
        'And you will see the question that Canada had to face. Why did so many women disappear, from one neighbourhood, for so long, without a serious search?']),
    (S('chapter', n='CASE FILE 019', title='Robert Pickton', sub='Vancouver, Canada · 1990s to 2007', bg='dtes_dusk'), [
        'This is the case of Robert Pickton, and the missing women of Vancouver.']),
    (S('chapter', n=1, title='The Downtown Eastside', sub='The 1990s', bg='east_hastings_street'), [
        'Part one. The Downtown Eastside.']),
    (S('photo', img='dtes_dusk', tag='Downtown Eastside, Vancouver · CC BY-SA 4.0', cap=['The Downtown Eastside, Vancouver']), [
        'The Downtown Eastside of Vancouver is one of the poorest neighbourhoods in Canada. In the 1990s, many of the people who lived there struggled with addiction, with poverty, and with homelessness. Many women there worked in the street sex trade.']),
    (S('stage', title='Who the women were', chips=['Daughters, sisters, mothers', 'Many were Indigenous', 'Many had grown up in foster care'], bg='dtes_carnegie_centre', bgs=['dtes_carnegie_centre', 'hastings_old']), [
        'They were daughters, and sisters, and mothers. Many were Indigenous. Many had grown up in the child welfare system. And they were easy for the rest of the city to overlook.']),
    (S('quote', text='Am I next?', who='Sarah de Vries, in her diary, December 1995, as reported by BBC News', bg='east_hastings_street'), [
        'In the mid-1990s, women in the neighbourhood began to go missing. One of them, a young woman named Sarah de Vries, wrote about her fear in her diary.']),
    (S('stage', title='The families raise the alarm', chips=['Residents reported women missing', 'Police were slow to respond', 'Families asked for public hearings, years before the arrest'], bg='vpd_vancouver_police'), [
        'Families and residents reported the missing women. And the answers they got were slow. Families had been calling for public hearings since before Pickton was arrested.']),
    (S('stage', title='A pattern ignored', chips=['Shenher worked undercover there in the 1990s', 'He saw how violent some clients were', 'He saw police ignore the women\'s complaints'], bg='cobalt_hotel', bgs=['cobalt_hotel', 'east_hastings_street']), [
        'Shenher, who had worked undercover in the neighbourhood as a young officer, had seen it himself. He said that officers who should have been protecting the women often ignored their complaints.']),
]

C2 = [
    (S('chapter', n=2, title='A farm in Port Coquitlam', sub='1949 to 1999', bg='port_coquitlam_yard'), [
        'Part two. A farm in Port Coquitlam.']),
    (S('photo', img='coquitlam_river_bc', tag='Coquitlam River, British Columbia · CC BY-SA 2.0', cap=['Port Coquitlam, east of Vancouver']), [
        'Robert William Pickton was born on October the twenty-fourth, 1949, to a family of pig farmers, in Port Coquitlam, about seventeen miles east of Vancouver. He and his younger brother David worked on the family farm from childhood. Robert left school in 1963, and worked as a meat cutter for nearly seven years, before he went back to the farm full time.']),
    (S('stage', title='The farm becomes land', chips=['Parents died in the late 1970s', 'The siblings inherited the farm', 'They sold parts of it to developers'], bg='cpr_yard1', bgs=['cpr_yard1', 'coquitlam_river_bc']), [
        'After their parents died in the late 1970s, the Pickton siblings inherited the farm, and sold part of it to developers, for more than five million Canadian dollars. Pickton stayed on the property, in a trailer. In the 1990s, he and his brother held large parties at a converted building on the farm, which they called Piggy\'s Palace.']),
    (S('night', date='MARCH 23, 1997', place='The Pickton farm, Port Coquitlam', cap=['Wendy Eistetter', 'A woman escapes'], bg='port_coquitlam_yard', tag='Port Coquitlam today'), [
        'On March the twenty-third, 1997, a woman named Wendy Eistetter was found at a hospital, with serious stab wounds. She told police that Pickton had handcuffed her at his farm, and attacked her. She escaped, and fought back.']),
    (S('stage', title='A charge dropped', chips=['Pickton was charged with attempted murder', 'He was released on bail', 'Charge stayed January 27, 1998'], bg='new_westminster_skyline'), [
        'Pickton was charged with attempted murder. And then, on January the twenty-seventh, 1998, prosecutors stayed the charge. They decided that Eistetter, who struggled with addiction, was too unstable a witness.']),
    (S('big', lines=['Judged too', 'unreliable', 'to testify.'], red=2, size=110, bg='east_hastings_street'), [
        'Think about that. A woman had come out of Pickton\'s farm, with stab wounds, and told police what had happened. And prosecutors decided that she could not be their witness.']),
    (S('stage', title='More warnings', chips=['An employee found women\'s purses on the farm', 'Police searches found no evidence', 'June 1999: a tip about a freezer was ignored'], bg='port_coquitlam_yard'), [
        'There were more warnings. An employee of Pickton found purses that belonged to missing women, and told the police. Searches found no evidence. In June 1999, police received a tip about a freezer in Pickton\'s farmhouse. It was ignored.']),
    (S('stage', title='Stop and think like a detective', chips=['A man charged with attempted murder', 'Women\'s purses on his farm', 'Two separate tips'], bg='cpr_yard2', bgs=['cpr_yard2', 'port_coquitlam_yard']), [
        'Stop here and think like a detective. A man who attacked a woman at his farm. Purses belonging to missing women on that farm. And two separate tips. What would you have done? Tell us in the comments. The answer is coming.']),
]

C3 = [
    (S('chapter', n=3, title='Four years', sub='1998 to 2002', bg='vpd_vancouver_police'), [
        'Part three. Four years.']),
    (S('stage', title='Shenher\'s attempt', chips=['He wanted to question Pickton', 'He needed a search warrant', 'He met "red tape" instead'], bg='vpd_vancouver_police'), [
        'Back in 1998, Detective Shenher wanted to question Pickton. But his attempts were hindered by what he calls red tape. A BBC article says that he is still haunted by that failure.']),
    (S('stage', title='A divided police region', chips=['The Vancouver police', 'The RCMP, in Port Coquitlam', 'No one in charge of the whole picture'], bg='rcmp_bc_patrol', bgs=['rcmp_bc_patrol', 'vpd_vancouver_police']), [
        'The Vancouver Police Department covered the city. The RCMP covered Port Coquitlam, where the farm was. The agencies did not share information well. That fragmented structure was one of the things that an inquiry would later blame.']),
    (S('big', lines=['More women', 'went missing', 'every year.'], red=2, size=108, bg='dtes_aerial'), [
        'And more women went missing. In 1999, in 2000, in 2001. The names on the list grew longer. Georgina Papin was reported missing in March 2001. Andrea Joesbury in June 2001. Sereena Abotsway in August. Mona Wilson in November.']),
    (S('stage', title='2001', chips=['2001: more women reported missing', 'The list kept growing', 'Still no search of the farm'], bg='fraser_river_bc'), [
        'By 2001, the number of missing women was far larger. But the farm in Port Coquitlam was still not searched.']),
    (S('stage', title='A search, by accident', chips=['February 2002: a warrant, for illegal firearms', 'Police were looking for guns, not for women', 'Both Pickton brothers arrested'], bg='rcmp_bc_patrol'), [
        'In the end, the search happened by accident. On February the sixth, 2002, police got a warrant for illegal firearms at the Pickton farm. Both Pickton brothers were arrested, and police got a second warrant, based on what they saw. Personal items belonging to missing women were found. The farm was sealed.']),
    (S('stage', title='February 22, 2002', chips=['Robert Pickton arrested again', 'Charged with first-degree murder', 'Sereena Abotsway and Mona Wilson'], bg='port_coquitlam_yard', bgs=['port_coquitlam_yard', 'cpr_yard1']), [
        'On February the twenty-second, Pickton was arrested again, and charged with two counts of first-degree murder, for Sereena Abotsway and Mona Wilson. More charges followed through that year. And in 2005, twelve more.']),
]

C4 = [
    (S('chapter', n=4, title='The trial', sub='2002 to 2010', bg='new_westminster_courts'), [
        'Part four. The trial.']),
    (S('stage', title='The search of the farm', chips=['Excavations lasted until November 2003', 'The cost passed C$70 million', 'DNA of 33 women found'], bg='cpr_yard2'), [
        'The search of the farm went on until November 2003, and cost more than seventy million Canadian dollars. Investigators eventually found the DNA of thirty-three women. We will not describe how or where. The farm was fenced off, and was still fenced off in 2023.']),
    (S('photo', img='new_westminster_courts', tag='New Westminster courts · CC BY 2.0', cap=['The Supreme Court of British Columbia, New Westminster']), [
        'The trial began on January the thirtieth, 2006, in New Westminster. Pickton pleaded not guilty to twenty-seven counts of first-degree murder. The judge threw out one of them, for lack of evidence. And in August, he split the rest in two. Six counts would go to trial first, and twenty would wait.']),
    (S('stage', title='The six', chips=['Sereena Abotsway, 29', 'Mona Wilson, 26 · Andrea Joesbury, 22', 'Brenda Wolfe, 32 · Georgina Papin, 34 · Marnie Frey, 24'], bg='dtes_east_hastings'), [
        'The six women were Sereena Abotsway, twenty-nine. Mona Wilson, twenty-six. Andrea Joesbury, twenty-two. Brenda Wolfe, thirty-two. Georgina Papin, thirty-four. And Marnie Frey, twenty-four.']),
    (S('stage', title='What the jury heard', chips=['Pickton\'s own words to police', 'Recorded statements from friends', 'Items from his trailer'], bg='new_westminster_skyline'), [
        'For almost a year, much of the evidence was heard without the public. When the ban was lifted in January 2007, the details came out. The jury heard recordings of Pickton\'s own statements. They heard from people who knew him. And they heard that about eighty unidentified DNA profiles had been found on the property.']),
    (S('stage', title='A cellmate', chips=['An undercover officer was placed in his cell', 'Reports: Pickton said he killed 49 women', 'Not a finding of any court'], bg='rcmp_bc_patrol'), [
        'There was something else, that became public. An undercover police officer was placed in Pickton\'s cell. According to reports, Pickton told him that he had killed forty-nine women, and that he had wanted to make it fifty. Forty-nine is what he reportedly said. It is not what a court found.']),
    (S('big', lines=['December 9, 2007.', 'Guilty.'], red=1, size=112, bg='new_westminster_courts'), [
        'On December the ninth, 2007, the jury found Robert Pickton guilty of six counts of second-degree murder. They found him not guilty of first-degree murder.']),
    (S('quote', text='Mr. Pickton\'s conduct was murderous and repeatedly so. I cannot know the details but I know this: What happened to them was senseless and despicable.', who='Justice James Williams, sentencing Pickton, December 11, 2007', bg='new_westminster_courts'), [
        'Two days later, after hearing eighteen victim impact statements, the judge sentenced him.']),
    (S('stage', title='The sentence', chips=['Life in prison', 'No parole for 25 years', 'The maximum for second-degree murder'], bg='new_westminster_courts'), [
        'Life in prison. No chance of parole for twenty-five years. The maximum for second-degree murder.']),
    (S('stage', title='Appeals and the stay', chips=['2009: the BC Court of Appeal upholds the convictions', '2010: the Supreme Court of Canada upholds them', 'Aug 2010: the other 20 charges are stayed'], bg='scc_sign', bgs=['scc_sign', 'supreme_court_canada']), [
        'Both sides appealed. In 2009, the British Columbia Court of Appeal upheld the convictions. In 2010, so did the Supreme Court of Canada. And in August 2010, prosecutors stayed the twenty other murder charges. They said that another conviction could not increase his sentence. Some families were disappointed. Others were relieved that they would not have to hear the details in court.']),
]

C5 = [
    (S('chapter', n=5, title='Forsaken', sub='The inquiry, and what came after', bg='bc_legislature_victoria'), [
        'Part five. Forsaken.']),
    (S('stage', title='The Missing Women Commission of Inquiry', chips=['Led by former judge Wally Oppal', 'Looked at the Vancouver police and the RCMP', 'Report: "Forsaken", November 2012'], bg='bc_legislature_victoria'), [
        'After Pickton lost his last appeal, the British Columbia government set up a public inquiry, led by Wally Oppal, a former judge. It looked at how the Vancouver police and the RCMP had handled the disappearances. The families had been asking for it for years.']),
    (S('quote', text='The police investigations into the missing and murdered women were blatant failures.', who='Commissioner Wally Oppal, November 2012 (CBC News)', bg='bc_legislature_victoria'), [
        'The report was called Forsaken. And its conclusion was blunt.']),
    (S('stage', title='What the inquiry found', chips=['Recurring errors, never corrected', 'Discrimination, and poor leadership', 'A fragmented police structure'], bg='dtes_carnegie_centre'), [
        'Oppal said that the critical failures were patterns of error that went unchecked for years. He blamed discrimination, a lack of leadership, outdated approaches, and the fragmented police structure of Greater Vancouver. He recommended a single regional police force.']),
    (S('stage', title='An apology', chips=['Vancouver Police Deputy Chief Doug LePard', '"I wish that all the mistakes that were made, we could undo."', 'He apologised to the families'], bg='vpd_vancouver_police'), [
        'Before the inquiry, a senior Vancouver police officer, Doug LePard, had already apologised to the families. He said, I wish that all the mistakes that were made, we could undo. And I wish that more lives would have been saved.']),
    (S('stage', title='A wider crisis', chips=['Indigenous women are over-represented among the missing and murdered', 'Across Canada, not just in Vancouver', 'Pickton was "one serial predator", the report said'], bg='dtes_east_hastings', bgs=['dtes_east_hastings', 'crab_park']), [
        'The inquiry said that Pickton was one serial predator, but not the only danger. It said that Indigenous women, across Canada, are far more likely to be missing or murdered. The case became part of a national reckoning.']),
    (S('photo', img='dtes_memorial_march', tag='Memorial march, Downtown Eastside · CC BY 2.0', cap=['The Women\'s Memorial March, Downtown Eastside']), [
        'Every year, on February the fourteenth, people march through the Downtown Eastside to remember the missing and murdered women.']),
    (S('stage', title='2018 and 2024', chips=['2018: transferred to Port-Cartier, Quebec', 'May 19, 2024: attacked by another inmate', 'May 31, 2024: died in hospital'], bg='port_cartier_quebec', bgs=['port_cartier_quebec', 'port_cartier_pano']), [
        'In 2018, Pickton was moved to a prison in Port-Cartier, Quebec. On May the nineteenth, 2024, another inmate attacked him. Pickton died in hospital on May the thirty-first. In 2025, the other inmate, Martin Charest, pleaded guilty to murder. He told the court he did it for the victims.']),
    (S('source', id='global_2026_04_exhibits', pub='GLOBAL NEWS  ·  APRIL 2026'), [
        'And the case is not quite over. The RCMP collected about fourteen thousand items from the farm. About forty groups and individuals opposed destroying them, including Indigenous organizations, who said that the items might still matter. In 2026, a British Columbia judge approved the police request to dispose of the evidence.']),
    (S('photo', img='crab_park_memorial', tag='Crab Park memorial, Vancouver · CC BY-SA 3.0', cap=['A memorial at Crab Park, Vancouver']), [
        'At Crab Park, near the Downtown Eastside, there is a memorial.']),
    (S('big', lines=['Six names.', 'Dozens more.'], red=1, size=118, bg='dtes_aerial'), [
        'Sereena Abotsway. Mona Wilson. Andrea Joesbury. Brenda Wolfe. Georgina Papin. Marnie Frey. Six names in a verdict. And dozens more women, whose lives were just as real.']),
    (S('big', lines=['Why did nobody', 'look sooner?'], red=1, size=112, bg='dtes_dusk'), [
        'The most important question of this case is not about the man. It is about all of us. Why did nobody look sooner? Tell us in the comments, and follow for the next case.']),
]

CHAPTERS = [C1, C2, C3, C4, C5]
