#!/usr/bin/env python3
"""checkvoice_local.py <case> [chapter ...]   Free, offline version of checkvoice.py (uses the local faster-whisper model, no API quota).
Transcribes video/full/chN.wav (and hook.wav) and compares the words with chN.txt: reports how much of the script was heard and whether the last line was heard."""
import re, sys, wave, functools
from pathlib import Path
import numpy as np
from faster_whisper import WhisperModel
print = functools.partial(print, flush=True)
CASE = next(Path(__file__).resolve().parent.parent.glob(f"{sys.argv[1]}_*")); FULL = CASE / "video" / "full"
names = [f"ch{a}" for a in sys.argv[2:]] or sorted(p.stem for p in FULL.glob("ch*.txt") if "." not in p.stem) + (["hook"] if (FULL / "hook.txt").exists() else [])
model = WhisperModel("base.en", device="cpu", compute_type="int8")
norm = lambda t: re.findall(r"[a-z0-9]+", t.lower().replace("-", " "))
NUM = {"fifteen": "15", "sixteen": "16", "seventeen": "17", "eighteen": "18", "nineteen": "19", "twenty": "20", "thirty": "30"}
for n in names:
    with wave.open(str(FULL / f"{n}.wav")) as w:
        sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    x16 = x[(np.arange(int(len(x) * 16000 / sr)) * sr / 16000).astype(int)]
    segs, _ = model.transcribe(x16, language="en", beam_size=1)
    heard = norm(" ".join(s.text for s in segs)); script = norm((FULL / f"{n}.txt").read_text())
    hs = set(heard); got = sum(1 for t in script if t in hs or NUM.get(t) in hs)
    last = norm((FULL / f"{n}.txt").read_text().strip().split("\n")[-1])[-6:]
    tail = heard[-14:]; lastok = sum(1 for t in last if t in tail) / max(1, len(last))
    cov = got / len(script)
    print(f"{n}: {'OK ' if cov > 0.9 and lastok >= 0.5 else 'CHECK'} script {len(script)} words, heard {len(heard)}, vocabulary heard {cov:.0%}, last words heard {lastok:.0%}")
