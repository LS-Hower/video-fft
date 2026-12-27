"""其他内容：技术补遗与人文脉络。

剧本这部分仍较简略，但每条要能读完、知道它和主线的关系。
"""

from manimlib import *

from utils.theme import *
from utils.mobjects import *


def term_row(cn, tex, color, font_size=BODY):
    """一行「中文名 + 公式」。"""
    return VGroup(
        Text(cn, font=CH_FONT, font_size=font_size, color=color),
        Tex(tex, font_size=font_size, color=WHITE),
    ).arrange(RIGHT, buff=0.45)


class TechRecap(InteractiveScene):
    """4.1 技术补遗：公式留下阅读时间，话题用完整句子带过。"""

    def construct(self):
        note = NarrationBoard(self)
        install_code_wallpaper(self)

        derivations = VGroup(
            term_row("逆 DFT", R"x_m = \frac{1}{n}\sum_{k=0}^{n-1} X_k\,\omega_n^{-km}", ACCENT),
            term_row("递归式", R"T(n) = 2T\left(\tfrac{n}{2}\right) + \Theta(n)\ \Rightarrow\ \Theta(n\log n)", FAST_COLOR),
            term_row("蝶形总数（层数 × 每层个数）", R"\log_2 n\ \times\ \frac{n}{2}", ROOT_COLOR),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.55)
        derivations.move_to(UP * 0.55)

        notes = [
            "正变换把系数变成点值。逆变换把旋转方向反过来，再除以 n，就能拿回系数。",
            "两个半规模子问题，每层合并是线性，所以总代价是 n log n。",
            "每一层大约做 n 的一半次旋转乘法，一共 log n 层。",
        ]
        for row, line in zip(derivations, notes):
            note.say(line, hold=3.2)
            self.play(FadeIn(row, RIGHT), run_time=0.7)
            self.wait(2.2)
        note.clear()
        self.play(FadeOut(derivations, DOWN), run_time=0.5)

        topics = VGroup(
            Text("DFT 是连续傅里叶变换在频率上的等间隔取样", font=CH_FONT,
                 font_size=SMALL_LABEL, color=MUTED),
            Text("快速数论变换（NTT）把单位根换成模意义下的原根", font=CH_FONT,
                 font_size=SMALL_LABEL, color=ACCENT),
            term_row("大整数乘法", R"\Theta(n\log n\log\log n)\ \to\ \Theta(n\log n)", SUM_COLOR, SMALL_LABEL),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.55)
        topics.move_to(UP * 0.35)

        self.play(LaggedStart(*[FadeIn(t, RIGHT) for t in topics], lag_ratio=0.35, run_time=1.6))
        note.say("DFT 可以看成连续傅里叶变换在等间隔频率上取样。", hold=3.2)
        note.say("快速数论变换把单位根换成模意义下的原根，全程整数，没有浮点误差。", hold=3.6)
        note.say("大整数乘法数的是位运算。FFT 里的一次复数乘法，可能对应很多位。", hold=3.6)
        self.wait(1.2)


EVENTS = [
    ("1805", "高斯", "写下早期做法，未发表"),
    ("1965", "Cooley–Tukey", "重新提出并发表"),
    ("1997", "FFTW", "按机器选计算方案"),
]


class HumanStory(InteractiveScene):
    """4.2 人文脉络：高斯、Cooley–Tukey、FFTW。预印本不讲。"""

    def construct(self):
        note = NarrationBoard(self)
        install_code_wallpaper(self)
        line = Line(LEFT * 5.6, RIGHT * 5.6, stroke_color=MUTED, stroke_width=2)
        line.move_to(UP * 0.45)
        self.play(ShowCreation(line), run_time=1.0)

        xs = [-4.5, 0.0, 4.5]
        colors = [MUTED, ACCENT, FAST_COLOR]
        comments = [
            "分治的想法比电子计算机早一个半世纪，只是当时没有发表。",
            "1965 年写出来并发表，才成为后来的标准算法。",
            "1997 年的 FFTW，会针对眼前这台机器自动挑选计算方案。",
        ]

        for (year, who, what), x, color, comment in zip(EVENTS, xs, colors, comments):
            dot = Dot(RIGHT * x + UP * 0.45, radius=0.08, fill_color=color, stroke_width=0)
            box_w, box_h = (1.20, 1.50)
            slot_y = 1.98
            if who == "Cooley–Tukey":
                box_h = 1.28
                slot_y = 2.16
            if who == "FFTW":
                box_w, box_h = (1.70, 1.05)
            portrait = get_story_portrait(
                who, width=box_w, height=box_h, color=color,
            ).move_to(RIGHT * x + UP * slot_y)
            if who == "Cooley–Tukey":
                who_text = VGroup(
                    Text("Cooley–Tukey", font=EN_FONT, font_size=SMALL_LABEL, color=color),
                    Text("两人；图为 Tukey", font=CH_FONT, font_size=TINY, color=GREY_B),
                ).arrange(DOWN, buff=0.05)
            else:
                who_text = Text(who, font=CH_FONT, font_size=SMALL_LABEL, color=color)
            if who_text.get_width() > 2.6:
                who_text.scale(2.6 / who_text.get_width())
            who_text.next_to(portrait, DOWN, buff=0.10)

            year_tex = Text(year, font=CH_FONT, font_size=LABEL, color=color).next_to(dot, DOWN, buff=0.28)
            what_text = Text(what, font=CH_FONT, font_size=SMALL_LABEL, color=GREY_B)
            what_text.next_to(year_tex, DOWN, buff=0.24)
            if what_text.get_width() > 2.7:
                what_text.scale(2.7 / what_text.get_width())

            self.play(
                FadeIn(portrait, UP), FadeIn(who_text, UP),
                FadeIn(dot, scale=0.5),
                FadeIn(year_tex), FadeIn(what_text, UP), run_time=0.7,
            )
            note.say(comment, hold=3.4)
            if year == "1997":
                note.say(
                    "同一套变换，在不同处理器上走不同的分解，所以叫 Fastest Fourier Transform in the West。",
                    hold=3.8,
                )
                note.say("作业名叫东半球最强傅里叶分析师，和这个名字相对应。", hold=3.2)

        self.wait(1.6)
