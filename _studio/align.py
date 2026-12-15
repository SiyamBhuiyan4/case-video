#!/usr/bin/env python3
"""Line timings from the pauses in the narration (no online service needed).
Picks one pause per line break so that each line's length fits its amount of text and long pauses are preferred."""
import json, sys, wave
from pathlib import Path
import numpy as np

def align(wav, lines):
    with wave.open(str(wav)) as w:
        sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float)
    h = sr // 100
    rms = np.array([np.sqrt(np.mean(x[i:i + h] ** 2)) for i in range(0, len(x) - h, h)])
    quiet = rms < max(300, 0.02 * np.percentile(rms, 95))
    pauses, i = [], 0
    while i < len(quiet):                       # (speech restarts at, pause length)
        if quiet[i]:
            j = i
            while j < len(quiet) and quiet[j]: j += 1
            if j - i >= 12 and i > 0 and j < len(quiet): pauses.append((j / 100, (j - i) / 100))
            i = j
        else: i += 1
    end = len(x) / sr
    weight = np.array([len(l) + 14 * sum(l.count(c) for c in ".?!:") + 7 * l.count(",") for l in lines], float)
    want = weight / weight.sum() * end
    pos = [0.0] + [p for p, _ in pauses]; bonus = [0.0] + [min(d, 1.0) for _, d in pauses]
    n, m = len(lines), len(pos)
    cost = np.full((n, m), np.inf); back = np.zeros((n, m), int); cost[0, 0] = 0
    P = np.array(pos)
    for k in range(1, n):
        for j in range(k, m):
            d = P[j] - P[:j]
            c = cost[k - 1, :j] + (d - want[k - 1]) ** 2 / want[k - 1] - 2.5 * bonus[j]
            back[k, j] = int(np.argmin(c)); cost[k, j] = c[back[k, j]]
    j = int(np.argmin(cost[n - 1] + (end - P - want[n - 1]) ** 2 / want[n - 1]))
    idx = [j]
    for k in range(n - 1, 0, -1): j = back[k, j]; idx.append(j)
    return [round(pos[j], 2) for j in reversed(idx)], round(end, 2)

if __name__ == "__main__":
    D, NAME = Path(sys.argv[1]), sys.argv[2]
    lines = [l for l in (D / f"{NAME}.txt").read_text().split("\n") if l.strip()]
    starts, end = align(D / f"{NAME}.wav", lines)
    (D / f"{NAME}.times.json").write_text(json.dumps({"starts": starts, "end": end}))
    print(NAME, "timed from pauses")
