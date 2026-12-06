# Build Figma Simple - בילדר קרוסלה (HaMakom DS 2026, מצב קמפיין)

> **מימוש ייחוס של ברירות המחדל, לא שבלונה.** הקונספט של כל קרוסלה נקבע מחדש (SKILL.md,
> שלב 3). משתמשים בפונקציות כנקודת פתיחה, ומשנים או מחליפים אותן לפי הקונספט שאושר.

> **קרא קודם** את `../../../design-system/HAMAKOM-DS-2026.md` (מקור האמת) ואת SKILL.md.
> מצב קמפיין: רקע `bg` #141413, טקסט `ink` #F3EFE9, אקסנט `accent` #D97757, כפתור `action`
> #5E7344. פונטים: HaMakom 400 (תצוגה, רשימה לבנה), Graphik HLAR 400/500/600/700, ו-Publico
> Headline Hebrew 500/900 רק לציטוט מגזיני אחד. לוגו תלת-לשוני. **אין פס חתימה ואין שורת כתובת
> ליד הלוגו.**

---

## תהליך עבודה - צ'ק-ליסט

```
[ ] שלוף את הכתבה (WP REST: /wp-json/wp/v2/posts?slug=<slug>&_embed)
[ ] חלץ: h1 verbatim, byline, פסקאות גוף, og/featured image, נתון-מחץ, ציטוט סיום
[ ] תמצת ל-8-10 שקפים: בחר את קו הסיפור, השמט פרוצדורה/תגובות מלאות/רקע משני
      ~300-450 תווים לשקף. השמטת משפטים מותרת, שכתוב משפט שנשאר - אסור
[ ] *** חוסם *** בדוק תמונות מקומיות לפני כל הורדה מהרשת:
      ls -t ~/Downloads | head -25          <- קבצי F<YYMMDD><XX><NNN>.jpg = פלאש 90 שהוכנו מראש
      ls -d ~/Downloads/*<שם-הכתבה>*        <- תיקייה על שם הכתבה = ייצוא קודם, לא מקור
      ls ~/Documents/המקום/
[ ] הקטן מקורות גדולים: sips -Z 2560 <file>  (מגבלת upload 10MB)
[ ] התקן HaMakom-Regular + Graphik HLAR + Publico אם חסרים (cp מ-design-system/assets/fonts)
[ ] הכן דואוטון לתמונות העיתונאיות (מעובד בקוד, או קירוב ב-Figma; ראה למטה)
[ ] צור Figma file: create_new_file editorType=design
[ ] use_figma -> בנה Carousel: cover + PS/PSData + IMG (עם quote בסיום) + CTA
[ ] upload_assets: hero -> cover-hero-image (הלוגו נטען מ-SVG, לא צריך upload)
[ ] get_screenshot ל-QA (cover + פסקה + דאטה + CTA)
[ ] הצע קאפשיין לפוסט
```

**קרדיטים לפי ראשי התיבות בשם קובץ פלאש 90** (`F<YYMMDD><XX><NNN>.jpg`):

| קוד | קרדיט מלא |
|-----|-----------|
| `CG` | צילום: חיים גולדברג/פלאש 90 |
| `YS` | צילום: יונתן סינדל/פלאש 90 |
| `TN` | צילום: תומר נויברג/פלאש 90 |

קוד לא מוכר: שם הצלם מהמטא-דאטה (`mdls -name kMDItemDescription -name kMDItemAuthors`).

---

## פלטה + פונטים - prelude (תמיד אותו)

