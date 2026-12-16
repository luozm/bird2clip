<p align="center">
  <img src="assets/readme/icon.svg" width="88" alt="">
</p>

<h1 align="center">Bird2Clip</h1>

<p align="center">
  <b>The clip maker for bird photographers</b><br>
  A Claude skill for Macs with Apple silicon<br>
  Free and open source
</p>

<p align="center">
  <a href="https://github.com/luozm/bird2clip/releases/latest"><img src="https://img.shields.io/github/v/release/luozm/bird2clip?label=release" alt="Latest release"></a>
  <img src="https://img.shields.io/badge/macOS-Apple%20silicon-lightgrey?logo=apple" alt="macOS, Apple silicon">
  <img src="https://img.shields.io/badge/runs-on%20your%20Mac-2f6b45" alt="Runs on your Mac">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-AGPL--3.0-blue" alt="AGPL-3.0"></a>
</p>

<p align="center">
  <sub>Cameras</sub><br>
  <a href="#cameras"><img src="https://img.shields.io/badge/-Sony-2f6b45?style=for-the-badge&logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0naHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmcnIHZpZXdCb3g9JzAgMCAyNCAyNCcgZmlsbD0nbm9uZScgc3Ryb2tlPSd3aGl0ZScgc3Ryb2tlLXdpZHRoPScyJyBzdHJva2UtbGluZWNhcD0ncm91bmQnIHN0cm9rZS1saW5lam9pbj0ncm91bmQnPjxwYXRoIGQ9J00xNC41IDRoLTVMNyA3SDRhMiAyIDAgMCAwLTIgMnY5YTIgMiAwIDAgMCAyIDJoMTZhMiAyIDAgMCAwIDItMlY5YTIgMiAwIDAgMC0yLTJoLTNsLTIuNS0zeicvPjxjaXJjbGUgY3g9JzEyJyBjeT0nMTMnIHI9JzMnLz48L3N2Zz4=" alt="Sony"></a>
  <a href="#cameras"><img src="https://img.shields.io/badge/-Nikon-2f6b45?style=for-the-badge&logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0naHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmcnIHZpZXdCb3g9JzAgMCAyNCAyNCcgZmlsbD0nbm9uZScgc3Ryb2tlPSd3aGl0ZScgc3Ryb2tlLXdpZHRoPScyJyBzdHJva2UtbGluZWNhcD0ncm91bmQnIHN0cm9rZS1saW5lam9pbj0ncm91bmQnPjxwYXRoIGQ9J00xNC41IDRoLTVMNyA3SDRhMiAyIDAgMCAwLTIgMnY5YTIgMiAwIDAgMCAyIDJoMTZhMiAyIDAgMCAwIDItMlY5YTIgMiAwIDAgMC0yLTJoLTNsLTIuNS0zeicvPjxjaXJjbGUgY3g9JzEyJyBjeT0nMTMnIHI9JzMnLz48L3N2Zz4=" alt="Nikon"></a>
  <a href="#cameras"><img src="https://img.shields.io/badge/-Canon-2f6b45?style=for-the-badge&logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0naHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmcnIHZpZXdCb3g9JzAgMCAyNCAyNCcgZmlsbD0nbm9uZScgc3Ryb2tlPSd3aGl0ZScgc3Ryb2tlLXdpZHRoPScyJyBzdHJva2UtbGluZWNhcD0ncm91bmQnIHN0cm9rZS1saW5lam9pbj0ncm91bmQnPjxwYXRoIGQ9J00xNC41IDRoLTVMNyA3SDRhMiAyIDAgMCAwLTIgMnY5YTIgMiAwIDAgMCAyIDJoMTZhMiAyIDAgMCAwIDItMlY5YTIgMiAwIDAgMC0yLTJoLTNsLTIuNS0zeicvPjxjaXJjbGUgY3g9JzEyJyBjeT0nMTMnIHI9JzMnLz48L3N2Zz4=" alt="Canon"></a>
</p>

