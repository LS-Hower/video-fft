"""收束：标题叠在淡代码墙上。不再滚动讲解源码。

`assets/fft_example.cpp` 不改，只作背景。
"""

from manimlib import *

from utils.theme import *
from utils.mobjects import *


class Finale(InteractiveScene):
    """代码墙退到背景，标题落在 FFT。"""

    def construct(self):
        wall = get_code_wallpaper(opacity=0.16)
        self.add(wall)
        self.play(wall.animate.shift(UP * 0.55), run_time=2.2, rate_func=linear)

        title = Text("快速傅里叶变换", font=CH_FONT, font_size=HEADING, color=ACCENT)
        subtitle = Text("Fast Fourier Transform", font=EN_FONT, font_size=LABEL, color=WHITE)
        cost = Tex(R"\Theta(n\log n)", font_size=KEY_FORMULA, color=FAST_COLOR)
        ending = VGroup(title, subtitle, cost).arrange(DOWN, buff=0.28).move_to(ORIGIN)
        backing = RoundedRectangle(
            width=ending.get_width() + 1.4,
            height=ending.get_height() + 0.9,
            corner_radius=0.22,
            fill_color=BLACK,
            fill_opacity=0.80,
            stroke_color=ACCENT,
            stroke_width=1.2,
            stroke_opacity=0.35,
        ).move_to(ending)

        self.play(FadeIn(backing), FadeIn(ending, UP), run_time=1.2)
        note = NarrationBoard(self)
        note.say("同一对半长结果喂出两个输出，总代价才从平方落到 n log n。", hold=3.6)
        self.wait(1.2)
