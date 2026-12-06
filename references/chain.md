# The chain by hand

`make.py` runs all of this in one command (SKILL.md). Use these steps only to redo one step, or for
something `make.py` does not do; `BC`, `WORK` and `OUT` as in SKILL.md.

## A video of a perched bird

1. `sh BC/run.sh fs.py look SRC --tiles 4x3 -o WORK/sheet.png`, then a full-size frame
   (`sh BC/run.sh fs.py look SRC --at T --width 3840 -o WORK/at_T.png`): where the bird sits at the reference frame (default the first).
2. Window: the delivery size at native pixels, bird near the centre; `--at X,Y` is its
   top-left in the source. `sh BC/run.sh lock.py SRC --size 1080x1440 --at X,Y --render WORK/locked.mp4`.
   `out_of_room_frames`: move `--at` toward the centre or say which seconds stay unlocked;
   `weak_match_frames`: look at them.
3. `sh BC/run.sh checklock.py WORK/locked.mp4`: done at PASS; a FAIL lists each slip with its
   time: look, re-lock (another `--ref-time`, more room), run again. Then "Finish".

## A video of a flying bird

1. `sh BC/run.sh detect.py SRC -o WORK/boxes.json`: the bird in each frame (offline). Look at a
   sheet of frames where it found none.
2. `sh BC/run.sh follow.py SRC --boxes WORK/boxes.json --size 1080x1440 --render WORK/followed.mp4`.
   Read its line: the mode it chose (`scene` when the camera measurement is confirmed,
   `frame` against plain sky), `bird whole N/N`, background jerk. Then "Finish".

## Bursts

1. `sh BC/run.sh bursts.py list SRCFOLDER --sheet WORK/bursts`: look at every sheet (two crops of
   the bird per burst) and add species (your read) and flying, perched or mixed to each line.
   Show the list, only the species asked for if one was, and let the user pick. Recommend from
   a contact sheet of each candidate's first export, never from the numbers alone.
2. Each pick: `sh BC/run.sh bursts.py export SRCFOLDER --first DSCa --last DSCb -o WORK/bA
   --develop` (drop it if the user chose the camera's JPEG; compare a frame with `WORK/bA/jpg/`), then
   `sh BC/run.sh follow.py WORK/bA/clip.mp4 --boxes WORK/bA/burst.json --size 1920x1440 --render
   WORK/bA.mp4` (`1440x1920` for 3:4), with `--mode lock` for a perched burst.
3. A burst with missed frames: `sh BC/run.sh interp.py WORK/bA.mp4 --fill WORK/bA/burst.json
   -o WORK/bA_filled.mp4` (5 fps, perched: `--to-fps 30`). Each made frame is judged: a broken
   one is held (a real one in its place), or cut off where the camera slowed. Say what it held or cut.
4. Look at the RIFE frames where the bird moves fastest (`sh BC/run.sh fs.py look CLIP --at T -o WORK/at_T.png`, one each): each should read
   as a photo (the judge misses see-through wings). Then "Finish" per clip, numbered in `OUT` in order shot.

## Finish (every clip)

1. **Slow motion**, if chosen: `sh BC/run.sh interp.py CLIP --slow 2 -o WORK/slow.mp4` (picture
   only; broken made frames held, as in "Bursts" step 3); check its RIFE frames as in "Bursts" step 4.
2. **Dark bird**, on every video and undeveloped burst: `sh BC/run.sh shadows.py CLIP -o WORK/open.mp4`
   (`--amount 0.5` softer). It measures how far, as develop.py does, and copies a clip whose bird is
   not dark; look at 3 frames for a halo or a wing left dark.
3. **Grade**: `sh BC/run.sh fs.py color CLIP --correct --contrast 1.12 --saturation 1.15 --lift -0.02
   --legalize bt709 --quality 14 -o WORK/g.mp4` (a developed burst, or any clip whose bird was
   opened: `--saturation 1.15` alone, as the contrast puts the opened bird back to black), then `sh BC/run.sh fs.py color WORK/g.mp4 --retag bt709 -o
   WORK/graded.mp4` (the grade mislabels its file BT.601); show `sh BC/run.sh fs.py look CLIP --at T --compare WORK/graded.mp4 -o WORK/compare.png`.
4. **Sound and metadata**: `sh BC/run.sh finish.py WORK/graded.mp4 -o OUT/<n>-<what>-<first frame>.mp4`:
   muted, and nothing of the source's metadata, such as where and when it was filmed; `--sound`
   keeps the sound (ask about voices or handling noise), `--keep-metadata --source SRC` the metadata.
5. **Check**: `sh BC/run.sh fs.py check OUT/... --platform custom --aspect 4:3 (3:4, 9:16) --no-loudness
   --expect-identity S:M` and `sh BC/run.sh fs.py look OUT/... --tiles 6x2 -o WORK/final_sheet.png`. Report `Done:` (file, length, size,
   fps), `Steps:`, `Check:`, `Look:`, `Notes:` and the lock line (`Lock: PASS, largest jump N px, drift
   M px`) or follow line (mode, bird whole, background jerk). Motion was measured: ask the user to watch once.