<p align="center">
  <a href="https://luozm.github.io/bird2clip/"><b>Guide and examples</b></a> ·
  <a href="#install"><b>Install</b></a> ·
  <a href="https://luozm.github.io/bird2clip/#faq"><b>FAQ</b></a> ·
  <a href="CHANGELOG.md"><b>Changelog</b></a> ·
  <a href="README.zh-CN.md"><b>中文</b></a>
</p>

<p align="center">
  <img src="assets/readme/hero_video_en.webp" width="360" alt="A handheld owl video, then the same clip held still">
  &nbsp;
  <img src="assets/readme/hero_burst_en.webp" width="360" alt="A RAW burst of a kite as shot, then the smooth followed clip">
</p>

Shot a burst of a bird in flight and want to post it? Drag one of its photos into Claude, and it makes a clip ready to post.

Everything runs on your Mac, and your original photos are never changed.

⭐ If Bird2Clip helps you, star this repository so other bird photographers can find it.

## Features

- **Bursts to video**: a RAW burst made straight into a clip, no video editor
- **Auto follow**
  - The frame follows the bird, so it fills more of the picture
  - The whole bird in every frame
- **Stabilization**
  - A perched bird filmed handheld looks shot from a tripod
  - Its every move kept
- **AI frame fill**
  - Missed frames filled
  - Smooth 2x slow motion
  - Every AI frame checked, a bad one swapped back
- **RAW processing**
  - Noisy photos: AI denoise
  - Clean photos: the sharper in-camera JPEGs
  - Your camera's colours, a dark bird brightened
- **Ready to post**
  - 4:3, 3:4 or 9:16
  - A light grade
  - Muted, for the app's own music
  - Location and time removed

## How to use it

The AI advises, you decide.

1. **You**: drag in your footage and say what you want
2. **AI**
   - It looks first
   - It says what may not come out well
   - It suggests settings
3. **You**
   - Set it up on the page
   - The AI's suggestions change nothing until you take them
   - Or just tell the AI (Chat and tweak)
4. **Automatic**
   - Press Make clip: steadying, frame fill and denoising, each by its own tool
   - Then checked: steady, and the bird whole

Not happy? Make another version:

- The AI looks the clip over as well
- Change the settings or tell the AI, then press Change settings and remake
- Each version stays on the page

<p align="center">
  <img src="assets/guide/workbench_en.jpg" width="760" alt="The page: the clips on the left, a photo with the clip's frame drawn on it, every photo below, the settings on the right">
  <br><sub>Each clip opens on a page in your browser: its photos with the frame, what the check found, every setting, and Make clip.</sub>
</p>

