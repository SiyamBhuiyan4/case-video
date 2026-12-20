#!/usr/bin/env python3
"""gather_008_020.py — Comprehensive local resource gatherer for cases 008–020.

Run from a normal macOS Terminal:
  python3 "/Users/mdyeakubsarker/Downloads/usa crimes/_studio/gather_008_020.py"

What it gathers and stores (with credits, URLs, and licenses):
  1. Wikipedia main + sub-articles + external links/image lists -> <case>/research/wiki_texts/
  2. Google News RSS feed headlines + links -> <case>/research/google_news_rss.json
  3. All freely licensed (PD/CC) Wikimedia Commons category & search images (portraits, victims,
     mugshots, evidence, vintage newspapers, locations) -> <case>/research/commons_all/ + credits.txt
  4. Landscape 1200px+ location photos -> <case>/video/extra/ + credits.txt (studio format)
  5. Verified US Federal PD FBI audio/video (e.g. Case 013 MP3) -> <case>/video/sfx/ & video/clips/
  6. Internet Archive PD/CC items index -> <case>/research/internet_archive_hits.json
  7. Scraped full article/court/gov texts from sources.md URLs -> <case>/research/scraped_articles/
  8. Verified Chrome screenshots + highlight boxes -> <case>/video/sources/*.png & *.json via capture.py
"""
import concurrent.futures, json, re, shutil, ssl, subprocess, sys, time, urllib.parse, urllib.request, xml.etree.ElementTree as ET
from pathlib import Path
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent
STUDIO = Path(__file__).resolve().parent
CTX = ssl.create_default_context(cafile="/etc/ssl/cert.pem")
UA = "MidnightSignalDocumentaryResearch/1.0 (documentary research)"
HDR = {"User-Agent": UA}

CASE_FOLDERS = [
    "008_USA_John_Wayne_Gacy",
    "009_USA_David_Berkowitz",
    "010_USA_Edmund_Kemper",
    "011_USA_Aileen_Wuornos",
    "012_USA_Israel_Keyes",
    "013_USA_Ted_Kaczynski",
    "014_USA_D_C_sniper_attacks",
    "015_USA_D_B_Cooper",
    "016_USA_Chicago_Tylenol_murders",
    "017_USA_Black_Dahlia",
    "018_USA_Gilgo_Beach_serial_killings",
    "019_Canada_Robert_Pickton",
    "020_Canada_Russell_Williams_criminal",
]

WIKI_PAGES = {
    "008_USA_John_Wayne_Gacy": ["John Wayne Gacy", "Murder of Robert Piest", "List of victims of John Wayne Gacy"],
    "009_USA_David_Berkowitz": ["David Berkowitz", "Jimmy Breslin", "Son of Sam law"],
    "010_USA_Edmund_Kemper": ["Edmund Kemper"],
    "011_USA_Aileen_Wuornos": ["Aileen Wuornos", "Aileen: Life and Death of a Serial Killer", "Aileen Wuornos: The Selling of a Serial Killer"],
    "012_USA_Israel_Keyes": ["Israel Keyes", "Samantha Koenig"],
    "013_USA_Ted_Kaczynski": ["Ted Kaczynski", "Unabomber Manifesto", "David Kaczynski"],
    "014_USA_D_C_sniper_attacks": ["D.C. sniper attacks", "John Allen Muhammad", "Lee Boyd Malvo", "Charles Moose"],
    "015_USA_D_B_Cooper": ["D. B. Cooper", "Richard McCoy Jr.", "Northwest Orient Airlines Flight 305"],
    "016_USA_Chicago_Tylenol_murders": ["Chicago Tylenol murders", "Stella Nickell"],
    "017_USA_Black_Dahlia": ["Black Dahlia", "George Hodel", "Steve Hodel"],
    "018_USA_Gilgo_Beach_serial_killings": ["Gilgo Beach serial killings", "Rex Heuermann", "Shannan Gilbert"],
    "019_Canada_Robert_Pickton": ["Robert Pickton", "Missing Women Commission of Inquiry"],
    "020_Canada_Russell_Williams_criminal": ["Russell Williams (criminal)", "CFB Trenton", "Jim Smyth (police officer)"],
}

