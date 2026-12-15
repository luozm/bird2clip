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
| clip, the clip | | clip | 视频；做好的那一段：成片 | 短片 |
| burst | | burst (one run of photos) | 连拍（一组） | |
| perched / flying / mixed | | perched / in flight / both | 停栖 / 飞行 / 两者都有 | 停着的, 飞着的 |
| lock, held still | | steady, as if on a tripod | 稳定，如同使用三脚架 | 三脚架般稳定, 稳如三脚架, 纹丝不动 |
| a smaller window (hold2) | | in a smaller frame | 取景更紧 | 画面小一点 |
| follow | | the camera follows the bird (Follow) | 跟拍：取景随鸟平滑移动 | 镜头跟着鸟 |
| missed frames filled (RIFE) | | skipped frames, filled by AI (AI fill) | 漏拍的帧，AI 补帧 | |
| made frames, slow motion | | slow motion, new frames made in between by AI | 慢动作，AI 补帧 | AI 插帧 |
| a made frame held (judge) | | a bad AI frame, swapped for the real one beside it | AI 补帧出错，已换回相邻原帧 | |
| developed from the RAW / camera JPEG | | from the RAW (cleaner) / in-camera JPEGs (quick) | RAW 处理（更干净）/ 机内 JPEG（快） | 相机直出, 相机JPEG直出, 显影 |
| --denoise normal / lighter / stronger | | noise reduction: standard / low / high | 降噪：标准 / 弱 / 强 | 降噪标准, 降噪轻一点, 降噪重一点 |
| bird lift, dark bird opened | | dark bird brightened | 深色的鸟提亮 | |
| lift measured per clip | | brightened, measured per clip | 每段按鸟的明暗自动调整提亮幅度 | 每条单独测 |
| its dark tones +1.4 EV (27 -> 48 of 255) | | its dark tones about +1.4 EV (27 → 48 of 255) | 暗部约 +1.4 EV（色阶 27 → 48） | |
| blacks held | | blacks held | 最暗部保持不变 | |
| --shape 4:3 / 3:4 / 9:16 | | 4:3 / 3:4 / 9:16 | 4:3 横版 / 3:4 竖版 / 9:16 竖屏 | |
| --short 1440 / 1080 | | resolution 1440p / 1080p | 分辨率 1440p / 1080p | 短边, 清晰度 |
| muted | | sound off (music in the app) | 静音（在发布平台内配乐） | |
| bird whole 62/62 | | the whole bird in every frame | 每一帧鸟都完整入镜 | |
| background jerk, Lock: PASS | | the background barely moves / steady | 背景几乎不动 / 很稳 | |
| checks pass, warn subtitles and audio | | checked; no sound, as planned | 都检查过了；没有声音，是故意的 | |
| sheet (bursts.py list --sheet) | | the preview, each burst's bird | 预览图 | 抽图 |
| make.py --check | | a quick look first | 提前检查 | |
| Problems: none found | | checked beforehand: no problems found | 已提前检查，未发现问题 | |
| the bird is cut by the photo's edge | | part of the bird is outside the photo | 鸟的部分超出照片边缘 | |
| leave them out (--first / --last) | | leave out the first / last N photos | 去掉开头 / 结尾的 N 张 | |
| the detector found no bird | | the bird isn't found in these | 这几张未识别到鸟 | |
| in flight under 15 fps | | frame rate too low: too few photos a second | 帧率过低：每秒张数太少 | |
| the bird goes further than the frame can follow | | the bird moves too far across the photo for the frame to keep up | 鸟在照片里跑得太远，取景框跟不上，鸟会偏到一边 | 画面跟不住 |
| several birds | | several birds in the picture: the frame may jump from one to another | 画面中有多只鸟：取景框可能在不同的鸟之间跳动 | 好几只鸟 |
| spread wings wider than the frame | | spread wings wider than the frame: a wing tip cut in N photos | 翅膀张开比画面还宽：有 N 张会裁掉翅尖 | |
| a flight under 15 fps, not at all | | these may work better posted as photos | 以照片发布可能更好 | |
| held steady at 1440, the camera moves past the photo's edge | | the camera moved too much: at 1440p the picture isn't steady; 1080p stays steady | 相机晃动过大：1440p 下画面不稳定，1080p 可保持稳定 | 稳不住, 会晃, 稳得住 |
| --frame whole, its room problem | | the whole bird, off centre at times | 整只鸟都在，有时偏到一边 | |
| --frame body | | the body held in the middle, in a smaller frame (a wing tip cut in N photos) | 鸟身保持在画面中央，取景更紧（有 N 张会裁掉翅尖） | |
| --frame pan | | your own camera movement kept, its shake taken out, a little cropped (Your pan) | 保留运镜（保留拍摄时的运镜，去除手抖，画面四周略有裁切） | |
| --frame as-shot, and pan_unmeasured in the report | | as shot, shake and all | 原片，带着拍摄时的抖动 | |
| pan_unmeasured, asked first on the page | | The shake can't be taken out: over water or plain sky the camera's movement can't be measured: it would come out as shot, shake and all · Skip (default) / Make as shot | 去不了手抖：水面、天空上量不出镜头是怎么动的：做出来就是原片，带着拍摄时的抖动 · 跳过（默认）/ 按原片制作 | 照原片做 |
| --fill off by itself, in flight under 15 fps | | skipped frames left as they are: AI frames break at this rate | 漏拍的帧保持原样：帧率太低，AI 补帧会出错 | |
| the check's Last time | | your last choice | 你上次的选择 | |
| Ask first: better posted as photos | | better posted as photos | 建议以照片发布 | 当照片发 |
| not making it (the default) / making it anyway | | don't make it; post as photos (default) / make anyway | 不制作，以照片发布（默认）/ 仍然制作 | 照样做 |
| Not offered: slow motion, in flight under 15 fps | | slow motion: not for this burst, as AI frames break at this rate | 慢动作：此组不可用，帧率过低，AI 补帧会出错 | |
| Not carried over from last time | | last time you chose …; not this time, as … | 上次选了……；这次不沿用，因为…… | |
| Picture: the RAWs need Adobe DNG Converter, not installed | | this camera's RAWs need Adobe's free DNG Converter first / in-camera JPEGs for now (default) / install DNG Converter first | 这台相机的 RAW 要先装 Adobe 的免费工具 DNG Converter 才能进行 RAW 处理 / 先用机内 JPEG（默认）/ 先装 DNG Converter | |
| the workbench page, one per conversation | | the same page for every clip today | 今天的所有视频都在同一个网页上 | |
| the page's progress, the follow step | | Following the bird | 让画面跟随鸟 | |
| the page's progress, developing before the first photo | | getting ready: finding the bird, matching the camera's colour | 准备中：先找鸟，再对好相机的颜色 | |
| the page's progress, a remake taking the photos developed before | | The {n} photos developed last time | 沿用上次处理好的 RAW（{n} 张） | |
| after each clip | | just drag it in, no need to type /bird2clip again | 直接拖入即可，无需再输入 /bird2clip | |
| --point (the user's click), in the report | | set where you picked the bird / following the bird you picked | 从你点选的位置定 / 跟拍你点选的那只 | |
| after 3 clips, and in the guide | claude-app | a new conversation: quicker, and less usage. There, type /bird2clip with a short request, then drag the files in | 新建对话会更快，也更节省额度。在新对话中输入 /bird2clip 并写一句要求，再拖入文件 | 为了快一点 |
| what make.py doesn't do, made by Claude on a yes | | Bird2Clip doesn't do this. I can make a one-off version (exactly how), but it won't go through Bird2Clip's checks (the whole bird, a steady picture, AI frames not broken), so it may have problems. Make it? · Done: this version is a one-off, not checked: please look closely (-unchecked at the end of its name). · Shall I report the need to Bird2Clip's developer? | Bird2Clip 没有这个功能。我可以临时做一版（具体怎么做），但它不会经过 Bird2Clip 的检查（鸟是否完整、画面稳不稳、AI 补的帧有没有坏），可能有问题。要做吗？ · 做完：这一版是临时做的，没有经过检查，请你仔细看（文件名末尾的 -unchecked 就是“未检查”）。 · 要不要把这个需求报给 Bird2Clip 的开发者？ | 手动做, 手工做 |
| --ref-time, where the bird is found | | set the frame where the bird is found (0:02) | 从找到鸟的那一刻（0:02）开始定画面 | |
| names.py's last line (--names) | | bird names: English / English + Chinese / Chinese + English | 鸟名：英文 / 英文 + 中文 / 中文 + 英文 | |
| setup's ask: the tools by name | | uv, Python, ffmpeg, ffprobe, ExifTool, the frame maker (RIFE), the bird finder (YOLO11), the RAW denoiser (RawNIND) | uv、Python、ffmpeg、ffprobe、ExifTool、补帧工具 RIFE、识别鸟的模型 YOLO11、RAW 降噪工具 RawNIND | |
| the five features, in the guide and the READMEs | | Bursts to video · Auto follow · Stabilization · AI frame fill · RAW processing | 连拍成片 · 智能跟拍 · 视频防抖 · AI 补帧 · RAW 处理 | 双重检查 |
| the steps, in the guide and the READMEs: who does each; talking to the AI about the settings | | You · AI · Automatic; Chat and tweak | 你 · AI · 自动；边聊边调 | |
| the workbench page | | the page (in your browser) | 网页（浏览器里） | 进度页 |
| the page's buttons | | Make clip · Skip (when it isn't made by default) · Make anyway · Change settings and remake · Stop | 制作 · 跳过（默认不制作时） · 仍然制作 · 修改设置，重新制作 · 停止 | 跳过这条, 改设置，再做一版 |
| framing, on the page | | Camera: Follow · Bird centred · Tripod · Your pan; below it, "In the picture: …" | 镜头：跟拍 · 鸟居中 · 三脚架 · 保留运镜；下面一句“画面：……” | 跟随鸟, 鸟身居中, 只防抖 |
| picture, on the page | | Source: RAW / In-camera JPEG · Noise reduction: Low / Standard / High | 图像来源：RAW / 机内 JPEG · 降噪：弱 / 标准 / 强 | 出片：RAW |
| why the source, under it on the page | | Clean photos, and the bird needs little brightening: the camera's JPEGs are sharper · Noisy photos: RAW, with AI noise reduction, is cleaner · The bird needs a lot of brightening: RAW keeps its dark tones clean | 照片噪点少，鸟无需大幅提亮：机内 JPEG 更清晰 · 照片噪点较多：RAW 经 AI 降噪，画面更干净 · 鸟需要大幅提亮：RAW 的暗部更干净 | |
| dark bird, on the page | | Dark bird brightening: Off / Low / Standard (Standard: how much, from how dark the bird is) | 深色的鸟提亮：关 / 弱 / 标准（标准：按鸟的明暗自动调整提亮幅度） | 按亮度定 |
| saturation and contrast, on the page and in the chat | | Saturation: Off / Low / Standard / High · Contrast: Off / Low / Standard / High (none when the bird is brightened) | 饱和度：关 / 低 / 标准 / 高 · 对比度：关 / 低 / 标准 / 高（深色的鸟提亮时不加） | 对比度：自动 |
| motion, on the page | | Frames and slow motion: Skipped frames: AI fill / As they are · Frame rate: 30 fps by AI / As shot · Slow motion: Off / 2x · AI frame check: On / Off | 补帧与慢动作：漏拍的帧：AI 补帧 / 保持原样 · 帧率：AI 补到 30 帧/秒 / 保持原帧率 · 慢动作：关 / 2 倍 · 补帧检查：开 / 关 | 停着那组 |
| output, on the page | | Sound: Off / Kept · Place and time: Removed / Kept | 声音：静音 / 保留 · 地点和时间：去除 / 保留 | 不放进成片 |
| the clip's frame drawn on the photo | | Frame · Frame (rough) · ✓ Show frame · ✓ Show detection box · red line: part of the bird outside the photo · grey line: the bird not found | 取景框 · 取景框（大致） · ✓ 显示取景框 · ✓ 显示识别框 · 红线：鸟的部分超出照片边缘 · 灰线：未识别到鸟 | 鸟框 |
| the quick look's problems, on the page | | Part of the bird outside the photo · The frame can't keep up with the bird · Wings wider than the frame · Several birds in the picture · At 1440p the picture isn't steady | 鸟的部分超出照片边缘 · 取景框跟不上鸟 · 翅膀比画面还宽 · 画面中有多只鸟 · 分辨率 1440p 时画面不稳定 | |
| whether the AI hears the page, and which model it is | | AI online · AI busy · AI offline · check the chat; · Claude Opus 5.5 | AI 在线 · AI 在忙 · AI 离线 · 请查看对话；· Claude Opus 5.5 | Claude 在听 |
| AI frames Claude saw can't be made (bench.py offer --cannot), on the page | | AI can't smooth this burst · AI can't fill the skipped frames · AI can't make slow motion here · Without AI frames / Try anyway | 此组无法用 AI 补帧 · 漏拍的帧无法用 AI 补齐 · 此组无法用 AI 做慢动作 · 不用 AI 补帧 / 仍然尝试 | |
| Claude's suggestion (bench.py suggest) | | AI suggests · Take it / No · AI's suggestion | AI 建议 · 采用 / 不用 · AI 建议的 | |
| Claude's notes (bench.py note) | | AI's notes · {n} earlier · Show less | AI 的批注 · 之前的 {n} 条 · 收起 | |
| the page's questions to Claude | | Why? · Ask AI for suggestions · The AI is answering… · AI's answer | 为什么？ · 请 AI 建议设置 · AI 正在回答… · AI 的回答 | |
| photos the user marks, for a request in the chat | | Mark · {n} marked · Clear marks · After marking, tell the AI in the chat what to do with them | 标记 · 已标记 {n} 张 · 清除标记 · 标记后，可在对话中说明需要如何处理 | |
| the page's language, this page only | | English / 中文 | English / 中文 | |
| the filmstrip's start and end | | Set as start · Set as end · Select all | 设为起点 · 设为终点 · 全选 | 从这张开始, 到这张结束, 全部都用 |
| a click on the bird, on the page (any framing) | | Pick the bird · Click on the bird in the photo (Esc: cancel) · Click on the bird · You picked here · Your bird · Undo pick · Now: the frame is set from where you picked the bird, for the whole clip | 点选鸟的位置 · 在大图上点选鸟（Esc 取消） · 点击照片中的鸟 · 你点选的位置 · 你选的鸟 · 撤销点选 · 现在：已按你点选的位置重新取景，适用于整段 | 框不对？点一下鸟 |
| a click where no bird is recognised, with Follow or Bird centred | | No bird recognised in this photo · Pick it in a photo where it shows more clearly, or undo the pick · Now: no bird recognised where you clicked: … | 这张照片上没认出鸟 · 请换一张鸟更清楚的照片再点选，或撤销点选 · 现在：你点选的位置没有认出鸟：…… | |
| the quick look again, on the page (a pick undone, a new shape) | | checking again from where the bird was found, a few seconds · checking again for the new shape, a few seconds · checking again for the new shape didn't work: choose the shape again | 正在按自动识别的位置重新检查，约十几秒 · 正在按新的画幅重新检查，约十几秒 · 按新的画幅检查未成功：请重新选择画幅 | |
| a bird from eBird's list, on the page | | Change bird name… · Type a bird's name | 改鸟名… · 输入鸟名 | 换一种鸟 |
| a version made by hand, on the page | | unchecked | 未检查 | |
| the AI, on the page (Claude in the chat says "I") | | the AI | AI | |
| a clip's four steps, on the page and in its list | | Check · Set up · Make · Clip (Stopped · Skipped) · Now: … · making (2/6): … | 检查 · 选设置 · 制作 · 成片（已停止 · 已跳过） · 现在：…… · 正在制作（2/6）：…… | 待设置, 跳过了 |
| a version the AI hasn't looked at (the chat closed) | | The AI hasn't looked at this version: the automatic checks all ran, but the AI didn't look it over afterwards. | AI 尚未查看此版本：自动检查已全部完成。 | |
| setup.sh --update, a newer release | | Bird2Clip v0.6.0 is out: (its title). Update now? Your settings and clips stay. · Update / Not now (I won't mention this version again) | Bird2Clip 有新版 v0.6.0：（标题）。现在更新吗？设置和成片都会保留。 · 更新 / 先不更新（这一版不再提醒） | |
| after --update --yes | | Updated to v0.6.0. What's new: (its title): … | 已更新到 v0.6.0。这一版的重点：（标题），…… | |
| an update that failed | | The update didn't go through: (why). The version you have works as before. | 更新没有成功：（原因）。旧版照常能用。 | |
| the page won't open | | the page couldn't open: (what happened); shall I report it to Bird2Clip's developer? | 网页打不开：（出了什么问题）；要不要报告给 Bird2Clip 的开发者？ | |
| the clip's timeline (look only) | | Real frame · AI fill · Repeated frame (why, on pointing at it) · This photo is not in this version | 原帧 · AI 补帧 · 重复帧（指上去说为什么） · 这张照片不在此版成片中 | 换回真实 |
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
