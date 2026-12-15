"""Real map (USGS, public domain) and extra free pictures (Wikimedia Commons), fetched slowly."""
import json, ssl, sys, time, urllib.request, urllib.parse
from pathlib import Path
from commons import api, CTX, UA
CASE = Path(__file__).resolve().parent.parent / "001_USA_Zodiac_Killer"
OUT = CASE / "video" / "extra"
def get(url, path):
    path.write_bytes(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120, context=CTX).read())
# Web-Mercator box around the north Bay; 16:9
import math
def merc(lon, lat):
    return (lon * 20037508.34 / 180, math.log(math.tan((90 + lat) * math.pi / 360)) * 6378137)
cx, cy = merc(-122.25, 38.205); w = 228000; h = w * 9 / 16
box = [cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2]
if not (OUT / "map.jpg").exists():
    get("https://basemap.nationalmap.gov/arcgis/rest/services/USGSTopo/MapServer/export?" + urllib.parse.urlencode(
        {"bbox": ",".join(map(str, box)), "bboxSR": 3857, "imageSR": 3857, "size": "3840,2160", "format": "jpg", "f": "image"}), OUT / "map.jpg")
places = {"herman": (-122.1420, 38.0949), "bluerock": (-122.1947, 38.1258), "berryessa": (-122.2300, 38.5600), "presidio": (-122.4570, 37.7889),
          "vallejo": (-122.2566, 38.1041), "benicia": (-122.1586, 38.0494), "napa": (-122.2869, 38.2975), "diablo": (-121.9142, 37.8816), "sf": (-122.4194, 37.7749)}
xy = {k: [(merc(*v)[0] - box[0]) / w * 3840, (box[3] - merc(*v)[1]) / h * 2160] for k, v in places.items()}
(OUT / "map.json").write_text(json.dumps(xy))
def commons_file(title, name):
    if (OUT / name).exists(): return
    time.sleep(6)
    r = api({"action": "query", "format": "json", "titles": title, "prop": "imageinfo", "iiprop": "url|extmetadata", "iiurlwidth": 1600})
    i = next(iter(r["query"]["pages"].values()))["imageinfo"][0]; m = i["extmetadata"]
    get(i.get("thumburl") or i["url"], OUT / name)
    print(name, "|", title, "|", m.get("LicenseShortName", {}).get("value"))
for title, name in [("File:Zodiac-July1969.jpg", "letter_july.jpg"), ("File:Zodiac-Schoolbus.jpg", "letter_bus.jpg")]:
    try: commons_file(title, name)
    except Exception as e: print(name, e)
for q in ["Lake Berryessa", "Presidio of San Francisco street", "San Francisco Chronicle building", "Vallejo California", "Napa California Main Street", "Mount Diablo", "Benicia California waterfront"]:
    time.sleep(6)
    try:
        r = api({"action": "query", "format": "json", "generator": "search", "gsrsearch": q, "gsrnamespace": 6, "gsrlimit": 20, "prop": "imageinfo", "iiprop": "size|extmetadata|mime"})
        c = [(p["title"], p["imageinfo"][0]) for p in sorted(r["query"]["pages"].values(), key=lambda p: p["index"])]
        c = [(t, i) for t, i in c if i["mime"] == "image/jpeg" and i["width"] > 1600 and i["width"] > i["height"] * 1.3]
        print("##", q, [(t, i["extmetadata"].get("LicenseShortName", {}).get("value")) for t, i in c[:5]])
    except Exception as e: print(q, e)
