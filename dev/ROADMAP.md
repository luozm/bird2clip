# Roadmap

## Before publishing

1. ~~**Standalone.**~~ Done for Sony, Canon and Nikon RAWs.
2. ~~**Copy in ffmpeg-skill.**~~ Done: `vendor/ffmpeg-skill`.
3. ~~**Setup step.**~~ Done in SKILL.md; Apple Silicon Macs; the user installs Homebrew if missing.
4. ~~**Destinations.**~~ Done: one file per clip; 4:3 for wide action, 3:4 for a perched bird, 9:16 if asked.
5. ~~**Chinese or English.**~~ Done: the user's language; `references/zh.md` has the Chinese wording.
6. **Any camera:** vertical frames, JPEG/HEIF bursts, log and HDR video, phone video, 1080p sources.
7. ~~**Self-test.**~~ Done: `uv run scripts/selftest.py` (lock).
8. ~~**Publish.**~~ Done: personal details scrubbed, README, the guide on GitHub Pages and linked to
   the repo; AGPL-3.0, third parties in `THIRD_PARTY_NOTICES.md`.
9. **Trials on other photographers' material**, logged in [TRIALS.md](TRIALS.md); follow on real flight video.
10. ~~**Guide page.**~~ Done: `assets/guide/index.html`, opened for a new user.
11. ~~**Name and front page.**~~ Done: Bird2Clip in both languages; the guide redesigned for a
    photographer who knows Claude but not code (light, two before/after tiles, a slider for the RAW);
    a short README in English and Chinese; development notes moved to `dev/`.

## Next

1. **Set and review page.** Each clip's settings (shape, slow motion, developed or JPEG) set on one
   page before the work, and the finished clips side by side afterwards, each kept or redone.
   Copy one line back to Claude; the chat way stays.
2. **Usable bursts of the same moment.** For one bird at about the same time: which bursts can be
   used, and where they join across missed frames or a change of speed.
3. **Pick grid.** The burst sheet as moving previews: tick bursts, fix a species.
4. **Launch:** the steps in [LAUNCH.md](LAUNCH.md) (v0.1.0 tagged).
5. **Test on an Intel Mac and on a clean Mac** (at least a sandbox or a fresh user account): the
   install from nothing, Homebrew missing, and the whole chain. "Works with today" says Apple
   Silicon until then.

## Later

- **Compare denoisers** on the Lightroom-edited frame: RawNIND (now), greycard-denoise-raw, MMNet;
  fine feather lines at 1:1, background noise, time, shimmer over a clip.
- **RAW development: next.** Canon R8 untested (network drive dropped out); vertical frames; other
  colour patterns than RGGB; a quicker preview of one frame before a whole burst.
- **The judge misses see-through wings** (RIFE blending a wing the same way forward and backward):
  held 9 of 19 broken frames. A second measure for blends, or a better in-between model.
- **Windows.** RIFE and the detector both have Windows builds; paths and GPU need work.
- **Cowork mode.** Today it runs commands in a Linux VM without the Mac's GPU and reads only
  connected folders, so the chain would not run there. Revisit if that changes.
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
