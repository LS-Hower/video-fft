"""可复用构件工厂。

规格见 AGENTS.md §4：复用构件写成模块级 `get_*` 工厂函数，几何坐标一律由
ComplexPlane 换算，业务代码里不出现手算坐标。

借鉴过 3b1b 代码（CC BY-NC-SA 4.0）的地方已在 docstring 注明出处，实现为本仓库重写。
"""

from manimlib import *
import numpy as np

from utils.theme import *
from utils.fft import roots_of_unity
from utils.media import STORY_MEDIA


# ------------------------------------------------------------------ 复平面

def get_plane(
    x_range=(-9, 9, 2),
    y_range=(-6, 6, 2),
    unit: float = 0.55,
    **kwargs,
) -> ComplexPlane:
    """一张复平面。`unit` = 一个数学单位对应多少屏幕单位（即单位圆半径）。"""
    x_min, x_max, _ = x_range
    y_min, y_max, _ = y_range
    style = dict(
        background_line_style=dict(stroke_color=BLUE_E, stroke_width=1, stroke_opacity=0.35),
        faded_line_style=dict(stroke_color=BLUE_E, stroke_width=1, stroke_opacity=0.12),
        axis_config=dict(stroke_color=GREY_B, stroke_width=2, include_ticks=False),
    )
    style.update(kwargs)
    return ComplexPlane(
        x_range,
        y_range,
        width=(x_max - x_min) * unit,
        height=(y_max - y_min) * unit,
        **style,
    )


def plane_unit(plane: ComplexPlane) -> float:
    """平面上 1 个单位对应的屏幕长度。"""
    return float(np.linalg.norm(plane.n2p(1) - plane.n2p(0)))


def get_axes(
    x_range=(0, 4, 1),
    y_range=(0, 10, 1),
    width: float = 7.0,
    height: float = 3.4,
    **kwargs,
) -> Axes:
    """多项式图用的直角坐标系。复平面请用 `get_plane()`，两者不要混。"""
    style = dict(
        axis_config=dict(stroke_color=GREY_B, stroke_width=2),
    )
    style.update(kwargs)
    return Axes(x_range, y_range, width=width, height=height, **style)


def get_unit_circle(plane, color=MUTED, stroke_width=2, opacity=0.9):
    return Circle(
        radius=plane_unit(plane),
        arc_center=plane.n2p(0),
        stroke_color=color,
        stroke_width=stroke_width,
        stroke_opacity=opacity,
    )


def get_complex_dot(plane, z, color=WHITE, radius=0.09):
    return Dot(plane.n2p(z), radius=radius, fill_color=color)


def get_complex_arrow(plane, z, color=WHITE, stroke_width=4, buff=0.0):
    return Arrow(
        plane.n2p(0),
        plane.n2p(z),
        buff=buff,
        color=color,
        stroke_width=stroke_width,
    )


def get_complex_label(plane, z, tex, direction=UR, color=WHITE, font_size=SMALL_LABEL, buff=0.12):
    label = Tex(tex, font_size=font_size, color=color)
    label.next_to(plane.n2p(z), direction, buff=buff)
    return label


def get_angle_arc(plane, z, radius=0.6, color=ACCENT, stroke_width=3):
    """从正实轴扫到 z 的辐角圆弧。

    manimgl 1.7 没有 Angle / RightAngle，用 Arc 手搭；半径单位是屏幕单位。
    """
    return Arc(
        start_angle=0.0,
        angle=float(np.angle(z)),
        radius=radius,
        arc_center=plane.n2p(0),
        stroke_color=color,
        stroke_width=stroke_width,
    )


# ------------------------------------------------------------------ 单位根

def get_nth_roots(n: int, sign: float = -1.0) -> np.ndarray:
    """n 个单位根 ω_n^k。数值一律取自 utils.fft，默认与 DFT / np.fft 同为负号。"""
    return roots_of_unity(n, sign=sign)


def get_root_dots(plane, n: int, sign: float = -1.0, color=ROOT_COLOR, radius=0.09):
    return VGroup(*[
        get_complex_dot(plane, z, color=color, radius=radius)
        for z in get_nth_roots(n, sign)
    ])


def get_root_labels(plane, n: int, sign: float = -1.0, color=ROOT_COLOR, font_size=SMALL_LABEL):
    """ω^0 … ω^{n-1} 的标签，一律朝远离原点的方向摆。"""
    labels = VGroup()
    for k, z in enumerate(get_nth_roots(n, sign)):
        direction = normalize(plane.n2p(z) - plane.n2p(0))
        labels.add(get_complex_label(
            plane, 1.35 * z, Rf"\omega^{{{k}}}",
            direction=direction, color=color, font_size=font_size,
        ))
    return labels


# ------------------------------------------------------------------ 素材占位 / 配图

