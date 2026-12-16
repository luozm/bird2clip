# Trials

Every real run, and everything noticed, including what turned out to be nothing. Never delete an
entry; write a re-check beneath the entry it re-checks. Heading: `date · version · camera · material · asked`,
the version being what the run builds on (`after v0.2.0`).
No places, names or file paths.

## 2026-11 · first build · Sony A7 V · 4K 60p video, perched owl, handheld · steady, gentle colour, muted

- ffmpeg's tripod stabilizer was too slow on 4K and slipped once at about 2 s; replaced by `lock.py`.
- A hand-made fix landed one frame off: `look.py --at` returns the next frame.
- Gentle colour lift approved on a flat, overcast clip.

## 2026-11 · first build · Sony A7 V · RAW bursts, kite flight, landing, perched · clips from bursts

- A joined montage: "the transition is not good enough". Now separate clips, arranged in the posting app.
- 1080-wide looked small; a 1440x1920 master was made from the same frames.
- The landing's slower stretch (camera fell to ~12 fps) looked choppy; RIFE fixed it, where minterpolate ghosted wings.
- Perched clips at 5 fps smoothed to 30 fps with RIFE: "the result looks great".
- One burst was wrongly put in frame mode; the land-only cross-check corrected it.

## 2026-12 · standalone bursts · Sony A7 V, Nikon Z50 II, Canon R8 · RAW bursts, flight, landing, perched · same clips without the other app

- Old and new side by side on a landing, a flight, a perched bird and plain sky: same frames, same follow modes, pictures alike.
- The perched bird sits about 9 % larger in its frame (the detector's box is narrower).
- Canon 40 fps bursts had been read as 30 fps and lost a quarter of their frames; fixed.
- Species names on the sheet were the agent's to read; a few of the old records' names were wrong.
- Fuji and OM samples carry no sub-second time, so bursts from them cannot be listed yet.
- One short perched export took 7 s where it took 4 s: the detector's own start.
- First install here: 11 s for the packages on a fast line, then the model. Not tested: a machine without uv or Python.

## 2026-12 · ffmpeg-skill copied in · Sony A7 V · RAW burst, landing · the whole chain with the installed copy blocked

- Export, follow, RIFE fill, lock, grade, mute, check, look: every clip and sheet identical to the installed copy's.
- `audio.py --mute` refuses a clip with no sound, which every burst and slow-motion clip is; SKILL.md now says to copy it.

## 2026-12 · 9:16 · Sony A7 V · RAW bursts, flight, landing, perched · 1080x1920 from the same bursts

- Bird whole in every frame of all three; shape checks pass.
- The landing is jerkier than in 3:4 (worst background jerk 41 px against 14), probably because
  spread wings nearly fill the narrower window (not checked). Flight and perched are as steady as in 3:4.

## 2026-12 · dark bird · Sony A7 V · RAW burst, landing · open the bird's shadows, not the whole frame

- RAW: LibRaw 0.22.1 refuses the compressed file; macOS wrote no usable picture. darktable 5.6.2 and
  RawTherapee 5.13 were downloaded but not run.
- Instead, on the clip's own frames (from the camera JPEGs): the detector's outline as a soft mask, dark
  tones only. Outline found in 62/62 frames, 8-16 s. Bird's median tone 36 -> 54 of 255, outside the mask unchanged.
- A wide, gentle curve gave a light halo at the stronger setting; a tight mask and a curve that acts
  on the darkest tones only showed none (by eye, two frames).
- The same curve on the whole frame made dark trees hazy. Flicker not seen in the numbers: the bird's median moved
  1.9 a frame against 2.1 before. Not yet watched.

### Re-check, 2026-12 · built as shadows.py · Sony A7 V and Canon R8 · landing, flight, perched, plain sky

- Outline found in every frame of five clips; 4-13 s each. Bird's median up 13-21 levels; outside it the
  average changed by less than 1 level (encoding noise).
- First build brightened full-range clips (those straight from follow.py) all over; caught by measuring, fixed.
- Bird lost for 11 frames: the lift fades out and in. No bird at all: refused. Sound is kept.
- Slight colour speckle in the blackest flight feathers. Not yet watched playing.

### Re-check, 2026-12 · RAW against the camera JPEG · Sony A7 V · one landing frame, one flight frame

- Adobe DNG Converter 19.0: about 0.5-1.5 s a frame; LibRaw 0.22.1 reads its DNG (3 s); denoise 11 s.
- Both tone-matched to the JPEG and lifted the same way. Our first match turned the bird blue (fitted on
  sky); redone with the camera's own matrix and brightness only.
- No more feather detail in the RAW at 1440 wide. Its shadows have less colour speckle than the JPEG's, but it
  is noisier in sky (fine contrast 1.5 against 0.8) and our denoise smeared the feathers.
- Adobe's or Sony's own rendering was not tried; only this simple one.

### Re-check, 2026-12 · against the photographer's Lightroom edit of one landing frame · "yours is worse a lot"

- Right. The RAW check above was too crude to judge RAW by; its "no more feather detail" does not stand.
- The lift was the main fault: it raised blacks most, so the bird went flat and grey. Lightroom's bird is hardly brighter
  (median 49 against 44) but its blacks stay down (15 against 25) and its feather texture is stronger (9.7).
- Base lifted with the blacks held, local contrast raised, gated by tone: median 50, blacks 23, texture 10.7 on the
  JPEG (part of it noise) and 7.9 on the RAW with the RawNIND Bayer model (GPL-3.0), 8.9 with 35 % of the JPEG's texture back.
- RawNIND: 12 tiles (2800x2000 px) in 1 s on the GPU, checked against the CPU on one tile. Background as clean as Lightroom's by eye.
- Still behind Lightroom: fine feather lines, depth of black, a thin rim on some edges. One frame; not yet in shadows.py.

### Re-check, 2026-12 · RAW developed automatically, the whole burst · Sony A7 V, Nikon Z50 II · landing, plain sky, osprey

- bursts.py export --develop: landing 51 frames in 4.3 min (outline 35 s, Adobe DNG Converter 10 s,
  denoise and develop 3.3 min), at most 7.2 GB of memory. The photo folder untouched.
- Against the Lightroom edit at delivery size: close by eye; bird tones 8/44/114 against 12/47/121
  (2/50/95 %). Lightroom still crisper in fine feather lines at 1:1.
- Over the clip: the bird's brightness steps 0.7 a frame (median), 4.9 at most; outside the bird the
  difference from the plain clip moves 0.5 at most. Follow, fill, grade and check as before.
- First runs: a wing left out of the outline in 2 frames (16-level jumps), grey grass and a cyan
  blown sky, and the Mac swapping; each fixed and re-measured (lessons.md).
- Canon R8 not run: the network drive dropped out twice. Watched by the photographer: not yet.

## 2026-12 · shape and slow motion · Sony A7 V · RAW burst, landing · "why 3:4 instead of 4:3?"; slow here or in the app?

- 4:3 (1920x1440): bird whole 62/62, background jerk 2.3/7.5 px against 3.3/13.3 in 3:4. Now the default for wide action.
- Slowed 2x with RIFE: 62 real + 61 made frames; six made frames on the fastest wingbeat read as photos.
- Against yesterday's slow clip from the camera JPEGs: the same RIFE slow-down (every other frame real, the
  others made, not blended). 34 MB against 13 MB at the same CRF 14: 4.3x more grain in plain background.

## 2026-12 · broken made frames · Sony A7 V · six RAW flight bursts, 2x slow · "some frames jump: fix or cut"

- Shot times: every slowing came at a burst's end (full buffer): 30 fps fell to about 14 for the last
  0.5 to 0.9 s in 3 of 71 bursts. Now flagged in the list wherever it falls.
- By eye at full size, 19 of 308 made frames in five flight clips were broken (blobs where a wing turns
  over, loose feet, see-through wings); the clip that slowed at its end had broken made frames all
  through its last 0.5 s.
- judge.py (made backward, compared): held 9 of the 19 and 11 others; cut that clip to its frames on
  time (0..46 of 62, the same cut made by hand); kept the landing's eleven made frames, which look right.
  About 0.3 s per made frame on top of RIFE.
- The delivered clips were fixed by hand before the judge existed (13 frames held, one clip cut).
  Watched by the photographer: not yet.

## 2026-12 · lift as an ellipse, detail back · Sony A7 V · six RAW flight bursts · "the surrounding looks strange"; "not as clear as the burst"

- The outline lift left a pale rim and a cut-out look against trees. Now a soft ellipse around the bird:
  no edge to see; the bird's darkest tones as before (darkest 5 % of the frame: 1.0, 0.9, 7.5 against 1.0, 0.9, 8.0).
- On one frame, fine detail (1-px band, of 255) on the pale wing: camera JPEG 4.7, the delivered clip 3.2,
  now 5.5; grain in the trees 0.23 before, 0.29 now (4.3 without the focus gate).
