# video-fft

对快速傅里叶变换算法的讲解视频。用 3b1b 版 Manim（manimgl）写场景代码并渲染成片。
北京邮电大学《算法设计与分析》可选小组作业；已投稿哔哩哔哩和抖音。

- 仓库：[LS-Hower/video-fft](https://github.com/LS-Hower/video-fft)
- 哔哩哔哩视频：[分治之极致——快速傅里叶变换 | 北邮算法课可选作业](https://www.bilibili.com/video/BV1mC2JzqEYW/)
- 抖音视频：[分治之极致——快速傅里叶变换 | 北邮算法课可选作业](https://www.douyin.com/video/7724766187518725416)（使用和 B 站版几乎相同的简介和章节分割）

**仅支持 Windows**（协作双方均使用 Windows）：字体常量、venv 激活脚本、路径分隔符、ffmpeg 与 LaTeX 安装方式都按 Windows 约定，不做跨平台适配。

## 上手

需要 Python 3.13、ffmpeg、git（依赖从 GitHub 拉取）、一套 LaTeX 发行版（本机用 TeX Live 2026，备选 MiKTeX）。

```bash
python -m venv .venv
source .venv/Scripts/activate      # cmd/PowerShell：.venv\Scripts\activate
pip install -r requirements.txt
python -m manimlib --version      # ManimGL v1.7.2

# 预览会自动改用 .venv 里的 Python，用系统的 py 直接跑即可
py scripts/preview.py
py scripts/preview.py -q hd
py scripts/preview.py --scene Finale
```

依赖全部从网络安装：manimgl 由 `requirements.txt` 从 GitHub 下载固定 commit `fafa083` 的源码安装（出处见 `materials.md`）。**不需要**本机存在 `reference/` 目录。

## 项目约定

- 开发约定（命令、代码规范、事实核查、许可）：[`AGENTS.md`](AGENTS.md)
- 内容唯一事实源：[`scripts/manual_script.md`](scripts/manual_script.md)
- 制作约定（符号、章节↔场景映射、素材占位符）：[`scripts/production_notes.md`](scripts/production_notes.md)
- 协作状态：[`STATUS.md`](STATUS.md)
- B 站标题与简介：[`scripts/bilibili.md`](scripts/bilibili.md)
- 实现期踩坑与验证方法：[`docs/engineering_notes.md`](docs/engineering_notes.md)
- 参考资料出处、固定 commit 与许可：[`materials.md`](materials.md)

六章共 14 个场景。投稿成片为 1080p30（约 7:26），封面是 `assets/cover_16x9.png`。
渲染产物落在 `videos/`，不进 commit；配乐 mp3 在 `assets/audio/`，同样不进 commit。