Every setting, and more examples: [the guide](https://luozm.github.io/bird2clip/).

## Install

**You need**:

- A Mac with Apple silicon
- The [Claude app](https://claude.com/download) with a paid Claude plan

Bird2Clip itself is free.

1. Open Claude Code: in the Claude app, open **Code** → **Local**
2. Send this:

   ```
   Install Bird2Clip: https://luozm.github.io/bird2clip/install.txt
   ```

3. Claude guides you from there
   - It lists what it will add and asks you first
   - Once it is in, it shows you how to begin

Updates and removal:

- **Update**: when a new version is out, Claude offers it at the start of a conversation
- **Remove**: ask Claude to uninstall Bird2Clip. Everything it added goes, your clips stay

## Cameras

- **Sony, Nikon and Canon**: video and RAW bursts, shot level or upright
- **Another brand?** Try it and [send a camera report](https://github.com/luozm/bird2clip/issues/new?template=camera.yml): it helps us add more cameras

## Your photos stay yours

- **Originals untouched:** your photos and videos are only read, never changed
- **Nothing uploaded:** everything runs on your Mac. Bird2Clip goes online only:
  - to download its tools, after asking
  - to check for a new version, reading one small file from GitHub and sending nothing about you or your photos
- **Nest sites kept private:** each clip's location and time are removed unless you keep them

## Roadmap

- **More ways to run it:** Claude's free plan, and other AI apps
- **More cameras**
  - Fujifilm, OM System, Panasonic and more
  - Developing Canon RAWs
  - Phone video
  - JPEG and HEIF bursts
- **More computers:** Windows and Intel Macs

## Feedback

- **Tried it with your camera?** [Send a camera report](https://github.com/luozm/bird2clip/issues/new?template=camera.yml): what worked and what didn't
- **Something went wrong?** [Report a problem](https://github.com/luozm/bird2clip/issues/new?template=problem.yml)

Claude can write either for you: ask it to *"write a Bird2Clip camera report"*.

## Development

For developers: this section describes the newest code on main, which can be ahead of the release you install.

[![Check](https://github.com/luozm/bird2clip/actions/workflows/check.yml/badge.svg)](https://github.com/luozm/bird2clip/actions/workflows/check.yml)

### How it works

Claude follows [SKILL.md](SKILL.md) and runs the scripts. It looks at a contact sheet of the bird once a step, not at every frame.

**Photos or a video → Check → The page → Make → Proof**

| Step | What happens | Scripts |
|---|---|---|
| Check | The bird found in each photo or moment (YOLO11). The frame worked out for each framing. What may go wrong: a wing cut, frames missed, a camera too shaky | `make.py --check`, `detect.py`, `follow.py` |
| The page | A small server on 127.0.0.1 shows the check and every setting. Choices on the page and requests in the chat change the same clip | `bench.py`, `bench.html` |
| Make | RAWs developed on the GPU (RawNIND denoise, the camera's look) or the camera's JPEGs. The bird held still or followed. Skipped frames and slow motion made by RIFE, each made frame judged. A dark bird brightened, the grade, location and time removed | `make.py`, `bursts.py`, `develop.py`, `lock.py`, `interp.py`, `judge.py`, `shadows.py`, `finish.py` |
| Proof | Every clip measured (the whole bird in frame, a steady background, the made frames). Its report says what was done. Claude looks at its sheet before saying it is ready | `make.py` |

Why each part works as it does: [dev/DECISIONS.md](dev/DECISIONS.md). The measurements behind it: [references/lessons.md](references/lessons.md).

### Repository

| Where | What |
|---|---|
| [SKILL.md](SKILL.md), [references/](references/) | What Claude reads: the steps, how to talk (English and Chinese), the words users read ([terms.md](references/terms.md)) |
| [scripts/](scripts/) | The tools Claude runs, setup and its pinned tool list ([tools.txt](scripts/tools.txt)), and the self-test |
| [vendor/ffmpeg-skill/](vendor/ffmpeg-skill/) | ffmpeg-skill, copied in unchanged (MIT) |
| [assets/guide/](assets/guide/) | The guide page and its install page, published with each release |
| [dev/](dev/) | The boundaries, decisions, roadmap, the log of real runs, and the release and docs tools |
| [CLAUDE.md](CLAUDE.md) | How to change the skill, from request to commit and release |

### Develop

On an Apple Silicon Mac with [uv](https://docs.astral.sh/uv/):

```
sh scripts/setup.sh                 # what this Mac has (--install puts the tools in place)
git config core.hooksPath dev/hooks # once per clone: each commit runs the docs check and the self-test it reaches
uv run scripts/selftest.py          # the whole self-test, on made-up clips
python3 dev/checkdocs.py            # the docs check
```

A change that depends on what is in the picture is proven on real clips and logged in [dev/TRIALS.md](dev/TRIALS.md). Releases: [CLAUDE.md](CLAUDE.md), "A release". Contributing: [CONTRIBUTING.md](CONTRIBUTING.md). A security problem: [SECURITY.md](SECURITY.md).

## Credits and licence

Built on RIFE, Ultralytics YOLO11, RawNIND (published by darktable), LibRaw and rawpy, FFmpeg, ffmpeg-skill and ExifTool, with bird names from eBird. Licences in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). The code is AGPL-3.0, because the bird detector it runs is. All photos and videos in this repository are © 2026 Zhimeng Luo, all rights reserved, and not covered by the software licence.
