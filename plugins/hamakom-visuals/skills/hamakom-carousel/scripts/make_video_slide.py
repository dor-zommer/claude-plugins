# -*- coding: utf-8 -*-
"""שקף וידאו לקרוסלה: חלון מקליפ -> MP4 בגודל שאר השקפים, עם לוגו וקרדיט.

  python3 make_video_slide.py IN.mp4 OUT.mp4 --start 12.5 --dur 20 \
      --credit "תיעוד: בצלם" [--mode fill|fit] [--bg bg|paper] [--mute] \
      [--logo bottom|top|none] [--size 1080x1350|1080x1920] [--crop W:H:X:Y]

- fill: ממלא את הפריים וחותך עודפים (ברירת מחדל). fit: כל הפריים נראה, והשאר ברקע
  של הערכה `campaign` (--bg bg) או `campaign-paper` (--bg paper), לצילומי מסך מוקלטים,
  למסמכים ולוידאו אנכי צר.
- הצבעים נקראים מ-design-system/tokens.json. הלוגו נטען מהקובץ ולא נצבע בקוד.
- הלוגו בפוסט: פינה שמאלית תחתונה, רוחב 160, שוליים 72. `--logo top` מעביר אותו לפינה
  העליונה, כשהוא מתנגש בלוגו של המקור. בסטורי: מרכז עליון, רוחב 235, 250 מהקצה.
- הקרדיט ב-Graphik 400 עם libraqm (עברית מימין לשמאל). בפוסט הוא על שורת הלוגו,
  בסטורי מעל 340 הפיקסלים התחתונים, שבהם אין טקסט.
- פלט: OUT.mp4 (H.264 yuv420p, 30fps, faststart) + OUT.poster.jpg לשקף הממלא את
  מקומו ב-Figma.
דורש: ffmpeg, PIL עם raqm, cairosvg, numpy.
"""
import argparse, json, os, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont, features

HERE = os.path.dirname(os.path.abspath(__file__))
DS = os.path.normpath(f"{HERE}/../../../design-system")
LOGO_ON_DARK = f"{DS}/assets/logo/logo-trilingual-on-dark.svg"
LOGO_ON_LIGHT = f"{DS}/assets/logo/logo-trilingual-on-light.svg"
F_REG = f"{DS}/assets/fonts/graphikhlar-regular.otf"


def token(name, theme="campaign"):
    """ערך של טוקן ממערכת העיצוב. טוקן בלי ערך לערכה מקבל את הערך של campaign."""
    with open(f"{DS}/tokens.json", encoding="utf-8") as fh:
        v = next(t["value"] for t in json.load(fh)["color"]["tokens"] if t["name"] == name)
    h = v if isinstance(v, str) else v.get(theme, v["campaign"])
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


THEME = {"bg": "campaign", "paper": "campaign-paper"}


def logo(width, svg, tmp):
    import cairosvg
    raw = f"{tmp}/logo.png"
    cairosvg.svg2png(url=svg, write_to=raw, output_width=width * 4)
    im = Image.open(raw).convert("RGBA")
    return im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)


def overlay(a, W, H, tmp):
    story = H >= 1900
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dark = a.mode == "fill" or a.bg == "bg"
    bg = token("bg")
    # על צילום נע הקרדיט ב-ink-soft, ועל רקע נקי ב-ink-faint
    credit_ink = token("ink-soft") if a.mode == "fill" else token("ink-faint", THEME[a.bg])
    margin = 90 if story else 72
    lg = None
    if a.logo != "none":
        lg = logo(235 if story else 160, LOGO_ON_DARK if dark else LOGO_ON_LIGHT, tmp)
    if lg is not None:
        if story:
            pos = ((W - lg.width) // 2, 250)
        else:
            pos = (margin, margin if a.logo == "top" else H - margin - lg.height)
    # שורת הקרדיט: סטורי - מעל 340 התחתונים; פוסט - בשורת הלוגו
    f = ImageFont.truetype(F_REG, 22, layout_engine=ImageFont.Layout.RAQM)
    credit_y = (H - 340 - 4) if story else (H - margin)
    if a.mode == "fill":  # הצללה בתחתית, מתחת לקרדיט
        g = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        px = g.load()
        y0 = max(0, credit_y - 260)       # 88 אחוז כבר מעל הקרדיט ומעל הלוגו
        for y in range(y0, H):
            al = int(225 * min(1.0, (y - y0) / 190) ** 1.2)
            for x in range(W):
                px[x, y] = (*bg, al)
        img = Image.alpha_composite(img, g)
    if lg is not None:
        img.alpha_composite(lg, pos)
    d = ImageDraw.Draw(img)
    if a.credit:
        d.text((W - margin, credit_y), a.credit, font=f, fill=(*credit_ink, 255), anchor="rs", direction="rtl")
    p = f"{tmp}/overlay.png"
    img.save(p)
    return p


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inp"); ap.add_argument("out")
    ap.add_argument("--start", type=float, default=0); ap.add_argument("--dur", type=float)
    ap.add_argument("--credit", default="")
    ap.add_argument("--mode", choices=["fill", "fit"], default="fill")
    ap.add_argument("--bg", choices=["bg", "paper"], default="bg")
    ap.add_argument("--logo", choices=["bottom", "top", "none"], default="bottom")
    ap.add_argument("--mute", action="store_true")
    ap.add_argument("--size", default="1080x1350")
    ap.add_argument("--crop", default="", help="W:H:X:Y בפיקסלי המקור, לפני ההתאמה - למשל להוציא כותרת שצרובה בווידאו של כלי תקשורת אחר. לא חותכים לוגו/קרדיט של המקור")
    a = ap.parse_args()
    assert features.check("raqm"), "PIL בלי libraqm - הקרדיט העברי ייצא הפוך"
    W, H = map(int, a.size.split("x"))
    with tempfile.TemporaryDirectory() as tmp:
        ov = overlay(a, W, H, tmp)
        pre = f"crop={a.crop}," if a.crop else ""
        if a.mode == "fill":
            v = pre + f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}"
        else:
            bg = "0x%02X%02X%02X" % token("bg", THEME[a.bg])
            v = pre + f"scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:color={bg}"
        cmd = ["ffmpeg", "-y", "-v", "error", "-ss", str(a.start)]
        if a.dur: cmd += ["-t", str(a.dur)]
        cmd += ["-i", a.inp, "-i", ov, "-filter_complex",
                f"[0:v]{v},setsar=1,fps=30[b];[b][1:v]overlay=0:0,format=yuv420p[v]",
                "-map", "[v]", "-c:v", "libx264", "-crf", "18", "-preset", "slow", "-movflags", "+faststart"]
        cmd += ["-an"] if a.mute else ["-map", "0:a?", "-c:a", "aac", "-b:a", "160k"]
        subprocess.run(cmd + [a.out], check=True, stdin=subprocess.DEVNULL)
    poster = os.path.splitext(a.out)[0] + ".poster.jpg"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", "1", "-i", a.out, "-frames:v", "1", "-q:v", "2", poster],
                   check=True, stdin=subprocess.DEVNULL)
    print("wrote", a.out, "+", poster)


if __name__ == "__main__":
    main()
