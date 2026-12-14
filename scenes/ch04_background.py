"""其他内容：技术补遗与人文脉络。

剧本明确这部分「较为简略」：
- 技术部分：三个公式速览留给观众暂停看，另外三个话题
  用极简练的几句话一带而过。
- 人文部分：FFT 从高斯到现代的重新发明之路、FFTW、近年新进展。

所以这里刻意不做深挖，靠停留时间和信息密度控制节奏。
"""

from manimlib import *

from utils.theme import *
from utils.mobjects import *


# ================================================================ 4.1

def term_row(cn, tex, color, font_size=BODY):
    """一行「中文名 + 公式」。"""
    return VGroup(
        Text(cn, font=CH_FONT, font_size=font_size, color=color),
        Tex(tex, font_size=font_size, color=WHITE),
    ).arrange(RIGHT, buff=0.45)


class TechRecap(InteractiveScene):
    """4.1 技术补遗：推导快速贴屏，话题一句话带过。"""

    def construct(self):
        note = NarrationBoard(self)

        # ---------------- 三个推导，快速贴屏
        derivations = VGroup(
            term_row("逆 DFT", R"x_m = \frac{1}{n}\sum_{k=0}^{n-1} X_k\,\omega_n^{-km}", ACCENT),
            term_row("递归式", R"T(n) = 2T\left(\tfrac{n}{2}\right) + \Theta(n)\ \Rightarrow\ \Theta(n\log n)", FAST_COLOR),
            term_row("蝶形总数（层数 × 每层个数）", R"\log_2 n\ \times\ \frac{n}{2}", ROOT_COLOR),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.55)
        derivations.move_to(UP * 0.3)

        for row in derivations:
            self.play(FadeIn(row, RIGHT), run_time=0.6)
            self.wait(2.4)
        self.play(FadeOut(derivations, DOWN), run_time=0.5)

        # ---------------- 三个话题，各一句话
        topics = VGroup(
            Text("DFT 在有限长序列的频谱上等间隔取样", font=CH_FONT, font_size=SMALL_LABEL, color=MUTED),
            Text("快速数论变换（NTT）用模运算中的单位根，避开浮点误差", font=CH_FONT,
                 font_size=SMALL_LABEL, color=ACCENT),
            term_row("大整数乘法", R"\Theta(n\log n\log\log n)\ \to\ \Theta(n\log n)", SUM_COLOR, SMALL_LABEL),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.6)
        topics.move_to(UP * 0.2)

        self.play(LaggedStart(*[FadeIn(t, RIGHT) for t in topics], lag_ratio=0.3, run_time=1.2))
        self.wait(3.5)
        note.say("大整数乘法数的是位运算。FFT 里的一次乘法可能要处理很多位。", hold=3.6)


# ================================================================ 4.2

EVENTS = [
    ("1805", "高斯", "写下早期做法，未发表"),
    ("1965", "Cooley–Tukey", "重新提出并发表"),
    ("1997", "FFTW", "按机器选计算方案"),
    ("今天", "仍在演进", "学习方法开始参与"),
]


class HumanStory(InteractiveScene):
    """4.2 人文脉络：一条时间线，四个节点。"""

    def construct(self):
        line = Line(LEFT * 5.6, RIGHT * 5.6, stroke_color=MUTED, stroke_width=2)
        line.move_to(UP * 0.2)
        self.play(ShowCreation(line), run_time=1.0)

        xs = [-4.4, -1.5, 1.4, 4.4]
        colors = [MUTED, ACCENT, FAST_COLOR, ROOT_COLOR]

        for (year, who, what), x, color in zip(EVENTS, xs, colors):
            dot = Dot(RIGHT * x + UP * 0.2, radius=0.08, fill_color=color, stroke_width=0)

            # 人物肖像用占位符，素材到位后整块换成 ImageMobject
            portrait = get_placeholder(
                f"portrait_{who}", width=1.15, height=1.45, color=color,
                label=who, font_size=TINY,
            ).move_to(RIGHT * x + UP * 1.6)

            year_tex = Text(year, font=CH_FONT, font_size=LABEL, color=color).next_to(dot, DOWN, buff=0.3)
            what_text = Text(what, font=CH_FONT, font_size=SMALL_LABEL, color=GREY_B)
            what_text.next_to(year_tex, DOWN, buff=0.3)
            if what_text.get_width() > 2.7:
                what_text.scale(2.7 / what_text.get_width())

            self.play(
                FadeIn(portrait, UP), FadeIn(dot, scale=0.5),
                FadeIn(year_tex), FadeIn(what_text, UP), run_time=0.65,
            )
            self.wait(1.1)

        self.wait(1.6)
