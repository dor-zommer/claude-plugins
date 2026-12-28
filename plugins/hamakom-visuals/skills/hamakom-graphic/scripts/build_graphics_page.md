# ארגז כלים לבניית הגרפיקות ב-Figma

> הכללים, הרעיון והבדיקות ב-`../SKILL.md`. הצבעים, הפונטים והשוליים לפי `../../../design-system/README.md`.
> כאן יש רק קוד: פונקציות שחוזרות בכל גרפיקה, ודוגמה אחת שמראה איך מחברים אותן. הדוגמה אינה פריסת ברירת המחדל. הקומפוזיציה נכתבת מחדש לפי הרעיון של הכתבה.

## רצף

1. `whoami`, ואז `create_new_file` עם `editorType=design`.
2. `upload_assets` לכל תמונה או גזירה, בלי `nodeId`. ה-URL שחוזר הוא `submitUrl`: שולחים אליו POST עם הקובץ (`curl -F "file=@..."`), והתשובה מחזירה `imageHash`.
3. `use_figma` עם פרמטר `description`. בלעדיו הקריאה נופלת לפני שהיא רצה.
4. `get_screenshot` על שלושת הפריימים. מתקנים, ומוחקים פריימי בדיקה.

## 1. ערכים ופונטים

הערכים הם של מערכת העיצוב. ליד כל אחד שם הטוקן, ואין כאן ערך שאין לו טוקן.

```javascript
const hex = h => ({ r:parseInt(h.slice(1,3),16)/255, g:parseInt(h.slice(3,5),16)/255, b:parseInt(h.slice(5,7),16)/255 });
const THEMES = {
  "campaign":       { bg:"#141413", ink:"#F3EFE9", inkSoft:"#B5B5B0", inkFaint:"#9B988E", dark:true,  logo:"logo-trilingual-on-dark.svg"  },
  "campaign-paper": { bg:"#F3EFE9", ink:"#141413", inkSoft:"#5C594F", inkFaint:"#63625B", dark:false, logo:"logo-trilingual-on-light.svg" },
};
const T = THEMES["campaign"];            // הערכה נבחרת לפי הרעיון
const MARKER = "#F3EF0C";                // marker: מקום אחד ביצירה
const ON_MARKER = "#141413";

// כאן מדביקים את פתרון הפונטים מ-design-system/HAMAKOM-DS-2026.md:
// ROLE, headFont, labelFont, fontFallback, trialCuts
```

## 2. פונקציות

