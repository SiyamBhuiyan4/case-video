"""California base map (USGS, public domain) with the pixel position of each town."""
import json, math, urllib.parse, urllib.request
from pathlib import Path
from commons import CTX, UA
OUT = Path(__file__).resolve().parent.parent / "002_USA_Joseph_James_DeAngelo/video/extra"
def merc(lon, lat): return (lon * 20037508.34 / 180, math.log(math.tan((90 + lat) * math.pi / 360)) * 6378137)
y0, y1 = merc(0, 32.7)[1], merc(0, 39.8)[1]; cx = merc(-120.0, 0)[0]; h = y1 - y0; w = h * 16 / 9
box = [cx - w / 2, y0, cx + w / 2, y1]
if not (OUT / "map_ca.jpg").exists():
    u = "https://basemap.nationalmap.gov/arcgis/rest/services/USGSTopo/MapServer/export?" + urllib.parse.urlencode(
        {"bbox": ",".join(map(str, box)), "bboxSR": 3857, "imageSR": 3857, "size": "4096,2304", "format": "jpg", "f": "image"})
    (OUT / "map_ca.jpg").write_bytes(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=180, context=CTX).read())
places = {"visalia": (-119.2921, 36.3302), "exeter": (-119.1421, 36.2961), "rancho": (-121.3027, 38.5891), "sacramento": (-121.4944, 38.5816),
          "auburn": (-121.0769, 38.8966), "goleta": (-119.8276, 34.4358), "ventura": (-119.2290, 34.2746), "irvine": (-117.8265, 33.6846), "danapoint": (-117.6981, 33.4672), "socal": (-118.45, 33.95)}
(OUT / "map_ca.json").write_text(json.dumps({k: [(merc(*v)[0] - box[0]) / w * 4096, (box[3] - merc(*v)[1]) / h * 2304] for k, v in places.items()}))
print("map ok", (OUT / "map_ca.jpg").stat().st_size)
