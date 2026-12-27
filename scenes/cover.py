"""B 站封面，不进成片顺序。"""

from manimlib import *

from utils.theme import *
from utils.mobjects import *


class BilibiliCover(InteractiveScene):
    """16:9 静帧：淡代码墙 + 标题 + 单位根。"""

    def construct(self):
        # 与 RecursionTree 开场同一段：递归 fft_r，不是文件头的 include
        install_code_wallpaper(self, start=CODE_WALL_START["RecursionTree"], opacity=0.14)

        plane = get_plane(
            x_range=(-2, 2, 1),
            y_range=(-2, 2, 1),
            unit=1.15,
        )
        plane.move_to(RIGHT * 4.15 + DOWN * 0.12)
        circle = get_unit_circle(plane, color=ROOT_COLOR, stroke_width=3.2)
        dots = get_root_dots(plane, 8, color=ACCENT, radius=0.11)
        spokes = VGroup(*[
            Line(
                plane.n2p(0), plane.n2p(z),
                stroke_color=ROOT_COLOR,
                stroke_width=1.4,
                stroke_opacity=0.55,
            )
            for z in get_nth_roots(8)
        ])
        omega = Tex(R"\omega_n", font_size=LABEL, color=ACCENT)
        omega.next_to(plane.n2p(get_nth_roots(8)[1]), UR, buff=0.12)

        title = Text("快速傅里叶变换", font=CH_FONT, font_size=72, color=ACCENT)
        en = Text("Fast Fourier Transform", font=EN_FONT, font_size=32, color=WHITE)
        cost_old = Tex(R"\Theta(n^2)", font_size=42, color=COST_COLOR)
        arrow = Tex(R"\longrightarrow", font_size=42, color=MUTED)
        cost_new = Tex(R"\Theta(n\log n)", font_size=48, color=FAST_COLOR)
        costs = VGroup(cost_old, arrow, cost_new).arrange(RIGHT, buff=0.28)
        copy = VGroup(title, en, costs).arrange(DOWN, aligned_edge=LEFT, buff=0.32)
        copy.move_to(LEFT * 2.55 + UP * 0.15)

        backing = RoundedRectangle(
            width=copy.get_width() + 1.15,
            height=copy.get_height() + 0.95,
            corner_radius=0.22,
            fill_color=BLACK,
            fill_opacity=0.78,
            stroke_color=ACCENT,
            stroke_width=1.4,
            stroke_opacity=0.40,
        ).move_to(copy)

        self.add(plane, circle, spokes, dots, omega, backing, copy)
        self.wait(0.1)
