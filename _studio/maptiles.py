"""maptiles.py : builds satellite map layers (USGS National Map, public domain) for every place used in the videos."""
import io, json, math, sys, urllib.request, ssl, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image

OUT = Path(__file__).resolve().parent / "maps"; CACHE = OUT / "tiles"; CACHE.mkdir(parents=True, exist_ok=True)
URL = "https://basemap.nationalmap.gov/arcgis/rest/services/USGSImageryOnly/MapServer/tile/{z}/{y}/{x}"
CTX = ssl.create_default_context(cafile="/etc/ssl/cert.pem")
PLACES = {
    "sacramento": (38.5816, -121.4944), "visalia": (36.3302, -119.2921), "exeter": (36.2961, -119.1420), "auburn": (38.8966, -121.0769),
    "goleta": (34.4358, -119.8276), "ventura": (34.2805, -119.2945), "danapoint": (33.4669, -117.6981), "irvine": (33.6846, -117.8265),
    "citrusheights": (38.7071, -121.2811), "wichita": (37.6872, -97.3301), "parkcity": (37.7995, -97.3186),
    "seattle": (47.6062, -122.3321), "sammamish": (47.5573, -122.0640), "saltlake": (40.7608, -111.8910), "aspen": (39.1911, -106.8175),
    "tallahassee": (30.4383, -84.2807), "lakecity": (30.1897, -82.6393), "starke": (30.0589, -82.1740),
    "kent": (47.3809, -122.2348), "seatac": (47.4436, -122.3016), "renton": (47.4829, -122.2171), "wallawalla": (46.0646, -118.3430), "bath": (42.3370, -77.3178), "burlington": (44.4759, -73.2121), "tacoma": (47.2529, -122.4443), "rancho": (38.5891, -121.3027), "socal": (33.90, -118.30),
    "elpaso": (31.7619, -106.4850), "rosemead": (34.0806, -118.0728), "montereypark": (34.0625, -118.1228), "whittier": (33.9792, -118.0328),
    "glendale": (34.1425, -118.2551), "missionviejo": (33.6000, -117.6720), "sanfrancisco": (37.7749, -122.4194), "tenderloin": (37.7847, -122.4141),
    "koreatown": (34.0618, -118.3004), "boyleheights": (34.0329, -118.2053), "tucson": (32.2226, -110.9747), "sanquentin": (37.9386, -122.4880),
    "goldengate": (37.8199, -122.4783), "losangeles": (34.0522, -118.2437),
}

PLACES.update({'milwaukee': (43.0389, -87.9065), 'bath': (41.177, -81.636), 'westallis': (43.0167, -88.007), 'chicago': (41.8781, -87.6298), 'portage': (43.5391, -89.4626)})   # case 007

def tile(z, x, y):
    p = CACHE / f"{z}_{x}_{y}.jpg"
    if not p.exists():
        for attempt in range(5):
            try:
                data = urllib.request.urlopen(urllib.request.Request(URL.format(z=z, x=x, y=y), headers={"User-Agent": "documentary-map/1.0"}), timeout=60, context=CTX).read()
                Image.open(io.BytesIO(data)).load(); p.write_bytes(data); break
            except Exception:
                if attempt == 4: raise
                time.sleep(3 * (attempt + 1))
    return Image.open(p).convert("RGB")

def layer(name, z, x0, y0, nx, ny, pool):
    f = OUT / f"{name}.jpg"
    if not f.exists():
        im = Image.new("RGB", (nx * 256, ny * 256))
        coords = [(i, j) for i in range(nx) for j in range(ny)]
        for (i, j), t in zip(coords, pool.map(lambda c: tile(z, x0 + c[0], y0 + c[1]), coords)):
            im.paste(t, (i * 256, j * 256))
        im.save(f, quality=90)
    return {"file": f.name, "z": z, "x0": x0, "y0": y0, "w": nx * 256, "h": ny * 256}

def build(keys):
    index = OUT / "index.json"; res = json.loads(index.read_text()) if index.exists() else {"places": {}}
    with ThreadPoolExecutor(6) as pool:
        res["base"] = layer("base", 5, 1, 8, 12, 8, pool)
        for k in keys:
            lat, lon = PLACES[k]; levels = []
            for z in (7, 9, 11):
                wx = (lon + 180) / 360 * 2 ** z; wy = (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * 2 ** z
                levels.append(layer(f"{k}_{z}", z, int(wx - 4 + 0.5), int(wy - 3 + 0.5), 8, 6, pool))
            res["places"][k] = {"lat": lat, "lon": lon, "levels": levels}
            index.write_text(json.dumps(res)); print(k, flush=True)

if __name__ == "__main__": build(sys.argv[1:] or PLACES)
