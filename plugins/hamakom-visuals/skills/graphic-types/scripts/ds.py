# -*- coding: utf-8 -*-
"""
מערכת העיצוב לסקריפטים: צבעים מ-design-system/tokens.json, ובחירת פונט לפי התווים שיש בקובץ עצמו.
בלי תלויות. הכללים עצמם ב-design-system/README.md.
"""
import json, struct
from functools import lru_cache
from pathlib import Path


def _root():
    for p in Path(__file__).resolve().parents:
        if (p / "design-system" / "tokens.json").exists():
            return p
    raise SystemExit("לא נמצאה תיקיית design-system בפלאגין")


ROOT = _root()
FONTS = ROOT / "design-system" / "assets" / "fonts"
HEAD, LABEL = FONTS / "NarkissShimshon-Extended.otf", FONTS / "HaMakom-Regular.ttf"


@lru_cache(None)
def colors(theme="campaign"):
    """כל הטוקנים בערכה אחת, כ-hex. טוקן בלי ערך לערכה מקבל את הערך של campaign."""
    data = json.loads((ROOT / "design-system" / "tokens.json").read_text(encoding="utf-8"))
    pick = lambda v: v if isinstance(v, str) else v.get(theme, v["campaign"])
    return {t["name"]: pick(t["value"]).upper() for t in data["color"]["tokens"]}


def rgb(hex_):
    return tuple(int(hex_[i:i + 2], 16) for i in (1, 3, 5))


@lru_cache(None)
def charset(path):
    """התווים שיש בקובץ TTF או OTF, מתוך טבלת cmap (פורמטים 4 ו-12)."""
    b = Path(path).read_bytes()
    tables = {b[12 + 16 * i:16 + 16 * i]: struct.unpack(">L", b[20 + 16 * i:24 + 16 * i])[0]
              for i in range(struct.unpack(">H", b[4:6])[0])}
    base, out = tables[b"cmap"], set()
    for i in range(struct.unpack(">H", b[base + 2:base + 4])[0]):
        o = base + struct.unpack(">L", b[base + 8 + 8 * i:base + 12 + 8 * i])[0]
        fmt = struct.unpack(">H", b[o:o + 2])[0]
        if fmt == 12:
            for g in range(struct.unpack(">L", b[o + 12:o + 16])[0]):
                a, z, gid = struct.unpack(">LLL", b[o + 16 + 12 * g:o + 28 + 12 * g])
                out.update(c for c in range(a, z + 1) if gid + c - a)
        elif fmt == 4:
            n = struct.unpack(">H", b[o + 6:o + 8])[0] // 2
            u = lambda at, k=">H": struct.unpack(k, b[at:at + 2])[0]
            for s in range(n):
                end, start = u(o + 14 + 2 * s), u(o + 16 + 2 * n + 2 * s)
                delta, ro_at = u(o + 16 + 4 * n + 2 * s), o + 16 + 6 * n + 2 * s
                ro = u(ro_at)
                for c in range(start, min(end, 0xFFFE) + 1):
                    gid = (c + delta) & 0xFFFF if not ro else u(ro_at + ro + 2 * (c - start))
                    if gid:
                        out.add(c)
    return out


def covers(path, s):
    have = charset(path)
    return all(ord(ch) in have or ch in "\n " for ch in str(s))


def head_font(s):
    """כותרת, ציטוט או מספר גדול: נרקיס שמשון, ואם חסר בו תו, Graphik 700 לכל המחרוזת."""
    return "head" if covers(HEAD, s) else "bold"


def label_font(s):
    """תווית או ביטוי קצר: HaMakom, רק עד ארבע מילים ורק כשכל התווים בקובץ. אחרת Graphik 600."""
    return "label" if len(str(s).split()) <= 4 and covers(LABEL, s) else "semi"
