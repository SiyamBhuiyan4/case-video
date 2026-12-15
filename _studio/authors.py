"""authors.py "File:Name" ...  -> author and licence of Wikimedia Commons files"""
import re, sys, time
from commons import api
for i in range(0, 1):
    r = api({"action": "query", "format": "json", "titles": "|".join(sys.argv[1:]), "prop": "imageinfo", "iiprop": "extmetadata"})
    for p in r["query"]["pages"].values():
        m = p.get("imageinfo", [{}])[0].get("extmetadata", {})
        print(p["title"], "|", re.sub(r"<[^>]+>", "", m.get("Artist", {}).get("value", "?")).strip()[:80], "|", m.get("LicenseShortName", {}).get("value"))
