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

You need an **Apple Silicon Mac** (Apple menu → About This Mac shows "Apple M…") and a **paid
Claude plan** (Pro or higher).

1. **Open Claude Code on your Mac**: in the [Claude desktop app](https://claude.com/download), the
   **Code** tab, set to **Local**. Chat and Cowork can't reach your photos. If it asks which folder
   to work in, choose the one that holds your bird photos (it is only read).
2. **Send this message:**

   ```
   Install Bird2Clip from github.com/luozm/bird2clip
   ```

   Claude asks before installing what it needs: about 2 GB, once. With no Homebrew on your Mac yet,
   it walks you through pasting one line into Terminal (about 10 minutes). Then it tells you how to
   start, without being asked.
3. **Make your first clip:**
   - **Pick:** in Finder, select one photo from each burst you want, press Option-Command-C, paste
     into the message and send. Or drag in a folder or a video.
   - **Say OK:** Claude shows the birds it found and lists every setting it suggests: noise
     reduction, brightening a dark bird, colour, AI-filled frames, shape. Change or turn off any.
   - **Wait:** about 5 minutes a burst. A page in your browser shows how it's going, and a
     notification says when it's ready. The clip lands in your Movies folder.

**Along the way:**

- Claude asks before it runs anything on your Mac: choose **Allow**. It offers once to stop asking
  for its own tools.
- Nothing changes the picture without being on that list, and each clip's report says what was done.
- You can stop it any time.
- If a job stops halfway (your plan's limit, say), send "continue" later. Finished clips are kept.

**Which model** (the model menu under the message box):

- **Sonnet** for most clips: the same clips as Opus, on less of your plan.
- **Opus** for hard cases: a bird that's hard to spot, a whole card of bursts to sort.
- **Haiku** for easy ones: one burst or one video, with your choices already said.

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
