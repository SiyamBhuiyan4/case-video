#!/usr/bin/env python3
"""build2.py <case number> <voice|stills|render|join> [chapters]     for engine2.js (case 002 onward)."""
import importlib, json, shutil, subprocess, sys, tempfile, threading, time, wave
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import numpy as np

NUM, STEP = sys.argv[1], sys.argv[2]
story = importlib.import_module(f"story_{NUM}")
STUDIO = Path(__file__).resolve().parent; ROOT = STUDIO.parent
if STUDIO.parent.name.startswith(f"{NUM}_"): ROOT = CASE = STUDIO.parent; REL = "../video/"      # self-contained pack: _studio sits inside the case folder
else: CASE = next(p for p in ROOT.glob(f"{NUM}_*") if p.is_dir()); REL = f"../{CASE.name}/video/"
V = CASE / "video"; FULL = V / "full"; FULL.mkdir(parents=True, exist_ok=True)
SR, FPS, LEAD = 24000, 30, 0.5
import os, platform
def _find_chrome():
    if os.environ.get("CHROME"): return os.environ["CHROME"]
    for c in ("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", r"C:\Program Files\Google\Chrome\Application\chrome.exe",
              r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe", "/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser"):
        if Path(c).exists(): return c
    return shutil.which("chrome") or shutil.which("google-chrome") or shutil.which("chromium") or sys.exit("Chrome not found: set the CHROME env var")
CHROME = _find_chrome()
MAC_TOOLS = platform.system() == "Darwin" and (Path(__file__).resolve().parent / "bin" / "encode").exists() and not os.environ.get("FORCE_FFMPEG")
FFMPEG = os.environ.get("FFMPEG") or shutil.which("ffmpeg")

def encode(frames, fps, wav, out):
    if not MAC_TOOLS and not FFMPEG: sys.exit("ffmpeg not found: install it (sudo apt install -y ffmpeg) or set the FFMPEG env var")
    if MAC_TOOLS: return subprocess.run([str(STUDIO / "bin" / "encode"), str(frames), str(fps), str(wav), str(out)], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([FFMPEG, "-y", "-framerate", str(fps), "-i", str(Path(frames) / "frame_%05d.jpg"), "-i", str(wav), "-vf", "scale=in_range=pc:out_range=tv,format=yuv420p", "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-maxrate", "16M", "-bufsize", "32M", "-g", "60", "-profile:v", "high",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(out)], check=True, stdout=subprocess.DEVNULL)

def join_files(parts, out):
    if MAC_TOOLS:
        subprocess.run([str(STUDIO / "bin" / "join"), str(out), *parts], check=True)
        flat = Path(out).with_name(Path(out).stem + ".flat.mp4"); flat.unlink(missing_ok=True)
        subprocess.run([str(STUDIO / "bin" / "flatten"), str(out), str(flat)], check=True); flat.replace(out); return
    lst = Path(out).with_suffix(".txt"); lst.write_text("".join(f"file '{Path(x).resolve().as_posix()}'\n" for x in parts))
    subprocess.run([FFMPEG, "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", "-movflags", "+faststart", str(out)], check=True); lst.unlink()
N = len(story.CHAPTERS)

def images():
    have = lambda k: (V / story.IMAGES[k]).resolve().exists()
    res = {}
    for k in story.IMAGES:
        j = k
        while not have(j): j = story.FALLBACK[j]
        res[k] = story.IMAGES[j]
    return res

def episode(c):
    T = json.loads((FULL / f"ch{c}.times.json").read_text())
    lines = [0.0] + [round(s + LEAD, 2) for s in T["starts"][1:]]
    text = [l for _, ls in story.CHAPTERS[c - 1] for l in ls]
    scenes, i = [], 0
    for spec, ls in story.CHAPTERS[c - 1]:
        scenes.append({**spec, "from": i, "to": i + len(ls)}); i += len(ls)
    assert i == len(lines), f"chapter {c}: {i} lines in story, {len(lines)} timed (run voice again)"
    tail = 5.0 if c == N else 0.9
    title = next((s.get("title") for s, _ in story.CHAPTERS[c - 1] if s["k"] == "chapter" and isinstance(s.get("n"), int)), getattr(story, "TITLE", "The Golden State Killer"))
    return {"tag": title, "base": REL, "images": images(), "maps": story.MAPS, "keys": story.KEYS, "text": text, "seed": c,
            "lines": lines, "scenes": scenes, "t_end": round(T["end"] + LEAD + tail, 2), "tail": tail}

def voice(c):
    lines = [l for _, ls in story.CHAPTERS[c - 1] for l in ls]
    txt = FULL / f"ch{c}.txt"; new = "\n".join(lines) + "\n"
    calls, i = [], 0
    for spec, ls in story.CHAPTERS[c - 1]:
        if spec["k"] == "call": calls += range(i, i + len(ls))
        i += len(ls)
    cj = FULL / f"ch{c}.calls.json"; was = cj.read_text() if cj.exists() else "[]"
    if json.dumps(calls) != was:
        for e in ("wav", "times.json", "raw.wav"): (FULL / f"ch{c}.{e}").unlink(missing_ok=True)
        cj.write_text(json.dumps(calls)) if calls else cj.unlink(missing_ok=True)
    if txt.exists() and txt.read_text() != new:
        (FULL / f"ch{c}.wav").unlink(missing_ok=True); (FULL / f"ch{c}.times.json").unlink(missing_ok=True)
    txt.write_text(new)
    if (FULL / f"ch{c}.times.json").exists(): return print(f"ch{c}: voice already there")
    subprocess.run([sys.executable, str(STUDIO / "voice.py"), str(FULL), f"ch{c}"], check=True, stdout=subprocess.DEVNULL)
    T = json.loads((FULL / f"ch{c}.times.json").read_text()); s = T["starts"] + [T["end"]]
    odd = sum(not 0.2 < (s[i + 1] - s[i]) / max(3, len(l.split())) < 0.8 for i, l in enumerate(lines))
    print(f"ch{c}: {T['end']:.0f}s of voice, {odd} oddly timed lines of {len(lines)}", flush=True)
    time.sleep(25)

def draw(c, frames, only=None):
    ep = episode(c); (FULL / f"ch{c}.ep.json").write_text(json.dumps(ep))
    tmp = Path(tempfile.mkdtemp(prefix=f"chrome{c}_")); done, errors, sounds = threading.Event(), [], {}; seen = [time.time()]
    class H(SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
        def do_POST(self):
            body = self.rfile.read(int(self.headers.get("Content-Length", "0"))); seen[0] = time.time()
            if self.path.startswith("/frame/"): (frames / f"frame_{int(self.path[7:]):05d}.jpg").write_bytes(body)
            elif self.path == "/sounds": sounds.update(json.loads(body))
            else:
                if self.path == "/error": errors.append(body.decode(errors="replace"))
                done.set()
            self.send_response(200); self.end_headers()
    srv = ThreadingHTTPServer(("127.0.0.1", 0), partial(H, directory=str(ROOT)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{srv.server_address[1]}/_studio/{getattr(story, "PAGE", "render2.html")}?ep={REL}full/ch{c}.ep.json"
    if only: url += "&only=" + ",".join(f"{t:.2f}" for t in only)
    proc = subprocess.Popen([CHROME, "--headless=new", *(["--no-sandbox", "--disable-dev-shm-usage"] if platform.system() == "Linux" else []), "--no-first-run", f"--user-data-dir={tmp}", "--window-size=1920,1080", url],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        start = time.time()                                       # watchdog: a crashed Chrome page sends nothing, so stop after 5 quiet minutes
        while not done.wait(timeout=10):
            if time.time() - seen[0] > 300 or time.time() - start > 6 * 3600: break
        if not done.is_set() or errors: sys.exit(f"ch{c} render failed: {errors[:1] or 'Chrome stopped answering (out of memory?)'}")
    finally:
        proc.terminate()
        try: proc.wait(timeout=10)
        except subprocess.TimeoutExpired: proc.kill()
        srv.shutdown(); shutil.rmtree(tmp, ignore_errors=True)
    return ep, sounds

def stills(c, frac=0.86):
    ep = episode(c); L = ep["lines"]
    ends = [L[s["from"]] for s in ep["scenes"][1:]] + [ep["t_end"]]
    only = [L[s["from"]] + (e - L[s["from"]]) * frac for s, e in zip(ep["scenes"], ends)]
    d = FULL / "stills" / f"ch{c}"; shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True)
    draw(c, d, only); print(f"ch{c}: {len(only)} stills", flush=True)

# ---- sound. A recording in sfx/<kind>.wav is used when present; otherwise the effect is synthesised here.
LONGEST = {"shot": 2.2, "ring": 3.2, "steps": 2.6, "glass": 1.6, "siren": 4.0, "dog": 1.8, "gavel": 1.2, "cell": 2.0, "door": 1.8,
           "skid": 2.5, "engine": 3.5, "clock": 3.0, "shutter": 0.6}
LEVEL = {"shot": 30000, "ring": 9000, "steps": 6000, "glass": 12000, "siren": 4500, "dog": 8000, "gavel": 13000, "cell": 12000, "door": 6000,
         "skid": 14000, "engine": 7000, "clock": 4500, "shutter": 7000, "crickets": 1300, "rain": 1500}

def sample(kind):
    p = V / "sfx" / f"{kind}.wav"                                         # a real recording for this case wins over the shared one
    if not p.exists(): p = STUDIO / "sfx" / f"{kind}.wav"
    if not p.exists(): return None
    with wave.open(str(p)) as w:
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float)
    if len(x) < SR // 10 or np.abs(x).max() < 200: return None
    loud = np.flatnonzero(np.abs(x) > np.abs(x).max() * 0.12)
    x = x[max(0, loud[0] - 200):]
    if kind in LONGEST:
        x = x[:int(LONGEST[kind] * SR)].copy(); n = min(len(x), SR // 4); x[-n:] *= np.linspace(1, 0, n)
    return x / np.abs(x).max()

def synth(kind, dur, rng):
    U = lambda d: np.arange(int(d * SR)) / SR
    tone = lambda u, f: np.sin(2 * np.pi * f * u)
    noise = lambda u, k: np.convolve(rng.standard_normal(len(u)), np.ones(k) / k, "same")
    def put(total, at, s):
        i = int(at * SR); j = min(len(total), i + len(s)); total[i:j] += s[:j - i]
    if kind == "shot":
        u = U(2.0); x = noise(u, 2) * np.exp(-38 * u) * 3 + noise(u, 14) * np.exp(-6 * u) * 2.2 + np.sin(2 * np.pi * (95 * u - 30 * u * u)) * np.exp(-7 * u)
        y = x.copy()
        for d, g in ((0.11, 0.42), (0.27, 0.24), (0.52, 0.12)): put(y, d, x[:int(1.2 * SR)] * g)
        return y
    if kind == "ring":
        x = np.zeros(int(3.0 * SR)); u = U(0.9)
        for at in (0.0, 1.5): put(x, at, (tone(u, 440) + tone(u, 480) + 0.5 * tone(u, 1330)) * (0.6 + 0.4 * np.sign(tone(u, 22))) * np.minimum(1, (0.9 - u) / 0.05))
        return x
    if kind == "steps":
        x = np.zeros(int(2.4 * SR)); u = U(0.14)
        for k in range(5): put(x, k * 0.45, (noise(u, 5) * 2 + tone(u, 90)) * np.exp(-34 * u) * (1.0 if k % 2 else 0.75))
        return x
    if kind == "glass":
        x = np.zeros(int(1.4 * SR)); u = U(0.5); put(x, 0, noise(U(0.25), 1) * np.exp(-14 * U(0.25)))
        for k in range(26): put(x, rng.random() * 0.55, tone(u, 1800 + rng.random() * 5200) * np.exp(-(18 + rng.random() * 30) * u) * 0.5)
        return x
    if kind == "dog":
        x = np.zeros(int(1.3 * SR)); u = U(0.22)
        for at in (0.0, 0.42): put(x, at, (np.sign(np.sin(2 * np.pi * (420 * u - 520 * u * u))) * 0.5 + noise(u, 6) * 1.5) * np.sin(np.pi * u / 0.22) ** 2)
        return x
    if kind == "gavel":
        x = np.zeros(int(1.1 * SR)); u = U(0.3)
        for at in (0.0, 0.42): put(x, at, (tone(u, 190) + 0.6 * tone(u, 430) + noise(u, 3)) * np.exp(-22 * u))
        return x
    if kind == "cell":
        u = U(1.8); return (tone(u, 112) + 0.7 * tone(u, 291) + 0.5 * tone(u, 433)) * np.exp(-3.5 * u) + noise(u, 4) * np.exp(-30 * u) * 2
    if kind == "clock":
        x = np.zeros(int(3.0 * SR)); u = U(0.03)
        for k in range(6): put(x, k * 0.5, (noise(u, 1) + tone(u, 2500 if k % 2 else 1900)) * np.exp(-180 * u))
        return x
    if kind == "engine":
        u = U(3.2); f = 70 + 25 * np.tanh(u - 1.6)
        ph = 2 * np.pi * np.cumsum(f) / SR; return (np.sin(ph) + 0.5 * np.sin(2 * ph) + noise(u, 30) * 2) * np.exp(-((u - 1.6) / 0.9) ** 2)
    if kind == "siren":
        u = U(3.8); ph = 2 * np.pi * np.cumsum(700 + 280 * np.sin(2 * np.pi * 0.55 * u)) / SR; return np.sin(ph) * np.sin(np.pi * u / 3.8)
    if kind == "crickets":
        u = U(dur); gate = (np.sin(2 * np.pi * 2.3 * u) > 0.35) * (np.sin(2 * np.pi * 31 * u) > 0)
        return tone(u, 4300) * gate * np.minimum(1, u / 0.8) * np.minimum(1, (dur - u) / 0.8)
    if kind == "rain":
        u = U(dur); return (noise(u, 2) - noise(u, 40)) * 0.5 * np.minimum(1, u / 0.8) * np.minimum(1, (dur - u) / 0.8)
    if kind == "heart":
        x = np.zeros(int(0.6 * SR)); u = U(0.25)
        for at, g in ((0, 1.0), (0.26, 0.7)): put(x, at, tone(u, 52) * np.exp(-16 * u) * g)
        return x
    if kind == "ping": u = U(1.4); return (tone(u, 1318) + 0.35 * tone(u, 1976)) * np.exp(-3.6 * u) * np.minimum(1, u / 0.005)
    if kind == "static": u = U(1.3); return noise(u, 1) * (1 - u / 1.3) ** 2 * (0.6 + 0.4 * np.sign(tone(u, 31)))
    u = U(0.6)
    if kind == "hit": return (0.85 * tone(u, 58) + 0.15 * noise(u, 4) * 3) * np.exp(-8 * u)
    if kind == "whoosh": u = U(0.5); return noise(u, 24) * np.sin(np.pi * u / 0.5) ** 2 * 4
    if kind == "riser": u = U(1.0); return (noise(u, 8) * 2 + 0.4 * np.sin(2 * np.pi * (120 * u + 180 * u * u))) * u ** 2
    if kind == "paper": u = U(0.28); return noise(u, 3) * np.exp(-12 * u) * (0.6 + 0.4 * np.sign(tone(u, 47))) * 2
    if kind == "shutter":
        x = np.zeros(int(0.2 * SR)); u = U(0.05)
        for off in (0, 0.09): put(x, off, noise(u, 2) * np.exp(-90 * u) * 2)
        return x
    if kind == "marker": u = U(1.4); return noise(u, 3) * np.sin(np.pi * u / 1.4) * (0.5 + 0.5 * np.abs(tone(u, 9)))
    if kind == "pin": u = U(0.18); return tone(u, 880) * np.exp(-28 * u) + noise(u, 3) * np.exp(-60 * u)
    if kind == "pickup": u = U(0.5); return noise(u, 2) * np.exp(-90 * u) * 2.5 + 0.25 * tone(u, 350) * (u > 0.08) * np.exp(-5 * u)
    if kind == "hangup":
        x = np.zeros(int(1.6 * SR)); u = U(0.25); put(x, 0, noise(U(0.08), 2) * np.exp(-80 * U(0.08)) * 2.5)
        for at in (0.35, 0.95): put(x, at, (tone(u, 480) + tone(u, 620)) * 0.35)
        return x
    if kind == "click": u = U(0.06); return noise(u, 2) * np.exp(-110 * u) * 2
    if kind == "glitch": u = U(0.4); return np.sign(tone(u, 70 + 900 * (np.floor(u * 25) % 4) / 4)) * (np.sin(2 * np.pi * 25 * u) > 0) * np.exp(-4 * u)
    if kind == "splash": u = U(0.9); return noise(u, 7) * np.exp(-7 * u) * 3 + tone(u, 45) * np.exp(-6 * u)
    return np.zeros(1)

GAIN = {"hit": 7500, "whoosh": 4200, "riser": 2600, "paper": 2000, "marker": 900, "pin": 2400, "click": 6000, "glitch": 2800, "splash": 11000, "heart": 5200, "ping": 6500, "static": 3600}

def mix(c, ep, sounds, path):
    with wave.open(str(FULL / f"ch{c}.wav")) as w:
        assert w.getframerate() == SR
        voice = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float)
    total = int(ep["t_end"] * SR); bed = np.zeros(total, np.float32); fx = np.zeros(total, np.float32); rng = np.random.default_rng(c)
    def add(buf, at, s, g):
        i = int(at * SR)
        if 0 <= i < total: j = min(total, i + len(s)); buf[i:j] += (s[:j - i] * g).astype(np.float32)
    U = lambda d: np.arange(int(d * SR)) / SR
    tone = lambda u, f: np.sin(2 * np.pi * f * u)
    for n, start in enumerate(np.arange(0, ep["t_end"], 12.0)):          # music: a slow low chord
        root = [55.0, 49.0, 43.65, 51.91][(n + c) % 4]; u = U(14); env = np.minimum(1, u / 3) * np.minimum(1, (14 - u) / 3)
        add(bed, start, env * (tone(u, root) + 0.7 * tone(u, root * 1.004) + 0.4 * tone(u, root * 1.5) + 0.18 * tone(u, root * 2.4)), 290)
    u = U(0.4); pulse = tone(u, 48) * np.exp(-11 * u)
    for at in np.arange(1.0, ep["t_end"] - 1, 2.4): add(bed, at, pulse, 650)
    ends = [ep["lines"][s["from"]] for s in ep["scenes"][1:]] + [ep["t_end"]]
    for s, e in zip(ep["scenes"], ends):                                  # tension under the night scenes
        a = ep["lines"][s["from"]]; d = e - a
        if s["k"] in ("night", "dishes", "scene") and d > 1:
            amb = sample("night")                                         # real night air under the scene, when there is a recording
            if amb is not None:
                x = np.tile(amb, int(d * SR) // len(amb) + 1)[:int(d * SR)].copy(); n = min(len(x) // 2, int(0.8 * SR)); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n)
                add(bed, a, x, LEVEL.get("night", 1600))
            u = U(d); rise = np.minimum(1, u / d * 1.3) * np.minimum(1, (d - u) / 0.6)
            add(bed, a, rise * (tone(u, 311.1) + 0.8 * tone(u, 329.6)) * (0.6 + 0.4 * tone(u, 5.5)), 170)
            t = 0.2
            while t < d - 0.6:
                add(fx, a + t, synth("heart", 0, rng), 4000); t += max(0.55, 1.05 - 0.5 * t / d)
    cache = {}
    def clip(kind):
        if kind not in cache: cache[kind] = sample(kind)
        return cache[kind]
    for kind, at in sounds["sfx"]:
        if kind.startswith("type:"):
            tw = clip("typewriter")
            if tw is not None and "keys" not in cache:                    # single key strikes cut out of the real typewriter recording
                hop = SR // 100; e = np.array([np.abs(tw[i:i + hop]).max() for i in range(0, len(tw) - hop, hop)])
                on = [i * hop for i in range(1, len(e)) if e[i] > 0.35 and e[i - 1] < e[i] * 0.5]
                cache["keys"] = [tw[max(0, o - 60):o + int(0.07 * SR)] for o in on if o + int(0.07 * SR) < len(tw)][:60]
            strikes = cache.get("keys") if tw is not None else None
            u = U(0.02)
            for j, k in enumerate(range(0, int(kind[5:]) * 26 // 10, 3)):
                if strikes: add(fx, at + k / 30, strikes[int(rng.integers(len(strikes)))], 2600)
                else: add(fx, at + k / 30, np.convolve(rng.standard_normal(len(u)), np.ones(3) / 3, "same") * np.exp(-300 * u), 1100)
            continue
        name, _, dur = kind.partition(":")
        if name in ("crickets", "rain"):
            d = float(dur); x = clip(name)
            if x is not None:
                x = np.tile(x, int(d * SR) // len(x) + 1)[:int(d * SR)].copy(); n = min(len(x) // 2, int(0.8 * SR)); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n)
            else: x = synth(name, d, rng)
            add(bed, at, x, LEVEL[name]); continue
        x = clip(name)
        if x is None:
            x = synth(name, 0, rng); g = GAIN.get(name)
            if g is None: x = x / max(1e-9, np.abs(x).max()); g = LEVEL.get(name, 6000)
        else: g = LEVEL.get(name, GAIN.get(name, 6000) * 2)
        add(fx, at - (0.2 if name == "whoosh" else 0), x, g)
    duck = np.ones(total, np.float32); last = -99.0; booms = []                     # punch lines: the music drops out for a moment, then a deep hit
    for s in ep["scenes"]:
        a = ep["lines"][s["from"]]
        if s["k"] in ("big", "next", "title") and a - last > 25 and a > 3:
            i0, i1, i2 = int((a - 1.0) * SR), int((a - 0.15) * SR), min(total, int((a + 1.4) * SR))
            duck[i0:i1] = np.linspace(1, 0.04, i1 - i0); duck[i1:i2] = np.linspace(0.04, 1, i2 - i1) ** 2
            booms.append(a); last = a
    bed *= duck; fx *= np.maximum(duck, 0.35)
    u = U(1.6); boom = np.sin(2 * np.pi * (52 * u - 9 * u * u)) * np.exp(-2.4 * u)
    for a in booms: add(fx, a, boom, 9000)
    v = voice * (0.84 * 32767 / np.percentile(np.abs(voice), 99.9))
    speech = np.zeros(total, np.float32); i = int(LEAD * SR); speech[i:i + len(v)] = v[:total - i]
    hop = SR // 20; env = np.array([np.abs(speech[k:k + hop]).max() if k < total else 0 for k in range(0, total, hop)])
    talk = np.convolve(np.clip(env / 5000, 0, 1), np.ones(7) / 7, "same")
    talk = np.interp(np.arange(total), np.arange(len(talk)) * hop, talk).astype(np.float32)
    if ep.get("style", 1) >= 2:                                          # style 2: the music bed never drops to silence under the voice
        u = np.arange(total) / SR; shimmer = np.zeros(total, np.float32)
        for n, start in enumerate(np.arange(0, ep["t_end"], 8.0)):        # a soft high pad on top of the low chord, so it sounds like music, not a hum
            f = [220.0, 196.0, 174.6, 207.7][(n + c) % 4]; v = U(10); env = np.minimum(1, v / 2.5) * np.minimum(1, (10 - v) / 2.5)
            add(shimmer, start, env * (tone(v, f) + 0.5 * tone(v, f * 1.5) + 0.25 * tone(v, f * 2.003)) * (0.7 + 0.3 * tone(v, 0.4)), 95)
        bed = bed * 1.15 + shimmer * duck                              # the punch-line silence still drops it
        m = bed * (1 - 0.35 * talk) + fx * (1 - 0.22 * talk)
    else:
        m = bed * (1 - 0.45 * talk) + fx * (1 - 0.22 * talk)
    t = np.arange(total, dtype=np.float32) / SR
    m *= np.minimum(1, t / 1.5) * np.minimum(1, (ep["t_end"] - t) / 1.5)
    m += speech
    m = 30000 * np.tanh(m / 30000)                                       # soft limit, so loud shots do not crackle
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(m.astype(np.int16).tobytes())

def render(c):
    out = FULL / f"ch{c}.mp4"; t0 = time.time()
    tmp = Path(tempfile.mkdtemp(prefix=f"frames{c}_")); frames = tmp / "frames"; frames.mkdir()
    try:
        ep, sounds = draw(c, frames)
        mix(c, ep, sounds, tmp / "mix.wav")
        part = out.with_suffix(".part.mp4")
        encode(frames, FPS, tmp / "mix.wav", part)
        part.replace(out)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print(f"ch{c}: {ep['t_end']:.0f}s of video in {time.time() - t0:.0f}s", flush=True)

def join():
    out = CASE / story.OUT
    parts = [str(FULL / f"ch{c}.mp4") for c in range(1, N + 1)]
    subprocess.run([str(STUDIO / "bin" / "join"), str(out), *parts], check=True)
    flat = out.with_name(out.stem + ".flat.mp4"); flat.unlink(missing_ok=True)   # one continuous video and audio track
    subprocess.run([str(STUDIO / "bin" / "flatten"), str(out), str(flat)], check=True); flat.replace(out)
    cred = V / "extra" / "credits.txt"
    (CASE / "credits_for_description.txt").write_text("Photos from Wikimedia Commons:\n" + cred.read_text() +
        getattr(story, "CREDIT_TAIL", "Case images: Wikimedia Commons (public domain). Map: U.S. Geological Survey.\n"))

if STEP == "join": join()
else:
    for c in [int(a) for a in sys.argv[3:]] or range(1, N + 1):
        {"voice": voice, "stills": stills, "render": render}[STEP](c)
