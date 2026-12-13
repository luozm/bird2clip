# Contributing to Bird2Clip

[中文在下面](#中文)

Thank you for helping. The most useful help needs no code:

- **A camera report:** tried Bird2Clip with your camera? [Send one](https://github.com/luozm/bird2clip/issues/new?template=camera.yml):
  what worked and what didn't. Claude drafts one when you ask.
- **A problem:** [tell us](https://github.com/luozm/bird2clip/issues/new?template=problem.yml) what you asked,
  what happened, and the report's lines. No file names, places or paths from your photos.
- **A security problem:** never in a public issue; see [SECURITY.md](SECURITY.md).

## Changing the code

Read [CLAUDE.md](CLAUDE.md) first: it is how every change here is made, by people and by Claude. In short:

- Say what the photographer gets. A change to what Bird2Clip will and won't do ([dev/PRODUCT.md](dev/PRODUCT.md))
  is decided first and recorded in [dev/DECISIONS.md](dev/DECISIONS.md).
- Prove it by what it depends on: code logic with a test in `scripts/selftest.py`; what is in the picture on
  real clips, logged in [dev/TRIALS.md](dev/TRIALS.md).
- Each thing is written once. What users read changes with the code, in both languages, in the words of
  [references/terms.md](references/terms.md); a change users notice gets an entry in [CHANGELOG.md](CHANGELOG.md).
- Before a pull request: `uv run scripts/selftest.py` and `python3 dev/checkdocs.py` pass (setting up:
  [README.md](README.md#develop)). `vendor/` stays unchanged.

Contributions are under the repository's licence, AGPL-3.0. The photos and videos here are not.

## 中文

感谢参与。最有用的帮助不需要写代码：

- **相机反馈**：用你的相机试过 Bird2Clip？[提交一份](https://github.com/luozm/bird2clip/issues/new?template=camera.yml)：
  哪些正常、哪些有问题。Claude 可以帮你起草。
- **问题报告**：[告诉我们](https://github.com/luozm/bird2clip/issues/new?template=problem.yml)你的要求、发生了什么，
  以及报告中的相关行。不要附上照片的文件名、地点或路径。
- **安全问题**：不要发在公开的 issue 里，见 [SECURITY.md](SECURITY.md)。

修改代码前请先读 [CLAUDE.md](CLAUDE.md)（英文）：这里的每一处修改，不论由人还是由 Claude 完成，都按它进行。
贡献的代码采用本仓库的 AGPL-3.0 许可；仓库里的照片和视频不在此列。
