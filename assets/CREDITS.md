# 素材来源与许可

第三方图均来自 Wikimedia Commons（或本仓库自制）。应用墙、时间线已换成真图；
文件名由 `utils/media.py` 登记，场景不写路径。裁切过的条目在备注里标明。

| 文件（`assets/` 下） | 来源 | 许可 | 可商用 | 备注 |
| --- | --- | --- | --- | --- |
| `raster_images/portrait_Gauss.jpg` | [Carl Friedrich Gauss 1840 by Jensen](https://commons.wikimedia.org/wiki/File:Carl_Friedrich_Gauss_1840_by_Jensen.jpg)，Christian Albrecht Jensen，1840 | 公有领域 | 是 | 时间线·高斯 |
| `raster_images/portrait_Tukey.jpg` | [MacTutor：John Tukey](https://mathshistory.st-andrews.ac.uk/Biographies/Tukey/)，大图 [Tukey.jpeg](https://mathshistory.st-andrews.ac.uk/Biographies/Tukey/Tukey.jpeg) | MacTutor 称多数肖像公有领域，站点[不持有图像版权](https://mathshistory.st-andrews.ac.uk/Miscellaneous/copyright/) | 作业使用 | 时间线·Cooley–Tukey 节点用 Tukey 肖像 |
| `raster_images/fftw_logo.png` | [Fftw-logo-med.gif](https://commons.wikimedia.org/wiki/File:Fftw-logo-med.gif)，转成 PNG | PD-textlogo | 是 | 时间线·FFTW 字标，无作者肖像 |
| `raster_images/ch00_audio.jpg` | [Sine wave 10 kHz displayed on analog oscilloscope.jpg](https://commons.wikimedia.org/wiki/File:Sine_wave_10_kHz_displayed_on_analog_oscilloscope.jpg)，Pittigrilli | CC BY-SA 4.0 | 是（须署名、相同方式共享） | 应用墙·音频 |
| `raster_images/ch00_imaging.png` | [Fourier filtering.png](https://commons.wikimedia.org/wiki/File:Fourier_filtering.png)，Devcore | CC0 | 是 | 应用墙·图像；裁切右上角滤波后雕像 |
| `raster_images/ch00_ofdm.jpg` | [Mobile phone mast.jpg](https://commons.wikimedia.org/wiki/File:Mobile_phone_mast.jpg)，Diacius | CC BY-SA 4.0 | 是（须署名、相同方式共享） | 应用墙·无线通信 |
| `raster_images/ch00_mri.jpg` | [MRI_head_side.jpg](https://commons.wikimedia.org/wiki/File:MRI_head_side.jpg) | CC BY-SA 3.0 | 是（须署名、相同方式共享） | 应用墙·核磁共振 |
| `raster_images/ch00_radar.jpg` | [PPI-scope.jpg](https://commons.wikimedia.org/wiki/File:PPI-scope.jpg)，Averse（德语维基） | CC BY-SA 3.0 | 是（须署名、相同方式共享） | 应用墙·雷达 PPI |
| `raster_images/ch00_speech.png` | [Waveform spectrogram and transcription of wikipedia in praat.png](https://commons.wikimedia.org/wiki/File:Waveform_spectrogram_and_transcription_of_wikipedia_in_praat.png)，Wugapodes；软件 Praat | LGPL | 是（须遵守 LGPL 署名） | 应用墙·语音；裁切语谱图条带 |
| `raster_images/ch00_spectrum.png` | [Spectrogram-fm-radio.png](https://commons.wikimedia.org/wiki/File:Spectrogram-fm-radio.png) | CC BY-SA 3.0 | 是（须署名、相同方式共享） | 应用墙·频谱；裁掉软件边框 |
| `raster_images/ch00_music.jpg` | [Yamaha M7CL … left half angled.jpg](https://commons.wikimedia.org/wiki/File:Yamaha_M7CL_digital_live-sound_mixing_console_-_left_half_angled.jpg)，beeki / Pixabay | CC0 | 是 | 应用墙·音乐制作 |
| `raster_images/ch00_seismic.png` | [Seismogram.gif](https://commons.wikimedia.org/wiki/File:Seismogram.gif) 首帧 | Copyrighted free use | 作者声明可自由使用；保留版权 | 应用墙·地震 |
| `raster_images/ch00_astronomy.jpg` | [Very Large Array -- New Mexico, U.S.A. -- 2009-08.jpg](https://commons.wikimedia.org/wiki/File:Very_Large_Array_--_New_Mexico,_U.S.A._--_2009-08.jpg)，CGP Grey | CC BY 2.0 | 是（须署名） | 应用墙·射电天文 |
| `raster_images/ch00_bigint.png` | 本仓库用 Pillow + Consolas 绘制 | 本仓库 | 是 | 应用墙·大整数；不是第三方截图 |
| `raster_images/ch00_gnss.jpg` | [Navstar-2F.jpg](https://commons.wikimedia.org/wiki/File:Navstar-2F.jpg)，USAF | 公有领域（美国联邦政府作品） | 是 | 应用墙·卫星导航 |
| `cover_16x9.png` | 本仓库 `scenes/cover.py` 渲出 | 本仓库 | 是 | B 站封面；背景切自 RecursionTree 代码墙 |

规则：

- 许可未确认的素材不进仓库。Cooley 无自由肖像，时间线用 Tukey 照片并标明两人。
- JPEG 编码走 DCT，应用墙不把 JPEG 标成 FFT。
- 替换或增补时改 `utils/media.py` 与本表，不要在场景里写死路径。

## 参考代码

- `3b1b/manim`、`3b1b/videos`：CC BY-NC-SA 4.0，只借鉴思路，代码为本仓库重写。
- `assets/fft_example.cpp`：本仓库自备示例，无第三方来源。
- `assets/raster_images/fft_example_highlight.png`：由 `scripts/render_code_wallpaper.py`
  从上述 C++ 生成（Pygments Monokai + Consolas），不是第三方截图。
