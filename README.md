# Bird2Clip

**English** · [中文](README.zh-CN.md)

**Steady, smooth clips from your bird videos and RAW bursts, just by asking Claude.**

<p align="center">
  <img src="assets/readme/hero_video_en.webp" width="360" alt="A handheld owl video, then the same clip held still">
  &nbsp;
  <img src="assets/readme/hero_burst_en.webp" width="360" alt="A RAW burst of a kite as shot, then the smooth followed clip">
</p>
<p align="center"><b>Shaky video → steady clip</b> &nbsp;·&nbsp; <b>RAW burst → smooth clip</b></p>

<p align="center"><a href="https://luozm.github.io/bird2clip/"><b>See the full guide, with before/after videos →</b></a></p>

> Early version, actively developed.

## What it does

Tell Claude what you shot, and get clips ready to post.

- **A perched bird on video**: held still, as if on a tripod.
- **A bird in flight**: followed by a smooth virtual camera.
- **A folder of RAW bursts**: each burst you pick becomes a clip, developed from the RAW, with
  missed frames filled and slow motion that doesn't stutter.

Your photos are only read, nothing is uploaded, and every frame your camera took is kept.

## Get started

You need an **Apple Silicon Mac** and a **paid Claude plan** (Pro or higher).

1. **Open Claude Code on your Mac**: in the [Claude desktop app](https://claude.com/download), the
   **Code** tab, set to **Local**. Chat and Cowork can't reach your photos.
2. **Send this message:**

   ```
   Install Bird2Clip from github.com/luozm/bird2clip
   ```

That's all. Claude installs it, asks before adding anything else it needs, and shows you what it can do.

### Installing (Claude does this)

```sh
mkdir -p ~/.claude/skills/bird2clip && curl -fsSL https://github.com/luozm/bird2clip/archive/refs/heads/main.tar.gz | tar -xz --strip-components=1 -C ~/.claude/skills/bird2clip
```

Then read `~/.claude/skills/bird2clip/SKILL.md` and follow it: its setup check, then the menu for
a new user. Run the same line again to update.

## Works with today

- **Tested:** Sony A7 V (video, and RAW bursts developed), Nikon Z50 II (RAW bursts developed),
  Canon R8 (RAW bursts), on Apple Silicon Macs.
- **Coming next:** more cameras and developing Canon RAWs; phone video, JPEG and HEIF bursts;
  Windows and Intel Macs.

Tried another camera, or hit a problem? [Send a report](https://github.com/luozm/bird2clip/issues/new/choose).
Claude can write it for you: ask it to *"write a Bird2Clip camera report"*.

## Thanks to

[RIFE](https://github.com/nihui/rife-ncnn-vulkan) for the frames made in between,
[Ultralytics YOLO11](https://github.com/ultralytics/ultralytics) for finding the bird,
RawNIND (published by [darktable](https://www.darktable.org/)) for the AI denoise on the RAW,
LibRaw and rawpy, [FFmpeg](https://ffmpeg.org/), ffmpeg-skill, [ExifTool](https://exiftool.org/),
PyTorch, NumPy, OpenCV and uv. Licences are in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

## Licence

AGPL-3.0, because the bird detector it runs is AGPL-3.0. The photos and videos in `assets/` are
© 2026 Zhimeng Luo, all rights reserved, and are not covered by the software licence.

## For contributors

[SKILL.md](SKILL.md) is what Claude reads. [CLAUDE.md](CLAUDE.md) says how to change the skill.
[dev/](dev/) holds its boundaries, the decisions behind it, the roadmap and the log of real runs.
Run the self-test with `uv run scripts/selftest.py`.
