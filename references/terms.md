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
| follow | | the camera follows the bird | 镜头跟着鸟 | |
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
| held steady at 1440, the camera moves past the photo's edge | | the camera moved too much to hold 1440 steady; 1080 can | 相机晃得太多，清晰度 1440 稳不住，1080 可以 | |
| Bird point (the circle) | | is the circled one your bird? | 圈出来的是你要的那只鸟吗？ | |
| --ref-time, where the bird is found | | set the frame where the bird is found (0:02) | 从找到鸟的那一刻（0:02）开始定画面 | |
| names.py's last line (--names) | | bird names: English / English + Chinese / Chinese + English | 鸟名：英文 / 英文 + 中文 / 中文 + 英文 | |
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
