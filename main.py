#!/usr/bin/env python3
"""main.py - the make.fun entrypoint for news-image-20261204.

The entry image (entry.png, drawn by frontpage.py from the world news of
Friday 4 December 2026) sits beside this file in the repository. This
program copies it, byte for byte, to entry.png in the output directory:
$MAKEFUN_OUTPUT_DIR when that is set, otherwise /output. It uses only the
Python standard library, touches no network, and writes the same bytes on
every run.

Run locally:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")

# The gate's picture limits: a whole PNG or JPEG, at most 1 MiB and
# 1024 x 1024 pixels. The gate refuses a picture past them; the warnings
# below just name any limit this entry's picture is past, before you submit.
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def picture_size(path):
    """(width, height) read from a PNG IHDR or a JPEG frame header."""
    with open(path, "rb") as fh:
        head = fh.read(256 * 1024)
    if head[:8] == b"\x89PNG\r\n\x1a\n" and head[12:16] == b"IHDR":
        width, height = struct.unpack(">II", head[16:24])
        return width, height
    if head[:3] == b"\xff\xd8\xff":
        at = 2
        while at + 9 < len(head) and head[at] == 0xFF:
            marker = head[at + 1]
            if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
                at += 2
                continue
            length = struct.unpack(">H", head[at + 2:at + 4])[0]
            if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
                height, width = struct.unpack(">HH", head[at + 5:at + 9])
                return width, height
            at += 2 + length
    return None


def warnings(path):
    """One line per gate limit the picture at `path` is past."""
    found = []
    size_bytes = os.path.getsize(path)
    if size_bytes > MAX_BYTES:
        found.append("picture cap: entry.png is %d bytes (max %d)" % (size_bytes, MAX_BYTES))
    size = picture_size(path)
    if size is None:
        found.append("picture: entry.png is neither a PNG nor a JPEG whose size can be read")
    elif size[0] > MAX_SIDE or size[1] > MAX_SIDE:
        found.append("picture cap: entry.png is %dx%d pixels (max %dx%d)"
                     % (size[0], size[1], MAX_SIDE, MAX_SIDE))
    return found


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, target)
    for line in warnings(SOURCE):
        print(line, file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
