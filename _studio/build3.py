#!/usr/bin/env python3
"""build3.py <case> <stills|render|join|sample> [chapters]   the new visual style (engine6.js), reusing the recorded voice."""
import json, os, sys, wave
from pathlib import Path
import numpy as np

STUDIO3 = Path(__file__).resolve().parent
NUM, STEP, REST = sys.argv[1], sys.argv[2], sys.argv[3:]
code = (STUDIO3 / "build2.py").read_text()
FLAT = os.environ.get("FLAT") == "1"                              # FLAT=1: the 2D version (photos stay flat, no depth layers), kept apart in video/v3_2d
SUB = "v3_2d" if FLAT else "v3"
code = code[:code.index("def join():")].replace("{REL}full/ch{c}.ep.json", "{REL}" + SUB + "/ch{c}.ep.json")
sys.argv = ["build3", NUM, "none"]
ns = {"__file__": str(STUDIO3 / "build2.py"), "__name__": "build3base"}
exec(compile(code, "build2.py", "exec"), ns)
from hooks3 import HOOKS, MAPS
story, V, CASE, SR, LEAD, N, REL = (ns[k] for k in ("story", "V", "CASE", "SR", "LEAD", "N", "REL"))
ORDER = list(getattr(story, "ORDER", range(1, N + 1)))
if len(ORDER) > N:                                                # case 001: two extra sections play between the main chapters
    from story_001_extra import EXTRA
    story.CHAPTERS = story.CHAPTERS + [EXTRA[9], EXTRA[10]]
    N = ns["N"] = len(ORDER)
LAST = ORDER[-1]
OLD = V / "full"; NEW = V / SUB; NEW.mkdir(exist_ok=True)
ns["FULL"] = NEW; story.PAGE = "render6.html"
HOOK_NARR = OLD / "hook.wav"; HOOK_T = OLD / "hook.times.json"    # optional: a spoken opening line (video/full/hook.txt, made with voice.py)
NARR_AT = 0.8                                                     # seconds into the narration track where the opening line starts
if NUM not in HOOKS:
    HOOK = 0.0                                                    # case 001: its own cold open (the envelope scene) is the opening
elif HOOK_NARR.exists() and HOOK_T.exists():                        # opening is as long as the spoken line needs, and the quote card appears with its 2nd line
    _t = json.loads(HOOK_T.read_text())
    HOOK = round(max((NARR_AT + LEAD + _t["starts"][1] - 0.1) / 0.56 - LEAD, NARR_AT + _t["end"] + 0.45), 2)
else:
    HOOK = 9.0                                                    # seconds of opening before the narration

def chapter_lines(c):
    return [l for _, ls in story.CHAPTERS[c - 1] for l in ls]

def is_part(spec):
    return spec["k"] == "chapter" and isinstance(spec.get("n"), int)