COMMONS_CATEGORIES = {
    "008_USA_John_Wayne_Gacy": ["Category:John Wayne Gacy"],
    "009_USA_David_Berkowitz": ["Category:David Berkowitz"],
    "010_USA_Edmund_Kemper": ["Category:Edmund Kemper"],
    "011_USA_Aileen_Wuornos": ["Category:Aileen Wuornos"],
    "012_USA_Israel_Keyes": [],
    "013_USA_Ted_Kaczynski": ["Category:Ted Kaczynski"],
    "014_USA_D_C_sniper_attacks": ["Category:D.C. sniper attacks"],
    "015_USA_D_B_Cooper": ["Category:D. B. Cooper"],
    "016_USA_Chicago_Tylenol_murders": [],
    "017_USA_Black_Dahlia": ["Category:Elizabeth Short"],
    "018_USA_Gilgo_Beach_serial_killings": [],
    "019_Canada_Robert_Pickton": [],
    "020_Canada_Russell_Williams_criminal": [],
}

COMMONS_SEARCHES = {
    "008_USA_John_Wayne_Gacy": ["John Wayne Gacy", "Robert Piest"],
    "009_USA_David_Berkowitz": ["David Berkowitz", "Son of Sam"],
    "010_USA_Edmund_Kemper": ["Edmund Kemper"],
    "011_USA_Aileen_Wuornos": ["Aileen Wuornos"],
    "012_USA_Israel_Keyes": ["Israel Keyes", "Samantha Koenig"],
    "013_USA_Ted_Kaczynski": ["Ted Kaczynski", "Unabomber"],
    "014_USA_D_C_sniper_attacks": ["D.C. sniper", "John Allen Muhammad", "Charles Moose"],
    "015_USA_D_B_Cooper": ["D. B. Cooper", "DB Cooper"],
    "016_USA_Chicago_Tylenol_murders": ["Chicago Tylenol", "James W Lewis", "TylenolKillerSuspect"],
    "017_USA_Black_Dahlia": ["Elizabeth Short", "Black Dahlia"],
    "018_USA_Gilgo_Beach_serial_killings": ["Gilgo Beach", "Ocean Parkway Long Island", "Rex Heuermann"],
    "019_Canada_Robert_Pickton": ["Robert Pickton", "Port Coquitlam", "Downtown Eastside"],
    "020_Canada_Russell_Williams_criminal": ["Russell Williams", "CFB Trenton"],
}

LANDSCAPE_EXTRA = {
    "010_USA_Edmund_Kemper": {
        "santacruz": "Santa Cruz California coast",
        "ucsc": "UC Santa Cruz campus",
        "berkeley": "University of California Berkeley",
        "highway1": "California State Route 1 Santa Cruz",
        "atascadero": "Atascadero State Hospital",
        "vacaville": "California Medical Facility Vacaville",
        "pueblo": "Pueblo Colorado",
        "santacruz_court": "Santa Cruz County Courthouse",
    },
    "011_USA_Aileen_Wuornos": {
        "daytona": "Daytona Beach Florida",
        "i95_fl": "Interstate 95 Florida",
        "i75_fl": "Interstate 75 Florida",
        "ocala_forest": "Ocala National Forest Florida",
        "deland_court": "Volusia County Courthouse DeLand",
        "raiford": "Florida State Prison Raiford",
        "ormond": "Ormond Beach Florida",
    },
    "012_USA_Israel_Keyes": {
        "anchorage": "Anchorage Alaska skyline",
        "matanuska": "Matanuska Lake Alaska",
        "essex_vt": "Essex Junction Vermont",
        "adirondack": "Adirondack Park New York",
        "lufkin_tx": "Lufkin Texas",
        "crescent_lake": "Lake Crescent Washington",
        "deschutes": "Deschutes River Oregon",
    },
    "013_USA_Ted_Kaczynski": {
        "lincoln_mt": "Lincoln Montana forest",
        "harvard": "Harvard Yard Cambridge",
        "michigan": "University of Michigan Ann Arbor",
        "berkeley": "UC Berkeley Sather Gate",
        "northwestern": "Northwestern University Evanston",
        "sacramento": "Sacramento California skyline",
        "dulles": "Washington Dulles International Airport",
        "adx_florence": "ADX Florence Colorado",
    },
    "014_USA_D_C_sniper_attacks": {
        "beltway": "Capital Beltway Interstate 495",
        "rockville": "Rockville Maryland",
        "bowie": "Bowie Maryland",
        "fredericksburg": "Fredericksburg Virginia",
        "manassas": "Manassas Virginia",
        "montgomery_al": "Montgomery Alabama",
        "tacoma": "Tacoma Washington",
    },
    "015_USA_D_B_Cooper": {
        "columbia_river": "Columbia River Vancouver Washington",
        "lewis_river": "Lake Merwin Washington",
        "seatac": "Seattle-Tacoma International Airport",
        "portland_airport": "Portland International Airport",
        "reno_airport": "Reno-Tahoe International Airport",
        "boeing727": "Boeing 727 rear airstair",
    },
    "016_USA_Chicago_Tylenol_murders": {
        "old_town_chi": "Old Town Chicago",
        "arlington_hts": "Arlington Heights Illinois",
        "elk_grove": "Elk Grove Village Illinois",
        "chicago_skyline": "Chicago Illinois skyline",
        "boise_idaho": "Boise Idaho",
    },
    "017_USA_Black_Dahlia": {
        "biltmore_la": "Millennium Biltmore Hotel Los Angeles",
        "leimert_park": "Leimert Park Los Angeles",
        "sowden_house": "Sowden House Los Feliz",
        "la_city_hall": "Los Angeles City Hall 1940s",
        "oakland_cem": "Mountain View Cemetery Oakland",
    },
    "018_USA_Gilgo_Beach_serial_killings": {
        "gilgo_beach": "Gilgo Beach New York",
        "massapequa": "Massapequa Park New York",
        "midtown_nyc": "Fifth Avenue Midtown Manhattan",
        "riverhead_court": "Suffolk County Courthouse Riverhead",
        "fire_island": "Fire Island New York beach",
        "avalanche": "Chevrolet Avalanche",
    },
    "019_Canada_Robert_Pickton": {
        "port_coquitlam": "Port Coquitlam British Columbia",
        "hastings_dtes": "East Hastings Street Vancouver",
        "new_west_court": "New Westminster Law Courts",
        "scc_ottawa": "Supreme Court of Canada Ottawa",
        "port_cartier": "Port-Cartier Quebec",
    },
    "020_Canada_Russell_Williams_criminal": {
        "tweed_on": "Tweed Ontario",
        "belleville_on": "Belleville Ontario",
        "highway37": "Ontario Highway 37",
        "ottawa_city": "Ottawa Ontario skyline",
        "brighton_on": "Brighton Ontario",
        "port_cartier": "Port-Cartier Quebec",
    },
}

