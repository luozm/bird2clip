<p align="center">
  <img src="assets/readme/icon.svg" width="88" alt="">
</p>

<h1 align="center">Bird2Clip</h1>

<p align="center">
  <b>专为拍鸟打造的视频制作工具</b><br>
  Claude 技能 · 搭载 Apple 芯片的 Mac<br>
  免费开源
</p>

<p align="center">
  <a href="https://github.com/luozm/bird2clip/releases/latest"><img src="https://img.shields.io/github/v/release/luozm/bird2clip?label=release" alt="最新版本"></a>
  <img src="https://img.shields.io/badge/macOS-Apple%20silicon-lightgrey?logo=apple" alt="macOS，Apple 芯片">
  <img src="https://img.shields.io/badge/runs-on%20your%20Mac-2f6b45" alt="在本机处理">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-AGPL--3.0-blue" alt="AGPL-3.0 许可"></a>
</p>

<p align="center">
  <sub>支持的相机</sub><br>
  <a href="#支持的相机"><img src="https://img.shields.io/badge/-%E7%B4%A2%E5%B0%BC-2f6b45?style=for-the-badge&logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0naHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmcnIHZpZXdCb3g9JzAgMCAyNCAyNCcgZmlsbD0nbm9uZScgc3Ryb2tlPSd3aGl0ZScgc3Ryb2tlLXdpZHRoPScyJyBzdHJva2UtbGluZWNhcD0ncm91bmQnIHN0cm9rZS1saW5lam9pbj0ncm91bmQnPjxwYXRoIGQ9J00xNC41IDRoLTVMNyA3SDRhMiAyIDAgMCAwLTIgMnY5YTIgMiAwIDAgMCAyIDJoMTZhMiAyIDAgMCAwIDItMlY5YTIgMiAwIDAgMC0yLTJoLTNsLTIuNS0zeicvPjxjaXJjbGUgY3g9JzEyJyBjeT0nMTMnIHI9JzMnLz48L3N2Zz4=" alt="索尼"></a>
  <a href="#支持的相机"><img src="https://img.shields.io/badge/-%E5%B0%BC%E5%BA%B7-2f6b45?style=for-the-badge&logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0naHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmcnIHZpZXdCb3g9JzAgMCAyNCAyNCcgZmlsbD0nbm9uZScgc3Ryb2tlPSd3aGl0ZScgc3Ryb2tlLXdpZHRoPScyJyBzdHJva2UtbGluZWNhcD0ncm91bmQnIHN0cm9rZS1saW5lam9pbj0ncm91bmQnPjxwYXRoIGQ9J00xNC41IDRoLTVMNyA3SDRhMiAyIDAgMCAwLTIgMnY5YTIgMiAwIDAgMCAyIDJoMTZhMiAyIDAgMCAwIDItMlY5YTIgMiAwIDAgMC0yLTJoLTNsLTIuNS0zeicvPjxjaXJjbGUgY3g9JzEyJyBjeT0nMTMnIHI9JzMnLz48L3N2Zz4=" alt="尼康"></a>
  <a href="#支持的相机"><img src="https://img.shields.io/badge/-%E4%BD%B3%E8%83%BD-2f6b45?style=for-the-badge&logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0naHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmcnIHZpZXdCb3g9JzAgMCAyNCAyNCcgZmlsbD0nbm9uZScgc3Ryb2tlPSd3aGl0ZScgc3Ryb2tlLXdpZHRoPScyJyBzdHJva2UtbGluZWNhcD0ncm91bmQnIHN0cm9rZS1saW5lam9pbj0ncm91bmQnPjxwYXRoIGQ9J00xNC41IDRoLTVMNyA3SDRhMiAyIDAgMCAwLTIgMnY5YTIgMiAwIDAgMCAyIDJoMTZhMiAyIDAgMCAwIDItMlY5YTIgMiAwIDAgMC0yLTJoLTNsLTIuNS0zeicvPjxjaXJjbGUgY3g9JzEyJyBjeT0nMTMnIHI9JzMnLz48L3N2Zz4=" alt="佳能"></a>
</p>

<p align="center">
  <a href="https://luozm.github.io/bird2clip/?lang=zh"><b>使用指南和示例</b></a> ·
  <a href="#安装"><b>安装</b></a> ·
  <a href="https://luozm.github.io/bird2clip/?lang=zh#faq"><b>常见问题</b></a> ·
  <a href="CHANGELOG.md"><b>更新记录</b></a> ·
  <a href="README.md"><b>English</b></a>
