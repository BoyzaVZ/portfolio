#!/usr/bin/env python3
"""Create a new episode folder with a beat-sheet template.

Usage:
    python3 scaffold_episode.py A12 "Judul Episode" [--beats 12]
"""
import argparse
import os
import re
import sys

BEAT = """## Beat {n}
- Narration:
- Visual:
- Key movement:
- On-screen label:
- Fact/source:
"""

CHECKLIST = """# Pre-publish checklist — {code} {title}

- [ ] Facts/numbers validated against a trusted source
- [ ] Hook lands in the first 2-3 seconds
- [ ] Voice-over listen-checked (not flat, punchlines emphasised)
- [ ] All on-screen text in Indonesian, labels clear of the subject
- [ ] Wide/medium framing, subject whole
- [ ] video_qc.py passes (decode, spec, loudness)
- [ ] subtitle_check.py passes
- [ ] Preview frame: large contrasting object, no logo/black screen
- [ ] AI-content label ON, short title, closing question in caption
- [ ] Posted once per platform, verified public + playable
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("code", help="episode code, e.g. A12 or B24")
    ap.add_argument("title")
    ap.add_argument("--beats", type=int, default=12)
    ap.add_argument("--root", default=".")
    args = ap.parse_args()

    slug = re.sub(r"[^a-z0-9]+", "-", args.title.lower()).strip("-")
    folder = os.path.join(args.root, f"{args.code.lower()}-{slug}")
    if os.path.exists(folder):
        sys.exit(f"already exists: {folder}")
    os.makedirs(os.path.join(folder, "scenes"))
    os.makedirs(os.path.join(folder, "qc"))

    with open(os.path.join(folder, "beat-sheet.md"), "w",
              encoding="utf-8") as fh:
        fh.write(f"# {args.code} — {args.title}\n\n")
        fh.write("\n".join(BEAT.format(n=n)
                           for n in range(1, args.beats + 1)))
    with open(os.path.join(folder, "checklist.md"), "w",
              encoding="utf-8") as fh:
        fh.write(CHECKLIST.format(code=args.code, title=args.title))
    print(f"created {folder}/ (beat-sheet.md, checklist.md, scenes/, qc/)")


if __name__ == "__main__":
    main()
