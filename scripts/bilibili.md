# 哔哩哔哩投稿文案

投稿用 1080p 成片：`videos/preview_1080p.mp4`（本地渲染，不进 git）。
封面：`assets/cover_16x9.png`。

## 标题

分治之极致——快速傅里叶变换 | 北邮算法课可选作业

## 简介

这是北京邮电大学课程《算法设计与分析》课程的可选小组作业，教师鼓励使用 AI Agent 协助制作视频，本视频也是这样制作的。不过，作为背景板的现代 C++ FFT 代码由本人亲自手写~

小组成员：

- [@__LS_HOWER__](https://space.bilibili.com/1989291716)﻿
- [﻿@_齐木楠雄](https://space.bilibili.com/454052869)﻿

作业名为“东半球最强傅里叶分析师”，刚好和 FFTW（Fastest Fourier Transform in the West）对应。

GitHub 仓库：https://github.com/LS-Hower/video-fft

制作：manimgl 场景代码，无旁白。应用墙与肖像主要来自 Wikimedia Commons 与 MacTutor，详细出处见仓库中的 assets/CREDITS.md。画面风格借鉴 3Blue1Brown，实现为重写。

配乐时间轴：

- 00:00 Euler's Clock
- 04:28 Hypothesis
- 06:05 Grant's Etude

它们都取自专辑 The Music of 3blue1brown（注意该专辑有多个卷），是 3B1B 视频也可能使用的配乐。

章节：

- 00:00 傅里叶变换用在哪些地方
- 00:21 复数乘法是旋转、欧拉公式、单位根
- 03:14 多项式的系数与点值，为什么要 DFT
- 04:57 偶奇分组、蝶形、递归树
- 06:18 逆变换、NTT 与大整数；高斯 / Cooley–Tukey / FFTW
- 07:18 收束
