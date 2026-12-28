# נספח טכני למערכת העיצוב

> כל כללי העיצוב נמצאים ב-`README.md` שלצד הקובץ הזה, הערכים ב-`tokens.json` ונקודות הפתיחה לכל שימוש ב-`guides/`. אלה העתקים מדויקים של מערכת העיצוב החיה: https://claude.ai/artifact/3yLG3CbPKdhP5U2JpHimaG . הגרסה כתובה ב-`VERSION`. אם הגרסה החיה חדשה יותר, היא גוברת.
>
> כאן יש רק מה שאין במערכת העיצוב: פונטים בזמן ריצה, כיסוי תווים, קובצי הלוגו ומתכון לטיפול תמונה בקוד. לא מוסיפים לכאן כללי עיצוב ולא מעתיקים לכאן טבלאות צבע.

## סדר העבודה בכל סקיל חזותי

1. קוראים את `project/README.md` ממערכת העיצוב החיה (כלי ה-Artifact, פעולת read), ואת השורה של השימוש ב-`project/guides/01-use-cases.md`. אין גישה: קוראים את העותקים שבתיקייה הזאת.
2. קובעים מדרגה וערכה, ואז מחליטים מה הרעיון של היצירה הזאת. הקומפוזיציה, הגוון, סוג התמונה ומי מוביל נקבעים מחדש בכל עבודה.
3. לפני מסירה עוברים על הפרק "לפני מסירה" ב-README ומסתכלים על התוצאה המוצגת.

## פונטים בזמן ריצה

ב-Figma רשימת הפונטים מתעדכנת באיחור, ושם הזוג משתנה בין התקנות. לכן הקוד פותר את השם בזמן ריצה:

```javascript
const fonts = await figma.listAvailableFontsAsync();
const AV = new Set(fonts.map(f => f.fontName.family + "||" + f.fontName.style));
const FB = {family:"Inter", style:"Regular"};
const pick = c => c.find(x => AV.has(x.family+"||"+x.style)) || FB;
const G = s => pick([{family:"Graphik HLAR",style:s},{family:"Graphik HLAR "+s,style:"Regular"},{family:"Graphik HLAR TRIAL",style:s}]);
const ROLE = {
  head:  pick([{family:"Narkiss Shimshon",style:"Extended"},{family:"Narkiss Shimshon Extended",style:"Regular"}]),
  label: pick([{family:"HaMakom",style:"Regular"}]),
  reg: G("Regular"), med: G("Medium"), semi: G("Semibold"), bold: G("Bold"),
  mag:   pick([{family:"Publico Headline Hebrew",style:"Medium"},{family:"Publico Headline Hebrew Medium",style:"Regular"}]),
};
// תווים שיש בקובץ הפונט. מחרוזת עם תו אחד שחסר עוברת כולה ל-Graphik.
const SHIMSHON = /^[א-ת־׳״ !"#$%'()*+,\-.\/0-9:;<=>?[\\\]_{|}–…₪€£“”‘’„•°×\n]*$/;
const HAMAKOM  = /^[א-תA-Za-z0-9־׳״ !"#$%&'()*+,\-.\/:;<=>?@[\]_|–…₪€“”‘’•°×\n]*$/;
const headFont  = s => ROLE.head.family !== "Inter" && SHIMSHON.test(s) ? ROLE.head : ROLE.bold;
const labelFont = s => ROLE.label.family !== "Inter" && HAMAKOM.test(s) && s.trim().split(/\s+/).length <= 4 ? ROLE.label : ROLE.semi;
for (const r of Object.values(ROLE)) { try { await figma.loadFontAsync(r); } catch (e) {} }
const fontFallback = Object.values(ROLE).some(r => r.family === "Inter");     // כשל: עוצרים ומדווחים
const trialCuts    = Object.values(ROLE).some(r => /TRIAL/.test(r.family));   // לציין בלבד
```

