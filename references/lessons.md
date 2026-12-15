# Lessons from real clips

What was measured, and why the scripts are built the way they are. Calibration clip:
Sony A7 V, a perched Great Horned Owl: 12 s, 3840x2160,
59.94 fps, HEVC 10-bit 4:2:0 tagged BT.709, PCM stereo, one data track.

## Why a crop-path lock, not ffmpeg's tripod stabilizer

- ffmpeg-skill's `stabilize.py --tripod` (vidstab) on the full 4K frame analysed ~120 of 720
  frames in 10 minutes: about an hour per pass. On a 1440x1920 cut it took ~10 min.
- Tripod mode loses the lock once the camera has drifted more than about 1/7 of the
  frame's short side from the reference (~205 px on a 1440-wide cut). On the owl clip a
  slow tilt at 1.6 s crossed that line: 25 frames jumped up to 184 px, then snapped back.
  The repair was measuring those frames by hand and splicing in a crop-path render.
- `lock.py` does that measurement for every frame in one pass over the whole source frame:
  50 s for the owl clip, drift from frame 0 at most 3 px over 12 s, no slip. It corrects
  shift only. A handheld long lens rolls very little; when a clip shows visible rotation,
  that is the case for ffmpeg-skill's `stabilize.py` (not copied in).

## Measuring

- Shifts are measured on detail (image minus its blur), with a Hann window. A flat
  (Tukey) window was tried: 26 small jumps instead of 9, drift 5.7 px instead of 3,
  because swaying moss at the edges outvoted the branch and the bird's body in the centre.
- Measuring at full size (`--scale 1`) took 3.5x longer and was no steadier.
- The crop path moves in whole 2-pixel steps (fit.py refuses odd offsets: 4:2:0 chroma),
  so a good lock still steps up to ~4 px between frames: 3.8 px for `lock.py`, 3.4 px
  for vidstab tripod on its good stretches. A slip is tens of pixels (40-121 px on the
  owl clip). Hence `checklock.py --max-jump 6`.
- `checklock.py` caught the vidstab slip at 1.65 s in 11 s of running.

## ffmpeg-skill behaviours that cost time

- `color.py --correct` with FFmpeg 9.1 writes BT.709 pixels but labels the MP4 wrapper BT.601
  (bt470bg); the H.264 stream inside says BT.709. A player that trusts the wrapper shifts colour
  1 to 2 levels (greens up, reds and blues down). `color.py --retag bt709` fixes the label
  without re-encoding. Every clip graded before 2026-12-03 carries the wrong label.
- A writing tool with no `-o` writes `<name>_<suffix>` beside its input. `loudness.py`
  is one: it normalises, it does not only measure. Run on the source, it left a 228 MB
  `<name>_loudnorm.MP4` in the photo library, found and deleted a day later.

- `look.py --at T` returns the first frame at or after T, so asking for a frame's
  middle (n + 0.5 frames) returns frame n + 1. Measurements labelled by `--at` times are
  one frame late; that put a hand-made crop path one frame off (12-15 px hops).
- `look.py --tiles` will not sample finer than about every other frame; asked for more,
  it silently falls back to a single row.
- `stabilize.py --dry-run` still runs the slow analysis pass.
- `fit.py --crop-path` takes one point per frame (`lock.py` writes ~700 for 12 s at 60
  fps) and needs even x and y.
- Sony clips carry a data track an .mp4 cannot hold: fit.py reports it and re-encodes
  without it. Harmless.
- `caption.py --transcribe` finds whisper-cli but it fails (no model installed).

## Following a flying bird (follow.py)

Calibrated on 16 Snail Kite flight bursts (Sony A7 V, 600 mm, 30 fps).
- The tripod lock is the wrong tool for flight: the camera panned ~6,700 px in one 3 s burst.
- Pinned to the bird's box, the background jerked 23 px a frame (worst 189). Smoothing the
  bird's place in the frame left the hand's shake in the treeline (16 px). Smoothing its path
  through the scene, camera motion measured on the background with the bird masked: 3.6 px.
- Smoothing ends need odd reflection: plain reflection makes the virtual camera brake at both
  ends of every burst (20-68 px jumps there).
- Keeping the whole bird in frame must be done in scene coordinates; done in the frame it put
  the hand's shake back (median jerk 1 px -> 24-40 px).
- Against plain sky the camera match locks onto something fixed (dust, compression blocks) and
  reads ~0 px while the camera pans 200 px a frame. The cross-check is a second, plain (not
  whitened) match on the land only: trusted bursts had 2-13 % of steps far apart (> 0.6 % of
  the frame width), plain sky 46-54 %. Under 25 %: scene; else frame. A bird mask grown by half
  its box each side kept the detector's slightly different boxes from tipping the landing.
