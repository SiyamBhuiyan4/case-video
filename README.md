# case-video: render the true-crime documentaries (new style)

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
