# Build Graphics Page - תבנית Figma לעמוד הגרפיקות (HaMakom DS 2026, מצב קמפיין)

> עמוד Figma אחד עם 3 פריימים ממותגים לכתבה: whatsapp-1080x1080,
> instagram-1080x1350, ig-story-1080x1920. ראה גם SKILL.md ואת מקור האמת
> `../../../design-system/HAMAKOM-DS-2026.md`.
> מצב קמפיין: רקע `bg` #141413, צילום בדואוטון, כותרת Graphik HLAR 700 (או HaMakom 400
> גדול כשהמחרוזת בתוך הרשימה הלבנה), לוגו תלת-לשוני. הגרפיקה היא cover-style: תמונה
> full-bleed + הצללה בצבע `bg` + טקסט.

---

## Flow

```
1. whoami -> planKey
2. create_new_file (editorType=design)
3. upload_assets לתמונה, בלי nodeId -> שמור imageHash
   (אם הדואוטון מיוצר מראש בקוד - מעלים את הקובץ המעובד)
4. use_figma (עם פרמטר description!) -> בונה 3 פריימים עם ה-imageHash
5. פריים בדיקה לכיול titleSize (מקף!) -> get_screenshot -> קובעים גודל -> מוחקים אותו
6. get_screenshot על 3 הפריימים ל-QA
```

**`use_figma` דורש `description`.** בלי הפרמטר הקריאה נופלת ב-validation error
לפני שהיא רצה. אין קשר לתוכן הסקריפט.

---

## עקרונות עיצוב

1. **3 פורמטים תמיד**: whatsapp 1:1, instagram 4:5, ig-story 9:16.
2. **אינסטגרם = 1080x1350** (4:5 פיד, לא ריבוע. וואטסאפ נשאר ריבוע).
3. **תמונה אחת לכולם**: אותה תמונת og/featured של הכתבה, full-bleed.
4. **לוגו תלת-לשוני על רקע כהה** (`logo-trilingual-on-dark.svg`), לפי DS סעיף 5:
   - פוסט (1080x1080 ו-1080x1350): פינה שמאלית תחתונה, רוחב 160, שוליים 72.
   - סטורי: מרכז עליון, רוחב 235, 250 מהקצה העליון.
5. **שוליים** (DS סעיף 6): פוסט 72 מכל צד. סטורי 250 למעלה, 340 למטה, 90 בצדדים. בסטורי אין
   טקסט ב-340 התחתונים וב-250 העליונים (פרט ללוגו).
6. **כותרת ו-byline בלבד** מעל ה-chrome: אין קיקר, אין lede, אין משנה, אין תגית קטגוריה.
7. **הכותרת צמודה ל-byline**: `titleGap = 0`. ממקמים מלמטה למעלה, והכותרת היא האלמנט העליון.
8. **byline = שם הכותב/ת בלבד** (בלי "מאת:", בלי סוג אחרי השם), Graphik HLAR 600. הצבע קובע את
   המדור: כתבה או דיווח `accent` #D97757, טור דעה `section-opinion` #A98CC0, תחקיר
   `section-investigations` #83A25D.
9. **הצללה מעוגנת בכותרת** בצבע `bg`: `p3 = titleFrac + 0.036`, `p2 = p3 - 0.327`. 65 עד 70
   אחוז מהחלק העליון של התמונה גלויים לגמרי.
10. **כותרת = h1 verbatim**, לא `og:title`, לא קיצור.
11. **צילום בדואוטון** לפי גוון המדור: `duo-03` #AC604C לדיווח, `duo-02` #785C8C לדעה,
    `duo-01` #788A5C לתחקיר, על בסיס `duo-base` #0E0D0B. גוון אחד ליצירה.
12. **אין פס חתימה ואין שורת כתובת.** credit צילום (`ink-soft`) בשורה התחתונה של הטקסט.
    תמונת AI או המחשה: בלי credit.

---

## כותרת - שני חוקים

**א. h1 verbatim.** הכותרת היא ה-h1 של הכתבה, מילה במילה. אסור `og:title` (SEO), אסור
לקצר או לשפץ.

**ב. `titleSize` נקבע במדידה, לא בהעתקה מהקונפיג.** אם הכותרת מכילה מקף מפריד ו-Figma שובר
את השורה שם, המקף קופץ לקצה הלא נכון ונראה כמו טעות. בונים פריים בדיקה עם 4 עד 5 גדלים,
מצלמים, בוחרים את הגדול ביותר שבו המקף תקין ואין מילה יתומה, ומוחקים את פריים הבדיקה.
הנימוק המלא ב-SKILL.md.

---

## תבנית JS (להזריק ל-use_figma)

