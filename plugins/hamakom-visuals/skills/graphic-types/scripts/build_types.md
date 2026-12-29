# תבניות Figma לכל סוגי הגרפיקה

> הכללים והבחירה בין הסוגים ב-`../SKILL.md`. הפונקציות והערכים (`THEMES`, `text`, `image`, `fit`, `shade`, `markWords`, `markStrip`, `logo`, `frame`) יושבים ב-`../../hamakom-graphic/scripts/build_graphics_page.md`, סעיפים 1 ו-2, ופתרון הפונטים ב-`../../../design-system/HAMAKOM-DS-2026.md`.
> קריאת `use_figma` אחת לכל סוג: סעיף 1, הפונטים, סעיף 2, סעיף 0 שכאן, הקטע של הסוג, ובסוף סעיף "בדיקות". חובה פרמטר `description`.
> התבנית היא נקודת פתיחה. אחרי שהיא על הקנבס מזיזים, מגדילים וחותכים לפי הסיפור: הכול טקסט חי ושכבות עם שם.

## 0. בסיס משותף

`T` נבחר לפי הסוג: `campaign` לכרטיסים, `campaign-paper` לשער, לשלבים, לשפות ולשיתוף, `editorial-light` לתרשים, למפת חום, לזרימה ולהשוואה. בסעיף 1 מוסיפים ל-`THEMES` את השורה הזאת, אם צריך:
`"editorial-light": { bg:"#FFFFFF", ink:"#141413", inkSoft:"#5C594F", inkFaint:"#63625B", dark:false, logo:"logo-trilingual-on-light.svg" }`

