# Changelog

What each release changed for photographers: the notes on GitHub's Releases page are made from it.
A change users get adds an entry under Unreleased in the same commit (CLAUDE.md says how).

## Unreleased

## v0.6.1 · 2026-12-16

Easier to read: the guide and the page
使用指南和网页文字更好读

### Fixed
- The guide page's Chinese lines end between phrases at any width, on a phone or a wide screen: a term like 机内 JPEG is no longer split across two lines.
  使用指南的中文在任何宽度下都按词句换行，手机和电脑上都一样：“机内 JPEG”这样的词不再被拆到两行。
- No more semicolons in the guide, on the page or in the AI's messages: each thought is a sentence of its own.
  使用指南、网页和 AI 的回复不再使用分号，每个意思单独成句。
- Several points are now a list, one per line, so you see at a glance how many there are: in the guide, on the page's hints and in the AI's messages.
  讲几件事的地方改成分行列出，一行一件，一眼就能看出有几点：使用指南、网页上的提示和 AI 的回复都是这样。

### Small
- The guide and the README show the supported camera brands on their first screen. The install steps no longer ask you to choose a model, and a new question on the guide says how the models differ.

## v0.6.0 · 2026-12-15

Bursts shot upright, too
竖拍的连拍也能制作

### Headline
- Drag in a burst shot upright as any other: its photos stand upright on the page, and the clip comes out upright, 3:4 for a perched bird.
  竖拍的连拍和横拍一样直接拖入：网页上的照片自动转正，成片也是竖的，停栖的鸟默认 3:4。
  picture: upright.jpg upright.jpg

### New
- Each burst is made from the source that suits its photos: the in-camera JPEGs, sharper, when they are clean and the bird needs little brightening; else the RAW, with AI noise reduction. The page says which and why, and you can take the other.
  每组连拍按照片自动选择图像来源：照片噪点少、鸟无需大幅提亮时用更清晰的机内 JPEG，否则 RAW 处理、AI 降噪。网页上写明用哪种及原因，也可以改用另一种。
- Before making, the AI looks at the bird in every photo: where it moves too much between two for AI frames (an owl turning its head), the page says so and makes the clip without them by default; you can still try.
  制作前，AI 会查看每张照片中的鸟：两张之间动作太大、无法用 AI 补帧时（如猫头鹰转头），网页会说明原因，默认不补帧；你仍可选择尝试。
- After making, the AI looks at the AI frames most likely broken, and swaps any it sees broken for the real frame beside it, in a new version made the same way.
  制作完成后，AI 会查看最可能出错的补帧，发现补坏的帧就换回相邻原帧，按同样的设置重新制作一版。

### Fixed
- Bursts developed from a Nikon RAW are sharper, with no light line along the bird's edge: the camera's JPEG detail now goes back exactly where it lies on the RAW.
  尼康 RAW 处理后的连拍更清晰，鸟的边缘不再有一道亮线：相机 JPEG 的细节现在对准 RAW 后再加回。
- A version made again from RAW photos developed before now says how much the bird was brightened, instead of "not brightened".
  用之前处理好的 RAW 重新制作时，报告会写明鸟的提亮幅度，不再误写为“未提亮”。

## v0.5.3 · 2026-12-15

The guide shows who does each step: you, the AI, or automatic
使用指南标明每一步由谁来做

### Fixed
- The guide page says how a clip is made: four steps, each marked with who does it (you, the AI, or automatic), then how to make another version when the first isn't right, with Chat and tweak and every setting under them; the features are now the five results, each shown.
  使用指南写清楚了一段视频是怎么做出来的：四个步骤，每步标明由谁来做（你、AI 或自动），以及不满意时怎么再做一版，边聊边调和全部设置都放在步骤里；主要功能改为五项效果，各配示例。
- The line under Bird2Clip's name no longer says AI, which read as clips the AI made: it is now "the clip maker for bird photographers". In Chinese a clip is now 视频 everywhere, 成片 for the finished one.
  Bird2Clip 名字下面那句不再写 AI，免得被理解成 AI 生成的视频，现在是“专为拍鸟打造的视频制作工具”；中文里统一用“视频”，做好的那一段叫“成片”。