- Without the denoiser (LibRaw's demosaic, all else the same): crisper fine lines, visible grain in trees,
  sky and the lifted wing; 41 MB against 7.6 MB for the same 3 s. Left for the photographer to judge by eye.
- Six clips rebuilt; checks pass; the judge held 0 to 7 frames each and cut one clip where the camera slowed.
  Watched by the photographer: not yet.

## 2026-12 · dark wings opened · Sony A7 V · six RAW flight bursts · "why some frames still too dark for the bird wings?"

- Lift floor 0.012 (was 0.05), amount chosen per burst for the bird's dark tones at 45 of 255; grade saturation only.
- Amounts chosen: 3.4, 2.0, 3.7, 1.7, 2.2, 4.2 (most for the backlit and the glide against cloud).
- Bird's darkest 10 % / middle on seven frames per clip, delivered clip, before → now: crushed to 0-1 of 255 in
  clips 1, 3, 5, 6 before, 14-42 now; middles 37-78. Clips 2 and 4, less dark to start: 15-48 → 18-58.
- Checks pass on all six; the judge held 0 to 6 frames per clip and cut clip 2 where the camera slowed.
- The landing burst (against trees, 11 missed frames, camera slowed for its last 0.68 s): lift 1.7; the judge
  held none and kept the slowed end, as the eye did before. Checks pass.
  Watched by the photographer: "Good".

## 2026-12 · make.py (one command per clip) · Sony A7 V · RAW bursts and 4K video: landing, perched 5 fps, flight, owl · "one burst job, fewer tokens"

- The same burst job (a one-burst folder, the landing; developed, 4:3, 1440, muted) run headless twice
  on the same model (Opus 5.5), the skill before and after: 34 model calls → 10, 9 images → 4, 13.6 → 6.2 min.
  Read from the conversation 2.65 M → 0.52 M tokens, written 86 k → 45 k, output 13.7 k → 4.4 k
  (API price equivalent $1.50 → $0.55).
- Before, the most went on images (9 calls, 0.78 M read) and on commands outside the scripts (8 calls).
  After: one bursts sheet, one make.py sheet, two frames opened at full size where the sheet showed a
  smeared tail at touchdown (the same frames the old run pointed at).
- Same frames as today's chain, decoded frame by frame, and the same check rows: landing (developed,
  11 missed frames made, camera slowed at the end) 62/62, also against the old session's own clip;
  perched 5 fps to 30 fps (camera JPEGs) 55/55; flight developed and slowed 2x 37/37, the judge held the
  same 2 made frames; flight from camera JPEGs with the dark bird opened 22/22; owl video locked 720/720.
- The owl: the detector found no bird in the first frame, even at full size and confidence 0.05 (a
  camouflaged owl among moss). make.py now stops and writes the frame with source pixels marked; one look
  gave `--bird`. At 1440x1920 the 4K frame left the lock 240 px of room up and down: 58 frames past the
  edge, a 12 px slip at 1.7 s. make.py falls back to 1080x1440: PASS, largest jump 4.5 px, drift 4.0 px.
- make.py takes as long as the steps it runs (landing 5.3 min, most of it developing); the sheet adds
  about 15 s (the detector on the finished clip). Watched by the photographer: not yet.

## 2026-12 · make.py on three models · Sony A7 V · RAW burst, landing; 4K owl video · "can Sonnet or Haiku do the same?"

- The same two requests headless, effort high, on Opus 5.5, Sonnet 5.5 and Haiku 5.5. Every clip came out:
  the landing identical on all three (62/62 frames, the same as the steps by hand); the owl locked on all
  three (PASS, largest jump 4.5 px, drift 4.1-4.2 px).
- Landing: model calls 10 / 6 / 7, images 4 / 2 / 2, read 488 k / 265 k / 323 k tokens, output 2.9 k / 2.1 k / 3.5 k.
  Owl: calls 8 / 7 / 7, images 2 each, read 379 k / 327 k / 336 k. About 4-6 min each, nearly all of it make.py.
- The owl: all three read the marked frame and gave `--bird` within 7 px across and 16 px up and down of
  each other (and of the eye's 1860,1230); windows 1318-1324, 514-530.
- Only Opus flagged the smeared tail at touchdown on the sheet (frame 42, judge 0.032) and opened it at full
  size; Sonnet and Haiku said every made frame read as a photo. The judge kept it either way.
- Slips in the replies: Haiku said 40 real frames (51); Sonnet called the worst background jerk a limit.
  All named the species and chose flying for the landing; none asked a question the request had answered.

## 2026-12 · guidance in the chat · Sony A7 V · RAW bursts, landing and perched · "a new user who only knows the skill"

- Headless on Sonnet, effort high, asking nothing beyond Bird2Clip's own rules. "I just installed
  Bird2Clip. What do I do now?" in English and in Chinese: both gave the first-time message (one folder
  or a video, drag it in or copy its path, Allow on the pop-ups), the Chinese one in plain Chinese.
- A folder with two bursts, then "OK" in a new turn: the proposal named both, the time each takes and
  where the clips go; both clips made, the report in plain words with one thing to watch (the folded
  wing at the landing). 11 model calls, 3 images over the two turns.
- Without the rules, the second turn's tools are refused: the skill's `allowed-tools` lasts one turn.
  `open -R` (show the clip) was refused too, so it is now in the rules.
- A Chinese request about a folder outside the work folder: Claude listed it before loading the skill,
  was refused, and answered with developer advice (copy the files, `/add-dir`), reading "Kites" as a
  toy. With the photos' folder as the work folder it went straight to the proposal. The guide now says
  to choose that folder; the skill's description has Chinese words for its jobs.

## 2026-12 · a new user's whole path, reviewed · Sony A7 V · RAW bursts, landing and perched · "will a new user always know what to do?"

- Walked from the guide to a posted clip. Gaps found and fixed: the guide told users to drag photos
  into a new folder (on one disk that moves the originals); Homebrew's Terminal step had no steps (the
  password that shows nothing, the developer-tools pop-up, its "Next steps"); the first check ran
  `python3`, which pops up Apple's installer on a new Mac; the user never saw the sheet Claude chose
  from; upright bursts fail with no warning on the guide; Canon was offered developed (untested).
- Picking by one photo: `bursts.py list --with` found the two bursts of two photos among 2077 files in
  3 s; make.py from one photo gave the same 55 frames as from the folder with --first/--last.
- Headless on Sonnet: "I just installed Bird2Clip" gave the three ways to show bursts and the one
  question about fewer pop-ups. Two photo paths, then "OK, camera JPEGs, no to the question": the sheet
  opened in Preview, both clips made and reported in plain words, the folder opened. 10 model calls,
  3 images. Its first bursts command had `mkdir &&` in front (asks once); the reports came together at
  the end, not as each clip finished.
- Re-checked from the install message itself, not "what now?": on Sonnet, "Install Bird2Clip from …"
  (a local copy) installed it, ran the check, and ended with the first-time message, unasked; the same
  in Chinese with the Chinese install line (帮我安装 Bird2Clip：…), all in Chinese. The guide's copy
  button now copies the line in the page's language.

## 2026-12 · progress page · Sony A7 V · RAW burst, landing; 4K owl video, trimmed · "a progress bar for the minutes-long wait?"

- make.py keeps a page up to date (each step, a bar, about how long is left; then a still, the clip's
  length and shape, and a link) and sends a Mac notification when a clip is ready; no model calls.