```javascript
// ============================ INPUTS ============================
const HERO_IMAGE_HASH = "<from upload_assets of cover image>";
const hex = h => ({ r:parseInt(h.slice(1,3),16)/255, g:parseInt(h.slice(3,5),16)/255, b:parseInt(h.slice(5,7),16)/255 });
const C = {
  bg: hex("#141413"), ink: hex("#F3EFE9"), inkSoft: hex("#B5B5B0"),
  accent: hex("#D97757"), opinion: hex("#A98CC0"), investigations: hex("#83A25D"),
  duoBase: hex("#0E0D0B"),
  duo: { news: hex("#AC604C"), opinion: hex("#785C8C"), investigations: hex("#788A5C") },
};
const SECTION = "news";            // "news" | "opinion" | "investigations" - קובע byline ודואוטון
const TREATMENT = "duotone-figma"; // "duotone-figma" | "preprocessed" | "none" (ראה SKILL.md)
const HEADLINE = "graphik";        // "graphik" (700) | "hamakom" (400, רק אם המחרוזת בתוך הרשימה הלבנה)
const CONTENT = {
  title:  "הכותרת המלאה של הכתבה מילה במילה",   // h1 verbatim, האלמנט העליון
  byline: "שם הכותב/ת",                          // שם בלבד, בלי "מאת:" ובלי סוג
  credit: "צילום: ... (verbatim מה-figcaption)",  // null בתמונת AI או המחשה
};
const bylineColor = { news: C.accent, opinion: C.opinion, investigations: C.investigations }[SECTION];

// ============================ FONTS (DS סעיף 4, ללא שינוי) ============================
const fonts = await figma.listAvailableFontsAsync();
const AV = new Set(fonts.map(f => f.fontName.family + "||" + f.fontName.style));
const FB = {family:"Inter", style:"Regular"};
const pick = c => c.find(x => AV.has(x.family+"||"+x.style)) || c[c.length-1] || FB;
const ROLE = {
  display: pick([{family:"HaMakom",style:"Regular"},FB]),
  reg:     pick([{family:"Graphik HLAR",style:"Regular"},{family:"Graphik HLAR Regular",style:"Regular"},FB]),
  med:     pick([{family:"Graphik HLAR",style:"Medium"},{family:"Graphik HLAR Medium",style:"Regular"},FB]),
  semi:    pick([{family:"Graphik HLAR",style:"Semibold"},{family:"Graphik HLAR Semibold",style:"Regular"},FB]),
  bold:    pick([{family:"Graphik HLAR",style:"Bold"},{family:"Graphik HLAR Bold",style:"Regular"},FB]),
  mag:     pick([{family:"Publico Headline Hebrew",style:"Medium"},{family:"Publico Headline Hebrew Medium",style:"Regular"},FB]),
  mag900:  pick([{family:"Publico Headline Hebrew",style:"Black"},{family:"Publico Headline Hebrew Black",style:"Regular"},FB]),
};
// כיסוי הגליפים של HaMakom (DS סעיף 3): מחרוזת עם תו שלא מכוסה נופלת ל-Graphik 700, לעולם לא ל-Publico
const HM_RE = /^[א-ת־׳״ !"#%'()*+,\-.\/0-9:;=?@\[\]·–…₪ACDEFGHIJKLMNOPRSTUVWacdefghijklmnoprstuvw\n]*$/;
const hamakomOK = s => HM_RE.test(s);
const dispFont = text => (ROLE.display.family==="HaMakom" && hamakomOK(text)) ? ROLE.display : ROLE.bold;
for (const r of Object.values(ROLE)) { try{ await figma.loadFontAsync(r);}catch(e){} }
const fontFallback = Object.values(ROLE).some(r => r.family==="Inter");      // כשל אמיתי
const trialCuts    = Object.values(ROLE).some(r => /TRIAL/.test(r.family));  // לציין בלבד
const titleFont = (HEADLINE==="hamakom") ? dispFont(CONTENT.title) : ROLE.bold;

// ============================ PAGE ============================
const graphicsPage = figma.createPage();
graphicsPage.name = "Graphics - פורמטים";
await figma.setCurrentPageAsync(graphicsPage);

// קרא את הקובץ והדבק כאן את תוכנו כמו שהוא (הצבע בא מהקובץ, לא צובעים בקוד):
// design-system/assets/logo/logo-trilingual-on-dark.svg  (viewBox 0 0 1270.0 559.6)
const LOGO_SVG = `<...paste the SVG file contents verbatim...>`;
const LOGO_ASPECT = 1270.0 / 559.6;

// ============================ HELPERS ============================
function rect({ x, y, w, h, color, fills, opacity = 1 }) {
  const r = figma.createRectangle(); r.x=x; r.y=y; r.resize(w,h);
  if (fills) r.fills=fills; else r.fills=[{type:"SOLID",color,opacity}]; return r;
}
async function txt(o) {
  const t = figma.createText();
  const fn = o.font || ROLE.reg;
  try { t.fontName=fn; } catch(e){ t.fontName={family:"Inter",style:"Regular"}; }
  t.fontSize=o.size; if(o.lhPct) t.lineHeight={unit:"PERCENT",value:o.lhPct};
  if(o.letterSpacing!=null) t.letterSpacing={unit:"PIXELS",value:o.letterSpacing};
  t.characters=o.chars; t.textAlignHorizontal=o.align; t.fills=[{type:"SOLID",color:o.color}];
  t.textAutoResize="HEIGHT";           // חובה לפני resize, אחרת הטקסט נחתך
  t.resize(o.w, t.height);
  t.x=o.x; t.y=o.y; return t;
}
function makeLogo(w) {
  const node = figma.createNodeFromSvg(LOGO_SVG);   // צבע הלוגו בא מה-SVG. לא צובעים ולא בונים מטקסט
  node.resize(w, Math.round(w/LOGO_ASPECT)); node.name="logo"; return node;
}
// הצללה מעוגנת בכותרת, בצבע bg: היחסים 0.036 / 0.327
function gradientFor(titleFrac) {
  const p3 = titleFrac + 0.036;
  const p2 = Math.max(0.001, p3 - 0.327);
  return { type:"GRADIENT_LINEAR", gradientTransform:[[0,1,0],[-1,0,1]], gradientStops:[
    { position:0.0, color:{...C.bg,a:0.0} },
    { position:p2,  color:{...C.bg,a:0.0} },
    { position:p3,  color:{...C.bg,a:0.72} },
    { position:1.0, color:{...C.bg,a:1.0} },
  ]};
}

// ============================ BUILD FRAME ============================
// o.kind: "post" | "story". מלמטה למעלה:
//   post : שורת תחתית (לוגו שמאל + credit ימין) -> byline -> כותרת (gap 0)
//   story: credit -> byline -> כותרת (gap 0); הלוגו במרכז העליון, 250 מהקצה
async function buildGraphic(name, posX, posY, W, H, o) {
  const story = o.kind === "story";
  const M  = story ? 90 : 72;               // שוליים צדדיים
  const textBottom = story ? H - 340 : H - 72;
  const textW = W - 2*M;
  const frame = figma.createFrame(); frame.name=name; frame.resize(W,H);
  frame.x=posX; frame.y=posY; frame.fills=[{type:"SOLID",color:C.bg}]; frame.clipsContent=true;

  // 1. תמונה full-bleed + טיפול דואוטון
  const photo = rect({ x:0, y:0, w:W, h:H, color:C.bg }); photo.name="photo";
  const imgPaint = { type:"IMAGE", scaleMode:"FILL", imageHash:HERO_IMAGE_HASH };
  if (TREATMENT === "duotone-figma") imgPaint.filters = { saturation:-1 };   // קירוב בלבד, ראה SKILL.md
  photo.fills=[imgPaint]; frame.appendChild(photo);
  if (TREATMENT === "duotone-figma") {          // קירוב זמני של דואוטון: הסרת רוויה ושכבת גוון
    const tone = rect({ x:0, y:0, w:W, h:H, color:C.duo[SECTION] }); tone.name="duotone-approx";
    tone.blendMode = "MULTIPLY"; frame.appendChild(tone);
  }

  // 2. שורת תחתית
  let rowTop;                                // תחתית אזור הטקסט שמעל השורה
  const logoW = story ? 235 : 160;
  const logo = makeLogo(logoW);
  if (story) {
    logo.x = Math.round((W - logoW)/2); logo.y = 250;            // מרכז עליון, 250 מהקצה
    frame.appendChild(logo);
  } else {
    logo.x = M; logo.y = H - 72 - logo.height;                   // פינה שמאלית תחתונה
    frame.appendChild(logo);
  }
  let credit = null;
  if (CONTENT.credit) {                      // צילום בלבד, תמונת AI בלי credit
    credit = await txt({ chars:CONTENT.credit, font:ROLE.reg, size:o.creditSize, color:C.inkSoft,
      x: story ? M : W - M - o.creditW, y:0, w: story ? textW : o.creditW, align:"RIGHT" });
    credit.y = textBottom - credit.height;   // בסטורי: תחתית אזור הטקסט (H-340). בפוסט: על שורת הלוגו
    frame.appendChild(credit);
  }
  rowTop = story ? (credit ? credit.y : textBottom) : (logo.y);

  // 3. byline - שם בלבד, בצבע המדור
  const byline = await txt({ chars:CONTENT.byline, font:ROLE.semi, size:o.bylineSize,
    color:bylineColor, x:M, y:0, w:textW, align:"RIGHT" });
  byline.y = rowTop - o.bylineGap - byline.height; frame.appendChild(byline);

  // 4. כותרת verbatim, צמודה ל-byline (gap 0), האלמנט העליון
  const title = await txt({ chars:CONTENT.title, font:titleFont, size:o.titleSize,
    color:C.ink, x:M, y:0, w:textW, align:"RIGHT", lhPct:108 });
  title.y = byline.y - title.height; frame.appendChild(title);

  // 5. הצללה לפי מיקום הכותרת בפועל: מעל התמונה, מתחת לטקסט ולוגו
  const grad = rect({ x:0, y:0, w:W, h:H, fills:[gradientFor(title.y / H)] });
  grad.name = "gradient";
  frame.insertChild(TREATMENT === "duotone-figma" ? 2 : 1, grad);

  graphicsPage.appendChild(frame);
  return { id:frame.id, photoId:photo.id, titleId:title.id,
    titleH:Math.round(title.height), titleFrac:+(title.y/H).toFixed(3), chars:title.characters,
    topOfText:Math.round(title.y), bottomOfText:Math.round(textBottom) };
}

// ============================ 3 FORMATS (W=1080) ============================
// titleSize = נקודת פתיחה. כייל לפי בדיקת המקף לפני שמוסרים.
const r1 = await buildGraphic("whatsapp-1080x1080", 0, 0, 1080, 1080, {
  kind:"post", titleSize:70, bylineSize:30, bylineGap:28, creditSize:20, creditW:520 });

const r2 = await buildGraphic("instagram-1080x1350", 1260, 0, 1080, 1350, {
  kind:"post", titleSize:70, bylineSize:30, bylineGap:28, creditSize:20, creditW:520 });

const r3 = await buildGraphic("ig-story-1080x1920", 2520, 0, 1080, 1920, {
  kind:"story", titleSize:80, bylineSize:38, bylineGap:20, creditSize:22, creditW:900 });

// אימות שקט: הכותרת חייבת להיות זהה תו-בתו בשלושת הפריימים
const titlesIdentical = new Set([r1,r2,r3].map(r=>r.chars)).size === 1;
// אימות שוליים בסטורי: תחתית הטקסט <= 1580, ראש הכותרת >= 250 + גובה הלוגו
const storyMarginsOk = r3.bottomOfText <= 1920-340 && r3.topOfText >= 250 + Math.round(235/LOGO_ASPECT);

return { status:"ok", pageId:graphicsPage.id, fontFallback, trialCuts, titlesIdentical, storyMarginsOk,
  resolved:ROLE, frames:[r1,r2,r3], createdNodeIds:[r1.id,r2.id,r3.id] };
```

