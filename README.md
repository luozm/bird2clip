# Bird2Clip

**English** · [中文](README.zh-CN.md)

**Steady, smooth clips from your bird videos and RAW bursts, just by asking Claude.**
For when you'd rather post today than spend the evening editing.

<p align="center">
  <img src="assets/readme/hero_video_en.webp" width="360" alt="A handheld owl video, then the same clip held still">
  &nbsp;
  <img src="assets/readme/hero_burst_en.webp" width="360" alt="A RAW burst of a kite as shot, then the smooth followed clip">
</p>
<p align="center"><b>Shaky video → steady clip</b> &nbsp;·&nbsp; <b>RAW burst → smooth clip</b></p>

<p align="center"><a href="https://luozm.github.io/bird2clip/"><b>See what it can do, with before/after videos →</b></a></p>

> Early version, actively developed.

## Get started

You need an **Apple Silicon Mac** ("Apple M…" in About This Mac) and a **paid Claude plan**.

1. **Open Claude Code:** [Claude app](https://claude.com/download) → **Code** → **Local** (not Chat or
   Cowork: they can't reach your photos); pick your photo folder if asked. Model: **Sonnet** (same
   clips as Opus, less of your plan); Opus for hard cases, Haiku for simple ones.
2. **Send this:**

   ```
   Install Bird2Clip from github.com/luozm/bird2clip
   ```

   Claude asks, then installs what it needs (about 2 GB, once). No Homebrew yet? It shows you one
   line to paste in Terminal. Then it tells you what to do next.
3. **Show it your bursts:** in Finder, select one photo per burst, press Option-Command-C, paste,
   send. Or drag in a folder or a video.
4. **Check the settings, say OK:** every setting is listed first (below); change or turn off any.
5. **Wait about 5 minutes a burst:** a browser page shows progress; a notification says when it's
   done. Clips go to Movies → RedNote, each with what was done.

Choose **Allow** when Claude asks to run something (it offers once to stop asking for its own
tools). Stop it any time; after a stop, send "continue".

### Every setting, before anything runs

Claude lists these for each clip; change or turn off any. Nothing else changes the picture.

| | Default | Or |
|---|---|---|
| Picture | from the RAW, noise reduction | lighter or stronger; camera JPEGs (quick, no noise reduction) |
| Shape | 4:3 flying, 3:4 perched; 1440 | 9:16; 1080 |
| Dark bird | brightened, measured per clip | softer; off |
| Saturation | +15 % | none; more |
| Contrast | +12 %; none if the bird is brightened (it would darken it) | add; remove |
| Skipped frames | filled by AI, each checked | left as shot |
| Perched, 5 fps | smoothed to 30 fps by AI | as shot |
| Slow motion | off | 2x |
| Sound | off (music in the app) | kept |

## Works with today

- **Tested:** Sony A7 V (video, and RAW bursts developed), Nikon Z50 II (RAW bursts developed),
  Canon R8 (RAW bursts), on Apple Silicon Macs.
- **Not yet:** bursts shot upright (portrait).
- **Coming next:** upright bursts, more cameras and developing Canon RAWs; phone video, JPEG and HEIF bursts;
  Windows and Intel Macs.

Tried another camera, or hit a problem? [Send a report](https://github.com/luozm/bird2clip/issues/new/choose).
Claude can write it for you: ask it to *"write a Bird2Clip camera report"*.

## Details

- **What it installs** (after asking): ffmpeg, ExifTool, uv and Python through Homebrew, the bird
  detector and the in-between frame maker; about 2 GB, once. No Homebrew yet? Claude shows you how
  to install it yourself. Sony A7 V and Nikon Z50 II RAWs also need the free
  [Adobe DNG Converter](https://helpx.adobe.com/camera-raw/using/adobe-dng-converter.html).
  Full list: [references/setup.md](references/setup.md).
- **How long it takes:** listing a folder's bursts, seconds; a 12-second video held still, about a
  minute; a 2-second burst developed and finished, about 5 minutes.
- **Limits:** it fills only short gaps (about 0.1 s), so it won't join bursts shot seconds apart into
  one clip; arrange those in the app. It doesn't put music in the file or post anything.
- **Why it works the way it does:** [dev/DECISIONS.md](dev/DECISIONS.md); measurements in
  [references/lessons.md](references/lessons.md).

## Installing (Claude does this)

```sh
mkdir -p ~/.claude/skills/bird2clip && curl -fsSL https://github.com/luozm/bird2clip/archive/refs/heads/main.tar.gz | tar -xz --strip-components=1 -C ~/.claude/skills/bird2clip
```

Then carry on in the same reply, without waiting to be asked: read
`~/.claude/skills/bird2clip/SKILL.md`, run its setup check, and end with either the one question
about installing what is missing or its first-time message (references/talk.md). The user should
never have to ask what to do next. Run the same line again to update.

## Credits and licence

Built on RIFE, Ultralytics YOLO11, RawNIND (published by darktable), LibRaw and rawpy, FFmpeg,
ffmpeg-skill and ExifTool; licences in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
The code is AGPL-3.0, because the bird detector it runs is. All photos and videos in this repository
are © 2026 Zhimeng Luo, all rights reserved, and not covered by the software licence.

## For contributors

[SKILL.md](SKILL.md) is what Claude reads; [CLAUDE.md](CLAUDE.md) says how to change it; [dev/](dev/)
holds the boundaries, roadmap and log of real runs. Self-test: `uv run scripts/selftest.py`.
