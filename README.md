# Bird2Clip

**English** · [中文](README.zh-CN.md)

> **Using Bird2Clip?** Start at the [guide](https://luozm.github.io/bird2clip/): what it does and how
> to begin. This page is for developers. It describes the newest code, which can be ahead of the
> release you install; what each release brought is in the [changelog](CHANGELOG.md).

> **An agent asked to install Bird2Clip:** follow https://luozm.github.io/bird2clip/install.txt, published with each release: one
> command that installs the latest release, not this branch, and runs its read-only setup check.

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
2. **Send this:**

   ```
   Install Bird2Clip: https://luozm.github.io/bird2clip/install.txt
   ```

3. **Claude guides you from there.**

English and Chinese: the conversation and the page use the language you write in; switch the page's language
at its top right.

### Every setting, before anything runs

Each clip opens on a page in your browser with these, beside its photos and the clip's frame drawn on
them; change or turn off any there, and pick the bird on the photo when the frame isn't right; say the rest to
Claude in the chat. Above the photo, the page says which step the clip
is at (check, set up, make, the clip) and what to do now.

| | Default | Or |
|---|---|---|
| Source | RAW, noise reduction standard | noise reduction low or high; in-camera JPEGs (quick, no noise reduction) |
| Shape, resolution | 4:3 flying, 3:4 perched; 1440p | 9:16; 1080p |
| Camera | Follow a flying bird; Tripod for a perched one | Bird centred (a tighter frame); Your pan (your own camera movement, its shake taken out; asked first where water or sky keep the shake from being measured) |
| Dark bird brightening | standard: how much, from how dark the bird is | low; off |
| Saturation | standard | off; low; high |
| Contrast | standard; none when the bird is brightened (it would darken it) | off; low; high |
| Skipped frames | filled by AI, each checked; in a flight under 15 frames a second, left as shot (AI frames break) | left as shot |
| Frame rate (a perched burst at 5 fps) | 30 fps by AI | as shot |
| AI frame check | on: each checked, a bad one swapped for the real one beside it | off |
| Slow motion | off | 2x |
| Sound | off (music in the app) | kept |
| Place and time (a video) | removed, so a nest stays hidden | kept |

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

- **Updates:** when a new version is out, Claude says so at the start of a conversation, with what
  it brings, and updates on your yes; your settings and clips stay.
- **What it installs** (after asking): its own Python, uv, ffmpeg and ExifTool, the bird detector
  and the in-between frame maker, once, into its own folder: no password, no Homebrew, and nothing
  that pops up Apple's developer tools. Ask Claude to uninstall Bird2Clip, and all of it goes; your
  clips stay. Each download is
  pinned and checked; the list, with sizes: [scripts/tools.txt](scripts/tools.txt). RAWs that
  LibRaw can't read (so far Sony A7 V and Nikon Z50 II) are developed through the free
  [Adobe DNG Converter](https://helpx.adobe.com/camera-raw/using/adobe-dng-converter.html): Claude
  brings it up when a burst needs it, with the steps. Its installer asks for your password; in-camera
  JPEGs need nothing.
- **How long it takes:** listing a folder's bursts, seconds; a 12-second video held still, about a
  minute; a 2-second burst developed and finished, about 5 minutes.
- **Limits:** it fills only short gaps (about 0.1 s), so it won't join bursts shot seconds apart into
  one clip; arrange those in the app.
- **Which model:** Sonnet for most clips (the same clips as Opus, on less of your plan); Opus for
  hard cases (a bird that's hard to spot, a whole card of bursts); Haiku for simple ones.
- **Why it works the way it does:** [dev/DECISIONS.md](dev/DECISIONS.md); measurements in
  [references/lessons.md](references/lessons.md).

## Credits and licence

Built on RIFE, Ultralytics YOLO11, RawNIND (published by darktable), LibRaw and rawpy, FFmpeg,
ffmpeg-skill and ExifTool, with bird names from eBird; licences in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
The code is AGPL-3.0, because the bird detector it runs is. All photos and videos in this repository
are © 2026 Zhimeng Luo, all rights reserved, and not covered by the software licence.

## For contributors

[SKILL.md](SKILL.md) is what Claude reads; [CLAUDE.md](CLAUDE.md) says how to change it; [dev/](dev/)
holds the boundaries, roadmap and log of real runs. Self-test: `uv run scripts/selftest.py`.
