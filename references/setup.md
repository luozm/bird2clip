# Setup (an Apple Silicon Mac)

Install only what is missing and this job needs, all in one go after the user's yes; say the sizes.

- **No Homebrew:** its installer asks for the Mac password, so the user runs it, not you; never
  ask for or handle a password. The steps to give them are in talk.md's Setup. Afterwards, if
  `brew` is not on the PATH, do Homebrew's "Next steps" for them (once):
  `echo 'eval "$(/opt/homebrew/bin/brew shellenv)"' >> ~/.zprofile`, and call
  `/opt/homebrew/bin/brew` by its full path in this conversation.
- **Tools, Python 3.10+:** `brew install ffmpeg exiftool uv python`
- **No `yolo11l-seg.pt`** in `~/.local/share/bird2clip` (bursts, a flying or dark bird; Ultralytics
  YOLO11, AGPL-3.0; 1.3 GB once): `uv run BC/detect.py -h`, in the background while the user reads the
  menu. The model (56 MB) comes by itself on first use.
- **No `rife-ncnn-vulkan`** (slow motion, 30 fps, missed frames; 437 MB download, 35 MB kept):
  `sh BC/install_rife.sh`
- **Developing Sony A7 V or Nikon Z50 II RAWs:** the user installs the free Adobe DNG Converter
  (helpx.adobe.com/camera-raw/using/adobe-dng-converter.html; talk.md's Setup). The denoiser (RawNIND, GPL-3.0, 58 MB) comes by itself.

## Installing or updating the skill itself

No `git` needed (on a new Mac it pops up a developer-tools install):

    mkdir -p ~/.claude/skills/bird2clip && curl -fsSL https://github.com/luozm/bird2clip/releases/latest/download/bird2clip.tar.gz | tar -xz --strip-components=1 -C ~/.claude/skills/bird2clip

It installs the latest release; run the same line to update. It appears in Claude at once; if not, `/reload-skills`. Right after
installing, carry on unasked: the setup check, then the install question or the first-time message.
