# Bird2Clip

[English](README.md) · **中文**

**把拍鸟的视频和连拍，变成稳定流畅的短片。只要和 Claude 说一声。**

<p align="center">
  <img src="assets/readme/hero_video_zh.webp" width="360" alt="手持拍的猫头鹰视频，以及稳住之后的同一段">
  &nbsp;
  <img src="assets/readme/hero_burst_zh.webp" width="360" alt="蜗鸢的 RAW 连拍原片，以及平稳跟拍后的短片">
</p>
<p align="center"><b>抖动视频 → 稳定短片</b> &nbsp;·&nbsp; <b>RAW 连拍 → 流畅短片</b></p>

<p align="center"><a href="https://luozm.github.io/bird2clip/?lang=zh"><b>看看它能做什么，附前后对比视频 →</b></a></p>

> 早期版本，持续开发中。

## 开始使用

你需要一台 **Apple 芯片的 Mac**，以及 **付费的 Claude 套餐**（Pro 或更高）。

1. **在 Mac 上打开 Claude Code**：在 [Claude 桌面应用](https://claude.com/download) 里打开 **Code**，
   选择 **Local**。Chat 和 Cowork 读不到你的照片。
2. **发送这句话：**

   ```
   Install Bird2Clip from github.com/luozm/bird2clip
   ```

就这样。Claude 会安装它，需要别的工具时先问你，然后告诉你它能做什么。

## 目前支持

- **已测试**：索尼 A7 V（视频，以及 RAW 连拍冲洗）、尼康 Z50 II（RAW 连拍冲洗）、
  佳能 R8（RAW 连拍），Apple 芯片的 Mac。
- **接下来**：更多相机、冲洗佳能 RAW；手机视频、JPEG 和 HEIF 连拍；Windows 和 Intel 芯片的 Mac。

用了别的相机，或者遇到问题？[提交反馈](https://github.com/luozm/bird2clip/issues/new/choose)。
可以让 Claude 帮你写：对它说 *"帮我写一份 Bird2Clip 相机反馈"*。

## 详细说明

- **会安装什么**（先问你）：通过 Homebrew 安装 ffmpeg、ExifTool、uv 和 Python，以及识别鸟的模型和
  生成中间帧的工具；一次性约 2 GB。还没有 Homebrew？Claude 会告诉你怎么自己安装。索尼 A7 V 和
  尼康 Z50 II 的 RAW 还需要免费的 [Adobe DNG Converter](https://helpx.adobe.com/camera-raw/using/adobe-dng-converter.html)。
  完整列表：[references/setup.md](references/setup.md)。
- **要多久**：列出文件夹里的连拍，几秒；一段 12 秒视频稳住，约 1 分钟；一组 2 秒连拍冲洗加成片，约 5 分钟。
- **限制**：只补很短的空缺（约 0.1 秒），所以不会把相隔几秒的连拍拼成一条，请在 App 里排列。
  它不在文件里放音乐，也不替你发布。
- **为什么这样设计**：[dev/DECISIONS.md](dev/DECISIONS.md)；测量数据见 [references/lessons.md](references/lessons.md)。

## 安装（由 Claude 完成）

```sh
mkdir -p ~/.claude/skills/bird2clip && curl -fsSL https://github.com/luozm/bird2clip/archive/refs/heads/main.tar.gz | tar -xz --strip-components=1 -C ~/.claude/skills/bird2clip
```

然后读 `~/.claude/skills/bird2clip/SKILL.md` 并照做：先做安装检查，再给新用户看功能菜单。
再运行一次同样的命令即可更新。

## 致谢与许可

基于 RIFE、Ultralytics YOLO11、RawNIND（由 darktable 发布）、LibRaw 和 rawpy、FFmpeg、ffmpeg-skill
和 ExifTool；许可见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。代码以 AGPL-3.0 开源，因为它使用的
鸟类识别模型是 AGPL-3.0。本仓库中所有照片和视频 © 2026 Zhimeng Luo，保留所有权利，不在软件许可范围内。

## 参与开发

[SKILL.md](SKILL.md) 是 Claude 读的说明；[CLAUDE.md](CLAUDE.md) 讲怎么修改；[dev/](dev/) 里有边界、
路线图和真实运行记录。自检：`uv run scripts/selftest.py`。
