# Security

[中文在下面](#中文)

## Reporting a problem

Please report a security problem privately: on this repository's **Security** tab, choose **Report a
vulnerability**. Don't open a public issue for it.

Say what you found, how to make it happen, and what it lets someone do. Leave out anything from your own
photos (file names, places, paths).

## What counts

Bird2Clip runs on the user's Mac with their permission, so these matter most:

- **The page's server:** it answers only on 127.0.0.1, only to the page opened from Claude's link (a cookie
  made from a token) or to a command holding that token, and takes choices, never a path or a command. Any way
  round that is a security problem.
- **The downloads:** setup fetches pinned tools and checks each against its SHA-256 before putting it in place.
- **The user's files:** source folders are only read; Bird2Clip writes only to its own folder, the session's
  working folder and the clips' folder. A write anywhere else, a source changed, or a photo's location reaching
  a clip the user didn't ask to keep it in, is a problem to report.

## Versions

Fixes go into the next release; only the latest release is supported. Claude offers each update at the start
of a conversation.

## 中文

发现安全问题时，请私下报告：在本仓库的 **Security** 页面选择 **Report a vulnerability**，不要发在公开的 issue 里。
请写明发现了什么、如何复现、可能造成什么后果，不要附上自己照片的文件名、地点或路径。
重点关注：本机网页服务能否被绕过（它只在 127.0.0.1 上、只接受 Claude 打开的网页或持有令牌的命令）；下载的工具
是否经过校验；是否写入了不该写的位置、改动了原始照片，或在用户未要求时把拍摄地点带进成片。
修复会进入下一个发布版；只支持最新发布版。
