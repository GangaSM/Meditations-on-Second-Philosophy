"""Draw the MoSP mark, the link-preview image and the site icons.

The icons are a gold ring with the M inside. The mark on the MoSP page is
MoSP in Inter with the o drawn as a solid gold disc, on a transparent ground
so it sits on the panel's plum whatever colour profile the browser applies.
Link previews get their own wide image, since sites crop shared images to
about 1.91:1.

Needs Pillow and a TTF of Inter Display SemiBold (Pillow can't read the
.woff2 files the site serves). Run from the repository root:

    python3 _tools/seal.py path/to/InterDisplay-SemiBold.ttf
"""

import math
import re
import sys

from PIL import Image, ImageDraw, ImageFont


def css_colour(name):
    """A colour token from the site's stylesheet, so the images always match it."""
    css = open("assets/css/main.css").read()
    hexcode = re.search(rf"--{name}:\s*#([0-9a-fA-F]{{6}})", css).group(1)
    return tuple(int(hexcode[i:i + 2], 16) for i in (0, 2, 4))


PLUM = css_colour("plum")
GOLD = css_colour("gold")
SS = 4  # draw at 4x and average down (BOX: exact colours, no overshoot at edges)

# The icons' ringed M, in units of the ring's radius. The ring is as heavy as
# the M's stems, so it holds up at favicon size.
RING_WEIGHT, M_CAP = 0.16, 0.82


def draw_m(d, cx, cy, cap, weight=0.2):
    """An M of cap height `cap` centred on (cx, cy): two stems and two
    diagonals meeting at the baseline."""
    w, half = weight * cap, cap * 1.02 / 2
    x0, t, b = cx - half, cy - cap / 2, cy + cap / 2
    slope = (b - t) / (cx - (x0 + w / 2))
    h = w / math.sin(math.atan(slope))  # horizontal thickness of a diagonal
    left_stem = [(x0, t), (x0 + w, t), (x0 + w, b), (x0, b)]
    left_diag = [(x0, t), (x0 + h, t), (cx + h / 2, b), (cx - h / 2, b)]
    for poly in (left_stem, left_diag):
        d.polygon(poly, fill=GOLD)
        d.polygon([(2 * cx - x, y) for x, y in poly], fill=GOLD)


def ringed_m(d, cx, cy, r):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=GOLD, width=round(r * RING_WEIGHT))
    draw_m(d, cx, cy, r * M_CAP)


def icon(px):
    n = 1024 * SS
    im = Image.new("RGB", (n, n), PLUM)
    ringed_m(ImageDraw.Draw(im), n / 2, n / 2, n * 0.40)
    return im.resize((px, px), Image.Resampling.BOX)


def mark(font_path, width):
    """MoSP in Inter, with the o drawn as a solid gold disc at x-height. Each
    letter keeps Inter's own advance, so the spacing is the font's."""
    font = ImageFont.truetype(font_path, 1000 * SS)
    cap = -font.getbbox("H", anchor="ls")[1]
    x_height = -font.getbbox("x", anchor="ls")[1]
    advances = [font.getlength(t) for t in ("M", "o", "SP")]
    m_ink, sp_ink = font.getbbox("M", anchor="ls"), font.getbbox("SP", anchor="ls")
    left = m_ink[0]
    right = advances[0] + advances[1] + sp_ink[2]
    pad = cap * 0.08
    # Drawn as a mask and applied to flat gold, so every pixel is exactly --gold
    # and only the transparency varies along the edges.
    im = Image.new("L", (round(right - left + 2 * pad), round(cap + 2 * pad)), 0)
    d = ImageDraw.Draw(im)
    x, base = pad - left, pad + cap
    d.text((x, base), "M", font=font, fill=255, anchor="ls")
    x += advances[0]
    r, cx, cy = x_height / 2 * 1.04, x + advances[1] / 2, base - x_height / 2
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=255)
    x += advances[1]
    d.text((x, base), "SP", font=font, fill=255, anchor="ls")
    mask = im.resize((width, round(im.height * width / im.width)), Image.Resampling.BOX)
    out = Image.new("RGBA", mask.size, GOLD + (255,))
    out.putalpha(mask)
    return out


def preview(font_path, size=(1200, 630)):
    im = Image.new("RGB", size, PLUM)
    m = mark(font_path, round(size[0] * 0.56))
    im.paste(m, ((size[0] - m.width) // 2, (size[1] - m.height) // 2), m)
    return im


if __name__ == "__main__":
    font_path = sys.argv[1]
    mark(font_path, 1200).save("assets/images/mosp-mark.png", optimize=True)
    preview(font_path).save("assets/images/og-image.png", optimize=True)
    icon(512).save("assets/images/icon-512.png", optimize=True)
    icon(180).save("assets/images/icon-180.png", optimize=True)
    icon(96).save("favicon.png", optimize=True)
