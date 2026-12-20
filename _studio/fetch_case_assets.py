#!/usr/bin/env python3
"""fetch_case_assets.py <case_folder_name> [--skip-commons] [--skip-extra] [--skip-captures] [--skip-audio]

Reusable, rate-limited, license-verified asset fetcher for Midnight Signal case folders.
Reads <case>/research/ASSET_FETCH_PLAN.json and downloads:
  1. Landscape 1200px+ PD/CC documentary photos -> <case>/video/extra/ + credits.txt
  2. Case-specific Wikimedia Commons PD/CC photos -> <case>/research/commons_all/ + credits.txt
  3. Verified US Federal PD / CC0 / CC-BY audio/video -> <case>/video/sfx/ or video/clips/
  4. Verified Chrome news/court screenshots -> <case>/video/sources/*.png + *.json (via capture.py)
"""
import argparse, json, os, re, ssl, subprocess, sys, time, urllib.parse, urllib.request
from pathlib import Path

STUDIO = Path(__file__).resolve().parent
ROOT = STUDIO.parent
CTX = ssl.create_default_context(cafile="/etc/ssl/cert.pem")
UA = "MidnightSignalDocumentaryResearch/1.0 (https://commons.wikimedia.org; documentary research)"
HDR = {"User-Agent": UA}

BAD_TITLE_WORDS = ("map", "seal", "logo", "coat of arms", "flag of", "icon", "diagram", "locator", "blank", "shield", "emblem", "locator_map", "in_florida", "in_united_states")

def ok_license(lic: str) -> bool:
    s = (lic or "").strip()
    if not s:
        return False
    low = s.lower()
    if "fair use" in low or "non-free" in low or "copyrighted" in low or "-nc" in low or "-nd" in low:
        return False
    return low in ("public domain", "pd", "cc0", "cc0 1.0") or low.startswith("pd-") or low.startswith("cc by") or low.startswith("cc-by")

def safe_slug(name: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "_", name).strip("_")[:100]

def api_get(params: dict, retries: int = 4):
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params)
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers=HDR)
            with urllib.request.urlopen(req, timeout=30, context=CTX) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code in (429, 503, 502):
                wait = 8 * (attempt + 1)
                print(f"  [rate-limit {e.code}] sleeping {wait}s...", flush=True)
                time.sleep(wait)
                continue
            raise
        except Exception:
            if attempt + 1 == retries:
                raise
            time.sleep(4 * (attempt + 1))
    return {}

def download_bytes(url: str, retries: int = 3) -> bytes:
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers=HDR)
            with urllib.request.urlopen(req, timeout=90, context=CTX) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code in (429, 503, 502):
                wait = 8 * (attempt + 1)
                print(f"  [img rate-limit {e.code}] sleeping {wait}s...", flush=True)
                time.sleep(wait)
                continue
            raise
        except Exception:
            if attempt + 1 == retries:
                raise
            time.sleep(4)
    raise RuntimeError("Download failed")

def save_commons_page(page: dict, out_dir: Path, cred_file: Path, prefix: str = None) -> bool:
    info = (page.get("imageinfo") or [{}])[0]
    meta = info.get("extmetadata", {})
    lic = meta.get("LicenseShortName", {}).get("value", "")
    mime = info.get("mime", "")
    if not ok_license(lic) or mime not in ("image/jpeg", "image/png"):
        return False
    ext = ".png" if "png" in mime else ".jpg"
    fname = f"{prefix}{ext}" if prefix else safe_slug(page["title"].replace("File:", ""))
    if not fname.lower().endswith((".jpg", ".jpeg", ".png")):
        fname += ext
    dst = out_dir / fname
    if dst.exists() and dst.stat().st_size > 1024:
        return True
    img_url = info.get("thumburl") or info.get("url")
    if not img_url:
        return False
    data = download_bytes(img_url)
    if len(data) < 1024:
        return False
    dst.write_bytes(data)
    artist = re.sub(r"<[^>]+>", "", meta.get("Artist", {}).get("value", "unknown"))
    artist = " ".join(artist.split())[:100]
    line = f'{fname} | {page["title"]} | {artist} | {lic} | {info.get("descriptionurl", "")}\n'
    existing = cred_file.read_text() if cred_file.exists() else ""
    if fname + " |" not in existing:
        with cred_file.open("a") as f:
            f.write(line)
    return True

