# Bird2Clip

[English](README.md) · **中文**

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

需要 **Apple 芯片的 Mac**（“关于本机”里写着 “Apple M…”）和 **Claude 付费版**。

1. **打开 Claude Code**：[Claude 桌面版](https://claude.com/download) → **Code** → **Local**（Chat 和 Cowork
   读不到照片）；让选文件夹就选放照片的那个。模型选 **Sonnet**（片子和 Opus 一样，省额度）；难的用 Opus，
   简单的用 Haiku。
2. **发送这句话：**

   ```
   帮我安装 Bird2Clip：github.com/luozm/bird2clip
   ```

   Claude 先问再装（大约 2 GB，只装一次）。没有 Homebrew 的话，会教你在“终端”里粘贴一行。装好后它会告诉你下一步。
3. **告诉它做哪些**：在访达里每组连拍选一张，按 Option-Command-C，粘贴，发送。也可以把文件夹或视频拖进来。
4. **看一眼设置，回“可以”**：每一项设置都会先列出来（见下表），哪项都能改或关掉。
5. **等一组大约 5 分钟**：浏览器里的页面显示进度，做好会弹通知。成片在“影片”→ RedNote 里，每条都附上做了什么。

Claude 要运行东西时会问，选**允许**（它会问一次，以后它自己的工具要不要不再问）。随时可以叫停；停了之后发“继续”。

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
- **计划支持**：竖拍的连拍，更多相机，佳能用 RAW 出片；手机视频、JPEG 和 HEIF 连拍；Windows 和 Intel 芯片的 Mac。

用的是别的相机，或者遇到了问题？欢迎[提反馈](https://github.com/luozm/bird2clip/issues/new/choose)。
不知道怎么写也没关系，跟 Claude 说“帮我写一份 Bird2Clip 相机反馈”，它会替你写好。

## 详细说明

- **会装哪些东西**（装之前会先问你）：通过 Homebrew 装 ffmpeg、ExifTool、uv 和 Python，
  再加上识别鸟的模型和 AI 插帧工具，一共约 2 GB，只装一次。还没装 Homebrew 的话，Claude 会告诉你怎么自己装。
  索尼 A7 V 和尼康 Z50 II 的 RAW 还要装一个免费的
  [Adobe DNG Converter](https://helpx.adobe.com/camera-raw/using/adobe-dng-converter.html)。
  完整清单见 [references/setup.md](references/setup.md)。
- **要多久**：列出一个文件夹的连拍，十几秒；稳定一段 12 秒的视频，1 分钟左右；一组 2 秒的连拍从 RAW 到成片，5 分钟左右。
- **做不了什么**：只能补很短的空隙（0.1 秒左右），所以隔了几秒的两组连拍接不成一条，请在 App 里自己拼接。
  成片里不放音乐，也不会替你发布。
- **为什么这么设计**：见 [dev/DECISIONS.md](dev/DECISIONS.md)，实测数据在 [references/lessons.md](references/lessons.md)。

## 安装（Claude 来做）

```sh
mkdir -p ~/.claude/skills/bird2clip && curl -fsSL https://github.com/luozm/bird2clip/archive/refs/heads/main.tar.gz | tar -xz --strip-components=1 -C ~/.claude/skills/bird2clip
```

装好后不等用户问，在同一条回复里接着做：读 `~/.claude/skills/bird2clip/SKILL.md`，先检查缺什么，
最后要么只问一次要不要装缺的工具，要么直接说它的“第一次”那段话（references/zh.md）。别让用户问“接下来干嘛”。
想更新，再跑一遍同样的命令。

## 致谢和开源许可

Bird2Clip 用到了 RIFE、Ultralytics YOLO11、RawNIND（darktable 发布）、LibRaw 和 rawpy、FFmpeg、
ffmpeg-skill 和 ExifTool，各自的许可见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。
代码采用 AGPL-3.0 许可，因为用到的识鸟模型（YOLO11）是 AGPL-3.0。
仓库里所有照片和视频 © 2026 Zhimeng Luo，保留所有权利，不在开源许可范围内。

## 参与开发

[SKILL.md](SKILL.md) 是给 Claude 看的说明，[CLAUDE.md](CLAUDE.md) 写了怎么改这个技能，
[dev/](dev/) 里是设计边界、路线图和实测记录。自检：`uv run scripts/selftest.py`。