```javascript
// ---------- צבעים: טוקני DS (סעיף 2) לפי תפקיד, hex בלבד ----------
const hex = h => ({ r:parseInt(h.slice(1,3),16)/255, g:parseInt(h.slice(3,5),16)/255, b:parseInt(h.slice(5,7),16)/255 });
const C = {
  bg: hex("#141413"), surface: hex("#1C1C17"), line: hex("#2E2E27"),
  ink: hex("#F3EFE9"), inkSoft: hex("#B5B5B0"),
  paper: hex("#F3EFE9"), inkOnPaper: hex("#141413"), inkSoftOnPaper: hex("#6B6A63"),
  action: hex("#5E7344"), onAction: hex("#FFFFFF"),
  highlight: hex("#A9B98E"), accent: hex("#D97757"),
  opinion: hex("#A98CC0"), investigations: hex("#83A25D"),
  // גרסאות בהירות לשימוש על paper
  accentOnPaper: hex("#C2562F"), highlightOnPaper: hex("#4F5E38"), opinionOnPaper: hex("#5E4476"),
  duoBase: hex("#0E0D0B"),
  duo: { investigations: hex("#788A5C"), opinion: hex("#785C8C"), news: hex("#AC604C") },
};
const SECTION = "news";   // "news" | "opinion" | "investigations": קובע byline וגוון דואוטון
// ערכת צבעים לשקף לפי המשטח שלו: "bg" (ברירת מחדל) או "paper" (השקף הבהיר היחיד)
function theme(mode){
  return mode === "paper"
    ? { bg:C.paper, fg:C.inkOnPaper, soft:C.inkSoftOnPaper, accent:C.accentOnPaper, hi:C.highlightOnPaper, logo:"Light" }
    : { bg:C.bg,    fg:C.ink,        soft:C.inkSoft,        accent:C.accent,        hi:C.highlight,        logo:"Dark" };
}
const bylineColor = { news:C.accent, opinion:C.opinion, investigations:C.investigations }[SECTION];

// ---------- פונטים: DS סעיף 4, ללא שינוי ----------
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
const fontFallback = Object.values(ROLE).some(r => r.family==="Inter");
const trialCuts    = Object.values(ROLE).some(r => /TRIAL/.test(r.family));
// לוג לריצה הראשונה: איזה זוג (family,style) נפתר בפועל, במקום לנחש את שמות Figma
console.log("fonts resolved:", JSON.stringify(ROLE), "fallback:", fontFallback, "trial:", trialCuts);
```

הערות:
- **HaMakom רק במשקל 400**, לתצוגה בלבד: כותרת גדולה, מספר-מחץ, תגית. לא לגוף ולא לכפתורים.
- **Publico (`ROLE.mag`, `ROLE.mag900`) פעם אחת בקרוסלה**, בציטוט או בכותרת המגזינית היחידה.
  בכל מקום אחר: Graphik.
- אם Figma חושף רק חיתוכי TRIAL, מוסיפים אותם כמועמד לפני `FB` ב-`pick` ומדווחים
  `trial_cuts_used`.

---

## Helpers - תמיד אותם

