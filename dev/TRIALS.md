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