## v0.5.2 · 2026-12-15

A clearer guide page: the name and what it is up top, six features each shown
使用指南更清楚：页首写明名字和用途，六项功能各配示例

### Fixed
- The guide page reads at a glance: Bird2Clip's name and what it is at the top; six features, each with a name, one line and an example the same size as the others; each step in a few short lines; Chinese lines that break between phrases; and a new icon, a bird in the clip's frame.
  使用指南更好读：页首写明 Bird2Clip 的名字和它是什么；六项主要功能各有名字、一句说明和同样大小的示例；每一步拆成几行短句；中文按词句换行；新图标是取景框里的一只飞鸟。

### Small
- The README's two loops are made again with today's clips, and their Chinese labels are the guide's: 手持原片 → 稳定后, 连拍原片 → 成片.

## v0.5.1 · 2026-12-15

Clearer words on the page, and a rewritten guide
网页文字更清楚规范，使用指南全新改版

### Fixed
- The guide's picture of the page shows the page as it is now: the old one still had a button that is gone, and wording since replaced.
  使用指南里的网页截图已换成现在的界面：旧截图上还有已经去掉的按钮和改掉的说法。

### Small
- The page's Chinese reads as written Chinese: the problems the check finds, the hints at each step and the settings' descriptions, with buttons quoted in “”.
- The READMEs and the guide put photographers first: what Bird2Clip is and needs, the clips, the install, the cameras and privacy up front, development at the end of the README; the guide gains a questions section, its Chinese and the issue forms' written anew; CONTRIBUTING.md and SECURITY.md say how to help and how to report a security problem privately.

## v0.5.0 · 2026-12-12

A new page in your browser
全新网页界面

### Headline
- After Claude checks the footage, the page opens in your browser: the photos with the clip's frame, the problems the check found and every setting, with the clip's step and what to do now above the photo. Press Make clip there, follow the progress, and play the clip; "Change settings and remake" if it isn't right. The settings are no longer asked in the chat: ask for anything in words there, and the page shows it; the AI's suggestions and notes change nothing until you take them.
  Claude 检查素材后，浏览器会打开网页：照片和取景框、检查发现的问题、全部设置都在上面，照片上方显示当前步骤和下一步操作。在网页上按“制作”，查看进度，完成后直接播放；不满意可以“修改设置，重新制作”。设置不再在对话里逐项询问；文字要求在对话里告诉 Claude，网页同步显示；AI 的建议和批注，采用后才会生效。
  picture: workbench_en.jpg workbench_zh.jpg

### New
- When the frame is off, pick the bird on the photo, in any framing: Tripod sets the frame on it, Follow and Bird centred follow it, Your pan moves the frame there. The bird you picked is outlined in pink; where no bird is recognised where you clicked, the page says so. Before anything is made, the frame on every photo shows the result.
  取景框不准时，可在大图上点选鸟，适用于所有镜头：三脚架将取景框定在这只鸟上，跟拍和鸟居中跟随这只鸟，保留运镜将取景框移到该处。选中的鸟用粉色框标出；点选处没有认出鸟时，网页会说明。制作前，每张照片上的取景框会同步更新。
- Mark photos on the page, then say in the chat what to do with them: Claude names the photos it used, and the marks clear once it has acted on them.
  可以在网页上标记照片，再在对话中说明需要如何处理：Claude 会写明用了哪几张，处理完成后标记自动清除。
- Change the shape on the page and the clip is checked again for it: wings wider than a 9:16 frame, for one, are said before anything is made.
  在网页上换画幅后，会按新的画幅重新检查：比如翅膀比 9:16 画面还宽，制作前就会说明。
- Saturation and contrast each have four steps: Off, Low, Standard, High.
  饱和度和对比度各有四档：关、低、标准、高。
- On the page, set where the clip starts and ends on the row of small photos under it, and change the bird's name from eBird's list.
  在网页上，可以在大图下方的一排小图中设定起点和终点，也可以从 eBird 名录中修改鸟名。
