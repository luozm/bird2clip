# Words users read

What Bird2Clip calls each thing when it talks to a user, in each language: one row per thing, the
same words in every message, doc and page. The docs check (dev/checkdocs.py) holds every text a
user reads to this table.

- **Where** a thing is on screen (a folder, an app, a menu, a button): `mac`, `windows`,
  `claude-app`, `lightroom`; use the rows for the user's computer and app. Its name is the one the
  screen shows. In Chinese, the English name comes first and the Chinese one in brackets, as a Mac
  or PC may show either: Finder（访达）. Never quote a label that is not in this table.
- **Never**: words a reader found wrong or could not follow. The check refuses them in any text a
  user reads, but inside the forms this table gives.
- A new thing users read about gets a row here first. The owner OKs rows, not each sentence.

| Report or code says | Where | English | 中文 | Never |
|---|---|---|---|---|
| burst | | burst (one run of photos) | 连拍（一组） | |
| perched / flying / mixed | | perched / in flight / both | 停着的 / 飞着的 / 都有 | |
| lock, held still | | steady, as if on a tripod | 稳住，像架了三脚架 | |
| a smaller window (hold2) | | in a smaller frame | 裁小一点 | 画面小一点 |
| follow | | the camera follows the bird | 画面跟随鸟 | 镜头跟着鸟 |
| missed frames filled (RIFE) | | skipped frames, filled by AI | 漏拍的帧，AI 补上 | |
| made frames, slow motion | | slow motion, new frames made in between | 慢动作，AI 插帧 | |
| a made frame held (judge) | | a bad AI frame, swapped for a real one | AI 补坏的帧，换成真实的一帧 | |
| developed from the RAW / camera JPEG | | from the RAW (cleaner) / camera JPEGs (quick) | 用 RAW 出片（更干净）/ 相机直出（快） | |
| --denoise normal | | normal noise reduction | 标准降噪 | 降噪标准 |
| bird lift, dark bird opened | | dark bird brightened | 深色的鸟提亮 | |
| lift measured per clip | | brightened, measured per clip | 提亮多少，每条按鸟的亮度单独定 | 每条单独测 |
| its dark tones +1.4 EV (27 -> 48 of 255) | | its dark tones about +1.4 EV (27 → 48 of 255) | 暗部约 +1.4 EV（色阶 27 → 48） | |
| blacks held | | blacks held | 最黑的部分保持不动 | |
| --shape 4:3 / 3:4 / 9:16 | | 4:3 / 3:4 / 9:16 | 4:3 横版 / 3:4 竖版 / 9:16 竖屏 | |
| --short 1440 / 1080 | | 1440 / 1080 | 清晰度 1440 / 1080 | 短边 |
| muted | | sound off (music in the app) | 静音（配乐在 App 里加） | |
| bird whole 62/62 | | the whole bird in every frame | 鸟每一帧都不出框 | |
| background jerk, Lock: PASS | | the background barely moves / steady | 背景几乎不动 / 很稳 | |
| checks pass, warn subtitles and audio | | checked; no sound, as planned | 都检查过了；没有声音，是故意的 | |
| sheet (bursts.py list --sheet) | | the preview, each burst's bird | 预览图 | 抽图 |
| make.py --check | | a quick look first | 先快速看一遍 | |
| Problems: none found | | checked beforehand: no problems found | 提前检查过了，没发现问题 | |
| the bird is cut by the photo's edge | | part of the bird is outside the photo | 鸟的部分超出照片边缘 | |
| leave them out (--first / --last) | | leave out the first / last N photos | 去掉开头 / 结尾的 N 张 | |
| the detector found no bird | | the bird isn't found in these | 这几张没找到鸟 | |
| in flight under 15 fps | | frame rate too low: too few photos a second | 帧率过低：每秒张数太少 | |
| the bird goes further than the frame can follow | | the bird moves too far across the photo for the frame to keep up | 鸟在照片里跑得太远，画面跟不住，会偏到一边 | |
| several birds | | several birds: the frame may jump from one to another | 好几只鸟：镜头可能从一只跳到另一只 | |
| spread wings wider than the frame | | spread wings wider than the frame: a wing tip cut in N photos | 翅膀张开比画面还宽：有 N 张会裁掉翅尖 | |
| a flight under 15 fps, not at all | | these may work better posted as photos | 这组当照片发可能更好 | |
| held steady at 1440, the camera moves past the photo's edge | | the camera moved too much to hold 1440 steady; 1080 can | 相机晃得太多，清晰度 1440 稳不住，1080 可以 | |
| --frame whole, its room problem | | the whole bird, off centre at times | 整只鸟都在，有时偏到一边 | |
| --frame body | | the body held in the middle, in a smaller frame (a wing tip cut in N photos) | 鸟身保持在画面中间，画面裁小一点（有 N 张会裁掉翅尖） | |
| --frame pan | | the camera's own pan kept, its shake taken out, a little cropped | 保留镜头本来的移动，去掉抖动，四边裁掉一点 | |
| --frame as-shot | | as shot | 原样 | |
| pan_unmeasured | | the background and the birds both move, so the camera's shake can't be measured: kept as it is | 背景和鸟同时在动，测不出相机怎么晃：只能维持原样 | |
| --fill off by itself, in flight under 15 fps | | skipped frames left as they are: AI frames break at this rate | 漏拍的帧保持原样：帧率太低，AI 补帧会出错 | |
| the check's Last time | | your last choice | 你上次的选择 | |
| the settings menu's title | | Bird2Clip · settings for this clip / these clips | Bird2Clip · 这段视频的设置 / 这几段视频的设置 | |
| the check's sheet, as the preview | | the bird large on top, every photo small below; the green box is the bird I'll follow | 上面是鸟的大图，下面是每一张的小图；绿框是我要跟的鸟 | |
| the check's sheet, on the progress page | | the preview is on the progress page | 预览图在进度页上 | 预览图已经看过了 |
| Ask first: better posted as photos | | better posted as photos | 这组建议当照片发 | |
| not making it (the default) / making it anyway | | don't make it, post the photos (default) / make it anyway | 不做，当照片发（默认）/ 照样做 | |
| the settings, numbered, defaults only | | the rest as default (a number to change one; "all" for every option) | 其余照默认做（要改哪项回编号；回“全部”，列出每一项的所有选项） | |
| Not offered: slow motion, in flight under 15 fps | | slow motion: not for this burst, as AI frames break at this rate | 慢动作：这组做不了，帧率太低，AI 补的帧会坏 | |
| Not carried over from last time | | last time you chose …; not this time, as … | 上次选了……；这次不沿用，因为…… | |
| Picture: the RAWs need Adobe DNG Converter, not installed | | this camera's RAWs need Adobe's free DNG Converter first / camera JPEGs for now (default) / install DNG Converter first | 这台相机的 RAW 要先装 Adobe 的免费工具 DNG Converter 才能用 RAW 出片 / 先用相机直出（默认）/ 先装 DNG Converter | |
| the progress page, one per session | | the same page for every clip today | 今天每段视频都在同一个网页上 | |
| the progress page, waiting after a check | | Waiting for your answer · Checked. Waiting for your answer in the chat with Claude. | 等你回复 · 提前检查过了。等你在对话里回复 Claude。 | |
| the progress page, a clip done | | Claude tells you in the chat what was done. | 做了什么，Claude 会在对话里说。 | |
| the progress page's follow step | | Following the bird | 让画面跟随鸟 | |
| the progress page, developing before the first photo | | getting ready: finding the bird, matching the camera's colour | 准备中：先找鸟，再对好相机的颜色 | |
| after each clip | | just send it here, no need to type /bird2clip again | 直接发过来就行，不用再输 /bird2clip | |
| --bird X,Y, in the report | | the frame set where you pointed | 画面从你指的位置定 | |
| after 3 clips, and after install | claude-app | a new conversation: quicker, and less usage. There, type /bird2clip, then drag the files in | 新开一个对话，更快、更省额度。在新对话里输 /bird2clip，再把文件拖进来 | 为了快一点 |
| what make.py doesn't do, made by Claude on a yes | | Bird2Clip doesn't do this. I can make a one-off version (exactly how), but it won't go through Bird2Clip's checks (the whole bird, a steady picture, AI frames not broken), so it may have problems. Make it? · Done: this version is a one-off, not checked: please look closely (-unchecked at the end of its name). · Shall I report the need to Bird2Clip's developer? | Bird2Clip 没有这个功能。我可以临时做一版（具体怎么做），但它不会经过 Bird2Clip 的检查（鸟是否完整、画面稳不稳、AI 补的帧有没有坏），可能有问题。要做吗？ · 做完：这一版是临时做的，没有经过检查，请你仔细看（文件名末尾的 -unchecked 就是“未检查”）。 · 要不要把这个需求报给 Bird2Clip 的开发者？ | 手动做, 手工做 |
| Bird point (the circle) | | is the circled one your bird? | 圈出来的是你要的那只鸟吗？ | |
| --ref-time, where the bird is found | | set the frame where the bird is found (0:02) | 从找到鸟的那一刻（0:02）开始定画面 | |
| names.py's last line (--names) | | bird names: English / English + Chinese / Chinese + English | 鸟名：英文 / 英文 + 中文 / 中文 + 英文 | |
| setup's ask: the tools by name | | uv, Python, ffmpeg, ffprobe, ExifTool, the frame maker (RIFE), the bird finder (YOLO11), the RAW denoiser (RawNIND) | uv、Python、ffmpeg、ffprobe、ExifTool、补帧工具 RIFE、识别鸟的模型 YOLO11、RAW 降噪工具 RawNIND | |
| OUT | mac | the Movies folder, in Bird2Clip | Movies（影片）里的 Bird2Clip 文件夹 | |
| Movies | mac | Movies | Movies（影片） | 影片 |
| Finder | mac | Finder | Finder（访达） | 访达 |
| Applications | mac | Applications | Applications（应用程序） | 应用程序 |
| AirDrop | mac | AirDrop | AirDrop（隔空投送） | 隔空投送 |
| System Settings | mac | System Settings | System Settings（系统设置） | 系统设置 |
| Terminal | mac | Terminal | Terminal（终端） | 终端 |
| command line developer tools | mac | Apple's command line developer tools | Apple 的命令行开发者工具 | Apple 开发者工具, Apple 的开发者工具 |
| Show in Finder | lightroom | Show in Finder | Show in Finder（在访达中显示） | |
| Code → Local | claude-app | Code → Local | Code → Local | |
| a permission prompt's "don't ask again" | claude-app | the choice that stops it asking again | 让它以后不再问的那一项 | 以后不再询问 |
