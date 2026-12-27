"""把 assets/fft_example.cpp 渲成高亮长图。场景只平移纵坐标。"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from utils.code_wallpaper import PNG_PATH, render_code_wallpaper

if __name__ == "__main__":
    force = "--force" in sys.argv
    info = render_code_wallpaper(force=force)
    print(f"{PNG_PATH}  {info['width']}x{info['height']}  {info['n_lines']} lines")
