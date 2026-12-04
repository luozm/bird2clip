# bird-clip

A [Claude Code](https://claude.com/claude-code) skill that turns bird videos and RAW bursts into
short clips ready to post on RedNote (小红书) or anywhere else. You talk to Claude and Claude does
the editing. There is no video editor to open and nothing to configure.

**[See what it does, with before/after clips →](https://luozm.github.io/bird-clip/)**
· [中文介绍](https://luozm.github.io/bird-clip/?lang=zh)

| The camera's JPEG | Developed from the RAW |
|---|---|
| ![](assets/guide/develop_jpg.jpg) | ![](assets/guide/develop_dev.jpg) |

## What it does

The one idea: **remove the photographer's hand, keep the bird's motion.** Every frame the camera
took is kept exactly. New frames are made only where the camera missed one.

- **A perched bird, handheld**: held still as if on a tripod (drift at most 3 px over 12 s).
- **A flying bird**: followed by a smooth virtual camera that keeps the whole bird in frame.
- **A folder of RAW bursts** (Sony `.ARW`, Canon `.CR3`, Nikon `.NEF`): every burst is listed with
  a contact sheet, and each one you pick becomes its own clip, developed from the RAW with AI
  noise reduction, the camera's own colours, and a dark bird opened up.
- **Slow motion without stutter**: in-between frames made with RIFE. Your real frames stay untouched.
- **The right shape**: 4:3 for flight and wide action, 3:4 for an upright perched bird, 9:16 on request.
- **Ready to post**: a light grade, sound muted so you can add music in the app, and every result
  checked by measurement before you watch it.

Everything runs on your own computer, and nothing is uploaded. Your source files are only read,
never changed.

## Install

You need a Mac with [Homebrew](https://brew.sh) and Claude Code. Windows is untested.

```sh
git clone https://github.com/luozm/bird-clip ~/.claude/skills/bird-clip
```

Then open Claude Code and ask something like *"Make clips from the bursts in this folder: …"* or
*"Steady this owl video"*. On first use Claude checks what is missing and asks before installing
anything: ffmpeg, exiftool, uv and Python through Homebrew, the YOLO11 bird detector (about 1.3 GB
once), and RIFE (35 MB). To develop Sony A7 V or Nikon Z50 II RAWs you also need the free
[Adobe DNG Converter](https://helpx.adobe.com/camera-raw/using/adobe-dng-converter.html).
The full list is in [references/setup.md](references/setup.md).

## For contributors

[SKILL.md](SKILL.md) is what Claude reads. [CLAUDE.md](CLAUDE.md) covers how to change the skill,
[PRODUCT.md](PRODUCT.md) sets its boundaries, [DECISIONS.md](DECISIONS.md) explains why things are
the way they are, and [TRIALS.md](TRIALS.md) logs runs on real material.
Run the self-test with `uv run scripts/selftest.py`.

## Licence

AGPL-3.0, because the bird detector it runs (Ultralytics YOLO11) is AGPL-3.0. Third-party licences
are in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). The photos and videos in `assets/guide/`
are © 2026 Zhimeng Luo, all rights reserved, and are not covered by the software licence.
