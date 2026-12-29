# -*- coding: utf-8 -*-
"""
render_graphic.py - גרפיקה מכל סוג, לפי מערכת העיצוב.

  python3 render_graphic.py spec.json [עוד.json ...]    # PNG לכל גודל שב-spec, ליד ה-spec
  python3 render_graphic.py spec.json --html            # משאיר גם את קובץ ה-HTML
  python3 render_graphic.py --kinds                     # הסוגים, הגדלים והשדות

הצבעים מ-design-system/tokens.json, הפונטים והלוגו מ-design-system/assets. השדות מתועדים ב-SKILL.md, ודוגמאות ב-examples/.

כללים שהסקריפט אוכף: בלי קו מפריד ארוך; ביטוי מודגש אחד ביצירה, פחות ממחצית הטקסט שלו; קרדיט לכל צילום;
מקור לכל נתון; בסטורי 250 ריקים למעלה, 340 למטה ו-90 בצדדים; הטקסט מוקטן עד שהוא נכנס, ונעצר במינימום.
"""
import glob, html, json, os, re, shutil, subprocess, sys
from pathlib import Path

from ds import FONTS, ROOT, colors, head_font, label_font



def find_chrome():
    """כרום של המחשב, או הכרומיום של סביבת הענן."""
    names = [os.environ.get("CHROME"), "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
             os.path.expandvars(r"%ProgramFiles%\Google\Chrome\Application\chrome.exe"),
             *sorted(glob.glob("/opt/pw-browsers/chromium-*/chrome-linux*/chrome"), reverse=True),
             *map(shutil.which, ("google-chrome", "chromium", "chromium-browser"))]
    hit = next((n for n in names if n and os.path.exists(n)), None)
    return hit or sys.exit("לא נמצא Google Chrome. להתקין, או להגדיר CHROME עם הנתיב.")


LONG_DASH = (chr(0x2014), chr(0x2013))
DARK, PAPER, LIGHT = "campaign", "campaign-paper", "editorial-light"
THEMES = (DARK, PAPER, "editorial", LIGHT)
STORY, FEED, SQUARE, WIDE, DOC = "1080x1920", "1080x1350", "1080x1080", "1920x1080", "1600x1000"

# סוג: (גודל ברירת מחדל, גדלים אפשריים, ערכה, שדות חובה)
KINDS = {
    "number":    (STORY, (STORY, FEED, SQUARE), DARK, ("number", "title")),
    "quote":     (FEED, (FEED, SQUARE, STORY), DARK, ("title", "speaker")),
    "thumbnail": ("1280x720", ("1280x720",), DARK, ("title",)),
    "share":     ("1200x630", ("1200x630",), PAPER, ("title",)),
    "banner":    ("1200x300", ("1200x300", "600x500", "300x600"), DARK, ("title",)),
    "podcast":   (SQUARE, (SQUARE, FEED, STORY), DARK, ("title", "photo")),
    "cover":     ("1240x1754", ("1240x1754",), PAPER, ("title", "photo")),
    "bilingual": ("1600x900", ("1600x900", SQUARE), PAPER, ("versions",)),
    "chart":     (FEED, (FEED, SQUARE, WIDE), LIGHT, ("title", "points", "source")),
    "heat":      (DOC, (DOC, WIDE), LIGHT, ("title", "columns", "rows", "source")),
    "steps":     (WIDE, (WIDE, FEED), PAPER, ("title", "steps")),
    "flow":      (DOC, (DOC, WIDE), LIGHT, ("title", "columns", "links")),
    "diff":      (DOC, (DOC, FEED), LIGHT, ("title", "text")),
}
STATUS = {"done": "הושלם", "active": "בעבודה", "waiting": "מחכה", "urgent": "דחוף", "open": "בתכנון"}
GLYPH = {
    "open": '<circle cx="8" cy="8" r="6" fill="none" stroke="currentColor" stroke-width="2"/>',
    "active": '<circle cx="8" cy="8" r="6" fill="none" stroke="currentColor" stroke-width="2"/><path d="M8 2a6 6 0 0 1 0 12z" fill="currentColor"/>',
    "waiting": '<circle cx="8" cy="8" r="6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-dasharray="3.4 2.88"/>',
    "urgent": '<path d="M8 1l7 7-7 7-7-7z" fill="currentColor"/>',
    "done": '<circle cx="8" cy="8" r="7" fill="currentColor"/><path d="M4.8 8.2l2.3 2.3 4.2-4.6" fill="none" stroke="var(--bg)" stroke-width="1.8"/>',
}


