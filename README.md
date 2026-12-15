# case-video: render the true-crime documentaries (new style)

Cases 002 to 005 in the new visual style. Voice is already recorded in each `NNN_*/video/full/chN.wav`, so **no Gemini key and no voice step is needed. Never run `voice.py`.**

## One-time setup (Ubuntu)
    sudo apt update && sudo apt install -y ffmpeg python3-numpy wget git
    wget -q https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb && sudo apt install -y ./google-chrome-stable_current_amd64.deb
(If Chrome is somewhere else: `export CHROME=/path/to/chrome`)

## Render (run from the `_studio` folder)
    cd _studio
    python3 render_all.py --stills 004          # optional: quick look at stills for one case
    python3 render_all.py --chapters=4,5 002    # case 002: ONLY chapters 4 and 5 (the other chapters are already rendered on the owner's Mac)
    python3 render_all.py 003                   # case 003: every chapter, then joins them
    python3 render_all.py 004
    python3 render_all.py 005

- Outputs: `NNN_*/video/v3/chN.mp4` (one per chapter). A chapter that already has an mp4 is skipped, so it is safe to stop and run again.
- Joined full video (cases 003 to 005) appears in the case folder, e.g. `003_USA_Dennis_Rader/BTK_Killer_full_documentary.mp4`.
- Case 002 is **not** joined here: send `ch4.mp4` and `ch5.mp4` back to the owner, who joins them with chapters 1, 2, 3, 6.
- A chapter takes about 20 to 50 minutes. Run cases one after another.

## Rules
Never draw or generate faces. No gore. Never print or look for API keys. Do not push anything back to GitHub (the owner collects the mp4 files). Read `000_MUST_READ.md` for the style notes.