---

## Gotcha - תמונה לא מופיעה אחרי upload_assets

`upload_assets({nodeId})` בעמוד שאינו currentPage מחזיר `success:true` אבל לא מחיל את
ה-fill. הפתרון: `upload_assets` **ללא nodeId** (פעם אחת) -> imageHash, ואז להשתמש בו
ישירות בסקריפט (כמו בתבנית), או:

```javascript
const HASH = "<from upload>";
for (const id of ["1:4","1:36","1:67"]) {
  const node = await figma.getNodeByIdAsync(id);
  node.fills = [{ type:"IMAGE", scaleMode:"FILL", imageHash:HASH }];
}
```

ה-URL שמוחזר מ-`upload_assets` הוא `submitUrl`: צריך POST של הקובץ עליו
(`curl -F "file=@..."`), והתשובה מחזירה את ה-`imageHash`.

---

## עיצוב - כן ולא

כן: תמונה full-bleed בדואוטון, הצללה בצבע `bg` מעוגנת בכותרת, כותרת Graphik 700 בצבע `ink`
צמודה ל-byline כאלמנט העליון, byline של שם בלבד בצבע המדור, לוגו תלת-לשוני במיקום לפי
הפורמט, credit בצבע `ink-soft`.

לא: פס חתימה, שורת כתובת ליד הלוגו, כל שכבת טקסט מעל הכותרת (קיקר, lede, משנה, תגית
קטגוריה), "מאת:" או סוג ב-byline, Publico בכותרת, כותרת באמצע הפריים, רווח בין הכותרת
ל-byline, אינסטגרם ריבוע (פיד = 4:5), הצללה שמחשיכה מעל אזור הטקסט, פורמט רביעי, נפילה
ל-Inter, טקסט ב-340 התחתונים או ב-250 העליונים בסטורי.

---

## פלט QA

`get_screenshot` על 3 הפריימים: תמונה נראית (65 עד 70 אחוז עליונים גלויים), המקף בכותרת
במקום הנכון, אין מילה יתומה בשורה אחרונה, הכותרת זהה תו-בתו בשלושת הפריימים, byline בצבע
המדור, פונטים לא Inter, אין פס חתימה, הלוגו במיקום לפי הפורמט, בסטורי `storyMarginsOk`,
ופריימי בדיקה זמניים נמחקו.
