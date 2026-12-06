---
allowed-tools: Read Write Edit Bash Grep Glob WebSearch WebFetch TaskCreate TaskUpdate
name: hamakom-update-card
version: 1.0.0
description: >-
  בונה כרטיס עדכון חי של "המקום הכי חם בגיהנום" ב-Figma - 3 פורמטים
  (update-whatsapp-1080x1080, update-instagram-1080x1350, update-story-1080x1920)
  במצב קמפיין (רקע #141413), עם תמונה full-bleed, pill בצבע action #5E7344,
  שורת עדכון חדה, שורת משנה, byline בצבע accent #D97757 והלוגו התלת-לשוני.
  הפעל כשמבקשים "כרטיס עדכון",
  "עדכון לרשתות", "כרטיס חי", "יום X למצור/למבצע", "תעשה כזה" עם רפרנס של הכרטיס,
  או כשצריך לדווח התפתחות בסיפור מתגלגל שאין לה עדיין כתבה חדשה.
  **זה לא גרפיקת כתבה** - לכותרת h1 של כתבה שפורסמה ראה hamakom-graphic;
  לקרוסלה רב-שקפית ראה hamakom-carousel.
---

# כרטיס עדכון חי - המקום הכי חם בגיהנום

בונה עמוד Figma אחד עם **3 פורמטים** של כרטיס עדכון לסיפור מתגלגל:
`update-whatsapp-1080x1080` · `update-instagram-1080x1350` · `update-story-1080x1920`.

התוצר הוא קובץ Figma שהצוות עורך ומייצא ממנו. **לא מייצרים PNG ב-Pillow.**

---

## חוק 0 - זה לא `hamakom-graphic`

שני הטמפלייטים מתקיימים במקביל ואסור לערבב ביניהם. הבחנה עורכית, לא טעם:

| | `hamakom-graphic` | **כרטיס עדכון (כאן)** |
|---|---|---|
| מתי | כתבה פורסמה באתר | התפתחות בסיפור מתגלגל, לפני/בלי כתבה חדשה |
| כותרת | **h1 verbatim** - אסור לשנות | **שורת עדכון שנכתבת מחדש**, חדה וקצרה |
| קיקר | אסור | **pill** בצבע `action` `#5E7344` ("עכשיו ב<מקום>") |
| שורת משנה | אסורה | **קיימת** - סטטוס במשפט אחד |
| byline | צבע התפקיד לפי סוג | **צבע התפקיד לפי סוג** (`accent` `#D97757` לעדכון וחדשות) |
| לוגו | תלת-לשוני לפי DS סעיף 5 | תלת-לשוני לפי DS סעיף 5 (אותו מיקום) |

אם ביקשו גרפיקה לכתבה שפורסמה - זה הסקיל הלא נכון.

---

## ⚠️ אזהרה עורכית - הכותרת כאן אינה מצוטטת

בניגוד לכל שאר סקילי הוויז'ואלס, הכותרת בכרטיס הזה **נכתבת**, לא מצוטטת. לכן:

1. **כל טענה בכרטיס חייבת מקור.** אם היא לא מגובה בכתבה קיימת של המקום, לומר
   את זה במפורש במסירה: "השורה הזו לא מגובה בכתבה - לא אימתתי אותה."
2. **בלי דרמטיזציה.** "האמבולנס בדרכו לבתים הנצורים" - עובדתי. לא "הרגע הדרמטי
   שבו...". זה גוף תקשורת, לא קרקס.
3. **תיאור שלילי של אדם מזוהה - רק כציטוט מיוחס במפורש לדובר.**
4. **מספרים וסטטוסים** ("יום שלישי למצור", "שלוש משפחות") נספרים מהמקור, לא
   מהזיכרון. יום ראשון ← שני ← שלישי = היום השלישי.

---

## ארבעת שדות הטקסט

```
pill    "עכשיו בקוסרא"                    ← מיקום/הקשר, 2-3 מילים. לא כותרת.
head    "האמבולנס בדרכו לבתים הנצורים"     ← ההתפתחות. שורה אחת, ~28-34 תווים.
sub     "יום שלישי למצור. שלוש משפחות      ← סטטוס. עד ~65 תווים.
         עדיין כלואות, המתנחלים עדיין בשטח"
byline  "<שם הכותב/ת>"                    ← שם בלבד. בלי "מאת:" ובלי סוג אחרי השם.
```

**`head` בשורה אחת.** אם הוא נשבר לשתיים - לקצר את הטקסט, לא להקטין את הפונט.
הכוח של הכרטיס הוא בשורה אחת שנקראת בחצי שנייה.

---

## פלטה ופונטים - מצב קמפיין

מקור-אמת: `../../design-system/HAMAKOM-DS-2026.md` (סעיפים 1, 2, 3, 4).

| טוקן | Hex | שימוש בכרטיס |
|---|---|---|
| `bg` | `#141413` | רקע, צבע הגרדיאנט |
| `ink` | `#F3EFE9` | שורת העדכון, שורת המשנה |
| `ink-soft` | `#B5B5B0` | טקסט משני |
| `action` | `#5E7344` | מילוי ה-pill |
| `on-action` | `#FFFFFF` | טקסט ה-pill |
| `accent` | `#D97757` | byline של עדכון וחדשות |
| `section-opinion` | `#A98CC0` | byline של טור דעה |
| `section-investigations` | `#83A25D` | byline של תחקיר |

| שכבה | פונט |
|---|---|
| `head` | Graphik HLAR 700 (ברירת מחדל). HaMakom 400 רק אם כל תו במחרוזת ברשימה הלבנה, אחרת Graphik 700 |
| `sub` | Graphik HLAR 400 |
| `pill` / `byline` | Graphik HLAR 600 |

אסור: Publico בכרטיס עדכון, ערכים ופונטים של הגרסה הקודמת.

### תמונה בצבעי הקמפיין

תמונת צילום מקבלת דואוטון לפי הסוג: חדשות ועדכון `duo-03` `#AC604C`, תחקיר `duo-01` `#788A5C`, דעה `duo-02` `#785C8C` (בסיס `#0E0D0B`). בהתאם ל-DS מבצעים את הדואוטון בקוד לפני ההעלאה (מיפוי בהירות מ-`#0E0D0B` לגוון, רעש 8 עד 12 אחוז). קירוב ב-Figma: מילוי תמונה עם `filters:{saturation:-1}` ושכבת מלבן בגוון עם `blendMode:"MULTIPLY"` מעליה. הקירוב הוא זמני ומסומן כך במסירה. תיעוד, צילום מסך ומסמך מוצגים כמות שהם.

### resolver (DS סעיף 4)

```javascript
const HM_RE = /^[א-ת־׳״ !"#%'()*+,\-.\/0-9:;=?@\[\]·–…₪ACDEFGHIJKLMNOPRSTUVWacdefghijklmnoprstuvw\n]*$/;
const hamakomOK = s => HM_RE.test(s);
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
const dispFont = text => (ROLE.display.family==="HaMakom" && hamakomOK(text)) ? ROLE.display : ROLE.bold;
for (const r of Object.values(ROLE)) { try{ await figma.loadFontAsync(r);}catch(e){} }
const fontFallback = Object.values(ROLE).some(r => r.family==="Inter");   // כשל
```

Figma מגיש לפעמים רשימת פונטים ישנה. אם נראים רק חיתוכי TRIAL של אותם פונטים, ממשיכים ומדווחים `trial_cuts_used`. נפילה ל-Inter היא כשל ששובר את הזהות.

התקנה חד-פעמית של הפונטים:
```bash
DS=$(ls -d ~/.claude/plugins/cache/hamakom-plugins/hamakom-visuals/*/design-system 2>/dev/null | sort -V | tail -1)
DS=${DS:-plugins/hamakom-visuals/design-system}
cp "$DS"/assets/fonts/*.otf "$DS"/assets/fonts/*.ttf ~/Library/Fonts/
```

---

## נכס קבוע - הלוגו

```bash
DS=$(ls -d ~/.claude/plugins/cache/hamakom-plugins/hamakom-visuals/*/design-system 2>/dev/null | sort -V | tail -1)
DS=${DS:-plugins/hamakom-visuals/design-system}
LOGO="$DS/assets/logo/logo-trilingual-on-dark.svg"   # viewBox 1270.0 x 559.6, יחס 2.2695
```

הלוגו התלת-לשוני הוא הראשי. ברקע כהה (`#141413`) משתמשים בקובץ `on-dark`. הקובץ צבוע בעצמו ואין לצבוע אותו בקוד. ב-Figma: `figma.createNodeFromSvg()` על תוכן הקובץ. אין שורת `HA-MAKOM.CO.IL` לצד הלוגו, ואין שורת סיסמה. הכרטיס כבר לא נושא את הסיסמה שהייתה בקובץ הלוגו הישן.

**חוק ברזל:** לעולם לא `figma.createText("המקום הכי חם בגיהנום")` לבניית הלוגו.

מיקום לפי DS סעיף 5:

| פורמט | מיקום | רוחב |
|---|---|---|
| 1080x1080, 1080x1350 | פינה שמאלית תחתונה, שוליים 72 | 160 |
| סטורי 1080x1920 | מרכז עליון, החל מ-y=250 | 235 |

---

## מבנה הכרטיס - מלמטה למעלה

הטקסט מחושב **מקו התחתית כלפי מעלה**, כדי שגוש הטקסט יישאר נמוך והתמונה תישאר גלויה. לא מציבים y קבועים לכותרת.

```
photo         full-bleed, scaleMode FILL (דואוטון, ראו למעלה)
gradient      #141413 - שקוף למעלה, מתעבה מעל ה-pill (מוזרק ב-insertChild(1))
                 מחושב אחרון, לפי מיקום ה-pill בפועל
pill          action #5E7344, מלבני, רדיוס 3, צמוד לימין
head          Graphik 700 ב-ink, RIGHT, lh 112%
sub           Graphik 400 ב-ink, RIGHT, lh 142%
byline        Graphik 600 בצבע התפקיד, RIGHT
logo          פוסט: פינה שמאלית תחתונה באותה שורה של ה-byline. סטורי: מרכז עליון
```

### Per-format config

| | 1080x1080 | 1080x1350 | 1080x1920 |
|---|---|---|---|
| `padX` (שוליים) | 72 | 72 | 90 |
| `textBottom` (תחתית גוש הטקסט) | 1008 | 1278 | **1580** |
| `logoW` | 160 | 160 | 235 |
| `bylineSize` / `bylineGap` | 26 / 34 | 26 / 34 | 30 / 40 |
| `subSize` / `subGap` | 34 / 20 | 34 / 20 | 38 / 24 |
| `headSize` / `headGap` | 62 / 20 | 62 / 20 | 70 / 24 |
| `pillSize` / `pillH` / `pillPadH` / `pillGap` | 26 / 52 / 26 / 22 | 26 / 52 / 26 / 22 | 30 / 60 / 30 / 26 |

**בסטורי `textBottom` הוא 1580 (1920 פחות 340).** אין טקסט ב-340 הפיקסלים התחתונים וב-250 העליונים. הלוגו מונח ב-y=250.

### גרדיאנט - מעוגן ב-pill

```javascript
const anchor = pill.y / H;
const p2 = Math.max(0.01, anchor - 0.22);
const p3 = Math.max(p2 + 0.01, anchor + 0.02);
grad.fills = [{ type:"GRADIENT_LINEAR", gradientTransform:[[0,1,0],[-1,0,1]], gradientStops:[
  { position:0.0, color:{...C.bg, a:0.0} },
  { position:p2,  color:{...C.bg, a:0.0} },
  { position:p3,  color:{...C.bg, a:0.78} },
  { position:1.0, color:{...C.bg, a:1.0} },
]}];
```

הרמפה ארוכה (22% מגובה הפריים) בכוונה - מעבר חד יוצר "קו" גלוי לרוחב התמונה. הגרדיאנט משמש רק כהצללה מתחת לטקסט.

---

## שלוש מלכודות

### 1. רוחב ה-pill - למדוד את הטקסט, לא לנחש

`createText` + `textAutoResize="HEIGHT"` + `resize(600, ...)` מחזיר `width === 600`, ואז ה-pill יוצא ברוחב חצי פריים. חייבים למדוד ברוחב טבעי קודם:

```javascript
pillTxt.textAutoResize = "WIDTH_AND_HEIGHT";       // עכשיו width הוא הרוחב האמיתי
const pillW = Math.ceil(pillTxt.width) + 2 * S.pillPadH;
pill.resize(pillW, S.pillH);
pill.x = W - S.padX - pillW;
pillTxt.textAutoResize = "HEIGHT";
pillTxt.resize(pillW, pillTxt.height);
pillTxt.textAlignHorizontal = "CENTER";
pillTxt.x = pill.x;
pillTxt.y = Math.round(pill.y + (S.pillH - pillTxt.height) / 2);
```

### 2. `upload_assets` משאיר פריימים יתומים ב-Page 1

העלאה **בלי** `nodeId` יוצרת פריים תמונה בעמוד הנוכחי ומחזירה `imageHash`. משתמשים ב-hash ישירות בסקריפט, ובסוף מנקים:

```javascript
const first = figma.root.children[0];
await figma.setCurrentPageAsync(first);
for (const c of [...first.children]) c.remove();
```

(עם `nodeId` בעמוד שאינו currentPage ההעלאה מחזירה `success:true` אבל **לא** מחילה את ה-fill - אותה מלכודת שמתועדת ב-`hamakom-graphic`.)

### 3. `use_figma` דורש `description`

בלי הפרמטר הזה הקריאה נופלת ב-validation error לפני שהיא בכלל רצה.

---

## הכנת התמונה - עיגון הנושא בשליש העליון

**זה השלב שקובע אם הכרטיס עובד.** הנושא (רכבים, אנשים, מבנה) חייב לשבת בשליש העליון, והקרקע או הרקע הריקים מתחתיו נושאים את הטקסט. חיתוך מרכזי אוטומטי של Figma ישים את הנושא באמצע והטקסט יכסה אותו.

לכן חותכים **מראש, פר-פורמט**, ומעלים שלוש תמונות נפרדות - `scripts/crop_for_formats.py`:

```bash
python3 scripts/crop_for_formats.py base.png <YV> [outdir]
# YV = מרכז הנושא בפיקסלים של המקור (נמדד בעין מפריים)
```

- **פריים מסרטון:** `ffmpeg -ss <t> -i clip.mp4 -frames:v 1 base.png`, אחרי שסורקים רשת פריימים (`fps=1/N,scale=300:-2,tile=3x3`) ובוחרים את הרגע.
- **מקור קטן מ-1080 רוחב** (למשל וידאו וואטסאפ 464x832) - לציין במסירה שהסטורי ייצא רך. הגדלה לא מוסיפה פרטים.
- **קרדיט צילום** אינו חלק מהטמפלייט הזה. אם התמונה דורשת קרדיט - לשאול איפה להציב אותו, לא להמציא מיקום. בסטורי הוא לא יכול לשבת בטווח 340 הפיקסלים התחתונים.

---

## תהליך ההפעלה

1. קורא את הסקיל הזה ואת `../../design-system/HAMAKOM-DS-2026.md`.
2. אוסף את ארבעת שדות הטקסט. אם לא נמסרו - **לשאול**, לא להמציא. אם יש כתבה קיימת, לגזור ממנה ולציין מאיזו פסקה.
3. בוחר תמונה ומכין 3 חיתוכים (`scripts/crop_for_formats.py`). מדווח מידות מקור.
4. `whoami` -> `planKey` -> `create_new_file` editorType=`design`.
5. `upload_assets count=3` (sq, feed, story) -> POST כל קובץ ל-submitUrl שלו (`curl -F "file=@..."`) -> שומר את שלושת ה-hashes. הלוגו נטען מ-SVG ואינו מועלה.
6. `use_figma` - בונה עמוד `Update card - 3 פורמטים` עם 3 הפריימים (ראה `scripts/build_update_card.md`).
7. תיקון ה-pill (מלכודת 1) - אפשר באותה קריאה או בקריאה שנייה.
8. `get_screenshot` על שלושת הפריימים ל-QA חזותי.
9. מנקה את Page 1 (מלכודת 2).
10. מחזיר: URL, שמות הפריימים, מקור התמונה ומידותיה, `font_fallback_used` / `trial_cuts_used`, וכל טענה שלא אומתה מול כתבה.

---

## QA לפני מסירה

- [ ] ה-pill צמוד לטקסט שלו ולא נמתח על חצי פריים (מלכודת 1)
- [ ] `head` בשורה **אחת** בשלושת הפורמטים
- [ ] הטקסט זהה תו-בתו בשלושת הפריימים - בדיקה תכנותית, לא בעין
- [ ] הנושא בתמונה בשליש העליון; הטקסט על רקע ריק
- [ ] ~55-60% העליונים של התמונה גלויים; אין "קו" חד בגרדיאנט
- [ ] בסטורי: תחתית גוש הטקסט <= 1580, ואין טקסט מעל y=250
- [ ] byline בצבע התפקיד, שם בלבד, בלי "מאת:"
- [ ] לוגו תלת-לשוני **מהקובץ, לא מטקסט**, במיקום לפי הטבלה
- [ ] אין פס חתימה, אין שורת כתובת ליד הלוגו
- [ ] `font_fallback_used: false` (TRIAL בסדר, Inter לא)
- [ ] Page 1 נוקה מפריימי ההעלאה
- [ ] אין אימוג'ים באף פורמט

---

## כשעורכים פריים אחד ומבקשים להחיל על השאר

1. **קרא לפני שאתה כותב** - משוך את כל העץ של הפריים הערוך: fonts, sizes, x/y, fills, imageHash, עצירות הגרדיאנט, ומה נמחק. מה שנעלם הוא החלטה, לא תקלה.
2. **אל תיגע בפריים הערוך.** מעדכנים רק את האחרים. משהו נראה שגוי - אומרים, לא מתקנים.
3. **תרגם, אל תעתיק בעיוורון.** מה שתלוי ברוחב (padX, גודל כותרת) מועתק כמו שהוא; מה שתלוי בגובה המסגרת (textBottom, מרווחים) מקבל סקיילינג ביחס שבטבלת הקונפיג.
4. **הגרדיאנט מתורגם ביחסים** - חלץ את היחס בין העצירות שלו למיקום ה-pill, והחל את אותו יחס בפריימים האחרים.
5. **דווח מה נגזר ולמה**, במיוחד איפה לא היה אפשר להעתיק ישירות.
