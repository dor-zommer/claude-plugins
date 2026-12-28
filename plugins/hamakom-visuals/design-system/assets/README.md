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
| `fonts/NarkissShimshon-Extended.otf` | נרקיס שמשון, משקל 400 | כותרות, משפטים ארוכים, מספר גדול |
| `fonts/HaMakom-Regular.ttf`, `.woff2` | HaMakom גרסה 12, משקל 400 בלבד | תווית או ביטוי קצר, עד ארבע מילים |
| `fonts/graphikhlar-{regular,medium,semibold,bold}.otf` | Graphik HLAR 400, 500, 600, 700 | כותרות, גוף, ממשק, כפתורים |
| `fonts/publicoheadlinehebrew-medium.ttf` | Publico Headline Hebrew 500 | כותרת מגזין, ציטוט |
| `fonts/publicoheadlinehebrew-900.ttf` | Publico Headline Hebrew 900 | כותרת מגזין, ציטוט |
| `fonts/fontef-license-03515.pdf` | רישיון Publico ו-Graphik | חברה עד 10 עובדים |

## כללים

- HaMakom רק במשקל 400. אין להתקין או לטעון משקלים אחרים שלו.
- הלוגו לא נצבע ולא נבנה מטקסט. ב-Figma: `figma.createNodeFromSvg()`.
- כיסוי התווים של כל פונט ופתרון השמות בזמן ריצה: `../HAMAKOM-DS-2026.md`.
- יחס הלוגו התלת-לשוני: 1270 על 559.6.

## התקנת הפונטים (חד-פעמית)

```bash
cp plugins/hamakom-visuals/design-system/assets/fonts/*.otf plugins/hamakom-visuals/design-system/assets/fonts/*.ttf ~/Library/Fonts/
```

## הסגיר של הסרטונים

יושב בפלאגין הווידאו (`hamakom-video/assets/video/closer.mp4`) ולא כאן.

## רישיונות

- HaMakom: פונט המותג עצמו (עיצוב: מתן שליטא).
- Publico Headline Hebrew ו-Graphik HLAR: פונטים מסחריים של Fontef, רישיון End-Use #03515 (`fonts/fontef-license-03515.pdf`), חברה עד 10 עובדים. הפצה לחברי הצוות בריפו פרטי בתחום הרישיון.
- קבצי TRIAL של הפונטים אינם מורשים ואין להפיץ אותם.
- פונטים של הגרסה הקודמת תחת `skills/*/assets/fonts/` אינם בשימוש.

## שינוי מותג

משנים במערכת העיצוב החיה, ואז מרעננים את העותקים. ראו `../HAMAKOM-DS-2026.md`, "רענון העותקים".
