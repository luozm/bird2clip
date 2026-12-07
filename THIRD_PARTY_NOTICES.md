# Licences

Bird2Clip is copyright (C) 2026 Zhimeng Luo and licensed under the GNU Affero General Public
License v3.0 ([LICENSE](LICENSE)). AGPL-3.0 because the bird detector it runs is AGPL-3.0.

The photos and videos in `assets/guide/` and `assets/readme/` are © 2026 Zhimeng Luo, all rights reserved. They are
not covered by the software licence.

## Included in this repository

| Part | Licence | Where |
|---|---|---|
| ffmpeg-skill 4.37.3, © 2026 kajisho5 | MIT | `vendor/ffmpeg-skill/` (its LICENSE is kept there) |
| Bird names: the eBird/Clements checklist's alternate common names, v2026, Cornell Lab of Ornithology | A free download; no licence stated, so cited as eBird asks: eBird. 2026. The eBird/Clements checklist of Birds of the World: v2026 alternate common names, version 27 Oct 2026. Downloaded from https://support.ebird.org/support/solutions/articles/48000804865 | `scripts/names.tsv` (scientific, English and Simplified Chinese names only) |

## Downloaded on first use, not included

| Part | Licence | Fetched by |
|---|---|---|
| Ultralytics 8.4.156 and the YOLO11 `yolo11l-seg` weights | AGPL-3.0 | uv; `scripts/detect.py` |
| RawNIND Bayer denoiser, published by the darktable project | GPL-3.0 | `scripts/develop.py` |
| rife-ncnn-vulkan 20221029 | MIT | `scripts/install_rife.sh` (keeps its LICENSE) |
| torch, torchvision, numpy | BSD-3-Clause | uv |
| rawpy (with LibRaw: LGPL-2.1 or CDDL-1.0) | MIT | uv |
| onnx, onnx2torch | Apache-2.0 | uv |
| pillow | MIT-CMU | uv |

These bring their own dependencies, each under its own licence.

## Installed by the user, run as separate programs

FFmpeg (LGPL/GPL, depending on the build), ExifTool (GPL or Artistic), uv (MIT or Apache-2.0),
and optionally Adobe DNG Converter (free, closed source, Adobe's terms; never bundled).