GOOGLE_NEWS_QUERIES = {
    "008_USA_John_Wayne_Gacy": "John Wayne Gacy victim identified DNA",
    "009_USA_David_Berkowitz": "David Berkowitz Son of Sam parole",
    "010_USA_Edmund_Kemper": "Edmund Kemper parole denied",
    "011_USA_Aileen_Wuornos": "Aileen Wuornos Florida Supreme Court execution",
    "012_USA_Israel_Keyes": "Israel Keyes FBI kill kit",
    "013_USA_Ted_Kaczynski": "Ted Kaczynski Unabomber manifesto",
    "014_USA_D_C_sniper_attacks": "Lee Boyd Malvo D.C. sniper resentencing",
    "015_USA_D_B_Cooper": "D.B. Cooper parachute McCoy FBI",
    "016_USA_Chicago_Tylenol_murders": "Chicago Tylenol murders Betkouski Lewis",
    "017_USA_Black_Dahlia": "Black Dahlia Elizabeth Short LAPD",
    "018_USA_Gilgo_Beach_serial_killings": "Rex Heuermann Gilgo Beach guilty plea sentencing",
    "019_Canada_Robert_Pickton": "Robert Pickton Port-Cartier death investigation",
    "020_Canada_Russell_Williams_criminal": "Russell Williams Jim Smyth interrogation",
}

AUDIO_DOWNLOADS = [
    ("013_USA_Ted_Kaczynski", "video/sfx/inside_fbi_unabomber.mp3",
     "https://www.fbi.gov/audio-repository/inside-the-fbi-podcast-the-unabomber-case-040821.mp3"),
]

