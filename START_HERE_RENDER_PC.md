# START HERE (for the Claude on the render PC, Ubuntu)

> **STATUS (2026-12-21): READY to render: 008, 009, 010, 011, 012, 013, 014, 015, 016, 017, 018, 019, 020. For each ready case N that does not yet have a full video with VERIFY OK: `git pull`, `cd _studio`, `python3 depth.py N` (should say 0 new maps), then `python3 render_all.py N`, which must end with `VERIFY OK`. 010 and later are upgraded versions (new script, new voice, more photos matched to the narration). Cases 012 and 013 have real FBI audio clips: they need ffmpeg (already installed in the software step). Always 2.5D (never use `--2d`), edit style 2.** **HOLD: do NOT render any case after 020 yet.** A later commit adds each case to the READY list. Cases 001 to 007 stay as they are.

> **HD QUALITY (2026-12-22): every video must be full HD 1920x1080.** The render settings were raised in this commit: frames saved at higher quality, x264 CRF 18 (preset slow, up to 16 Mbps), standard video color range (yuv420p, BT.709), and real clips kept at 1920 wide. `render_all.py` sees the new code and re-renders any chapter made with the old settings, so a case that was already rendered (008, 009) gets rendered again in HD; the old file is kept as `*_OLD_STYLE.mp4`. If an old `video/clipframes/` folder exists for 012 or 013, delete it first so the clip frames are made again at 1920 wide. `verify.py` fails any video that is not 1920x1080. Rendering is a little slower than before; that is expected.

The owner wants you to do this job from start to finish without asking. Read this whole file first.

## NEW JOB (2026-12-20): cases 008, 009, 010, 011, 2.5D only, edit style 2 (exactly like case 007)

Four new full documentaries. Everything they need is in the repo: story, voice, 2.5D depth maps, source captures, photos, satellite maps, thumbnail, YouTube and Facebook text. You only render. Voice is already recorded: **never run voice.py, no Gemini key is needed.**

| Case | Video it makes | Length |
|---|---|---|
| 008 John Wayne Gacy | `008_USA_John_Wayne_Gacy/John_Wayne_Gacy_full_documentary.mp4` | about 17 min |
| 009 David Berkowitz | `009_USA_David_Berkowitz/Son_of_Sam_full_documentary.mp4` | about 16 min |
| 010 Edmund Kemper | `010_USA_Edmund_Kemper/Edmund_Kemper_full_documentary.mp4` | about 14 min |
| 011 Aileen Wuornos | `011_USA_Aileen_Wuornos/Aileen_Wuornos_full_documentary.mp4` | about 13 min |

### Steps (run in this order, from the repo folder)

1. Get the latest files: `git pull`
2. Software, only once (skip what is installed): see the "Software" lines in step 2 of the case 006 job below (ffmpeg, Chrome, `pip install onnxruntime pillow numpy huggingface_hub`).
3. Check the depth maps (they are in the repo, this only checks): `cd _studio`, then `python3 depth.py 008`, `python3 depth.py 009`, `python3 depth.py 010`, `python3 depth.py 011`. Each should say `0 new depth maps`. If one makes new maps, that is fine too.
4. Optional but recommended, look at the preview stills of one case before the long render: `python3 render_all.py 008 --stills`, then open a few files in `008_USA_John_Wayne_Gacy/video/v3/stills/ch1/`. You should see the opening quote card, a map fly-in, name tags, a source page with a yellow or red mark, chapter cards. If a still is black or says "missing", read the error and fix the cause.
5. Render each case. One after the other, or two at the same time in two terminals if the PC has RAM to spare (they use different folders):

       python3 render_all.py 008
       python3 render_all.py 009
       python3 render_all.py 010
       python3 render_all.py 011

   Each command renders chapters 1 to 5, joins them, and must end with `VERIFY OK`. If it says `VERIFY FAILED`, read the problems, fix the cause, run the same command again (finished chapters are skipped). Do not report a case as done before `VERIFY OK`.
6. When every case says `VERIFY OK`, tell the owner the path and size of each mp4. Also tell the owner that each case folder has `SEO_YouTube_Facebook.txt`, `credits_for_description.txt` and `thumbnail.jpg`, and that the chapter times in the SEO file have to be filled in from the finished video (the SEO file says "fill after render"). If you can, write the real chapter start times into each SEO file under "Chapters (fill after render)" (the chapter titles are listed there; the start of each chapter is the sum of the earlier `video/v3/chN.mp4` durations, use `ffprobe`).

### How case 007 and these cases were edited (what the render does for you, so you can check it)
Same as case 007 (see `000_MUST_READ.md`, Step 7, rules 29 to 45). `STYLE = 2` is set in each `_studio/story_0NN.py`, so all of it is automatic:
- A spoken opening (`video/full/hook.wav`) starts 0.4 s into the video over a montage of the strongest photos, then the quote card from a real source page, then the story. The voice must be heard from the first second (check with `build3.py <case> peek 1 1`).
- Cuts inside every scene to a new framing every 1.9 s (first 75 s) and every 2.7 s after that, with a slow push in each cut. Light-leak and whip-pan transitions between scenes.
- Date chip top left, place typed bottom left, green running clock for night times, red name tags with age, people in 2.5D with the name behind them.
- Real source pages with a yellow marker sweep, real headline cards with the key words marked, key-word pops, counters.
- Dark night-style satellite maps with pins and routes (`_studio/maps`, built from public domain USGS tiles; blank tiles are made see-through by `maps/mask`).
- Word-by-word subtitles (spoken word in a red box, key words gold), music bed that never drops to silence under the voice, "UP NEXT" card at the end of every chapter but the last, "Midnight Signal" closing card at the end.
- "Call" scenes are re-enactments of exact words from the record, in a second voice with a telephone sound, and always show "RE-ENACTED · WORDS FROM THE RECORD". They never show a face.
- Never draw or generate a face. Real source photos with faces are shown as they are.

