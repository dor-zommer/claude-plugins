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
  const x0 = o.x ?? M; add(f, logo(lw, x0, bottom - lh));
  let y = bottom;
  for (const [chars, kind] of lines.filter(l => l[0]).reverse()) {
    const main = kind === "שם";
    const t = text({ chars, font:main ? ROLE.semi : ROLE.reg, size:main ? (o.main || 30) : (o.small || 22), color:o.ink || (main ? T.inkSoft : T.inkFaint), x:x0 + lw + 32, y:0, w:W - M - x0 - lw - 32, name:kind });
    t.y = y - t.height; y = t.y - 8; add(f, t);
  }
  return Math.min(y, bottom - lh);
}
// כרטיס: שורות טקסט, ומאחוריהן אחד מחמישה רקעים
// c.layout: "melt" צילום למעלה שנמס למטה (ברירת המחדל עם photo) · "side" צילום משמאל שנמס לצד · "strip" צילום מלא והטקסט על פס נייר קרוע
//           "under" צילום בתחתית וטקסט מעליו. בלי photo: הרקע של הערכה, או fill בגוון duo-NN אחד
// c.section: "opinion" | "investigations" | hex. התווית בצבע המדור עם פס קצר, וההדגשה נשארת פנויה לביטוי
// items: { chars, font, max, min, lines, lh, color, mark, gap, name }
// photo: hash אחד, או { hash, ratio } לכל גובה: { 1080:{...}, 1350:{...}, 1920:{...} }. ratio = גובה חלקי רוחב של החיתוך. עם ratio הצילום מוצמד למעלה ולא נחתך שוב; אם הוא נגמר מעל הטקסט, הוא דועך לרקע
const SECTION = { opinion:T.dark ? "#A98CC0" : "#5E4476", investigations:T.dark ? "#83A25D" : "#4F5E38" };
// הדגשה כשאי אפשר לצבוע את המילים (נייר, מילוי): השורות נפרסות במדידה, ומאחורי הביטוי פס #F3EF0C באמצע השורה
function lineOf(chars, font, size) { const t = text({ chars, font, size, color:"#141413", x:0, y:0, w:1000, name:"מדידה" }); t.textAutoResize = "WIDTH_AND_HEIGHT"; const w = t.width; t.remove(); return w; }
const longest = (chars, font, size) => Math.max(...chars.split(/\s+/).map(v => lineOf(v, font, size)));
function pieces(i, x, w, ink) {
  const at = i.chars.indexOf(i.mark), lh = i.lh || 106, font = i.font || headFont(i.chars);
  if (at < 0 || i.chars.indexOf(i.mark, at + 1) >= 0) throw new Error("הביטוי להדגשה לא נמצא, או מופיע יותר מפעם אחת");
  let p = 0; const words = i.chars.split(/\s+/).map(v => { const a = i.chars.indexOf(v, p); p = a + v.length; return [v, a < at + i.mark.length && p > at]; });
  const says = l => l.map(v => v[0]).join(" "), hotFont = i.markFont || font;
  const runs = row => { const o = []; for (const v of row) { const last = o[o.length - 1]; if (last && last.hot === v[1]) last.w.push(v); else o.push({ hot:v[1], w:[v] }); } return o; };
  const gapOf = s => lineOf("א א", font, s) - lineOf("אא", font, s), wide = (row, s) => runs(row).reduce((a, q, k) => a + lineOf(says(q.w), q.hot ? hotFont : font, s) + (k ? gapOf(s) : 0), 0);
  for (let s = i.max; s >= (i.min || i.max); s -= 2) {
    const rows = [[]];
    for (const v of words) { const last = rows[rows.length - 1]; if (last.length && wide([...last, v], s) > w) rows.push([v]); else last.push(v); }
    if (rows.length > (i.lines || 1) || longest(i.chars, hotFont, s) > w) continue;
    const step = s * lh / 100, pad = Math.round(s * 0.1), bands = [], texts = [];
    rows.forEach((row, k) => { let right = x + w;
      for (const q of runs(row)) { const chars = says(q.w), ft = q.hot ? hotFont : font, ww = lineOf(chars, ft, s);
        if (q.hot) bands.push([rect({ x:right - ww - pad, y:0, w:ww + 2 * pad, h:step * 0.92, color:MARKER, name:"פס הדגשה" }), k * step + step * 0.05]);
        texts.push([text({ chars, font:ft, size:s, color:q.hot ? ON_MARKER : ink, x:right - ww - 20, y:0, w:ww + 20, lh, name:q.hot ? "הדגשה" : i.name }), k * step]); right -= ww + gapOf(s); } });
    const all = [...bands, ...texts];
    return { size:s, height:Math.round(step * rows.length), nodes:all.map(n => n[0]), place(y) { for (const [n, dy] of all) n.y = y + dy; } };
  }
  return { size:null, height:0, nodes:[], place() {} };
}
function sideShade(W, H, from, to) {                 // נמס לצד: שקוף ב-from, אטום ב-to, מימין והלאה הרקע
  const c = hex(T.bg);
  return rect({ x:0, y:0, w:W, h:H, name:"הצללה", fills:[{ type:"GRADIENT_LINEAR", gradientTransform:[[1,0,0],[0,1,0]], gradientStops:[{ position:0, color:{...c,a:0} }, { position:from / W, color:{...c,a:0} }, { position:to / W, color:{...c,a:1} }, { position:1, color:{...c,a:1} }] }] });
}
function tornStrip(W, y, h) {                        // פס נייר #F3EFE9, קצה קרוע ורשת נקודות
  const H = h + 24, up = [], down = []; let d = "";
  for (let x = 0, k = 0; x <= W + 24; x += 18, k++) { const j = 5 * Math.sin(k * 1.7) + 4 * Math.sin(k * 0.61 + 1) + 3 * Math.sin(k * 3.1); up.push(`${x},${(12 + j).toFixed(1)}`); down.unshift(`${x},${(H - 12 - j * 0.8).toFixed(1)}`); }
  for (let yy = 30; yy < H - 26; yy += 10) for (let x = 6; x < W; x += 10) d += `M${x} ${yy}h2v2h-2z`;
  const n = figma.createNodeFromSvg(`<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}"><polygon points="${up.concat(down).join(" ")}" fill="#F3EFE9"/><path d="${d}" fill="#141413" fill-opacity="0.1"/></svg>`);
  n.resize(W, H); n.x = 0; n.y = y - 12; n.name = "פס נייר"; return n;
}
function card(name, W, H, c0, items) {
  const ph = c0.photo && typeof c0.photo === "object" ? (c0.photo[H] || c0.photo) : { hash:c0.photo }, c = { ...c0, photo:ph.hash };
  const f = open(name, W, H), story = H === 1920, M = story ? 90 : W < 700 ? 40 : 72;
  const mode = c.photo ? c.layout || "melt" : "plain", side = mode === "side", strip = mode === "strip", under = mode === "under";
  const x = side ? Math.round(W * 0.46) : M, w = W - M - x, paper = strip || (!T.dark && !c.fill);
  const photo = c.photo ? image({ hash:c.photo, x:0, y:0, w:side ? Math.round(W * 0.56) : W, h:H, name:"צילום" }) : null;
  if (photo) add(f, photo); else if (c.fill) f.fills = [{ type:"SOLID", color:hex(c.fill.bg) }];
  const inkOn = c.fill && !photo ? c.fill.ink : strip ? "#141413" : null, split = !!inkOn || !T.dark;
  if (side) add(f, sideShade(W, H, Math.round(W * 0.24), Math.round(W * 0.45)));
  const feet = f.children.length;
  let floor = H - M;
  if (!c.noFoot) floor = foot(f, W, H, M, [[c.byline, "שם"], [c.credit, "קרדיט"], [c.source, "מקור"]], { ink:strip ? null : inkOn, x }) - 36;
  const footNodes = f.children.slice(feet);
  const T0 = items.filter(i => i && i.chars).map(i => {
    if (i.mark && split) return { i, chars:i.chars, ...pieces(i, x, w, inkOn || i.color || T.ink) };
    const t = text({ chars:i.chars, font:i.font || headFont(i.chars), size:i.max, color:strip && i.color ? "#5C594F" : inkOn || i.color || T.ink, x, y:0, w, lh:i.lh || 106, name:i.name });
    const font = i.font || headFont(i.chars), wide = longest(i.chars, font, 100) / 100, most = Math.min(i.max, Math.floor(w / wide / 2) * 2);   // המילה הארוכה נכנסת בשורה
    const size = most < (i.min || i.max) ? null : fit(t, { max:most, min:i.min || i.max, lines:i.lines || 1, lh:i.lh || 106 });
    if (i.mark) markWords(t, i.mark, ROLE.bold.family === t.fontName?.family ? ROLE.bold : null);
    return { i, chars:t.characters, size, height:t.height, nodes:[t], place(y) { t.y = y; } };
  });
  const LS = story ? 50 : 44, loud = !items.some(i => i && i.mark) && !c.section, lab = c.label ? LS * 1.3 + (c.section ? 34 : 28) : 0;
  const sum = T0.reduce((a, r, k) => a + r.height + (k ? r.i.gap ?? 24 : 0), 0) + lab, roof = story ? 270 : M;
  let top;                                           // ראש הגוש, כולל התווית
  if (strip) top = Math.max(roof + 40, Math.min(floor - sum - 70, Math.round(H * 0.5)));
  else if (under) top = roof + (story ? 0 : 6);
  else if (mode === "plain" || side) top = c.noFoot && !side ? floor - sum : floor - sum - Math.max(0, ((side && c.noFoot ? H - M : floor) - roof - sum) / 2);
  else top = floor - sum;
  let y = top + lab;
  T0.forEach((r, k) => { if (k) y += r.i.gap ?? 24; r.place(Math.round(y)); y += r.height; });
  let label = [];
  if (c.label) {
    const o = { chars:c.label, font:labelFont(c.label), size:LS, y:top, name:"תווית" };
    if (c.section) label = [text({ ...o, color:inkOn && !strip ? inkOn : strip ? { opinion:"#5E4476", investigations:"#4F5E38" }[c.section] || c.section : SECTION[c.section] || c.section, x, w }), rect({ x:W - M - 76, y:top + LS * 1.3 + 4, w:76, h:6, color:inkOn && !strip ? inkOn : strip ? { opinion:"#5E4476", investigations:"#4F5E38" }[c.section] || c.section : SECTION[c.section] || c.section, name:"פס מדור" })];
    else if (loud && (inkOn || !T.dark)) label = markStrip({ ...o, right:W - M + 14, pad:14 });
    else label = [text({ ...o, color:loud ? MARKER : inkOn && !strip ? inkOn : strip ? "#5C594F" : T.inkSoft, x, w })];
  }
  if (mode === "melt") { const need = Math.round(top + 0.12 * H + 60), ph1 = ph.ratio ? Math.round(W * ph.ratio) : Math.min(H, need); photo.resize(W, ph1); add(f, shade(W, H, Math.min(top, ph1 - 70), Math.round(H * 0.22))); }
  if (strip) { add(f, shade(W, H, Math.round(top + sum + 60), 50)); add(f, tornStrip(W, Math.round(top - 48), Math.round(sum + 96))); }
  if (under) { const y0 = Math.round(y + 40), end = c.noFoot ? H : Math.round(floor + 10); photo.y = y0; photo.resize(W, Math.max(60, end - y0)); }
  for (const n of footNodes) f.appendChild(n);
  add(f, label, T0.flatMap(r => r.nodes));
  return done(f, T0.map(r => r.chars), { sizes:T0.map(r => r.size), top:Math.round(top), story });
}
```

## מספר גדול

```javascript
const C = { label:null, number:"<המספר>", title:"<מה המספר אומר, במשפט>", mark:"<ביטוי מתוך המשפט, או null>",
  layout:null, byline:"<שם, או 'התחקיר של ..., באתר'>", credit:"<קרדיט>", photo:"<hash>", fill:null };
