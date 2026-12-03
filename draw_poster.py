#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news poster (1024x1024 PNG).

Run: python3 draw_poster.py  -> writes entry.png next to this file.
Deterministic: fixed layout, fixed colours, no timestamps, no randomness.
The poster is generated with PIL from the system DejaVu/Liberation fonts;
main.py (stdlib only) copies the committed entry.png to /output/entry.png
at grade time, because the grading container has no PIL installed.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (20, 20, 20)
NAVY = (20, 33, 61)
RED = (178, 34, 34)
GOLD = (184, 134, 11)
TEAL = (14, 110, 110)
GREY = (90, 90, 90)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_flag(draw, x, y, w, h, kind):
    """Tiny stylised flags: 'china' red with yellow stars, 'nk' blue/white/red."""
    if kind == "china":
        draw.rectangle([x, y, x + w, y + h], fill=(222, 41, 16), outline=INK, width=2)
        cx, cy = x + w * 0.28, y + h * 0.30
        for ang in range(0, 360, 72):
            import math
            a = math.radians(ang - 90)
            draw.line([cx, cy, cx + 9 * math.cos(a), cy + 9 * math.sin(a)],
                      fill=(255, 222, 0), width=2)
        draw.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=(255, 222, 0))
    else:  # north korea
        draw.rectangle([x, y, x + w, y + h], fill=(255, 255, 255), outline=INK, width=2)
        draw.rectangle([x, y, x + w, y + h * 0.28], fill=(0, 82, 180))
        draw.rectangle([x, y + h * 0.72, x + w, y + h], fill=(0, 82, 180))
        draw.rectangle([x, y + h * 0.28, x + w, y + h * 0.72], fill=(237, 28, 36))
        draw.ellipse([x + w * 0.38, y + h * 0.32, x + w * 0.62, y + h * 0.68],
                     fill=(255, 255, 255))
        draw.ellipse([x + w * 0.44, y + h * 0.38, x + w * 0.56, y + h * 0.62],
                     fill=(237, 28, 36))


def icon_kyiv(draw, x, y, s):
    draw.rectangle([x, y, x + s, y + s], fill=(245, 222, 179))
    # skyline
    for bx, bw, bh in [(8, 26, 60), (40, 30, 85), (76, 24, 55), (104, 28, 75)]:
        draw.rectangle([x + bx, y + s - 20 - bh, x + bx + bw, y + s - 20],
                       fill=(90, 90, 90))
    # explosion starburst
    import math
    cx, cy = x + s // 2, y + 42
    pts = []
    for i in range(16):
        r = 34 if i % 2 == 0 else 15
        a = math.radians(i * 22.5)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    draw.polygon(pts, fill=(255, 140, 0), outline=(178, 34, 34))
    draw.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(255, 220, 0))
    # ground
    draw.rectangle([x, y + s - 20, x + s, y + s], fill=(178, 34, 34))


def icon_space(draw, x, y, s):
    draw.rectangle([x, y, x + s, y + s], fill=(16, 24, 48))
    for sx, sy in [(12, 14), (40, 26), (95, 12), (115, 40), (70, 10), (20, 70)]:
        draw.ellipse([x + sx, y + sy, x + sx + 4, y + sy + 4], fill=(255, 255, 255))
    # satellite body + panels
    draw.rectangle([x + 52, y + 58, x + 82, y + 82], fill=(200, 200, 210),
                   outline=(255, 255, 255))
    draw.rectangle([x + 18, y + 62, x + 50, y + 78], fill=(40, 90, 180),
                   outline=(255, 255, 255))
    draw.rectangle([x + 84, y + 62, x + 116, y + 78], fill=(40, 90, 180),
                   outline=(255, 255, 255))
    draw.line([x + 82, y + 58, x + 100, y + 40], fill=(255, 255, 255), width=3)
    draw.ellipse([x + 96, y + 32, x + 110, y + 46], outline=(255, 220, 0), width=3)


def icon_sea(draw, x, y, s):
    draw.rectangle([x, y, x + s, y + s], fill=(178, 226, 232))
    # waves
    for wy in (88, 104, 118):
        for wx in range(0, s - 32, 32):
            draw.arc([x + wx, y + wy, x + wx + 32, y + wy + 22],
                     180, 360, fill=(14, 110, 110), width=4)
    # boat hull + mast
    draw.polygon([(x + 30, y + 78), (x + 102, y + 78), (x + 90, y + 96),
                  (x + 42, y + 96)], fill=(120, 60, 20))
    draw.line([x + 66, y + 78, x + 66, y + 34], fill=(60, 40, 20), width=4)
    draw.polygon([(x + 66, y + 36), (x + 100, y + 66), (x + 66, y + 66)],
                 fill=(255, 255, 255), outline=(60, 40, 20))