```javascript
const X = T.dark
  ? { surface:"#1C1C17", raised:"#22221C", line:"#3A3A32", edge:"#5C594F", rest:"#5C594F", s1:"#D97757", s2:"#8FAED0", accent:"#D97757", done:"#A9B98E", active:"#8FAED0", waiting:"#E3C766", urgent:"#B0362A" }
  : { surface:"#F3F1EA", raised:"#EBE8E0", line:"#CFC8BA", edge:"#B5B2A8", rest:"#B5B2A8", s1:"#C2562F", s2:"#4A6A8C", accent:"#B14C28", done:"#4F5E38", active:"#446486", waiting:"#7E5C00", urgent:"#B0362A" };
const page = figma.createPage(); page.name = "גרפיקות"; await figma.setCurrentPageAsync(page);
const out = [];
let nextX = 0;
function open(name, W, H) { const f = frame(`${name}-${W}x${H}`, nextX, W, H); nextX += W + 120; page.appendChild(f); return f; }
function done(f, texts, extra = {}) { out.push({ name:f.name, id:f.id, chars:texts.join("|"), ...extra }); return f; }
const add = (f, ...n) => { for (const x of n.flat()) if (x) f.appendChild(x); };
// תווית: ב-#F3EF0C על רקע כהה, פס מאחוריה בכל מקום אחר. שקטה כשביטוי אחר מודגש
function tag(chars, size, right, y, W, loud) {
  const o = { chars, font:labelFont(chars), size, y, name:"תווית" };
  if (loud && (!T.dark || o.onFill)) return markStrip({ ...o, right, pad:14 });
  return [text({ ...o, color:loud ? MARKER : T.inkSoft, x:right - W, w:W })];
}
// שורה תחתונה: לוגו משמאל, שם וקרדיט מימין. מחזירה את הגובה שבו היא מתחילה
function foot(f, W, H, M, lines, o = {}) {
  const story = H === 1920, bottom = story ? H - 340 : H - M, lw = o.logo || (story ? 235 : 160), lh = Math.round(lw / LOGO_AR);
  add(f, logo(lw, M, bottom - lh));
  let y = bottom;
  for (const [chars, kind] of lines.filter(l => l[0]).reverse()) {
    const main = kind === "שם";
    const t = text({ chars, font:main ? ROLE.semi : ROLE.reg, size:main ? (o.main || 30) : (o.small || 22), color:o.ink || (main ? T.inkSoft : T.inkFaint), x:M + lw + 32, y:0, w:W - 2 * M - lw - 32, name:kind });
    t.y = y - t.height; y = t.y - 8; add(f, t);
  }
  return Math.min(y, bottom - lh);
}
// כרטיס: שורות טקסט מלמעלה למטה, מוצמדות לתחתית. מעליהן צילום שנמס, או מילוי בגוון אחד
// items: { chars, font, max, min, lines, lh, color, mark, gap, name }
// photo: hash אחד, או { hash, ratio } לכל גובה: { 1080:{...}, 1350:{...}, 1920:{...} }. ratio = גובה חלקי רוחב של החיתוך. עם ratio הצילום מוצמד למעלה ולא נחתך שוב; אם הוא נגמר מעל הטקסט, הוא דועך לרקע
function card(name, W, H, c0, items) {
  const ph = c0.photo && typeof c0.photo === "object" ? (c0.photo[H] || c0.photo) : { hash:c0.photo }, c = { ...c0, photo:ph.hash };
  const f = open(name, W, H), story = H === 1920, M = story ? 90 : W < 700 ? 40 : 72, w = W - 2 * M;
  const photo = c.photo ? image({ hash:c.photo, x:0, y:0, w:W, h:H, name:"צילום" }) : null;
  if (photo) add(f, photo); else if (c.fill) f.fills = [{ type:"SOLID", color:hex(c.fill.bg) }];
  const inkOn = c.fill && !photo ? c.fill.ink : null;
  const floor = c.noFoot ? H - M : foot(f, W, H, M, [[c.byline, "שם"], [c.credit, "קרדיט"], [c.source, "מקור"]], { ink:inkOn }) - 36;
  const T0 = items.filter(i => i && i.chars).map(i => {
    const t = text({ chars:i.chars, font:i.font || headFont(i.chars), size:i.max, color:inkOn || i.color || T.ink, x:M, y:0, w, lh:i.lh || 106, name:i.name });
    return { i, t, size:fit(t, { max:i.max, min:i.min || i.max, lines:i.lines || 1, lh:i.lh || 106 }) };
  });
  let y = floor;
  if (!photo && !c.noFoot) {                         // בלי צילום: הגוש באמצע השטח הפנוי
    const sum = T0.reduce((a, r) => a + r.t.height + (r.i.gap ?? 24), 0) + (c.label ? 80 : 0), roof = story ? 250 : M;
    y = floor - Math.max(0, (floor - roof - sum) / 2);
  }
  for (const r of [...T0].reverse()) {
    r.t.y = y - r.t.height; y = r.t.y - (r.i.gap ?? 24);
    if (r.i.mark && !inkOn) markWords(r.t, r.i.mark, ROLE.bold.family === r.t.fontName?.family ? ROLE.bold : null);
  }
  let top = T0.length ? T0[0].t.y : y, label = [];
  if (c.label) { const s = story ? 50 : 44; label = c.fill && !photo ? markStrip({ chars:c.label, font:labelFont(c.label), size:s, right:W - M, pad:14, y:top - 28 - s * 1.3, name:"תווית" }) : tag(c.label, s, W - M, top - 20 - s * 1.3, w, !items.some(i => i && i.mark)); top = label[0].y; }
  if (photo) { const need = Math.round(top + 0.12 * H + 60); const ph1 = ph.ratio ? Math.round(W * ph.ratio) : Math.min(H, need); photo.resize(W, ph1); add(f, shade(W, H, Math.min(top, ph1 - 70), Math.round(H * 0.22))); for (const n of f.children.filter(n => ["לוגו", "שם", "קרדיט", "מקור"].includes(n.name))) f.appendChild(n); }
  add(f, label, T0.map(r => r.t));
  return done(f, T0.map(r => r.t.characters), { sizes:T0.map(r => r.size), top:Math.round(top), story });
}
```

## מספר גדול

```javascript
const C = { label:null, number:"<המספר>", title:"<מה המספר אומר, במשפט>", mark:"<ביטוי מתוך המשפט, או null>",
  byline:"<שם, או 'התחקיר של ..., באתר'>", credit:"<קרדיט>", photo:"<hash>", fill:null };
for (const [W, H, n] of [[1080,1080,300],[1080,1350,360],[1080,1920,430]])
  card("number", W, H, C, [
    { chars:C.number, max:n, min:110, lh:92, name:"מספר" },
    { chars:C.title, max:H === 1920 ? 86 : 74, min:48, lines:4, lh:112, mark:C.mark, gap:16, name:"משפט" } ]);
```

## ציטוט