# Captures: (case, prefix, url, list_of_candidate_phrases_to_highlight)
CAPTURES = [
    ("010_USA_Edmund_Kemper", "ksbw_parole24", "https://www.ksbw.com/article/parole-denied-california-santa-cruz-county-serial-killer/61546374", ["denied parole", "Kemper"]),
    ("010_USA_Edmund_Kemper", "lookout_24", "https://lookout.co/santa-cruz-serial-killer-ed-kemper-denied-parole-again/", ["2031", "Kemper"]),
    ("010_USA_Edmund_Kemper", "latimes_85", "https://www.latimes.com/archives/la-xpm-1985-06-04-mn-6748-story.html", ["Kemper"]),
    ("010_USA_Edmund_Kemper", "nypost_16", "https://nypost.com/2016/02/10/serial-killer-quoted-in-american-psycho-doesnt-want-to-leave-jail/", ["Kemper"]),
    ("010_USA_Edmund_Kemper", "ap_19", "https://web.archive.org/web/20191015132036/https://apnews.com/de4dab038fbb360c9549f3726be9f129", ["Kemper"]),
    ("011_USA_Aileen_Wuornos", "justia_81466", "https://law.justia.com/cases/florida/supreme-court/1995/81466-0.html", ["Mallory", "Wuornos"]),
    ("011_USA_Aileen_Wuornos", "justia_79484", "https://law.justia.com/cases/florida/supreme-court/1994/79484-0.html", ["Wuornos"]),
    ("011_USA_Aileen_Wuornos", "ap_exec", "https://web.archive.org/web/20230405080115/https://apnews.com/article/02cb5e52d50e756b8576d1b9a37f184a", ["Wuornos"]),
    ("011_USA_Aileen_Wuornos", "cnn_exec", "https://web.archive.org/web/20080605154630/http://archives.cnn.com/2002/LAW/10/09/wuornos.execution/index.html", ["Independence Day", "Wuornos"]),
    ("011_USA_Aileen_Wuornos", "latimes_91", "https://www.latimes.com/archives/la-xpm-1991-12-17-vw-496-story.html", ["Wuornos"]),
    ("012_USA_Israel_Keyes", "fbi_story", "https://web.archive.org/web/20160306093240/https://www.fbi.gov/news/stories/2013/august/new-information-released-in-serial-killer-case", ["Keyes"]),
    ("012_USA_Israel_Keyes", "cbs_skulls", "https://www.cbsnews.com/news/israel-keyes-serial-killer-skulls-blood-48-hours/", ["skulls", "Keyes"]),
    ("012_USA_Israel_Keyes", "cbs_evidence", "https://www.cbsnews.com/news/israel-keyes-fbi-evidence-serial-killer-unknown-victims-48-hours/", ["Keyes"]),
    ("012_USA_Israel_Keyes", "abc_ode", "https://web.archive.org/web/20200712150317/https://abcnews.go.com/US/serial-killer-israel-keyes-suicide-letter-creepy-ode/story?id=18421558", ["Keyes"]),
    ("012_USA_Israel_Keyes", "adn_suicide", "https://web.archive.org/web/20171007120602/https://www.adn.com/crime-justice/article/israel-keyes-dead-apparent-suicide-suspected-lower-48-deaths/2012/12/02/", ["Keyes"]),
    ("013_USA_Ted_Kaczynski", "fbi_unabom", "https://web.archive.org/web/20210221210113/https://www.fbi.gov/history/famous-cases/unabomber", ["Kaczynski"]),
    ("013_USA_Ted_Kaczynski", "wapo_manifesto", "https://web.archive.org/web/20110504021131/http://www.washingtonpost.com/wp-srv/national/longterm/unabomber/manifesto.decsn.htm", ["manifesto", "Kaczynski"]),
    ("013_USA_Ted_Kaczynski", "wapo_trial", "https://web.archive.org/web/20110504021134/http://www.washingtonpost.com/wp-srv/national/longterm/unabomber/trialstory.htm", ["Kaczynski"]),
    ("013_USA_Ted_Kaczynski", "nyt_sanity", "https://www.nytimes.com/1998/01/08/us/kaczynski-can-t-drop-lawyers-or-block-a-mental-illness-defense.html", ["Kaczynski"]),
    ("013_USA_Ted_Kaczynski", "atlantic_murray", "https://web.archive.org/web/20140821120634/https://www.theatlantic.com/magazine/archive/2000/06/harvard-and-the-making-of-the-unabomber/378239/", ["Murray", "Kaczynski"]),
    ("014_USA_D_C_sniper_attacks", "fbi_snipers", "https://web.archive.org/web/20200923235659/https://www.fbi.gov/history/famous-cases/beltway-snipers", ["Muhammad", "Malvo"]),
    ("014_USA_D_C_sniper_attacks", "cnn_alabama", "https://web.archive.org/web/20050504003349/http://archives.cnn.com/2002/US/South/10/24/alabama.connection/", ["Montgomery"]),
    ("014_USA_D_C_sniper_attacks", "cnn_trial", "https://web.archive.org/web/20041127041821/http://edition.cnn.com/2003/LAW/11/19/sprj.dcsp.muhammad.trial/index.html", ["Muhammad"]),
    ("014_USA_D_C_sniper_attacks", "cnn_confess", "http://www.cnn.com/2010/CRIME/03/04/malvo.sniper.confession/index.html", ["Malvo"]),
    ("014_USA_D_C_sniper_attacks", "nyt_caprice", "https://www.nytimes.com/2002/10/25/us/the-hunt-for-a-sniper-the-vehicle-fbi-asks-co-owner-of-car-to-come-forward.html", ["Caprice", "Muhammad"]),
    ("015_USA_D_B_Cooper", "fbi_cooper", "https://web.archive.org/web/20110117113214/http://www.fbi.gov/news/stories/2009/march/dbcooper_031709", ["Cooper"]),
    ("015_USA_D_B_Cooper", "usatoday_tie", "https://web.archive.org/web/20170530125909/https://www.usatoday.com/story/news/nation-now/2017/01/13/scientists-say-they-may-have-new-evidence-db-cooper-case/96575858/", ["titanium", "Cooper"]),
    ("015_USA_D_B_Cooper", "oregonlive_tie", "https://web.archive.org/web/20201111190549/https://www.oregonlive.com/portland/2017/01/latest_db_cooper_theory_skyjac.html", ["Cooper"]),
    ("015_USA_D_B_Cooper", "nyt_mccoy", "https://www.nytimes.com/1972/04/10/archives/skydiver-held-as-hijacker-500000-is-still-missing-skydiver-held-as.html", ["hijacker"]),
    ("015_USA_D_B_Cooper", "cbs_cooper", "https://www.cbsnews.com/news/d-b-cooper-found-at-last/", ["Cooper"]),
    ("016_USA_Chicago_Tylenol_murders", "adacounty_2026", "https://adacounty.id.gov/sheriff/acso/acso-solves-decades-old-unknown-wanderer-cold-case/", ["Betkouski"]),
    ("016_USA_Chicago_Tylenol_murders", "pbs_tylenol", "https://www.pbs.org/newshour/health/tylenol-murders-1982", ["cyanide", "Tylenol"]),
    ("016_USA_Chicago_Tylenol_murders", "cbs_janus", "https://www.cbsnews.com/chicago/news/1982-tylenol-poisoning-murders-janus-family/", ["Janus", "Tylenol"]),
    ("016_USA_Chicago_Tylenol_murders", "tribune_24h", "https://www.chicagotribune.com/investigations/ct-tylenol-murders-unsealed-first-24-hours-20220922-2mts4uwyzjgard6cawicu2myvm-htmlstory.html", ["Tylenol"]),
    ("016_USA_Chicago_Tylenol_murders", "nyt_lewis", "https://web.archive.org/web/20160305180449/http://www.nytimes.com/1984/01/15/us/tylenol-figure-is-convicted.html", ["Lewis"]),
    ("017_USA_Black_Dahlia", "guardian_hodel", "https://www.theguardian.com/us-news/2016/may/26/black-dahlia-murder-steve-hodel-elizabeth-short", ["Hodel", "Short"]),
    ("017_USA_Black_Dahlia", "bbc_dahlia", "https://www.bbc.com/news/world-us-canada-38513320", ["Elizabeth Short", "Black Dahlia"]),
    ("017_USA_Black_Dahlia", "nydn_70", "https://web.archive.org/web/20231228100430/https://www.nydailynews.com/2016/01/15/nearly-70-years-after-her-murder-here-are-the-things-we-still-dont-know-about-black-dahlia/", ["Short"]),
    ("017_USA_Black_Dahlia", "latimes_03", "https://www.latimes.com/archives/la-xpm-2003-jan-09-me-asdel9-story.html", ["Short"]),
    ("018_USA_Gilgo_Beach_serial_killings", "abc7_mack", "https://abc7ny.com/gilgo-beach-murder-victim-identified-as-valerie-mack/6217196/", ["Valerie Mack"]),
    ("018_USA_Gilgo_Beach_serial_killings", "cbs_gilbert911", "https://www.cbsnews.com/news/long-island-serial-killer-shannan-gilbert-911-call-ordered-released/", ["Gilbert"]),
    ("018_USA_Gilgo_Beach_serial_killings", "nyt_arrest", "https://www.nytimes.com/2023/07/14/nyregion/gilgo-beach-murders-long-island-suspect.html", ["Heuermann"]),
    ("018_USA_Gilgo_Beach_serial_killings", "nyp_burke", "https://nypost.com/2015/12/12/busted-ex-police-chief-blocked-fbi-probe-of-gilgo-beach-murders/", ["Burke", "FBI"]),
    ("019_Canada_Robert_Pickton", "canlii_scc", "https://www.canlii.org/en/ca/scc/doc/2010/2010scc32/2010scc32.html", ["Pickton"]),
    ("019_Canada_Robert_Pickton", "cnn_trial", "https://web.archive.org/web/20070124185559/http://www.cnn.com/2007/WORLD/americas/01/22/canada.trial.ap/index.html", ["Pickton"]),
    ("019_Canada_Robert_Pickton", "globe_stayed", "https://www.theglobeandmail.com/news/national/british-columbia/pickton-legal-saga-ends-as-remaining-charges-stayed/article1662145/", ["Pickton"]),
    ("020_Canada_Russell_Williams_criminal", "bbc_williams", "https://www.bbc.co.uk/news/world-us-canada-11489774", ["Williams"]),
    ("020_Canada_Russell_Williams_criminal", "cbc_timeline", "https://web.archive.org/web/20100409010419/http://www.cbc.ca/canada/story/2010/03/30/f-col-russell-williams-timeline.html", ["Williams"]),
    ("020_Canada_Russell_Williams_criminal", "globe_sentence", "https://web.archive.org/web/20101023061813/http://www.theglobeandmail.com/news/national/two-life-sentences-for-sex-killer-williamss-despicable-crimes/article1766784/", ["Williams"]),
    ("020_Canada_Russell_Williams_criminal", "cbc_rank", "https://www.cbc.ca/news/canada/russell-williams-stripped-of-colonel-s-rank-1.865703", ["Williams"]),
]