- Landing, developed: the count of developed photos drives the bar (20/51 at 2:06, "about 5 min
  left"); steps took 3 s, 4:25, 16 s, 27 s, 4 s, 8 s against estimates of 4 s, 4:50, 28 s, 21 s, 9 s,
  21 s. The clip's frames are the same as before.
- The Chinese page (`--lang zh`) for a trimmed owl video; a stopped clip shows "停了，Claude 会在对话里
  说明怎么办" without the technical reason.
- Found on the way: a trimmed video could not be held still, since lock.py will not write beside its
  source and the cut lay in the same folder. The cut now has a folder of its own.

## 2026-12 · dark bird on camera JPEGs · Sony A7 V · RAW bursts, landing and a flight against sky; 4K owl video · "the bird is too dark without lift, why?"

- The clip came from a test where the user asked for camera JPEGs "so it's quick": the lift was part
  of developing only, so it fell away without a word, and the proposal had promised a brightened bird.
  The bird's darkest tenth: 1 of 255, crushed. And with the old `--dark`, shadows.py still used a fixed
  amount and the gentle grade's contrast after it.
- Now every clip that isn't developed goes through shadows.py, which measures the amount as develop.py
  does, and an opened bird gets saturation alone in the grade. Landing from camera JPEGs: lift 1.7 (the
  same develop.py chose), darkest tenth 1 → 37, against 35 developed; side by side the JPEG and the
  developed bird look alike, feathers showing, no edge. Flight against sky: 48 → 64 against the old
  fixed lift, no halo on the sky. The owl (not dark): left as it is, the same frames as before.
- Re-checked (the photographer: "make user feel control of everything at every step... explicitly say
  so and user can turn it off"): every look-changing step is now a setting listed in the proposal and
  named in the report's `Settings:` line, each switchable (`--denoise`, `--lift`, `--saturation`,
  `--contrast`, `--colour off`, `--fill off`, `--smooth off`, `--judge off`). Defaults give the same
  frames as before (landing from camera JPEGs, owl video). Noise reduction on a perched burst, fine
  detail on the bird (1-px band): stronger 2.80, normal 3.71, lighter 5.06; the background 0.15 in all
  three (camera JPEG: 0.52).


## 2026-12 · front-page hero rebuilt · Sony A7 V · RAW flight burst against sky; 4K owl video · "why the clip shown in README is too low quality? ... I didn't notice the dark lift"

- The old kite tile was a clip made from camera JPEGs before the lift existed: the bird's darkest tenth
  6-14 of 255, middle 10-26 (seven frames). Rebuilt by make.py, developed: lift 3.4, darkest tenth
  23-50, middle 37-82; orange tail and grey wings show. The owl: not dark, left as it is, now graded.
- The old tiles went through four lossy encodes (540 px at CRF 27, joined at 24, © at 21, WebP q85 at
  360x480, 12-15 fps) and are shown 360 px wide, so a 2x screen doubled them. Now one encode from the
  masters: kite 720x960 at 30 fps, 2.6 MB (was 0.5); owl 540x720 at 12 fps, 9.4 MB (was 2.8; 720x960
  at q80 came to 23 MB). Guide videos 720x960, CRF 24: 0.7 and 6.8 MB.
- ffmpeg's and img2webp's animation encoders (even all key frames) left a patchwork of 16 px blocks
  in the blurred sky; each frame by cwebp, joined by webpmux: none.
- The guide's followed clip is the same burst, rebuilt too. Watched by the photographer: "good".

## 2026-12 · after v0.1.0 · Sony A7 V · 4K 60p video, a flock of sanderlings, the camera panning along it · place and time removed, muted

- The source carried 17 date fields and no location; the clip carries neither (exiftool, embedded
  data included), keeps its BT.709 labels and has no sound track.
- Held still, the lock slipped (jumps up to 380 px): the camera pans along the flock. The error
  offered another reference time or a shorter span, not following. Followed instead: scene mode,
  bird whole 120/120, background jerk 1.7/4.8 px; 2 s in 63 s.
- On the sheet the crops pass from one bird to another as the camera pans.

## 2026-12 · v0.2.0 · Sony A7 V, Nikon Z50 II · outside tester's first install, a second account on a Mac; 2 RAW bursts, 2 videos · six clips

- Install message to ready: 9 min, plus 4 min for the Adobe DNG Converter. Her Claude read the
  GitHub pages through a helper; the harness marked setup.md's text on permission rules as
  instruction-shaped, and a plain look-around command was then refused by the safety classifier.
  It did not run the README's line: it downloaded to a temporary folder, read SKILL.md, setup.md
  and both install scripts, searched every script for network calls, then copied the files in.
- Homebrew belonged to the other account. The setup check still said it was ready; installing
  failed (not writable), then Homebrew was too old for the macOS version and git refused its
  folder. Fixed with an ownership change the user typed, a git safe-directory entry and an update.
  The other account's name, shown in the chat, confused the user.
- Homebrew's current ffmpeg has no drawtext: look.py sheets carry no time stamps.
- Landing burst, Sony RAW: "it looks good"; the tail is soft and see-through at about 1.4 s and the
  judge held nothing. Said about 6 min, took 7.2.
- Owl video: no bird found against moss at 0 s; a marked point worked; 1440 fell back to 1080.
  Said about 4 min, took 5.3.
- Osprey flight burst, Nikon RAW, 10 fps: followed in frame mode over plain sky, "jerky", "the
  moving trajectory is nonsense". By hand, outside what the skill offers: smoothing to 30 fps
  dissolved the wings, and the judge held 6 of 32 made frames, letting broken ones through; a
  hand-marked, head-centred version still shifts near the photo's edges. The report said the bird
  was whole in 17/17 frames though the photo's edge cuts it in some. Leaving out one photo needed a
  copied folder.
- Sanderlings video, a panned flock: neither held nor followed fits; made by hand.
- The user closed the progress page after the first clip and never saw the later ones; was unsure
  whether to call the skill again for each clip; could not find the changed versions in the folder;
  and saw previews open without being told why.
- About 10.6 M tokens read over 89 model calls for the six clips.
- Re-checked with the owner from the session and run logs:
  - Osprey: follow.py measured the failure, and the report's one line hid it. The window, at its
    largest (3960x2970 of 5568x3712), sat at the photo's edge in 9 of 17 frames; the bird was 363 px
    off centre (median), against the landing's 67 px and 0 frames. The head crossed about 65 % of the
    photo's width and 53 % of its height; the window could move 29 % and 20 %. The photo's edge, not
    the plain sky, kept the bird from being held in place.
  - "Bird whole" asks whether the box is inside the window; a box cut short by the photo's edge counts.
  - Landing: the see-through tail is made frames 41 and 42, judged 0.043 and 0.033 (the two highest
    of the eleven, under the 0.06 floor).
  - Osprey smoothed to 30 fps: the made frames' median was 0.085, so three times it held nothing;
    the 0.12 line held the 6.
  - Time: developing ran 6.0 s a frame, as the rule says; the estimate left out the rest (export
    31 s, follow 21 s, fill 54 s, check 13 s). The owl spent 1:45 on 1440 before 1080, and 1:25 checking.
  - A burst sheet with one burst is 1530x168: two 150 px crops, the rest white. That is what opened.
  - Read per call: 43 k before anything, 90 k once installed (what Claude read to vet the install),
    then 15-25 k more per clip, 183 k by the fourth; 8-12 calls and 2-4 images a clip. SKILL.md was
    loaded four times: the user typed /bird2clip three times.
  - Asked later, the user did not remember being shown settings: "Here's what I suggest", the
    choices in brackets, did not read as something to change.
- Re-checked on the phone app (Remote Control), a command printing a line a second for 20 s: in the
  foreground only the command showed; run in the background, its task opened with no output.

## 2026-12 · after v0.2.0 · Sony A7 V · a 4K video and RAW folders · the tools setup.sh installs, against Homebrew's

- setup.sh --install into an empty tools folder (RIFE and the detector borrowed from this Mac): ffmpeg
  9.1, ffprobe and ExifTool 13.65 in 20 s, each matching the SHA-256 its maker publishes; nothing
  asked for a password. The self-test passed with them first on the PATH.
- The 2 s Sony clip made with them is pixel for pixel the one made with Homebrew's ffmpeg 9.1 (PSNR
  infinite): the same follow, bird whole 120/120, background jerk 1.7/4.8 px, in 62 s.
- bursts.py with this ExifTool listed a Sony folder of 124 RAWs as with Homebrew's: bursts of 18, 17
  and 12 frames at 30 fps, none missed.
- Not tried: a Mac with no uv (uv from the tools folder), developing a RAW with this ExifTool, a
  fresh account from the install line on.

## 2026-12 · after v0.2.0 · Sony A7 V · 4K video · setup.sh as it will ship, then a clip from cold

- setup.sh into an empty tools folder (RIFE and the detector already there): the plan asked for
  62 MB with one question; --install took 4 s and then said all was ready.
- With uv's cached environments cleared, as on a first run: the 2 s Sony clip followed the same way
  (bird whole 120/120, background jerk 1.7/4.8 px), with place and time removed, in 85 s.

## 2026-12 · v0.3.0 · Sony A7 V · a fresh account on the owner's Mac, from the install message; a RAW landing burst, a 4K owl video · two clips

