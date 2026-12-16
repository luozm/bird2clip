# Security

[中文在下面](#中文)

## Reporting a problem

Please report a security problem privately: on this repository's **Security** tab, choose **Report a vulnerability**. Don't open a public issue for it. Say what you found, how to make it happen, and what it lets someone do. Leave out anything from your own photos (file names, places, paths).

## What counts

Bird2Clip runs on the user's Mac, so these matter most:

- **The page:** anyone or anything but the user's own page and Claude changing a clip, or reaching a file through it.
- **The downloads:** a tool put in place without its checksum matching.
- **The user's files:** a write outside Bird2Clip's own folders, a source photo or video changed, or a photo's location reaching a clip the user didn't ask to keep it in.

## Versions

Fixes go into the next release. Only the latest release is supported.

## 中文

发现安全问题时，请私下报告：在本仓库的 **Security** 页面选择 **Report a vulnerability**，不要发在公开的 issue 中。请写明发现了什么、如何复现、可能造成什么后果，不要附上自己照片的文件名、拍摄地点或路径。

重点关注三类问题：

- **网页**：除了用户自己的网页和 Claude，还有其他人或程序能修改片段，或借此读取文件。
- **下载**：下载的工具未通过校验就被使用。
- **用户的文件**：在 Bird2Clip 自己的文件夹之外写入文件、改动了原始照片或视频，或在用户未要求时把拍摄地点带进成片。

修复会进入下一个发布版。只支持最新发布版。