def strings(v, path=""):
    """כל המחרוזות ב-spec, עם הנתיב שלהן."""
    if isinstance(v, str):
        yield path, v
    elif isinstance(v, dict):
        for k, x in v.items():
            if not k.startswith("_"):
                yield from strings(x, f"{path}.{k}".strip("."))
    elif isinstance(v, list):
        for i, x in enumerate(v):
            yield from strings(x, f"{path}[{i}]")


class G:
    """גרפיקה אחת בגודל אחד."""

    def __init__(self, s, base, W, H):
        self.s, self.base, self.W, self.H = s, base, W, H
        self.kind = s["kind"]
        self.theme = s.get("theme", KINDS[self.kind][2])
        self.c = colors(self.theme)
        self.story = H == 1920
        self.fill = s.get("fill")
        self.dark = bool(self.fill and self.fill != "duo-06") or self.theme in (DARK, "editorial")

    # ---- חלקים
    def t(self, text):
        """טקסט, עם הביטוי המודגש אם הוא בתוכו."""
        out, m = html.escape(str(text or "")), html.escape(self.s.get("mark") or "")
        return out.replace(m, f"<mark>{m}</mark>") if m else out

    def fit(self, text, size, least, cls="", tag="h1", font=None):
        return (f'<{tag} class="fit {font or head_font(text)} {cls}" data-min="{least}" '
                f'style="font-size:{size}px">{self.t(text)}</{tag}>')

    def label(self, key="label"):
        text = self.s.get(key)
        if not text:
            return ""
        on = "on" if not self.s.get("mark") and not self.s.get("cta") else ""
        return f'<p class="lb {label_font(text)} {on}">{html.escape(text)}</p>'

    def logo(self, w):
        shade = "on-dark" if self.dark else "on-light"
        return f'<img class="logo" style="width:{w}px" src="{(ROOT / "design-system/assets/logo" / f"logo-trilingual-{shade}.svg").as_uri()}" alt="">'

    def photo(self, css="", cls=""):
        p = self.s.get("photo")
        if not p:
            return ""
        f = Path(p) if os.path.isabs(p) else self.base / p
        if not f.exists():
            sys.exit(f"הצילום לא נמצא: {f}")
        return f'<div class="ph {cls}" style="background-image:url(\'{f.as_uri()}\');background-position:{html.escape(self.s.get("focus", "50% 50%"))};{css}"></div>'

    def small(self, *keys):
        """שורות קטנות: שם, קרדיט, מקור."""
        rows = [(k, self.s.get(k)) for k in keys]
        return "<div class='sm'>" + "".join(f'<p class="{k}">{html.escape(v)}</p>' for k, v in rows if v) + "</div>"

    def foot(self, *keys, w=160):
        """שורה תחתונה. בסטורי הלוגו למעלה, אלא אם החלק העליון שייך לצילום."""
        up = self.story and not self.s.get("photo")
        return f'<footer>{self.small(*keys)}{"" if up else self.logo(235 if self.story else w)}</footer>'

    def top_logo(self):
        return f'<div class="tl">{self.logo(235)}</div>' if self.story and not self.s.get("photo") else ""

    def status(self, k, text=None):
        if k not in STATUS:
            sys.exit(f"מצב לא מוכר: {k}. מוכרים: {', '.join(STATUS)}")
        var = "ink-faint" if k == "open" else f"status-{k}"
        return (f'<span class="st" style="color:var(--{var})"><svg viewBox="0 0 16 16">{GLYPH[k]}</svg>'
                f'{html.escape(text or STATUS[k])}</span>')

    def over_photo(self, body, foot, share=.62):
        """צילום שנמס לרקע, והטקסט מתחתיו."""
        ph = self.photo(f"inset:0 0 auto;height:{self.H * share:.0f}px", "melt")
        return f'{ph}{self.top_logo()}<div class="box low">{body}</div>{foot}'

    # ---- הסוגים
    def number(self):
        n = str(self.s["number"])
        body = (self.label() + self.fit(n, 430 if self.story else 330, 150, "num one", "b") +
                self.fit(self.s["title"], 86 if self.story else 76, 48, "gap"))
        return self.over_photo(body, self.foot("byline", "credit", "source"), .58)

    def quote(self):
        body = self.label() + self.fit(self.s["title"], 96, 52, "q", font="bold")
        body += f'<p class="spk">{html.escape(self.s["speaker"])}</p>'
        if self.s.get("photo"):
            return self.over_photo(body, self.foot("byline", "credit"), .55)
        return f'{self.top_logo()}<div class="box mid">{body}</div>{self.foot("byline", "source")}'

    def thumbnail(self):
        sub = f'<p class="sub">{self.t(self.s["sub"])}</p>' if self.s.get("sub") else ""
        return (self.photo("inset:0", "shade") +
                f'<div class="box low">{self.label()}{self.fit(self.s["title"], 210, 96, "one")}{sub}</div>' +
                (f'<p class="corner">{html.escape(self.s["credit"])}</p>' if self.s.get("credit") else ""))

    def share(self):
        half = "margin-left:calc(50% + 40px);" if self.s.get("photo") else ""
        return (self.photo("inset:0 50% 0 0") +
                f'<div class="col" style="{half}"><div class="box">{self.label()}{self.fit(self.s["title"], 62, 34, font="bold")}</div>'
                f'{self.foot("byline", "credit", w=140)}</div>')

    def banner(self):
        wide = self.W > self.H * 2
        ph = self.photo("inset:0 66% 0 0" if wide else "inset:0 0 auto;height:46%", "side" if wide else "melt")
        cta = f'<span class="cta">{html.escape(self.s["cta"])}</span>' if self.s.get("cta") else ""
        sub = f'<p class="sub">{self.t(self.s["sub"])}</p>' if self.s.get("sub") else ""
        least = 26 if self.W == 300 else 34
        head = self.label() + self.fit(self.s["title"], 76 if wide else 58, least) + sub
        box = f'<div class="box {"mid" if wide or not ph else "low"}">{head}</div>'
        end = f'<div class="end">{cta}{self.logo(110 if self.W == 300 else 130)}</div>'
        return f'{ph}<div class="{"wide" if wide else "tall"}">{box}{end}</div>'

    def podcast(self):
        body = self.label("show") + self.fit(self.s["title"], 120, 56)
        extra = " · ".join(x for x in (f'פרק {self.s["episode"]}' if self.s.get("episode") else "", self.s.get("guests"), self.s.get("when")) if x)
        body += f'<p class="sub">{html.escape(extra)}</p>' if extra else ""
        return self.over_photo(body, self.foot("credit"), .64)

    def cover(self):
        items = "".join(f'<li><span>{html.escape(x["text"])}</span><span class="soft num">{html.escape(str(x.get("page", "")))}</span></li>' for x in self.s.get("items", []))
        sub = f'<h2 class="bold">{self.t(self.s["sub"])}</h2>' if self.s.get("sub") else ""
        return (f'<div class="cv"><header class="{label_font("המקום הכי חם בגיהנום")}"><span>המקום הכי חם בגיהנום</span><span class="num">{html.escape(self.s.get("date", ""))}</span></header>'
                f'<div class="cvh box">{self.fit(self.s["title"], 260, 110, "one")}</div>{self.photo("position:relative", "cvp")}'
                f'{sub}<ul>{items}</ul>{self.foot("credit")}</div>')

    def bilingual(self):
        cols = ""
        for v in self.s["versions"]:
            lang = v["lang"]
            d = "ltr" if lang == "en" else "rtl"
            cols += (f'<div class="lang box" lang="{lang}" dir="{d}"><p class="tp">{html.escape(v.get("label", ""))}</p>'
                     f'{self.fit(v["title"], 68, 34, font="bold")}<p class="sub">{html.escape(v.get("body", ""))}</p>'
                     f'<p class="by">{html.escape(v.get("byline", ""))}</p></div>')
        return f'<div class="langs {"two" if self.W > self.H else "rows"}">{cols}</div><div class="bl">{self.foot("credit", w=140)}</div>'

    def head(self, size=64):
        sub = f'<p class="sub">{self.t(self.s["sub"])}</p>' if self.s.get("sub") else ""
        top = f'<p class="tp">{html.escape(self.s["label"])}</p>' if self.s.get("label") else ""
        return f'<div class="hd">{top}{self.fit(self.s["title"], size, 38)}{sub}</div>'

    def chart(self):
        pts = self.s["points"]
        if not all(isinstance(p.get("value"), (int, float)) and p["value"] >= 0 for p in pts):
            sys.exit("לכל נקודה בתרשים צריך value מספרי, אפס ומעלה")
        hot, top = self.s.get("highlight"), max(p["value"] for p in pts) or 1
        if hot is not None and [str(p["label"]) for p in pts].count(str(hot)) != 1:
            sys.exit("highlight צריך להיות label של נקודה אחת")
        num = lambda v: f"{v:,}" + self.s.get("suffix", "")
        rows = self.s.get("as") == "bars" or (self.s.get("as") != "columns" and max(len(str(p["label"])) for p in pts) > 7)
        many = len(pts) > 14
        out = ""
        for p in pts:
            on = str(p["label"]) == str(hot)
            pc = p["value"] / top * 100
            val = f'<b class="num">{"<mark>" + num(p["value"]) + "</mark>" if on else num(p["value"])}</b>'
            cls = ("on " if on else "") + ("part" if p.get("partial") else "")
            if rows:
                out += f'<div class="{cls}"><span>{html.escape(str(p["label"]))}</span><div class="tr"><i style="width:{pc:.2f}%"></i></div>{val}</div>'
            else:
                out += f'<div class="{cls}"><div class="tr">{val}<i style="height:{pc:.2f}%"></i></div><span class="num">{html.escape(str(p["label"]))}</span></div>'
        return f'<div class="pg box">{self.head()}<div class="{"bars" if rows else "cols"} {"many" if many else ""}">{out}</div>{self.foot("source", w=130)}</div>'

    def heat(self):
        cols, rows = self.s["columns"], self.s["rows"]
        vals = [v for r in rows for v in r["values"] if v is not None]
        if any(len(r["values"]) != len(cols) for r in rows):
            sys.exit("בכל שורה צריך להיות ערך לכל עמודה. חסר נתון: null")
        top = max(vals) or 1
        out = "<span></span>" + "".join(f'<span class="y num">{html.escape(str(x))}</span>' for x in cols)
        for r in rows:
            out += f'<span class="n">{html.escape(r["label"])}</span>'
            for v in r["values"]:
                k = 0 if v is None else v / top
                ink = "#FFFFFF" if not self.dark and k > .72 else "#141413" if self.dark and k > .5 else "var(--ink)"
                out += (f'<span class="num" style="color:{ink};background:color-mix(in oklab,var(--series-1) {6 + k * 94:.0f}%,var(--surface))">{v:,}</span>'
                        if v is not None else '<span class="soft">חסר</span>')
        return (f'<div class="pg box">{self.head()}<div class="heat" style="grid-template-columns:auto repeat({len(cols)},1fr)">{out}</div>'
                f'{self.foot("source", w=130)}</div>')

    def steps(self):
        out = "".join(f'<div class="{x.get("status", "open")}"><b>{html.escape(x["text"])}</b>{self.status(x.get("status", "open"), x.get("note"))}'
                      f'<small>{html.escape(x.get("who", ""))}</small></div>' for x in self.s["steps"])
        n = len(self.s["steps"])
        grid = f"grid-template-columns:repeat({n if n <= 8 else -(-n // 2)},1fr)" if self.W > self.H else ""
        return f'<div class="pg box">{self.head(96)}<div class="steps {"" if self.W > self.H else "list"}" style="{grid}">{out}</div>{self.foot("source")}</div>'

    def flow(self):
        path, ids, out = set(self.s.get("highlight", [])), [], ""
        for col in self.s["columns"]:
            out += "<div>"
            for n in col:
                ids.append(n["id"])
                note = f'<small>{html.escape(n["note"])}</small>' if n.get("note") else ""
                out += f'<div class="nd {"on" if n["id"] in path else ""}" id="n-{html.escape(n["id"])}"><b>{html.escape(n["text"])}</b>{note}</div>'
            out += "</div>"
        if len(set(ids)) != len(ids) or any(x not in ids for l in self.s["links"] for x in l) or not path <= set(ids):
            sys.exit("ב-flow כל id מופיע פעם אחת, וכל חץ ו-highlight מפנים ל-id קיים")
        links = [[a, b, a in path and b in path] for a, b in self.s["links"]]
        return (f'<div class="pg box">{self.head(56)}<div class="flow"><svg id="fl"></svg>{out}</div>{self.foot("source", w=130)}</div>'
                f'<script id="links" type="application/json">{json.dumps(links).replace("<", "&lt;")}</script>')

    def diff(self):
        """[-נמחק-] ו-{+נוסף+} בתוך הטקסט."""
        s = html.escape(self.s["text"])
        s = re.sub(r"\[-(.+?)-\]", r"<del>\1</del>", s, flags=re.S)
        s = re.sub(r"\{\+(.+?)\+\}", r"<ins>\1</ins>", s, flags=re.S)
        if "<del>" not in s and "<ins>" not in s:
            sys.exit("אין שינוי מסומן. מחיקה: [-טקסט-], תוספת: {+טקסט+}")
        body = "".join(f"<p>{p}</p>" for p in s.split("\n") if p.strip())
        return (f'<div class="pg box">{self.head(56)}<div class="diff fit" data-min="22" style="font-size:46px">{body}</div>'
                f'<p class="key"><del>נמחק</del><ins>נוסף</ins></p>{self.foot("source", w=130)}</div>')

    # ---- העמוד
    def css(self):
        c, f, W, H = dict(self.c), FONTS.as_uri(), self.W, self.H
        if self.fill:
            c.update({"bg": c[self.fill]}, **({"ink": "#141413", "ink-soft": "#141413", "ink-faint": "#141413"} if self.fill == "duo-06"
                                             else {"ink": "#FFFFFF", "ink-soft": "#FFFFFF", "ink-faint": "#FFFFFF"}))
        words = self.dark and not self.fill and self.kind not in ("thumbnail",)
        mark = f"color:{c['marker']}" if words else f"background:{c['marker']};color:#141413;padding:.02em .14em .06em"
        side = 90 if self.story else 28 if W == 300 else 40 if H <= 300 or W == 600 else 56 if H < 800 else 72
        top, low = (250, 340) if self.story else (side, side)
        root = "".join(f"--{k}:{v};" for k, v in c.items())
        face = "".join(f'@font-face{{font-family:{n};font-weight:{w};src:url("{f}/{p}")}}' for n, w, p in (
            ("Shimshon", 400, "NarkissShimshon-Extended.otf"), ("HaMakom", 400, "HaMakom-Regular.ttf"),
            ("Graphik", 400, "graphikhlar-regular.otf"), ("Graphik", 500, "graphikhlar-medium.otf"),
            ("Graphik", 600, "graphikhlar-semibold.otf"), ("Graphik", 700, "graphikhlar-bold.otf")))
        u = {300: 18, 600: 26}.get(W, 24 if H <= 300 else 26 if H < 800 else 30 if W >= 1240 else 34)
        return face + f""":root{{{root}--u:{u}px;--side:{side}px}}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:{W}px;height:{H}px;overflow:hidden;background:var(--bg)}}
.g{{position:relative;width:{W}px;height:{H}px;overflow:hidden;color:var(--ink);font:400 var(--u)/1.4 Graphik;direction:rtl;padding:{top}px {side}px {low}px;display:flex;flex-direction:column;isolation:isolate}}
h1,h2,b{{font-weight:inherit}}h1{{line-height:1.1;text-wrap:balance}}ul{{list-style:none}}small{{font-size:.8em}}
.head{{font-family:Shimshon;font-weight:400}}.bold{{font-family:Graphik;font-weight:700;line-height:1.14}}.label{{font-family:HaMakom;font-weight:400}}.semi{{font-family:Graphik;font-weight:600}}
.num{{font-variant-numeric:tabular-nums}}.soft{{color:var(--ink-soft)}}
mark{{background:none;{mark};-webkit-box-decoration-break:clone;box-decoration-break:clone}}
.box{{flex:1;min-height:0;min-width:0;display:flex;flex-direction:column}}.low{{justify-content:flex-end}}.mid{{justify-content:center}}
.one{{line-height:.94;white-space:nowrap;display:block}}.gap{{margin-top:.4em}}
.lb{{align-self:flex-start;font-size:calc(var(--u)*1.55);line-height:1.15;margin-bottom:.45em;color:var(--ink-soft)}}.lb.semi{{font-size:calc(var(--u)*1.1)}}.lb.on{{{mark}}}
.ph{{position:absolute;z-index:-1;background-size:cover;background-repeat:no-repeat}}
.melt::after,.shade::after,.side::after{{content:"";position:absolute;inset:0 0 -2px}}
.melt::after,.shade::after{{background:linear-gradient(to bottom,transparent calc(var(--t,60%) - {H * .2:.0f}px),color-mix(in srgb,var(--bg) 90%,transparent) calc(var(--t,60%) - {H * .012:.0f}px),var(--bg) calc(var(--t,60%) + {H * .09:.0f}px))}}
.side::after{{background:linear-gradient(to left,var(--bg),transparent 46%)}}
footer{{display:flex;justify-content:space-between;align-items:flex-end;gap:40px;margin-top:calc(var(--u)*1.3);flex:none}}
.sm{{line-height:1.35;color:var(--ink-soft)}}.sm .credit,.sm .source{{font-size:max(.68em,15px);color:var(--ink-faint)}}.logo{{display:block;height:auto;flex:none}}
.tl{{display:flex;justify-content:center;flex:none;margin-bottom:40px}}
.sub{{font-size:calc(var(--u)*1.1);line-height:1.4;margin-top:.7em;color:var(--ink-soft)}}.spk{{margin-top:1.1em;font-weight:600;font-size:calc(var(--u)*1.1)}}
.q{{text-wrap:pretty}}
.cta{{background:var(--action);color:var(--on-action);font-weight:600;border-radius:4px;padding:.62em 1.3em;white-space:nowrap}}
.wide{{flex:1;display:flex;{"padding-left:31%;" if self.s.get("photo") else ""}gap:40px;min-height:0;align-items:stretch}}.tall{{flex:1;display:flex;flex-direction:column;min-height:0}}
.end{{display:flex;justify-content:space-between;align-items:center;gap:20px;margin-top:20px}}.wide .end{{flex-direction:column;align-items:flex-end;margin:0;justify-content:space-between}}
{".tall .end{flex-direction:column;align-items:flex-start}" if W == 300 else ""}
.k-thumbnail .sub{{font-size:44px;font-weight:600;color:var(--ink);line-height:1.25}}.k-thumbnail .lb{{font-size:52px}}.corner{{position:absolute;top:20px;left:24px;font-size:16px;color:#FFFFFF;background:#141413;padding:3px 8px}}
.col{{flex:1;display:flex;flex-direction:column;min-height:0}}
.cv{{flex:1;display:flex;flex-direction:column;min-height:0}}.cv header{{display:flex;justify-content:space-between;font-size:40px}}.cvh{{flex:none;height:290px;justify-content:center}}
.cvp{{z-index:0;flex:1;margin:0 -{side}px}}.cv h2{{font-size:54px;line-height:1.15;margin:40px 0 24px}}.cv li{{display:flex;justify-content:space-between;border-top:2px solid var(--ink);padding:14px 0;font-weight:600;font-size:30px}}.cv li .soft{{font-weight:400}}
.langs{{flex:1;display:grid;min-height:0;gap:0 80px}}.two{{grid-template-columns:repeat({len(self.s.get('versions', [])) or 1},1fr)}}.rows{{gap:44px 0}}.lang{{text-align:start}}.tp{{color:var(--accent);font-weight:600;margin-bottom:.4em}}.lang .by{{margin-top:.8em;color:var(--ink-faint);font-size:.85em}}.lang h1{{text-wrap:pretty;line-height:1.24}}
.pg .hd{{flex:none;margin-bottom:calc(var(--u)*1.4)}}.pg .hd h1{{max-width:22em}}
.cols{{flex:1;display:flex;gap:{'1%' if len(self.s.get('points', [])) > 14 else '2%'};min-height:0}}.cols>div{{flex:1;min-width:0;display:flex;flex-direction:column;text-align:center;color:var(--ink-faint)}}
.tr{{flex:1;min-height:0}}.cols .tr{{display:flex;flex-direction:column;justify-content:flex-end;border-bottom:2px solid var(--ink);padding-top:1.7em}}.cols b{{font-size:.95em;line-height:1.6;white-space:nowrap;align-self:center}}
i{{display:block;background:var(--series-rest);flex:none}}.cols i{{border-radius:3px 3px 0 0;flex:0 1 auto;min-height:1px}}.on i{{background:{'var(--marker)' if self.dark else 'var(--ink)'}}}.on b{{font-weight:700;color:var(--ink)}}
.part i{{background:repeating-linear-gradient(135deg,var(--series-rest) 0 6px,transparent 6px 12px)}}.cols span{{padding-top:.4em;font-size:.8em;white-space:nowrap}}.many{{font-size:{.62 if W < 1200 else .76}em}}
.bars{{flex:1;display:grid;align-content:space-evenly;grid-template-columns:auto 1fr auto;gap:0 24px;min-height:0;align-items:center}}.bars>div{{display:contents}}.bars i{{height:1.25em;border-radius:3px}}.bars b{{text-align:left}}
.heat{{flex:1;display:grid;gap:4px;min-height:0;font-size:max(.68em,17px)}}.heat>span{{display:flex;align-items:center;justify-content:center;min-width:0}}.heat .n{{justify-content:flex-start;white-space:nowrap;padding-left:18px;font-weight:500}}.heat .y{{color:var(--ink-soft);height:1.8em}}
.st{{display:inline-flex;align-items:center;gap:.4em;font-weight:500;font-size:.88em;white-space:nowrap}}.st svg{{width:1.05em;height:1.05em;flex:none;overflow:visible}}
.steps{{display:grid;gap:44px 20px;margin:auto 0}}.steps>div{{border-top:5px solid var(--edge);padding-top:20px;display:flex;flex-direction:column;gap:12px;align-items:flex-start;line-height:1.3;min-width:0}}.steps .done{{border-color:var(--status-done)}}.steps b{{font-weight:600;min-height:2.6em}}.steps small{{color:var(--ink-soft)}}
.list{{gap:0;margin:0;flex:1;align-content:space-evenly}}.list>div{{border-top:2px solid var(--line-strong);display:grid;grid-template-columns:1fr auto;gap:4px 24px;padding:18px 0}}.list b{{min-height:0}}.list small{{grid-column:1/-1}}
.flow{{position:relative;flex:1;display:flex;justify-content:space-between;gap:110px;min-height:0}}.flow>div{{flex:1;display:flex;flex-direction:column;justify-content:space-evenly;gap:20px;min-width:0}}.flow svg{{position:absolute;inset:0;width:100%;height:100%;overflow:visible}}
.nd{{position:relative;background:var(--surface-raised);border:1.5px solid var(--line-strong);border-radius:5px;padding:18px 20px;text-align:center;line-height:1.3}}.nd b{{font-weight:600;display:block;font-size:.86em}}.nd small{{color:var(--ink-faint);font-size:.68em}}.nd.on{{background:var(--bg);border:3px solid var(--series-2)}}
.diff{{flex:1;min-height:0;line-height:1.75}}.diff p+p{{margin-top:.6em}}del{{color:var(--ink-faint);text-decoration:line-through;text-decoration-color:var(--status-urgent);text-decoration-thickness:2px}}ins{{text-decoration:none;background:color-mix(in srgb,var(--status-done) 20%,transparent);box-shadow:0 3px 0 var(--status-done);padding:0 .12em}}.key{{display:flex;gap:28px;font-size:.8em;margin-top:18px}}
"""

    def page(self):
        inner = getattr(self, self.kind)()
        return (f'<!doctype html><html lang="he"><head><meta charset="utf-8"><style>{self.css()}</style></head>'
                f'<body><div class="g k-{self.kind}">{inner}</div><script>{JS}</script></body></html>')