- A single failed match shows as one frame off the line through its neighbours; a repeated
  (missed) frame really does have a zero step, so it is never "fixed".
- Checking a render by measuring its own background failed: fast flow over a blurred,
  repetitive treeline aliased (read 0 or +124 px for a true -118), and sky has nothing to
  measure. What held: the render matches its path (to 2.7 px), the bird box stays inside the
  window, and the cross-check above.
- Window = bird width / 0.40, at most 0.8 of the frame's height (room to move); a close bird
  pressed the window to the frame edge in up to 45 of 62 frames, which is fine.
- What to follow, the box's centre or the body's: on the camera JPEGs, the detector's mask, how far
  each point strays from an even path frame to frame (median, as a share of the box's diagonal;
  the camera's own shake is in all three). A 10 fps osprey (18 frames): box centre 57 %, the mask's
  centre 48 %, its thickest part 49 %; the worst tenth 96, 73 and 75 %. A 30 fps landing (51
  frames): 5.2, 4.6 and 5.4 %. The mask's centre is steadier where wings swing the box and no worse
  where they don't; the thickest part gains nothing over it.
- The camera's own pan, its shake out (`--mode pan`), stands on the camera's measured movement. On a
  4K flock over surf the two measures disagreed badly in 48 % of steps (median 20 px, 90th 241),
  where trusted bursts run 2-13 %: the waves and the birds move too. Smoothed anyway, the window
  was thrown across the photo (0 to 2382 px; the background jumped 936 px at worst), so an
  untrusted measure falls back to as shot. On a made-up pan with a 5 px shake: jerk 0, the window
  moved 16 px against a 50 px pan.
- A take-off is a landing played backward: the landing burst reversed held the whole bird in 62 of
  62 frames, off centre and background jerk as forward (55 / 209 px, 2.1 / 6.8 px).

## Bursts (bursts.py)

- Runs: frames chained at most 250 ms apart, split where a pause
  exceeds 3.5x the run's usual interval. The kite sequence's 200 ms gaps were a 5 fps perched
  run, and the flight bursts were 1.3-5 s apart: no 200 ms gaps to fill in flight.
- The last frame of one burst came 234 ms after the rest (33 ms apart): another moment, split off.
- Near the landing the camera fell from 30 to ~12 fps (83 ms, buffer filling); 3.5x keeps those
  in the run, and RIFE remakes the missed frames. A repeated frame there looked like 5 fps.
- Pictures: each ARW's embedded JPEG (`JpgFromRaw`, 7008x4672, ~4.5 MB). LibRaw 0.22 and macOS
  could not read the A7 V's compressed RAWs (2026-12); RAW development is left out on purpose.
- Times come from EXIF. Against the app records used before: the same bursts, times, rates and
  missed counts on every burst whose files were all present (Sony 85, Nikon 43; Canon's rates
  were wrong before).
- A 40 fps Canon records time to 10 ms, so its 25 ms gaps read 20 and 30. The median called it 30
  fps, and 62 real frames shared 47 places. The mean of the ordinary gaps gives 40.
- Reading times from a copy of each file's first 256 KB: 863 CR3s on a network drive took 9 s,
  where exiftool on the whole files took 115 s. 39 of 1200 NEFs carry the sub-second past there
  and are read whole.
- The full-size embedded JPEG is `JpgFromRaw` on all three brands covered (Sony, Canon, Nikon).
- Flying or perched from motion between frames (camera pan; bird against scene), 152 labelled
  bursts: no threshold worked. A perched bird being panned onto moves as much as a flying one.
  Two crops of the bird per burst on a sheet show it, and the species, at a glance.
- The list with sheets takes 12 s for 71 bursts: the detector loads while the pictures come out,
  looks at 640 px (found the bird as often as at 1024) and decodes JPEGs small. Export runs it
  beside the encode, so a long export takes no longer than when boxes were looked up.
- `detect.py` (yolo11l-seg, COCO bird/kite/airplane) against those records: box centres 4-6 px
  apart in flight (median), the same modes and metrics from follow.py. On a perched bird its box
  is 9 % narrower, so the locked bird comes out about 9 % larger in the frame.

## In-between frames (interp.py)

- RIFE (rife-ncnn-vulkan, model rife-v4.6) against ffmpeg's `minterpolate` on the Snail Kite
  landing, where the camera fell to ~12 fps (83 ms gaps): minterpolate turned a fast wing
  flick see-through and doubled; RIFE drew a solid wing. On a perched bird at 5 fps both
  were clean; RIFE was preferred. RIFE's `-u` (UHD) changed nothing at 1440x1920.
- RIFE's folder mode puts output frame i at input time i x N / count. Asking for N x k
  frames lands every k-th exactly on a real frame (checked: decoded pixels identical);
  asking for (N - 1) x k + 1, the natural count, dropped real frames (3 frames -> 5 lost
  the middle one). interp.py asks for N x k and drops the k - 1 past the last frame.
- About 0.25 s a frame at 1440x1920 on this Mac (123 frames, encode included: 33 s).
- Comparing two clips with ffmpeg's `psnr` across different frame rates misaligned the
  frames (identical frames scored 24 dB); compare decoded frames one by one instead.
- RIFE breaks where a wing turns over between two frames (top or bottom of a beat, 33 ms
  apart at 30 fps): a dark blob with feet or tail adrift, or a see-through wing. One such frame
  in a 2x slow clip reads as a jump. On five snail kite flight bursts, 19 made frames
  were broken by eye (of 308).
- judge.py makes each made frame again backward and compares (share of the bird where the two
  differ by over 40): broken frames scored 0.05 to 0.12 against clip medians of 0.017 to 0.036.
  Threshold 3x the median and 0.06 (or 0.12) held 9 of the 19 and 11 others, mostly soft.
  Tried and dropped: the detector's confidence and outline area (unchanged on broken frames),
  closeness to a cross-fade, and remaking a real frame from two steps away (no separation).
- Holding a real frame in a broken one's place costs one 1/30 s pause; holding where the camera
  slowed repeats frame after frame, which is the stutter the old clips had, so there the clip is
  cut instead. On the bursts here every slowing came at the end, after a full buffer: 30 fps fell
  to about 14 for the last 0.5 to 0.9 s (missed frames 2 or 3 in a row, 80 to 90 ms gaps). Of two
  such bursts, the landing's eleven made frames looked right (scores 0.04 at most) and were
  kept; the other's eight broke (0.03 to 0.13) and the clip was cut to its frames on time.

## Dark bird on every clip (shadows.py)

- Camera JPEGs, landing, no lift: the bird's darkest 10 % at 1 of 255. With shadows.py measuring the
  amount as develop.py does: lift 1.7, darkest 10 % at 37; developed from the RAW: 35.
- The old shadows.py lift (1.7 at 0.7 strength, floor 0.05, then the contrast grade) on a flight against
  sky: darkest 10 % at 48; measured, saturation-only grade: 64, with no halo on the sky.
- A bird whose in-focus dark tones are already at 45 of 255 or more (the owl) gets no lift: the clip
  is copied, so its frames stay exactly as before.

## Tokens (make.py)

- Every model call re-reads the whole conversation, so the number of calls drives the total, and
  each image stays in it for every later call. One burst job by the steps: 34 calls, 9 images,
  2.65 M tokens read; with make.py: 10 calls, 4 images, 0.52 M. The skill itself (about 23 k) is read once.
- In the old run, images were the largest share (0.78 M of 2.65 M), then commands outside the scripts
  (listing, moving files, waiting on background jobs: 8 calls).
- The sheet's crops at the made frames showed what the old run found by opening frames one at a time:
  a smeared tail at touchdown, a blurred wing in a slowed flight (judge 0.067, kept).
- A 4K perched video at 3:4 1440x1920 leaves the lock 240 px of vertical room; the owl clip's
  handheld drift took 58 frames past it. 1080x1440 leaves 720 px and held.

## Delivery

- The gentle grade (`--contrast 1.12 --saturation 1.15 --lift -0.02`) was approved on
  an overcast, flat clip: deeper shadows, the owl's rust tones stand out.
- Fewer encodes keep detail: source → lock render (CRF 12) → grade (CRF 18) → mute (copy).
- `python3` outside a project venv (Homebrew) has no numpy; the scripts declare it inline
  and `uv run` fetches it.

## RAW development (develop.py)

- Against the photographer's Lightroom edit of one landing frame (denoise, a bird mask with the
  shadows opened), the bird's tones at delivery size: Lightroom 2/50/95 % = 12/47/121 of 255;
  camera JPEG with our first lift 25/44/128 (flat, grey); developed now 8-15/43-44/114-116.
