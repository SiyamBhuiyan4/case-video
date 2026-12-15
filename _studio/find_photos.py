"""find_photos.py <out_dir> name="query" ...  -> fetches one freely licensed landscape photo per name, logs credits."""
import sys, time, urllib.request
from pathlib import Path
from commons import api, CTX, UA
OUT = Path(sys.argv[1]); log = OUT / "credits.txt"
for arg in sys.argv[2:]:
    name, q = arg.split("=", 1)
    if (OUT / f"{name}.jpg").exists(): continue
    time.sleep(7)
    try:
        r = api({"action": "query", "format": "json", "generator": "search", "gsrsearch": q, "gsrnamespace": 6, "gsrlimit": 25,
                 "prop": "imageinfo", "iiprop": "url|size|extmetadata|mime", "iiurlwidth": 1920})
        for p in sorted(r.get("query", {}).get("pages", {}).values(), key=lambda p: p["index"]):
            i = p["imageinfo"][0]; lic = i["extmetadata"].get("LicenseShortName", {}).get("value", "")
            if i["mime"] == "image/jpeg" and i["width"] > 1400 and i["width"] > i["height"] * 1.25 and (lic.startswith("CC") or lic == "Public domain") and not any(w in p["title"].lower() for w in ("map", "seal", "logo", "drawing", "plan")):
                (OUT / f"{name}.jpg").write_bytes(urllib.request.urlopen(urllib.request.Request(i.get("thumburl") or i["url"], headers=UA), timeout=120, context=CTX).read())
                with log.open("a") as f: f.write(f'{name}.jpg | {p["title"]} | {lic} | {i["descriptionurl"]}\n')
                print(name, "|", p["title"], "|", lic); break
        else: print(name, "none", {k: str(v)[:200] for k, v in r.items() if k != "query"}, len(r.get("query", {}).get("pages", {})))
    except Exception as e: print(name, e)