- Where Your pan can't take out the shake (over water or plain sky), the page says so before anything is made, and by default the clip isn't made.
  选择保留运镜时，如果水面或天空导致无法去除手抖，网页会在制作前说明，默认不制作。
- Switch the page between English and Chinese at its top right; the page starts in the language you write in.
  网页右上角可切换中文和英文；网页默认使用你输入的语言。
- When a new version is out, Claude says so at the start of a conversation, with what it brings, and updates on your yes: your settings and clips stay, and nothing of the old version is left behind.
  有新版时，Claude 会在对话开始时告诉你这一版的重点，你同意后再更新；设置和成片都保留，旧版文件不会残留。

### Fixed
- Making clips no longer eats your Mac's free space: once the page is closed and nothing is being made, each clip's working frames and in-between videos are deleted. Your clips, the page's photos and the notes on what was done stay; changing settings and remaking after that develops the photos again.
  做片子不再越用越占空间：网页关闭、没有在制作时，每条片子的中间帧和中间视频会被删除；成片、网页上的照片和处理说明都保留。之后再修改设置重新制作，会重新处理 RAW。
- A clip stopped while its RAW photos were being developed no longer leaves gigabytes of temporary files on your Mac.
  中途停止正在进行 RAW 处理的片子，不再在 Mac 上留下几 GB 的临时文件。
- Changing settings and remaking a RAW clip no longer develops its photos again: with the same noise reduction and dark bird brightening, the photos developed for the last version are used. The progress no longer shows every photo developed from the start.
  修改设置重新制作 RAW 片子时，不再重新处理 RAW：降噪和深色的鸟提亮没变，就直接用上一版处理好的照片；进度也不会一开始就显示全部处理完。
- When two steps start at the same moment (two checks at once, or a check while a clip is being made), neither stops any more with an error about a missing Python or module.
  两个步骤同时开始时（同时检查两组，或制作时检查下一组），不再因找不到 Python 或模块而报错中止。
- The camera chosen for one clip is no longer carried to the next, and slow motion chosen for a burst no longer to a video.
  上一条片子选的镜头不再沿用到下一条，连拍选的慢动作也不再沿用到视频。
- A Tripod video trimmed at the start now sets its frame at the chosen moment, no longer offset by the seconds trimmed.
  三脚架镜头的视频剪掉开头后，现在在选定的时刻确定取景框，不再向后偏移被剪掉的秒数。
- Right after installing, Claude tells you how to start, in the same words every time.
  安装完成后，Claude 每次都会用同样的说明告诉你如何开始。

### Small
- The separate progress page is gone: progress shows on the page; if the page can't open, Claude says so and offers to report it.
- Settings are named as camera menus name them: Camera Follow / Bird centred / Tripod / Your pan, each with a line saying what moves in the picture; Noise reduction Low / Standard / High; Dark bird brightening Off / Low / Standard; Source RAW / In-camera JPEG; Resolution 1440p / 1080p; Frame rate 30 fps by AI / As shot; Slow motion Off / 2x; AI frame check On / Off. Chinese messages use photographers' standard words (RAW 处理, 停栖 / 飞行) rather than colloquial ones.
- The page calls the assistant "AI", and shows which model it is and whether it is online.
- "Why?" beside a problem asks the AI, which answers under it; after a clip is made, the AI can suggest settings for the next version.
- A page you closed opens again with the next photos; with the chat closed, a clip made on the page says the AI hasn't looked at it.
- RAW photos develop faster, on the Mac's graphics chip, the pictures unchanged; skipped frames are filled by AI faster too.
- Bird names come in the language you write in; Bird2Clip no longer looks at your Mac's languages or input methods for it.
- Picking the bird: the photo says to click on the bird, shows at once that it is checking again, and the pick can be undone.
- In a made clip, clicking a small photo moves the clip to that moment; the switch between the photos and the clip is clearer, and the page's toggles no longer jump to another line.
- Of the AI's notes, the newest shows and the older ones fold away; birds are named by their common name only, without the scientific one.
- Claude writes in plain written language and names each setting as the page does; it no longer sends an empty reply while waiting for the page.
- The guide's first step: type /bird2clip with a short request, then drag the photos or video in from Finder; it says Chinese and English both work.
- The guide is shorter: what sets Bird2Clip apart, three steps with a picture of the page, the examples, every setting one click away.