# כל טקסט גדול מתחיל גדול ומוקטן עד שהתיבה שלו לא גולשת. אחר כך מותחים את החצים
JS = """
document.fonts.ready.then(async () => {
  await Promise.all([...document.fonts].map(f => f.load().catch(() => 0)));
  const bad = [];
  for (const box of document.querySelectorAll('.box')) {
    const fs = [...box.querySelectorAll('.fit')], size = e => parseFloat(e.style.fontSize);
    const kids = [...box.children], wide = [...fs, ...box.querySelectorAll('.cols, .heat, .steps')];
    const over = () => {
      const r = box.getBoundingClientRect();
      return kids.some(k => { const q = k.getBoundingClientRect(); return q.top < r.top - 2 || q.bottom > r.bottom + 2; })
        || wide.some(e => e.scrollWidth > e.clientWidth + 2) || [...box.querySelectorAll('.diff, .heat, .steps')].some(e => e.scrollHeight > e.clientHeight + 2);
    };
    while (over()) {
      const e = fs.filter(e => size(e) > +e.dataset.min).sort((a, b) => size(b) / b.dataset.min - size(a) / a.dataset.min)[0];
      if (!e) { bad.push('text'); break; }
      e.style.fontSize = size(e) - 1 + 'px';
    }
  }
  // הצילום נגמר מאחורי תחילת הטקסט, וההצללה מלאה כבר בשורה הראשונה שלו
  const ph = document.querySelector('.melt, .shade'), low = document.querySelector('.low');
  if (ph && low) {
    const t = low.firstElementChild.getBoundingClientRect().top;
    ph.style.setProperty('--t', t + 'px');
    if (ph.classList.contains('melt')) ph.style.height = Math.min(innerHeight, t + innerHeight * .1) + 'px';
  }
  const L = document.getElementById('links');
  if (L) {
    const svg = document.getElementById('fl'), o = svg.getBoundingClientRect(), C = getComputedStyle(document.documentElement);
    svg.innerHTML = JSON.parse(L.textContent).map(([a, b, on]) => {
      const p = document.getElementById('n-' + a).getBoundingClientRect(), q = document.getElementById('n-' + b).getBoundingClientRect();
      const left = q.right <= p.left, x1 = (left ? p.left : p.right) - o.left, x2 = (left ? q.right : q.left) - o.left, d = left ? 1 : -1;
      const y1 = p.top + p.height / 2 - o.top, y2 = q.top + q.height / 2 - o.top, e = x2 + 4 * d;
      if (!left && q.left < p.right) { bad.push('arrow'); return ''; }
      // חץ שמדלג על עמודה עובר בגובה שאין בו תיבה
      const lo = Math.min(x1, x2) + 2, hi = Math.max(x1, x2) - 2;
      const mid = [...document.querySelectorAll('.nd')].map(n => n.getBoundingClientRect()).filter(n => n.left - o.left > lo && n.right - o.left < hi);
      const free = y => mid.every(n => y < n.top - o.top - 6 || y > n.bottom - o.top + 6);
      const m = !mid.length ? (x1 + x2) / 2 : free(y2) ? x1 - 34 * d : free(y1) ? x2 + 34 * d : NaN;
      if (isNaN(m)) { bad.push('cross'); return ''; }
      const col = C.getPropertyValue(on ? '--series-2' : '--edge'), w = on ? 3.5 : 2.5;
      return `<path d="M${x1} ${y1}H${m}V${y2}H${e}M${e + 13 * d} ${y2 - 9}L${e} ${y2}L${e + 13 * d} ${y2 + 9}" fill="none" stroke="${col}" stroke-width="${w}" stroke-linejoin="round"/>`;
    }).join('');
  }
  document.title = bad.length ? 'OVERFLOW ' + bad.join() : 'ok';
});
"""