```javascript
function rect(o) {                                   // o: x,y,w,h, color | fills, name
  const r = figma.createRectangle(); r.resize(o.w, o.h); r.x = o.x; r.y = o.y;
  r.fills = o.fills || [{ type:"SOLID", color:hex(o.color), opacity:o.opacity ?? 1 }];
  if (o.name) r.name = o.name; return r;
}
function image(o) {                                  // o: hash, x,y,w,h, name. גזירה עם רקע שקוף נשארת שקופה
  return rect({ ...o, fills:[{ type:"IMAGE", scaleMode:o.fit ? "FIT" : "FILL", imageHash:o.hash }] });
}
function text(o) {                                   // o: chars, font, size, color, x, y, w, lh, align, name
  const t = figma.createText();
  t.fontName = o.font; t.fontSize = o.size; t.characters = o.chars;
  if (o.lh) t.lineHeight = { unit:"PERCENT", value:o.lh };
  t.fills = [{ type:"SOLID", color:hex(o.color) }];
  t.textAlignHorizontal = o.align || "RIGHT";
  t.textAutoResize = "HEIGHT";                       // לפני resize, אחרת הטקסט נחתך
  t.resize(o.w, t.height); t.x = o.x; t.y = o.y;
  if (o.name) t.name = o.name; return t;
}
// הגודל הגדול ביותר שבו הטקסט נכנס למספר השורות. את המקף, את המילה היתומה ואת הצירופים בודקים בצילום מסך.
function fit(t, { max, min, lines, lh }) {
  t.lineHeight = { unit:"PERCENT", value:lh };
  for (let s = max; s >= min; s -= 2) {
    t.fontSize = s;
    if (Math.round(t.height / (s * lh / 100)) <= lines) return s;
  }
  return null;                                       // לא נכנס: יותר שורות או פונט צר יותר, לא גודל קטן מהמינימום
}
// הצללה מתחת לטקסט: שקופה בתחילתה, 85 אחוז לפחות מהשורה הראשונה והלאה, אטומה בסוף.
function shade(W, H, textTop, ramp) {
  const a = Math.max(0.001, (textTop - ramp) / H), b = Math.min(0.998, textTop / H);
  const c = hex(T.bg);
  return rect({ x:0, y:0, w:W, h:H, name:"הצללה", fills:[{ type:"GRADIENT_LINEAR",
    gradientTransform:[[0,1,0],[-1,0,1]], gradientStops:[
      { position:0, color:{...c,a:0} }, { position:a, color:{...c,a:0} },
      { position:b, color:{...c,a:0.88} }, { position:Math.min(0.999, b + 0.12), color:{...c,a:1} }, { position:1, color:{...c,a:1} } ] }] });
}
// הדגשה בתוך טקסט. phrase מופיע פעם אחת. על רקע כהה: המילים עצמן ב-#F3EF0C.
// על רקע בהיר אין ב-Figma צבע רקע לטקסט: כאן רק בולד, וההדגשה עוברת לשורה שלמה עם markStrip.
function markWords(t, phrase, boldFont) {
  const i = t.characters.indexOf(phrase);
  if (i < 0 || t.characters.indexOf(phrase, i + 1) >= 0) throw new Error("הביטוי להדגשה לא נמצא, או מופיע יותר מפעם אחת");
  if (boldFont) t.setRangeFontName(i, i + phrase.length, boldFont);
  if (T.dark) t.setRangeFills(i, i + phrase.length, [{ type:"SOLID", color:hex(MARKER) }]);
}
// הדגשה על רקע בהיר, על מילוי או על צילום: פס מאחורי שורה אחת, והטקסט #141413. מחזיר [פס, טקסט].
function markStrip(o) {                              // o: chars, font, size, right, y, pad
  const t = text({ ...o, color:ON_MARKER, x:0, w:1000, name:o.name || "הדגשה" });
  t.textAutoResize = "WIDTH_AND_HEIGHT";             // עכשיו width הוא הרוחב האמיתי של המילים
  t.x = o.right - o.pad - t.width; t.y = o.y;
  const s = rect({ x:t.x - o.pad, y:o.y - o.pad / 3, w:t.width + 2 * o.pad, h:t.height + 2 * o.pad / 3, color:MARKER, name:"פס הדגשה" });
  return [s, t];
}
// הלוגו מגיע צבוע מהקובץ. לא צובעים אותו ולא בונים אותו מטקסט.
const LOGO_SVG = `<...התוכן המלא של design-system/assets/logo/<T.logo>...>`;
const LOGO_AR = 1270 / 559.6;
function logo(w, x, y) {
  const n = figma.createNodeFromSvg(LOGO_SVG); n.resize(w, Math.round(w / LOGO_AR)); n.x = x; n.y = y; n.name = "לוגו"; return n;
}
function frame(name, x, W, H) {
  const f = figma.createFrame(); f.name = name; f.resize(W, H); f.x = x; f.y = 0;
  f.fills = [{ type:"SOLID", color:hex(T.bg) }]; f.clipsContent = true; return f;
}
```

## 3. דוגמה: צילום שנמס לרקע

מתאימה כשהצילום עצמו הוא הרעיון: רואים בו את האירוע, והוא חזק בלי הסבר. כשהרעיון אחר, כותבים פריסה אחרת עם אותן פונקציות.

