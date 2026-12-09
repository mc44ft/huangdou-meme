# 抽象表情博物馆 · huangdou-meme

给 macOS 上的 Google Antigravity 加一个表情图库，让 Gemini 能在聊天里搜图和回图。内置 14 个分类、895 张 PNG / GIF，支持按名称、分类和情绪关键词搜索。Gemini 查的是文字标签，显示时由 Antigravity 读取本地图片。

## 安装

需要 macOS、支持 MCP Apps 的 [Google Antigravity](https://antigravity.google/docs/mcp-apps/) 桌面版，以及终端里可用的 Python 3。

1. 从 [GitHub Releases](https://github.com/mc44ft/huangdou-meme/releases/latest) 下载并解压 `huangdou-meme-macos.zip`。
2. 在解压后的目录打开终端，运行 `sh install.sh`。
3. 重启 Antigravity，在「Plugins → Installed」里启用「抽象表情博物馆」。

脚本把插件装到 `~/.gemini/config/plugins/huangdou-meme`。如果已有同名插件，安装会停止。要换成新版，先运行 `sh uninstall.sh`，旧版会移到废纸篓，可以找回。

## 使用

- 在聊天里说「打开黄豆表情图库」，或在会话侧栏打开「😏 黄豆表情图库」。点一张图可以复制 `:表情名:`。
- 想让 Gemini 回图，可以直接说「发一张适合摸鱼的表情」。日常对话中，启用的插件也会按场景主动配图。
- 卸载时，在解压目录运行 `sh uninstall.sh`，然后重启 Antigravity。

## 致谢和许可

- 内置表情图和缩略图取自 [zhaoolee/ChineseBQB](https://github.com/zhaoolee/ChineseBQB)。图像权利归各自权利人，使用素材前请核对对应授权。
- 插件的交互参考了 [Aster-Sirius-gemigemi/agy-meme](https://github.com/Aster-Sirius-gemigemi/agy-meme)。
- [MIT License](LICENSE) 适用于本项目的插件代码和文档。表情图、缩略图和图标的权利另计。
