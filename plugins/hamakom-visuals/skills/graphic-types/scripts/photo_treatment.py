#!/usr/bin/env python3
"""טיפול בצילום לפני שהוא נכנס לגרפיקה, בצבעי מערכת העיצוב.

  photo_treatment.py in.jpg out.png pixels --box 0.30,0.08,0.62,0.55     # פנים: שמאל,למעלה,ימין,למטה, כחלק מהתמונה
  photo_treatment.py in.jpg out.png stencil --hue "#788A5C"
  photo_treatment.py in.jpg out.png duotone --hue "#4A6A8C"
  photo_treatment.py in.jpg out.png dots | riso | scan

pixels: אפשר כמה --box. הפרטים נמחקים באמת, ולא ניתן לשחזר אותם מהקובץ שנוצר. הקובץ נשמר בלי נתוני צילום.
"""
import argparse
import sys
import numpy as np
from PIL import Image, ImageFilter, ImageOps

DARK, PAPER = "#0E0D0B", "#F3EFE9"
rgb = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)


def gray(im):
    return np.asarray(ImageOps.autocontrast(im.convert("L"), cutoff=1), float) / 255


def mix(a, b, k):
    return rgb(a) + (rgb(b) - rgb(a)) * k[..., None]


def out(a):
    return Image.fromarray(np.clip(a, 0, 255).astype("uint8"))


def pixels(im, boxes, blocks):
    if not boxes:
        sys.exit("pixels: חסר --box. מסמנים את כל הפנים, כולל אוזניים, שיער וסימן מזהה")
    if not 3 <= blocks <= 7:
        sys.exit("--blocks: בין 3 ל-7. יותר מזה משאיר פרטים מזהים")
    for b in boxes:
        l, t, r, d = (float(v) for v in b.split(","))
        if not (0 <= l < r <= 1 and 0 <= t < d <= 1):
            sys.exit(f"--box {b}: ארבעה מספרים בין 0 ל-1, שמאל,למעלה,ימין,למטה")
        box = (int(l * im.width), int(t * im.height), int(np.ceil(r * im.width)), int(np.ceil(d * im.height)))
        part = im.crop(box); size = max(1, min(part.size) / blocks)
        small = part.resize((max(1, round(part.width / size)), max(1, round(part.height / size))), Image.BOX)
        small = small.quantize(12, dither=Image.Dither.NONE).convert("RGB")
        im.paste(small.resize(part.size, Image.NEAREST), box)
    return im


def halftone(g, cell, angle=0.0):
    """מסכה 0/1: נקודות שגדלות ככל שהתמונה כהה."""
    h, w = g.shape; yy, xx = np.mgrid[0:h, 0:w]; a = np.deg2rad(angle)
    u, v = (xx * np.cos(a) + yy * np.sin(a)) / cell, (yy * np.cos(a) - xx * np.sin(a)) / cell
    d = np.hypot(u - np.floor(u) - .5, v - np.floor(v) - .5)
    soft = np.asarray(Image.fromarray((g * 255).astype("uint8")).filter(ImageFilter.BoxBlur(cell / 2)), float) / 255
    return np.clip((np.sqrt(np.clip(1 - soft, 0, 1)) * .74 - d) * cell / 1.5 + .5, 0, 1)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("src"); p.add_argument("dst")
    p.add_argument("kind", choices=["pixels", "stencil", "duotone", "dots", "riso", "scan"])
    p.add_argument("--hue", default="#4A6A8C"); p.add_argument("--box", action="append"); p.add_argument("--blocks", type=int, default=6)
    p.add_argument("--level", type=float, default=.5, help="stencil: הסף, 0 עד 1")
    a = p.parse_args()
    im = ImageOps.exif_transpose(Image.open(a.src)).convert("RGB")
    if a.kind == "pixels":
        res = pixels(im, a.box, a.blocks)
    else:
        if max(im.size) > 2400:
            im.thumbnail((2400, 2400))
        g = gray(im); cell = max(8, im.width / 110); rng = np.random.default_rng(7)
        if a.kind == "duotone":
            res = out(mix(DARK, a.hue, np.clip(g * 1.15, 0, 1)) + rng.normal(0, 14, g.shape)[..., None])
        elif a.kind == "stencil":
            s = np.asarray(Image.fromarray((g * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(im.width / 260)), float) / 255
            res = out(mix(DARK, a.hue, (s > a.level).astype(float)))
        elif a.kind == "dots":
            res = out(mix(PAPER, "#141413", halftone(g, cell, 45)))
        elif a.kind == "scan":
            rows = (np.arange(im.height) // max(2, im.height // 270)) % 2
            res = out(mix(DARK, a.hue, np.clip(g * 1.2, 0, 1) * np.where(rows, 1, .35)[:, None]))
        else:
            one, two = halftone(np.clip(g * 1.15, 0, 1), cell, 15), halftone(np.clip(g * 1.7, 0, 1), cell, 75)
            two = np.roll(two, (6, 6), (0, 1))
            base = np.broadcast_to(rgb(PAPER) / 255, g.shape + (3,))
            ink = lambda b, h, m: b * (1 - m[..., None] * (1 - rgb(h) / 255))
            res = out(ink(ink(base, "#D97757", one), "#5E4476", two) * 255)
    clean = Image.new("RGB", res.size); clean.paste(res)      # בלי EXIF, מיקום ותמונה ממוזערת מקורית
    clean.save(a.dst, quality=95)
    print(a.dst, clean.size)


if __name__ == "__main__":
    main()