```javascript
// הדבק את תוכן קובצי ה-SVG כמו שהם (design-system/assets/logo/). הצבע בא מהקובץ ולא נצבע בקוד.
const LOGO_SVG = {
  trilingualDark:  `<...logo-trilingual-on-dark.svg...>`,    // viewBox 1270.0 x 559.6
  trilingualLight: `<...logo-trilingual-on-light.svg...>`,
  squareDark:      `<...logo-square-on-dark.svg...>`,        // viewBox 826.779 x 981.533
  squareLight:     `<...logo-square-on-light.svg...>`,
};
const ASPECT = { trilingual: 1270.0/559.6, square: 826.779/981.533 };
const W = 1080, H = 1350, M = 72;            // קנבס 4:5, שוליים 72 (DS סעיף 6: פוסט 64 עד 80)
const BOTTOM = H - M;                        // 1278: קו תחתית אזור הלוגו

function NF(name, mode){ const f=figma.createFrame(); f.name=name; f.resize(W,H); f.y=0;
  f.fills=[{type:"SOLID",color:theme(mode).bg}]; f.clipsContent=true; return f; }

function R(o){ const r=figma.createRectangle(); r.x=o.x; r.y=o.y; r.resize(o.w,o.h);
  if(o.fills) r.fills=o.fills; else r.fills=[{type:"SOLID",color:o.color,opacity:o.opacity==null?1:o.opacity}];
  if(o.cornerRadius!=null) r.cornerRadius=o.cornerRadius; if(o.blend) r.blendMode=o.blend; return r; }

async function T(o){ const t=figma.createText();
  // o.font = ROLE.* או dispFont(text). בלי o.font: Graphik 400
  try{t.fontName=o.font||ROLE.reg;}catch(e){t.fontName={family:"Inter",style:"Regular"};}
  t.fontSize=o.size; if(o.lhPct) t.lineHeight={unit:"PERCENT",value:o.lhPct};
  if(o.letterSpacing!=null) t.letterSpacing={unit:"PIXELS",value:o.letterSpacing};
  t.characters=o.chars; t.textAlignHorizontal=o.align; t.fills=[{type:"SOLID",color:o.color,opacity:o.opacity==null?1:o.opacity}];
  t.textAutoResize="HEIGHT"; t.x=o.x; t.y=o.y; t.resize(o.w,t.height); return t; }

// לוגו מנכס ה-SVG. kind: "trilingual" | "square"; shade: "Dark" (רקע כהה) | "Light" (משטח paper)
// פוסט: התלת-לשוני בפינה שמאלית תחתונה ברוחב 160 (DS סעיף 5). ריבועי רק לפוטר קטן.
function LOGO(f, kind, shade, w, x, y){
  const n=figma.createNodeFromSvg(LOGO_SVG[kind+shade]);
  n.resize(w, Math.round(w/ASPECT[kind])); n.x=x; n.y=y; n.name="logo"; f.appendChild(n); return n; }

// פוטר שקף תוכן: לוגו ריבועי קטן בפינה שמאלית תחתונה. אין פס חתימה ואין שורת כתובת.
function FOOT(f, mode){ const lh=56;
  return LOGO(f,"square",theme(mode).logo, Math.round(lh*ASPECT.square), M, BOTTOM-lh); }
const CONTENT_BOTTOM = BOTTOM - 56 - 28;     // 1194: מתחת לזה אין טקסט בשקפי תוכן

// הצללה בצבע bg, מעוגנת בגובה העוגן (תחתית הכותרת או הכיתוב): היחידה המותרת (DS סעיף 7)
function shade(f, anchorY){ const lf=anchorY/H;
  const g=R({x:0,y:0,w:W,h:H,color:C.bg});
  g.fills=[{type:"GRADIENT_LINEAR",gradientTransform:[[0,1,0],[-1,0,1]],gradientStops:[
    {position:0,color:{...C.bg,a:0}},{position:Math.max(0.01,lf-0.07),color:{...C.bg,a:0}},   // שקוף עד ~7% מעל העוגן
    {position:lf,color:{...C.bg,a:0.72}},{position:1,color:{...C.bg,a:1}}]}];                 // אלפא מלא רק בתחתית
  return g; }

// צילום עיתונאי בדואוטון לפי גוון המדור. עדיף מעובד בקוד לפני upload (hamakom-graphic/SKILL.md).
// הקירוב כאן: הסרת רוויה + מלבן בגוון הדואוטון במצב MULTIPLY. קירוב זמני: אין מיפוי צללים ל-duo-base ואין רעש.
// ראיות (צילומי מסך, מסמכים, אינפוגרפיקות, וידאו) לא עוברות טיפול.
function photoNode(f, name, imageHash, treat){
  const img=R({x:0,y:0,w:W,h:H,color:C.bg}); img.name=name;
  const paint={type:"IMAGE",scaleMode:"FILL",imageHash};
  if(treat==="duotone-figma") paint.filters={saturation:-1};
  img.fills=[paint]; f.appendChild(img);
  if(treat==="duotone-figma"){ const t=R({x:0,y:0,w:W,h:H,color:C.duo[SECTION],blend:"MULTIPLY"}); t.name="duotone-approx"; f.appendChild(t); }
  return img; }
const TREAT = "duotone-figma";   // "duotone-figma" | "preprocessed" (הקובץ שהועלה כבר דואוטון) | "none" (לא קמפיין)
```

---

## קאבר (image, full-bleed)

הטקסט ממוקם **מלמטה למעלה** (שורת לוגו -> byline -> כותרת), כך שהכותרת נמוכה ככל שניתן,
וההצללה מחושבת לפי מיקום הכותרת בפועל, כדי שלא תסתיר את התמונה (65 עד 70 אחוז מהחלק העליון
נשארים גלויים לגמרי).

הקאבר נושא **שני אלמנטים בלבד**: כותרת (h1 verbatim, גם כשהיא ציטוט) ו-**byline = שם
הכותב/ת בלבד** בצבע המדור. אין משנה, אין lede, אין תגית קטגוריה.