OK_LIC = lambda lic: lic in ("Public domain", "CC0") or str(lic).startswith("CC BY")

def fetch_json(url, params=None, timeout=25):
    if params:
        url = url + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers=HDR)
    with urllib.request.urlopen(req, timeout=timeout, context=CTX) as r:
        return json.load(r)

def safe_slug(name):
    return re.sub(r"[^A-Za-z0-9._-]+", "_", name).strip("_")[:90]

def step1_wiki_texts():
    print("\n=== 1. Downloading Wikipedia texts & metadata ===")
    for case, titles in WIKI_PAGES.items():
        out_dir = ROOT / case / "research" / "wiki_texts"
        out_dir.mkdir(parents=True, exist_ok=True)
        for t in titles:
            dst = out_dir / f"{safe_slug(t)}.txt"
            if dst.exists():
                continue
            try:
                data = fetch_json("https://en.wikipedia.org/w/api.php", {
                    "action": "query", "format": "json", "titles": t, "redirects": 1,
                    "prop": "extracts|info|images|extlinks", "explaintext": 1, "exlimit": 1,
                    "inprop": "url", "imlimit": 80, "ellimit": 150
                })
                for pid, p in data.get("query", {}).get("pages", {}).items():
                    if pid != "-1":
                        hdr = f"TITLE: {p.get('title')}\nURL: {p.get('fullurl')}\nREVID: {p.get('lastrevid')}\n\n"
                        dst.write_text(hdr + p.get("extract", ""))
                        meta = {
                            "title": p.get("title"), "url": p.get("fullurl"), "revid": p.get("lastrevid"),
                            "images": [i.get("title") for i in p.get("images", [])],
                            "extlinks": [e.get("*") for e in p.get("extlinks", [])]
                        }
                        dst.with_suffix(".json").write_text(json.dumps(meta, indent=2))
                        print(f"  [wiki] {case} -> {dst.name}")
            except Exception as e:
                print(f"  [wiki ERR] {t}: {e}")
            time.sleep(0.4)