- Claude (Sonnet, the app's default) read install.txt, then downloaded the bundle into its scratchpad
  and read setup.sh before running anything ("see what the script does, then decide"), and installed
  from that copy: one extra command, about 10 s. The question came 19 s after the message.
- No password, no developer-tools installer, and no permission prompt at all (the app's mode), so
  the ask's "Choose Allow on the next prompt" pointed at nothing; Claude asked "install them?" in chat
  and waited. The tools (1.8 GB; uv was Homebrew's, on every account's PATH) took 35 s; the
  first-time message followed unasked.
- The question also listed each tool and size, the folder, "no password" and the SHA-256 checks
  (from setup.sh's text), and Adobe DNG Converter for two named cameras, though the check had found
  it and printed no optional line; the first-time message said it again from zh.md's Setup. Claude
  had not read talk.md or zh.md before asking.
- It read SKILL.md from Setup down, as install.txt says, so missed WORK above it: the first burst
  list wrote into the working folder (not writable for this account) and failed; the second went to
  the scratchpad.
- The burst: developed through Adobe DNG Converter, followed, 11 missed frames made; 364 s against
  "about 5 minutes". The video: no bird found at 0 s (a small owl); Claude read the grid, gave the
  bird's position itself and remade without asking or showing it; 1440 fell to 1080; 239 s against
  "about 4 minutes". To look at the video it ran our ffprobe and ffmpeg by their paths; one frame
  grab failed.
- 27 model calls, 5 images.
- The owner: the question's second half is not for a photographer. The DNG lines name cameras,
  don't say how to install it or how to know it worked, and the next question dropped them; when it
  is found, say so first. A new progress page opens for each job, the old ones left open.
  "蜗鸢" read as an odd name; it is the standard Chinese name for the Snail Kite, which this is.
- Corrected afterwards: the bird is a Snail Kite, but 蜗鸢 is no standard name. eBird and 懂鸟 both
  call it 食螺鸢; Claude translated the English word for word, as our zh.md example did (DECISIONS.md).

## 2026-12 · after v0.3.0 · no camera · run.sh and setup.sh with logging stand-ins first on the PATH

- run.sh as shipped: uv ran `python3` and `python` from the PATH to see what they are, and
  installing its own Python ran `install_name_tool`. On a Mac without Apple's developer tools each
  is the stub that pops up their installer; the fresh account above had them, so it could not show.
  With only uv's own Python allowed, the PATH ones were left alone, but `install_name_tool` still ran.
- With a pinned standalone Python (python-build-standalone 3.13.18, matching its published SHA-256)
  given to uv, and uv's own downloads off: `make.py --help` and `bursts.py --help` ran, nothing was
  called.
- uv 0.13.13 alone, installed by setup.sh into an empty folder with Homebrew off the PATH: 14 MB in
  under a second, then ran the scripts.

## 2026-12 · after v0.3.0 · Sony A7 V, Nikon Z50 II · the bundle in an empty home folder, Homebrew off the PATH, stand-ins for the developer-tools stubs · three clips, then uninstall

- setup.sh --install from nothing: uv, Python, ffmpeg, ffprobe, ExifTool, RIFE and the bird finder
  in 23 s, 1.1 GB on disk. tools.txt had said 1.9 GB: du counted uv's environments, which are
  clones of its downloads, twice.
- The Nikon burst developed from the RAW through Adobe DNG Converter: bird whole 18/18, 144 s. The
  Sony landing from camera JPEGs, 11 missed frames made: bird whole 62/62, background jerk 2.3/7.7 px,
  138 s. 3 s of the owl video held still at 1080: lock PASS, largest jump 2.8 px, 97 s.
- From install to the last clip, none of the stand-ins (python3, python, install_name_tool, xcrun,
  cc, clang, git, make) was called, and nothing was written in the home folder outside Bird2Clip's
  folder, the skill and the clips.
- setup.sh --uninstall said 1.1 GB and what stays, and asked; with --yes it removed both folders, and
  the three clips stayed.
- On this Mac, setup.sh --install added Python, ffmpeg, ffprobe, ExifTool and the bird finder's
  packages in 18 s; uv stayed Homebrew's.
- The first burst list printed uv's "Installed 41 packages" line: bursts.py starts the detector
  without -q.

## 2026-12 · after v0.3.0 · Sony A7 V, Nikon Z50 II · what opens Bird2Clip in a new conversation; the question dialog

- The owner: the desktop app shows Claude Code's question dialog.
- New conversations from the command line (`claude -p`, Opus 5.5, the skill installed, the files in
  folders named for no app; the skill allowed, read-only commands allowed in the second round):
  - Any words with the file opened Bird2Clip as the first step: "做成短片" with a RAW, "帮我处理一下"
    with a video, "make a clip from this" with a video; "can you stabilize this" with a video after
    one look at the folder.
  - A file or folder alone: a video and a folder of RAWs opened it after a look; one RAW alone was
    read as a picture three times and Bird2Clip not opened in five steps; the same RAW with "这个"
    opened it. Two more tries could not read outside their own folder and stopped there.
  - A first round had the test folder's name, which holds the skill's name, in every path: all
    opened it. Not counted.
- So the line after install and after each clip: drag the files in and say what you want ("做成短片");
  Bird2Clip need not be named. Not tried: in the desktop app itself, on Sonnet, on a Pro plan.

## 2026-12 · after v0.3.0 · Sony A7 V, Nikon Z50 II · the box's centre or the body's, to follow

- The landing (51 frames, 30 fps) and the osprey (18 frames, 10 fps), camera JPEGs, YOLO11's mask
  for the bird in every frame. How far each point strays from an even path, frame to frame, as a
  share of the box's diagonal (median; worst tenth): osprey box 57 % (96), mask centre 48 % (73),
  thickest part 49 % (75); landing 5.2 % (11.6), 4.6 % (11.1), 5.4 % (13.8). In the photo's own
  coordinates, so the camera's shake is in all three.
- So follow the mask's centre: steadier on the osprey, no worse on the landing (lessons.md).

## 2026-12 · after v0.3.0 · Nikon Z50 II · a RAW flight burst, asked in Chinese by a headless Claude (Sonnet) with the skill · one clip, the bird named through names.py

- Given a folder, Claude ran setup.sh, read zh.md, listed the burst and looked at its sheet. It then
  ran `names.py "osprey" --lang zh` and proposed "鹗（Osprey）", with the settings in terms.md's words
  (预览图, 标准降噪, 清晰度 1440): 8 model calls, one image.
- On "可以" the clip was developed through Adobe DNG Converter and followed: bird whole 18/18, in 143 s.
  That took 6 calls and one image.
- The clip's folder got the English name, not 鹗, which names.py gives for file names. It also got the
  day of the run, not the day shot: the source folder's name had no date, and Claude's tries to read
  one (ls, exiftool, outside run.sh) were blocked.
- The report said "在访达里打开", though zh.md says Finder（访达）. Claude had not opened terms.md, and
  zh.md's example named no app. SKILL.md now points to terms.md, and the examples say Finder（访达）.
- Its Chinese used ASCII punctuation (1.8 秒,4:3) and gave the lift as a number. It said the wings
  touch the left edge in a few frames; the report said bird whole 18/18.

## 2026-12 · after v0.3.0 · Sony A7 V, Nikon Z50 II · make.py --check on the four test sources

- The 10 fps osprey (18 frames; the check took 16 s): the bird cut by the photo's edge in four
  frames, the last at the end (leave it out); 10 fps in flight said to be choppy; the frame at the
  photo's edge in 17 of 18 frames, the bird up to 36 % of it off centre, and no smaller frame that
  would hold it centred: it crosses too much of the photo. The sheet shows the four cuts where the
  eye sees them; a trial's agent had seen wings at the edge in frames the report counted whole.
- The landing (51 frames, 19 s): nothing to tell. The detector missed the bird behind grass in two
  frames near the end, a gap the follow bridges, so it is not said.
- The owl video (12 s, 21 s): the detector found the owl at 2 of 8 moments, though it sits in all,
  small among the moss. The check named a moment where it was found to set the frame at
  (--ref-time), and found that at 1440 the camera moves past the photo's edge for about 0.5 s while
  1080 fits: the outside test's run spent 1:45 at 1440 learning that.
- The flock video (9 s, 18 s): several birds at 5 of 6 moments; held steady, the camera moves past
  the edge for nearly the whole clip at any size, so: follow. Its full-range video read without the
  failure the outside tester's agent hit grabbing a frame on its own.
- The first versions read missing detections as the bird gone and offered to cut the owl video;
  now the agent is told to look at the sheet first, and a video is never trimmed on that alone.
- Time: from make.py's own plan; no runs recorded on this Mac yet to tune it.

## 2026-12 · after v0.3.0 · Sony A7 V, Nikon Z50 II · fresh conversations with the check in SKILL.md

- English, "Can you make a clip from this owl video?" (headless, Opus 5.5, 15 steps): Claude ran the
  check before anything else, looked at its sheet, opened one frame to see the owl, named it through
  names.py (Great Horned Owl, with its Chinese name, as this Mac reads Chinese), and led the proposal
  with "Checked beforehand, two things to decide": set the frame where the owl was found (0:02) or
  mark it and show it circled; 1440 cannot be held steady, 1080 can. It said the owl was there the
  whole time though the detector missed it at most moments, as SKILL.md asks. The time it gave was
  the check's.
- It made names.py's file-name form into a setting ("Bird name in the file name: English only").
  names.py now prints it as the OUT folder name, "not a setting", and the setting as one.
- Chinese, "把这组连拍做成短片" with the osprey: the burst sheet failed once, the detector stopping on
  "No module named 'torch._tensor'", because the owl trial started the detector at the same moment:
  two at once break uv's environment for it (reproduced; alone it passes). One conversation never
  starts two. It ran out of steps before the proposal.

## 2026-12 · after v0.3.0 · Sony A7 V, Nikon Z50 II · RAW bursts, from a snapshot of the commit · how far a dark bird was brightened, in stops

- Sony landing, camera JPEGs: "its dark tones about +1.4 EV (27 -> 48 of 255), blacks held", 136 s.
  With the lift set softer: "+0.8 EV (27 -> 38 of 255)".
- Nikon flight, developed from the RAW: "+1.4 EV (37 -> 63 of 255)", 158 s. The lowest lift step
  already took the median past 45, the target, as this bird was not very dark.
- Each figure is the median of the bird's dark tones, before and after. develop.py measures them on the
  camera JPEGs the development matches; shadows.py on the clip itself.

## 2026-12 · after v0.3.0 · Sony A7 V, Nikon Z50 II · what a problem offers: framings, photos left out, a take-off played backward

- Nikon osprey flight (10 fps, 18 frames), camera JPEGs, checked: the photo's edge cuts the bird in
  frames 5 and 15-16 (kept: in the middle) and 18 (at the end: leave it out, `--last`); under 15
  fps, so skipped frames stay as shot; the bird crosses more of the photo than the frame can follow,
  and no smaller frame would hold its body centred without cutting it: the whole bird, off centre at
  times, or not at all. 16 s; it said about 1:10 for the clip.
- Leaving out the last photo, as the check offered, was refused: with one photo given ("not both"),
  and with the folder (no burst ran to that photo). make.py and bursts.py now take part of a burst.
  Made: 17 frames in 73 s; the report says "the photo's own edge cuts the bird in 3 of 17 frames
  (from frame 5)", the rest whole (14/17).
- Sanderling flock video (Nikon, 8.7 s) with `--frame pan`: the first version jumped, the background
  936 px at worst, the window from one side of the photo to the other; the camera's movement was not
  trusted there. Now pan falls back to as shot there, and the report's Settings line says why. 140 s.
- Take-off: the Sony landing (51 photos, 62 frames) played backward and followed: the whole bird in
  62 of 62 frames both ways, the same off-centre and background figures as forward. A real take-off
  is still untested.
- The landing checked again after the change: no problems found; it said about 6:10.
- The check's sheet, opened for the photographer, was every frame shrunk to about 390 px: the owl
  in the 4K video a few pixels, "no bird" on 6 of 8 frames it sat in (the owner: too small). Now
  the bird is shown large, cut from the full-size frames: the owl at 0:00.8, 0:02.3, 0:03.8 and
  0:08.3, plain to see in each, 22 s for the check; the osprey large in frame 1 and in the three
  frames the photo's edge cuts it, each box red, 16 s. A box placed where the owl was nearby, the
  first try, sat beside it once the camera had moved: dropped.
- Checked again after adding spread wings wider than the frame to the check: neither the osprey
  nor the landing has it (the osprey's widest wings fit its 3959 px frame); the osprey's slow-flight
  line now ends "these may work better posted as photos". The landing: no problems.

## 2026-12 · after v0.3.0 · Sony A7 V · the RAW denoiser installed by setup, then a clip made offline

- A new, empty tools folder, setup.sh --install with only `/usr/bin:/bin` on the PATH: everything but
  the denoiser in 27 s, 1,094,052 KB. The new tools.txt line (`develop.py --fetch`) then added
  74,092,544 bytes in 5 s: the model, 31 MB from a 58 MB download, and its packages (onnx,
  onnx2torch, rawpy). The question now says 1.1 GB, where it said 1.0 GB.
- With uv kept offline (UV_OFFLINE=1), every script the skill runs started from that folder. With
  the denoiser's packages taken out of its cache, develop.py offline stopped at "No solution found
  when resolving script dependencies": without the line, a first RAW clip downloads them.
- A whole 51-RAW landing burst, developed, followed, offline: 376 s, the report as usual (+1.4 EV,
  35 -> 60 of 255; bird whole 62/62). develop.py: bird found at 14 s, the RAWs readable (Adobe DNG
  Converter) at 25 s, then 6 sample frames denoised for the tone curve, about 25 s more, before the
  first frame: the owner saw the page at 0/51 for most of a minute and asked why.
- Those 6 were denoised again in the main pass. Kept on disk and read back instead, the same burst
  developed in 236 s, where it took 267 s, and all 51 developed frames came out byte for byte the same.

## 2026-12 · v0.4.0 · Sony A7 V, Nikon Z50 II · a fresh Mac account, from the install message, without Adobe DNG Converter

- Install: from the message to the first-time message in 69 s, the downloads 31 s. One question,
  1.1 GB and the folder, but Claude added the tools' names and that each download is checked: it
  had read setup.sh before running it. Homebrew's uv was taken, as LAUNCH.md says a second account
  does. No password, no developer-tools window.
- The first-time message said both "paste it here" and "start a new conversation with /bird2clip";
  the owner stayed in one conversation for all three clips.
- Sony landing: `make.py --check` stopped at "No module named 'rawpy'". make.py runs bursts.py list
  with its own Python, and bursts.py imports rawpy only when Adobe DNG Converter is missing, which
  no earlier run had: the offline run above had it installed. Claude got round it with
  `uv run --with rawpy`, outside run.sh. The check then found no problems and timed the RAW, though
  the list had said these RAWs need the converter; the make failed at the RAWs after 23 s, and
  only then did Claude offer the camera's JPEGs or the converter. The owner installed it from
  Adobe's page in about 2.5 minutes, setup found it, and the clip came out: 4.1 s, 2x slow, +1.4 EV.
- The check's preview was never opened for the owner: Claude looked at it and said it had. The
  settings came as a numbered list, not the question dialog. The progress page stayed on the
  previous job for each next run (after the failed one, the osprey's remake, the owl) until the
  owner reloaded it.
- Osprey: the check led with the 10 fps, the frame that can't keep up, and the last photo cut by
  the edge; leaving that photo out worked, 17 frames, 1.7 s. The last-time choice brought 2x slow
  motion onto the 10 fps flight, where the check itself says AI frames break: 11 of 16 made frames
  held, three more broken by eye; Claude proposed the remake without it. The owner: the frame rate
  decides whether to make it at all, so it comes first; the rest is detail. Claude added that
  Nikon RAWs are read directly, which is not so (the converter was installed by then).
- Owl: named Great Horned Owl; held steady at 1080, 12 s.
- Uninstall: what goes and what stays, one question, 1.1 GB removed; nothing of Bird2Clip's left in
  ~/.claude/skills, ~/.local/share or ~/.cache; the clips stayed.
- Fixed after: make.py asks for rawpy, and the self-test checks each script's packages against
  what it runs and imports (v0.4.0's make.py fails it). bursts.py's finding goes into the check as
  a `Picture:` line with the time for the JPEGs, and a make that would develop those RAWs stops at
  once. The landing checked again without the converter: "Picture: ILCE-7M5's RAWs need Adobe DNG
  Converter, which is not installed", about 2:10 for the JPEGs; with it installed, the RAW and 6:10.

## 2026-12 · after v0.4.0 · Sony A7 V, Nikon Z50 II · the fixes from the fresh-account test, on real material

- The check without Adobe DNG Converter. Osprey: "Ask first: better posted as photos", for the
  10 fps and for the edge cutting the bird in frames 5 and 15-16; after it, the problems: the last
  photo cut, at the end, and the frame that can't keep up; "Not offered: slow motion, and skipped
  frames filled by AI"; about 1:10, for the camera JPEGs; "Picture: NIKON Z50_2's RAWs need Adobe
  DNG Converter": the Nikon needs it too, so v0.4.0's "Nikon RAWs are read directly" was wrong.
  Sony landing: no problems, the same Picture line, about 2:10. Owl: as before.
- A fresh conversation from the command line (Opus 5.5, "/bird2clip 把这组连拍做成短片" with one
  osprey photo; 10 steps, 50 s): its one message asked only whether to make it: "这组建议当照片发：
  每秒只有 10 张，做成片会一顿一顿，AI 也补不了；第 5、15、16 张鸟的部分超出照片边缘，在中间，去不掉",
  "不做，当照片发（默认）" or "照样做", as a list (the command line has no dialog), and the settings
  after "照样做". It said nothing of the preview; the rule now asks for one line on where it is.
- The progress page in headless Chrome and in WebKit, Safari's engine: a waiting card with the
  check's preview, and a made-up clip run beside it. Neither reloaded (a mark set on the page
  stayed); the new card appeared and went from running to done in place, the preview still shown.
  The editor's own browser reloads a page whose file changes, so it can't show this.
- On the made-up 10 fps RAWs, a make with --slow 2 stopped at once.

## 2026-12 · after v0.4.1 · Sony A7 V, Nikon Z50 II · the workbench prototype: checked in the chat, set up and started on the page

- Landing (51 RAWs): the check opened the page with its preview; `bench.py offer` put the card up:
  no problems, about 6 minutes. 2x slow motion chosen on the page (the time went to about 7), 3:4
  set from the chat and shown on the card marked "from the chat", 4:3 again on the page, Start on
  the page. The page's server made it in 439 s: +1.4 EV (35 -> 60 of 255), bird whole 62/62, 4.1 s,
  the same as from the chat. A `bench.py wait` run in the background returned the report and woke
  the conversation, which looked at the sheet and put its words on the card.
- Osprey (18 NEFs, 10 fps): the card led with "Better posted as photos", the rest hidden until
  "Make it anyway"; then the last photo left out by default, the frame that can't keep up, slow
  motion greyed "not for this burst". The first Start stopped at once: FileNotFoundError, the
  server's own Python gone, as the background wait started at the same moment (below). Made again
  from the card after the fix: 17 frames, 1.7 s, the photo's edge cutting the bird in 3 of 17, 132 s.
- Every `uv run script.py` gives that script's environment a new folder, with Homebrew's uv 0.11.19
  and setup's 0.13.13, with a lockfile or frozen too; `uv sync --script` then `uv run --no-sync`
  keeps it. A script starting its own Python again and again for 12 s while the same script started
  25 times: v0.4.1's run.sh crashed it (and uv failed to remove the folder); with run.sh making each
  environment once and then UV_NO_SYNC, 0 of 219 failed. The detector's "No module named
  'torch._tensor'" above, with two checks at once, is the same thing.
- Owl video, a Chinese page: the problems in Chinese (定画面的那一刻没找到鸟, 0:02.3 找到了; 清晰度 1440
  稳不住，1080 可以), 1080 pressed. The landing's 2x slow motion came as "your last choice", which made
  the 12 s video about 19 minutes.
- In the editor's browser (Chromium): the clip plays on its card; at 1440 px wide the preview stays
  on the left beside the choices. Safari not tried.

## 2026-12 · after v0.4.1 · Sony A7 V · the workbench prototype in a new Claude Code conversation (Sonnet, command line)

- "/bird2clip" and one landing photo: Claude checked the setup, listed the burst, checked it, named
  the bird through names.py, put the clip on the page, started `bench.py wait` in the background by
  itself, and said: on the page, no problems found, about 6 minutes, the bird to confirm, "Choose
  there and press Start, or tell me here". 1 min 18 s. It said the bird was very dark and the
  brightening off (the last choice then, left by a self-test run: since fixed, a test no longer
  writes the user's choices).
- "Use the camera JPEGs, it's quicker. And brighten the dark bird.": `bench.py set`, shown on the
  card marked "from the chat"; it said about 2 minutes now. It ran `--help` and searched bench.py for
  the setting names first; the card it prints now names each value as `set` takes it.
- Start pressed on the page: made by the page in about 2 minutes, then the background command ended
  and Claude, asked nothing, looked at the sheet and two frames, wrote "after each clip", showed it
  in Finder and put its words on the card. "Change and make again" on the page, 3:4, Start: saved
  as -v2 beside the first; Claude reported it and compared the two unasked.
- Its "Worth a look: the tail around 1.4 s is a little soft" is talk.md's example word for word,
  but it opened the frames at 1.4 s, and the tail is soft there: talk.md's example came from this
  burst. Another burst would tell copying from seeing.
- 18 model calls, 5 images, 1.16 M tokens read from cache for the clip, its change from the chat
  and its remake (dev/tokens.py). The setting names and `told` folded into the next wait would save
  three calls.
- A test for the environment race (48): with v0.4.1's run.sh, 11 of 503 steps of the running
  script failed while the same script started 105 times; with the new one, 0 of 507.

## 2026-12 · after v0.4.1 · Sony A7 V · the workbench as an editing tool, and Claude's part on it: a Chinese conversation on Sonnet, fixed requests

- The owner on the first page: "still looks like a chat, not a photography tool". Rebuilt as an
  editor: dark, the clips on the left, the photo with the clip's frame drawn on it, a filmstrip of
  every photo, short controls on the right. Then agreed with the owner: words in the chat, choices on
  the page; Claude's suggestions wait for the user's click; Claude's notes pinned to a photo or a
  moment; three questions the page can put to Claude; Stop; start and end on the filmstrip; a click
  on the bird; the bird from eBird's list; the page says whether Claude is listening.
- "/bird2clip 把这组连拍做成短片" and the landing photo: on the page in 34 s, its message in Chinese
  with the bird to confirm and about 4 minutes.
- "更有冲击力一点": one question, three choices with what each costs (2x slow motion, recommended;
  the body held in the middle, a wing tip cut at times; contrast, not brightening the bird), "the
  page is unchanged". "1 和 2": both set, marked "from the chat" on the page, about 5 minutes said.
- "只要落地那段": it left out the first 16 photos and said where it now starts, offering photo 25
  instead. To see the photos it took 8 steps: help texts, a search of bench.py, a contact sheet
  made with Homebrew's ffmpeg, which a photographer's Mac doesn't have. Since: `bench.py look` (the
  bird large in the photos asked for, numbered and named as the page has them) and the card names
  the photos. Again in a new conversation: one sheet, then first and last set (photos 12 to 38, a
  different cut from the first run's 17 to the end), and 2x slow motion as a suggestion, not made;
  3 commands, 25 s.
- "去掉声音": nothing to change, a clip from photos has no sound. "能不能让鸟头一直保持在同一个位置不动":
  Bird2Clip doesn't do it; a one-off from 35 photos offered, with what it costs (a wing cut, the head
  still shaking where a guess is off, the background moving), not made.
- "Ask Claude about this" pressed on photo 25 on the page: Claude woke by itself, looked, pinned a
  note on that photo, one line in the chat. "好，开始做" started it from the chat; "等一下，先停下来"
  stopped it: no file in Movies, no step left running, the settings kept.
- 36 model calls, 5 images, 3.1 M tokens read from cache for the whole session of nine requests
  (dev/tokens.py); 18 of the calls were commands, 8 of them the hunt above.
- On this Mac: a stop halfway leaves nothing (the clip is written under a hidden name and put in
  place at the end); a click on the owl in the Chinese page checked the video again from there in
  about 20 s, the user's choices kept.

## 2026-12 · after v0.4.1 · Sony A7 V, Nikon Z50 II · the workbench before release: every kind made from the page, a narrow window, normal permissions

- The page went blank after a one-line edit (a quote broken in its script) while all self-tests
  passed: they read the page's data, not its script. Test 45 now has Node parse the script.
- Beside Claude's window (860 px) the viewer was a narrow strip and the photo bar's buttons cut off;
  now the clip list shrinks to its pictures with a dot for each clip's state, and the bar scrolls.
- Four checks started at the same moment (a 5 fps perched burst from the photo library, the owl
  video, the sanderling video, the landing with Adobe DNG Converter hidden): all four finished.
- All four started on the page at once, made one after another: the perched burst held still and
  smoothed 5 -> 30 fps by AI, none swapped, background jerk 0.0, 149 s, its made frames reading as
  photos; the owl held steady at 1080 from 0:02.3, lock PASS (jump 4.6 px, drift 4.5 px), 20 weak
  matches flagged; the flock as shot, its pan unmeasurable over water, as before; the landing from
  camera JPEGs, the RAWs needing the converter, bird whole 62/62. On the page, "Install DNG
  Converter first" told Claude and held Start until Claude acts.
- A video showed the problems of both following and holding still at once; now only those of the
  framing chosen. Two problems setting the same framing (the flock: the frame can't keep up, several
  birds) now show the choice in step.
- The frame drawn before making, guessed from the bird's size, overlapped the made clip's frame by
  0.84 (median) and 0.67 (worst) on the landing, 0.81 and 0.61 on the osprey. Worked out by follow.py
  itself on the check's photos (`--path-only`, 10 s for 51 photos), 0.90 throughout, and it says
  whether the bird stays whole; the page draws that one for a burst once it is ready.
- Developing and reading camera JPEGs learned one speed between them ("export"), so a time after a
  JPEG run read wrong for RAWs; now each its own. Before the steps were planned, the page showed
  91 % done while finding the burst; now nothing until they are.
- A new Sonnet conversation with Claude Code's normal permissions, the skill at a path like an
  installed one: the first turn ran without a prompt; the clip made from the page woke Claude, and
  its first command (a frame to look at) waited on a permission question in the chat, whose "don't
  ask again" covered only that exact command. The page said "busy". Now: the page shows the clip in
  Finder itself (one command fewer), and 20 s after Claude was told something and went quiet it says
  "Claude isn't listening: it may be asking you something in the chat"; what no wait delivered comes
  with Claude's next command. Loading the skill again from a later turn asks "Use skill?" once, with
  "don't ask again for it in this folder"; whether its tools then run without prompts for that turn
  was not tried: that answer is the user's to give.

## 2026-12 · after v0.4.1 · Sony A7 V, Nikon Z50 II · v0.5.0 as decided: a click on the bird, the shake asked first, four steps, a real conversation

- The shake measured before making, on a video's 120 frames in a row from the middle, as follow.py
  does: the owl 0 % of steps far apart (median 0.2 px), so its pan can be kept; made with the
  camera's pan: kept, background jerk 0.0 / 4.0 px. The sanderlings over surf 34 % (median 4.9 px):
  not, as the made clip had found (as shot). About 20 s each, in the background when that framing is
  chosen. The landing burst, on its photos: measured; a click moved its frame to where it was clicked
  (held at the photo's edge).
- A click on the owl at 0:06.8, where the check had found no bird at 0:00.8: checked again from there,
  then made at 1080: lock PASS (largest jump 4.5 px, drift 6.1 px), the report saying the frame was set
  where the user clicked. On the landing burst, checked again in about 5 s.
- The flock, followed from a click on the middle sanderling at 2.18 s: the detector's own way (the
  surest bird, near the last) hopped between birds, 13 jumps over 5 % of the picture in 261 frames, one
  onto a sliver at the edge. Held to the clicked bird (overlap first, then distance; never further than
  0.12 of the picture in a frame, nor a third or three times its size): 8 small jumps, the largest 0.11
  where two birds overlap, the bird followed from frame 40 to 110; later the camera reframes, so no one
  bird runs through this clip (bird whole 196/261). Self-test 64 holds it on made-up candidates.
- A held-still video cut to start later set its frame at the source's moment inside the cut clip,
  that many seconds late; now the moment chosen.
- A new conversation, Sonnet 5.5, Chinese, the skill through `--plugin-dir`, its tools allowed for the
  session (the permission questions are the fresh-account test's): after the check Claude asked
  nothing ("我看是食螺鸢（Snail Kite），不对的话在网页上改鸟名 … 在网页上按“制作”"); "更有冲击力一点":
  one question, three choices with their costs, nothing changed; "1和2": the bird centred and 2x slow
  motion, set; "只要落地那段": photos 14–38 after a look at them; Make pressed on the page; "问 AI 这一张"
  on photo 25: a note there, but "press Make" said while it was being made, so the page's question now
  tells Claude where the clip is; done: Claude reported by itself, a see-through wing pinned at 0.83 s;
  "改成 3:4 竖版" on the made clip failed once (a setting on a done clip) before Claude opened the next
  version, which a change asked in the chat now does itself; "开始", then "停一下": started, stopped,
  nothing half-made. The owl video: named Great Horned Owl, two problems with their defaults, nothing
  asked. It loaded the skill again before each later turn's first command, 8 times. names.py printed an
  error from run.sh's new environment step (no packages, no header): now skipped, and tested.
- Every text on the page measured in the browser: none under 13 px or 4.5:1. The guide's pictures of
  the page made from a copy of the session without the day shot.
- The self-test's uninstall of a developer's checkout stopped that checkout's running page and make
  (it killed a clip being made); now only an installed skill's are stopped.
- A fresh reviewer, given eight screenshots and asked to read them as a first-time photographer, found
  two step counts at once while making ("3 制作" above, "第 2 步，共 6 步" beside it), a main button
  reading "不做", "清晰度 1440 稳不住" read as a riddle, a video's moment shown out of the moments'
  count, show/hide switches read as actions, unexplained red lines under photos, clip names cut off,
  and no number on the narrow list's pictures. Each is changed: "正在做（2/6）：…" without a time,
  "跳过这条" in grey, "清晰度 1440 时画面会晃 / 1080 稳得住", "0:06.8 / 0:12.0", "✓ 显示取景框", a line
  saying what the red and grey lines mean, the bird on its own line, the clip's number on its picture.

## 2026-12 · after v0.4.1 · no camera · updates offered by Claude, on this Mac

- In a made-up home folder with v0.5.0 installed, from a release built from this checkout (git
  archive; its changelog given a v9.9.0 section with a headline): `setup.sh --update` offered it,
  its title in both languages and one question; `--update --yes` put it in place whole: a file only
  the old copy had was gone, ~/.local/share/bird2clip and its settings.json untouched, nothing left
  beside the skill folder; the new copy said what is new from its own changelog, the headline in
  both languages, then its plan. Asked again: none.
- Against GitHub itself, from a copy marked v0.5.0-rc7: the latest release, v0.4.1, has no
  latest.txt (404 after the redirect), so "unknown" and nothing said, in 0.4 s. v0.5.0 is the first
  release to publish one.
- The release's own try of the update (dev/upgrade.sh), with this checkout's commit standing for the
  last release and a bundle of it marked v0.5.1: the installed copy offered v0.5.1, took it and kept
  the settings; a bundle not newer was not offered, a broken one not taken (exit 1 both); from v0.4.1,
  which can't update itself, "not tried".
- The owner's Mac ran out of space; among what had piled up, two folders of developed frames
  (5.1 GB) that RAW development had left in the Mac's temporary folder when a make was stopped: a
  step killed outright skipped its clean-up. Now a stopped step ends as an error does. The landing
  burst (Sony A7 V), stopped 34 s in with 3.5 GB of frames on disk: make.py ended at once, the
  step developing a frame finished it and was gone within 20 s, its folder with it.
- The clean-up when the page's server stops, on a copy of a real test conversation's work folder (the
  landing burst made, a video checked): 714 MB to 227 MB, the burst's frames, the sheet's frames and
  four in-between videos gone; the check's photos, posters, logs and notes kept, the original
  untouched. Loaded from the copy, the page shows both clips as before: 51 photos, the made version.

## 2026-12 · after the fresh-account test of v0.5.0-rc9 · Sony A7 V · RAW burst, landing · "why is it so slow, and can it be faster?"

- The owner's test (rc9, Safari, Claude desktop app, default permissions): no permission prompt; Claude
  came back by itself when each clip was done. The first version of the landing took 420 s to make,
  the second, which changed only the framing, 405 s: it developed all 51 RAWs again, and the page
  showed 51/51 from the start, as the photos of the first version were still in the folder it counted.
- Remade here on the old code, 9:16, AI fill, 2x slow motion: 411 s, of which the export 259 s (the
  developing alone 229 s), AI fill 44 s (22 separate starts of RIFE, one per frame, half a second each),
  slow motion 70 s, the rest 38 s. Of one photo's developing, the denoiser on the GPU took 1.2 s and
  the tone, colour and detail on the CPU about 2.5 s. In slow motion, sequence.py took 14 s of the 71 s
  to write 123 frames that ffmpeg reading them in order writes in 3 s, the same frames (PSNR inf):
  it decodes every frame first to check it, then reads them as a list.
- Tried and left: batching the denoiser's tiles (22 ms a tile at batch 1, 2 or 6), half precision
  (19 ms a tile, for a risk to the picture), Apple's hardware encoder (the encode itself is 3 s of 123
  frames; at the same size it scored SSIM 0.9934 against libx264's 0.9959). Developing only the clip's
  part of each photo would denoise it in 0.37 s instead of 1.32 s; not done (DECISIONS.md).
- The developing on the GPU, the 51 RAWs: 138 s, against 229 s on the CPU; at most 4.3 GB of memory,
  against 8.6 GB. Every JPEG against the CPU's: 7 of 255 apart at most, 0.0002 on average, more
  than 2 apart in 0.00012 % of the pixels. Two photos at once took 155 s, three 135 s. On Apple's GPU
  np.interp's search (torch.searchsorted) took 7.5 s a photo, so the tone curve is a table there.
- RIFE side by side: 22 frames one at a time 16.8 s, two 8.9 s, four 6.2 s, six 4.5 s, every frame
  the same bytes.
- The whole clip on the new code: 267 s (export 157 s, AI fill 16 s, slow motion 59 s); against the
  old clip, 45 dB on average frame by frame and 33 dB at the lowest, frame 78, which side by side
  shows no difference: the bird's boxes moved by 0.00003 of the photo, and the frame with them. The
  second version, Bird centred, the same settings otherwise: "developed before: 51 photos", 122 s.

## 2026-12 · what the fresh-account test of v0.5.0-rc9 found, fixed · Sony A7 V video, owl · Nikon Z50 II video, sanderlings · the page in Safari's engine (WebKit, headless)

- The owl, checked and put on the page in Chinese. Switched to English and back: every label, the bird's
  name as Claude gave it. Two moments marked: "已标记 2 张 · 清除标记" with the hint under the photos, the
  Mark switch 64 px wide ticked or not (the "Show frame" switch had jumped a line in rc9); `bench.py marks`
  listed them with how to look and to clear; a note on one cleared its mark, `--clear` the other.
- Three notes: the newest shown, "之前的 2 条" unfolded them and "收起" folded them.
- "为什么？" on the first problem: "AI 正在回答…" under it at once; Claude's wait returned the question
  with `note --problem 0`; the answer showed under the problem as "AI 的回答". In rc9 it was stored and
  never shown: the page drew only notes on a photo or a moment.
- Pick the bird: the photo dimmed, "点击照片中的鸟" on it; on the click the circle at once and "从你点选的
  位置重新检查，十几秒" on the photo, checked again in about 20 s; "撤销点选" took it back the same way.
- The shape changed on the page, 3:4 to 4:3: "正在按新的画幅重新检查", then the problems of 4:3 (none; at
  3:4 the 1440p frame had slipped for 1.8-5.2 s).
- Found on the way, fixed, and in the self-test (53, 72, 73) or tried again here: undoing a pick kept it, as a
  video's pick is stored as the bird's point and was passed on as Claude's; a new check dropped the marks;
  a suggestion made after a clip was taken by the server but not drawn; a page opened again with `bench.py
  open` after its server had stopped came in English; the suggestion's colon was English in Chinese. In the
  self-test, a check asked for at 4:3 in the offer had run again without Claude's point for the bird, so
  the page waited for a click: the self-test hung there.
- Made, Tripod, 4:3, 1440p, 12 s: stopped 20 s in, nothing in the output folder, no step running, "已停止";
  started again, 188 s, Lock PASS (largest jump 4.0 px). The page showed 照片 / 成片 as a switch; a small
  photo clicked in the clip moved the clip to its moment (3.75 s, 0.75 s), the clip still shown.
- The sanderlings, Your pan by default: after about 20 s of measuring, "去不了手抖" first and alone, 跳过
  (default) / 按原片制作 (rc9's step 8, not reached there).
- The page closed: the server said so (closed: true), which is what has the next check open it again (rc9's
  step 9; the browser itself not opened here).
- Saturation and contrast, the four steps, on 1.5 s of each video graded as make.py grades it (dark bird off,
  so contrast applies). The owl: mean saturation 47 / 57 / 63 / 70 (Off, Low, Standard, High), luma spread
  33.0 / 35.1 / 37.0 / 39.5, under 5 of 255 0.00 / 0.02 / 0.09 / 0.30 % of pixels; side by side High reads
  warmer and deeper with no shadow crushed, Low halfway to Standard. The sanderlings, grey sand and sea: the
  steps change the contrast (spread 17.3 to 20.7) more than the colour.
- Install. RIFE as Bird2Clip's own zip: 18 MB (the program, the model, the licence), packed from the installed
  copy after its SHA-256 check, installed from it into an empty folder and run. curl's own retry, on a
  connection cut halfway, asked again from byte 0; setup.sh now asks again from where it stopped (self-test
  76). The first-time message: 6 lines in each language, 7 with the converter, word for word (self-test 75).

## 2026-12 · a click says which bird, its extent the detector's · Sony A7 V video, owl · Nikon Z50 II video, sanderlings

- The owl at 2.3 s, held still: clicked on its head (0.50, 0.52 of the picture): taken, the frame set from the
  owl's middle (0.515, 0.548), about 60 px lower in 4K; clicked on empty moss (0.20, 0.30): no bird there, the
  frame set where clicked, as before.
- The sanderlings at 5.1 s, followed: clicked on the middle bird: taken and followed, its box pink and "你选的鸟"
  on it on the page, the frame drawn round it. Clicked on the sand a fifth of the picture under it: with a reach
  of one bird's size (its box 26 % of the picture's height) it was taken for that bird; with half a bird's size,
  the reach kept, not taken. A click just under its feet (5 % below the box) is still taken.
- Not taken, followed: the page drew the circle where clicked and the bird found by itself, said "这张照片上没认出鸟 ·
  请换一张鸟更清楚的照片再点选，或撤销点选", and Make waited; Claude's wait said whether a bird was found there.
  Before, both clicks that found no bird went back to the bird found by itself without a word.

## 2026-12 · v0.5.0's release commit on CI (Linux) · Sony A7 V video, owl

- CI failed on two self-tests that pass on the Mac. The update test: its plan said "stop" on CI's Linux machine,
  not an Apple Silicon Mac, so the update ended with exit 1; it now runs as an Apple Silicon Mac there. The
  page-and-chat test: the shape set on the page started the check again, which on CI was still running when
  the chat asked for slow motion, and the request was refused (409). On a Mac the made-up clip's check failed
  at once, so the race never showed.
- The owl, on the page in Chinese: shape 3:4 to 4:3 on the page, "rechecking"; slow motion 2x asked in the chat at
  once, taken (exit 0); 10 s later checked for 4:3, with 4:3 and 2x both kept.

## 2026-12 · the page's Chinese in written words, its pictures taken again · Sony A7 V burst and video, Nikon Z50 II burst and video

- The four test sources checked (a RAW landing burst of 51 frames, a RAW flight burst of 18, an owl video, a flock
  video), then put on the page twice, in English and in Chinese, in Safari's engine (WebKit) at 1600x955, the AI
  listening. The Chinese page showed the new lines: "现在：选择设置后，按右下角“制作”", "预检发现的问题",
  "已提前检查，未发现问题。", "灰线：未识别到鸟", "约 3 分钟", Follow's "取景随鸟平滑移动……"; no 「」 left.
- The page's top line and clip list show each clip's shooting date (a burst's with the time): taken off the
  pictures published. Still in spoken style on the page: "画面里：" before each camera line, and the lines put to
  the owner for the next pass.
- The landing burst's card said "约 3 分钟"; the check, about 2:50.

## 2026-12 · the page's remaining spoken Chinese, its pictures taken again · Sony A7 V burst and video, Nikon Z50 II burst and video

- The same four sources checked and put on the page in both languages, in WebKit at 1600x955, after the owner's
  second list of lines (30 to 47). The Chinese page showed "画面：取景随鸟平滑移动……" (no 画面里), "第 26 张 / 51 ·
  每一帧鸟都完整入镜", "约 3 分钟"; the English page unchanged. The pictures for the guide and the READMEs replaced
  with these, the shooting dates taken off as before.

## 2026-12 · the guide's examples, one shape · Sony A7 V RAW landing burst · "飞行的鸟展示为什么一个横版一个竖版？… 为什么我们要每个框不一样大？"

- The guide's four examples were three shapes: the owl 3:4, the flight's camera frames 3:2 beside a 3:4 clip,
  slow motion 4:3, the RAW slider 660x540, so every card was a different height. Now every card holds two 3:4
  tiles, or the slider as large as two: the flight's camera frames are the hero's (the whole 3:2 frame over a
  blurred fill), the slider crops the same two stills from the top (the bird and the © stay whole).
- Slow motion made again at 3:4 by make.py (--flying --shape 3:4 --slow 2): 4.1 s, 1440x1920, frames 51 real and
  72 made (11 missed, filled, and 61 in between), 0 swapped for a real frame, bird whole 62/62, dark tones about
  +1.4 EV, 288 s. The old card said "62 real frames + 61 made": 11 of the 62 were made too. "Each frame shown
  twice" is the same clip's 62 frames before the in-between ones, each shown twice.
- At 3:4 the spread wings need a wider window, so the bird is smaller in the tile than in the old 4:3 card.
- The guide's "Chat and tweak" picture, from the same burst on the page (WebKit, 1600x955 at 3x): checked
  (about 2:50 estimated), offered, shape 3:4 set from the chat ("from the chat" on Shape), Bird centred
  suggested beside Camera. A suggestion sent at once after the shape change was refused ("a suggestion
  is a choice this clip offers, with why") while the page checked the new shape again; the same, sent
  once that check was done, was taken.

## 2026-12 · the front-page loops made again · Sony A7 V 4K owl video; RAW flight burst of 92 · the README's labels unlike the guide's

- The README loops said 手持抖动的视频 → 稳住之后 and RAW 连拍原片 → 流畅成片, the guide's tiles 手持原片 → 稳定后 and
  连拍原片 → 成片; the labels are drawn into the frames, so both loops were made again from the masters.
- Owl: the loop's start found by matching frames (the first 4.53 s, window 1080x1440 at 1380,420). make.py
  --perched --to 4.5333 --short 1080 --at 1380,420: Lock PASS, largest jump 2.8 px, drift 2.2 px; not dark, left.
- Kite (DSC05870..DSC05961): make.py --flying --shape 3:4: bird whole 92/92, background jerk 1.4/4.4 px, dark
  tones about +3.0 EV (13 -> 50 of 255), 1234 s with the RAWs on an external drive.
- dev/hero.py from those: guide loops 6.7 and 0.7 MB, the before 4.54 and 3.07 s; README loops 9.3/9.4 MB
  and 2.6/2.4 MB.

## 2026-12 · 视频 and no AI in the line under the name · Sony A7 V 4K owl video, on the Chinese page · "摄影师现在有点注意ai的使用" · "短片这个词本身好像就不常用"

- The line under the name said "AI clip maker"; in the social preview it is all there is besides the name. Now
  "the clip maker for bird photographers", 专为拍鸟打造的视频制作工具; in Chinese a clip is 视频 and the finished one
  成片, in the guide, the READMEs, the page, the first-time message, SKILL.md and the issue form.
- setup.sh with everything in prints say-zh "Bird2Clip 已安装完成，可以用拍鸟视频或 RAW 连拍制作视频。"
- The page in Chinese before any clip (WebKit): "在对话中把照片或视频发给 AI 后，每段视频会显示在这里。"
- The owl's whole 12 s through the page (make.py --check, offer --perched, start): the detector found the bird at
  2 of 8 moments, the sheet shows it there throughout; the page named the frame's moment (0:02.3 found) and 1440
  unsteady at 1.8-5.2 s, 1080 chosen by default. Lock PASS, largest jump 4.6 px, drift 4.5 px, window 1080x1440
  at 1430,504; not dark, left; 720 real frames; 188 s. The guide's "under 3 px in 12 s" is lessons.md's run
  (drift at most 3 px); today's default window drifts 4.5 px.

## 2026-12 · the guide's steps against the page · Sony A7 V 4K owl video, its first 4 s, on the Chinese page · "怎么用里面要不要写如果第一版不满意，后续怎么feedback怎么交互？"

- The guide's steps now say who does each (you, the AI, automatic) and, after them, another version when the
  first isn't right: the AI looks it over, the user changes it, every version stays on the page. Tried as
  they say, through the page in WebKit: make.py --check, offer --perched, to=4 set from the chat (short=1080
  in the same call was refused, not a key the clip offers; 1080 was already the check's default), started.
- Version 1: Lock PASS, largest jump 3.8 px, drift 3.8 px, 240 real frames, 69 s; the page at 成片 with
  "AI 正在查看此版本……" and "修改设置，重新制作".
- A suggestion sent then (saturation=off, 树和苔藓的颜色有点艳) showed beside Saturation; 采用 on the page set it,
  marked AI 建议的, and put the clip back at 选设置; 制作 made version 2 (saturation off, all else the same,
  Lock PASS, 69 s). The page's tabs: 照片 · 成片 v1 · 成片 v2.

## 2026-12 · bursts shot upright, stood up · Nikon Z50 II RAW perched burst · Sony A7 V RAW perched burst at dusk

- Two upright bursts found on the owner's drives, EXIF orientation 8 on every frame: a perched waxwing, 10
  frames at 8 fps (Nikon), and a great horned owl at dusk, 9 frames at 5 fps (Sony). In both the embedded JPEG
  is stored on its side like the RAW, 5568x3712 and 7008x4672, with no orientation of its own.
- Before: the check stopped, "this burst has rotated frames; rotation is not handled yet". Now its photos are
  3712x5568 and 4672x7008, standing (looked at); the bird found in 10/10 and 9/9.
- Made from the RAW, perched, 3:4 at 1440x1920: the waxwing in 69 s, 18 made frames, the judge 0.000 on each;
  the sheet sharp, the feathers clean, no doubling from developing. The owl in 175 s, 40 made frames: standing
  and cleanly developed, but where the camera moved far between photos several made frames broke (one lost the
  bird, one a ghost head) and the judge held none (0.033 to 0.095): the smoothing of a handheld 5 fps burst,
  not the turn (ROADMAP.md, the judge).
- Not tried on real files: a burst the camera turned partway (the self-test's made-up run stops it), Canon
  (no upright burst found), orientations 6 and 3 (the self-test checks each against Pillow).

## 2026-12 · the bird found stood up, the JPEG lined up on its RAW, the source chosen by noise · Nikon Z50 II RAW perched burst · Sony A7 V RAW perched burst at dusk and landing burst

- The owner on the upright waxwing: "dark and blurry". Measured: the lift had gone to a branch at the
  picture's edge, which the finder took for the bird on the photo on its side (0.64); the bird's dark tones
  28 to 32 of 255. And the camera JPEG lay 2 to 4 px off the Nikon's RAW: its detail drew a light line along
  the bird's back, the bird's fine detail 2.6 of 255 against the JPEG's 3.7.
- After: the waxwing developed, "the JPEG moved onto the RAW: 3.5 px on average, 5.7 at most", "bird lift
  1.7; its dark tones, median tone 27 -> 52"; the line gone (looked at, 4x), fine detail 3.5 on the first
  photo. The owl: "0.1 px on average, 0.1 at most" (Sony), "bird lift 2.2; 23 -> 49", the bird's face lit.
- The check now measures the camera JPEGs: the waxwing noise 0.26, lift 1.7 -> the camera's JPEGs; the owl
  6.34 -> the RAW; the landing kite 1.49, lift 1.7 -> the camera's JPEGs. "Source by default: …" in the
  report, the reason on the page.
- Made: the waxwing from its JPEGs in 39 s (2.3 MB, dark tones 26 -> 51) and from the RAW in 83 s (3.2 MB):
  side by side the JPEG one the sharper, both lifted. The owl from the RAW in 240 s; its made frames still
  break where the camera moved (the judge, ROADMAP.md). The landing kite from its JPEGs, 9:16 with 2x slow
  motion, in 197 s: 32.2 MB for 2.7 s, the grain of ISO 2000 in it (DECISIONS.md: 2.6x bigger).
- Not tried: a burst with blown feathers (they do not decide the source yet), Canon.

## 2026-12 · the noise line lowered to 0.5 · Sony A7 V RAW flight burst and perched flock burst

- The owner: a clip made from the JPEGs was the bigger, though the JPEGs are chosen where noise is low. The
  line at 3.0 had sent nearly every photo under ISO 8000 to the JPEGs (60 photos measured, lessons.md).
- A hawk in flight against blue sky, ISO 320, noise 0.42, 16 frames at 15 fps: "Source by default: the
  camera's JPEGs". Made both ways: from the JPEGs 4.0 MB in 33 s, from the RAW 4.7 MB in 97 s; the same frame
  side by side alike, the JPEG's feathers a touch crisper. The check's time, before the fix "about 1:00:
  Developing 16 photos from the RAW 44 s" for a burst made from its JPEGs; now "about 40 s: Reading the 16
  in-camera JPEGs 8 s, …".
- Finches on a branch, ISO 640, noise 0.78, 43 frames at 30 fps: "Source by default: the RAW (noise 0.78 of
  255)". Made both ways, the camera's pan kept: from the JPEGs 9.5 MB in 43 s, the background's grain plain
  at full size; from the RAW 2.7 MB in 199 s, the background clean, the bird as sharp to look at. Its report
  said "brightened, its dark tones about +0.0 EV (101 -> 101 of 255)" for a bird not dark: now "the bird is
  not dark, left as it is".
- Not tried: a burst between 0.42 and 0.78 on a Nikon.

## 2026-12 · Claude judges the AI frames · Sony A7 V RAW perched burst at dusk, Nikon Z50 II JPEG flight burst, Sony A7 V RAW landing burst

- The owl at dusk, 9 frames at 5 fps: the check says "AI frames between photos: smoothing 5 to 30 fps if
  perched (--cannot smooth). Before offering, look at the bird in every photo (bench.py look …)"; the look
  showed the head turned between photos. Offered on a quiet page with `--cannot smooth "两张照片之间雕鸮转了
  头，补出的帧会有重影"`: "Problem p1: 此组无法用 AI 补帧：… [p1=without 保持原帧率，每秒 5 帧] / p1=anyway …",
  smoothing as shot, the time 45 s.
- Made smoothed anyway, the camera's pan kept (it could not be measured: as shot): 178 s; the sheet now the 8
  made frames the judge scored highest; every score 0.000 to 0.001, and the head crops showed no ghost. Made
  again with `--hold 20,21`: 55 s, the photos developed before taken; frames 20 and 21 now real frame 18
  (mean difference 0.18 of 255), the rest as before (0.45, the encode). The report then said "dark bird: not
  brightened, as asked" for photos that had been: developing now records its lift line and says it again;
  made a third and fourth time, "brightened, its dark tones about +1.8 EV (23 -> 49 of 255)" both, the
  fourth in 56 s with frame 40 held too (now real frame 42, 0.02).
- A Nikon flight burst, 23 frames at 10 fps, made as if perched from its JPEGs to test the sheet: the judge held
  6; the sheet's highest-scored made frames showed four plainly broken (frames 8, 31, 55, 61: a blob, a smeared
  body, a doubled head, a warped wing). Made again with `--hold 8,31,55,61` in 74 s: "checked: 10 swapped for a
  real frame, 4 of them seen broken on looking (--hold)".
- The snail kite landing, from the RAW, 11 frames filled and 2x slow motion, 255 s: 51 real, 72 made, each
  traced (11 to filling, 61 to slow motion); the sheet's 8 made frames 0.027 to 0.044, clean to look at.
- Not tried: `bench.py swap` from a page in Claude's app (the self-test runs the page's part).

## 2026-12 · the guide's Chinese line breaks · WebKit and Chromium, seven widths

- The owner, on the released guide: the RAW card's line broke between 机内 and JPEG ("为什么你又随意换行？"). The page
  broke Chinese at every space, and a space sits between Chinese and a Latin word.
- The released page, scanned in WebKit at 360 to 1440 px: 2 to 12 lines per width ending inside a phrase (机内 / JPEG,
  RAW / 处理, 和 / “制作”按钮, Code → / Local, Zhimeng / Luo). Now: the space beside a Latin word holds, across a
  link or bold word too; a quoted name stays with its words; an arrow ends a line; the copyright and the app's menu
  path never break; the menu sentence got a comma. The same scan: no line ends inside a phrase at any width, in
  WebKit and in Chromium (390 to 1440), and nothing is wider than the window. It is now self-test 87.

## 2026-12 · one point per line · WebKit, seven widths, and a made-up workbench page

- The owner, on the guide with no semicolons: a reader still can't count the points when sentences wrap ("没法一眼根据
  句尾的句号和逗号来判断到底是几个点"). Several points became a list, one per line: the guide's cards, the needs, the
  install steps and the questions, the READMEs, and the AI's messages (talk.md and zh.md, with their examples).
- The page: a hint, a problem's detail, the reason for a question and the locked note now put each sentence on a line
  of its own. On a made-up quiet clip in WebKit, the camera's hint reads as two lines.
- The guide shots, desktop and phone, read as lists. The scan caught the install step glued into one chunk at 360 px
  (在 Claude 桌面版中进入 Code → Local, broken inside Local): the comma went back. Self-test 87 passes at seven widths.