```javascript
const HERO = "<imageHash מה-upload>";
const cover=NF("00-cover");
photoNode(cover,"cover-hero-image",HERO,TREAT);
const logoH = Math.round(160/ASPECT.trilingual);                  // 70
// שורת תחתית: לוגו תלת-לשוני בפינה שמאלית (רוחב 160) + credit מימין
const rowTop = BOTTOM - logoH;                                    // 1208
const cr=await T({chars:CREDIT,font:ROLE.reg,size:20,color:C.inkSoft,x:W-M-520,y:0,w:520,align:"RIGHT"});
cr.y = BOTTOM - cr.height;
// byline: שם בלבד, בצבע המדור. מעל שורת הלוגו
const byline=await T({chars:BYLINE,font:ROLE.semi,size:28,color:bylineColor,x:M,y:0,w:W-2*M,align:"RIGHT"});   // "סיון תהל"
byline.y = rowTop - 28 - byline.height;
// כותרת h1 verbatim: Graphik 700, או HaMakom 400 אם כל המחרוזת ברשימה הלבנה וביקשו תצוגה
const titleFont = ROLE.bold;                                      // לתצוגה בהמרה: dispFont(TITLE)
const tSize = TITLE.length<=30 ? 72 : TITLE.length<=50 ? 64 : 56; // נקודת פתיחה; Graphik 700 רחב: לבדוק בצילום
const title=await T({chars:TITLE,font:titleFont,size:tSize,color:C.ink,x:M,y:0,w:W-2*M,align:"RIGHT",lhPct:108});
title.y = byline.y - 16 - title.height;
cover.appendChild(shade(cover, title.y));                          // הצללה: מעל התמונה, מתחת לטקסט
cover.appendChild(title); cover.appendChild(byline); cover.appendChild(cr);
LOGO(cover,"trilingual","Dark",160,M,rowTop);                      // פינה שמאלית תחתונה
figma.currentPage.appendChild(cover);
// אין קיקר, lede או משנה. אין פס חתימה
```

---

## שקף-פסקה - רקע bg, Graphik 400, מיושר-לעליון

בלי קיקר קטגוריה ובלי אינדקס `NN / TOTAL`. הסימן היחיד בראש השקף הוא **קו האקסנט הקצר**.
אין `total` ואין `kicker` בחתימת הפונקציה. `mode="paper"` הופך את השקף למשטח הנייר
(שבירת רצף של שקפים כהים).

```javascript
const BODY_PT = 48;   // 45-50: טווח התקן

async function PS(idx, text, xPos, mode){
  const th=theme(mode);
  const num=String(idx).padStart(2,"0");
  const f=NF(`${num}-paragraph`,mode); f.x=xPos;
  f.appendChild(R({x:W-M-64,y:148,w:64,h:4,color:th.accent}));   // קו אקסנט קצר: הסימן היחיד בראש
  const body=await T({chars:text,font:ROLE.reg,size:BODY_PT,color:th.fg,x:M,y:182,w:W-2*M,align:"RIGHT",lhPct:160});
  let s=BODY_PT; while(body.height>CONTENT_BOTTOM-182 && s>30){ s-=2; body.fontSize=s; body.resize(W-2*M,body.height); }
  f.appendChild(body);          // מיושר-לעליון (y=182), לא ממורכז אנכית
  FOOT(f,mode);
  figma.currentPage.appendChild(f);
  return f.id;
}
```

**מילוי השקף: כ-300 עד 450 תווים.** השקף מחזיק **תמצית**, לא פסקה מלאה: משמיטים משפטי
המשך, ציטוטים משניים ופירוט פרוצדורלי. **מה שנשאר - בלשון הכותב מילה במילה; אסור לשכתב
משפט שנשאר.** auto-shrink רק אם חורג.

---

## שקף-פסקה עם נתון (`PSData`) - הנתון בתוך הטקסט, לא לבדו

`DSlide` כשקף עצמאי בוטל: הנתון יושב **בתוך** שקף הטקסט שמדבר עליו. שקף נתון נפרד קוטע את
הקריאה. המבנה: פסקה מתומצתת -> **מספר ענק** (HaMakom 400 כשהמחרוזת ברשימה הלבנה, אחרת
Graphik 700) ב-`accent` -> **שורת פירוט** Graphik 700.