## v0.4.1 · 2026-12-07

RAW bursts that need Adobe DNG Converter no longer stop with an error when it isn't installed; a burst better posted as photos is asked about first; the settings are shorter to read, and the progress page no longer flashes.
需要 Adobe DNG Converter 的 RAW 连拍，没装它时不会再报错；更适合当照片发的连拍，会先问你做不做；设置更好读，进度页也不再闪。

### New
- When a burst is better posted as photos (a flight under 15 frames a second, or the bird cut by the photo's edge in the middle), Claude asks that first, on its own, and by default doesn't make it.
  一组连拍更适合当照片发时（飞着、每秒不到 15 张，或者鸟在中间几张被照片边缘切到），Claude 先单独问你做不做，默认不做。
- The settings: what you must decide comes in Claude Code's question box; the rest is one numbered line each with its default, and "all" lists every option.
  设置：要你拿主意的事放在 Claude Code 的提问框里；其余每项一行、带编号，只写默认的；回“全部”，列出每一项的所有选项。
- The check's preview is on the progress page, which opens once the check is done.
  检查的预览图在进度页上，检查完就会打开这个页面。

### Fixed
- RAW bursts from a camera that needs Adobe DNG Converter, when it isn't installed, no longer stop with an error before anything is made. Claude says so before making, and you choose: the camera's JPEGs now, or install the converter first.
  相机的 RAW 需要 Adobe DNG Converter、而你还没装时，做片子不会再一开始就报错。Claude 在开始做之前就会说明，由你选：先用相机直出，或者先装 DNG Converter。
- The progress page no longer flashes: it updates in place, and goes on to the next clip by itself, where you had to reload it.
  进度页不再闪：只更新变了的部分，下一条开始时也会自己接上，不用再手动刷新。
- Slow motion is no longer offered, nor carried over from last time, in a flight under 15 frames a second, where AI frames break.
  飞着、每秒不到 15 张的连拍，不再提供慢动作，也不会沿用上次的慢动作：这个帧率下 AI 补的帧会坏。

### Small
- The question before installing names the tools, with how much and into which folder, every time.
- In Chinese, following the bird is 画面跟随鸟, and on the progress page a step being done (让画面跟随鸟).
- After installing, Claude says to send the photos right there; /bird2clip starts a new conversation next time.
- Once Adobe DNG Converter is installed, Claude no longer brings it up.

## v0.4.0 · 2026-12-06

Before making a clip, Claude now takes a quick look first, tells you what may go wrong and gives you a short settings menu; birds get their eBird names; installing asks one plain question, and uninstalling takes one.
做片子之前，Claude 先快速看一遍，把可能的问题告诉你，再给你一个设置小菜单；鸟名用 eBird 的叫法；安装只问一句，卸载也一句话就行。

### New
- Before making a clip, Claude takes a quick look first and tells you what may go wrong: part of the bird outside the photo, a frame rate too low, a bird the frame can't keep up with, spread wings wider than the frame, several birds, a camera that moved too much to hold steady. Each comes with your choices, and with about how long the clip will take. Its preview shows the bird large, cut from the full-size photo.
  做片子之前先快速看一遍，把可能的问题先告诉你：鸟的部分超出照片边缘、帧率过低、画面跟不住、翅膀张开比画面还宽、好几只鸟、相机晃得太多稳不住。每条都给你选择，也说清大约要多久。预览图上是从原图裁出来的鸟的大图。
- The settings come as a short menu in Claude Code's question box: what may go wrong first, then the bird to confirm, then the one or two settings most often changed. What you chose last time comes first.
  设置变成 Claude Code 提问框里的一个小菜单：先是可能的问题，再确认是什么鸟，再是最常改的一两项。你上次的选择放在最前面。
- Birds are called by their eBird names, the ones Merlin shows, never a translation of Claude's own: in English, or with the Chinese name if you read Chinese. You choose, and you confirm the bird before its name goes on a file.
  鸟名一律用 eBird 的叫法，和 Merlin 里一样，Claude 不再自己翻译：英文，或者你读中文就加上中文名，可以自己选。鸟种由你确认后，才用来给文件起名。
- Clips go to Movies › Bird2Clip, one folder per outing, each named with its bird in English (1-snail-kite-landing.mp4). Making one again saves it beside the first as -v2; nothing is replaced.
  片子存在 Movies（影片）里的 Bird2Clip 文件夹，每次外拍一个文件夹，每条片子名里带英文鸟名（1-snail-kite-landing.mp4）。重做的存成 -v2 放在旁边，原来的不会被替换。
- New framings: the bird's body held in the middle in a smaller frame, when it crosses more of the photo than the frame can follow; the camera's own pan kept with its shake taken out, for a flock; or as shot.
  新的构图：鸟在照片里跑得太远、画面跟不住时，鸟身保持在画面中间，画面裁小一点；拍鸟群时，保留镜头本来的移动，去掉抖动；也可以原样。
- Ask Claude to uninstall Bird2Clip: it removes the skill and everything it installed, after telling you what goes. Your clips stay.
  跟 Claude 说“卸载 Bird2Clip”：先告诉你会删掉什么，再删掉技能和它装的所有东西。你的片子留着。
- In a flight shot at under 15 frames a second, skipped frames are left as they are by default: AI frames break at that rate.
  飞着、每秒不到 15 张的连拍，漏拍的帧默认保持原样：帧率太低，AI 补帧会出错。
- One progress page for the day: each clip shows on it with the settings Claude told you, and while Claude waits for your answer, it says so.
  一天只用一个进度页面：每条片子都在上面，写着 Claude 跟你说的设置；Claude 等你回复时，页面上也会写。

### Fixed
- No window asking to install Apple's command line developer tools: Bird2Clip now brings everything it runs on.
  不会再弹窗要你安装 Apple 的命令行开发者工具：Bird2Clip 运行要用的东西现在都自带了。
- Before installing, Claude asks one plain question: how much, into which folder, and whether to go ahead. Nothing is installed until you say yes.
  安装前 Claude 只问一句：装多大、装在哪个文件夹、现在装不装。你说装才开始。
- When installing, Claude reads Bird2Clip's instructions from the top, so its working files go to its own folder, not the one you opened.
  安装时 Claude 会从头读 Bird2Clip 的说明，工作文件放进它自己的文件夹，不会放进你打开的文件夹。
- Adobe DNG Converter comes up only when a burst's RAWs need it, with the steps to install it and a check that it is found. When it is installed already, Claude says so.
  Adobe DNG Converter 只在某组 RAW 需要它时才提，说清怎么装，装好后检查能不能找到它。已经装了的话，Claude 会先说一声。
- When it can't find the bird in a video, Claude circles where it thinks the bird is and asks you, instead of picking a spot itself and going ahead.
  视频里找不到鸟时，Claude 会把它认为的位置圈出来问你，不再自己定了位置就开始做。
- Leaving out the photos at a burst's start or end, when the bird is partly outside them, works: the clip was refused before.
  连拍开头或结尾鸟的部分超出照片边缘时，去掉那几张现在能做了，之前会做不出来。
- When part of the bird is outside the photo itself, the report says so and in which frames, instead of counting it against the framing.
  鸟的部分超出照片边缘时，报告会说是哪几张，不再算成构图没跟住。
- When the folder your photos or video came from has no date in its name, the clip's folder is dated the day they were shot, not the day the clip was made.
  原片文件夹名里没有日期时，片子的文件夹用拍摄那天的日期，不再用做片子那天。

### Small
- The size given before installing is the space the tools take on your Mac, about 1.1 GB, where it said 1.9 GB.
- The RAW denoiser is installed with the other tools and counted in the size asked; a first RAW clip no longer downloads it.
- In Chinese, Mac things are named as they show on screen, Finder（访达）and Movies（影片）, and a few odd words are plainer.
- The report says how far a dark bird was brightened in stops (EV), with its dark tones before and after, where it gave a number on Bird2Clip's own scale.
- The guide calls the Snail Kite 食螺鸢 in Chinese, its eBird name, where it said 蜗鸢.
- How long each step will take, on the progress page, learns from how long it took on your Mac.
- The first list of bursts no longer shows a line about installed packages.
- The frame follows the middle of the bird's outline, not of the box around it, so spread wings pull it less off centre.
- When the frame was set where you pointed, the report and Claude say so.
- While a burst's first photo is being developed, the progress page says what it is doing, where it showed 0 for nearly a minute.
- Developing from the RAW is about 30 s quicker a burst: the frames sampled for its tone curve are no longer denoised twice.
- Each clip's message says where it is and shows it in Finder, and that the next files need only be sent.
- After installing, and after three clips, Claude suggests a new conversation for the next ones, as it is quicker and uses less of your Claude usage: type /bird2clip there, then drag the files in.
- Asked for something Bird2Clip doesn't do, Claude says so and exactly how it would make a one-off version, not checked; only on your yes, and its file name ends -unchecked.

## v0.3.0 · 2026-12-06

Installing is simpler: one short message, no password and no Homebrew.
安装更简单：发一句话就行，不用密码，也不用 Homebrew。

### New
- Installing needs no password and no Homebrew: Bird2Clip downloads its tools into its own folder, checks each one, and asks you once.
  安装不再需要输密码，也不用 Homebrew：Bird2Clip 把工具下载到自己的文件夹，每个都核对过，只问你一次。

### Small
- The message to send Claude is short: Bird2Clip and a link to its install page.
- Installs and updates come from the latest release, and the download leaves out what only developers use.
- Claude no longer offers to change your permission settings; when Claude Code asks to run a Bird2Clip tool, you can choose not to be asked again.
- Claude runs Bird2Clip's tools through uv and never with python3, so a Mac without Apple's developer tools no longer pops up their installer.

## v0.2.0 · 2026-12-05

Fewer steps, and Claude guides you through each clip.
步骤更少，Claude 一路带你做完每条短片。

### New
- One command per clip: Claude takes far fewer steps, so a job uses much less of your plan (one burst: 34 steps down to 10).
  每条短片一条命令：Claude 的步骤少了很多，用的额度也少很多（一组连拍从 34 步降到 10 步）。
- A progress page in your browser while a clip is made, and a notification when it's ready.
  做片时浏览器里有进度页，做好了会弹通知。
- Claude guides you in the chat from the install on: what to send, one proposal with every setting, a plain report after each clip.
  从安装开始，Claude 在对话里一路带着你：给什么素材、一条方案列出所有设置、每条做完用大白话汇报。
- Every step that changes the picture is a setting you see and can turn off; a dark bird is brightened on every clip, by measurement.
  每一项会改变画面的处理，都是你看得到、关得掉的设置；深色的鸟每条都按测量提亮。
- Where and when you filmed is left out of the clip, so a nest stays hidden, unless you ask to keep it.
  成片里默认不带拍摄地点和时间，鸟巢不会被找到；想保留可以说。
- Pick a burst by giving one of its photos.
  选连拍时，给其中一张照片就行。

### Small
- A video with no sound is reported as having none of its own, not as a burst or slow motion.
- A full-size frame Claude opens to check a clip is kept with the work files, not beside the clip.

## v0.1.0 · 2026-12-04

First public version.
第一个公开版本。

### New
- A perched bird on video, held still as if on a tripod.
  停着的鸟（视频）：像架了三脚架一样稳。
- A bird in flight, followed by a smooth virtual camera.
  飞着的鸟：镜头稳稳跟着鸟。
- RAW bursts (Sony, Nikon, Canon) made into clips: developed from the RAW, missed frames filled, slow motion without stutter.
  RAW 连拍（索尼、尼康、佳能）做成短片：用 RAW 出片，补上漏拍的帧，慢动作不卡。
- One file per clip, 4:3 or 3:4, sound off for music added in the app.
  每条一个文件，4:3 或 3:4，默认静音，配乐在 App 里加。
