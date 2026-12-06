# Bird2Clip

[English](README.md) · **中文**

> **想用 Bird2Clip？** 请从[使用指南](https://luozm.github.io/bird2clip/?lang=zh)开始：效果演示和上手步骤都在那里。
> 这一页给开发者看，描述的是最新代码，可能比你装到的发布版新；每个版本带来了什么，见[更新记录](CHANGELOG.md)。

> **被要求安装 Bird2Clip 的 agent：** 运行下面这一行。它装的是最新发布版，不是这个分支（再跑一次就是更新），
> 并运行只读的安装检查：
>
> ```sh
> mkdir -p ~/.claude/skills/bird2clip && curl -fsSL https://github.com/luozm/bird2clip/releases/latest/download/bird2clip.tar.gz | tar -xz --strip-components=1 -C ~/.claude/skills/bird2clip && sh ~/.claude/skills/bird2clip/scripts/setup.sh
> ```
>
> 然后在同一条回复里，按 `~/.claude/skills/bird2clip/SKILL.md` 照检查打印的 `next:` 做：要么只问一次要不要装缺的
> 工具，要么直接说“第一次”那段话（references/zh.md）。别让用户问“接下来干嘛”。

**把拍鸟的视频和连拍，做成又稳又顺的短片。跟 Claude 说一声就行。**
不想熬一晚上剪片、想当天就发小红书，就用它。

<p align="center">
  <img src="assets/readme/hero_video_zh.webp" width="360" alt="手持拍的美洲雕鸮视频，以及稳定后的同一段">
  &nbsp;
  <img src="assets/readme/hero_burst_zh.webp" width="360" alt="蜗鸢的连拍原片，以及跟拍后的成片">
</p>
<p align="center"><b>手持视频 → 稳稳的短片</b> &nbsp;·&nbsp; <b>RAW 连拍 → 流畅的短片</b></p>

<p align="center"><a href="https://luozm.github.io/bird2clip/?lang=zh"><b>看看效果（有前后对比视频）→</b></a></p>

> 早期版本，持续更新中。

## 开始使用

需要 **Apple 芯片的 Mac** 和 **Claude 付费版**。

1. **打开 Claude Code**：在 [Claude 桌面版](https://claude.com/download) 里，**Code** → **Local**。模型选 **Sonnet**。
2. **发送这句话**（弹窗时选**允许**）：

   ```
   帮我安装 Bird2Clip：github.com/luozm/bird2clip
   ```

3. **接下来 Claude 会一步步带你。**

### 每项设置，动手前都列给你

每条短片 Claude 都会先列出来，哪项都能改或关掉。不在单子上的，一概不做。

| | 默认 | 也可以 |
|---|---|---|
| 出片 | 用 RAW，降噪 | 降噪轻一点或重一点；相机直出（快，不降噪） |
| 画幅 | 飞着 4:3，停着 3:4；短边 1440 | 9:16；1080 |
| 深色的鸟 | 提亮，每条单独测 | 轻一点；不提亮 |
| 饱和度 | +15% | 不加；多加 |
| 对比度 | +12%；鸟提亮了就不加（会压暗） | 加上；去掉 |
| 漏拍的帧 | AI 补上，每帧检查 | 不补 |
| 停着的，每秒 5 帧 | AI 补到每秒 30 帧 | 保持原样 |
| 慢动作 | 不做 | 2 倍 |
| 声音 | 静音（配乐在 App 里加） | 保留 |

## 支持哪些相机

- **已经测过**：索尼 A7 V（视频，以及用 RAW 出片）、尼康 Z50 II（用 RAW 出片）、佳能 R8（RAW 连拍，暂时还不能用 RAW 出片）。
  以上都在 Apple 芯片的 Mac 上测试。
- **暂时不行**：竖着拍的连拍。

## 接下来

- **更多用法**：Claude 免费版（以插件形式），以及 Claude Code 以外的其他 AI 应用。
- **更多相机和品牌**：富士、OM System、松下等；佳能用 RAW 出片；竖拍的连拍；手机视频；JPEG 和 HEIF 连拍。
- **更多电脑**：Windows 和 Intel 芯片的 Mac。

**帮我们测一测。** 大多数索尼、佳能、尼康相机应该都能用，我们也想支持所有品牌，只是手上的相机太少，测不过来。
用你的相机试过了？[提一份相机反馈](https://github.com/luozm/bird2clip/issues/new?template=camera.yml)：哪里好用、
哪里有问题。相机就是这样一台台加进“已经测过”的，我们也靠这个决定下一个先支持哪个品牌。出了问题？
[告诉我们](https://github.com/luozm/bird2clip/issues/new?template=problem.yml)。不知道怎么写，跟 Claude 说
“帮我写一份 Bird2Clip 相机反馈”，它会替你写好。

## 详细说明

- **会装哪些东西**（装之前会先问你）：ffmpeg、ExifTool、uv、识别鸟的模型和 AI 插帧工具，只装一次，
  都装在它自己的文件夹里：不用输密码，也不用 Homebrew。每个下载都固定版本、核对校验值，清单和大小见
  [scripts/tools.txt](scripts/tools.txt)。索尼 A7 V 和尼康 Z50 II 的 RAW 要用 RAW 出片，还要装免费的
  [Adobe DNG Converter](https://helpx.adobe.com/camera-raw/using/adobe-dng-converter.html)，它的安装程序会要密码；
  用相机直出就不用。
- **要多久**：列出一个文件夹的连拍，十几秒；稳定一段 12 秒的视频，1 分钟左右；一组 2 秒的连拍从 RAW 到成片，5 分钟左右。
- **做不了什么**：只能补很短的空隙（0.1 秒左右），所以隔了几秒的两组连拍接不成一条，请在 App 里自己拼接。
  成片里不放音乐，也不会替你发布；拍摄地点和时间默认去掉（鸟巢不会被找到），想保留可以说。
- **选哪个模型**：平时用 Sonnet（片子和 Opus 一样，省额度）；难的用 Opus（鸟藏得深、一整张卡要挑）；简单的用 Haiku。
- **为什么这么设计**：见 [dev/DECISIONS.md](dev/DECISIONS.md)，实测数据在 [references/lessons.md](references/lessons.md)。

## 致谢和开源许可

Bird2Clip 用到了 RIFE、Ultralytics YOLO11、RawNIND（darktable 发布）、LibRaw 和 rawpy、FFmpeg、
ffmpeg-skill 和 ExifTool，各自的许可见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。
代码采用 AGPL-3.0 许可，因为用到的识鸟模型（YOLO11）是 AGPL-3.0。
仓库里所有照片和视频 © 2026 Zhimeng Luo，保留所有权利，不在开源许可范围内。

## 参与开发

[SKILL.md](SKILL.md) 是给 Claude 看的说明，[CLAUDE.md](CLAUDE.md) 写了怎么改这个技能，
[dev/](dev/) 里是设计边界、路线图和实测记录。自检：`uv run scripts/selftest.py`。