```javascript
const C = { label:null, quote:"<הציטוט, מילה במילה>", mark:"<הלב של הציטוט, או null>", speaker:"<שם ותפקיד>",
  byline:null, credit:null, photo:null, fill:{ bg:"#4A6A8C", ink:"#FFFFFF" } };   // duo-NN אחד, או photo ו-credit
for (const [W, H] of [[1080,1080],[1080,1350],[1080,1920]])
  card("quote", W, H, C, [
    { chars:C.quote, font:ROLE.bold, max:92, min:52, lines:7, lh:114, mark:C.mark, name:"ציטוט" },
    { chars:C.speaker, font:ROLE.semi, max:36, lines:2, lh:130, gap:28, name:"דובר/ת" } ]);
```

על מילוי בצבע אין צביעה של מילים. מדגישים בתווית, או מפרידים את הביטוי לשורה משלו עם `markStrip`.

## פודקאסט

```javascript
const C = { label:"<שם הסדרה>", title:"<שם הפרק>", sub:"<פרק 2 · שם האורח/ת>", credit:"<קרדיט>", photo:"<hash>" };
for (const [W, H] of [[1080,1080],[1080,1350],[1080,1920]])
  card("podcast", W, H, C, [
    { chars:C.title, max:120, min:60, lines:3, lh:104, name:"שם הפרק" },
    { chars:C.sub, font:ROLE.reg, max:36, lines:2, lh:135, color:T.inkSoft, name:"פרק ואורחים" } ]);
```

## תמונה ממוזערת

```javascript
const C = { label:null, title:"<עד שלוש מילים>", sub:"<משפט אחד>", mark:"<ביטוי מתוך המשפט, או null>", photo:"<hash>", noFoot:true };
card("thumbnail", 1280, 720, C, [
  { chars:C.title, max:210, min:96, lh:96, name:"כותרת" },
  { chars:C.sub, font:ROLE.semi, max:46, min:34, lines:2, lh:125, mark:C.mark, name:"משפט" } ]);
```

## כרטיס שיתוף ובאנר רחב

הצילום משמאל, הטקסט מימין. `share` ב-1200x630 וערכת `campaign-paper`. `banner` ב-1200x300 וערכת `campaign`.

```javascript
const C = { kind:"share", title:"<כותרת>", strip:"<השורה האחרונה של הכותרת, לפס הדגשה, או null>", byline:"<שם>", credit:"<קרדיט>", cta:null, photo:"<hash>" };
{
  const wide = C.kind === "banner", W = 1200, H = wide ? 300 : 630, M = wide ? 40 : 52, f = open(C.kind, W, H);
  const pw = Math.round(W * (wide ? 0.34 : 0.5)), x0 = pw + (wide ? 30 : 40), w = W - M - x0;
  add(f, image({ hash:C.photo, x:0, y:0, w:pw, h:H, name:"צילום" }));
  const lw = 140, L = logo(lw, x0, H - M - Math.round(lw / LOGO_AR)); add(f, L);
  const tw = wide ? w - 220 : w;
  const t = text({ chars:C.title, font:wide ? headFont(C.title) : ROLE.bold, size:62, color:T.ink, x:W - M - tw, y:M, w:tw, lh:114, name:"כותרת" });
  const size = fit(t, { max:wide ? 72 : 60, min:34, lines:wide ? 2 : C.strip ? 4 : 5, lh:114 });
  if (wide) t.y = Math.round((H - t.height) / 2);
  add(f, t);
  if (C.strip && !wide) {                             // הפס בשורה אחת, מוקטן עד שהוא נכנס לעמודה
    let s = size || 34, st = null;
    do { if (st) st.forEach(n => n.remove()); st = markStrip({ chars:C.strip, font:ROLE.bold, size:s, right:W - M + 10, pad:10, y:t.y + t.height + 8 }); s -= 2; } while (st[0].width > w + 10 && s > 28);
    add(f, st);
  }
  if (C.cta) {
    const b = text({ chars:C.cta, font:ROLE.semi, size:26, color:"#FFFFFF", x:0, y:M + 16, w:200, name:"כפתור, טקסט" }); b.textAutoResize = "WIDTH_AND_HEIGHT"; b.x = x0 + 34;
    const r = rect({ x:x0, y:M, w:b.width + 68, h:b.height + 32, color:"#5E7344", name:"כפתור" }); r.cornerRadius = 4; add(f, r, b);
  }
  if (!wide) { let y = H - M;
    for (const [c, s, k, n] of [[C.credit, 17, T.inkFaint, "קרדיט"], [C.byline, 26, T.inkSoft, "שם"]]) if (c) { const q = text({ chars:c, font:ROLE.reg, size:s, color:k, x:x0 + lw + 20, y:0, w:w - lw - 20, name:n }); q.y = y - q.height; y = q.y - 4; add(f, q); } }
  done(f, [C.title], { sizes:[size] });
}
```