def icon_markets(draw, x, y, s):
    draw.rectangle([x, y, x + s, y + s], fill=(232, 222, 190))
    # rising bars
    for i, bh in enumerate((34, 52, 44, 70, 62, 88)):
        bx = x + 12 + i * 19
        draw.rectangle([bx, y + s - 18 - bh, bx + 13, y + s - 18],
                       fill=(34, 120, 60) if i % 2 == 0 else (20, 33, 61))
    draw.line([x + 8, y + s - 18, x + s - 8, y + s - 18], fill=INK, width=3)


def panel(draw, x, y, w, h, tag, tag_col, headline, body, icon_fn):
    draw.rectangle([x, y, x + w, y + h], fill=(255, 255, 255),
                   outline=(200, 195, 180), width=2)
    draw.rectangle([x, y, x + w, y + 34], fill=tag_col)
    draw.text((x + 12, y + 6), tag, font=font(SANS_B, 20), fill=(255, 255, 255))
    icon_fn(draw, x + 14, y + 48, 132)
    tx = x + 160
    lines = wrap(draw, headline, font(SANS_B, 27), w - 176)
    ly = y + 46
    for ln in lines[:2]:
        draw.text((tx, ly), ln, font=font(SANS_B, 27), fill=INK)
        ly += 32
    blines = wrap(draw, body, font(SANS, 21), w - 176)
    ly += 4
    for ln in blines[:3]:
        draw.text((tx, ly), ln, font=font(SANS, 21), fill=(60, 60, 60))
        ly += 26


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead ----
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.text((32, 14), "THE WORLD  •  ONE DAY IN ONE IMAGE",
           font=font(SANS_B, 22), fill=(255, 210, 90))
    d.text((32, 44), "THURSDAY 3 DECEMBER 2026",
           font=font(SANS_B, 56), fill=(255, 255, 255))
    d.text((W - 32, 22), "3 DEC 2026", font=font(SANS_B, 22),
           fill=(255, 210, 90), anchor="ra")

    # ---- Hero: Kim in Beijing ----
    d.text((32, 140), "KIM IN BEIJING",
           font=font(SERIF_B, 74), fill=INK)
    sub = ("North Korea's leader makes his first state visit to China in 15 years. "
           "Xi Jinping welcomes him in Beijing and pledges closer ties.")
    ly = 228
    for ln in wrap(d, sub, font(SANS, 27), 660):
        d.text((32, ly), ln, font=font(SANS, 27), fill=(50, 50, 50))
        ly += 34
    # flags on two poles: China (left), North Korea (right)
    d.line([760, 150, 760, 300], fill=INK, width=5)
    d.line([900, 150, 900, 300], fill=INK, width=5)
    draw_flag(d, 764, 152, 128, 84, "china")
    draw_flag(d, 904, 152, 84, 56, "nk")
    d.text((760, 306), "CHINA  •  NORTH KOREA", font=font(SANS_B, 15), fill=GREY)

    # red rule
    d.rectangle([0, 330, W, 338], fill=RED)

    # ---- 2x2 news grid ----
    gx, gy, gw, gh, gap = 24, 356, 476, 222, 20
    panel(d, gx, gy, gw, gh, "UKRAINE", RED,
          "MISSILES HIT KYIV",
          "Russian strikes kill at least 19 and damage the German embassy "
          "in Kyiv.",
          icon_kyiv)
    panel(d, gx + gw + gap, gy, gw, gh, "SPACE", NAVY,
          "CHINA TESTED A SPACE WEAPON",
          "The Pentagon confirms the test as US–China tensions rise.",
          icon_space)
    panel(d, gx, gy + gh + gap, gw, gh, "AT SEA", TEAL,
          "224 FEARED DEAD OFF MAURITANIA",
          "A migrant boat carrying 300 people capsizes off Mauritania.",
          icon_sea)
    panel(d, gx + gw + gap, gy + gh + gap, gw, gh, "MARKETS", GOLD,
          "BUFFETT MOURNED AT 96",
          "Tributes pour in for the Berkshire investor, dead at 96.",
          icon_markets)

    # ---- Also today strip ----
    y0 = 836
    d.rectangle([0, y0, W, y0 + 8], fill=NAVY)
    d.text((32, y0 + 22), "ALSO TODAY", font=font(SANS_B, 24), fill=NAVY)
    items = [
        "US Senate passes Epstein files bill; it now goes to Trump.",
        "India's Lok Sabha passes the Delimitation Bill: 850 seats, 363 votes to 166.",
        "Israel's army demolishes six settler outposts in the West Bank.",
    ]
    ly = y0 + 52
    for it in items:
        d.ellipse([36, ly + 8, 48, ly + 20], fill=RED)
        for ln in wrap(d, it, font(SANS, 22), W - 110):
            d.text((60, ly), ln, font=font(SANS, 22), fill=INK)
            ly += 28
        ly += 4
    d.text((32, H - 30), "All events reported on Thursday 3 December 2026  •  Reuters / BBC / NYT",
           font=font(SANS, 17), fill=GREY)

    img.save("entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
