# Bird2Clip

[English](README.md) · **中文**

> **想用 Bird2Clip？** 请从[使用指南](https://luozm.github.io/bird2clip/?lang=zh)开始：效果演示和上手步骤都在那里。
> 这一页给开发者看，描述的是最新代码，可能比你装到的发布版新；每个版本带来了什么，见[更新记录](CHANGELOG.md)。

> **被要求安装 Bird2Clip 的 agent：** 照 https://luozm.github.io/bird2clip/install.txt 做。它随每个发布版一起发布：一条命令，装最新发布版（不是这个分支），
> 并运行只读的安装检查。

**把拍鸟视频和 RAW 连拍，做成稳定、流畅的短片：交给 Claude，在网页上完成设置。**
省去整晚后期，当天即可发布到小红书。

<p align="center">
  <img src="assets/readme/hero_video_zh.webp" width="360" alt="手持拍摄的美洲雕鸮视频，以及稳定后的同一段">
  &nbsp;
  <img src="assets/readme/hero_burst_zh.webp" width="360" alt="食螺鸢的连拍原片，以及跟拍后的成片">
</p>
<p align="center"><b>手持视频 → 稳定的短片</b> &nbsp;·&nbsp; <b>RAW 连拍 → 流畅的短片</b></p>

<p align="center"><a href="https://luozm.github.io/bird2clip/?lang=zh"><b>看看效果（有前后对比视频）→</b></a></p>

> 早期版本，持续更新中。

## 开始使用

需要 **Apple 芯片的 Mac** 和 **Claude 付费版**。

1. **打开 Claude Code**：在 [Claude 桌面版](https://claude.com/download) 里，**Code** → **Local**。模型选 **Sonnet**。
2. **发送这句话**：

   ```
   帮我安装 Bird2Clip：https://luozm.github.io/bird2clip/install.txt
   ```

3. **之后由 Claude 逐步引导。**

支持中文和英文：对话与网页使用你输入的语言，网页右上角可切换。

### 全部设置，制作前一目了然

每条片子都在浏览器的网页上打开，照片上标出取景框，旁边列出以下设置；均可在网页上修改或关闭，取景框不准时点选鸟的位置；
需要用文字说明的要求，告诉 Claude。网页上方显示当前步骤（检查 → 选设置 → 制作 → 成片）和下一步操作。

| | 默认 | 也可以 |
|---|---|---|
| 图像来源 | RAW，降噪：标准 | 降噪：弱或强；机内 JPEG（快，不降噪） |
| 画幅、分辨率 | 飞行 4:3，停栖 3:4；1440p | 9:16；1080p |
| 镜头 | 飞行的鸟：跟拍；停栖的鸟：三脚架 | 鸟居中（取景更紧）；保留运镜（保留拍摄时的运镜，去除手抖；水面、天空等无法防抖时，制作前先询问） |
| 深色的鸟提亮 | 标准：提亮多少，按鸟有多暗来定 | 弱；关 |
| 饱和度 | 标准 | 关；低；高 |
| 对比度 | 标准；深色的鸟提亮时不加（避免压暗） | 关；低；高 |
| 漏拍的帧 | AI 补帧，逐帧检查；飞行中低于每秒 15 张的连拍不补（补帧易出错） | 保持原样 |
| 帧率（每秒 5 张的停栖连拍） | AI 补到每秒 30 帧 | 保持原帧率 |
| 补帧检查 | 开：逐帧检查，补坏的帧换回相邻原帧 | 关 |
| 慢动作 | 关 | 2 倍 |
| 声音 | 静音（在发布平台内添加配乐） | 保留 |
| 地点和时间（视频） | 去除（保护巢址） | 保留 |

## 支持哪些相机

- **已经测过**：索尼 A7 V（视频和 RAW 处理）、尼康 Z50 II（RAW 处理）、佳能 R8（RAW 连拍，暂不支持 RAW 处理）。
  以上都在 Apple 芯片的 Mac 上测试。
- **暂不支持**：竖拍连拍。

## 接下来

- **更多用法**：Claude 免费版（以插件形式），以及 Claude Code 以外的其他 AI 应用。
- **更多相机和品牌**：富士、OM System、松下等；佳能 RAW 处理；竖拍连拍；手机视频；JPEG 和 HEIF 连拍。
- **更多电脑**：Windows 和 Intel 芯片的 Mac。

**帮我们测一测。** 大多数索尼、佳能、尼康相机应该都能用，我们也想支持所有品牌，只是手上的相机太少，测不过来。
用你的相机试过了？[提一份相机反馈](https://github.com/luozm/bird2clip/issues/new?template=camera.yml)：哪里好用、
哪里有问题。相机就是这样一台台加进“已经测过”的，我们也靠这个决定下一个先支持哪个品牌。出了问题？
[告诉我们](https://github.com/luozm/bird2clip/issues/new?template=problem.yml)。不知道怎么写，跟 Claude 说
“帮我写一份 Bird2Clip 相机反馈”，它会替你写好。

## 详细说明

- **更新**：有新版时，Claude 会在对话开始时告诉你这一版的重点，你同意后再更新；设置和成片都保留。
- **会装哪些东西**（装之前会先问你）：它自己的 Python、uv、ffmpeg、ExifTool、识别鸟的模型和 AI 补帧工具，
  只装一次，都装在它自己的文件夹里：不用输密码，不用 Homebrew，也不会弹窗要你安装 Apple 的命令行开发者工具。
  对 Claude 说“卸载 Bird2Clip”即可全部删除，成片保留。每个下载都固定版本、核对校验值，清单和大小见
  [scripts/tools.txt](scripts/tools.txt)。LibRaw 读不了的 RAW（目前是索尼 A7 V 和尼康 Z50 II）要经过免费的
  [Adobe DNG Converter](https://helpx.adobe.com/camera-raw/using/adobe-dng-converter.html) 才能进行 RAW 处理：
  某组连拍用得上时，Claude 会提起，并说清怎么装。它的安装程序会要密码；用机内 JPEG 就不用。
- **耗时**：列出一个文件夹的连拍，十几秒；稳定一段 12 秒的视频，约 1 分钟；一组 2 秒的连拍从 RAW 到成片，约 5 分钟。
- **限制**：只能补极短的间隔（约 0.1 秒），相隔几秒的两组连拍无法接成一条，请在发布平台内自行拼接。
- **模型选择**：一般用 Sonnet（成片与 Opus 相同，更省额度）；复杂情况用 Opus（鸟不易辨认、整张存储卡需要挑选）；简单的用 Haiku。
- **为什么这么设计**：见 [dev/DECISIONS.md](dev/DECISIONS.md)，实测数据在 [references/lessons.md](references/lessons.md)。

## 致谢和开源许可

Bird2Clip 用到了 RIFE、Ultralytics YOLO11、RawNIND（darktable 发布）、LibRaw 和 rawpy、FFmpeg、
ffmpeg-skill 和 ExifTool，鸟名来自 eBird，各自的许可见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。
代码采用 AGPL-3.0 许可，因为用到的识鸟模型（YOLO11）是 AGPL-3.0。
仓库里所有照片和视频 © 2026 Zhimeng Luo，保留所有权利，不在开源许可范围内。

## 参与开发

[SKILL.md](SKILL.md) 是给 Claude 看的说明，[CLAUDE.md](CLAUDE.md) 写了怎么改这个技能，
[dev/](dev/) 里是设计边界、路线图和实测记录。自检：`uv run scripts/selftest.py`。
