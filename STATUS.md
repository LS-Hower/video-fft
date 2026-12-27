# 协作状态

> 长期约定见 `AGENTS.md`，内容事实源见 `scripts/manual_script.md`，
> 制作约定见 `scripts/production_notes.md`。本文件只记**当前快照**。

## 当前进度（2026-12-28）

成片已定稿并投稿哔哩哔哩。仓库：[LS-Hower/video-fft](https://github.com/LS-Hower/video-fft)。
B 站标题与简介备份在 `scripts/bilibili.md`。

- 六章 **14 个场景**，顺序见 `scripts/production_notes.md`。
- 全片不配音，讲解走 `NarrationBoard`。投稿成片 **1080p30**，约 **7:26**。
- 配乐在 `assets/audio/`（本地，不进 git）；`preview.py` 拼完整片后自动 mux。
- 封面 `assets/cover_16x9.png`，由 `scenes/cover.py` 渲出（不进成片顺序）；构图按 4:3 居中裁切往中间收。
- 配图登记在 `assets/CREDITS.md` / `utils/media.py`。Cooley–Tukey 节点用 Tukey 肖像，并标明两人。

成片章节起点（投稿版）：

| 起点 | 章节 |
| --- | --- |
| 0:00 | 引入：FT 应用墙 |
| 0:21 | 数学基础 |
| 3:15 | FFT 的动机 |
| 4:58 | 算法：递归分治 |
| 6:19 | 技术补遗 / 人文时间线 |
| 7:18 | 收束 |

日常命令：`py scripts/preview.py`（480p）、`-q hd`（1080p）、封面见 `production_notes.md`。

## 不再跟的事项

这些曾经待办，投稿后不再改，除非发现事实错误：

- 不为贴合配乐砍讲解；1080p 够用，不再出 4K。
- Cooley 本人无自由肖像，保持「图为 Tukey」，不补网图。
- 不做 CI / 720p / 把成片推进 git。