def fetch_extra(case_dir: Path, plan: dict):
    print("\n=== [1/4] Fetching landscape documentary photos -> video/extra/ ===", flush=True)
    out_dir = case_dir / "video" / "extra"
    out_dir.mkdir(parents=True, exist_ok=True)
    cred = out_dir / "credits.txt"

    raw_q = plan.get("extra_landscape_queries", {})
    items = []
    if isinstance(raw_q, dict):
        items = list(raw_q.items())
    elif isinstance(raw_q, list):
        for entry in raw_q:
            if isinstance(entry, dict):
                k = entry.get("key") or entry.get("name")
                q = entry.get("query")
                if k and q:
                    items.append((k, q))

    ok_count = 0
    for key, query in items:
        if (out_dir / f"{key}.jpg").exists() and (out_dir / f"{key}.jpg").stat().st_size > 1024:
            print(f"  [extra EXISTS] {key}.jpg", flush=True)
            ok_count += 1
            continue
        time.sleep(2.5)
        try:
            r = api_get({
                "action": "query", "format": "json", "generator": "search",
                "gsrsearch": query, "gsrnamespace": 6, "gsrlimit": 25,
                "prop": "imageinfo", "iiprop": "url|size|extmetadata|mime", "iiurlwidth": 1920
            })
            pages = sorted(r.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 999))
            found = False
            for min_w, min_ratio in ((1200, 1.2), (800, 1.1)):
                for p in pages:
                    title_low = p.get("title", "").lower()
                    if any(w in title_low for w in BAD_TITLE_WORDS):
                        continue
                    i = (p.get("imageinfo") or [{}])[0]
                    lic = i.get("extmetadata", {}).get("LicenseShortName", {}).get("value", "")
                    if i.get("mime") == "image/jpeg" and i.get("width", 0) >= min_w and i.get("width", 0) > i.get("height", 1) * min_ratio and ok_license(lic):
                        if save_commons_page(p, out_dir, cred, prefix=key):
                            print(f"  [extra OK] {key}.jpg <- {p['title']} ({lic})", flush=True)
                            ok_count += 1
                            found = True
                            break
                if found:
                    break
            if not found:
                print(f"  [extra MISS] {key} (query={query!r})", flush=True)
        except Exception as e:
            print(f"  [extra ERR] {key}: {e}", flush=True)
    print(f"  -> video/extra/ ready: {ok_count}/{len(items)}", flush=True)

def fetch_commons_all(case_dir: Path, plan: dict):
    print("\n=== [2/4] Fetching Wikimedia Commons case photos -> research/commons_all/ ===", flush=True)
    out_dir = case_dir / "research" / "commons_all"
    out_dir.mkdir(parents=True, exist_ok=True)
    cred = out_dir / "credits.txt"
    seen = set()
    saved = 0

    # 2a. Exact files (batched in groups of 15)
    exact = [f if f.startswith("File:") else "File:" + f for f in plan.get("commons_exact_files", []) if not f.lower().endswith(".svg")]
    for idx in range(0, len(exact), 15):
        batch = exact[idx:idx+15]
        time.sleep(2.0)
        try:
            r = api_get({
                "action": "query", "format": "json", "titles": "|".join(batch), "redirects": 1,
                "prop": "imageinfo", "iiprop": "url|size|extmetadata|mime", "iiurlwidth": 1920
            })
            for p in r.get("query", {}).get("pages", {}).values():
                if "missing" in p or p.get("title") in seen:
                    continue
                seen.add(p["title"])
                if save_commons_page(p, out_dir, cred):
                    saved += 1
                    print(f"  [exact OK] {p['title']}", flush=True)
        except Exception as e:
            print(f"  [exact ERR] {e}", flush=True)

    # 2b. Categories (primary category gets up to 25 files; secondary categories get up to 5)
    cats = plan.get("commons_categories", [])
    for ci, cat in enumerate(cats):
        limit = 25 if ci == 0 else 5
        time.sleep(2.5)
        try:
            r = api_get({
                "action": "query", "format": "json", "generator": "categorymembers",
                "gcmtitle": cat, "gcmtype": "file", "gcmlimit": limit,
                "prop": "imageinfo", "iiprop": "url|size|extmetadata|mime", "iiurlwidth": 1920
            })
            cat_saved = 0
            for p in r.get("query", {}).get("pages", {}).values():
                if p.get("title") in seen:
                    continue
                seen.add(p["title"])
                if save_commons_page(p, out_dir, cred):
                    saved += 1
                    cat_saved += 1
                    print(f"  [cat OK] {cat} -> {p['title']}", flush=True)
                    if cat_saved >= limit:
                        break
        except Exception as e:
            print(f"  [cat ERR] {cat}: {e}", flush=True)

    # 2c. Targeted searches (top 3 valid PD/CC raster photos per query)
    for q in plan.get("commons_searches", []):
        time.sleep(2.5)
        try:
            r = api_get({
                "action": "query", "format": "json", "generator": "search",
                "gsrsearch": q + " filetype:bitmap", "gsrnamespace": 6, "gsrlimit": 10,
                "prop": "imageinfo", "iiprop": "url|size|extmetadata|mime", "iiurlwidth": 1920
            })
            q_saved = 0
            for p in sorted(r.get("query", {}).get("pages", {}).values(), key=lambda x: x.get("index", 999)):
                if p.get("title") in seen:
                    continue
                title_low = p.get("title", "").lower()
                if any(w in title_low for w in ("flag_of", "flag of", "seal_of", "seal of", "coat_of_arms")):
                    continue
                seen.add(p["title"])
                if save_commons_page(p, out_dir, cred):
                    saved += 1
                    q_saved += 1
                    print(f"  [search OK] {q!r} -> {p['title']}", flush=True)
                    if q_saved >= 3:
                        break
        except Exception as e:
            print(f"  [search ERR] {q}: {e}", flush=True)

    total_imgs = len([f for f in out_dir.iterdir() if f.suffix.lower() in (".jpg", ".jpeg", ".png")])
    print(f"  -> research/commons_all/ total images: {total_imgs}", flush=True)

