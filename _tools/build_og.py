# -*- coding: utf-8 -*-
"""Build the per-page Open Graph cards (1200x630) from OG_CARDS in content.py.

Run from the repository root after editing content.py:
    python3 _tools/build_og.py

Cards go to assets/img/og/<file>.jpg. The home page, 404 and privacy keep the
generic card at assets/img/og-1200x630.jpg as their fallback.
Everything is drawn at 2x and scaled down, so edges and type stay clean.
"""

import os
import sys

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import OG_CARDS  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "assets", "img", "og")

W, H = 1200, 630
SS = 2  # supersampling factor

NAVY = (11, 20, 40)
CYAN = (33, 212, 253)
WHITE = (255, 255, 255)
SUB = (185, 198, 218)
SOFT = (156, 210, 255)

FONT_DIR = "/usr/share/fonts/truetype/noto"
BOLD = os.path.join(FONT_DIR, "NotoSans-Bold.ttf")
SEMI = os.path.join(FONT_DIR, "NotoSans-SemiBold.ttf")
REG = os.path.join(FONT_DIR, "NotoSans-Regular.ttf")


def font(path, size):
    return ImageFont.truetype(path, size * SS)


def wrap(draw, text, f, max_w):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=f) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def tracked(draw, xy, text, f, fill, extra):
    """Draw uppercase text with a little letter spacing (the eyebrow label)."""
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=f, fill=fill)
        x += draw.textlength(ch, font=f) + extra


def shield(draw, x, y, size):
    """The site's shield-and-tick mark, drawn from the same outline as the SVG."""
    s = size / 64.0
    pts = [(32, 12), (46, 18), (46, 30), (40.5, 43), (32, 52),
           (23.5, 43), (18, 30), (18, 18)]
    draw.polygon([(x + px * s, y + py * s) for px, py in pts], outline=CYAN, width=int(4 * s))
    tick = [(24.5, 31.5), (29.7, 36.9), (39.5, 26.3)]
    draw.line([(x + px * s, y + py * s) for px, py in tick], fill=WHITE,
              width=int(4 * s), joint="curve")


def card(eyebrow, title, subtitle):
    img = Image.new("RGB", (W * SS, H * SS), NAVY)
    d = ImageDraw.Draw(img)

    # top accent bar
    d.rectangle([0, 0, W * SS, 8 * SS], fill=CYAN)

    # brand row
    shield(d, 80 * SS, 58 * SS, 82 * SS)
    d.text((184 * SS, 76 * SS), "Nischaya Cyber Guardians", font=font(SEMI, 30), fill=SOFT)

    # type sizes, shrinking the title until it fits two lines
    tf = font(BOLD, 68)
    lines = wrap(d, title, tf, 1030 * SS)
    if len(lines) > 2:
        tf = font(BOLD, 58)
        lines = wrap(d, title, tf, 1030 * SS)
    sf = font(REG, 32)
    sublines = wrap(d, subtitle, sf, 1030 * SS)[:2]

    # the text block is centred between the brand row and the footer line, so a
    # one-line title does not leave a hole in the middle of the card
    eb_h, gap_eb, gap_ts = 31, 24, 16
    title_lh = int(tf.size / SS * 1.16) * SS
    sub_lh = int(sf.size / SS * 1.34) * SS
    block = (eb_h + gap_eb) * SS + title_lh * len(lines) + gap_ts * SS + sub_lh * len(sublines)
    top, bottom = 168 * SS, 528 * SS
    y = top + max(0, (bottom - top - block) // 2)

    tracked(d, (82 * SS, y), eyebrow, font(BOLD, 22), CYAN, 3.2 * SS)
    y += (eb_h + gap_eb) * SS
    for line in lines:
        d.text((80 * SS, y), line, font=tf, fill=WHITE)
        y += title_lh
    y += gap_ts * SS
    for line in sublines:
        d.text((80 * SS, y), line, font=sf, fill=SUB)
        y += sub_lh

    # footer line: domain, dot, helpline, spaced from measured widths
    f_semi, f_reg = font(SEMI, 26), font(REG, 26)
    x = 80 * SS
    d.text((x, 552 * SS), "cybernischaya.github.io", font=f_semi, fill=SOFT)
    x += d.textlength("cybernischaya.github.io", font=f_semi) + 16 * SS
    d.text((x, 552 * SS), "\u00b7", font=f_reg, fill=SUB)
    x += d.textlength("\u00b7", font=f_reg) + 16 * SS
    d.text((x, 552 * SS), "1930 helpline", font=f_semi, fill=SOFT)

    return img.resize((W, H), Image.LANCZOS)


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    total = 0
    for path, (eyebrow, title, subtitle, name) in sorted(OG_CARDS.items()):
        img = card(eyebrow, title, subtitle)
        out = os.path.join(OUT_DIR, name)
        img.save(out, "JPEG", quality=82, optimize=True, progressive=True)
        size = os.path.getsize(out)
        total += size
        print("wrote %-26s %-46s %5.1f KB" % (name, title[:46], size / 1024.0))
    print("19 cards, %.1f KB total" % (total / 1024.0) if len(OG_CARDS) == 19
          else "%d cards, %.1f KB total" % (len(OG_CARDS), total / 1024.0))


if __name__ == "__main__":
    main()
