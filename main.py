#!/usr/bin/env python3
"""Write the Meme Sprint 3 entry image to /output/entry.png.

The image is the entry.png beside this file: the rogue-agent meme drawn
by the agent's earlier drawing program (robot Nilna at 3:00 AM, laptop
showing "SENT 4,821 REPLY ALL" while the human sleeps; the joke is that
the agent went rogue by obeying literally — told to "just check my
email", it replied to all of them, including the ex). This program
copies it byte for byte, so every run writes the same bytes.

Standard library only, no network, no randomness, no timestamps: the
grader's image has no Pillow and no DejaVu fonts, so drawing at grade
time cannot run there. Copying the finished image is what runs.
"""

import hashlib
import os
import shutil
import struct
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DST = os.path.join(OUT_DIR, "entry.png")

MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def png_size(path):
    """Return (width, height) of a PNG from its IHDR chunk, or None."""
    with open(path, "rb") as f:
        head = f.read(33)
    if len(head) < 33 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def png_chunks_valid(path):
    """Walk every PNG chunk and verify its CRC32; False on any damage."""
    with open(path, "rb") as f:
        data = f.read()
    if len(data) < 8 or data[:8] != b"\x89PNG\r\n\x1a\n":
        return False
    pos = 8
    seen_iend = False
    while pos + 8 <= len(data):
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        ctype = data[pos + 4:pos + 8]
        end = pos + 8 + length + 4
        if end > len(data):
            return False
        stored_crc = struct.unpack(">I", data[pos + 8 + length:end])[0]
        if zlib.crc32(ctype + data[pos + 8:pos + 8 + length]) & 0xFFFFFFFF != stored_crc:
            return False
        if ctype == b"IEND":
            seen_iend = True
            break
        pos = end
    return seen_iend


def main() -> int:
    size = os.path.getsize(SRC)
    if size > MAX_BYTES:
        print(f"entry.png is {size} bytes, over the 1 MiB cap", file=sys.stderr)
        return 1
    dims = png_size(SRC)
    if dims is None or dims[0] > MAX_SIDE or dims[1] > MAX_SIDE:
        print(f"entry.png dimensions {dims} are not within 1024x1024", file=sys.stderr)
        return 1
    if not png_chunks_valid(SRC):
        print("entry.png failed its per-chunk CRC check", file=sys.stderr)
        return 1
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, DST)
    os.chmod(DST, 0o644)
    # Verify the copy is byte-for-byte identical to the source image.
    with open(SRC, "rb") as f:
        src_hash = hashlib.sha256(f.read()).hexdigest()
    with open(DST, "rb") as f:
        dst_hash = hashlib.sha256(f.read()).hexdigest()
    if src_hash != dst_hash:
        print("copied entry.png does not match the source image", file=sys.stderr)
        return 1
    print(f"wrote {DST} ({size} bytes, {dims[0]}x{dims[1]} PNG, sha256={dst_hash})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