</p>

<p align="center">
  <img src="assets/readme/hero_video_zh.webp" width="360" alt="手持拍摄的美洲雕鸮视频，以及稳定后的同一段">
  &nbsp;
  <img src="assets/readme/hero_burst_zh.webp" width="360" alt="食螺鸢的连拍原片，以及跟拍后的成片">
</p>

拍了一组飞版连拍，想发到小红书？把其中一张照片拖给 Claude，它会做成可以直接发布的成片。

全程在你的 Mac 上处理，原片不会被改动。

⭐ 如果 Bird2Clip 对你有帮助，欢迎点个 Star，让更多拍鸟爱好者找到它。

## 主要功能

- **连拍成片**：RAW 连拍直接做成视频，不用剪辑软件
- **智能跟拍**
  - 取景框跟着鸟走，鸟在画面里更大
  - 每一帧都完整入镜
- **视频防抖**
  - 手持拍停栖的鸟，画面像上了三脚架
  - 鸟的动作完整保留
- **AI 补帧**
  - 补上漏拍的帧
  - 2 倍慢动作不卡顿
  - 每一帧都检查，出错的换回原帧
- **RAW 处理**
  - 噪点多：AI 降噪
  - 噪点少：用更清晰的机内 JPEG
  - 保留原厂色彩，深色的鸟自动提亮
- **可直接发布**
  - 画幅 4:3、3:4 或 9:16
  - 轻度调色
  - 默认静音，便于在发布平台配乐
  - 去除拍摄地点和时间

## 怎么用

AI 当参谋，决定权在你。

1. **你**：拖入素材，说一句要求
2. **AI**
   - 先看一遍素材
   - 可能做不好的地方，先告诉你
   - 推荐适合的设置
3. **你**
   - 在网页上定设置
   - AI 的推荐要你点“采用”才生效
   - 也可以直接跟 AI 说（边聊边调）
4. **自动**
   - 按“制作”后，防抖、补帧、降噪各用专门的工具
   - 做完检查画面稳不稳、鸟是否完整

不满意？再做一版：

- AI 也会看成片并指出问题
- 你改设置或跟 AI 说，再按“修改设置，重新制作”
- 每一版都留在网页上

<p align="center">
  <img src="assets/guide/workbench_zh.jpg" width="760" alt="网页：左侧是片段列表，中间是照片和取景框，下方是整组照片，右侧是设置">
  <br><sub>每段视频都会在浏览器中打开一个网页：照片和取景框、检查结果、全部设置，以及“制作”按钮。</sub>
</p>

