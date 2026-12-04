---
name: bird2clip
description: Make RedNote-ready clips from bird videos and RAW bursts — hold a perched bird tripod-still, follow a flying one smoothly, turn bursts into clips with RIFE in-between frames, slow motion, light grade, mute for in-app music, prove the result by measurement. Use when a birding or wildlife video or photo burst is to be edited, steadied, turned into a clip or posted, or a clip is headed for RedNote (Xiaohongshu, 小红书).
---

# Bird2Clip

Tools: `BC` = `${CLAUDE_SKILL_DIR}/scripts` (this skill's folder), run as each step shows; `FS` =
`${CLAUDE_SKILL_DIR}/vendor/ffmpeg-skill/scripts` (ffmpeg-skill, copied in). `--help` lists the flags.

Paths: `WORK` = the session scratchpad; `OUT` = `~/Movies/RedNote/<YYYY-MM-DD>-<place>-<species>/`
(date and place from the source folder's name). Source folders are the photo library: read from
them, write only to `WORK` and `OUT`. FS tools write beside their input without `-o`: always give it.

## Setup (Apple Silicon Mac)

Check: `command -v brew ffmpeg exiftool uv; python3 -V; ls ~/.local/share/bird2clip`. Anything missing:
[references/setup.md](references/setup.md) (what to install, after the user's yes).

## 1. Offer the menu first

Use the language the user writes in (Chinese: [references/zh.md](references/zh.md)). A new user, or
"what can you do": `open BC/../assets/guide/index.html` (examples, defaults, times). Before any
work, say what this skill can do with what they gave and let them choose. Put what the request
leaves open into one proposal in the same message ("developed, 4:3, 1440, muted: OK?"). Shape per
clip: **4:3** for wide action (flight, a landing, spread wings), **3:4** for an upright perched bird.

- **A video**: hold a perched bird tripod-still, or follow a flying bird with a smooth virtual
  camera that keeps the whole bird in frame (follow on video is tested on burst frames only:
  say so); trim to a span; shape **4:3**, **3:4** or **9:16**, 1080 or **1440** on the short side
  when the crop holds that many real pixels; **2x slow motion** (RIFE: real frames kept,
  in-betweens made); gentle colour lift; **a dark bird opened up**; sound **muted** (default) or kept.
- **Bursts** (a folder of Sony, Canon or Nikon RAWs: `.ARW`, `.CR3`, `.NEF`): a list of the folder's bursts with time,
  frames, frame rate, missed frames, flying or perched, species; each chosen burst as **its
  own clip**, perched ones held still and smoothed to 30 fps with RIFE, flight ones followed,
  frames the camera missed remade with RIFE; **developed from the RAW** (default: AI denoise, a dark
  bird opened up; about 5 s a frame) or the camera's own JPEG (quick); 2x slow motion; shape, size, colour lift.
- **Not offered**: joining bursts into one clip (seconds apart, so a cut jumps: the user arranges
  clips in RedNote); filling pauses over about 0.1 s in flight.

Name the species as your read; the user confirms it. Music goes in through the app's library.

## 2. A video of a perched bird

1. `python3 FS/look.py SRC --tiles 4x3 -o WORK/sheet.png`, then a full-size frame
   (`--at T --width 3840`): where the bird sits at the reference frame (default the first).
2. Window: the delivery size at native pixels, bird near the centre; `--at X,Y` is its
   top-left in the source. `uv run BC/lock.py SRC --size 1080x1440 --at X,Y --render WORK/locked.mp4`.
   `out_of_room_frames`: move `--at` toward the centre or say which seconds stay unlocked;
   `weak_match_frames`: look at them.
3. `uv run BC/checklock.py WORK/locked.mp4`: done at PASS; a FAIL lists each slip with its
   time: look, re-lock (another `--ref-time`, more room), run again. Then section 5.

## 3. A video of a flying bird

1. `uv run BC/detect.py SRC -o WORK/boxes.json`: the bird in each frame (offline). Look at a
   sheet of frames where it found none.
2. `uv run BC/follow.py SRC --boxes WORK/boxes.json --size 1080x1440 --render WORK/followed.mp4`.
   Read its line: the mode it chose (`scene` when the camera measurement is confirmed,
   `frame` against plain sky), `bird whole N/N`, background jerk. Then section 5.

## 4. Bursts

1. `python3 BC/bursts.py list SRCFOLDER --sheet WORK/bursts`: look at every sheet (two crops of
   the bird per burst) and add species (your read) and flying, perched or mixed to each line.
   Show the list, only the species asked for if one was, and let the user pick. Recommend from
   a contact sheet of each candidate's first export, never from the numbers alone.
2. Each pick: `python3 BC/bursts.py export SRCFOLDER --first DSCa --last DSCb -o WORK/bA
   --develop` (drop it if the user chose the camera's JPEG; compare a frame with `WORK/bA/jpg/`), then
   `uv run BC/follow.py WORK/bA/clip.mp4 --boxes WORK/bA/burst.json --size 1920x1440 --render
   WORK/bA.mp4` (`1440x1920` for 3:4), with `--mode lock` for a perched burst.
3. A burst with missed frames: `python3 BC/interp.py WORK/bA.mp4 --fill WORK/bA/burst.json
   -o WORK/bA_filled.mp4` (5 fps, perched: `--to-fps 30`). Each made frame is judged: a broken
   one is held (a real one in its place), or cut off where the camera slowed. Say what it held or cut.
4. Look at the RIFE frames where the bird moves fastest (`FS/look.py --at`, one each): each should read
   as a photo (the judge misses see-through wings). Then section 5 per clip, numbered in `OUT` in order shot.

## 5. Finish (every clip)

1. **Slow motion**, if chosen: `python3 BC/interp.py CLIP --slow 2 -o WORK/slow.mp4` (picture
   only; broken made frames held, as in 4.3); check its RIFE frames as in 4.4.
2. **Dark bird** on a video or an undeveloped burst, if chosen: `uv run BC/shadows.py CLIP -o
   WORK/open.mp4` (`--amount 0.4` softer); look at 3 frames for a halo or a wing left dark.
3. **Grade**: `python3 FS/color.py CLIP --correct --contrast 1.12 --saturation 1.15 --lift -0.02
   --legalize bt709 --quality 14 -o WORK/g.mp4` (a developed burst: `--saturation 1.15` alone, as the
   contrast puts its opened bird back to black), then `FS/color.py WORK/g.mp4 --retag bt709 -o
   WORK/graded.mp4` (the grade mislabels its file BT.601); show `FS/look.py CLIP --at T --compare WORK/graded.mp4`.
4. **Sound**: muted → `python3 FS/audio.py WORK/graded.mp4 --mute -o OUT/<n>-<what>-<first frame>.mp4`;
   no sound (bursts, slow motion) → copy it there; kept → copy it (ask about voices or handling noise).
5. **Check**: `python3 FS/check.py OUT/... --platform custom --aspect 4:3 (3:4, 9:16) --no-loudness
   --expect-identity S:M` and `FS/look.py OUT/... --tiles 6x2`. Report `Done:` (file, length, size,
   fps), `Steps:`, `Check:`, `Look:`, `Notes:` and the lock line (`Lock: PASS, largest jump N px, drift
   M px`) or follow line (mode, bird whole, background jerk). Motion was measured: ask the user to watch once.

## When something looks wrong, or the user wants to report

Read [references/lessons.md](references/lessons.md) when a step fails, a result surprises you,
or before changing a script: what was measured on real clips and why the scripts work as they do.
To report a camera or a problem, draft it for https://github.com/luozm/bird2clip/issues/new/choose:
camera, Mac, what was asked, what worked and didn't, the report lines; no file names, places or paths.