באנר גבוה (600x500, 300x600): `card` עם `noFoot:true`, ולוגו וכפתור שמוסיפים מתחת לכותרת.

## שער

```javascript
const C = { title:"<עד שתי מילים>", date:"<14.12.2026>", sub:"<משפט>", items:[["<פריט>", "<עמ׳ 5>"]], credit:"<קרדיט>", photo:"<hash>" };
{
  const W = 1240, H = 1754, M = 72, w = W - 2 * M, f = open("cover", W, H);
  add(f, text({ chars:"המקום הכי חם בגיהנום", font:ROLE.label, size:42, color:T.ink, x:M, y:M, w, name:"שם האתר" }),
    text({ chars:C.date, font:ROLE.label, size:42, color:T.ink, x:M, y:M, w:400, align:"LEFT", name:"תאריך" }));
  const t = text({ chars:C.title, font:headFont(C.title), size:260, color:T.ink, x:M, y:150, w, lh:96, name:"כותרת" });
  const size = fit(t, { max:260, min:110, lines:1, lh:96 }); add(f, t);
  const listH = C.items.length * 66, y1 = H - M - 90 - listH - 40;
  const s = text({ chars:C.sub, font:ROLE.bold, size:52, color:T.ink, x:M, y:0, w, lh:114, name:"משפט" }); s.y = y1 - s.height; add(f, s);
  const py = t.y + t.height + 30; add(f, image({ hash:C.photo, x:0, y:py, w:W, h:s.y - 40 - py, name:"צילום" }));
  C.items.forEach(([a, b], i) => { const y = y1 + 20 + i * 66;
    add(f, rect({ x:M, y, w, h:2, color:T.ink, name:"קו" }), text({ chars:a, font:ROLE.semi, size:30, color:T.ink, x:M + 160, y:y + 12, w:w - 160, name:"פריט" }), text({ chars:b, font:ROLE.reg, size:30, color:T.inkSoft, x:M, y:y + 12, w:150, align:"LEFT", name:"עמוד" })); });
  foot(f, W, H, M, [[C.credit, "קרדיט"]]);
  done(f, [C.title], { sizes:[size] });
}
```

## שתי שפות

```javascript
const C = { credit:null, versions:[ { label:"<تسمية>", title:"<العنوان>", body:"<جملة>", by:"<19.12.2026>", ltr:false }, { label:"<Label>", title:"<Title>", body:"<One line>", by:"<December 19, 2026>", ltr:true } ] };
for (const [W, H] of [[1600,900],[1080,1350]]) {
  const M = 72, f = open("bilingual", W, H), side = W > H, n = C.versions.length, gap = side ? 80 : 60;
  const floor = foot(f, W, H, M, [[C.credit, "קרדיט"]]) - 40, cw = side ? (W - 2 * M - gap * (n - 1)) / n : W - 2 * M, ch = side ? floor - M : (floor - M - gap * (n - 1)) / n;
  const sizes = C.versions.map((v, i) => {
    const x = side ? W - M - cw - i * (cw + gap) : M, align = v.ltr ? "LEFT" : "RIGHT"; let y = side ? M : M + i * (ch + gap);
    const put = (chars, font, size, color, lh, name) => { const t = text({ chars, font, size, color, x, y, w:cw, lh, align, name }); add(f, t); return t; };
    y += put(v.label, ROLE.semi, 30, X.accent, 130, "נושא").height + 12;
    const t = put(v.title, ROLE.bold, 68, T.ink, 124, "כותרת"); const s = fit(t, { max:68, min:36, lines:side ? 5 : 4, lh:124 });
    y += t.height + 22; y += put(v.body, ROLE.reg, 32, T.inkSoft, 140, "משפט").height + 14; put(v.by, ROLE.reg, 26, T.inkFaint, 130, "תאריך"); return s; });
  done(f, C.versions.map(v => v.title), { sizes });
}
```

