#!/usr/bin/env python3
"""commons.py "query" ...  -> lists freely licensed pictures on Wikimedia Commons"""
import json, ssl, sys, urllib.request, urllib.parse
CTX = ssl.create_default_context(cafile="/etc/ssl/cert.pem")
UA = {"User-Agent": "case-research/1.0 (documentary research)"}
def api(p):
    u = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(p)
    return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60, context=CTX))
if __name__ == "__main__":
    for q in sys.argv[1:]:
        r = api({"action": "query", "format": "json", "generator": "search", "gsrsearch": q + " filetype:bitmap", "gsrnamespace": 6,
                 "gsrlimit": 8, "prop": "imageinfo", "iiprop": "size|extmetadata"})
        print("##", q)
        for p in r.get("query", {}).get("pages", {}).values():
            i = p["imageinfo"][0]; m = i["extmetadata"]
            if i["width"] >= 800:
                print(f'  {p["title"]} | {i["width"]}x{i["height"]} | {m.get("LicenseShortName", {}).get("value")} | {m.get("DateTimeOriginal", {}).get("value", "")[:10]}')