for (const [W, H, n] of [[1080,1080,300],[1080,1350,360],[1080,1920,430]])
  card("number", W, H, C, [
    { chars:C.number, max:n, min:C.layout === "side" ? 84 : 110, lh:92, name:"מספר" },
    { chars:C.title, max:C.layout === "side" ? 56 : H === 1920 ? 86 : 74, min:40, lines:C.layout === "side" ? 6 : 4, lh:112, mark:C.mark, gap:16, name:"משפט" } ]);
```

גרסאות: צילום שנמס למטה, צילום לצד (`layout:"side"`), טיפוגרפי בלי צילום, על נייר (`campaign-paper`), או מילוי בגוון (`fill`).

## ציטוט

**ברירת המחדל היא טקסט רץ:** הציטוט כפסקה, Graphik רגיל, המילים החשובות מודגשות במקומן (בבולד וב-#F3EF0C, או על פס #F3EF0C כשהרקע בהיר או צבעוני), והלוגו קטן בתחתית. זה מה שמתכוונים אליו כשמבקשים "כרטיס ציטוט" בלי לפרט.

שמונה גרסאות מאותה תבנית. בוחרים לפי מי אמר ומה יש ביד, ולא חוזרים על אותה גרסה בשתי גרפיקות של אותה כתבה:

| גרסה | מתי | מה משנים ב-`C` |
|---|---|---|
| **טקסט רץ** | ברירת המחדל. גם לפסקה מתוך כתבה או מסמך, עד בערך 160 תווים | `run:true`, `mark`. עובד על רקע כהה, על נייר ועם `fill` |
| צילום שנמס למטה | יש צילום של הדובר/ת או של המקום | `photo`, `credit`, `mark` |
| צילום לצד | צילום אנכי, ציטוט קצר | כמו למעלה, ו-`layout:"side"` |
| פס נייר על צילום | סדרה, ארכיון, רגע טעון | `layout:"strip"`, ציטוט עד 4 שורות |
| מילוי בגוון | אין צילום, המשפט לבדו חזק | `fill` באחד מגווני `duo-NN` |
| טור דעה | הדובר/ת הוא הכותב/ת | `label:"דעה"`, `section:"opinion"`, השם ב-`speaker`, `by:true`. לא משתמשים בצילום של כותב/ת אורח/ת |
| עדות | מי שמוסר/ת עדות, גם בעילום שם | `label:"עדות"`, `section:"investigations"`, `mark`, וב-`speaker` תיאור בלי פרט מזהה. עם צילום: רק אחרי `photo_treatment.py` בטיפול `pixels` או `stencil` |
| על נייר | מסמך, מגזין, ארכיון | ערכת `campaign-paper`, `mark` |

```javascript
const C = { run:true, layout:null, label:null, section:null, quote:"<הציטוט, מילה במילה>", mark:"<הלב של הציטוט, או null>", speaker:"<שם ותפקיד>", by:false,
  byline:null, credit:null, photo:null, fill:null };