## תרשים

```javascript
const C = { label:"<נושא, או null>", title:"<הממצא, במשפט>", points:[["<2023>", 31], ["<2026>", 95]], highlight:"<2026, או null>", bars:false, suffix:"", source:"<המקור והתקופה>" };
for (const [W, H] of [[1080,1350],[1080,1080],[1920,1080]]) {
  const M = 72, w = W - 2 * M, f = open("chart", W, H), floor = foot(f, W, H, M, [[C.source, "מקור"]]) - 44; let y = M;
  if (C.label) { const l = text({ chars:C.label, font:ROLE.semi, size:30, color:X.accent, x:M, y, w, name:"נושא" }); add(f, l); y += l.height + 10; }
  const t = text({ chars:C.title, font:headFont(C.title), size:64, color:T.ink, x:M, y, w:Math.min(w, 1300), lh:112, name:"כותרת" }); t.x = W - M - t.width;
  const size = fit(t, { max:64, min:40, lines:3, lh:112 }); add(f, t); y += t.height + 50;
  const P = C.points, top = Math.max(...P.map(p => p[1])) || 1, n = P.length, num = v => v.toLocaleString("en-US") + C.suffix;
  P.forEach(([k, v], i) => {
    const on = k === C.highlight, col = on ? (T.dark ? MARKER : T.ink) : X.rest, ink = on ? T.ink : T.inkFaint, fs = n > 14 ? 17 : n > 9 ? 22 : 28;
    const val = (x, yy, ww, align) => on && !T.dark ? markStrip({ chars:num(v), font:ROLE.bold, size:fs + 2, right:align === "LEFT" ? x + 14 + num(v).length * fs * 0.6 : x + ww / 2 + num(v).length * fs * 0.3 + 8, pad:8, y:yy, name:`ערך ${k}` })
      : text({ chars:num(v), font:on ? ROLE.bold : ROLE.reg, size:fs, color:on && T.dark ? MARKER : ink, x, y:yy, w:ww, align, name:`ערך ${k}` });
    if (C.bars) {
      const rh = (floor - y) / n, yy = y + i * rh, bw = w - 330 - 170, b = rect({ x:0, y:yy + rh * 0.25, w:Math.max(2, bw * v / top), h:rh * 0.5, color:col, name:`פס ${k}` }); b.x = W - M - 330 - b.width;
      add(f, b, text({ chars:k, font:on ? ROLE.semi : ROLE.reg, size:30, color:T.ink, x:W - M - 310, y:yy + rh / 2 - 20, w:310, name:`תווית ${k}` }), val(M, yy + rh / 2 - 20, 150, "LEFT"));
    } else {
      const g = n > 14 ? 8 : 18, cw = (w - g * (n - 1)) / n, x = W - M - cw - i * (cw + g), base = floor - 50, room = base - y - 50, h = Math.max(2, room * v / top);
      add(f, rect({ x, y:base - h, w:cw, h, color:col, name:`עמודה ${k}` }), val(x, base - h - fs * 1.7, cw, "CENTER"), text({ chars:k, font:ROLE.reg, size:Math.min(fs, 26), color:T.inkFaint, x:x - 10, y:base + 12, w:cw + 20, align:"CENTER", name:`תווית ${k}` }));
    }
  });
  if (!C.bars) add(f, rect({ x:M, y:floor - 50, w, h:2, color:T.ink, name:"קו האפס" }));
  done(f, [C.title], { sizes:[size] });
}
```

## מפת חום