def step2_google_news_rss():
    print("\n=== 2. Fetching Google News RSS headlines & links ===")
    for case, q in GOOGLE_NEWS_QUERIES.items():
        dst = ROOT / case / "research" / "google_news_rss.json"
        if dst.exists():
            continue
        url = "https://news.google.com/rss/search?" + urllib.parse.urlencode({"q": q, "hl": "en-US", "gl": "US", "ceid": "US:en"})
        try:
            xml_bytes = urllib.request.urlopen(urllib.request.Request(url, headers=HDR), timeout=20, context=CTX).read()
            root = ET.fromstring(xml_bytes)
            items = []
            for it in root.findall("./channel/item")[:25]:
                items.append({
                    "title": it.findtext("title"),
                    "link": it.findtext("link"),
                    "pubDate": it.findtext("pubDate"),
                    "source": it.findtext("source"),
                })
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_text(json.dumps({"query": q, "items": items}, indent=2))
            print(f"  [gnews] {case}: {len(items)} articles")
        except Exception as e:
            print(f"  [gnews ERR] {case}: {e}")
        time.sleep(0.5)

def download_commons_file(p, out_dir, cred_file, prefix=None):
    i = (p.get("imageinfo") or [{}])[0]
    m = i.get("extmetadata", {})
    lic = m.get("LicenseShortName", {}).get("value", "")
    mime = i.get("mime", "")
    if not OK_LIC(lic) or mime not in ("image/jpeg", "image/png"):
        return False
    ext = ".png" if "png" in mime else ".jpg"
    fname = f"{prefix}{ext}" if prefix else safe_slug(p["title"].replace("File:", ""))
    if not fname.lower().endswith((".jpg", ".jpeg", ".png")):
        fname += ext
    dst = out_dir / fname
    if dst.exists():
        return True
    img_url = i.get("thumburl") or i.get("url")
    if not img_url:
        return False
    dst.write_bytes(urllib.request.urlopen(urllib.request.Request(img_url, headers=HDR), timeout=90, context=CTX).read())
    artist = re.sub("<[^>]+>", "", m.get("Artist", {}).get("value", "unknown"))
    artist = " ".join(artist.split())[:100]
    with cred_file.open("a") as f:
        f.write(f'{fname} | {p["title"]} | {artist} | {lic} | {i.get("descriptionurl", "")}\n')
    return True