def check(s):
    k = s.get("kind")
    if k not in KINDS:
        sys.exit(f"kind חייב להיות אחד מ: {', '.join(KINDS)}")
    _, sizes, _, need = KINDS[k]
    miss = [x for x in need if s.get(x) in (None, "", [])]
    if miss:
        sys.exit(f"{k}: חסרים שדות: {', '.join(miss)}. לא ממלאים מניחוש.")
    if s.get("photo") and not s.get("credit"):
        sys.exit("יש צילום בלי credit. מעתיקים את הקרדיט מהמקור.")
    if s.get("theme") and s["theme"] not in THEMES:
        sys.exit(f"theme חייב להיות אחד מ: {', '.join(THEMES)}")
    if s.get("fill") and (not re.fullmatch(r"duo-(0[1-9]|10)", s["fill"]) or s.get("photo")):
        sys.exit("fill הוא duo-01 עד duo-10, ורק בלי צילום")
    texts = [(p, t) for p, t in strings(s) if p not in ("mark", "photo")]
    for p, t in texts:
        if any(d in t for d in LONG_DASH):
            sys.exit(f"בשדה '{p}' יש קו מפריד ארוך. מקף רגיל עם רווחים, או 'עד' בטווח.")
    m = s.get("mark")
    if m:
        hit = [t for p, t in texts if p in ("title", "sub") and m in t]
        if k == "bilingual" or len(hit) != 1 or hit[0].count(m) != 1:
            sys.exit("mark חייב להופיע פעם אחת, מילה במילה, ב-title או ב-sub")
        if len(m) * 2 > len(hit[0]):
            sys.exit("mark ארוך ממחצית הטקסט. מדגישים ביטוי, לא משפט שלם")
        if s.get("highlight"):
            sys.exit("הדגשה אחת ביצירה: mark או highlight, לא שניהם")
    want = s.get("sizes", [KINDS[k][0]])
    for z in want:
        if z not in sizes:
            sys.exit(f"{k}: גודל {z} לא נתמך. אפשר: {', '.join(sizes)}")
    return want


