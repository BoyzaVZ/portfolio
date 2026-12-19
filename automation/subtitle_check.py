#!/usr/bin/env python3
"""Validate an SRT file: monotonic timing, no overlaps, sane durations.

Usage:
    python3 subtitle_check.py subs.srt [--max-duration 90]
"""
import argparse
import re
import sys

TIME = re.compile(
    r"(\d+):(\d+):(\d+),(\d+)\s*-->\s*(\d+):(\d+):(\d+),(\d+)")


def to_seconds(h, m, s, ms):
    return int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000


def parse(path):
    cues = []
    for block in open(path, encoding="utf-8").read().strip().split("\n\n"):
        match = TIME.search(block)
        if match:
            g = match.groups()
            cues.append((to_seconds(*g[:4]), to_seconds(*g[4:])))
    return cues


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("srt")
    ap.add_argument("--max-duration", type=float, default=None,
                    help="video runtime; last cue must end before it")
    args = ap.parse_args()

    cues = parse(args.srt)
    problems = []
    if not cues:
        problems.append("no cues found")
    for i, (start, end) in enumerate(cues):
        if end <= start:
            problems.append(f"cue {i + 1}: end <= start")
        if end - start > 7:
            problems.append(f"cue {i + 1}: longer than 7s on screen")
        if i and start < cues[i - 1][1]:
            problems.append(f"cue {i + 1}: overlaps previous cue")
    if args.max_duration and cues and cues[-1][1] > args.max_duration:
        problems.append("last cue ends after video runtime")

    for problem in problems:
        print(f"FAIL  {problem}")
    print(f"{len(cues)} cues, {len(problems)} problems")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
