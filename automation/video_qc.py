#!/usr/bin/env python3
"""Pre-publish QC for short-form video: decode, spec, loudness.

Usage:
    python3 video_qc.py video.mp4 [--width 1080] [--height 1920]
                                   [--min-duration 60] [--max-duration 90]
                                   [--target-lufs -16] [--lufs-tolerance 1.5]

Requires ffprobe/ffmpeg on PATH. Exit code 0 = all gates pass.
"""
import argparse
import json
import re
import subprocess
import sys


def probe(path):
    out = subprocess.run(
        ["ffprobe", "-v", "quiet", "-print_format", "json",
         "-show_format", "-show_streams", path],
        capture_output=True, text=True, check=True)
    return json.loads(out.stdout)


def decode_ok(path):
    proc = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", path, "-f", "null", "-"],
        capture_output=True, text=True)
    return proc.returncode == 0 and not proc.stderr.strip()


def integrated_lufs(path):
    proc = subprocess.run(
        ["ffmpeg", "-i", path, "-af", "loudnorm=print_format=json",
         "-f", "null", "-"],
        capture_output=True, text=True)
    match = re.search(r'"input_i"\s*:\s*"(-?[\d.]+)"', proc.stderr)
    return float(match.group(1)) if match else None


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("video")
    ap.add_argument("--width", type=int, default=1080)
    ap.add_argument("--height", type=int, default=1920)
    ap.add_argument("--min-duration", type=float, default=60)
    ap.add_argument("--max-duration", type=float, default=90)
    ap.add_argument("--target-lufs", type=float, default=-16.0)
    ap.add_argument("--lufs-tolerance", type=float, default=1.5)
    args = ap.parse_args()

    info = probe(args.video)
    video = next(s for s in info["streams"] if s["codec_type"] == "video")
    duration = float(info["format"]["duration"])
    lufs = integrated_lufs(args.video)

    checks = [
        ("decode clean", decode_ok(args.video)),
        (f"resolution {video['width']}x{video['height']}",
         (video["width"], video["height"]) == (args.width, args.height)),
        (f"duration {duration:.1f}s in "
         f"[{args.min_duration}, {args.max_duration}]",
         args.min_duration <= duration <= args.max_duration),
        (f"loudness {lufs} LUFS near {args.target_lufs}",
         lufs is not None
         and abs(lufs - args.target_lufs) <= args.lufs_tolerance),
    ]
    failed = 0
    for name, ok in checks:
        print(f"{'PASS' if ok else 'FAIL'}  {name}")
        failed += 0 if ok else 1
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