- `headFont` לכותרת, לציטוט ולמספר גדול. כשהיצירה מתאימה יותר ל-Graphik בבולד, משתמשים ב-`ROLE.bold` ישירות. הבחירה לפי התוכן.
- `labelFont` לתווית, לשם סדרה או לביטוי קצר בלבד, עד ארבע מילים. לא לכותרת ולא למספר גדול.
- נרקיס שמשון רחב מ-Graphik בערך בשליש. גדלים ושבירת שורות לא עוברים ביניהם כמו שהם: מודדים מחדש.

ב-Python בודקים כיסוי מול הקובץ עצמו ולא מול רשימה:

```python
from fontTools.ttLib import TTFont
def covers(path, s): cmap = TTFont(path).getBestCmap(); return all(ord(c) in cmap or c in "\n " for c in s)
```

| קובץ | מה אין בו |
|---|---|
| `NarkissShimshon-Extended.otf` | אותיות לטיניות וערביות, `&`, `@`, `^` |
| `HaMakom-Regular.ttf`, גרסה 12 | ערבית, גרש הפוך, `\ ^ { } ~`. האותיות הלטיניות B, Q, X, Y, Z הן טיוטה |

התקנה חד-פעמית:

```bash
DS=$(ls -d ~/.claude/plugins/cache/hamakom-plugins/hamakom-visuals/*/design-system ~/.claude/plugins/synced/*/hamakom-visuals/design-system 2>/dev/null | sort -V | tail -1)
cp "${DS:-plugins/hamakom-visuals/design-system}"/assets/fonts/*.?tf ~/Library/Fonts/
```

## לוגו

ב-Figma: `figma.createNodeFromSvg()` על תוכן הקובץ כמו שהוא. לא צובעים אותו בקוד ולא בונים אותו מטקסט. הקבצים והיחסים ב-`assets/README.md`, והמיקום לכל פורמט בפרק "לוגו" ב-README.

## טיפול תמונה בקוד

ברירת המחדל היא צילום עיתונות כמו שהוא. כשהיצירה היא סדרה, קמפיין, ארכיון, מסמך או הגנה על מקורות, אפשר טיפול אחד. דואוטון גרעיני, לפני ההעלאה ל-Figma:

```python
import numpy as np
from PIL import Image

def duotone(src, dst, tone_hex, base_hex="#0E0D0B", noise=0.10):
    rgb = lambda h: np.array([int(h[i:i+2], 16) for i in (1, 3, 5)], dtype=np.float32)
    g = np.asarray(Image.open(src).convert("L"), dtype=np.float32) / 255
    g = np.clip(g + np.random.normal(0, noise / 2, g.shape), 0, 1)
    out = rgb(base_hex) + (rgb(tone_hex) - rgb(base_hex)) * g[..., None]
    Image.fromarray(out.astype("uint8")).save(dst, quality=95)
```

הגוון הוא אחד מ-`duo-01` עד `duo-10`, ואותו גוון לכל היצירה. שאר הטיפולים: מעבדת התמונות, https://claude.ai/artifact/JH4nByeHdyBrxUoyzo28zU

## כשאין גישה ל-Figma

בונים את אותה יצירה כ-SVG אחד לכל פורמט, ולצידו PNG להעלאה. ב-SVG כל דבר הוא שכבה נפרדת: תמונה, הצללה, לוגו, וכל שורת טקסט כ-`<text>` עם `font-family` של הפונט המותקן. גוררים את הקבצים לקנבס של Figma והם נפתחים כפריימים. שורת טקסט ממוקמת לפי הקצה השמאלי שלה, בלי `text-anchor` ובלי `direction`. אומרים במסירה שהייבוא עצמו לא נבדק.

## רענון העותקים

קוראים מחדש את `README.md`, `tokens.json`, `tokens.css` ו-`guides/` ממערכת העיצוב החיה, מחליפים את כל העותקים בכל הפלאגינים, מעדכנים את `VERSION` ומעלים גרסה לכל פלאגין. לא עורכים עותק ביד.
