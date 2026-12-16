#!/usr/bin/env python3
"""get_real_audio.py   Real recordings (public domain / CC0 / CC BY / CC BY-SA only) from Wikimedia Commons into _studio/sfx/<kind>.wav,
with every file's source and license written to sfx/credits.txt (CC BY files must be credited in the video description).
build2.py uses sfx/<kind>.wav instead of the synthesised sound. A case can have its own: <case>/video/sfx/<kind>.wav.
Slow on purpose (Commons rate limit). An existing file is kept."""
import re, subprocess, sys, time, urllib.request, shutil
from pathlib import Path
from commons import api, CTX, UA

OUT = Path(__file__).resolve().parent / "sfx"; OUT.mkdir(exist_ok=True)
# kind -> search words; the first usable result wins
WANT = {
    "siren": ["siren police", "American police siren", "police siren"],
    "night": ["crickets night", "night ambience crickets", "night insects"],
    "ring": ["telephone bell ringing", "rotary telephone ring", "old telephone bell"],
    "typewriter": ["typewriter typing", "manual typewriter keys", "typing on a typewriter"],
    "clock": ["clock tick", "clock ticking", "pendulum clock"],
    "rain": ["rain", "heavy rain", "rain on roof"],
    "wind": ["wind", "strong wind", "wind blowing"],
    "thunder": ["thunderstorm", "thunder rumble", "thunder"],
    "steps": ["footsteps walking", "footsteps on gravel", "footsteps"],
    "engine": ["car engine start", "car engine idle"],
    "dog": ["dog barking"],
    "radio": ["static noise radio", "shortwave radio", "radio static"],
}
# the file name must say what it is (Commons search returns loose matches, e.g. songs for "radio")
MUST = {"siren": "siren", "night": "cricket|night|insect", "ring": "telephone|phone", "typewriter": "typewriter|typing", "clock": "clock|tick",
        "rain": "rain", "wind": "wind", "thunder": "thunder", "steps": "footstep|steps|walking", "engine": "engine|car", "dog": "dog|bark", "radio": "static|radio noise|shortwave"}
OK = lambda lic: lic in ("Public domain", "CC0") or re.match(r"CC BY(-SA)? \d", lic or "")

def convert(src, dst, maxsec=40):
    import os; ff = os.environ.get("FFMPEG") or shutil.which("ffmpeg")
    if ff: return subprocess.run([ff, "-y", "-loglevel", "error", "-i", str(src), "-t", str(maxsec), "-ac", "1", "-ar", "24000", "-sample_fmt", "s16", str(dst)]).returncode == 0
    if shutil.which("afconvert"): return subprocess.run(["afconvert", "-f", "WAVE", "-d", "LEI16@24000", "-c", "1", str(src), str(dst)]).returncode == 0
    return False

def main(kinds):
    cred = OUT / "credits.txt"; have = cred.read_text() if cred.exists() else ""
    for kind in kinds:
        if (OUT / f"{kind}.wav").exists(): print(kind, "already there"); continue
        got = False
        for q in WANT[kind]:
            time.sleep(6)
            try: r = api({"action": "query", "format": "json", "generator": "search", "gsrsearch": q + " filetype:audio", "gsrnamespace": 6, "gsrlimit": 10,
                          "prop": "videoinfo", "viprop": "url|size|extmetadata|derivatives"})
            except Exception as e: print(kind, "search failed:", e); time.sleep(30); continue
            for p in r.get("query", {}).get("pages", {}).values():
                v = (p.get("videoinfo") or [{}])[0]; m = v.get("extmetadata", {}); lic = m.get("LicenseShortName", {}).get("value", "")
                if not re.search(MUST[kind], p["title"], re.I) or re.search(r"ringing tone|ding|song|hymn|anthem|hatikva", p["title"], re.I): continue
                if not OK(lic) or v.get("size", 0) > 15_000_000 or any(w in p["title"].lower() for w in ("song", "music", "speech", "isrc", "interview", "ding", "ringing tone", "ringback", "dial tone")): continue
                url = next((d["src"] for d in v.get("derivatives", []) if d["src"].endswith(".mp3")), v.get("url", ""))
                if not url: continue
                raw = OUT / ("raw_" + kind + url[url.rfind("."):].split("?")[0])
                try:
                    time.sleep(3); raw.write_bytes(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90, context=CTX).read())
                    if convert(raw, OUT / f"{kind}.wav"):
                        artist = re.sub("<[^>]+>", "", m.get("Artist", {}).get("value", "unknown")).strip()
                        line = f"{kind}.wav | {p['title']} | {artist} | {lic} | https://commons.wikimedia.org/wiki/{p['title'].replace(' ', '_')}\n"
                        have += line; cred.write_text(have); print("got", line.strip()); got = True
                finally: raw.unlink(missing_ok=True)
                if got: break
            if got: break
        if not got: print(kind, ": nothing usable found")

if __name__ == "__main__":
    main(sys.argv[1:] or list(WANT))
