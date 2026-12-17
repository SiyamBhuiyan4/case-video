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

## Hook and 2.5D editing rules (user, 2026-12-16): STRICT, every video from now on
The goal: viewers are hooked in the first seconds and stay to the end. Follow these steps in order for every case.
Everything marked (auto) is already built into `build3.py` / `engine6.js` / `build2.py`: do not remove it.

### Step 1. Before writing: find the hook
1. Find the single most shocking TRUE moment or quote of the case (from a source, with the publisher's name). It goes first, before any background.
2. Write the question the video answers ("Who was he?", "How did a church president hide 10 murders?"). Thumbnail, title and the first 10 seconds must ask the same question.
3. Write one promise line for the opening: "By the end of this video you will see ..." (a real thing the video shows later).

### Step 2. Script rules (story_<nnn>.py)
4. Strongest moment first, then the promise, then the story from the start.
5. Every chapter ends on an open question or a cliffhanger line ("They had already spoken to him. They let him go."). Never end a chapter on a calm summary.
6. Once per video, let the viewer play detective: show 2 or 3 suspects or clues, ask "Who would you arrest?", answer it minutes later. Ask for comments.
7. A clue board that grows: each new clue is added to the same board through the video (planned for the board scenes).
8. Nothing on screen stays the same for more than 3 to 5 seconds: a new picture, a zoom, a highlight or a sound.

### Step 3. Pictures: 2.5D for every photo
9. All photos are shown in 2.5D (auto): the photo is cut into depth layers and the camera moves past them at different speeds.
   Run `python3 _studio/depth.py <case>` after adding photos. It writes `<case>/video/depth/<key>.png`. A photo without a depth map is shown flat, so never skip this.
   Setup for depth.py: `pip install onnxruntime pillow numpy huggingface_hub` (Intel Mac: Python 3.11 and `onnxruntime<1.20`). The model is in `_studio/models/` (downloads itself if missing).
10. Photo scenes with a depth map are shown full screen in 2.5D two times out of three (auto). Night scenes use the sharp 2.5D photo (auto).
11. Real faces from source photos may be shown; never draw or generate a face (unchanged rule).

### Step 4. Editing (auto, already in the engine)
12. Teaser montage before the opening: 9 of the strongest photos in hard 0.5 s cuts with flashes, then the case name on black ("A MIDNIGHT SIGNAL CASE FILE"). Choose the photos with `MONTAGE = [...]` in the story file; otherwise the 2.5D photos are used.
13. Opening hook card from a real source (hooks3.py), with a spoken hook line where possible (video/full/hook.txt).
14. "UP NEXT" cliffhanger card at the end of every chapter except the last.
15. Punch lines (big text, chapter titles, UP NEXT): the music drops out for about one second, then a deep hit.
16. Jump zoom: in every scene longer than 7 seconds the picture punches in a little every 4 seconds.
17. Word-by-word subtitles: the word being spoken gets a red box, key words are gold.
18. A night scene whose date has a time ("AROUND 9:55 PM") shows a running clock in the corner.
19. Midnight Signal closing card at the end (unchanged). Variety rules (unchanged): no background, card style or transition twice in a row.

### Step 5. Real sound
20. Real recordings beat synthesised ones. `python3 _studio/get_real_audio.py` fetches free recordings (night air, siren, phone, typewriter, clock, rain, wind ...) from Wikimedia Commons into `_studio/sfx/`, with source and licence in `_studio/sfx/credits.txt`.
21. A case can have its own recordings in `<case>/video/sfx/<kind>.wav`. Each case folder has `video/REAL_AUDIO_NOTES.txt`: what real audio of that case exists and whether it may be used.
22. Never use audio from news channels, documentaries, podcasts or audiobooks (copyright claims and strikes). Only public domain or freely licensed recordings, credited in the description.

### Step 6. Check, then render
23. `python3 _studio/build3.py <case> stills` and look at every still. Look at a few frames of a 2.5D scene with `build3.py <case> peek <chapter> <seconds...>`: no torn edges, no double images.
24. Render with `python3 _studio/render_all.py <case>` (see README.md). A case is done only when it prints `VERIFY OK`.

### Step 5b. Confessions and quotes as a phone call (user, 2026-12-16)
25. Real recordings first: for every case, search for a real recording of the confession or of the killer speaking (Wikimedia Commons, Internet Archive, FBI Vault, court or police releases). Save it in `<case>/video/sfx/` only if it is public domain or freely licensed for commercial use (not NC, not ND), and write source and licence in `video/REAL_AUDIO_NOTES.txt`. News, documentary and podcast copies are never used.
26. When no usable recording exists, use the call style: a scene `S("call", who="<who said it>", when="<to whom, when>", bg=...)` whose lines are the exact words from the record (court record, statement, letter, quoted interview), never invented or changed. The words are spoken in a second voice (`CALL_VOICE`, default Algenib) in the same TTS request as the narrator, and only those lines get a telephone sound (pickup click, 300-3400 Hz, line hiss, hang-up tone).
27. The call screen always shows "RE-ENACTED · WORDS FROM THE RECORD" and never shows a face. The narrator says before it who said the words and where. Never make it sound like a real recording of the person; never imitate the real person's voice.
28. At most two or three call scenes per video, for the strongest words (a confession, a taunt, a threat).

### Step 7. Edit style 2 (user, 2026-12-17): STRICT from case 006 on. Studied from 11 reference documentaries the user chose.
Put `STYLE = 2` in the story file. All of this is then automatic in `engine6.js` / `build3.py` / `build2.py`; cases 001-005 have no STYLE and keep their look.
29. Pace: inside a scene the picture cuts to a new framing (wide, medium, close, detail) every 1.9 s in the first 75 s of the video and every 2.7 s after that. A slow push runs inside every cut. Never leave one framing on screen longer than 3 s. Use `bgs=[...]` on a scene to cut between several photos of the SAME place.
30. Opening template (first 10 s of the story): focus pull from blur to sharp, a date chip typed top left ("31 AUG 1985"), the place typed bottom left, then the person: name tag with age. Night scenes do this automatically from `date=`, `place=` (or the first `cap`) and the other `cap` lines ("Peter Pan, 66, is killed" becomes a red name tag with "66 YEARS OLD · IS KILLED").
31. A time in the date ("AROUND 7:45 AM") shows as a green digital clock that keeps running.
32. People: a full-screen 2.5D photo with `name="..."` puts the name in huge letters BEHIND the person (between the depth layers). Add `tag="Real photo · who, when"` (shown top right) and a name tag from `side=[name, age, ...]`. For tall photos set `FOCUS = {"key": 0.27}` in the story so the face stays in frame (0 = top of the photo).
33. Proof on screen: `S("headline", pub=, date=, title=<the real headline word for word, copied from the captured page title>, mark=[words to mark yellow], img=<optional real photo>, who=)`. Source captures now get a yellow marker sweep instead of a red underline. Never type a headline from memory: copy it from `video/sources/<name>.json` "title" or the page itself.
34. Key word pop: `word=["ONE FINGERPRINT", <line index>]` shows a big yellow word over the picture for about 2 s. At most one per scene and only on photo or night scenes, about one per chapter.
35. Numbers: counter items can have a format, e.g. `[1.8, "the cost of the trial", {"pre": "$", "suf": "M", "dec": 1}]`.
36. Transitions between scenes: light leak (orange or red), whip pan, zoom, glitch. Inside a scene: hard cuts only. A whoosh on about one cut in four, never on every cut.
37. Place photos are recent photos: give them `tag="<place> today"` so nobody thinks they are from the time of the crime. A satellite photo that is mostly sea is not a good background: use a drawn one (`gen:city`, `gen:highway`, `gen:fog`) instead.
38. Maps (style 2): dark night grade; satellite tiles with no data are made see-through so they never show as black blocks.
39. Sound: the music bed never drops to silence under the voice (a soft high pad on top of the low chord). Punch-line silences still happen.
40. Not allowed, even though the reference videos use it: AI-generated footage of people (faces). Use real photos in 2.5D, empty places, documents and maps instead.
41. Check: `build3.py <case> stills` for every chapter and look at every still; `build3.py <case> peek <chapter> <seconds...>` for a 2.5D person, a map flight and a transition.
42. Two versions for the owner to compare (case 006 first): `render_all.py <case>` makes the 2.5D video, `render_all.py <case> --2d` makes the 2D one (`<name>_2D.mp4`, its chapters in `video/v3_2d/`). Same edit, the only change is flat photos. When the owner picks one, use that for the next cases.
43. New map places: after `maptiles.py` makes the mosaics, run `python3 clean_maps.py <file names>` so the style 2 map hides blank, flat and smeared satellite tiles (`maps/mask/*.png`, tiny files). Check one map frame with `peek`.
44. NO SILENT START (user, 2026-12-17): the voice must start within the first second. Every style 2 case needs `video/full/hook.txt` (2 to 3 short lines, about 12 to 15 s, only facts already in the story) recorded with `python3 voice.py ../<case>/video/full hook` (one TTS request). `build3.py` then starts it 0.4 s into the video over the montage, and the quote card only lasts until it ends. Check with peek: `ch1.wav` must have voice from about 0.4 s.
45. Real footage (user, 2026-12-17: "video with voice is best"): `(S("clip", file="clips/<name>.mp4", start=<s>, dur=<s>, said="<exact words spoken in that part>", who="<speaker, place, year>", tag="<source · licence>"), ["<narration line that introduces it>"])`. The narrator line plays over the frozen first frame with a REAL FOOTAGE card, then the clip plays with its OWN sound (gap made in the voice track automatically) and `said` as subtitles. Only footage that is free to reuse (US federal works such as FBI releases, public domain, CC BY / CC BY-SA), never news broadcasts, documentaries or YouTube re-uploads. Keep clips short (4 to 25 s). `build3.py` cuts the frames into `video/clipframes/` (needs ffmpeg). Audio-only recordings (.mp3/.wav/.m4a/.ogg/.flac) work the same way with `bg=<photo key>`: the photo, a REAL RECORDING card and a live waveform of the real sound.