def prepare(c):
    """Cut the spoken 'Part N' lines out of the recorded voice and, for the first chapter, leave room for the opening."""
    T = json.loads((OLD / f"ch{c}.times.json").read_text()); starts = T["starts"] + [T["end"]]
    drop, i, clip_after = set(), 0, {}
    for spec, ls in story.CHAPTERS[c - 1]:
        if is_part(spec): drop.update(range(i, i + len(ls)))
        i += len(ls)
        if spec["k"] == "clip": clip_after[i - 1] = spec            # the real footage plays right after the scene's last narration line
    with wave.open(str(OLD / f"ch{c}.wav")) as w:
        assert w.getframerate() == SR and w.getnchannels() == 1
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16)
    cut = lambda k: 0 if k == 0 else len(x) if k == len(starts) - 1 else int(max(0, starts[k] - 0.12) * SR)
    lead = HOOK if c == 1 else 0.0
    parts, new, t = [np.zeros(int(MONTAGE * SR), np.int16) if c == 1 else np.zeros(0, np.int16), opening(lead, with_voice=bool(lead) and HOOK_NARR.exists() and not EARLY)], [], lead + (MONTAGE if c == 1 else 0.0)
    if c == 1 and EARLY: parts = [early_voice(np.concatenate(parts))]
    for k in range(len(starts) - 1):
        if k in drop: continue
        a, b = cut(k), cut(k + 1)
        new.append(t + max(0.0, starts[k] - a / SR)); parts.append(x[a:b]); t += (b - a) / SR
        if k in clip_after:                                          # a real clip: its own sound goes into the voice track, and it gets its own subtitle line
            g = clip_audio(clip_after[k], x); new.append(t + 0.15); parts.append(g); t += len(g) / SR
    y = np.concatenate(parts)
    with wave.open(str(NEW / f"ch{c}.wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(y.tobytes())
    return new, len(y) / SR, drop

def opening(sec, with_voice=False):
    """Sound under the opening line: low drone that swells, two heavy impacts, slow heartbeat. With a spoken opening line the sound is kept low under it."""
    if not sec: return np.zeros(0, np.int16)
    n = int(sec * SR); u = np.arange(n) / SR; rng = np.random.default_rng(7)
    swell = 0.35 + 0.65 * (u / sec) ** 2
    x = swell * (np.sin(2 * np.pi * 55 * u) + 0.7 * np.sin(2 * np.pi * 55.4 * u) + 0.35 * np.sin(2 * np.pi * 82.4 * u)) * 2600
    def add(at, s):
        i = int(at * SR); j = min(n, i + len(s))
        if j > i: x[i:j] += s[:j - i]
    v = np.arange(int(1.8 * SR)) / SR
    boom = (np.sin(2 * np.pi * (70 * v - 12 * v * v)) * np.exp(-2.6 * v) + np.convolve(rng.standard_normal(len(v)), np.ones(12) / 12, "same") * np.exp(-9 * v) * 1.6) * 13000
    for at in (0.05, sec * 0.56): add(at, boom)
    h = np.arange(int(0.25 * SR)) / SR; beat = np.sin(2 * np.pi * 52 * h) * np.exp(-16 * h) * 7000
    for at in np.arange(1.2, sec - 0.6, 1.1): add(at, beat); add(at + 0.26, beat * 0.7)
    x *= np.minimum(1, (sec - u) / 0.35)
    if with_voice:
        with wave.open(str(HOOK_NARR)) as w:
            assert w.getframerate() == SR and w.getnchannels() == 1
            v = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float)
        with wave.open(str(OLD / "ch1.wav")) as w:
            ref = np.percentile(np.abs(np.frombuffer(w.readframes(w.getnframes()), np.int16)), 99.9)
        v *= ref / max(1.0, np.percentile(np.abs(v), 99.9)); i = int(NARR_AT * SR)
        x *= 0.4; x[i:i + len(v)] += v[:max(0, n - i)]
    return np.clip(x, -30000, 30000).astype(np.int16)

def _ffmpeg():
    import shutil, os
    f = os.environ.get("FFMPEG") or ns.get("FFMPEG") or shutil.which("ffmpeg")
    if not f: sys.exit("ffmpeg is needed for real clips: sudo apt install -y ffmpeg (or set FFMPEG)")
    return f

def clip_audio(spec, narration):
    """The real sound of a clip (spec: file under video/, start, dur), as loud as the narration, with short fades and a small pause after."""
    import subprocess
    raw = subprocess.run([_ffmpeg(), "-v", "error", "-ss", str(spec["start"]), "-t", str(spec["dur"]), "-i", str(V / spec["file"]), "-vn", "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                         check=True, capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(float)
    if len(a) == 0: sys.exit(f"clip {spec['file']}: no sound at {spec['start']} s")
    a *= np.percentile(np.abs(narration), 99.9) * spec.get("gain", 0.9) / max(1.0, np.percentile(np.abs(a), 99.9))
    f = int(0.06 * SR); a[:f] *= np.linspace(0, 1, f); a[-f:] *= np.linspace(1, 0, f)
    return np.clip(np.concatenate([np.zeros(int(0.15 * SR)), a, np.zeros(int(0.45 * SR))]), -30000, 30000).astype(np.int16)

def clip_frames(spec):
    """Cuts the clip into pictures once (video/clipframes/<name>/f_00001.jpg ..., 25 per second) for the engine to draw."""
    import subprocess
    if Path(spec["file"]).suffix.lower() in (".mp3", ".wav", ".m4a", ".ogg", ".oga", ".flac", ".opus"):   # audio only: a real waveform over a photo
        import subprocess
        raw = subprocess.run([_ffmpeg(), "-v", "error", "-ss", str(spec["start"]), "-t", str(spec["dur"]), "-i", str(V / spec["file"]), "-ac", "1", "-ar", "8000", "-f", "s16le", "-"],
                             check=True, capture_output=True).stdout
        a = np.abs(np.frombuffer(raw, np.int16).astype(float)); n = len(a) // 160
        env = a[:n * 160].reshape(n, 160).mean(1); env = env / max(1.0, np.percentile(env, 98))
        return {"audio": True, "env": [round(float(min(1.0, v)), 2) for v in env], "fps": 50}
    name = f"{Path(spec['file']).stem}_{spec['start']}_{spec['dur']}".replace(".", "-"); d = V / "clipframes" / name
    if not (d / "done").exists():
        d.mkdir(parents=True, exist_ok=True)
        subprocess.run([_ffmpeg(), "-v", "error", "-y", "-ss", str(spec["start"]), "-t", str(spec["dur"] + 0.7), "-i", str(V / spec["file"]), "-an",
                        "-vf", "fps=25,scale=1280:-2", "-q:v", "3", str(d / "f_%05d.jpg")], check=True)
        (d / "done").write_text("ok")
    return {"dir": f"clipframes/{name}/", "nf": len(list(d.glob("f_*.jpg"))), "fps": 25}

def early_voice(head):
    """Style 2: no silent start. The spoken opening line begins VOICE_AT seconds in, over the montage, and runs on under the quote card."""
    with wave.open(str(HOOK_NARR)) as w:
        assert w.getframerate() == SR and w.getnchannels() == 1
        v = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float)
    with wave.open(str(OLD / "ch1.wav")) as w:
        ref = np.percentile(np.abs(np.frombuffer(w.readframes(w.getnframes()), np.int16)), 99.9)
    v *= ref / max(1.0, np.percentile(np.abs(v), 99.9)); x = head.astype(float) * 0.4; i = int(VOICE_AT * SR)
    x[i:i + len(v)] += v[:max(0, len(x) - i)]
    return np.clip(x, -30000, 30000).astype(np.int16)

SEG = 0.5                                                         # seconds per picture in the teaser montage before the opening
def montage_keys():
    """The pictures of the teaser: story.MONTAGE if the story names them, else up to 9 photos of the case (no maps), 2.5D ones first."""
    ims = ns["images"](); want = getattr(story, "MONTAGE", None)
    if want: return [k for k in want if k in ims]
    keys = [k for k, p in ims.items() if not any(x in k for x in ("map", "pmap", "attacks"))]
    pos = {k: i for i, k in enumerate(keys)}
    keys.sort(key=lambda k: (not (V / "depth" / f"{k}.png").exists(), pos[k] % 3, pos[k]))
    return keys[:9]
MONTAGE = round(len(montage_keys()) * SEG + 1.7, 2)               # cuts, then the case name on black
VOICE_AT = 0.4                                                    # style 2: the spoken opening starts this many seconds into the video, over the montage
EARLY = getattr(story, "STYLE", 1) >= 2 and NUM in HOOKS and HOOK_NARR.exists() and HOOK_T.exists()
if EARLY:                                                         # the quote card only needs to last until the spoken opening has finished
    HOOK = round(max(4.5, VOICE_AT + json.loads(HOOK_T.read_text())["end"] + 0.5 - MONTAGE), 2)

GENS = ["gen:fog", "gen:rainglass", "gen:radar", "gen:blueprint", "gen:snow", "gen:city", "gen:highway"]   # backgrounds drawn in code (engine6.js), mixed in between the photographs
NEXT = 3.6                                                                                            # seconds of the "up next" card at the end of every other chapter
OUTRO = 9.0                                                                                           # seconds of the closing "Midnight Signal" card after the last chapter

class BgPicker:
    """Picks backgrounds so the same one does not come back for a while: every third is drawn in code, the rest are photographs."""
    def __init__(self, photos, seed):
        import random
        self.photos, self.rng, self.recent, self.n = photos, random.Random(seed), [], seed % 5
    def next(self):
        self.n += 1
        pool = GENS if self.n % 3 == 0 else self.photos
        k = min(len(pool) - 1, 4)
        ok = [x for x in pool if x not in self.recent[-k:]] if k else pool
        pick = self.rng.choice(ok or pool); self.recent.append(pick); return pick

def backgrounds():
    skip = ("map", "sketch", "composites", "pmap", "mad_", "attacks", "mug", "police", "maggiore", "parkcity")
    res = ns["images"]()
    nobg = set(getattr(story, "NOBG", ()))                    # photos that must only appear as themselves (victims, documents), never as a random backdrop
    return [k for k, p in res.items() if not any(s in k for s in skip) and k not in nobg and "extra/" in p] or list(res)

def convert_001(spec, ls):
    """Case 001 was written for the older engine. Its scene types that engine6 does not draw become an equivalent new-style scene."""
    k = spec["k"]; bg = spec.get("bg")
    if k == "list": return {"k": "board", "title": spec.get("title"), "items": [{"label": x} for x in spec["items"]], "bg": bg}
    if k == "type":
        out = {"k": "big", "lines": spec["lines"], "bg": bg}
        for a in ("size", "red", "sub"):
            if a in spec: out[a] = spec[a]
        return out
    if k == "envelope": return {"k": "big", "lines": [spec.get("date", "")], "sub": spec.get("stamp"), "red": -1, "size": 70}
    if k == "map":
        pins = spec.get("pins") or []; cap = [f"{p[1]}: {p[2]}" if len(p) > 2 and p[2] else p[1] for p in pins][-2:]
        place = {"vallejo": "vallejo", "bluerock": "vallejo", "herman": "benicia", "berryessa": "berryessa", "napa": "berryessa", "presidio": "gen:city", "diablo": "gen:fog"}
        return {"k": "scene", "date": spec.get("date") or (pins[-1][2] if pins and len(pins[-1]) > 2 else None), "cap": cap, "shots": None, "bg": bg or place.get(spec.get("focus"))}
    if k == "cars":
        return {"k": "big", "lines": [spec.get("a", ""), "and", spec.get("b", "")], "sub": spec.get("clock"), "red": 2, "size": 84}
    if k == "cab":
        words = {"arrive": "A taxi in Presidio Heights", "witness": "Three teenagers watch from a window", "patrol": "A patrol car passes by"}
        return {"k": "scene", "date": spec.get("date") or "OCTOBER 11, 1969", "cap": [words.get(spec.get("stage"), "San Francisco, 1969")], "shots": None, "bg": bg}
    if k == "lake":
        return {"k": "scene", "date": "LAKE BERRYESSA  ·  SEPTEMBER 27, 1969", "cap": spec.get("cap") or [], "shots": None, "bg": bg}
    if k == "cipher":
        return {"k": "big", "lines": [spec.get("title", "")], "sub": spec.get("note"), "red": -1, "size": 84, "bg": bg}
    if k == "score": return {"k": "big", "lines": [spec.get("a", "")], "sub": spec.get("b"), "red": 0, "size": 96}
    if k == "symbol": return {"k": "big", "lines": [spec["label"]], "sub": spec.get("sub"), "red": 0, "size": spec.get("size", 104), "bg": bg}
    return None

def convert(spec, ls):
    if NUM == "001":
        r = convert_001(spec, ls)
        if r is not None: return r
    k = spec["k"]
    if k == "chapter": return {"k": "title", "title": spec["title"], "sub": spec.get("sub", ""), "bg": spec.get("bg")}
    if k == "board": return {"k": "board", "title": spec.get("title"), "items": [{"label": i["label"], "img": i.get("img")} for i in spec["items"]]}
    if k == "stage":
        chips = spec.get("chips") or []
        extra = {a: spec[a] for a in ("bg", "bgs", "word") if a in spec} if getattr(story, "STYLE", 1) >= 2 else ({"bg": spec.get("bg")} if not chips else {})
        if chips: return {"k": "board", "title": spec.get("title"), "items": [{"label": x} for x in chips], **extra}
        return {"k": "big", "lines": [spec.get("title", "")], **extra}
    if k == "symbol": return {"k": "big", "lines": [spec["label"]], "sub": spec.get("sub"), "red": 0, "bg": spec.get("bg")}
    if k == "night": return {"k": "scene", "date": spec.get("date"), "cap": spec.get("cap"), "shots": spec.get("shots"), "bg": spec.get("bg"),
                             **{a: spec[a] for a in ("place", "bgs", "word", "shot") if a in spec}}   # style 2 extras
    if k == "dishes": return {"k": "big", "lines": spec.get("cap") or ["Dishes against the doors"], "red": -1, "size": 72}
    if k == "map":
        out = {a: spec[a] for a in ("pins", "focus", "date") if a in spec}
        if spec.get("from_"): out["from_"] = spec["from_"]
        if out.get("focus") == "socal": out["zoom"] = 7.9
        return {"k": "map", **out}
    out = {a: b for a, b in spec.items() if a not in ("paint", "icon", "sfx")}
    return out

def episode(c):
    new, end, drop = prepare(c)
    text, scenes, i, n = [], [], 0, 0
    bgs = backgrounds(); maps = MAPS.get(NUM, []); picker = BgPicker(bgs, int(NUM) * 100 + c)
    for spec, ls in story.CHAPTERS[c - 1]:
        keep = [l for j, l in enumerate(ls) if i + j not in drop]; i += len(ls)
        if not keep: continue
        pieces, j = [], 0                                          # split the scene where a fly-in takes over some lines
        while j < len(keep):
            hit = next((m for m in maps if keep[j].startswith(m[0])), None)
            if hit: pieces.append(({"k": "map", **hit[2]}, hit[1])); j += hit[1]
            elif pieces and pieces[-1][0] is None: pieces[-1] = (None, pieces[-1][1] + 1); j += 1
            else: pieces.append((None, 1)); j += 1
        base, used = convert(spec, keep), 0
        for sc, count in pieces:
            count = min(count, len(keep) - used)
            sc = dict(sc if sc else base)
            if sc["k"] == "board" and len(pieces) > 1 and len(sc["items"]) == len(keep): sc.update(items=sc["items"][used:used + count], n0=used)
            if not sc.get("bg") or (sc["bg"] not in ns["images"]() and not str(sc["bg"]).startswith("gen:")): sc["bg"] = picker.next()
            if sc["k"] == "board" and NUM != "002":                      # alternate papers with points over a photograph
                boards = sum(s["k"] in ("board", "points") for s in scenes)
                if boards % 2 and not any(i.get("img") for i in sc["items"]): sc["k"] = "points"
            sc.update({"from": n, "to": n + count}); scenes.append(sc); n += count; used += count
        text += keep
        if spec["k"] == "clip": text.append(spec.get("said", "")); scenes[-1]["to"] += 1; n += 1; scenes[-1].update(clip_frames(spec))
    assert n == len(new) == len(text), (c, n, len(new), len(text))
    lines = [0.0] + [round(s + LEAD, 2) for s in new[1:]] if c != 1 else [round(s + LEAD, 2) for s in new]
    ims = ns["images"]()
    if c == 1 and NUM in HOOKS:
        h = HOOKS[NUM]; src = V / "sources"
        meta = json.loads((src / f"{h['page']}.json").read_text()); meta["rects"] = h["rects"]
        (src / "hook.json").write_text(json.dumps(meta)); (src / "hook.png").write_bytes((src / f"{h['page']}.png").read_bytes())
        for s in scenes: s["from"] += 1; s["to"] += 1
        scenes.insert(0, {"k": "hook", "id": "hook", "pub": h["pub"], "quote": h["quote"], "who": h["who"], "len": HOOK + LEAD, "bg": bgs[0], "from": 0, "to": 1})
        lines = [round(MONTAGE, 2)] + lines; text = [""] + text
    if c == 1:                                                    # teaser montage before everything
        for s in scenes: s["from"] += 1; s["to"] += 1
        scenes.insert(0, {"k": "montage", "imgs": montage_keys(), "seg": SEG, "title": getattr(story, "TITLE", "Case file"), "sub": "A MIDNIGHT SIGNAL CASE FILE", "from": 0, "to": 1})
        lines = [0.0] + lines; text = [""] + text
    if c == LAST:                                                 # closing card with the page name, after a short pause
        k = len(lines); lines.append(round(end + LEAD + 1.0, 2)); text.append(""); scenes.append({"k": "outro", "from": k, "to": k + 1})
        tail = 1.0 + OUTRO
    else:                                                         # cliffhanger card: what the next chapter is about
        nxt = ORDER[ORDER.index(c) + 1]
        card = next((sp for sp, _ in story.CHAPTERS[nxt - 1] if sp["k"] == "chapter"), None)
        k = len(lines); lines.append(round(end + LEAD + 0.5, 2)); text.append("")
        scenes.append({"k": "next", "title": card["title"] if card else "The case continues", "sub": card.get("sub", "") if card else "", "from": k, "to": k + 1})
        tail = 0.5 + NEXT
    title = next((s["title"] for s, _ in story.CHAPTERS[c - 1] if is_part(s)), getattr(story, "TITLE", "The Golden State Killer"))
    def big_enough(key):                                          # style 2: a tiny photo (old yearbook scans) blown up full screen is a blur, so it stays a framed flat photo
        if getattr(story, "STYLE", 1) < 2: return True
        try:
            from PIL import Image
            with Image.open(V / ims[key]) as im: return im.size[1] >= 600
        except Exception: return True
    depth = {} if FLAT else {key: f"depth/{key}.png" for key in ims if (V / "depth" / f"{key}.png").exists() and big_enough(key)}
    return {"tag": title, "base": REL, "images": ims, "depth": depth, "keys": story.KEYS, "text": text, "seed": c, "style": getattr(story, "STYLE", 1), "focus": getattr(story, "FOCUS", {}),
            "lines": lines, "scenes": scenes, "t_end": round(end + LEAD + tail, 2), "tail": tail}

ns["episode"] = episode

def sample(seconds=125):
    def short(c):
        ep = episode(c)
        cut = next(i for i, s in enumerate(ep["scenes"]) if ep["lines"][s["from"]] >= seconds)
        first = ep["scenes"][cut]["from"]
        ep.update(t_end=round(ep["lines"][first], 2), scenes=ep["scenes"][:cut], lines=ep["lines"][:first], text=ep["text"][:first])
        return ep
    ns["episode"] = short; ns["render"](1)
    out = CASE / "SAMPLE_new_style.mp4"; (NEW / "ch1.mp4").replace(out); print("sample ->", out)

def join():
    import subprocess
    out = CASE / (story.OUT.replace(".mp4", "_2D.mp4") if FLAT else story.OUT)
    parts = [str(NEW / f"ch{c}.mp4") for c in ORDER]
    tmp = NEW / "joined.mp4"
    ns["join_files"](parts, tmp)
    tmp.replace(out)
    cred = V / "extra" / "credits.txt"
    if cred.exists(): (CASE / "credits_for_description.txt").write_text("Photos from Wikimedia Commons:\n" + cred.read_text() +
        getattr(story, "CREDIT_TAIL", "Case images: Wikimedia Commons (public domain).\n") + "Satellite imagery: U.S. Geological Survey.\n")

if STEP == "sample": sample()
elif STEP == "join": join()
elif STEP == "peek":
    times = [float(a) for a in REST[1:]]; c = int(REST[0]); d = ns["FULL"] / "peek"; d.mkdir(exist_ok=True)
    for f in d.glob("*.jpg"): f.unlink()
    ns["draw"](c, d, times)
else:
    for c in [int(a) for a in REST] or range(1, N + 1):
        {"stills": ns["stills"], "render": ns["render"]}[STEP](c)