```javascript
// גודל המספר מותאם לאורכו: קצר ("6/45") ענק; מחרוזת ארוכה קטנה יותר.
function numSize(s){ const n=String(s).length; return n<=4?200 : n<=6?170 : n<=9?140 : 110; }

async function PSData(idx, text, number, detail, xPos, mode){
  const th=theme(mode);
  const num=String(idx).padStart(2,"0");
  const f=NF(`${num}-psdata`,mode); f.x=xPos;
  f.appendChild(R({x:W-M-64,y:148,w:64,h:4,color:th.accent}));
  const body=await T({chars:text,font:ROLE.reg,size:BODY_PT,color:th.fg,x:M,y:182,w:W-2*M,align:"RIGHT",lhPct:160});
  let s=BODY_PT; while(body.height>560 && s>30){ s-=2; body.fontSize=s; body.resize(W-2*M,body.height); }
  f.appendChild(body);
  // הנתון יושב מתחת לפסקה, לא בשקף משלו
  const big=await T({chars:number,font:dispFont(number),size:numSize(number),color:th.accent,x:40,y:0,w:1000,align:"CENTER",lhPct:100});
  big.y = body.y + body.height + 60;
  f.appendChild(big);
  f.appendChild(await T({chars:detail,font:ROLE.bold,size:32,color:th.fg,x:M,y:big.y+big.height+24,w:W-2*M,align:"CENTER",lhPct:140}));
  FOOT(f,mode);
  figma.currentPage.appendChild(f);
  return f.id;
}
```

---

## שקף-תמונה (photo) - full-bleed לתמונות רגילות

