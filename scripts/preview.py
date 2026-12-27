"""渲染当前成片并打开预览。画质自选。

直接 ``py scripts/preview.py`` 即可：若当前解释器没有 manimlib，
会自动改用仓库里 ``.venv\\Scripts\\python.exe``。始终走 ``python -m manimlib``。
场景顺序按 ``scenes/ch*.py`` 文件名，类顺序按各文件里的定义顺序
（与 ``scripts/production_notes.md`` 一致）。

示例::

    py scripts/preview.py
    py scripts/preview.py -q hd
    py scripts/preview.py --scene Finale
    py scripts/preview.py --last-frame
    # 全片拼完后若 assets/audio/ 里有三首 mp3，会自动叠配乐
"""

from __future__ import annotations

import argparse
import ast
import importlib.util
import os
import subprocess
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
SCENES_DIR = ROOT / "scenes"
VIDEOS = ROOT / "videos"
VENV_PYTHON = ROOT / ".venv" / "Scripts" / "python.exe"

CHAPTER_FILES = [
    "ch00_opening.py",
    "ch01_complex.py",
    "ch02_motivation.py",
    "ch03_algorithm.py",
    "ch04_background.py",
    "ch05_closing.py",
]

QUALITY = {
    "480": (["-l"], "480p"),
    "720": (["-m"], "720p"),
    "1080": (["--hd"], "1080p"),
    "4k": (["--uhd"], "2160p"),
}
QUALITY_ALIASES = {
    "l": "480",
    "low": "480",
    "480p": "480",
    "m": "720",
    "720p": "720",
    "hd": "1080",
    "1080p": "1080",
    "uhd": "4k",
    "4k": "4k",
    "2160": "4k",
    "2160p": "4k",
}


def has_manimlib() -> bool:
    # 不要 import manimlib：它在导入时就会解析 sys.argv。
    return importlib.util.find_spec("manimlib") is not None


def _install_hint() -> str:
    return (
        "找不到 manimlib。仓库根目录执行一次：\n"
        "  py -3.13 -m venv .venv\n"
        "  .venv\\Scripts\\python.exe -m pip install -r requirements.txt\n"
        "然后直接再跑  py scripts/preview.py  （不必先 activate）。"
    )


def ensure_project_python() -> None:
    if has_manimlib():
        return
    if not VENV_PYTHON.exists():
        raise SystemExit(_install_hint())
    if Path(sys.executable).resolve() == VENV_PYTHON.resolve():
        raise SystemExit(_install_hint())
    print(f"当前解释器没有 manimlib，改用 {VENV_PYTHON}", flush=True)
    script = Path(__file__).resolve()
    result = subprocess.run([str(VENV_PYTHON), str(script), *sys.argv[1:]])
    raise SystemExit(result.returncode)


def parse_quality(raw: str) -> str:
    key = raw.strip().lower()
    if key in QUALITY:
        return key
    if key in QUALITY_ALIASES:
        return QUALITY_ALIASES[key]
    allowed = ", ".join(sorted(set(QUALITY) | set(QUALITY_ALIASES)))
    raise argparse.ArgumentTypeError(f"未知画质 {raw!r}。可选：{allowed}")


def scene_classes(path: Path) -> list[str]:
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    names = []
    for node in tree.body:
        if not isinstance(node, ast.ClassDef):
            continue
        for base in node.bases:
            ident = getattr(base, "id", None)
            if ident in ("InteractiveScene", "Scene"):
                names.append(node.name)
                break
    return names


def film_order() -> list[tuple[Path, str]]:
    ordered = []
    for name in CHAPTER_FILES:
        path = SCENES_DIR / name
        if not path.exists():
            raise SystemExit(f"缺少场景文件：{path}")
        for cls in scene_classes(path):
            ordered.append((path, cls))
    if not ordered:
        raise SystemExit("没有找到任何场景类。")
    return ordered


def run(cmd: list[str], **kwargs) -> None:
    print(">", " ".join(cmd), flush=True)
    subprocess.run(cmd, check=True, **kwargs)