def fetch_pd_audio(case_dir: Path, plan: dict):
    items = plan.get("pd_audio_video_downloads", [])
    if not items:
        print("\n=== [3/4] No PD audio/video downloads listed (skipping) ===", flush=True)
        return
    print(f"\n=== [3/4] Downloading {len(items)} verified PD/CC audio/video files ===", flush=True)
    for item in items + plan.get("pd_image_downloads_supplemental", []):
        url = item.get("url")
        rel = item.get("target_path") or item.get("target") or item.get("path") or item.get("rel_path")
        if not url or not rel:
            continue
        dst = case_dir / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        if dst.exists() and dst.stat().st_size > 10000:
            print(f"  [audio EXISTS] {rel}", flush=True)
            continue
        print(f"  [audio GET] {rel} <- {url}", flush=True)
        subprocess.run(["curl", "-L", "-f", "--max-time", "240", "-A", UA, "-o", str(dst), url], check=False)
        if dst.exists() and dst.stat().st_size > 10000:
            print(f"  [audio OK] {rel} ({dst.stat().st_size // 1024} KB)", flush=True)
        else:
            print(f"  [audio MISS] {rel}", flush=True)
            if dst.exists():
                dst.unlink()

def capture_sources(case_dir: Path, plan: dict):
    items = plan.get("source_captures", [])
    print(f"\n=== [4/4] Capturing {len(items)} verified source screenshots -> video/sources/ ===", flush=True)
    out_dir = case_dir / "video" / "sources"
    out_dir.mkdir(parents=True, exist_ok=True)
    cap = STUDIO / "capture.py"
    ok_count = 0
    for item in items:
        key = item.get("key") or item.get("prefix")
        url = item.get("url")
        phrases = item.get("phrases") or ([item["phrase"]] if item.get("phrase") else [])
        if not key or not url or not phrases:
            continue
        out_prefix = out_dir / key
        if out_prefix.with_suffix(".png").exists() and out_prefix.with_suffix(".json").exists():
            print(f"  [ss EXISTS] {key}.png", flush=True)
            ok_count += 1
            continue
        captured = False
        for phrase in phrases:
            try:
                res = subprocess.run(
                    [sys.executable, str(cap), url, phrase, str(out_prefix)],
                    capture_output=True, text=True, timeout=60
                )
                if res.returncode == 0 and out_prefix.with_suffix(".png").exists():
                    print(f"  [ss OK] {key}.png | phrase={phrase[:55]!r}", flush=True)
                    ok_count += 1
                    captured = True
                    break
            except subprocess.TimeoutExpired:
                print(f"  [ss TIMEOUT] {key} ({url})", flush=True)
                break
        if not captured:
            print(f"  [ss MISS] {key} ({url})", flush=True)
    print(f"  -> video/sources/ ready: {ok_count}/{len(items)}", flush=True)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("case_folder")
    ap.add_argument("--skip-extra", action="store_true")
    ap.add_argument("--skip-commons", action="store_true")
    ap.add_argument("--skip-audio", action="store_true")
    ap.add_argument("--skip-captures", action="store_true")
    args = ap.parse_args()

    case_dir = ROOT / args.case_folder
    plan_path = case_dir / "research" / "ASSET_FETCH_PLAN.json"
    if not plan_path.exists():
        sys.exit(f"ERROR: Missing {plan_path}")
    plan = json.loads(plan_path.read_text())

    if not args.skip_extra:
        fetch_extra(case_dir, plan)
    if not args.skip_commons:
        fetch_commons_all(case_dir, plan)
    if not args.skip_audio:
        fetch_pd_audio(case_dir, plan)
    if not args.skip_captures:
        capture_sources(case_dir, plan)

    print("\n=== DONE ===", flush=True)

if __name__ == "__main__":
    main()