for (const [W, H] of [[1080,1080],[1080,1350],[1080,1920]])
  card("quote", W, H, C, [
    { chars:C.quote, font:C.run ? ROLE.reg : ROLE.bold, markFont:C.run ? ROLE.bold : null, max:C.run ? 84 : C.layout === "side" ? 72 : C.layout === "strip" ? 76 : 92, min:44, lines:C.run ? 9 : C.layout === "strip" ? 5 : 8, lh:C.run ? 138 : C.layout === "strip" ? 118 : 116, mark:C.mark, name:"ציטוט" },
    { chars:C.speaker, font:C.by ? ROLE.bold : C.run ? ROLE.reg : ROLE.semi, max:C.by ? 42 : C.section ? 32 : 36, min:28, lines:2, lh:130, gap:28, color:(C.section || C.run) && !C.by && !C.fill ? T.inkSoft : null, name:"דובר/ת" } ]);
```

ההדגשה עובדת בכל הגרסאות: על רקע כהה המילים עצמן ב-#F3EF0C, ועל נייר, מילוי או פס נייר מאחוריהן פס #F3EF0C בתוך השורה. ביטוי של שתיים עד חמש מילים נראה הכי טוב. הציטוט ב-Graphik, רגיל בטקסט רץ ובולד בשאר הגרסאות, בלי סריף.

חיתוך הצילום לפי הגרסה: **לצד** בערך 605x1350, הפנים בשליש השמאלי של הפריים. **פס נייר** ביחס הפריים, הפנים ב-40 האחוזים העליונים. בשתיהן חיתוך נפרד לכל גודל: `photo:{ 1080:{ hash }, 1350:{ hash }, 1920:{ hash } }`.

## פודקאסט

```javascript
const C = { layout:null, label:"<שם הסדרה>", title:"<שם הפרק>", sub:"<פרק 2 · שם האורח/ת>", credit:"<קרדיט>", photo:"<hash>" };
for (const [W, H] of [[1080,1080],[1080,1350],[1080,1920]])
  card("podcast", W, H, C, [
    { chars:C.title, max:120, min:60, lines:3, lh:104, name:"שם הפרק" },
    { chars:C.sub, font:ROLE.reg, max:36, lines:2, lh:135, color:T.inkSoft, name:"פרק ואורחים" } ]);
