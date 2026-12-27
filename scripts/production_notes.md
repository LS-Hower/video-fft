# 制作约定

> 本文件是 `scripts/manual_script.md` 的配套制作对齐信息，不是分镜。剧本各节「快速掠过 / 三秒贴完 / 一带而过 / 占位符」等指示性标注就是节奏约定，照做即可；不预设时长、不预先写死逐句讲解稿、不写逐帧画面。

## 符号与术语

| 项 | 约定 |
| --- | --- |
| 单位根 | $\omega_n = \mathrm{e}^{-2\pi\mathrm{i}/n}$ |
| DFT | $X_k = \sum_{m=0}^{n-1} x_m\,\omega_n^{km}$；逆变换改用正号并除以 $n$ |
| 折半引理 | $(\omega_n^{k})^2 = \omega_{n/2}^{k}$ |
| 半圈反号 | $\omega_n^{k+n/2} = -\omega_n^{k}$ |
| 求和引理 | $\sum_{k=0}^{n-1}(\omega_n^{j})^{k} = 0 \quad (j \not\equiv 0 \bmod n)$ |
| 全称 | DFT = 离散傅里叶变换 / Discrete Fourier Transform；FFT = 快速傅里叶变换 / Fast Fourier Transform（首次出现写中英文全名） |

视频统一采用上表约定（与 `utils/fft.py`、`np.fft` 一致），画面上的 DFT/FFT 数值一律由 `utils/fft.py` 现算并与 `np.fft` 对照通过。`assets/fft_example.cpp` 采用相反约定（默认 $\mathrm{e}^{+2\pi\mathrm{i}/n}$ 作正变换），其内部自洽、结果等价。不要改这份代码；只作淡背景，不要对着两套符号做对照课。**全片（含「数学基础」章）统一用负号 `sign=-1`**，点集与逆时针编号完全相同、仅 ω^k 的编号方向相反，几何演示无损。剧本里「折半引理、消去引理等」是举例，讲解按上表式子说清性质即可，不强行贴术语名。

## 章节 ↔ 场景文件

| 章节 | 场景文件 | 场景类（成片顺序） |
| --- | --- | --- |
| 引入：FT 应用墙 | `scenes/ch00_opening.py` | `FTApplications` |
| 数学基础（复数运算 / 欧拉公式 / 单位复数根） | `scenes/ch01_complex.py` | `ProductAsRotation` `QuotientGeometry` `EulerFormula` `RootsOfUnity` |
| FFT 的动机（多项式表示 / 相乘 / DFT 与 FFT） | `scenes/ch02_motivation.py` | `PolynomialRepresentations` `PolynomialMultiplication` `DFTAndFFT` |
| 算法：递归分治 | `scenes/ch03_algorithm.py` | `SplitEvenOdd` `ButterflyCombine` `RecursionTree`（视频重点） |
| 其他内容（技术 / 人文） | `scenes/ch04_background.py` | `TechRecap` `HumanStory`（从简） |
| 收束 | `scenes/ch05_closing.py` | `Finale` |

场景类在文件中的排列顺序 = 成片顺序；类定名后回填本表。

## 渲染与拼接

档位：`-l` 480p、`-m` 720p、`--hd` 1080p、`--uhd` 4K。`custom_config.yml` 默认
1920×1080 @ 30fps，成片用 `--hd`。`videos/` 不进仓库。

日常预览用 `scripts/preview.py`（按成片顺序渲染、拼接、打开；`-q` 选画质）：

```bash
python scripts/preview.py                  # 默认 480p 全片
python scripts/preview.py -q hd
python scripts/preview.py --scene Finale
python scripts/preview.py --last-frame
```

`assets/fft_example.cpp` 不改。Pygments 把它渲成 `assets/raster_images/fft_example_highlight.png`（透明底、Consolas、Monokai），
每一场用 `install_code_wallpaper()` 铺同一张长图，只改纵坐标，不裁剪、不 FadeIn。源码更新后跑
`py scripts/render_code_wallpaper.py --force`，渲染时若图片过期也会自动重渲。

单场与整章（低清预览）：

```bash
python -m manimlib scenes/ch03_algorithm.py SplitEvenOdd -l -w   # 单场
python -m manimlib scenes/ch03_algorithm.py -a -l -w             # 整章
```

1080p 成片：按文件逐个渲染，再把上表各场景按顺序拼接。

```bash
for f in ch00_opening ch01_complex ch02_motivation ch03_algorithm ch04_background ch05_closing; do
  python -m manimlib scenes/$f.py -a --hd -w
done
ffmpeg -f concat -safe 0 -i videos/concat.txt -c copy videos/fft_full_hd.mp4
```

`concat.txt` 放在 `videos/` 内，`file` 路径写同目录下的文件名（不要带 `videos/` 前缀）；
各段必须同分辨率同帧率才能 `-c copy`。抽帧验证与拼接细节见 `docs/engineering_notes.md`。

## 素材占位符

- 目录沿用 `custom_config.yml`：`assets/raster_images/`（配图、肖像）、`assets/vector_images/`、`assets/data/`。仓库用 `.gitkeep` 占位，clone 后直接可用。
- 不放假图进仓库：占位符是虚线边框矩形 + 居中文字「素材名 / 待补」，由 `utils/mobjects.py` 的 `get_placeholder()` 生成。换成真图时占位文字会没掉，须在图旁另加姓名或领域名（时间线、应用墙都要），和找图一起做。场景里不硬写素材路径。
- 命名 `<章节>_<用途>_<序号>.png`（如 `ch00_ft_app_01.png`），肖像 `portrait_<姓>.png`。
- `assets/CREDITS.md` 记每个正式素材的来源 URL、许可与商用状态；public 仓库里许可未确认的素材一律保持占位符、不进 commit。

## 讲解文字（不配音）

- 全片**不做配音**，讲解全部由屏幕文字（`Text` / `Tex`）承载；没有旁白稿，也不做与旁白对应的字幕。
- 文字是唯一的讲解通道：核心定义与推导要停留到能读完，文字出现与画面动作尽量错开，不要同一时刻既动又读。剧本里「快速掠过 / 三秒贴完 / 一带而过」仍按原指示执行 —— 那是刻意的节奏设计（观众可自行暂停），不要把所有文字都拉长。
- 讲解文字在实现场景时按对应章节撰写，不预先写死；全中文，公式保留拉丁/希腊符号；缩写首次出现写中英文全名。
- 底部讲解统一走 `utils/mobjects.py` 的 `NarrationBoard`：`say()` 淡入并停留到能读完，`clear()` 在出结论公式前腾出位置；长句会自动缩字，不会顶出画面。`get_caption()` 只用于一次性的短标注。

## 配乐（待添加，曲目已定）

成片约 7:25 时，可接 3Blue1Brown 配乐专辑里连续三首，时长刚好相加：

1. *Euler's Clock*（4:28）—— 名称和前半内容都合适，作开篇到算法之前。
2. *Hypothesis*（1:36）
3. *Grant's Etude*（1:21）—— 开头比较响。

曲源由小组自己查找、确认许可后再进成片，仓库暂不放音频。

- 若微调后视频**变长**：不要拉歌，在第二、第三首之间留白，避开第三首起音。
- 若视频**没有变长、甚至略短**：不要在显眼处空等；在讲解已经停住的地方略加 `wait`（时间线收束、片尾标题、公式读完之后）。

## 其他

- 涉及人名、年份、复杂度数字时按 `AGENTS.md` §7 核查出处，查不到标 `[待核]`。
- 代码不再作为滚动主体；只作背景板。
