# Bird2Clip

[English](README.md) · **中文**

[![最新版本](https://img.shields.io/github/v/release/luozm/bird2clip?label=release)](https://github.com/luozm/bird2clip/releases/latest)
[![检查](https://github.com/luozm/bird2clip/actions/workflows/check.yml/badge.svg)](https://github.com/luozm/bird2clip/actions/workflows/check.yml)

一个 Claude 技能：在你的 Mac 上，把拍鸟视频和 RAW 连拍做成稳定、流畅的短片。

**想用 Bird2Clip？请从[使用指南](https://luozm.github.io/bird2clip/?lang=zh)开始：** 能做什么、全部设置、如何上手，
中英文都有。这一页面向开发者，描述的是最新代码，可能比你安装的发布版新（见[更新记录](CHANGELOG.md)）。

> **被要求安装 Bird2Clip 的 agent：** 照 https://luozm.github.io/bird2clip/install.txt 做。它随每个发布版一起发布：一条命令，装最新发布版（不是这个分支），
> 并运行只读的安装检查。

<p align="center">
  <img src="assets/readme/hero_video_zh.webp" width="360" alt="手持拍摄的美洲雕鸮视频，以及稳定后的同一段">
  &nbsp;
  <img src="assets/readme/hero_burst_zh.webp" width="360" alt="食螺鸢的连拍原片，以及跟拍后的成片">
</p>
<p align="center"><b>手持视频 → 稳定的短片</b> &nbsp;·&nbsp; <b>RAW 连拍 → 流畅的短片</b></p>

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

## 能做什么

- **视频**：停栖的鸟稳如三脚架；飞行的鸟由虚拟镜头平滑跟拍。
- **RAW 连拍**（索尼、佳能、尼康）：每组做成一条片子，从 RAW 经 AI 降噪处理；相机漏拍的帧由 AI 补上并逐帧检查；
  可选 2 倍慢动作。
- **在浏览器的网页上**：每条片子的照片和取景框、提前检查发现的问题、每项设置及默认值，之后是进度和成片。
  其他要求在对话中告诉 Claude。
- **可直接发布**：4:3、3:4 或 9:16；轻度调色；静音，便于在发布平台配乐；去除拍摄地点和时间。

## 隐私

全部在你的 Mac 上处理。照片和视频只读取，不修改、不上传；成片默认去除拍摄地点和时间。网页只在你的 Mac 上提供
（127.0.0.1）。Bird2Clip 只在两种情况下联网：征得同意后下载所需工具；检查是否有新版，此时只从 GitHub 读取一个
小文件，不发送任何关于你或你的照片的信息。

会安装的内容都装在它自己的文件夹里，不用输密码，也不用 Homebrew：它自己的 Python、uv、ffmpeg、ExifTool、识别鸟的
模型和 AI 补帧工具，每一项都固定版本、核对校验值（[scripts/tools.txt](scripts/tools.txt)）。对 Claude 说
“卸载 Bird2Clip”即可全部删除，成片保留。

## 工作原理

Claude 按 [SKILL.md](SKILL.md) 运行各个脚本；每一步只看一张鸟的预览图，不逐帧查看。每条片子：

1. **检查**（`make.py --check`）：在每张照片或每个时刻中找鸟（YOLO11，`detect.py`），算出每种镜头的取景框
   （`follow.py`），并列出可能的问题：翅膀被裁、漏拍的帧、相机晃动太大。
2. **网页**（`bench.py`、`bench.html`）：本机 127.0.0.1 上的小服务，显示检查结果和全部设置；用户在网页上的选择和
   在对话中的要求修改同一条片子；按“制作”后排队制作。
3. **制作**（`make.py`）：RAW 处理（`bursts.py`、`develop.py`：RawNIND 降噪并对齐相机的色调，在显卡上计算）或使用
   机内 JPEG；稳住（`lock.py`）或跟拍（`follow.py`）；漏拍的帧和慢动作由 RIFE 生成（`interp.py`），每一帧 AI 补帧都
   经过检查，补坏的换成相邻原帧（`judge.py`）；深色的鸟提亮（`shadows.py`）、调色（ffmpeg-skill）、去除地点和时间
   （`finish.py`）。
4. **验证**：每条成片都经过测量（鸟是否完整、背景是否稳定、AI 补帧是否正常），报告写明做了什么；Claude 查看预览图后
   才告诉用户片子已完成。

为什么这样设计：[dev/DECISIONS.md](dev/DECISIONS.md)；背后的实测数据：[references/lessons.md](references/lessons.md)。

## 仓库结构

| 位置 | 内容 |
|---|---|
| [SKILL.md](SKILL.md)、[references/](references/) | Claude 读的内容：步骤、如何与用户沟通（中英文）、用户读到的用词（[terms.md](references/terms.md)） |
| [scripts/](scripts/) | Claude 运行的工具、安装脚本及其固定版本的工具清单、自检 |
| [vendor/ffmpeg-skill/](vendor/ffmpeg-skill/) | ffmpeg-skill，原样复制（MIT） |
| [assets/guide/](assets/guide/) | 使用指南页面；它和安装说明页随每个发布版发布 |
| [dev/](dev/) | 设计边界、决定记录、路线图、实测记录，以及发布和文档工具 |
| [CLAUDE.md](CLAUDE.md) | 如何修改这个技能：从需求到提交和发布 |

## 开发

在装有 [uv](https://docs.astral.sh/uv/) 的 Apple 芯片 Mac 上：

```
sh scripts/setup.sh                 # 这台 Mac 已有什么；加 --install 安装所需工具
git config core.hooksPath dev/hooks # 每个克隆做一次：每次提交都会运行文档检查和相关自检
uv run scripts/selftest.py          # 完整自检，使用虚构的片段
python3 dev/checkdocs.py            # 文档检查
```

结果取决于画面内容的改动，要在真实片段上验证，并记入 [dev/TRIALS.md](dev/TRIALS.md)；哪些需要真实素材见
[dev/TEST-MATERIAL.md](dev/TEST-MATERIAL.md)。发布流程见 [CLAUDE.md](CLAUDE.md) 的“A release”。参与贡献：
[CONTRIBUTING.md](CONTRIBUTING.md)；安全问题：[SECURITY.md](SECURITY.md)。

## 测试情况

- **相机**：索尼 A7 V（视频和 RAW 处理）、尼康 Z50 II（RAW 处理）、佳能 R8（RAW 连拍，使用机内 JPEG），均在 Apple
  芯片的 Mac 上测试。索尼和尼康的 RAW 要通过 Adobe 免费的
  [DNG Converter](https://helpx.adobe.com/camera-raw/using/adobe-dng-converter.html) 读取，某组连拍用得上时
  Claude 会提出。
- **暂不支持**：竖拍连拍；佳能 RAW 处理。

## 接下来

- **更多用法**：Claude 免费版（以插件形式），以及 Claude Code 以外的其他 AI 应用。
- **更多相机和品牌**：富士、OM System、松下等；佳能 RAW 处理；竖拍连拍；手机视频；JPEG 和 HEIF 连拍。
- **更多电脑**：Windows 和 Intel 芯片的 Mac。

**帮我们测一测。** 大多数索尼、佳能、尼康相机应该都能用，我们也希望支持所有品牌，但手上的相机有限。用你的相机试过了？
[提交相机反馈](https://github.com/luozm/bird2clip/issues/new?template=camera.yml)：哪些正常、哪些有问题。相机就是这样
加入“已测试”列表的，我们也据此决定下一个支持的品牌。遇到问题？
[告诉我们](https://github.com/luozm/bird2clip/issues/new?template=problem.yml)。也可以让 Claude 代写：
对它说“帮我写一份 Bird2Clip 相机反馈”。

如果 Bird2Clip 对你有帮助，欢迎给仓库点一个 star，让更多拍鸟的人找到它。

## 致谢和开源许可

Bird2Clip 用到了 RIFE、Ultralytics YOLO11、RawNIND（darktable 发布）、LibRaw 和 rawpy、FFmpeg、
ffmpeg-skill 和 ExifTool，鸟名来自 eBird，各自的许可见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。
代码采用 AGPL-3.0 许可，因为用到的识鸟模型（YOLO11）是 AGPL-3.0。
仓库里所有照片和视频 © 2026 Zhimeng Luo，保留所有权利，不在开源许可范围内。
