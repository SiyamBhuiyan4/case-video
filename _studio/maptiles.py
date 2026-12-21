"""maptiles.py : builds satellite map layers (USGS National Map, public domain) for every place used in the videos."""
import io, json, math, sys, urllib.request, urllib.error, ssl, time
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

PLACES.update({   # cases 008 to 011
    'desplaines': (42.0334, -87.8834), 'waterloo': (42.4928, -92.3426), 'norwood': (41.9867, -87.8061), 'grundy': (41.4372, -88.2208), 'statevillemap': (41.5128, -88.1007),
    'yonkers': (40.9375, -73.9005), 'pelhambay': (40.8467, -73.8318), 'flushing': (40.7686, -73.8152), 'foresthills': (40.7195, -73.8448),
    'bayside': (40.763, -73.7695), 'bathbeach': (40.5988, -74.005), 'coopcity': (40.874, -73.829), 'hutch': (40.859, -73.83),
    'pueblo': (38.2544, -104.6091), 'santacruz': (36.9741, -122.0308), 'aptos': (36.9772, -121.8994), 'berkeley': (37.8715, -122.273),
    'northfork': (37.2274, -119.5112), 'vacaville': (38.3566, -121.9877), 'atascadero': (35.4894, -120.6707), 'burbank': (34.1808, -118.309),
    'troymi': (42.6064, -83.1498), 'daytona': (29.2108, -81.0228), 'orangesprings': (29.4961, -81.9345), 'ocala': (29.1872, -82.1401),
    'portorange': (29.1383, -81.007), 'deland': (29.0283, -81.3031),
})

PLACES.update({   # case 012
    'lufkin': (31.3382, -94.7291), 'colville': (48.5466, -117.9047), 'maupin': (45.1737, -121.0814), 'neahbay': (48.3688, -124.6258),
    'anchorage': (61.2181, -149.9003), 'tudor': (61.1905, -149.84), 'tupperlake': (44.2245, -74.464), 'essex': (44.4906, -73.1112),
    'eagleriver': (61.3213, -149.5683), 'hackensack': (40.8859, -74.0435),
})

PLACES.update({   # case 013
    'cambridge': (42.3736, -71.119), 'annarbor': (42.2808, -83.743), 'lincolnmt': (46.9552, -112.6798), 'florence': (38.3869, -105.1119),
})

PLACES.update({   # case 014
    'myersville': (39.504, -77.5625), 'aspenhill': (39.0868, -77.0733), 'washingtondc': (38.9072, -77.0369), 'bowie': (39.0068, -76.7791),
    'manassas': (38.7509, -77.4753), 'fredericksburg': (38.3032, -77.4605), 'ashland': (37.7593, -77.4797), 'montgomeryal': (32.3668, -86.3),
})

PLACES.update({   # case 015
    'portlandor': (45.5898, -122.5951), 'reno': (39.4991, -119.7681), 'merwin': (45.9549, -122.5570), 'washougal': (45.5829, -122.3535),
    'vancouverwa': (45.6387, -122.6615),
})

PLACES.update({   # case 016
    'elkgrove': (42.0039, -87.9703), 'arlingtonheights': (42.0884, -87.9806), 'winfield': (41.8639, -88.1451), 'elmhurst': (41.8995, -87.9403),
    'oldtownchi': (41.9113, -87.6342), 'boise': (43.6150, -116.2023), 'newbrunswick': (40.4862, -74.4518),
})

PLACES.update({   # case 017
    'biltmore': (34.0505, -118.2530), 'leimert': (34.0164, -118.3330), 'hollywood': (34.1016, -118.3267), 'medford': (42.4184, -71.1062),
    'vallejo': (38.1041, -122.2566), 'sandiegoca': (32.7157, -117.1611), 'oaklandmtn': (37.8300, -122.2500), 'santabarbara': (34.4208, -119.6982),
})

PLACES.update({   # case 018
    'oakbeach': (40.6389, -73.3167), 'gilgo': (40.6277, -73.4260), 'massapequapark': (40.6807, -73.4557), 'manorville': (40.8473, -72.7898),
    'midtownny': (40.7549, -73.9840), 'dannemora': (44.7228, -73.7233), 'riverhead': (40.9170, -72.6620),
})

PLACES.update({   # case 019
    'dtesvan': (49.2808, -123.0996), 'portcoquitlam': (49.2628, -122.7811), 'newwestminster': (49.2057, -122.9110), 'portcartier': (50.0300, -66.8700),
    'victoriabc': (48.4284, -123.3656),
})

PLACES.update({   # case 020
    'bellevilleon': (44.1628, -77.3832), 'tweedon': (44.4797, -77.3150), 'trentonon': (44.1186, -77.5290), 'brightonon': (44.0386, -77.7400),
    'ottawaon': (45.4215, -75.6972), 'whitehorse': (60.7212, -135.0568),
})

def tile(z, x, y):
    p = CACHE / f"{z}_{x}_{y}.jpg"
    if not p.exists():
        for attempt in range(5):
            try:
                data = urllib.request.urlopen(urllib.request.Request(URL.format(z=z, x=x, y=y), headers={"User-Agent": "documentary-map/1.0"}), timeout=60, context=CTX).read()
                Image.open(io.BytesIO(data)).load(); p.write_bytes(data); break
            except urllib.error.HTTPError as e:
                if e.code == 404:                       # no imagery for this tile: use a blank one (clean_maps.py makes it see-through)
                    Image.new("RGB", (256, 256), (0, 0, 0)).save(p, quality=90); break
                if attempt == 4: raise
                time.sleep(3 * (attempt + 1))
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