全部设置和更多示例，请见[使用指南](https://luozm.github.io/bird2clip/?lang=zh)。

## 安装

**需要**：

- 搭载 Apple 芯片的 Mac
- [Claude 桌面版](https://claude.com/download)和 Claude 付费套餐

Bird2Clip 本身免费。

1. 打开 Claude Code：在 Claude 桌面版中，进入 **Code** → **Local**
2. 发送这句话：

   ```
   帮我安装 Bird2Clip：https://luozm.github.io/bird2clip/install.txt
   ```

3. 之后由 Claude 引导
   - 先列出要安装的内容，征得你同意后再安装
   - 安装完成后，告诉你如何开始

更新和卸载：

- **更新**：有新版本时，Claude 会在对话开始时提示
- **卸载**：对 Claude 说“卸载 Bird2Clip”，安装的内容会全部删除，成片保留

## 支持的相机

- **索尼、尼康、佳能**：视频和 RAW 连拍，横拍、竖拍都可以
- **其他品牌**：欢迎试用后[提交相机反馈](https://github.com/luozm/bird2clip/issues/new?template=camera.yml)，帮助我们支持更多相机

## 照片隐私

- **原片不会被改动**：照片和视频只读取，不修改
- **不上传任何内容**：全部在你的 Mac 上处理。只在两种情况下联网：
  - 征得你同意后下载所需工具
  - 检查是否有新版本：只从 GitHub 读取一个小文件，不发送任何关于你或你的照片的信息
- **保护鸟点和鸟巢**：成片默认去除拍摄地点和时间

## 路线图

- **更多使用方式**：Claude 免费版，以及其他 AI 应用
- **更多相机**
  - 富士、OM System、松下等品牌
  - 佳能 RAW 处理
  - 手机视频
  - JPEG 和 HEIF 连拍
- **更多电脑**：Windows 和 Intel 芯片的 Mac

## 反馈

- **用你的相机试过了？**[提交相机反馈](https://github.com/luozm/bird2clip/issues/new?template=camera.yml)：哪些正常、哪些有问题
- **遇到问题？**[提交问题反馈](https://github.com/luozm/bird2clip/issues/new?template=problem.yml)

两种反馈都可以让 Claude 代写：对它说“帮我写一份 Bird2Clip 相机反馈”。

## 开发

本节面向开发者，描述的是 main 分支上的最新代码，可能比你安装的发布版新。

[![检查](https://github.com/luozm/bird2clip/actions/workflows/check.yml/badge.svg)](https://github.com/luozm/bird2clip/actions/workflows/check.yml)

### 工作原理

Claude 按 [SKILL.md](SKILL.md) 运行各个脚本。每一步只查看一张鸟的预览图，不逐帧查看。

**照片或视频 → 检查 → 网页 → 制作 → 验证**

| 步骤 | 内容 | 脚本 |
|---|---|---|
| 检查 | 在每张照片或每个时刻中找鸟（YOLO11），算出每种镜头的取景框，列出可能的问题：翅膀被裁、漏拍的帧、相机晃动过大 | `make.py --check`、`detect.py`、`follow.py` |
| 网页 | 本机 127.0.0.1 上的小型服务，显示检查结果和全部设置。网页上的选择和对话中的要求，修改的是同一段视频 | `bench.py`、`bench.html` |
| 制作 | 在显卡上进行 RAW 处理（RawNIND 降噪，对齐相机色调）或使用机内 JPEG。稳定或跟拍。漏拍的帧和慢动作由 RIFE 生成，每一帧补帧都经过检查。深色的鸟提亮、调色、去除地点和时间 | `make.py`、`bursts.py`、`develop.py`、`lock.py`、`interp.py`、`judge.py`、`shadows.py`、`finish.py` |
| 验证 | 测量每段成片（鸟是否完整、背景是否稳定、补帧是否正常），报告写明处理内容。Claude 查看预览图后才告知完成 | `make.py` |

设计原因见 [dev/DECISIONS.md](dev/DECISIONS.md)，背后的实测数据见 [references/lessons.md](references/lessons.md)。

### 仓库结构

| 位置 | 内容 |
|---|---|
| [SKILL.md](SKILL.md)、[references/](references/) | Claude 读取的内容：步骤、与用户沟通的方式（中英文）、用户读到的用词（[terms.md](references/terms.md)） |
| [scripts/](scripts/) | Claude 运行的工具、安装脚本及固定版本的工具清单（[tools.txt](scripts/tools.txt)）、自检 |
| [vendor/ffmpeg-skill/](vendor/ffmpeg-skill/) | ffmpeg-skill，原样复制（MIT） |
| [assets/guide/](assets/guide/) | 使用指南页面及安装说明页，随每个发布版发布 |
| [dev/](dev/) | 设计边界、决定记录、路线图、实测记录，以及发布和文档工具 |
| [CLAUDE.md](CLAUDE.md) | 如何修改这个技能：从需求到提交和发布 |

### 开发与测试

在装有 [uv](https://docs.astral.sh/uv/) 的 Apple 芯片 Mac 上：

```
sh scripts/setup.sh                 # 这台 Mac 已有什么（加 --install 安装所需工具）
git config core.hooksPath dev/hooks # 每个克隆做一次：每次提交都会运行文档检查和相关自检
uv run scripts/selftest.py          # 完整自检，使用虚构的片段
python3 dev/checkdocs.py            # 文档检查
```

结果取决于画面内容的改动，要在真实片段上验证，并记入 [dev/TRIALS.md](dev/TRIALS.md)。发布流程见 [CLAUDE.md](CLAUDE.md) 的“A release”。参与贡献见 [CONTRIBUTING.md](CONTRIBUTING.md)，安全问题见 [SECURITY.md](SECURITY.md)。

## 致谢和开源许可

Bird2Clip 用到了 RIFE、Ultralytics YOLO11、RawNIND（darktable 发布）、LibRaw 和 rawpy、FFmpeg、ffmpeg-skill 和 ExifTool，鸟名来自 eBird，各自的许可见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。代码采用 AGPL-3.0 许可，因为用到的识鸟模型（YOLO11）是 AGPL-3.0。仓库中所有照片和视频 © 2026 Zhimeng Luo，保留所有权利，不在开源许可范围内。
