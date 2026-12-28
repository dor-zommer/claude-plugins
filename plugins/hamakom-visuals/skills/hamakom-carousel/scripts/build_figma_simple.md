# ארגז כלים לבניית קרוסלה ב-Figma

> **מימוש ייחוס, לא שבלונה.** הקונספט של כל קרוסלה נקבע מחדש (`../SKILL.md`, שלב 3). הפונקציות הן נקודת פתיחה: משנים אותן, מחליפים אותן או כותבים אחרות.
> הערכים והפונקציות הבסיסיות (`THEMES`, `MARKER`, `rect`, `text`, `image`, `fit`, `shade`, `markWords`, `markStrip`, `logo`, `frame`) יושבים במקום אחד, `../../hamakom-graphic/scripts/build_graphics_page.md`, סעיפים 1 ו-2. מדביקים אותם קודם, עם פתרון הפונטים מ-`../../../design-system/HAMAKOM-DS-2026.md`, ואחריהם את הקוד שכאן.

## לפני הבנייה

- הטקסט של כל שקף מאושר וסופי (שלב 4).
- תמונות מקומיות נבדקו. קרדיט לפי ראשי התיבות בשם קובץ פלאש 90: `CG` חיים גולדברג, `YS` יונתן סינדל, `TN` תומר נויברג, בפורמט `צילום: <שם>/פלאש 90`. קוד לא מוכר: `mdls -name kMDItemDescription -name kMDItemAuthors`.
- `upload_assets` לכל התמונות, בלי `nodeId`, ושומרים את ה-`imageHash` של כל אחת.

## 1. מה שמשותף לשקפים

```javascript
const W = 1080, H = 1350, M = 72, TW = W - 2 * M, BOTTOM = H - M;
const ROW = Math.round(160 / LOGO_AR);               // גובה הלוגו בשורה התחתונה
const TEXT_BOTTOM = BOTTOM - ROW - 36;               // מתחת לזה אין טקסט
const HUE = null;                                    // גוון אחד לכל הקרוסלה: { fill:"duo-NN", text:"duo-NN-text" } בערכי hex, או null
const softHue = () => HUE ? HUE.text : T.inkSoft;

function slide(name, i) { return frame(name, i * 1180, W, H); }
function done(f, nodes) { for (const n of nodes) if (n) f.appendChild(n); figma.currentPage.appendChild(f); return f.id; }
// הדגשה אחת לשקף, או כלום. running: טקסט רץ, ואז הביטוי גם בבולד. על נייר רק הבולד, וההדגשה היא markStrip על שורה.
function mark(t, phrase, running) { if (phrase) markWords(t, phrase, running ? ROLE.bold : null); return t; }
// שורה תחתונה: לוגו בצד שמאל, קרדיט בצד ימין
function footer(credit) {
  const c = credit ? text({ chars:credit, font:ROLE.reg, size:22, color:T.inkFaint, x:M + 200, y:0, w:TW - 200, name:"קרדיט" }) : null;
  if (c) c.y = BOTTOM - c.height;
  return [logo(160, M, BOTTOM - ROW), c];
}
```

## 2. קאבר

תמונה אחת שמחזיקה את הסיפור, תווית ב-#F3EF0C, הכותרת המלאה כאלמנט הכי גדול ושם הכותב/ת. ההצללה מתחילה מעל הטקסט, והצילום נגמר רק במקום שבו היא כבר אטומה.

```javascript
function cover(o) {                                  // o: hash, label, title, byline, credit, mark (רק כשאין label)
  const f = slide("00-cover", 0);
  const foot = footer(o.credit);
  const by = text({ chars:o.byline, font:ROLE.semi, size:32, color:T.inkSoft, x:M, y:0, w:TW, name:"שם הכותב/ת" });
  by.y = BOTTOM - ROW - 30 - by.height;
  const title = text({ chars:o.title, font:headFont(o.title), size:104, color:T.ink, x:M, y:0, w:TW, name:"כותרת" });
  const size = fit(title, { max:108, min:64, lines:5, lh:104 });
  title.y = by.y - 26 - title.height;
  if (!o.label) mark(title, o.mark);
  let label = [];
  if (o.label) {
    const L = { chars:o.label, font:labelFont(o.label), size:50, y:title.y - 90 };
    label = T.dark ? [text({ ...L, color:MARKER, x:M, w:TW, name:"תווית" })] : markStrip({ ...L, right:W - M, pad:16 });
  }
  const top = label.length ? label[0].y : title.y;
  const photo = image({ hash:o.hash, x:0, y:0, w:W, h:Math.min(H, Math.round(top + 0.12 * H + 60)), name:"צילום" });
  return { id:done(f, [photo, shade(W, H, top, 320), ...label, title, by, ...foot]), size };
}
```

