# MUST READ: how to make the videos in this folder

Read this whole file before doing any video work here. The user has explained it once and should not have to repeat it.

## The job
- One full documentary video per case folder (`001_...`, `002_...`, in number order).
- One video a day.
- Language: English, clear and well explained.
- Length: about 20 minutes (roughly 3,000 words of narration).
- Format: 16:9, 1080p MP4, professional documentary style.

## Structure
1. **Hook first.** Open on the most gripping true moment or question of the case.
2. **The crime, shown through the reference images** in the case's `media/` folder: who did what, and how, in order.
3. **Full documentary:** background, the crimes, the investigation, evidence, suspects, outcome, legacy.

## Visual style
- **Typewriter text:** key names, dates, places and quotes type themselves onto the screen.
- **Animation wherever it helps:** maps, timelines, routes, reconstructions, diagrams.
- **Show the source for claims.** When the narration states a fact or claim, bring up its source in an animated way.
- **Highlight treatment** for the important line:
  1. Zoom into that line.
  2. Blur everything else.
  3. Mark the line with red ink (underline or circle, drawn on screen).

## Accuracy rules
- Use the case's `case_study.md`, `archival_record.md`, `sources.md` and `metadata.json`.
- `sources.md` is only a list of links. Before showing a source, open it and confirm the line is really there.
- Never invent a document, headline or quote, and never make a recreation look like an original scan. Show the publisher's name with every quote.
- If a source cannot be opened or does not support the claim, use another source or drop the claim.
- Where the files disagree, check outside sources. If it stays unclear, say it is disputed.
- Do not present unproven suspects or possible victims as confirmed.

## Images and faces
- **Real faces from the source material may be shown** (photos, sketches, source pages). Do not cover them.
- **Never create a face**: nothing we draw, animate or generate gets eyes, mouth, eyebrows or moustache, and no face emoji. Figures we make have blank heads.
- Treat victims respectfully. No gore.
- Check each image's license in `sources.md`. Skip "Fair use" images. Credit CC BY and CC BY-SA images.

## Voiceover
- Gemini TTS through the API. Key is in `~/.gemini_tts_key` (never print it or copy it into project files).
- Split the script into parts of about 2 to 3 minutes, then join them.
- Send only the narration text. Style instructions in the input get read aloud.
- Use the same voice and model in every part and every episode.
- Keep each part that succeeds, so a failed or rate-limited run does not redo it.

## Output
Put the final MP4 directly in the case folder, where the user can see it at once. Script, audio and other working files go in its `video/` folder. A case with a full-length MP4 in its folder is done.

## Known fixes for case 001 (Zodiac)
- Z408 solve date: the case study says Aug 8, 1969; the archival record says Aug 5.
- SFPD reopening: the archival record says both 2006 and March 2007.
- Police and the man near the Stine scene: the two files disagree on whether they spoke. Present as disputed.
- 2002 DNA doubt: the case study says "forensic experts"; the archival record credits researcher Tom Voigt.
- Image `04` is Cheri Jo Bates, an unconfirmed victim. Image `09` is "Fair use", so skip it.

## Tools (built 2026-12-14, in `_studio/`)
1. `capture.py URL "exact line" <case>/video/sources/<key>` : screenshots the real page; fails if the line is not there.
2. `prep_001.py` : writes `<case>/video/assets/`, which the renderer loads photos from. It and `capture.py` were written to hide faces and pictures; for the next render, stop covering real faces.
3. `voice.py <case>/video <script_name>` : narration from `<script_name>.txt` (one line per scene), Gemini voice `Charon`. It sends the script in one request, so split long scripts into parts first.
4. `scene_001.js` : the animation for case 001 (style reference for other cases).
5. `python3 build.py <case_folder_name> <script_name> [stills]` : renders the MP4. Run `stills` first and look at them.

Sample: `001_USA_Zodiac_Killer/Zodiac_sample.mp4` (72 s). Waiting for the user's feedback on the style.

## Quality bar (user, 2026-12-14: applies from case 002 on; leave the case 001 video as it is)
Professional, attractive editing with proper effects, animation and clear explanation.
- No long runs of plain text slides (case 001 was about half text). Use an evidence board, pinned photos, animated icons, moving maps, reconstructions.
- Camera moves (slow zoom and pan, layered depth), varied transitions.
- Richer reconstructions (night light, headlights, rain, shadows), never with drawn faces.
- Sound effects (typewriter, shutter, paper, phone) and music that builds at tense moments.
- Subtitles with key words highlighted.
- Look at stills of every scene before the full render.