def render(path, keep):
    p = Path(path).resolve()
    s = json.loads(p.read_text(encoding="utf-8"))
    for z in check(s):
        W, H = map(int, z.split("x"))
        hp, png = p.with_name(f"{p.stem}-{z}.html"), p.with_name(f"{p.stem}-{z}.png")
        hp.write_text(G(s, p.parent, W, H).page(), encoding="utf-8")
        base = [find_chrome(), "--headless=new", *(["--no-sandbox"] if hasattr(os, "geteuid") and os.geteuid() == 0 else []), "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                *os.environ.get("CHROME_ARGS", "").split(), f"--window-size={W},{H}", "--virtual-time-budget=4000"]
        dom = subprocess.run([*base, "--dump-dom", hp.as_uri()], check=True, capture_output=True, text=True, encoding="utf-8").stdout
        state = re.search(r"<title>(.*?)</title>", dom)
        if not state or state.group(1) != "ok":
            why = "חץ עובר דרך תיבה: לשנות את סדר התיבות בעמודה" if state and "cross" in state.group(1) else "החצים חוזרים אחורה: לסדר את העמודות מימין לשמאל" if state and "arrow" in state.group(1) else "הטקסט לא נכנס גם בגודל המינימלי. לקצר"
            sys.exit(f"{p.name} {z}: {why}.")
        subprocess.run([*base, f"--screenshot={png}", hp.as_uri()], check=True, capture_output=True)
        if not keep:
            hp.unlink()
        print(png)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if "--kinds" in sys.argv:
        for k, (d, z, th, need) in KINDS.items():
            print(f"{k:10} {', '.join(z)} | {th} | חובה: {', '.join(need)}")
    elif not args:
        sys.exit(__doc__)
    for a in args:
        render(a, "--html" in sys.argv)