```

גרסאות: צילום שנמס למטה, פס נייר על צילום בדואוטון `duo-04` (`layout:"strip"`), ריזו על נייר (`layout:"under"`, ערכת `campaign-paper`, צילום בטיפול `riso`), וטיפוגרפי בלי צילום. פס נייר ב-1080x1920 הוא גם הסטורי של פרק או של סדרה.

## תמונה ממוזערת

```javascript
const C = { label:null, title:"<עד שלוש מילים>", sub:"<משפט אחד>", mark:"<ביטוי מתוך המשפט, או null>", photo:"<hash>", noFoot:true };
card("thumbnail", 1280, 720, C, [
  { chars:C.title, max:C.layout === "side" ? 130 : 210, min:C.layout === "side" ? 64 : 96, lines:C.layout === "side" ? 3 : 1, lh:96, name:"כותרת" },
  { chars:C.sub, font:ROLE.semi, max:46, min:34, lines:C.layout === "side" ? 3 : 2, lh:125, mark:C.mark, name:"משפט" } ]);
```

גרסה שנייה: `layout:"side"`, הצילום משמאל, ומימין שם הסדרה ב-`label` וכותרת של שלוש עד חמש מילים.

## כרטיס שיתוף ובאנר רחב

הצילום משמאל, הטקסט מימין. `share` ב-1200x630, בערכת `campaign-paper`, או בערכת `campaign` ואז הצילום נמס לצד והשורה האחרונה ב-#F3EF0C. `banner` ב-1200x300 וערכת `campaign`.

```javascript
const C = { kind:"share", title:"<כותרת>", strip:"<השורה האחרונה של הכותרת, לפס הדגשה, או null>", byline:"<שם>", credit:"<קרדיט>", cta:null, photo:"<hash>" };
{
  const wide = C.kind === "banner", W = 1200, H = wide ? 300 : 630, M = wide ? 40 : 52, f = open(C.kind, W, H);
  const pw = Math.round(W * (wide ? 0.34 : 0.5)), x0 = pw + (wide ? 30 : 40), w = W - M - x0;
  add(f, image({ hash:C.photo, x:0, y:0, w:pw, h:H, name:"צילום" }));
  if (T.dark) add(f, sideShade(W, H, Math.round(pw * 0.45), pw));
  const lw = 140, L = logo(lw, x0, H - M - Math.round(lw / LOGO_AR)); add(f, L);
  const tw = wide ? w - 220 : w;
  const t = text({ chars:C.title, font:wide ? headFont(C.title) : ROLE.bold, size:62, color:T.ink, x:W - M - tw, y:M, w:tw, lh:114, name:"כותרת" });
  const size = fit(t, { max:wide ? 72 : 60, min:34, lines:wide ? 2 : C.strip ? 4 : 5, lh:114 });
  if (wide) t.y = Math.round((H - t.height) / 2);
  add(f, t);
  if (C.strip && !wide) {                             // הפס בשורה אחת, מוקטן עד שהוא נכנס לעמודה
    let s = size || 34, st = null;
    do { if (st) st.forEach(n => n.remove()); st = markStrip({ chars:C.strip, font:ROLE.bold, size:s, right:W - M + 10, pad:10, y:t.y + t.height + 8 }); s -= 2; } while (st[0].width > w + 10 && s > 28);
    if (T.dark) { st[0].remove(); st = [st[1]]; st[0].fills = [{ type:"SOLID", color:hex(MARKER) }]; st[0].x = W - M - st[0].width; }   // על רקע כהה המילים עצמן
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

**באנר צר** (1200x120, 600x170), לראש האתר, לסוף ניוזלטר ולטלפון: משפט אחד וכפתור, בלי צילום. התוכן והקישור נקבעים לפי הכתבה שלידה.

```javascript
const C = { title:"<משפט אחד>", cta:"<פועל>", fill:null };
for (const [W, H] of [[1200,120],[600,170]]) {
  const f = open("slim", W, H), M = 24, wide = W > 700, lw = wide ? 112 : 100, lh = Math.round(lw / LOGO_AR);
  if (C.fill) f.fills = [{ type:"SOLID", color:hex(C.fill.bg) }];
  const b = text({ chars:C.cta, font:ROLE.semi, size:24, color:"#FFFFFF", x:0, y:0, w:300, name:"כפתור, טקסט" }); b.textAutoResize = "WIDTH_AND_HEIGHT";
  const bw = b.width + 52, bh = b.height + 24, bx = wide ? M + lw + 32 : W - M - bw, by = wide ? Math.round((H - bh) / 2) : H - M - bh;
  const box = rect({ x:bx, y:by, w:bw, h:bh, color:"#5E7344", name:"כפתור" }); box.cornerRadius = 4; b.x = bx + 26; b.y = by + 12;
  const x = wide ? bx + bw + 32 : M, w = W - M - x, t = text({ chars:C.title, font:ROLE.bold, size:40, color:C.fill ? C.fill.ink : T.ink, x, y:0, w, lh:115, name:"משפט" });
  const size = fit(t, { max:wide ? 40 : 28, min:22, lines:2, lh:115 }); t.y = wide ? Math.round((H - t.height) / 2) : 16;
  add(f, logo(lw, M, wide ? Math.round((H - lh) / 2) : H - M - lh), box, b, t);
  done(f, [C.title], { sizes:[size] });
}
```

באנר גבוה (600x500, 300x600): `card` עם `noFoot:true`, ולוגו וכפתור שמוסיפים מתחת לכותרת.

## כרזה טיפוגרפית

סיסמה אחת על כל המשטח, בלי צילום: רקע הערכה או `fill`. הסיסמה נמסרת בבקשה, לא מנסחים אחת. בתחתית הלוגו בלבד.

```javascript
const C = { title:"<הסיסמה, שורה לכל איבר>", fill:null };
for (const [W, H] of [[1080,1350],[1080,1080],[1080,1920]]) {
  const M = H === 1920 ? 90 : 72, f = open("poster", W, H), w = W - 2 * M, rows = Array.isArray(C.title) ? C.title : [C.title], font = headFont(rows.join(" "));
  if (C.fill) f.fills = [{ type:"SOLID", color:hex(C.fill.bg) }];
  const floor = foot(f, W, H, M, []) - 50, roof = H === 1920 ? 270 : M;
  const S = rows.map(r => Math.min(400, Math.floor(100 * w / lineOf(r, font, 100) * 0.985)));      // כל שורה ממלאת את הרוחב
  const sum = S.reduce((a, s) => a + s * 0.98, 0), k = Math.min(1, (floor - roof) / sum); let y = roof + Math.max(0, (floor - roof - sum * k) / 2);
  rows.forEach((r, i) => { const s = Math.floor(S[i] * k); add(f, text({ chars:r, font, size:s, color:C.fill ? C.fill.ink : T.ink, x:M - 20, y, w:w + 20, lh:98, name:"סיסמה" })); y += s * 0.98; });
  done(f, rows, { sizes:S.map(s => s * k >= 60 ? Math.floor(s * k) : null) });
}
```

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
  [[(C.sides || ["היה", "עכשיו"])[0], C.was, C.cut, (C.strike !== false) ? X.urgent : X.accent], [(C.sides || ["היה", "עכשיו"])[1], C.now, C.added, (C.strike !== false) ? X.done : X.accent]].forEach(([k, chars, list, c], i) => {
    const x = side ? W - M - cw - i * (cw + gap) : M, y = side ? y0 : y0 + i * (half + gap);
    add(f, rect({ x, y, w:cw, h:3, color:c, name:"קו" }), text({ chars:k, font:ROLE.semi, size:28, color:c, x, y:y + 14, w:cw, name:"צד" }));
    const b = text({ chars, font:ROLE.reg, size:(C.strike !== false) ? 38 : 72, color:T.ink, x, y:y + 64, w:cw, lh:(C.strike !== false) ? 150 : 132, name:k }); let s = (C.strike !== false) ? 38 : 72; while (b.height > half - 64 && s > 24) b.fontSize = --s; sizes.push(b.height > half - 64 ? null : s);
    for (const q of list) { const j = chars.indexOf(q); if (j < 0) throw new Error("לא נמצא בנוסח: " + q); b.setRangeFontName(j, j + q.length, ROLE.bold); b.setRangeFills(j, j + q.length, [{ type:"SOLID", color:hex(c) }]); if ((C.strike !== false)) b.setRangeTextDecoration(j, j + q.length, i ? "UNDERLINE" : "STRIKETHROUGH"); }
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
