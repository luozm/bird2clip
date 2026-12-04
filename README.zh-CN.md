# Bird2Clip

[English](README.md) · **中文**

**把拍鸟的视频和连拍，变成稳定流畅的短片。只要和 Claude 说一声。**

<p align="center">
  <img src="assets/readme/hero_video_zh.webp" width="360" alt="手持拍的猫头鹰视频，以及稳住之后的同一段">
  &nbsp;
  <img src="assets/readme/hero_burst_zh.webp" width="360" alt="蜗鸢的 RAW 连拍原片，以及平稳跟拍后的短片">
</p>
<p align="center"><b>抖动视频 → 稳定短片</b> &nbsp;·&nbsp; <b>RAW 连拍 → 流畅短片</b></p>

<p align="center"><a href="https://luozm.github.io/bird2clip/?lang=zh"><b>查看完整介绍和前后对比视频 →</b></a></p>

> 早期版本，持续开发中。

## 它能做什么

告诉 Claude 你拍了什么，就能拿到可以直接发的短片。

- **停栖的鸟（视频）**：稳得像上了三脚架。
- **飞行的鸟**：虚拟镜头平稳跟拍。
- **一个 RAW 连拍文件夹**：挑中的每组连拍做成一条短片，从 RAW 冲洗，补上漏拍的帧，慢动作不卡顿。

你的照片只读不改，不上传任何东西，相机拍到的每一帧都原样保留。

## 开始使用

你需要一台 **Apple 芯片的 Mac**，以及 **付费的 Claude 套餐**（Pro 或更高）。

1. **在 Mac 上打开 Claude Code**：在 [Claude 桌面应用](https://claude.com/download) 里打开 **Code**，
   选择 **Local**。Chat 和 Cowork 读不到你的照片。
2. **发送这句话：**

   ```
   Install Bird2Clip from github.com/luozm/bird2clip
   ```

就这样。Claude 会安装它，需要别的工具时先问你，然后告诉你它能做什么。

### 安装（由 Claude 完成）

```sh
mkdir -p ~/.claude/skills/bird2clip && curl -fsSL https://github.com/luozm/bird2clip/archive/refs/heads/main.tar.gz | tar -xz --strip-components=1 -C ~/.claude/skills/bird2clip
```

然后读 `~/.claude/skills/bird2clip/SKILL.md` 并照做：先做安装检查，再给新用户看功能菜单。
再运行一次同样的命令即可更新。

## 目前支持

- **已测试**：索尼 A7 V（视频，以及 RAW 连拍冲洗）、尼康 Z50 II（RAW 连拍冲洗）、
  佳能 R8（RAW 连拍），Apple 芯片的 Mac。
- **接下来**：更多相机、冲洗佳能 RAW；手机视频、JPEG 和 HEIF 连拍；Windows 和 Intel 芯片的 Mac。

用了别的相机，或者遇到问题？[提交反馈](https://github.com/luozm/bird2clip/issues/new/choose)。
可以让 Claude 帮你写：对它说 *"帮我写一份 Bird2Clip 相机反馈"*。

## 致谢

[RIFE](https://github.com/nihui/rife-ncnn-vulkan)（生成中间帧）、
[Ultralytics YOLO11](https://github.com/ultralytics/ultralytics)（找到鸟）、
RawNIND（由 [darktable](https://www.darktable.org/) 发布，RAW 上的 AI 降噪）、
LibRaw 和 rawpy、[FFmpeg](https://ffmpeg.org/)、ffmpeg-skill、[ExifTool](https://exiftool.org/)、
PyTorch、NumPy、OpenCV 和 uv。许可见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

## 许可

AGPL-3.0，因为它使用的鸟类识别模型是 AGPL-3.0。`assets/` 里的照片和视频 © 2026 Zhimeng Luo，
保留所有权利，不在软件许可范围内。

## 参与开发

[SKILL.md](SKILL.md) 是 Claude 读的说明。[CLAUDE.md](CLAUDE.md) 讲怎么修改这个技能。
[dev/](dev/) 里有它的边界、决策、路线图和真实运行记录。自检：`uv run scripts/selftest.py`。