## 3. שקף טקסט, ושקף טקסט עם נתון

```javascript
// o: head (הכותרת-מסר של השקף), body, mark (ביטוי אחד מתוך body, או null)
function textSlide(i, o) {
  const f = slide(String(i).padStart(2, "0") + "-text", i);
  let y = M + 40; const nodes = [];
  if (o.head) {
    const h = text({ chars:o.head, font:headFont(o.head), size:84, color:T.ink, x:M, y, w:TW, name:"כותרת" });
    fit(h, { max:84, min:60, lines:3, lh:106 }); nodes.push(h); y += h.height + 44;
  }
  const b = text({ chars:o.body, font:ROLE.reg, size:58, color:T.ink, x:M, y, w:TW, lh:146, name:"טקסט" });
  for (let s = 58; s > 38 && y + b.height > (o.maxY || TEXT_BOTTOM); s -= 1) b.fontSize = s;
  mark(b, o.mark, true); nodes.push(b);
  if (o.extra) nodes.push(...o.extra(y + b.height));
  return done(f, [...nodes, ...footer(null)]);
}
// הנתון בתוך השקף שמדבר עליו: מספר גדול ושורת פירוט. הוא ההדגשה של השקף, ולכן אין הדגשה בטקסט.
function dataSlide(i, o) {                           // o: head, body, number, detail
  return textSlide(i, { ...o, mark:null, maxY:TEXT_BOTTOM - 330, extra(y) {
    const d = text({ chars:o.detail, font:ROLE.semi, size:38, color:T.inkSoft, x:M, y:0, w:TW, lh:130, name:"פירוט" });
    d.y = TEXT_BOTTOM - d.height;
    const n = text({ chars:o.number, font:headFont(o.number), size:220, color:T.dark ? MARKER : T.ink, x:M, y:0, w:TW, name:"מספר" });
    const size = fit(n, { max:220, min:96, lines:1, lh:100 });
    n.y = d.y - 14 - n.height;
    if (T.dark) return [n, d];
    n.remove();                                      // על נייר: פס מאחורי המספר
    return [...markStrip({ chars:o.number, font:headFont(o.number), size, right:W - M, pad:22, y:d.y - 60 - Math.round(size * 1.2), name:"מספר" }), d];
  } });
}
```

## 4. שקף צילום, עם ציטוט או בלעדיו

הצילום כמו שהוא. בלי ציטוט: כיתוב קצר מתחתיו. עם ציטוט: הציטוט על רקע נקי מתחת לצילום, מילה במילה, עם שם הדובר. `serif:true` רק בשקף אחד בקרוסלה.

```javascript
function photoSlide(i, o) {                          // o: hash, caption, credit, quote, speaker, mark, serif, fit
  const f = slide(String(i).padStart(2, "0") + "-photo", i);
  const foot = footer(o.credit); let y = TEXT_BOTTOM; const nodes = [];
  const up = (t, gap) => { t.y = y - t.height; y = t.y - gap; nodes.push(t); };
  if (o.quote) {
    up(text({ chars:o.speaker, font:ROLE.semi, size:34, color:softHue(), x:M, y:0, w:TW, name:"דובר" }), 18);
    const q = text({ chars:o.quote, font:o.serif ? ROLE.mag : headFont(o.quote), size:56, color:T.ink, x:M, y:0, w:TW, name:"ציטוט" });
    fit(q, { max:60, min:44, lines:6, lh:118 }); mark(q, o.mark); up(q, 0);
  } else up(text({ chars:o.caption, font:ROLE.med, size:36, color:T.ink, x:M, y:0, w:TW, lh:130, name:"כיתוב" }), 0);
  const top = y;
  if (o.fit) return done(f, [image({ hash:o.hash, x:M, y:M, w:TW, h:top - M - 40, fit:true, name:"ראיה" }), ...nodes, ...foot]);
  const photo = image({ hash:o.hash, x:0, y:0, w:W, h:Math.min(H, Math.round(top + 0.12 * H + 60)), name:"צילום" });
  return done(f, [photo, shade(W, H, top, 260), ...nodes, ...foot]);
}
```

