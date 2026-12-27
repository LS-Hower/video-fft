"""把 fft_example.cpp 渲成一张高亮长图，场景里只平移纵坐标，不裁剪。"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from pygments import lex
from pygments.lexers import CppLexer
from pygments.styles import get_style_by_name

ROOT = Path(__file__).resolve().parent.parent
CPP_PATH = ROOT / "assets" / "fft_example.cpp"
PNG_PATH = ROOT / "assets" / "raster_images" / "fft_example_highlight.png"
META_PATH = ROOT / "assets" / "raster_images" / "fft_example_highlight.json"

FONT_SIZE = 28
LINE_GAP = 1.45
PAD_X = 36
PAD_Y = 28
STYLE_NAME = "monokai"
WINDOWS_FONTS = Path(r"C:\Windows\Fonts")


def _font_path(bold: bool = False) -> Path:
    name = "consolab.ttf" if bold else "consola.ttf"
    path = WINDOWS_FONTS / name
    if not path.exists():
        raise RuntimeError(f"找不到 Consolas（{path}），高亮长图需要该字体。")
    return path


def _token_rgba(style, ttype) -> tuple[int, int, int, int]:
    spec = style.style_for_token(ttype)
    hexcol = spec.get("color") or "C8C8C8"
    raw = hexcol.strip("#")
    r, g, b = bytes.fromhex(raw)
    return (r, g, b, 255)


def _line_tokens(source: str, style):
    """按行切开的 (text, rgba, bold) 列表。"""
    rows: list[list[tuple[str, tuple[int, int, int, int], bool]]] = [[]]
    for ttype, value in lex(source, CppLexer()):
        color = _token_rgba(style, ttype)
        bold = bool(style.style_for_token(ttype).get("bold"))
        parts = value.split("\n")
        for i, part in enumerate(parts):
            if part:
                rows[-1].append((part, color, bold))
            if i < len(parts) - 1:
                rows.append([])
    if rows and not rows[-1] and len(rows) > 1:
        rows.pop()
    return rows


def render_code_wallpaper(force: bool = False) -> dict:
    """源码更新或图片缺失时重渲。返回元数据（行高、行数、像素尺寸）。"""
    source_bytes = CPP_PATH.read_bytes()
    digest = hashlib.sha256(source_bytes).hexdigest()
    if (
        not force
        and PNG_PATH.exists()
        and META_PATH.exists()
    ):
        meta = json.loads(META_PATH.read_text(encoding="utf-8"))
        if meta.get("cpp_sha256") == digest and meta.get("font_size") == FONT_SIZE:
            return meta

    source = source_bytes.decode("utf-8").expandtabs(4)
    if source.endswith("\n"):
        source = source[:-1]
    style = get_style_by_name(STYLE_NAME)
    regular = ImageFont.truetype(str(_font_path(False)), FONT_SIZE)
    bold = ImageFont.truetype(str(_font_path(True)), FONT_SIZE)
    rows = _line_tokens(source, style)

    probe = regular.getbbox("Hg")
    glyph_h = probe[3] - probe[1]
    line_height = int(round(glyph_h * LINE_GAP))
    space_w = regular.getlength(" ")

    def row_width(row) -> float:
        w = 0.0
        for text, _, is_bold in row:
            w += (bold if is_bold else regular).getlength(text)
        return w

    content_w = max((row_width(row) for row in rows), default=space_w)
    width = int(PAD_X * 2 + content_w + 8)
    height = int(PAD_Y * 2 + line_height * max(len(rows), 1))

    image = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    y = PAD_Y
    for row in rows:
        x = PAD_X
        for text, color, is_bold in row:
            font = bold if is_bold else regular
            draw.text((x, y), text, font=font, fill=color)
            x += font.getlength(text)
        y += line_height

    PNG_PATH.parent.mkdir(parents=True, exist_ok=True)
    image.save(PNG_PATH, "PNG")
    meta = {
        "n_lines": len(rows),
        "line_height": line_height,
        "pad_y": PAD_Y,
        "pad_x": PAD_X,
        "width": width,
        "height": height,
        "font_size": FONT_SIZE,
        "style": STYLE_NAME,
        "cpp_sha256": digest,
        "png": str(PNG_PATH.name),
    }
    META_PATH.write_text(json.dumps(meta, indent=2), encoding="utf-8")
    return meta


if __name__ == "__main__":
    info = render_code_wallpaper(force=True)
    print(f"{PNG_PATH}  {info['width']}x{info['height']}  {info['n_lines']} lines")
