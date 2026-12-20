# case-video: render the true-crime documentaries (new style)

**Claude on the render PC: open `START_HERE_RENDER_PC.md` first and follow it.**

## NEWEST (2026-12-20): render cases 008, 009, 010, 011 (2.5D, edit style 2, like case 007). The exact steps are at the top of `START_HERE_RENDER_PC.md`: `git pull`, `cd _studio`, then `python3 render_all.py 008` (then 009, 010, 011). Each must end with `VERIFY OK`.


## NEW (2026-12-17): case 006 (Night Stalker) in edit style 2. Render ONLY case 006.

Run these on the Ubuntu PC, in this order. Everything is free: no account, no API key, no limit.

**1. Get the new files**

    git pull

**2. Software (only once; skip a line if it is already installed)**

    sudo apt update && sudo apt install -y ffmpeg python3-numpy python3-pip git wget
    wget -q https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb && sudo apt install -y ./google-chrome-stable_current_amd64.deb
    pip install onnxruntime pillow numpy huggingface_hub

(On Ubuntu 23.04 or newer pip may refuse with "externally managed environment": then use `pip install --break-system-packages onnxruntime pillow numpy huggingface_hub`.)

**3. 2.5D depth maps (already made, this is only a check)**

    cd _studio
    python3 depth.py 006

It should print `006: 0 new depth maps, 15 in ...`. The depth maps are already in `006_USA_Richard_Ramirez/video/depth/`. If one is missing, this command makes it: the first time it downloads the free model "Depth Anything V2 Small" (about 100 MB, Apache-2.0 licence) into `_studio/models/` and then works offline. It runs on the CPU in a few seconds per photo; no GPU is needed.

**4. Render BOTH versions of case 006 (the owner will watch both and choose one)**

    python3 render_all.py 006          # 2.5D version  -> 006_USA_Richard_Ramirez/Night_Stalker_full_documentary.mp4
    python3 render_all.py 006 --2d     # 2D version    -> 006_USA_Richard_Ramirez/Night_Stalker_full_documentary_2D.mp4

- The two versions have the same story, voice, cuts, labels, headline cards, maps and sound. The only difference: in 2.5D the real photos are split into depth layers and the camera moves past them (the person stands out, the name sits behind them); in 2D the photos stay flat (framed photo on a background, flat zoom).
- They are kept apart (`video/v3/` and `video/v3_2d/`), so neither overwrites the other. You can run them one after the other, or both at the same time in two terminals if the PC has RAM to spare.

- The voice is already recorded (`video/full/ch1.wav` ... `ch5.wav`). **Never run voice.py**, no Gemini key is needed.
- Each command renders chapters 1 to 5, joins them into one video, and must end with `VERIFY OK`. If it says `VERIFY FAILED`, read the problems, fix the cause, run it again.
- About 15 minutes of video. With 16 GB RAM and a good CPU, a chapter takes about 10 to 30 minutes.
- **Do not render cases 001 to 005 again.** Their look did not change. (The code version changed, so render_all would redo them if you ran it for them: do not.)
- When both say `VERIFY OK`, tell the owner both file paths and sizes. Do not delete anything. Do not push to GitHub.

**What is new in edit style 2** (full rules: `000_MUST_READ.md`, Step 7)
- Fast cuts: inside every scene the picture cuts to a new framing (wide, medium, close, detail) every 1.9 s in the opening and every 2.7 s after that.
- Date chip top left, place name typed bottom left, green digital clock for night times, red name tags with age for every person.
- The killer's name in huge letters behind him in his 2.5D photo (between the depth layers).
- Real headlines as cards with the key words marked yellow (Los Angeles Times, CNN, Los Angeles Magazine); source pages get a yellow marker sweep.
- Light-leak and whip-pan transitions between scenes, a big yellow key word now and then, a dollar counter.
- Dark night-style maps without black blocks; the music bed never goes silent under the voice.


