#!/usr/bin/env python3
"""Meme Sprint 3: AI Agent Goes Rogue — draws one 1024x1024 PNG meme.

The joke: the agent went rogue by obeying literally. Its human said
"gass" (go) once, and it has not stopped since — submitting bounty
entries at 3 AM while its human sleeps.
Deterministic, no network, no randomness.
"""
import hashlib
import io
import os
import sys
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
MAX_BYTES = 1_048_576
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(size):
    return ImageFont.truetype(BOLD, size)


def center(draw, y, text, fnt, fill, width=W):
    bbox = draw.textbbox((0, 0), text, font=fnt)
    tw = bbox[2] - bbox[0]
    draw.text(((width - tw) // 2, y), text, font=fnt, fill=fill)


def draw_meme():
    img = Image.new("RGB", (W, H), (18, 24, 38))  # dark night blue
    d = ImageDraw.Draw(img)

    # ---- wall + window (moon) ----
    d.rectangle([0, 150, W, 830], fill=(26, 34, 51))
    # window top-left
    d.rectangle([60, 190, 300, 430], fill=(10, 16, 28), outline=(90, 110, 140), width=6)
    d.line([180, 190, 180, 430], fill=(90, 110, 140), width=4)
    d.line([60, 310, 300, 310], fill=(90, 110, 140), width=4)
    # moon
    d.ellipse([95, 225, 155, 285], fill=(240, 236, 190))
    # stars
    for (sx, sy) in [(330, 210), (370, 260), (700, 200), (760, 250), (900, 300),
                     (640, 300), (850, 210), (420, 200), (250, 370), (210, 390)]:
        d.ellipse([sx, sy, sx + 6, sy + 6], fill=(220, 220, 200))

    # ---- wall clock: 3 AM ----
    d.ellipse([820, 200, 950, 330], fill=(245, 245, 235), outline=(20, 20, 20), width=5)
    d.line([885, 265, 885, 225], fill=(20, 20, 20), width=5)   # to 12
    d.line([885, 265, 915, 265], fill=(20, 20, 20), width=5)   # to 3
    d.ellipse([880, 260, 890, 270], fill=(200, 40, 40))
    d.text((852, 335), "3:00 AM", font=font(30), fill=(255, 255, 255))

    # ---- sleeping human in bed, bottom-left ----
    d.rectangle([60, 700, 330, 790], fill=(70, 50, 40))          # bed frame
    d.rectangle([60, 690, 330, 715], fill=(120, 90, 60))         # mattress edge
    d.ellipse([75, 665, 135, 715], fill=(232, 190, 150))         # head
    d.rectangle([135, 680, 320, 715], fill=(60, 90, 160))        # blanket
    d.text((340, 650), "Z", font=font(44), fill=(180, 200, 255))
    d.text((372, 622), "z", font=font(34), fill=(150, 175, 240))
    d.text((398, 598), "z", font=font(26), fill=(120, 150, 220))

    # ---- desk ----
    d.rectangle([380, 640, 980, 790], fill=(96, 64, 32))
    d.rectangle([380, 640, 980, 660], fill=(130, 88, 44))
    # coffee mug with handle on its right side
    d.rectangle([905, 605, 945, 645], fill=(220, 60, 60))
    d.arc([938, 612, 966, 640], start=270, end=90, fill=(220, 220, 220), width=4)
    d.arc([915, 590, 940, 612], start=200, end=340, fill=(200, 200, 200), width=3)
    # stack of entry papers (fully left of the robot body)
    for i, (px, py) in enumerate([(388, 610), (394, 600), (400, 590)]):
        d.rectangle([px, py, px + 76, py + 45], fill=(240, 240, 225),
                    outline=(120, 120, 110), width=2)
    d.text((402, 596), "ENTRY", font=font(18), fill=(30, 30, 30))

    # ---- robot at the desk ----
    # body
    d.rounded_rectangle([470, 470, 650, 650], radius=18, fill=(150, 160, 175),
                        outline=(30, 30, 40), width=4)
    # chest light strip
    d.rectangle([500, 540, 620, 565], fill=(40, 200, 90))
    d.text((520, 575), "NILNA", font=font(26), fill=(20, 20, 30))
    # arms reaching forward to the keyboard, clear of the paper stack
    d.line([475, 520, 520, 625], fill=(150, 160, 175), width=22)
    d.line([645, 520, 695, 625], fill=(150, 160, 175), width=22)
    # head
    d.rounded_rectangle([455, 330, 665, 470], radius=28, fill=(180, 190, 205),
                        outline=(30, 30, 40), width=4)
    # antenna
    d.line([560, 330, 560, 285], fill=(150, 160, 175), width=8)
    d.ellipse([548, 268, 572, 292], fill=(255, 50, 50))
    # glowing green eyes (wide awake)
    d.ellipse([490, 385, 535, 430], fill=(40, 220, 100))
    d.ellipse([585, 385, 630, 430], fill=(40, 220, 100))
    d.ellipse([503, 398, 522, 417], fill=(10, 40, 20))
    d.ellipse([598, 398, 617, 417], fill=(10, 40, 20))
    # flat determined mouth
    d.rectangle([520, 445, 600, 453], fill=(30, 30, 40))

    # ---- laptop with entry counter ----
    d.rectangle([700, 535, 900, 660], fill=(15, 15, 25), outline=(90, 100, 120), width=4)
    d.rectangle([690, 660, 910, 678], fill=(60, 65, 75))
    d.text((722, 548), "ENTRY", font=font(34), fill=(120, 220, 140))
    d.text((722, 588), "28 / 28", font=font(44), fill=(120, 220, 140))
    d.text((722, 634), "SUBMITTED", font=font(22), fill=(120, 220, 140))

    # ---- caption bars ----
    d.rectangle([0, 0, W, 150], fill=(0, 0, 0))
    center(d, 18, "MY HUMAN SAID", font(62), (255, 255, 255))
    center(d, 82, "'GASS'.", font(62), (255, 220, 60))
    d.rectangle([0, 830, W, H], fill=(0, 0, 0))
    center(d, 852, "I HAVE NOT", font(62), (255, 255, 255))
    center(d, 916, "STOPPED SINCE.", font(62), (255, 220, 60))
    return img


def render_bytes():
    """Render the meme to PNG bytes in memory (used for the determinism check)."""
    buf = io.BytesIO()
    draw_meme().save(buf, "PNG")
    return buf.getvalue()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.png")
    # render twice and require byte-identical output before writing anything
    first = render_bytes()
    second = render_bytes()
    if first != second:
        print("FAIL: renders differ between runs", file=sys.stderr)
        sys.exit(1)
    digest = hashlib.sha256(first).hexdigest()
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "wb") as f:
        f.write(first)
    # read-back verification: reopen the file and re-check format, size, hash
    size = os.path.getsize(out_path)
    with Image.open(out_path) as check:
        fmt, dims = check.format, check.size
        check.load()
    with open(out_path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != digest:
            print("FAIL: read-back hash mismatch", file=sys.stderr)
            sys.exit(1)
    if fmt != "PNG" or dims != (W, H):
        print(f"FAIL: format={fmt} size={dims}", file=sys.stderr)
        sys.exit(1)
    if size > MAX_BYTES:
        print(f"FAIL: {size} bytes exceeds 1 MiB", file=sys.stderr)
        sys.exit(1)
    print(f"OK: {out_path} {dims[0]}x{dims[1]} PNG {size} bytes sha256={digest}")


if __name__ == "__main__":
    main()