def get_cover_image(filename: str, width: float, height: float):
    """按卡片比例从中心裁切，铺满 width × height。"""
    img = ImageMobject(filename, height=height)
    pw, ph = img.get_source_size()
    src_aspect = pw / float(ph)
    box_aspect = width / height
    if src_aspect > box_aspect:
        frac = box_aspect / src_aspect
        x0 = (1.0 - frac) / 2.0
        coords = [(x0, 0.0), (x0, 1.0), (x0 + frac, 0.0), (x0 + frac, 1.0)]
    else:
        frac = src_aspect / box_aspect
        y0 = (1.0 - frac) / 2.0
        coords = [(0.0, y0), (0.0, y0 + frac), (1.0, y0), (1.0, y0 + frac)]
    with img.data.being_written() as data:
        data["im_coords"][:] = coords
    img.set_width(width, stretch=True)
    img.set_height(height, stretch=True)
    return img


def get_contain_image(filename: str, width: float, height: float):
    """整图缩进框内，不裁切。"""
    img = ImageMobject(filename, height=height)
    if img.get_width() > width:
        img.set_width(width)
    if img.get_height() > height:
        img.set_height(height)
    return img


def get_picture_card(
    filename: str,
    width: float,
    height: float,
    color,
    label: str,
    sub_label: str,
):
    """应用墙一张卡：铺满配图 + 底部领域名。第 0 个子物体是描边框，扫描动画用。"""
    frame = RoundedRectangle(
        width=width,
        height=height,
        corner_radius=0.12,
        fill_color=BLACK,
        fill_opacity=1,
        stroke_color=color,
        stroke_width=1.8,
    )
    picture = get_cover_image(filename, width - 0.05, height - 0.05)
    picture.move_to(frame)
    bar = Rectangle(
        width=width,
        height=0.42,
        fill_color=BLACK,
        fill_opacity=0.72,
        stroke_width=0,
    )
    bar.move_to(frame.get_bottom() + UP * 0.21)
    title = Text(label, font=CH_FONT, font_size=SMALL_LABEL, color=WHITE)
    sub = Text(sub_label, font=EN_FONT, font_size=TINY, color=GREY_B)
    body = VGroup(title, sub).arrange(DOWN, buff=0.04)
    max_width = width - 0.22
    if body.get_width() > max_width:
        body.scale(max_width / body.get_width())
    body.move_to(bar)
    return Group(frame, picture, bar, body)


def get_story_portrait(who: str, width: float, height: float, color):
    """时间线节点图：高斯肖像 / Tukey 肖像 / FFTW 字标。姓名在场景里另标。"""
    spec = STORY_MEDIA[who]
    fill = "#e6e6e6" if spec.get("light") else BLACK
    frame = RoundedRectangle(
        width=width,
        height=height,
        corner_radius=0.10,
        fill_color=fill,
        fill_opacity=1,
        stroke_color=color,
        stroke_width=1.6,
    )
    inner_w, inner_h = width - 0.10, height - 0.10
    if spec["kind"] == "mark":
        art = Text("?", font=EN_FONT, font_size=HEADING * 2.2, color=color)
        if art.get_height() > inner_h * 0.82:
            art.scale(inner_h * 0.82 / art.get_height())
    elif spec["kind"] == "vector":
        art = SVGMobject(spec["file"])
        scale = min(inner_w * 0.88 / art.get_width(), inner_h * 0.88 / art.get_height())
        art.scale(scale)
        art.set_color("#1a1a1a")
    elif spec.get("fit") == "contain":
        art = get_contain_image(spec["file"], inner_w * 0.92, inner_h * 0.82)
    else:
        art = get_cover_image(spec["file"], inner_w, inner_h)
    art.move_to(frame)
    return Group(frame, art)


def get_placeholder(
    name: str,
    width: float = 2.4,
    height: float = 1.4,
    color=MUTED,
    label=None,
    sub_label=None,
    font_size=TINY,
):
    """素材占位符：虚线圆角框 + 居中文字。

    约定见 `scripts/production_notes.md`：许可未确认时用占位符。已确认的配图走
    `get_picture_card` / `get_story_portrait`。

    `label` 省略时显示「<name> / 待补」；`sub_label` 是第二行（英文名、来源等）。
    """
    frame = DashedVMobject(
        RoundedRectangle(
            width=width,
            height=height,
            corner_radius=0.18,
            stroke_color=color,
            stroke_width=1.8,
        ),
        num_dashes=40,
    )
    lines = [Text(
        label if label is not None else f"{name} / 待补",
        font=CH_FONT,
        font_size=font_size,
        color=color,
    )]
    if sub_label is not None:
        lines.append(Text(sub_label, font=EN_FONT, font_size=TINY, color=color))
    body = VGroup(*lines)
    if len(lines) > 1:
        body.arrange(DOWN, buff=0.10)
    # 文字不许顶破虚线框
    max_width = width - 0.32
    if body.get_width() > max_width:
        body.scale(max_width / body.get_width())
    body.move_to(frame)
    return VGroup(frame, body)


# ------------------------------------------------------------------ 文字

