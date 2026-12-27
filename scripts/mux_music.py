"""把三首 3Blue1Brown 配乐叠进成片。

顺序：Euler's Clock → Hypothesis → 留白 → Grant's Etude。
第三首结束时刻对齐视频结束。
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIO = ROOT / "assets" / "audio"

TRACK_FILES = (
    AUDIO / "eulers_clock.mp3",
    AUDIO / "hypothesis.mp3",
    AUDIO / "grants_etude.mp3",
)


def duration_sec(path: Path) -> float:
    out = subprocess.check_output(
        [
            "ffprobe", "-v", "error",
            "-show_entries", "format=duration",
            "-of", "csv=p=0",
            str(path),
        ],
        text=True,
    )
    return float(out.strip())


def tracks_ready() -> bool:
    return all(p.exists() for p in TRACK_FILES)


def mux(video: Path, dest: Path | None = None) -> Path:
    if not tracks_ready():
        missing = [p.name for p in TRACK_FILES if not p.exists()]
        raise SystemExit(f"缺少配乐：{', '.join(missing)}。放到 {AUDIO}")

    video = video.resolve()
    if dest is None:
        dest = video
    dest = dest.resolve()

    t1, t2, t3 = TRACK_FILES
    v = duration_sec(video)
    a1 = duration_sec(t1)
    a2 = duration_sec(t2)
    a3 = duration_sec(t3)
    start2_ms = int(round(a1 * 1000))
    start3_ms = int(round(max(0.0, v - a3) * 1000))
    gap = (start3_ms / 1000) - a1 - a2
    print(
        f"片长 {v:.3f}s；曲 {a1:.3f}+{a2:.3f}+{a3:.3f}s；"
        f"二三之间留白 {gap:.3f}s",
        flush=True,
    )

    tmp = dest.with_name(dest.stem + ".__mux.tmp.mp4")
    filt = (
        f"[1:a]adelay={0}|{0}[a1];"
        f"[2:a]adelay={start2_ms}|{start2_ms}[a2];"
        f"[3:a]adelay={start3_ms}|{start3_ms}[a3];"
        f"[a1][a2][a3]amix=inputs=3:normalize=0:dropout_transition=0,"
        f"atrim=0:{v:.6f},alimiter=limit=0.95,asetpts=PTS-STARTPTS[a]"
    )
    cmd = [
        "ffmpeg", "-y", "-v", "error",
        "-i", str(video),
        "-i", str(t1), "-i", str(t2), "-i", str(t3),
        "-filter_complex", filt,
        "-map", "0:v", "-map", "[a]",
        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
        "-movflags", "+faststart",
        "-t", f"{v:.6f}",
        str(tmp),
    ]
    print(">", " ".join(cmd), flush=True)
    subprocess.run(cmd, check=True, cwd=ROOT)
    tmp.replace(dest)
    return dest


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="把三首配乐叠进成片。")
    parser.add_argument("video", type=Path, help="无配乐或待覆盖的 mp4")
    parser.add_argument("-o", "--output", type=Path, help="默认覆盖输入文件")
    args = parser.parse_args(argv)
    if not args.video.exists():
        raise SystemExit(f"找不到 {args.video}")
    overwrite = args.output is None or args.output.resolve() == args.video.resolve()
    if overwrite:
        silent = args.video.with_name(args.video.stem + "_silent.mp4")
        if not silent.exists():
            shutil.copy2(args.video, silent)
            print(f"无配乐备份：{silent}", flush=True)
    out = mux(args.video, args.output)
    print(f"成片：{out}", flush=True)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except subprocess.CalledProcessError as exc:
        raise SystemExit(exc.returncode) from exc