לתמונות עיתונאיות רגילות (פלאש 90, פורטרטים, תמונות הקשר): full-bleed FILL עם כיתוב, בדואוטון.
**זה לא שקף ראיה:** `ISlide` נשאר **לצילומי מסך בלבד** (FIT ללא קרופ, ללא טיפול, "שימוש לפי
סעיף 27א׳"). שקפי `IMG` **לא נספרים כראיה**.

שקפי התמונה **משתלבים בין הפסקאות במיקום ההגיוני בנרטיב**, ליד הפסקה שמדברת על מה שרואים, ולא
נערמים בסוף. **חוק אי-הכפילות חל:** אותה תמונה לא מופיעה בשני שקפים.

**פרמטר `quote` אופציונלי:** ציטוט עדות חזק, בעיקר ציטוט הסיום, נישא על התמונה ולא על שקף
טקסט נפרד. כשיש ציטוט: הוא נכתב ב-45pt `ink` באזור תחתון-אמצעי, וה**כיתוב עולה לראש
השקף** (y=62) כדי לפנות לו את התחתית. אם זהו הציטוט המגזיני היחיד בקרוסלה, אפשר לכתוב אותו
ב-`ROLE.mag` (Publico 500); אחרת ב-`ROLE.semi`.

```javascript
async function IMG(idx, imageHash, caption, credit, xPos, quote, magQuote){
  const num=String(idx).padStart(2,"0");
  const f=NF(`${num}-photo`); f.x=xPos;
  photoNode(f,`photo-${num}`,imageHash,TREAT);
  const rowTop = BOTTOM - Math.round(160/ASPECT.trilingual);     // תחתית אזור הטקסט (שורת הלוגו)
  let anchorY;   // הגובה שממנו ההצללה מתחילה להתעבות
  if (quote){
    // ציטוט עדות: 45pt, אזור תחתון-אמצעי; הכיתוב עולה לראש השקף
    const q=await T({chars:quote,font:magQuote?ROLE.mag:ROLE.semi,size:45,color:C.ink,x:M,y:0,w:W-2*M,align:"RIGHT",lhPct:145});
    q.y = rowTop - 40 - q.height;
    anchorY = q.y; f.appendChild(shade(f,anchorY)); f.appendChild(q);
    f.appendChild(await T({chars:caption,font:ROLE.semi,size:26,color:C.ink,x:M,y:62,w:W-2*M,align:"RIGHT",lhPct:140}));
  } else {
    // בלי ציטוט: כיתוב מעל שורת הלוגו
    const cap=await T({chars:caption,font:ROLE.semi,size:26,color:C.ink,x:M,y:0,w:W-2*M,align:"RIGHT",lhPct:140});
    cap.y = rowTop - 28 - cap.height;
    anchorY = cap.y; f.appendChild(shade(f,anchorY)); f.appendChild(cap);
  }
  const cr=await T({chars:credit,font:ROLE.reg,size:20,color:C.inkSoft,x:W-M-520,y:0,w:520,align:"RIGHT"});
  cr.y = BOTTOM - cr.height; f.appendChild(cr);                  // credit מימין, מול הלוגו
  LOGO(f,"trilingual","Dark",160,M,rowTop);                      // פינה שמאלית תחתונה
  figma.currentPage.appendChild(f);
  return f.id;
}
```

---

## CTA - רקע bg, כפתור action מלבני

```javascript
const cta=NF("NN-cta"); cta.x=ctaX;
// לוגו תלת-לשוני גדול וממורכז (על רקע כהה: הקובץ on-dark). בלי פס חתימה ובלי רצועה
const logoW=560, logoHh=Math.round(logoW/ASPECT.trilingual);
LOGO(cta,"trilingual","Dark",logoW,Math.round((W-logoW)/2),220);
cta.appendChild(await T({chars:"בלי בעלי הון.  בלי פרסומות.",font:ROLE.med,size:42,color:C.ink,x:M,y:640,w:W-2*M,align:"CENTER"}));
cta.appendChild(await T({chars:"בלי בולשיט",font:dispFont("בלי בולשיט"),size:96,color:C.ink,x:M,y:712,w:W-2*M,align:"CENTER",lhPct:110}));  // HaMakom 400 (כל התווים ברשימה הלבנה)
// כפתור קמפיין: action, מלבני, רדיוס 3, טקסט on-action
const btn=R({x:340,y:930,w:400,h:108,color:C.action,cornerRadius:3}); btn.name="btn-action"; cta.appendChild(btn);
cta.appendChild(await T({chars:"לכתבה המלאה",font:ROLE.bold,size:34,color:C.onAction,x:340,y:964,w:400,align:"CENTER"}));
// כתובת האתר: טקסט נפרד מתחת לכפתור, לא ליד הלוגו
cta.appendChild(await T({chars:"HA-MAKOM.CO.IL",font:ROLE.semi,size:24,color:C.inkSoft,x:M,y:1086,w:W-2*M,align:"CENTER",letterSpacing:4}));
figma.currentPage.appendChild(cta);
// לעולם לא "כשציבור מממן, ציבור קובע".
```

(הכפתור ב-`ROLE.bold` ולא ב-HaMakom: HaMakom לא משמש לכפתורים.)

---

## פריסת frames

כל שקף ברוחב 1080 עם מרווח 100, כלומר `x = i * 1180`. cover ב-0, CTA אחרון.

**חלוקה לשקפים:**
- **סה"כ 8-10 שקפים כולל קאבר ו-CTA.** הקרוסלה תמצית, לא הכתבה.
- **כ-300 עד 450 תווים לשקף טקסט.**
- **תמצות מותר, שכתוב אסור:** משמיטים משפטי המשך, ציטוטים משניים, פירוט פרוצדורלי. משפט
  שנשאר - **בלשון הכותב מילה במילה**.
- **מה שנשאר בחוץ במכוון:** תאריכי הגשה והתכתבויות, תגובות רשמיות מלאות, רקע משני.
  הם בכתבה, וה-CTA מפנה אליה.
- הסדר הנרטיבי נשמר. אין שני שקפים רצופים מאותו סוג; שקף `paper` שובר רצף של שקפי `bg`.

---

## ניקוי לפני rebuild (רק frames שנוצרו כאן)

```javascript
for (const c of [...figma.currentPage.children]) {
  const n=c.name||"";
  if (n==="00-cover" || /^\d{2}-paragraph$/.test(n) || /^\d{2}-psdata$/.test(n)
      || /^\d{2}-data$/.test(n)   // שקפי DSlide ישנים: מנוקים אם נשארו מריצה קודמת
      || /^\d{2}-photo$/.test(n) || /^evidence-/.test(n) || n==="NN-cta") c.remove();
}
// frames שנוצרו ידנית (שם בעברית או "unnamed N") - לא נוגעים. אם נערך ידנית - עורכים פריים-פריים.
```

---

## upload_assets - gotcha

1. `upload_assets fileKey count=1 nodeId=<rect>` מחזיר submitUrl.
2. POST הקובץ ל-submitUrl (multipart `file=@...`) מחזיר `imageHash`.
3. אפשר להחיל ידנית: `node.fills=[{type:"IMAGE",scaleMode:"FILL",imageHash:HASH}]`
   (cover hero = FILL; קאטאאוט PNG = FILL על מלבן ביחס הנכון).

---

## פלט - דוגמה

```
קובץ Figma: https://www.figma.com/design/<KEY>
מצב: קמפיין. bg #141413 + accent #D97757 + action #5E7344
פונטים: Graphik HLAR + HaMakom 400 (font_fallback_used: false)
צילום: דואוטון duo-03 (קירוב ב-Figma / מעובד בקוד)

עמוד Carousel: 8-10 שקפים. cover (full-bleed) + פסקאות מתומצתות + PSData + IMG + CTA
```

ואחר כך **תמיד מציעים קאפשיין** לפוסט (בלי אימוג'ים).

---

## שקף קול עם התאמת גודל (`voiceSlide`) - מימוש ייחוס

שקף קול = שורת זהות, תווית הצבעה או עמדה, רקע (משפטי הכתבה), ציטוט מלא עם המסגור שלו, ופואנטה.
הגודל נקבע לפי השטח הפנוי: מתחילים מ-s גדול ומקטינים עד שהבלוק נכנס, ואז ממרכזים אנכית.
(נבנה בקרוסלת "שמונה צעירים", בעקבות הערה על שקפים חצי ריקים וציטוטים תלושים.)

```javascript
// גרסאות סינכרוניות של T ו-R שמקבלות את הפריים (שונות מ-T(o) / R(o) למעלה). הפונטים כבר נטענו.
function vT(f,o){ const t=figma.createText(); t.fontName=o.font; t.fontSize=o.size;
  t.lineHeight={unit:"PERCENT",value:o.lh||130}; t.characters=o.chars; t.textAlignHorizontal="RIGHT";
  t.fills=[{type:"SOLID",color:o.color,opacity:o.op==null?1:o.op}]; t.textAutoResize="HEIGHT";
  t.x=M; t.y=o.y; t.resize(o.w||W-2*M,t.height); f.appendChild(t); return t; }
function vR(f,o){ const r=R({x:o.x,y:o.y,w:o.w,h:o.h,color:o.color,opacity:o.op}); f.appendChild(r); return r; }

// v = {head?, id:[name, label], body:[...], quote:[...], punch:[...], mag?:bool} - כל המחרוזות מילה במילה מהכתבה
// v.mag = true רק בשקף הקול היחיד שמקבל את הציטוט המגזיני (Publico 500). בשאר: Graphik 500
function voiceBuild(f, v, top, s){
  const nodes=[]; const add=n=>{nodes.push(n);return n;}; let y=top;
  // גדלים: כותרת 80, שם 40, תווית 34, גוף 40, ציטוט 50, פואנטה 43
  if(v.head){ let h=add(vT(f,{chars:v.head,font:dispFont(v.head),size:80*s,color:C.accent,y,lh:108})); y+=h.height+28*s; }
  let n=add(vT(f,{chars:v.id[0],font:ROLE.med,size:40*s,color:C.ink,y})); y+=n.height+8;
  n=add(vT(f,{chars:v.id[1],font:ROLE.med,size:34*s,color:C.accent,y})); y+=n.height+34*s;
  for(const b of v.body){ n=add(vT(f,{chars:b,font:ROLE.reg,size:40*s,color:C.ink,op:0.8,y,lh:145})); y+=n.height+24*s; }
  const q0=y; for(const q of v.quote){ n=add(vT(f,{chars:q,font:v.mag?ROLE.mag:ROLE.med,size:50*s,color:C.ink,y,lh:122,w:W-2*M-24})); y+=n.height+14*s; }
  add(vR(f,{x:W-M-7,y:q0+6,w:7,h:y-q0-20*s,color:C.accent}));          // פס ציטוט 7px
  y+=22*s; add(vR(f,{x:M,y,w:W-2*M,h:1,color:C.ink,op:0.25})); y+=30*s;
  for(const p of v.punch){ n=add(vT(f,{chars:p,font:ROLE.med,size:43*s,color:C.ink,y,lh:140})); y+=n.height+12*s; }
  return {nodes,y};
}
function voiceSlide(f, v, top, bottom){      // bottom = CONTENT_BOTTOM (1194)
  let s=1.15, r;
  for(; s>=0.7; s-=0.03){ r=voiceBuild(f,v,top,s); if(r.y<=bottom) break; r.nodes.forEach(n=>n.remove()); }
  const shift=Math.round((bottom-r.y)/2); if(shift>0) r.nodes.forEach(n=>n.y+=shift);   // מרכוז אנכי
  return {scale:s, end:r.y+Math.max(0,shift)};
}
```