- What made the difference, in order: holding the blacks while raising local contrast (the first
  lift raised blacks most), denoising on the sensor data (RawNIND), and a mask on the bird.
- RawNIND Bayer model: 12 tiles (2800x2000 px) in 1 s on Apple's GPU, equal to the CPU result; a
  whole frame 4-5 s. A plain RAW without it was noisier in the sky than the camera's JPEG.
- Lifting inside the bird's outline (detected four ways, pulled onto its edges) left a visible edge
  against trees: a pale rim and a cut-out look, seen at once by the photographer on the delivered clip.
  Now a soft ellipse, 1.25 times the bird's box and fading over 0.7 of that again, as a radial filter
  is drawn; its box is the widest of five neighbours and averaged over five frames, so it glides.
- Lifting the trees inside the ellipse with the bird's local contrast and texture raised their grain
  20-fold (fine detail 0.23 to 4.3 of 255). Local contrast, sharpening and the JPEG's detail now go
  only where the picture is sharp: the energy of 1-4 px detail, 0.3 to 14 on the bird, 0.26 at
  most on the trees and sky behind it (focus() in _birdlight.py). Trees: 0.29.
- Backlit wings stayed black, two causes. The grade's contrast 1.12 (pivot at mid-grey) took the
  bird's dark tones from 8-16 of 255 to 1-2; its `--lift -0.02` alone to 3-11. And the lift held
  everything under 0.05 (13 of 255) back, where a backlit wing sits (camera JPEG: 7-10). Now the
  lift starts at 0.012 and its amount is chosen per burst to bring the bird's dark tones to 45
  (the Lightroom edit's middle was 47), 1.7 to 4.5: on six bursts 1.7 to 4.2, the most where the bird was backlit or against cloud.
  Developed bursts are graded with saturation alone.
- The denoiser took most of the finest feather detail: on the pale wing 1.4 of the camera JPEG's
  4.7 (1-px band), 3.4 of 5.1 (1-3 px). Unsharp masking could not bring it back (2.6 at most; the
  detail is gone, not soft). 0.6 of the JPEG's own finest detail, where sharp, gives 5.5 / 4.9:
  as crisp as the camera's picture, without its noise in the trees. The photographer's words before:
  "the bird is not as clear as the original burst".
- Tone from quantiles of the camera JPEG's luma; colour as a smooth function of brightness and
  colour fitted with every colour counting alike. Fitted on all pixels, the sky won and the grass
  went grey. Matched within 1.4-4.4 of 255 on average.
- Blown light must be clipped after white balance, or it turns cyan.
- The camera JPEG does not lie on the RAW by whole pixels. On a Nikon Z50 II, after the whole-pixel
  placing, tiles across the picture were off by 1.9 px in the middle (95 %: 4.9); fitted as a move
  (2.0, -2.0 px) and a stretch from the centre, 0.17 px (95 %: 0.6) were left. Its detail put back
  where it was drew a light line along a waxwing's back against the sky; lined up, none, and the
  bird's fine detail went from 2.6 to 3.5 of 255 (the camera JPEG: 3.7). A Sony A7 V JPEG lay on its
  RAW already (0.0 px on average, 0.2 at most).
- On its side, the bird finder took a branch at a waxwing photo's edge for the bird (0.64): the lift
  went there, the bird's dark tones moved 28 to 32 of 255 (colour matching alone); found stood up, 28 to 59.
- Camera JPEG noise (_birdlight.noise, the finest detail's spread in the flattest patches, of 255):
  0.25 at ISO 220 in sun (Nikon), 1.45 at ISO 2000 (Sony), 6.3 at ISO 12800 (Sony, dusk), 6.1 at ISO
  25600 (Nikon). At a clip's size the camera JPEG was the sharpest at 0.25 and 1.45 (fine detail on
  the bird 3.7 and 5.7, against 2.6 and 4.1 developed); at 6 its grain shows. A waxwing lifted 1.7
  showed no JPEG blocks at a clip's size; at 2x they show on its belly.
- The same measure on 60 photos of the owner's (Sony A7 V and Nikon Z50 II, about evenly by ISO):
  ISO 100-400 0.1 to 0.6, 500-800 0.5 to 1.0, 1000-2000 1.0 to 1.8, 2500-5000 1.7 to 2.7, 8000 and up
  3.2 to 6.8. A clip from the JPEGs against one from the RAW, all else the same: at 0.26 2.3 MB and 3.2,
  at 0.42 4.0 and 4.7 (the two alike to look at), at 0.78 9.5 and 2.7 (the grain plain in the
  background at full size, the RAW's clean), at 1.45 34 and 13. Hence the line at 0.5.
- A Nikon flight burst at 10 fps smoothed to 30 as if perched (a test of the sheet, not a default): the judge held
  6 of 44 made frames; of the 8 it scored highest after them, 0.069 to 0.108, four were plainly broken (a blob,
  a body smeared away, a doubled head, a warped wing), against 0.027 to 0.044 for clean made frames of a landing.
  The handheld 5 fps owl, made as shot: every made frame 0.000 to 0.001, none broken to look at.
- Three frames in parallel ran a 24 GB Mac into 11 GB of swap; whole-frame float arrays a strip at a time, two in parallel.
- LibRaw 0.22.1 opens the Nikon Z50 II's NEF but without a colour matrix; Adobe's DNG has one (ColorMatrix2).