def step3_commons_all():
    print("\n=== 3. Downloading ALL freely licensed Wikimedia Commons case photos (portraits + docs + locations) ===")
    for case in CASE_FOLDERS:
        out_dir = ROOT / case / "research" / "commons_all"
        out_dir.mkdir(parents=True, exist_ok=True)
        cred = out_dir / "credits.txt"
        seen = set()

        for cat in COMMONS_CATEGORIES.get(case, []):
            time.sleep(6)
            try:
                r = fetch_json("https://commons.wikimedia.org/w/api.php", {
                    "action": "query", "format": "json", "generator": "categorymembers",
                    "gcmtitle": cat, "gcmtype": "file", "gcmlimit": 40,
                    "prop": "imageinfo", "iiprop": "url|size|extmetadata|mime", "iiurlwidth": 1920
                })
                for p in r.get("query", {}).get("pages", {}).values():
                    if p["title"] in seen: continue
                    seen.add(p["title"])
                    if download_commons_file(p, out_dir, cred):
                        print(f"  [cat] {case}: {p['title']}")
            except Exception as e:
                print(f"  [cat ERR] {cat}: {e}")

        for q in COMMONS_SEARCHES.get(case, []):
            time.sleep(6)
            try:
                r = fetch_json("https://commons.wikimedia.org/w/api.php", {
                    "action": "query", "format": "json", "generator": "search",
                    "gsrsearch": q + " filetype:bitmap", "gsrnamespace": 6, "gsrlimit": 15,
                    "prop": "imageinfo", "iiprop": "url|size|extmetadata|mime", "iiurlwidth": 1920
                })
                for p in sorted(r.get("query", {}).get("pages", {}).values(), key=lambda x: x.get("index", 999)):
                    if p["title"] in seen: continue
                    seen.add(p["title"])
                    if download_commons_file(p, out_dir, cred):
                        print(f"  [search] {case}: {p['title']}")
            except Exception as e:
                print(f"  [search ERR] {q}: {e}")

def step4_landscape_extra():
    print("\n=== 4. Downloading landscape 1200px+ photos into video/extra/ ===")
    for case, queries in LANDSCAPE_EXTRA.items():
        out_dir = ROOT / case / "video" / "extra"
        out_dir.mkdir(parents=True, exist_ok=True)
        cred = out_dir / "credits.txt"
        for name, q in queries.items():
            dst = out_dir / f"{name}.jpg"
            if dst.exists():
                continue
            time.sleep(6)
            try:
                r = fetch_json("https://commons.wikimedia.org/w/api.php", {
                    "action": "query", "format": "json", "generator": "search",
                    "gsrsearch": q, "gsrnamespace": 6, "gsrlimit": 20,
                    "prop": "imageinfo", "iiprop": "url|size|extmetadata|mime", "iiurlwidth": 1920
                })
                for p in sorted(r.get("query", {}).get("pages", {}).values(), key=lambda x: x.get("index", 999)):
                    i = (p.get("imageinfo") or [{}])[0]
                    lic = i.get("extmetadata", {}).get("LicenseShortName", {}).get("value", "")
                    if i.get("mime") == "image/jpeg" and i.get("width", 0) > 1200 and i["width"] > i.get("height", 1) * 1.15 and OK_LIC(lic):
                        if download_commons_file(p, out_dir, cred, prefix=name):
                            print(f"  [extra] {case}/{name}.jpg <- {p['title']}")
                            break
            except Exception as e:
                print(f"  [extra ERR] {case}/{name}: {e}")