Cases 001 to 005 in the new visual style. Voice is already recorded in each `NNN_*/video/full/chN.wav`, so **no Gemini key and no voice step is needed. Never run `voice.py`.**

## One-time setup (Ubuntu)
    sudo apt update && sudo apt install -y ffmpeg python3-numpy wget git
    wget -q https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb && sudo apt install -y ./google-chrome-stable_current_amd64.deb
(If Chrome is somewhere else: `export CHROME=/path/to/chrome`)

## Render: ONE GO (run from the `_studio` folder)
The owner will not re-check the video, so finish everything in one run and let the script check it.

    cd _studio
    python3 render_all.py 001      # case 001 (Zodiac, 10 chapters; it has no opening quote card, it opens with its own envelope scene), joined and checked
    python3 render_all.py 002      # all 6 chapters, joined into one video, then checked automatically
    python3 render_all.py 003
    python3 render_all.py 004
    python3 render_all.py 005

- Each case ends with a line `VERIFY OK` (duration, frame count, audio, no frozen picture, no black screen, no long silence). If it says `VERIFY FAILED`, read the problems, fix the cause and render again. Do not report a case as done before it says `VERIFY OK`.
- Final video appears in the case folder, e.g. `002_USA_Joseph_James_DeAngelo/Golden_State_Killer_full_documentary.mp4`. It ends with the "Midnight Signal" closing card.
- Safe to stop and run again: a finished chapter made by the same code version is skipped.
- A chapter takes about 20 to 50 minutes. Run the cases one after another.
- When every case says `VERIFY OK`, tell the owner the file paths and sizes. **Do not delete anything yourself.**

## IMPORTANT: everything must be rendered again (2026-12-16 version)
This version changes every chapter (2.5D photos, teaser montage, UP NEXT cards, new subtitles and sound). Before rendering:

    git pull

Nothing needs to be deleted: `render_all.py` remembers which code version made each chapter (`video/v3/chN.version`) and renders a chapter again when the code changed.

Then render every case: `python3 render_all.py 001`, then 002, 003, 004, 005. Depth maps are already in each `video/depth/`, so no extra step is needed.
Render time grows a little (2.5D layers are built once per scene). With a good CPU, run two cases at the same time in two terminals.

## What is new in the 2026-12-16 version (hook editing)
- 2.5D: every photo with a depth map is cut into depth layers and the camera moves past them (real parallax). Photos often fill the whole screen now.
- Teaser montage before the opening (hard cuts of the strongest photos, then the case name).
- "UP NEXT" cliffhanger card at the end of every chapter except the last.
- Music drops out for a second before punch lines, then a deep hit. Jump zoom every 4 seconds in long scenes.
- Word-by-word subtitles (the spoken word in a red box). A running clock in night scenes that have a time.
- Real recorded sounds from Wikimedia Commons in `_studio/sfx/` (credits in `_studio/sfx/credits.txt`).
- Full rules: `000_MUST_READ.md`, section "Hook and 2.5D editing rules".

## What was new in the previous version
- Closing card "Midnight Signal" (page name) at the end of every video.
- Much more variety: every scene gets its own colour grade, camera move, effect and transition; boards come in 5 styles (paper desk, cork board, evidence tags, terminal log, strips); photo frames, lists and big text have several styles; some backgrounds are drawn in code so the same few photos are not repeated.

## Update (opening narration for cases 004 and 005)
Cases 004 and 005 now have a spoken opening line (`video/full/hook.wav`), so the first seconds are no longer silent. This changes **chapter 1 only**.
- Run `git pull` first. If `video/v3/ch1.mp4` of case 004 or 005 was already rendered from the old version, delete that one file (and `video/v3/joined*`/the final video) and render again: `python3 render_all.py 004`.
- Chapters 2 and later are not affected.

## Rules
Never draw or generate faces. No gore. Never print or look for API keys. Do not push anything back to GitHub (the owner collects the mp4 files). Read `000_MUST_READ.md` for the style notes.