def get_caption(text: str, font_size=LABEL, color=GREY_B):
    """屏幕底部一行讲解文字的占位。不配音，文字即讲解；文案在实现场景时按 scripts/manual_script.md 对应章节撰写。"""
    return Text(text, font=CH_FONT, font_size=font_size, color=color).to_edge(DOWN, buff=0.35)


class NarrationBoard:
    """不配音时承载全部讲解的屏幕文字板，位于画面底部。

    用法（场景内）::

        note = NarrationBoard(self)
        note.say("完整的一句讲解")   # 淡入 + 停留到能读完
        self.play(几何动画)          # 文字静止后再动，避免同时既读又动
        note.say("下一句讲解")       # 旧的淡出、新的淡入
        note.clear()                 # 结论公式出现前腾出底部位置

    ``hold`` 是留给观众的阅读时间，长句可逐句调大。文字与结论公式共用底部区域，
    二者不得同时出现 —— 出公式前先 clear()。
    """

    def __init__(self, scene, font_size=NARRATION, color=GREY_B):
        self.scene = scene
        self.font_size = font_size
        self.color = color
        self.current = None

    def _make(self, text: str):
        line = Text(text, font=CH_FONT, font_size=self.font_size, color=self.color)
        # 长句保护：超过安全宽度就等比缩字，宁可小一点也不能顶出画面。
        # 不配音时文字是唯一讲解通道，宁可断句也不让观众看不到半句话。
        max_width = 2 * (FRAME_X_RADIUS - 0.7)
        if line.get_width() > max_width:
            line.scale(max_width / line.get_width())
        line.to_edge(DOWN, buff=0.45)
        # 半透明底衬压掉网格线：不配音时文字是唯一讲解通道，可读性优先
        bg = BackgroundRectangle(line, fill_color=BLACK, fill_opacity=0.55, buff=0.16)
        return VGroup(bg, line)

    def say(self, text: str, hold: float = 2.5, run_time: float = 0.5):
        new = self._make(text)
        if self.current is None:
            self.scene.play(FadeIn(new, UP), run_time=run_time)
        else:
            self.scene.play(
                FadeOut(self.current, DOWN), FadeIn(new, UP), run_time=run_time,
            )
        self.current = new
        self.scene.wait(hold)
        return new

    def clear(self, run_time: float = 0.4):
        if self.current is not None:
            self.scene.play(FadeOut(self.current, DOWN), run_time=run_time)
            self.current = None


def get_readout(
    label_tex,
    value: float = 0.0,
    num_decimal_places: int = 3,
    unit=None,
    font_size=LABEL,
    color=WHITE,
):
    """一行「Tex 标签 + 可更新的数字」，返回 `(VGroup, DecimalNumber)`。"""
    number = DecimalNumber(
        value,
        num_decimal_places=num_decimal_places,
        unit=unit,
        font_size=font_size,
        color=color,
    )
    group = VGroup(
        Tex(label_tex, font_size=font_size, color=color),
        number,
    ).arrange(RIGHT, buff=0.15)
    return group, number


# ------------------------------------------------------------------ 代码（展示 / 背景墙）

# 成片 14 场各看长图的不同纵坐标。数字是 0-based 起始行，不裁剪图片。
CODE_WALL_START = {
    "FTApplications": 0,
    "ProductAsRotation": 21,
    "QuotientGeometry": 141,
    "EulerFormula": 48,
    "RootsOfUnity": 36,
    "PolynomialRepresentations": 155,
    "PolynomialMultiplication": 182,
    "DFTAndFFT": 131,
    "SplitEvenOdd": 55,
    "ButterflyCombine": 64,
    "RecursionTree": 41,
    "TechRecap": 90,
    "HumanStory": 112,
    "Finale": 210,
}

# 一屏大约露出这么多行；长图整体按这个比例放大，再向上平移。
CODE_WALL_VISIBLE_LINES = 24
CODE_WALL_OPACITY = 0.20


def install_code_wallpaper(scene, opacity=CODE_WALL_OPACITY, start=None):
    """高亮长图作淡背景。出场就是目标透明度；只改纵坐标，不裁剪。"""
    from utils.code_wallpaper import PNG_PATH, render_code_wallpaper

    name = type(scene).__name__
    if start is None:
        if name not in CODE_WALL_START:
            raise KeyError(f"未给场景 {name} 分配代码墙起点")
        start = CODE_WALL_START[name]
    meta = render_code_wallpaper()
    full_height = FRAME_HEIGHT * meta["height"] / (CODE_WALL_VISIBLE_LINES * meta["line_height"])
    wall = ImageMobject(PNG_PATH.name, height=full_height)
    wall.set_opacity(opacity)
    line_h = wall.get_height() * meta["line_height"] / meta["height"]
    wall.to_edge(LEFT, buff=0.22)
    wall.to_edge(UP, buff=0)
    wall.shift(UP * start * line_h)
    scene.add(wall)
    scene.bring_to_back(wall)
    return wall