צילום מסך או מסמך: `fit:true`, הקרדיט "שימוש לפי סעיף 27א׳", והכיתוב אומר מה רואים.

## 5. שקף קול

שורת זהות, רקע מהכתבה, ציטוט מלא עם המסגור שלו, ופואנטה. הבלוק ממלא את השקף: מתחילים גדול ומקטינים עד שהוא נכנס, ואז ממרכזים אנכית.

```javascript
// v: head?, name, tag, body:[...], quote:[...], punch:[...], mark?, serif? - כל המחרוזות מילה במילה מהכתבה
function voiceSlide(i, v) {
  const f = slide(String(i).padStart(2, "0") + "-voice", i), top = M + 20;
  function build(s) {
    const nodes = []; let y = top;
    const add = (chars, font, size, color, lh, gap, w) => { const t = text({ chars, font, size:Math.round(size * s), color, x:M, y, w:w || TW, lh }); nodes.push(t); y += t.height + gap * s; return t; };
    if (v.head) add(v.head, headFont(v.head), 80, T.ink, 106, 28);
    add(v.name, ROLE.semi, 42, T.ink, 120, 6);
    if (v.tag) add(v.tag, ROLE.med, 34, softHue(), 120, 30);
    for (const b of v.body) add(b, ROLE.reg, 40, T.inkSoft, 142, 22);
    const q0 = y; for (const q of v.quote) { const t = add(q, v.serif ? ROLE.mag : headFont(q), 50, T.ink, 122, 14, TW - 32); if (v.mark && q.includes(v.mark)) mark(t, v.mark); }
    nodes.push(rect({ x:W - M - 6, y:q0 + 6, w:6, h:Math.max(1, y - q0 - 20 * s), color:HUE ? HUE.fill : T.inkFaint, name:"פס ציטוט" }));
    y += 24 * s; for (const p of v.punch) add(p, ROLE.semi, 43, T.ink, 138, 12);
    return { nodes, y };
  }
  let s = 1.15, r = build(s);
  while (r.y > TEXT_BOTTOM && s > 0.8) { r.nodes.forEach(n => n.remove()); s -= 0.03; r = build(s); }
  const shift = Math.round((TEXT_BOTTOM - r.y) / 2); if (shift > 0) r.nodes.forEach(n => { n.y += shift; });
  return { id:done(f, [...r.nodes, ...footer(null)]), fits:r.y <= TEXT_BOTTOM };   // fits:false: מקצרים בהשמטה, או מפצלים
}
```

## 6. שקף הסיום

```javascript
function closing(i) {
  const f = slide(String(i).padStart(2, "0") + "-cta", i), lw = 620;
  const c = (chars, font, size, color, y) => text({ chars, font, size, color, x:M, y, w:TW, align:"CENTER" });
  const btn = rect({ x:(W - 440) / 2, y:930, w:440, h:112, color:"#5E7344", name:"כפתור" }); btn.cornerRadius = 3;   // action
  return done(f, [ logo(lw, Math.round((W - lw) / 2), 230),
    c("בלי בעלי הון. בלי פרסומות.", ROLE.med, 44, T.ink, 640), c("בלי בולשיט", labelFont("בלי בולשיט"), 100, T.ink, 712),
    btn, c("לכתבה המלאה", ROLE.bold, 36, "#FFFFFF", 964), c("HA-MAKOM.CO.IL", ROLE.semi, 26, T.inkSoft, 1088) ]);
}
```

הלוגו מופיע כאן פעם אחת, גדול. אין לוגו נוסף בפוטר.

## 7. ניקוי לפני בנייה מחדש

```javascript
const mine = /^(00-cover|\d{2}-(text|photo|voice|cta|video|paragraph|paragraph-image|psdata|data)|evidence-.*|NN-cta)$/;
for (const c of [...figma.currentPage.children]) if (mine.test(c.name || "")) c.remove();
// שם אחר, או תמונה בשם "unnamed N": לא נוגעים. פריים שנערך ביד עורכים פריים-פריים.
```

## 8. אחרי הבנייה

`get_screenshot` על כל השקפים, ובדיקה לפי שלב 6 ב-`../SKILL.md`. מחזירים `fontFallback` ו-`trialCuts`, ומציעים קאפשיין.
