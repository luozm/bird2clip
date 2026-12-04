# Roadmap

## Before publishing

1. ~~**Standalone.**~~ Done for Sony, Canon and Nikon RAWs.
2. ~~**Copy in ffmpeg-skill.**~~ Done: `vendor/ffmpeg-skill`.
3. ~~**Setup step.**~~ Done in SKILL.md; Macs with Homebrew only.
4. ~~**Destinations.**~~ Done: one file per clip; 4:3 for wide action, 3:4 for a perched bird, 9:16 if asked.
5. ~~**Chinese or English.**~~ Done: the user's language; `references/zh.md` has the Chinese wording.
6. **Any camera:** vertical frames, JPEG/HEIF bursts, log and HDR video, phone video, 1080p sources.
7. ~~**Self-test.**~~ Done: `uv run scripts/selftest.py` (lock).
8. **Scrub personal details** (lessons.md, docstrings). Write a README. Link the guide page to the
   GitHub repo. Licence done: AGPL-3.0, third parties in `THIRD_PARTY_NOTICES.md`.
9. **Trials on other photographers' material**, logged in [TRIALS.md](TRIALS.md); follow on real flight video.
10. ~~**Guide page.**~~ Done: `assets/guide/index.html`, opened for a new user.
11. **Pick page:** the burst sheet as one offline page. Tick bursts, fix a species, copy
    one line back to Claude. Optional; the chat way stays, and clips are still reviewed in chat.

## Later

- **Compare denoisers** on the Lightroom-edited frame: RawNIND (now), greycard-denoise-raw, MMNet;
  fine feather lines at 1:1, background noise, time, shimmer over a clip.
- **RAW development: next.** Canon R8 untested (network drive dropped out); vertical frames; other
  colour patterns than RGGB; a quicker preview of one frame before a whole burst.
- **The judge misses see-through wings** (RIFE blending a wing the same way forward and backward):
  held 9 of 19 broken frames. A second measure for blends, or a better in-between model.
- **Windows.** RIFE and the detector both have Windows builds; paths and GPU need work.
- **From ffmpeg-skill:**
  - speed ramp: slow only the take-off or the catch;
  - freeze frame on the peak moment;
  - straighten a tilted horizon;
  - denoise for dawn and dusk footage;
  - keep the bird's song and cut wind noise;
  - a watermark or name card;
  - blur people or number plates;
  - a GIF preview.
- **Location privacy:** check that no output carries GPS (nests and rare birds).
