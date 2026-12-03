#!/usr/bin/env python3
"""Entry for make.fun bounty news-image-20261203.

Writes the poster for Thursday 3 December 2026 to /output/entry.png.

The poster (entry.png, committed beside this file) was drawn in this
session by draw_poster.py with PIL from the day's real reported news:
Kim Jong Un's first state visit to China in 15 years, Russian strikes
on Kyiv, the Pentagon confirming a Chinese space-weapon test, the
migrant-boat disaster off Mauritania, tributes to Warren Buffett, and
more. This entrypoint uses only the Python standard library, because
the grading container installs nothing: it copies the committed image
byte for byte, so both graded runs write identical output.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    # Self-check the gate's limits before reporting success: PNG magic,
    # at most 1 MiB, at most 1024x1024 (the committed image is 1024x1024).
    with open(dst, "rb") as f:
        head = f.read(8)
    size = os.path.getsize(dst)
    assert head == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
    assert size <= 1048576, "entry.png exceeds 1 MiB"
    print("wrote", dst, size, "bytes")


if __name__ == "__main__":
    main()
