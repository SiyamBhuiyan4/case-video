"""Fetches free recordings from Wikimedia Commons (by category, so no search quota) into sfx/<name>.wav and logs credits."""
import re, subprocess, time, urllib.request
from pathlib import Path
from commons import api, CTX, UA
OUT = Path(__file__).resolve().parent / "sfx"; OUT.mkdir(exist_ok=True)
CATS = {"shot": ["Gunshot"], "rain": ["Sounds of rain"], "crickets": ["Gryllidae sounds", "Sounds of crickets"], "ring": ["Sounds of telephones", "Ringtones of telephones"],
        "dog": ["Dog barking", "Sounds of dogs"], "siren": ["Siren sounds", "Sounds of sirens"], "glass": ["Sounds of glass"], "steps": ["Sounds of footsteps", "Footstep sounds"],
        "door": ["Sounds of doors"], "clock": ["Sounds of clocks"], "engine": ["Sounds of automobiles"], "heart": ["Heart sounds"]}
PREFER = {"rain": "calm rain", "shot": "gunshot"}
for name, cats in CATS.items():
    if (OUT / f"{name}.wav").exists(): continue
    try:
        titles = []
        for c in cats:
            time.sleep(2)
            r = api({"action": "query", "format": "json", "list": "categorymembers", "cmtitle": "Category:" + c, "cmtype": "file", "cmlimit": 60})
            titles += [m["title"] for m in r.get("query", {}).get("categorymembers", []) if m["title"].lower().endswith((".ogg", ".oga", ".wav", ".mp3", ".flac"))]
        titles.sort(key=lambda t: PREFER.get(name, "~") not in t.lower())
        for title in titles[:8]:
            time.sleep(2)
            r = api({"action": "query", "format": "json", "titles": title, "prop": "videoinfo", "viprop": "url|size|extmetadata|derivatives"})
            v = next(iter(r["query"]["pages"].values()))["videoinfo"][0]; m = v["extmetadata"]; lic = m.get("LicenseShortName", {}).get("value", "")
            if not (lic in ("Public domain", "CC0") or re.match(r"CC BY(-SA)? ", lic)) or v.get("size", 0) > 9_000_000: continue
            url = next((d["src"] for d in v.get("derivatives", []) if ".mp3" in d["src"]), v["url"])
            ext = url.split("?")[0]; ext = ext[ext.rfind("."):].lower()
            if ext not in (".mp3", ".wav", ".flac"): continue
            raw = OUT / ("raw_" + name + ext)
            raw.write_bytes(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90, context=CTX).read())
            subprocess.run(["afconvert", "-f", "WAVE", "-d", "LEI16@24000", "-c", "1", str(raw), str(OUT / f"{name}.wav")], check=True)
            raw.unlink()
            who = re.sub(r"<[^>]+>", "", m.get("Artist", {}).get("value", "?")).strip()[:80]
            with (OUT / "credits.txt").open("a") as f: f.write(f"{name}.wav | {title} | {who} | {lic}\n")
            print(name, "|", title, "|", lic, flush=True); break
        else: print(name, "none", len(titles), flush=True)
    except Exception as e: print(name, str(e)[:150], flush=True)
