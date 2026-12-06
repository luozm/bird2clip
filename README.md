# Bird2Clip

**English** · [中文](README.zh-CN.md)

> **Using Bird2Clip?** Start at the [guide](https://luozm.github.io/bird2clip/): what it does and how
> to begin. This page is for developers. It describes the newest code, which can be ahead of the
> release you install; what each release brought is in the [changelog](CHANGELOG.md).

> **An agent asked to install Bird2Clip:** run this one line. It installs the latest release, not
> this branch (the same line updates it), and its setup check, which only reads:
>
> ```sh
> mkdir -p ~/.claude/skills/bird2clip && curl -fsSL https://github.com/luozm/bird2clip/releases/latest/download/bird2clip.tar.gz | tar -xz --strip-components=1 -C ~/.claude/skills/bird2clip && sh ~/.claude/skills/bird2clip/scripts/setup.sh
> ```
>
> Then do what the check prints (`next:`), following `~/.claude/skills/bird2clip/SKILL.md`, in the
> same reply: the one question about installing what is missing, or the first-time message. The
> user should never have to ask what to do next.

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

You need an **Apple Silicon Mac** and a **paid Claude plan**.

1. **Open Claude Code:** in the [Claude app](https://claude.com/download), **Code** → **Local**. Model: **Sonnet**.
2. **Send this** (choose **Allow** when it asks):

   ```
   Install Bird2Clip from github.com/luozm/bird2clip
   ```

3. **Claude guides you from there.**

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

## Coming next

- **More ways to run it:** Claude's free plan (as a plugin), and other AI apps besides Claude Code.
- **More cameras and brands:** Fujifilm, OM System, Panasonic and more; developing Canon RAWs;
  bursts shot upright; phone video; JPEG and HEIF bursts.
- **More computers:** Windows and Intel Macs.

**Help us test.** Bird2Clip should work with most Sony, Canon and Nikon cameras, and we want every
brand, but we only have a few cameras to try. Tried it with yours?
[Send a camera report](https://github.com/luozm/bird2clip/issues/new?template=camera.yml): what
worked and what didn't. That's how a camera gets on the tested list, and how we know which brand to
add next. Something broke? [Tell us](https://github.com/luozm/bird2clip/issues/new?template=problem.yml).
Claude can write either for you: ask it to *"write a Bird2Clip camera report"*.

## Details

- **What it installs** (after asking): ffmpeg, ExifTool and uv, the bird detector and the
  in-between frame maker, once, into its own folder: no password and no Homebrew. Each download is
  pinned and checked; the list, with sizes: [scripts/tools.txt](scripts/tools.txt). Developing
  Sony A7 V and Nikon Z50 II RAWs also needs the free
  [Adobe DNG Converter](https://helpx.adobe.com/camera-raw/using/adobe-dng-converter.html), whose
  installer asks for your password; their camera JPEGs need nothing.
- **How long it takes:** listing a folder's bursts, seconds; a 12-second video held still, about a
  minute; a 2-second burst developed and finished, about 5 minutes.
- **Limits:** it fills only short gaps (about 0.1 s), so it won't join bursts shot seconds apart into
  one clip; arrange those in the app. It doesn't put music in the file or post anything, and leaves out where and when you filmed unless you ask (a nest stays hidden).
- **Which model:** Sonnet for most clips (the same clips as Opus, on less of your plan); Opus for
  hard cases (a bird that's hard to spot, a whole card of bursts); Haiku for simple ones.
- **Why it works the way it does:** [dev/DECISIONS.md](dev/DECISIONS.md); measurements in
  [references/lessons.md](references/lessons.md).

## Credits and licence

Built on RIFE, Ultralytics YOLO11, RawNIND (published by darktable), LibRaw and rawpy, FFmpeg,
ffmpeg-skill and ExifTool; licences in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
The code is AGPL-3.0, because the bird detector it runs is. All photos and videos in this repository
are © 2026 Zhimeng Luo, all rights reserved, and not covered by the software licence.

## For contributors

[SKILL.md](SKILL.md) is what Claude reads; [CLAUDE.md](CLAUDE.md) says how to change it; [dev/](dev/)
holds the boundaries, roadmap and log of real runs. Self-test: `uv run scripts/selftest.py`.
