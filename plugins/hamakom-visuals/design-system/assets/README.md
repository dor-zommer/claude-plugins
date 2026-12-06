# נכסי המותג - מקור אחד לכל סקילי העיצוב

כל הסקילים שמפיקים חומר ממותג מושכים נכסים מכאן. הנתיב מתוך סקיל ב-`hamakom-visuals`:
`../../design-system/assets/...`

## מה יש כאן

| נתיב | מה זה | שימוש |
|------|-------|--------|
| `logo/logo-trilingual-on-dark.svg` | הלוגו הראשי, תלת-לשוני, מלא ב-`#FFFFFF` | על רקע כהה |
| `logo/logo-trilingual-on-light.svg` | הלוגו הראשי, תלת-לשוני, מלא ב-`#141413` | על רקע בהיר |
| `logo/logo-square-on-dark.svg` | הלוגו הריבועי, מלא ב-`#FFFFFF` | אייקון, פוטר, מקום קטן, על רקע כהה |
| `logo/logo-square-on-light.svg` | הלוגו הריבועי, מלא ב-`#141413` | אייקון, פוטר, מקום קטן, על רקע בהיר |
| `fonts/HaMakom-Regular.ttf`, `.woff2` | HaMakom גרסה 11, משקל 400 בלבד | שמות סדרות, כותרות מדור, תוויות, כותרת גדולה, מספר גדול |
| `fonts/graphikhlar-{regular,medium,semibold,bold}.otf` | Graphik HLAR 400, 500, 600, 700 | כותרות, גוף, ממשק, כפתורים |
| `fonts/publicoheadlinehebrew-medium.ttf` | Publico Headline Hebrew 500 | כותרת מגזין, ציטוט |
| `fonts/publicoheadlinehebrew-900.ttf` | Publico Headline Hebrew 900 | כותרת מגזין, ציטוט |
| `fonts/fontef-license-03515.pdf` | רישיון Publico ו-Graphik | חברה עד 10 עובדים |
| `video/closer_v3.mp4` | הסגיר המרונדר של הרילים, בעיצוב הגרסה הקודמת | **ממתין להחלפה**, ראו למטה |

## כללים

- HaMakom רק במשקל 400. אין להתקין או לטעון משקלים אחרים שלו (בגרסה 11 קיימים בקבצי המקור קבצי Light, Book, Medium, Bold וקובץ משתנה, ואינם נכללים כאן בכוונה).
- הלוגו לא נצבע ולא נבנה מטקסט. ב-Figma: `figma.createNodeFromSvg()`.
- כיסוי הגליפים של HaMakom ורשימה לבנה לקוד: `../HAMAKOM-DS-2026.md`, סעיף 3.

## התקנת הפונטים (חד-פעמית)

```bash
cp plugins/hamakom-visuals/design-system/assets/fonts/*.otf plugins/hamakom-visuals/design-system/assets/fonts/*.ttf ~/Library/Fonts/
```

## הסגיר המרונדר

`video/closer_v3.mp4` רונדר בעיצוב הגרסה הקודמת. הוא לא הוחלף בקובץ חדש בהעברה למערכת החדשה, כי רינדור חדש דורש אישור. סקריפט הרינדור (`make_closer.py` ב-`hamakom-video`) עודכן למפרט החדש. עד להחלפה הקובץ הזה לא עומד במערכת העיצוב.

## רישיונות

- HaMakom: פונט המותג עצמו (עיצוב: מתן שליטא).
- Publico Headline Hebrew ו-Graphik HLAR: פונטים מסחריים של Fontef, רישיון End-Use #03515 (`fonts/fontef-license-03515.pdf`), חברה עד 10 עובדים. הפצה לחברי הצוות בריפו פרטי בתחום הרישיון.
- קבצי TRIAL של הפונטים אינם מורשים ואין להפיץ אותם.
- פונטים של הגרסה הקודמת תחת `skills/*/assets/fonts/` אינם בשימוש.

## שינוי מותג

עורכים את `../HAMAKOM-DS-2026.md` ומחליפים את הקובץ כאן. לא עורכים סקיל בודד.