### Things that are special in these four cases
- 008 Gacy, 009 Berkowitz, 010 Kemper, 011 Wuornos: no real audio or video is used (none was free to reuse), so there is no `clip` scene. That is intended.
- 011 is shorter on purpose (the facts decide the length, no padding).
- Voices: each case was recorded with Gemini voice Charon. Models used: 008 `gemini-3.8-flash-lite-tts`, 009 `gemini-3.8-flash-tts`, 010 `gemini-2.5-flash-preview-tts` (chapter 3 with the call scene: `gemini-3.8-flash-tts`), 011 `gemini-3.8-flash-tts`. This only matters if the owner later asks for a voice to be redone.
- The Google "safety" filter refuses some violent or abuse wording in narration. The scripts were softened for that. If a script is ever edited, keep the wording plain and avoid graphic words.

### Rules (strict, same as before)
- Do NOT run `voice.py`. Do NOT delete anything. Do NOT push anything to GitHub. The owner collects the mp4 files.
- Do NOT render cases 001 to 007 again unless the owner asks.
- Never print or look for API keys. Never draw or generate faces.

---

## NEW JOB (2026-12-18): case 007 (Jeffrey Dahmer), 2.5D only

After `git pull` (and the one-time software setup in the steps below), run from `_studio`:

    python3 depth.py 007          # check only: should say 0 new depth maps (they are in the repo)
    python3 render_all.py 007     # 2.5D -> 007_USA_Jeffrey_Dahmer/Jeffrey_Dahmer_full_documentary.mp4

It must end with `VERIFY OK`. Voice is already recorded. The owner chose 2.5D for case 007 onward, so no `--2d` render is needed for 007. Then report the path and size. Same rules as below (no voice.py, no deleting, no git push).

This update also adds real footage / real recording scenes and smaller fixes. Case 006 will be rendered again by `render_all.py 006` because the code changed; that is fine if the owner asks for it, otherwise render 007 first.

## Job now (2026-12-17): render case 006 (Night Stalker) in TWO versions, 2.5D and 2D

Update: case 006 now has a spoken opening that starts at 0.4 s (no silent start). If you already rendered chapter 1 before this update, nothing needs deleting: `render_all.py` sees the code changed and renders it again.

The owner will watch both and choose one style for the next cases.

### Steps (run them in order, from the repo folder)

1. Get the latest files:

       git pull

2. Software (only once; skip anything already installed):

       sudo apt update && sudo apt install -y ffmpeg python3-numpy python3-pip git wget
       wget -q https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb && sudo apt install -y ./google-chrome-stable_current_amd64.deb
       pip install onnxruntime pillow numpy huggingface_hub

   If pip says "externally managed environment", use:
   `pip install --break-system-packages onnxruntime pillow numpy huggingface_hub`

   All of this is free. 2.5D uses the free model "Depth Anything V2 Small" (Apache-2.0). It downloads by itself once (about 100 MB), then works offline. No account, no API key, no GPU needed.

3. Check the 2.5D depth maps (they are already in the repo):

       cd _studio
       python3 depth.py 006

   It should say `0 new depth maps, 15 in ...`. If it makes new ones, that is also fine.

4. Render the 2.5D version:

       python3 render_all.py 006

5. Render the 2D version:

       python3 render_all.py 006 --2d

   If the PC has RAM to spare, steps 4 and 5 can run at the same time in two terminals. They use different folders (`video/v3/` and `video/v3_2d/`) and never overwrite each other.

6. Each render must end with `VERIFY OK`.
   - If it says `VERIFY FAILED`, read the problems, fix the cause, then run the same command again.
   - A finished chapter is skipped automatically on a re-run.
   - Do not report a version as done before it says `VERIFY OK`.

7. When both say `VERIFY OK`, tell the owner the path and size of both videos:
   - `006_USA_Richard_Ramirez/Night_Stalker_full_documentary.mp4` (2.5D)
   - `006_USA_Richard_Ramirez/Night_Stalker_full_documentary_2D.mp4` (2D)

   Also tell the owner the YouTube text is ready in `006_USA_Richard_Ramirez/SEO_YouTube_Facebook.txt` and `credits_for_description.txt`.

### Time

About 15 minutes of video. Roughly 30 to 50 minutes per version on this PC.

### Rules (strict)

- Do NOT render cases 001 to 005 again. Their look did not change.
- Do NOT run `voice.py`. The voice is already recorded in `video/full/`, so no Gemini key is needed.
- Do NOT delete anything.
- Do NOT push anything to GitHub. The owner collects the mp4 files.
- Never print or look for API keys.
- Never draw or generate faces. Real photos already in the case are fine.

More detail: `README.md` (render steps) and `000_MUST_READ.md` Step 7 (what edit style 2 is).