```javascript
const C = { title:"<ממצא>", sub:"<מה מודדים, ובאיזו יחידה>", cols:["<2025>", "<2026>"], rows:[["<נושא>", [22, 41]]], source:"<מקור>" };   // null: חסר נתון
{
  const W = 1600, H = 1000, M = 72, f = open("heat", W, H), w = W - 2 * M, floor = foot(f, W, H, M, [[C.source, "מקור"]]) - 40;
  const t = text({ chars:C.title, font:headFont(C.title), size:60, color:T.ink, x:M, y:M, w, lh:110, name:"כותרת" }), size = fit(t, { max:60, min:40, lines:2, lh:110 });
  const s = text({ chars:C.sub, font:ROLE.reg, size:28, color:T.inkSoft, x:M, y:M + t.height + 10, w, name:"הסבר" }); add(f, t, s);
  const y0 = s.y + s.height + 70, nameW = 330, cw = (w - nameW) / C.cols.length, rh = (floor - y0) / C.rows.length, top = Math.max(...C.rows.flatMap(r => r[1].filter(v => v !== null))) || 1;
  const mix = k => { const a = hex(X.surface), b = hex(X.s1); return { r:a.r + (b.r - a.r) * k, g:a.g + (b.g - a.g) * k, b:a.b + (b.b - a.b) * k }; };
  C.cols.forEach((c, i) => add(f, text({ chars:c, font:ROLE.reg, size:22, color:T.inkSoft, x:W - M - nameW - (i + 1) * cw, y:y0 - 40, w:cw, align:"CENTER", name:"עמודה" })));
  C.rows.forEach(([n, v], r) => { const y = y0 + r * rh;
    add(f, text({ chars:n, font:ROLE.med, size:Math.min(26, rh * 0.5), color:T.ink, x:W - M - nameW + 20, y:y + rh / 2 - 17, w:nameW - 20, name:"שורה" }));
    v.forEach((q, i) => { const k = q === null ? 0 : 0.06 + 0.94 * q / top, x = W - M - nameW - (i + 1) * cw;
      add(f, rect({ x:x + 2, y:y + 2, w:cw - 4, h:rh - 4, fills:[{ type:"SOLID", color:mix(k) }], name:"תא" }), text({ chars:q === null ? "חסר" : String(q), font:ROLE.reg, size:Math.min(24, rh * 0.45), color:k > 0.72 && !T.dark ? "#FFFFFF" : k > 0.5 && T.dark ? "#141413" : T.ink, x, y:y + rh / 2 - 15, w:cw, align:"CENTER", name:"ערך" })); }); });
  done(f, [C.title], { sizes:[size] });
}
```

## שלבים וציר זמן

```javascript
const C = { title:"<איפה זה עומד>", steps:[["<שלב>", "done", "<הושלם>", "<מי>"], ["<שלב>", "active", "<בעבודה>", ""], ["<שלב>", "open", "<יעד 24.12>", ""]], source:null };   // done, active, waiting, urgent, open. null: אירוע בציר זמן, ואז note הוא התאריך (חובה, לא ריק)
const mk = (k, x, y, d) => {                         // הסימן של המצב, בנוסף לצבע ולמילה
  const c = k === "open" ? T.inkFaint : X[k];
  const svg = { open:`<circle cx="8" cy="8" r="6" fill="none" stroke="${c}" stroke-width="2"/>`, active:`<circle cx="8" cy="8" r="6" fill="none" stroke="${c}" stroke-width="2"/><path d="M8 2a6 6 0 0 1 0 12z" fill="${c}"/>`,
    waiting:`<circle cx="8" cy="8" r="6" fill="none" stroke="${c}" stroke-width="2.4" stroke-dasharray="3.4 2.88"/>`, urgent:`<path d="M8 1l7 7-7 7-7-7z" fill="${c}"/>`, done:`<circle cx="8" cy="8" r="7" fill="${c}"/><path d="M4.8 8.2l2.3 2.3 4.2-4.6" fill="none" stroke="${T.bg}" stroke-width="1.8"/>` }[k];
  const n = figma.createNodeFromSvg(`<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 16 16">${svg}</svg>`); n.resize(d, d); n.x = x; n.y = y; n.name = "מצב"; return n; };
