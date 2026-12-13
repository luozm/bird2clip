# Bird2Clip

**English** · [中文](README.zh-CN.md)

[![Latest release](https://img.shields.io/github/v/release/luozm/bird2clip?label=release)](https://github.com/luozm/bird2clip/releases/latest)
[![Check](https://github.com/luozm/bird2clip/actions/workflows/check.yml/badge.svg)](https://github.com/luozm/bird2clip/actions/workflows/check.yml)

A Claude skill that turns bird videos and RAW bursts into steady, smooth short clips, on your Mac.

**Using Bird2Clip? Start at the [guide](https://luozm.github.io/bird2clip/):** what it does, every setting, and
how to begin, in English and Chinese. This page is for developers, and describes the newest code, which can be
ahead of the release you install ([changelog](CHANGELOG.md)).

> **An agent asked to install Bird2Clip:** follow https://luozm.github.io/bird2clip/install.txt, published with each release: one
> command that installs the latest release, not this branch, and runs its read-only setup check.

<p align="center">
  <img src="assets/readme/hero_video_en.webp" width="360" alt="A handheld owl video, then the same clip held still">
  &nbsp;
  <img src="assets/readme/hero_burst_en.webp" width="360" alt="A RAW burst of a kite as shot, then the smooth followed clip">
</p>
<p align="center"><b>Shaky video → steady clip</b> &nbsp;·&nbsp; <b>RAW burst → smooth clip</b></p>

> Early version, actively developed.

## Get started

You need an **Apple Silicon Mac** and a **paid Claude plan**.

1. **Open Claude Code:** in the [Claude app](https://claude.com/download), **Code** → **Local**. Model: **Sonnet**.
2. **Send this:**

   ```
   Install Bird2Clip: https://luozm.github.io/bird2clip/install.txt
   ```

3. **Claude guides you from there.**

English and Chinese: the conversation and the page use the language you write in; switch the page's language
at its top right.

## What it does

- **A video:** holds a perched bird tripod-still, or follows a flying one with a smooth virtual camera.
- **A RAW burst** (Sony, Canon, Nikon): one clip per burst, developed from the RAW with AI denoise, the frames
  the camera missed filled by AI and each one checked, 2x slow motion on request.
- **On a page in your browser:** each clip's photos with its frame drawn on them, the problems a quick check
  found, every setting with its default, then the progress and the clip. Anything else is said to Claude in
  the chat.
- **Ready to post:** 4:3, 3:4 or 9:16; a light grade; muted for the app's music; place and time removed.

## Privacy

Everything runs on your Mac. Your photos and videos are only read, never changed or uploaded; a clip's place
and time are removed unless you keep them. The page is served on your Mac alone (127.0.0.1). Bird2Clip goes
online to download its tools when it installs them, after asking, and to check whether a new version is out:
it reads one small file from GitHub and sends nothing about you or your photos.

What it installs, into its own folder, with no password and no Homebrew: its own Python, uv, ffmpeg, ExifTool,
the bird detector and the in-between frame maker, each pinned and checked ([scripts/tools.txt](scripts/tools.txt)).
Ask Claude to uninstall Bird2Clip, and all of it goes; your clips stay.

## How it works

Claude follows [SKILL.md](SKILL.md) and runs the scripts; it looks at a sheet of the bird once a step, not at
every frame. For each clip:

1. **Check** (`make.py --check`): the bird found in each photo or moment (YOLO11, `detect.py`), the frame worked
   out for each framing (`follow.py`), and what may go wrong: a wing cut, frames missed, a camera too shaky.
2. **The page** (`bench.py`, `bench.html`): a small server on 127.0.0.1 shows the check and every setting; the
   user's choices on the page and requests in the chat change the same clip; Make queues it.
3. **Make** (`make.py`): RAWs developed (`bursts.py`, `develop.py`: RawNIND denoise and the camera's look, on
   the GPU) or the camera's JPEGs; the bird held still (`lock.py`) or followed (`follow.py`); missed frames and
   slow motion made by RIFE (`interp.py`), each made frame judged and a broken one swapped for a real one
   (`judge.py`); a dark bird brightened (`shadows.py`), the grade (ffmpeg-skill), place and time removed
   (`finish.py`).
4. **Proof:** every clip is measured (the whole bird in frame, a steady background, the made frames) and its
   report says what was done; Claude looks at its sheet before it says the clip is ready.

Why each part works as it does: [dev/DECISIONS.md](dev/DECISIONS.md); the measurements behind it:
[references/lessons.md](references/lessons.md).

## Repository

| Where | What |
|---|---|
| [SKILL.md](SKILL.md), [references/](references/) | What Claude reads: the steps, how to talk (English and Chinese), the words users read ([terms.md](references/terms.md)) |
| [scripts/](scripts/) | The tools Claude runs, setup and its pinned tool list, and the self-test |
| [vendor/ffmpeg-skill/](vendor/ffmpeg-skill/) | ffmpeg-skill, copied in unchanged (MIT) |
| [assets/guide/](assets/guide/) | The guide page; it and its install page are published with each release |
| [dev/](dev/) | The boundaries, decisions, roadmap, the log of real runs, and the release and docs tools |
| [CLAUDE.md](CLAUDE.md) | How to change the skill, from request to commit and release |

## Develop

On an Apple Silicon Mac with [uv](https://docs.astral.sh/uv/):

```
sh scripts/setup.sh                 # what this Mac has; --install puts the tools in place
git config core.hooksPath dev/hooks # once per clone: each commit runs the docs check and the self-test it reaches
uv run scripts/selftest.py          # the whole self-test, on made-up clips
python3 dev/checkdocs.py            # the docs check
```

A change that depends on what is in the picture is proven on real clips and logged in
[dev/TRIALS.md](dev/TRIALS.md); [dev/TEST-MATERIAL.md](dev/TEST-MATERIAL.md) says what needs real files. Releases:
[CLAUDE.md](CLAUDE.md), "A release". Contributing: [CONTRIBUTING.md](CONTRIBUTING.md); a security problem:
[SECURITY.md](SECURITY.md).

## Tested

- **Cameras:** Sony A7 V (video, and RAW bursts developed), Nikon Z50 II (RAW bursts developed), Canon R8 (RAW
  bursts, as the camera's JPEGs), on Apple Silicon Macs. The Sony and Nikon RAWs are read through Adobe's free
  [DNG Converter](https://helpx.adobe.com/camera-raw/using/adobe-dng-converter.html), which Claude brings up
  when a burst needs it.
- **Not yet:** bursts shot upright (portrait); Canon RAWs developed.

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

If Bird2Clip helps you, a star on this repository helps other bird photographers find it.

## Credits and licence

Built on RIFE, Ultralytics YOLO11, RawNIND (published by darktable), LibRaw and rawpy, FFmpeg,
ffmpeg-skill and ExifTool, with bird names from eBird; licences in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
The code is AGPL-3.0, because the bird detector it runs is. All photos and videos in this repository
are © 2026 Zhimeng Luo, all rights reserved, and not covered by the software licence.