```javascript
const page = figma.createPage(); page.name = "גרפיקות לכתבה"; await figma.setCurrentPageAsync(page);
const CONTENT = {
  title:  "<ה-h1 של הכתבה, מילה במילה>",
  label:  null,                                      // עד ארבע מילים, רק אם היא מוסיפה מידע
  mark:   "<ביטוי מתוך הכותרת, או null כשיש תווית>",
  byline: "<שם הכותב/ת>",
  credit: "<הקרדיט מה-figcaption, מילה במילה>",
};
const IMG = { sq:"<hash>", feed:"<hash>", story:"<hash>" };   // חיתוך לכל פורמט

function build(name, x, W, H, hash, o) {
  const f = frame(name, x, W, H), M = o.m, w = W - 2 * M, story = H === 1920;
  const photo = image({ hash, x:0, y:0, w:W, h:H, name:"צילום" }); f.appendChild(photo);

  const bottom = story ? H - 340 : H - M;
  const lw = story ? 235 : 160, lh = Math.round(lw / LOGO_AR);
  const L = logo(lw, M, bottom - lh);                // בסטורי החלק העליון שייך לצילום, ולכן גם שם הלוגו בשורה התחתונה

  const credit = text({ chars:CONTENT.credit, font:ROLE.reg, size:o.small, color:T.inkFaint, x:M + lw + 32, y:0, w:w - lw - 32, name:"קרדיט" });
  credit.y = bottom - credit.height;
  const byline = text({ chars:CONTENT.byline, font:ROLE.semi, size:o.byline, color:T.inkSoft, x:credit.x, y:0, w:credit.width, name:"שם הכותב/ת" });
  byline.y = credit.y - 10 - byline.height;

  const title = text({ chars:CONTENT.title, font:headFont(CONTENT.title), size:o.max, color:T.ink, x:M, y:0, w, lh:o.lh, name:"כותרת" });
  const size = fit(title, { max:o.max, min:52, lines:o.lines, lh:o.lh });
  title.y = Math.min(byline.y, bottom - lh) - o.gap - title.height;
  if (CONTENT.mark && !CONTENT.label) markWords(title, CONTENT.mark);

  let label = null;
  if (CONTENT.label) {
    const L0 = { chars:CONTENT.label, font:labelFont(CONTENT.label), size:o.label, y:title.y - 24 - Math.round(o.label * 1.3) };
    label = T.dark ? [text({ ...L0, color:MARKER, x:M, w, name:"תווית" })] : markStrip({ ...L0, right:W - M, pad:14 });
  }
  const top = label ? label[0].y : title.y;
  photo.resize(W, Math.min(H, Math.round(top + 0.12 * H + 60)));   // הצילום נגמר רק אחרי שההצללה אטומה, אחרת נראה קו
  f.appendChild(shade(W, H, top, o.ramp));
  for (const n of [...(label || []), title, byline, credit, L]) if (n) f.appendChild(n);
  page.appendChild(f);
  return { name, id:f.id, chars:title.characters, size, top:Math.round(top), bottom:Math.round(credit.y + credit.height) };
}

const post = { m:72, max:104, lines:4, lh:104, gap:36, label:44, byline:30, small:22, ramp:300 };
const r = [
  build("whatsapp-1080x1080",  0,    1080, 1080, IMG.sq,    post),
  build("instagram-1080x1350", 1260, 1080, 1350, IMG.feed,  { ...post, lines:5 }),
  build("ig-story-1080x1920",  2520, 1080, 1920, IMG.story, { ...post, m:90, lines:6, small:24, byline:34 }),
];
```

## 4. בדיקות בסוף הסקריפט

```javascript
const titlesIdentical = new Set(r.map(x => x.chars)).size === 1;
const sizesOk = r.every(x => x.size !== null);                       // null: הכותרת לא נכנסה
const s = r.find(x => x.name.startsWith("ig-story"));
const storyMarginsOk = s.top >= 250 && s.bottom <= 1580;             // לוגו במרכז העליון: הטקסט מתחיל מתחתיו, ב-354
return { fontFallback, trialCuts, titlesIdentical, sizesOk, storyMarginsOk, frames:r };
```

את מה שהקוד לא רואה בודקים בצילום מסך: פנים או שלט שהטקסט מכסה, מילה יתומה, צירוף שנשבר, מקף בקצה הלא נכון, קו בסוף התמונה, וקריאות ב-120 פיקסלים.