for (const [W, H] of [[1920,1080],[1080,1350]]) {
  const M = 72, w = W - 2 * M, f = open("steps", W, H), floor = foot(f, W, H, M, [[C.source, "מקור"]]) - 50;
  const t = text({ chars:C.title, font:headFont(C.title), size:92, color:T.ink, x:M, y:M, w, lh:110, name:"כותרת" }), size = fit(t, { max:W > H ? 92 : 72, min:44, lines:2, lh:110 }); add(f, t);
  const y0 = M + t.height + 60, n = C.steps.length;
  C.steps.forEach(([a, k, note, who], i) => { const c = !k ? X.accent : k === "open" ? T.inkFaint : X[k];
    const line = (chars, font, s, color, x, y, ww, name) => { const q = text({ chars, font, size:s, color, x, y, w:ww, lh:125, name }); add(f, q); return q; };
    if (W > H) { const cw = (w - 20 * (n - 1)) / n, x = W - M - cw - i * (cw + 20), y = y0 + (floor - y0) * 0.28;
      add(f, rect({ x, y, w:cw, h:5, color:k === "done" ? X.done : X.edge, name:"קו שלב" }), k && mk(k, x + cw - 28, y + 124, 28));
      if (!k) { line(note, ROLE.semi, 32, c, x, y + 24, cw, "תאריך"); const q = line(a, ROLE.semi, 40, T.ink, x, y + 78, cw, "אירוע"); if (who) line(who, ROLE.reg, 28, T.inkSoft, x, q.y + q.height + 14, cw, "פירוט"); }
      else { line(a, ROLE.semi, 30, T.ink, x, y + 24, cw, "שלב"); line(note, ROLE.med, 26, c, x, y + 120, cw - 38, "מצב, טקסט"); if (who) line(who, ROLE.reg, 24, T.inkSoft, x, y + 162, cw, "מי"); }
    } else { const rh = (floor - y0) / n, y = y0 + i * rh;
      add(f, rect({ x:M, y, w, h:2, color:X.line, name:"קו שלב" }), k && mk(k, M + 260, y + 20, 28));
      if (!k) { line(note, ROLE.semi, 30, c, W - M - 230, y + 18, 230, "תאריך"); const q = line(a, ROLE.semi, 40, T.ink, M, y + 14, w - 260, "אירוע"); if (who) line(who, ROLE.reg, 30, T.inkSoft, M, q.y + q.height + 4, w - 260, "פירוט"); }
      else { line(a, ROLE.semi, 32, T.ink, M + 310, y + 14, w - 310, "שלב"); line(note, ROLE.med, 28, c, M, y + 16, 250, "מצב, טקסט"); if (who) line(who, ROLE.reg, 24, T.inkSoft, M + 310, y + 56, w - 310, "מי"); } } });
  done(f, [C.title], { sizes:[size] });
}
```

## תרשים זרימה

```javascript
const C = { title:"<איך זה עובד>", cols:[[["a", "<מקור>", ""]], [["b", "<תחנה>", "<הערה>"]], [["c", "<יעד>", ""]]], links:[["a","b"],["b","c"]], path:["a","b","c"], source:null };   // עמודות מימין לשמאל. חץ מגיע רק לעמודה הבאה
{
  const W = 1600, H = 1000, M = 72, w = W - 2 * M, f = open("flow", W, H), floor = foot(f, W, H, M, [[C.source, "מקור"]]) - 40;
  const t = text({ chars:C.title, font:headFont(C.title), size:56, color:T.ink, x:M, y:M, w, lh:110, name:"כותרת" }), size = fit(t, { max:56, min:40, lines:2, lh:110 }); add(f, t);
  const y0 = M + t.height + 60, n = C.cols.length, gap = 130, bw = (w - gap * (n - 1)) / n, bh = 104, box = {}, shapes = [];
  C.cols.forEach((col, i) => col.forEach(([id, a, note], r) => { const on = C.path.includes(id), x = W - M - bw - i * (bw + gap), y = y0 + (floor - y0) * (r + 0.5) / col.length - bh / 2; box[id] = { x, y, i };
    shapes.push(rect({ x, y, w:bw, h:bh, color:on ? X.s2 : X.line, name:"מסגרת" }), rect({ x:x + (on ? 3 : 2), y:y + (on ? 3 : 2), w:bw - (on ? 6 : 4), h:bh - (on ? 6 : 4), color:on ? T.bg : X.raised, name:"תיבה" }),
      text({ chars:a, font:ROLE.semi, size:27, color:T.ink, x, y:y + (note ? 18 : 34), w:bw, align:"CENTER", name:"תיבה, טקסט" }));
    if (note) shapes.push(text({ chars:note, font:ROLE.reg, size:21, color:T.inkFaint, x, y:y + 58, w:bw, align:"CENTER", name:"הערה" })); }));
  for (const [a, b] of C.links) { const p = box[a], q = box[b]; if (q.i !== p.i + 1) throw new Error(`החץ ${a} עד ${b} מדלג על עמודה. מוסיפים תחנת ביניים או מסדרים מחדש`);
    const c = C.path.includes(a) && C.path.includes(b) ? X.s2 : X.edge, x1 = p.x, x2 = q.x + bw, m = (x1 + x2) / 2, y1 = p.y + bh / 2, y2 = q.y + bh / 2, k = 3;
    add(f, rect({ x:m, y:y1 - k / 2, w:x1 - m, h:k, color:c, name:"חץ" }), Math.abs(y1 - y2) > 1 ? rect({ x:m - k / 2, y:Math.min(y1, y2) - k / 2, w:k, h:Math.abs(y1 - y2) + k, color:c, name:"חץ" }) : null, rect({ x:x2 + 8, y:y2 - k / 2, w:m - x2 - 8, h:k, color:c, name:"חץ" }));
    const head = figma.createNodeFromSvg(`<svg xmlns="http://www.w3.org/2000/svg" width="16" height="20" viewBox="0 0 16 20"><path d="M16 0L0 10L16 20z" fill="${c}"/></svg>`); head.x = x2 + 2; head.y = y2 - 10; head.resize(16, 20); head.name = "ראש חץ"; add(f, head); }
  add(f, shapes); done(f, [C.title], { sizes:[size] });
}
```

## השוואת נוסחים

```javascript
const C = { title:"<מה השווינו>", was:"<הנוסח הקודם>", now:"<הנוסח החדש>", cut:["<ביטוי שנמחק>"], added:["<ביטוי שנוסף>"], sides:["היה", "עכשיו"], strike:true, source:null };   // שתי אמירות של אותו גורם: sides עם התאריכים, strike:false
for (const [W, H] of [[1600,1000],[1080,1350]]) {
  const M = 72, f = open("diff", W, H), side = W > H, floor = foot(f, W, H, M, [[C.source, "מקור"]]) - 40, gap = 70, cw = side ? (W - 2 * M - gap) / 2 : W - 2 * M;
  const t = text({ chars:C.title, font:headFont(C.title), size:56, color:T.ink, x:M, y:M, w:W - 2 * M, lh:110, name:"כותרת" }), sizes = [fit(t, { max:56, min:40, lines:2, lh:110 })]; add(f, t);
  const y0 = M + t.height + 50, half = side ? floor - y0 : (floor - y0 - gap) / 2;
  [[C.sides[0], C.was, C.cut, C.strike ? X.urgent : X.accent], [C.sides[1], C.now, C.added, C.strike ? X.done : X.accent]].forEach(([k, chars, list, c], i) => {
    const x = side ? W - M - cw - i * (cw + gap) : M, y = side ? y0 : y0 + i * (half + gap);
    add(f, rect({ x, y, w:cw, h:3, color:c, name:"קו" }), text({ chars:k, font:ROLE.semi, size:28, color:c, x, y:y + 14, w:cw, name:"צד" }));
    const b = text({ chars, font:ROLE.reg, size:C.strike ? 38 : 72, color:T.ink, x, y:y + 64, w:cw, lh:C.strike ? 150 : 132, name:k }); let s = C.strike ? 38 : 72; while (b.height > half - 64 && s > 24) b.fontSize = --s; sizes.push(b.height > half - 64 ? null : s);
    for (const q of list) { const j = chars.indexOf(q); if (j < 0) throw new Error("לא נמצא בנוסח: " + q); b.setRangeFontName(j, j + q.length, ROLE.bold); b.setRangeFills(j, j + q.length, [{ type:"SOLID", color:hex(c) }]); if (C.strike) b.setRangeTextDecoration(j, j + q.length, i ? "UNDERLINE" : "STRIKETHROUGH"); }
    add(f, b); });
  done(f, [C.title], { sizes });
}
```

## בדיקות, בסוף כל קריאה

```javascript
const sizesOk = out.every(o => (o.sizes || []).every(s => s !== null));      // null: טקסט שלא נכנס. מקצרים
const textsIdentical = new Set(out.map(o => o.chars)).size <= 1;             // אותו נוסח בכל הגדלים
const storyMarginsOk = out.filter(o => o.story).every(o => o.top >= 250);
return { fontFallback, trialCuts, sizesOk, textsIdentical, storyMarginsOk, frames:out };
```