def open_path(path: Path) -> None:
    if sys.platform == "win32":
        os.startfile(path)  # type: ignore[attr-defined]
        return
    opener = "open" if sys.platform == "darwin" else "xdg-open"
    subprocess.run([opener, str(path)], check=False)


def render_one(scene_path: Path, cls: str, manim_flags: list[str], last_frame: bool) -> Path:
    cmd = [
        sys.executable, "-m", "manimlib",
        str(scene_path.relative_to(ROOT)), cls,
        *manim_flags, "-w",
    ]
    if last_frame:
        cmd.append("-s")
    run(cmd, cwd=ROOT)
    suffix = ".png" if last_frame else ".mp4"
    out = VIDEOS / f"{cls}{suffix}"
    if not out.exists():
        raise SystemExit(f"渲染结束但没找到 {out}")
    return out


def load_mux_music() -> Any:
    path = Path(__file__).resolve().parent / "mux_music.py"
    spec = importlib.util.spec_from_file_location("mux_music", path)
    if spec is None or spec.loader is None:
        raise SystemExit(f"无法加载 {path}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def mux_score(video: Path) -> Path:
    mux_music = load_mux_music()
    if not mux_music.tracks_ready():
        print("没有本地配乐，跳过叠音。把三首 mp3 放到 assets/audio/。", flush=True)
        return video
    print("\n=== 叠配乐 ===", flush=True)
    return mux_music.mux(video)


def concat(parts: list[Path], dest: Path) -> None:
    VIDEOS.mkdir(exist_ok=True)
    listing = VIDEOS / "_preview_concat.txt"
    lines = [f"file '{p.name}'" for p in parts]
    listing.write_text("\n".join(lines) + "\n", encoding="utf-8")
    run([
        "ffmpeg", "-y", "-v", "error",
        "-f", "concat", "-safe", "0",
        "-i", str(listing),
        "-c", "copy",
        str(dest),
    ], cwd=ROOT)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="渲染当前成片并打开。默认 480p 全片。",
    )
    parser.add_argument(
        "-q", "--quality",
        type=parse_quality,
        default="480",
        help="画质：480 / 720 / 1080 / 4k（也可用 l、m、hd、uhd）",
    )
    parser.add_argument(
        "--scene",
        metavar="CLASS",
        help="只渲一个场景类（例如 Finale）",
    )
    parser.add_argument(
        "--last-frame",
        action="store_true",
        help="只出末帧 PNG，不拼接、不生成整片",
    )
    parser.add_argument(
        "--no-play",
        action="store_true",
        help="渲完不打开",
    )
    parser.add_argument(
        "--list",
        action="store_true",
        dest="list_scenes",
        help="列出成片顺序里的场景类，然后退出",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    ensure_project_python()
    args = build_parser().parse_args(argv)
    os.chdir(ROOT)
    VIDEOS.mkdir(exist_ok=True)

    order = film_order()
    if args.list_scenes:
        for i, (path, cls) in enumerate(order, 1):
            print(f"{i:2d}  {cls}  ({path.name})")
        return 0

    if args.scene:
        match = [(p, c) for p, c in order if c == args.scene]
        if not match:
            known = ", ".join(c for _, c in order)
            raise SystemExit(f"没有场景类 {args.scene!r}。现有：{known}")
        targets = match
    else:
        targets = order

    flags, tag = QUALITY[args.quality]
    rendered: list[Path] = []
    for path, cls in targets:
        print(f"\n=== {cls} ({tag}) ===", flush=True)
        rendered.append(render_one(path, cls, flags, args.last_frame))

    if args.last_frame:
        print("\n末帧：")
        for p in rendered:
            print(f"  {p}")
        if not args.no_play:
            open_path(rendered[-1] if args.scene else VIDEOS)
        return 0

    if len(rendered) == 1:
        dest = rendered[0]
    else:
        dest = VIDEOS / f"preview_{tag}.mp4"
        concat(rendered, dest)
        dest = mux_score(dest)
        print(f"\n成片：{dest}")

    if not args.no_play:
        open_path(dest)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except subprocess.CalledProcessError as exc:
        raise SystemExit(exc.returncode) from exc
    except KeyboardInterrupt:
        raise SystemExit(130)
