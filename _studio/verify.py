#!/usr/bin/env python3
"""verify.py <video.mp4> [--expect SECONDS]   Checks a finished video so nobody has to watch it to find a broken one.
Checks: duration, frame count, audio present, frozen picture (>= 8 s), black screen (>= 2 s), silence (>= 4 s; >= 2 s in the first 30 s).
Exit code 0 = all good, 2 = problems (they are printed)."""
import os, re, shutil, subprocess, sys

def find_ffmpeg():
    p = os.environ.get("FFMPEG") or shutil.which("ffmpeg")
    if p: return p
    try:
        import imageio_ffmpeg; return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception: sys.exit("ffmpeg not found (sudo apt install -y ffmpeg)")

def run(video, expect=None):
    ff = find_ffmpeg(); bad = []
    info = subprocess.run([ff, "-hide_banner", "-i", video], capture_output=True, text=True).stderr
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", info)
    if not m: return [f"cannot read {video}"]
    dur = int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3])
    if not re.search(r"Video: .*1920x1080", info): bad.append("video stream is not 1920x1080")
    if "Audio:" not in info: bad.append("no audio track")
    log = subprocess.run([ff, "-hide_banner", "-stats", "-i", video, "-vf", "freezedetect=n=-60dB:d=8,blackdetect=d=2:pix_th=0.04", "-af", "silencedetect=n=-45dB:d=2", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    frames = int(re.findall(r"frame=\s*(\d+)", log)[-1]) if re.findall(r"frame=\s*(\d+)", log) else 0
    if expect and abs(dur - expect) > 3: bad.append(f"duration {dur:.1f}s but {expect:.1f}s expected")
    if frames < dur * 30 * 0.99: bad.append(f"only {frames} video frames for {dur:.0f}s (should be about {int(dur * 30)}): frames are missing")
    for st, d in re.findall(r"freeze_start: ([\d.]+)\s*.*?freeze_duration: ([\d.]+)", log.replace("\n", " ")): bad.append(f"picture frozen for {float(d):.0f}s from {float(st):.0f}s")
    for st, d in re.findall(r"black_start:([\d.]+) black_end:[\d.]+ black_duration:([\d.]+)", log):
        if float(st) > 0.5 and float(st) + float(d) < dur - 3: bad.append(f"black screen for {float(d):.1f}s at {float(st):.0f}s")
    ends = [(float(e) - float(d), float(d)) for e, d in re.findall(r"silence_end: ([\d.]+) \| silence_duration: ([\d.]+)", log)]
    for st in re.findall(r"silence_start: ([\d.]+)", log):                  # a silence that lasts until the end of the file has no silence_end
        if not any(abs(e[0] - float(st)) < 0.05 for e in ends): ends.append((float(st), dur - float(st)))
    for st, d in ends:
        if st < dur - 12 and (d >= 4 or (st < 30 and d >= 2)): bad.append(f"silence of {d:.1f}s at {st:.0f}s" + (" (the opening must not be silent)" if st < 30 else ""))
    print(f"{os.path.basename(video)}: {dur:.1f}s, {frames} frames, {os.path.getsize(video) / 1e6:.0f} MB")
    return bad

if __name__ == "__main__":
    exp = float(sys.argv[sys.argv.index("--expect") + 1]) if "--expect" in sys.argv else None
    problems = run(sys.argv[1], exp)
    if problems: print("PROBLEMS:"); [print("  -", p) for p in problems]; sys.exit(2)
    print("OK: duration, frames, audio, no frozen picture, no black screen, no long silence")