## Overnight queue (user, 2026-12-14)
Make cases 002, 003, 004, 005 one after another, about 20 minutes each.

## Voice limits
- Free tier: 10 requests a day per TTS model. Use one TTS model for a whole video (`TTS_MODEL` for `voice.py`).
- Do not rotate several API keys or accounts to get past the limit.
- `voice.py` times lines from the pauses (`align.py`), no extra request needed.
- Full-length pipeline: `story_<nnn>.py`, `engine.js`, `build_v2.py` (case 001 version: copy and adapt).

## Standing requirements (user, 2026-12-14)
- Top-notch animation, motion graphics, edits and effects; very attractive. Best possible output. If an asset is needed that you cannot get, tell the user and they will supply photos.
- Every video ships with an SEO pack (`SEO_YouTube_Facebook.txt` in the case folder: titles, description with chapter timestamps, tags, hashtags, pinned comment, Facebook caption, credits) and a `thumbnail.jpg`. Do this without being asked.

## Current pipeline (case 002 onward): use this, the older Tools section is for case 001
1. `story_<nnn>.py` (scenes + narration; also OUT, MAPS, KEYS, FALLBACK). Copy story_002.py as the model.
2. Source captures: `capture.py URL "exact phrase" <case>/video/sources/<name>`. On BBC pages the boxes come out one line low; subtract 26 from y and check a still.
3. Photos: `find_photos.py <case>/video/extra name="query"` (Commons; records credits.txt). Check that each photo matches its caption. Maps: copy map_002.py.
4. Voice: `TTS_MODEL=<one model> python3 build2.py <nnn> voice` (6 parts of 400-700 words is about 20 minutes).
5. Check every scene: `build2.py <nnn> stills` then `sheet2.py <nnn> out.jpg 1 2 ...`; key moments with `peek.py`.
6. Render: `build2.py <nnn> render N` (two in parallel, about 2-3 hours), then `build2.py <nnn> join`.
7. Effects in `engine2.js`: night scenes (`mode` prowl, room, chase, gunhand, stakeout, ride), `shots=[[line, seconds]]`, `blood=True` (red splash and splash transition; only for documented killings), `sfx=[["ring", 0.3]]`.
8. Sounds: files in `_studio/sfx/<kind>.wav` replace the synthesised effect (real gunshot and door are there).
9. Upload pack: `SEO_YouTube_Facebook.txt` and `thumbnail.jpg` in the case folder.

## SEO file format (user rule)
The Facebook and YouTube SEO pack is always a plain `.txt` file (`SEO_YouTube_Facebook.txt`), never `.md`. No markdown symbols inside it.

## State on 2026-12-15, about 01:30 (cases 002 to 005)
- 002: rendering (engine2.js, scenery.js, render2.html). 003: queued after 002 (engine3/scenery3/render3, story_003 PAGE). 004: queued after 003 (engine4/scenery4/render4); section 5 voice waits for the voice limit to reset. 005: script, thumbnail, SEO ready; voice runs automatically after 004 section 5; then draw stills, check, render with build2.py 005 render, then join, then add chapter times to its SEO file (same for 004 chapters 7 and 8).
- Tools: level.py evens narration loudness before rendering. Verify every new voice file is complete by transcribing it with a Gemini text model; a TTS model can cut off early and still report success.
- While a render is queued or running, do not edit the engine, scenery or story files it uses; copy to the next number instead.

## Video length (user rule, 2026-12-15)
- No video needs to be made longer to hit a target. The videos are there to give information: let the facts decide the length, and do not pad. This replaces the 20 to 23 minute target.

## State on 2026-12-15, 07:25
- Cases 001 to 005: final videos done. 002 to 005 each have thumbnail.jpg and SEO_YouTube_Facebook.txt. Next case to make: 006 (Richard Ramirez).
- This replaces the earlier 01:30 state note.
- Join: build2.py join now runs bin/flatten (flatten.swift) so the final file has one continuous video and audio track. Case 001 was joined before this step existed.

## Page name and variety (user, 2026-12-15)
- The page is called **Midnight Signal**. Every video ends with the closing card (scene `outro`, built into `build3.py` / `engine6.js`).
- Do not repeat the same background or the same card style again and again: scenes get different grades, moves, effects, board styles and transitions automatically (`assignVariety` in `engine6.js`). New scene types must follow this.
- The user renders on a second PC and does not re-watch: `render_all.py` runs `verify.py` at the end of every case. A case is done only when it says `VERIFY OK`.
- Mac join tools cannot join files from different encoders (frames got lost in 002). `bin/join` is now `concat` (decodes and re-encodes), `bin/flatten` just copies.
