#!/usr/bin/env python3
"""Card kit for the face + collage look (STYLE.md > Cards). Flat, opaque, SF Pro. Pixel sizes are for a
1080x1920 canvas: an element w px wide is added with addOverlay scale = w / 1080.

Every card is drawn on an opaque RGB canvas and gets its rounded mask last, so text edges and fills can never
turn translucent (min alpha inside the card is 255; `opaque()` checks it).

    from cards import *
    section_chip(1, 7, "Google").save("s-1.png")
    python3 cards.py demo <out_dir> [background.jpg]   # renders every component + a composed frame
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

SF = "/System/Library/Fonts/SFNS.ttf"
MONO = "/System/Library/Fonts/SFNSMono.ttf"
DARK, WHITE, INK = (22, 22, 24), (255, 255, 255), (17, 17, 17)
SEC = (178, 178, 186)          # secondary text on DARK (#EBEBF5 at 65 %, flattened)
HAIR = (62, 62, 66)            # 2 px hairline on dark cards
HILITE, SALE, YELLOW = (18, 60, 120), (255, 45, 85), (255, 214, 10)


def font(size, weight="Semibold", path=SF):
    try:
        f = ImageFont.truetype(path, size)
        f.set_variation_by_name(weight)
    except (OSError, ValueError):
        f = ImageFont.load_default(size)
    return f


def text_w(t, f):
    return ImageDraw.Draw(Image.new("RGB", (1, 1))).textlength(t, font=f)


def finish(rgb, radius):
    """Opaque RGB canvas -> RGBA with an anti-aliased rounded mask (4x supersampled)."""
    w, h = rgb.size
    m = Image.new("L", (w * 4, h * 4), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w * 4 - 1, h * 4 - 1), radius * 4, fill=255)
    out = rgb.convert("RGBA")
    out.putalpha(m.resize((w, h), Image.LANCZOS))
    return out


def canvas(w, h, fill=DARK, hairline=True, radius=34):
    im = Image.new("RGB", (w, h), fill)
    if hairline and fill == DARK:
        ImageDraw.Draw(im).rounded_rectangle((0, 0, w - 1, h - 1), radius, outline=HAIR, width=2)
    return im


def opaque(im, inset=None):
    """True when every pixel inside the card (inset by the radius) is fully opaque."""
    w, h = im.size
    i = inset if inset is not None else min(w, h) // 4
    return min(im.getchannel("A").crop((i, i, w - i, h - i)).getdata()) == 255


def pill(text, size=36, light=True, weight="Semibold", padx=34, mono=False):
    f = font(size, weight, MONO if mono else SF)
    h = size + 38
    w = int(text_w(text, f)) + 2 * padx
    im = canvas(w, h, WHITE if light else DARK, radius=h // 2)
    ImageDraw.Draw(im).text((w // 2, h // 2), text, font=f, fill=INK if light else WHITE, anchor="mm")
    return finish(im, h // 2)


def section_chip(i, n, label, size=34):
    """Top-left counter, e.g. '4/7 Student plans'. Place at x = (40 + w/2)/1080, y ~0.095, whole section."""
    f1, f2 = font(size, "Bold"), font(size, "Medium")
    a = f"{i}/{n}"
    h = 72
    w = 34 + int(text_w(a, f1)) + 16 + int(text_w(label, f2)) + 34
    im = canvas(w, h, radius=h // 2)
    d = ImageDraw.Draw(im)
    d.text((34, h // 2), a, font=f1, fill=YELLOW, anchor="lm")
    d.text((34 + int(text_w(a, f1)) + 16, h // 2), label, font=f2, fill=WHITE, anchor="lm")
    return finish(im, h // 2)


def sale_tag(text, size=34):
    """Red sticker for an offer tile corner: '50% OFF', '1 YEAR FREE'."""
    f = font(size, "Heavy")
    w, h = int(text_w(text, f)) + 44, size + 30
    im = Image.new("RGB", (w, h), SALE)
    ImageDraw.Draw(im).text((w // 2, h // 2), text, font=f, fill=WHITE, anchor="mm")
    return finish(im, 14)


def calendar(month="DECEMBER", day="31", w=240):
    """Deadline badge. Big in the centre on the deadline line, then parked top-right for the whole video."""
    h = int(w * 1.0)
    im = Image.new("RGB", (w, h), WHITE)
    d = ImageDraw.Draw(im)
    d.text((w // 2, int(h * .2)), month, font=font(int(w * .13), "Semibold"), fill=(230, 60, 50), anchor="mm")
    d.text((w // 2, int(h * .62)), day, font=font(int(w * .5), "Regular"), fill=INK, anchor="mm")
    return finish(im, int(w * .17))


def logo_tile(logo_path, w=420, h=150, light=False, box=(300, 70)):
    lg = Image.open(logo_path).convert("RGBA")
    bb = lg.getchannel("A").getbbox()
    lg = lg.crop(bb) if bb else lg
    lg.thumbnail(box, Image.LANCZOS)
    im = canvas(w, h, WHITE if light else DARK, radius=30)
    im.paste(lg, ((w - lg.size[0]) // 2, (h - lg.size[1]) // 2), lg)
    return finish(im, 30)


def text_tile(text, w=420, h=150, size=56, light=False):
    im = canvas(w, h, WHITE if light else DARK, radius=30)
    ImageDraw.Draw(im).text((w // 2, h // 2), text, font=font(size, "Semibold"), fill=INK if light else WHITE, anchor="mm")
    return finish(im, 30)


def screenshot(path, width=880, crop=None, radius=22):
    """A real page, whole, not cropped into giant text. crop=(l,t,r,b) only to drop banners or black bands."""
    im = Image.open(path).convert("RGB")
    if crop:
        im = im.crop(crop)
    im = im.resize((width, round(im.size[1] * width / im.size[0])), Image.LANCZOS)
    return finish(im, radius)


def price_box(rows, title="student price", w=860, logo_path=None):
    """rows = [(label, was, now, unit)], e.g. [("Europe", "€21.99", "€5.49", "/mo")]. Real price struck through."""
    rh, top = 96, 110
    h = top + len(rows) * (rh + 14) + 26
    im = canvas(w, h, radius=36)
    d = ImageDraw.Draw(im)
    x = 40
    if logo_path:
        lg = Image.open(logo_path).convert("RGBA")
        lg.thumbnail((150, 46), Image.LANCZOS)
        im.paste(lg, (x, 30), lg)
        x += lg.size[0] + 18
    d.text((x, 53), title, font=font(32, "Medium"), fill=SEC, anchor="lm")
    for i, (label, was, now, unit) in enumerate(rows):
        y0 = top + i * (rh + 14)
        d.rounded_rectangle((26, y0, w - 26, y0 + rh), 22, fill=WHITE)
        cy = y0 + rh // 2
        d.text((60, cy), label, font=font(32, "Medium"), fill=INK, anchor="lm")
        fu, fn, fw = font(26, "Regular"), font(54, "Semibold"), font(30, "Regular")
        xr = w - 60
        d.text((xr, cy + 6), unit, font=fu, fill=(140, 140, 146), anchor="rm")
        xr -= int(text_w(unit, fu)) + 14
        d.text((xr, cy), now, font=fn, fill=INK, anchor="rm")
        xr -= int(text_w(now, fn)) + 24
        d.text((xr, cy), was, font=fw, fill=SALE, anchor="rm")
        ww = int(text_w(was, fw))
        d.line((xr - ww - 2, cy, xr + 2, cy), fill=SALE, width=3)
    return finish(im, 36)


def compare_table(cols, rows, highlight=0):
    """cols = model names, rows = [(metric, v1, v2, ...)]. One solid highlighted column, nothing translucent."""
    LW, CW, RH, HH, P = 230, 220, 76, 80, 34
    w = P * 2 + LW + CW * len(cols)
    h = P + HH + RH * len(rows) + P - 10
    im = canvas(w, h)
    d = ImageDraw.Draw(im)
    gx = P + LW
    hx = gx + highlight * CW
    d.rounded_rectangle((hx + 6, 14, hx + CW - 6, h - 14), 22, fill=HILITE)
    for i, c in enumerate(cols):
        on = i == highlight
        d.text((gx + i * CW + CW // 2, P + HH // 2 - 4), c, font=font(27, "Semibold" if on else "Medium"),
               fill=WHITE if on else SEC, anchor="mm")
    for r, row in enumerate(rows):
        y = P + HH + r * RH + RH // 2 - 4
        for x0, x1 in [(P, hx + 4), (hx + CW - 4, w - P)]:
            d.line([(x0, y - RH // 2), (x1, y - RH // 2)], fill=(58, 58, 62), width=2)
        d.text((P, y), row[0], font=font(30, "Regular"), fill=SEC, anchor="lm")
        for i, v in enumerate(row[1:]):
            on = i == highlight
            d.text((gx + i * CW + CW // 2, y), v, font=font(44 if on else 38, "Semibold" if on else "Regular"),
                   fill=WHITE if on else SEC, anchor="mm")
    return finish(im, 34)


def counter(value, caption="in free AI credits", w=620, h=240):
    """One frame of a roll-up counter. Render 0 -> round target in ~6 steps of 0.1 s."""
    im = canvas(w, h, radius=40)
    d = ImageDraw.Draw(im)
    d.text((w // 2, 108), f"${value:,}", font=font(132, "Semibold"), fill=WHITE, anchor="mm")
    d.text((w // 2, 200), caption, font=font(34, "Regular"), fill=SEC, anchor="mm")
    return finish(im, 40)


def demo(out, bg=None):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    parts = {
        "section-chip": section_chip(4, 7, "Student plans"),
        "sale-tag": sale_tag("50% OFF"),
        "calendar": calendar(),
        "pill-light": pill("Free or discounted for students"),
        "pill-dark": pill("+ 400 GB Drive", light=False),
        "text-tile": text_tile("Lovable"),
        "price-box": price_box([("Europe", "€21.99", "€5.49", "/mo"), ("India", "₹1,950", "₹489", "/mo")],
                               "AI Pro · student price"),
        "compare-table": compare_table(["Model A", "Model B", "Model C"],
                                       [("Index", "61", "59", "57"), ("Bench", "70.9%", "70.1%", "66.1%")]),
        "counter": counter(5000),
    }
    for k, im in parts.items():
        im.save(out / f"{k}.png")
        print(f"{k:14s} {im.size[0]}x{im.size[1]}  scale={im.size[0] / 1080:.4f}  opaque={opaque(im)}")
    frame = Image.open(bg).convert("RGBA").resize((1080, 1920)) if bg else Image.new("RGBA", (1080, 1920), (120, 90, 60, 255))
    chip = parts["section-chip"]
    frame.alpha_composite(chip, (40, 182 - chip.size[1] // 2))
    cal = calendar(w=120)
    frame.alpha_composite(cal, (1080 - 64 - cal.size[0], 122))
    pb = parts["price-box"]
    frame.alpha_composite(pb, ((1080 - pb.size[0]) // 2, 300))
    tag = parts["sale-tag"]
    frame.alpha_composite(tag, ((1080 - pb.size[0]) // 2 + 30, 300 - tag.size[1] // 2))
    frame.convert("RGB").save(out / "frame.jpg", quality=90)
    print("frame", out / "frame.jpg")


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "demo":
        demo(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
    else:
        print(__doc__)
