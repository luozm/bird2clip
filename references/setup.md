# Setup (a Mac with Homebrew)

Install only what is missing and this job needs, all in one go after the user's yes; say the sizes.

- **Tools, Python 3.10+:** `brew install ffmpeg exiftool uv python`
- **No `yolo11l-seg.pt`** in `~/.local/share/bird-clip` (bursts, a flying or dark bird; Ultralytics
  YOLO11, AGPL-3.0; 1.3 GB once): `uv run BC/detect.py -h`, in the background while the user reads the
  menu. The model (56 MB) comes by itself on first use.
- **No `rife-ncnn-vulkan`** (slow motion, 30 fps, missed frames; 437 MB download, 35 MB kept):
  `sh BC/install_rife.sh`
- **Developing Sony A7 V or Nikon Z50 II RAWs:** the user installs the free Adobe DNG Converter
  (adobe.com). The denoiser (RawNIND, GPL-3.0, 58 MB) comes by itself.