def step5_audio_and_ia():
    print("\n=== 5. Downloading FBI PD audio & searching Internet Archive ===")
    for case, rel_path, url in AUDIO_DOWNLOADS:
        dst = ROOT / case / rel_path
        dst.parent.mkdir(parents=True, exist_ok=True)
        if not dst.exists():
            print(f"  [audio] fetching {url}")
            subprocess.run(["curl", "-L", "--max-time", "180", "-A", UA, "-o", str(dst), url], check=False)

    for case in CASE_FOLDERS:
        dst = ROOT / case / "research" / "internet_archive_hits.json"
        if dst.exists():
            continue
        q = GOOGLE_NEWS_QUERIES[case].split()[0:3]
        title_q = " ".join(q[:2]) if case not in ("014_USA_D_C_sniper_attacks", "015_USA_D_B_Cooper", "016_USA_Chicago_Tylenol_murders", "017_USA_Black_Dahlia", "018_USA_Gilgo_Beach_serial_killings") else {
            "014_USA_D_C_sniper_attacks": "Beltway sniper",
            "015_USA_D_B_Cooper": "D.B. Cooper",
            "016_USA_Chicago_Tylenol_murders": "Chicago Tylenol",
            "017_USA_Black_Dahlia": "Black Dahlia",
            "018_USA_Gilgo_Beach_serial_killings": "Gilgo Beach",
        }[case]
        if case in ("008_USA_John_Wayne_Gacy", "009_USA_David_Berkowitz", "010_USA_Edmund_Kemper", "011_USA_Aileen_Wuornos", "012_USA_Israel_Keyes", "013_USA_Ted_Kaczynski", "019_Canada_Robert_Pickton", "020_Canada_Russell_Williams_criminal"):
            title_q = " ".join(WIKI_PAGES[case][0].split()[:3]).replace("(criminal)", "").strip()
        u = "https://archive.org/advancedsearch.php?" + urllib.parse.urlencode({
            "q": f'("{title_q}")', "fl[]": ["identifier", "title", "mediatype", "licenseurl", "creator", "date"],
            "rows": 35, "page": 1, "output": "json"
        }, doseq=True)
        try:
            raw = subprocess.check_output(["curl", "-4", "-s", "--max-time", "25", "-A", UA, u])
            docs = json.loads(raw).get("response", {}).get("docs", [])
            dst.write_text(json.dumps({"query": title_q, "docs": docs}, indent=2))
            print(f"  [IA] {case}: {len(docs)} items")
        except Exception as e:
            print(f"  [IA ERR] {case}: {e}")

def step6_scrape_sources_and_capture():
    print("\n=== 6. Scraping article texts & capturing verified source screenshots ===")
    cap = STUDIO / "capture.py"
    for case, prefix, url, phrases in CAPTURES:
        # 6a. Save extracted plain text into research/scraped_articles/
        txt_dir = ROOT / case / "research" / "scraped_articles"
        txt_dir.mkdir(parents=True, exist_ok=True)
        txt_path = txt_dir / f"{prefix}.txt"
        if not txt_path.exists():
            try:
                raw = subprocess.check_output(["curl", "-L", "-s", "--max-time", "25", "-A",
                    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/124.0.0.0 Safari/537.36", url])
                soup = BeautifulSoup(raw, "html.parser")
                title = (soup.title.string or "").strip() if soup.title else ""
                paras = [p.get_text(" ", strip=True) for p in soup.find_all(["h1", "h2", "p"])]
                body = "\n\n".join(p for p in paras if len(p) > 25)
                if len(body) > 200:
                    txt_path.write_text(f"URL: {url}\nTITLE: {title}\n\n{body}")
                    print(f"  [text] {case}/{prefix}.txt ({len(body)} chars)")
            except Exception as e:
                print(f"  [text ERR] {case}/{prefix}: {e}")

        # 6b. Capture screenshot via capture.py
        src_dir = ROOT / case / "video" / "sources"
        src_dir.mkdir(parents=True, exist_ok=True)
        out_prefix = src_dir / prefix
        if out_prefix.with_suffix(".png").exists():
            continue
        for phrase in phrases:
            res = subprocess.run([sys.executable, str(cap), url, phrase, str(out_prefix)], capture_output=True, text=True)
            if res.returncode == 0:
                print(f"  [capture OK] {case}/{prefix} ({phrase})")
                break
        else:
            print(f"  [capture SKIP/MISS] {case}/{prefix}")

if __name__ == "__main__":
    step1_wiki_texts()
    step2_google_news_rss()
    step5_audio_and_ia()
    step4_landscape_extra()
    step3_commons_all()
    step6_scrape_sources_and_capture()
    print("\n=== ALL GATHERING COMPLETE ===")
