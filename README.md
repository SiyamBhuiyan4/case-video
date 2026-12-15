# case-video: render the true-crime documentaries (new style)

Cases 002 to 005 in the new visual style. Voice is already recorded in each `NNN_*/video/full/chN.wav`, so **no Gemini key and no voice step is needed. Never run `voice.py`.**

## One-time setup (Ubuntu)
    sudo apt update && sudo apt install -y ffmpeg python3-numpy wget git
    wget -q https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb && sudo apt install -y ./google-chrome-stable_current_amd64.deb
(If Chrome is somewhere else: `export CHROME=/path/to/chrome`)

## Render (run from the `_studio` folder)
Every case is rendered completely on this machine and joined into ONE final video, so only one file per case has to be sent back.

    cd _studio
    python3 render_all.py --stills 004   # optional: quick look at stills for one case
    python3 render_all.py 002            # all 6 chapters, then joins
    python3 render_all.py 003
    python3 render_all.py 004
    python3 render_all.py 005

- Outputs: `NNN_*/video/v3/chN.mp4` (one per chapter). A chapter that already has an mp4 is skipped, so it is safe to stop and run again.
- Joined full video appears in the case folder, e.g. `002_USA_Joseph_James_DeAngelo/Golden_State_Killer_full_documentary.mp4`, `003.../BTK_Killer_full_documentary.mp4`, `004.../Ted_Bundy_full_documentary.mp4`, `005.../Green_River_Killer_full_documentary.mp4`.
- A chapter takes about 20 to 50 minutes. Run the cases one after another.
- After a case is joined, check the final file with `ffprobe` (it must be about 20 minutes long and have audio). Tell the owner the path and size, and wait.
- **Do not delete anything yourself.** The owner will delete the per-chapter files (`video/v3/chN.mp4`) once the final video has been downloaded and checked.

## Update (opening narration for cases 004 and 005)
Cases 004 and 005 now have a spoken opening line (`video/full/hook.wav`), so the first seconds are no longer silent. This changes **chapter 1 only**.
- Run `git pull` first. If `video/v3/ch1.mp4` of case 004 or 005 was already rendered from the old version, delete that one file (and `video/v3/joined*`/the final video) and render again: `python3 render_all.py 004`.
- Chapters 2 and later are not affected.

## Rules
Never draw or generate faces. No gore. Never print or look for API keys. Do not push anything back to GitHub (the owner collects the mp4 files). Read `000_MUST_READ.md` for the style notes.
