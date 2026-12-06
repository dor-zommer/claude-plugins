# Build Figma - הוחלף ב-build_figma_simple.md

> **הבילדר המלא הישן בוטל.** הבילדר הקנוני היחיד הוא `build_figma_simple.md`.
> מקור-אמת לעיצוב: `../../../design-system/HAMAKOM-DS-2026.md`.

הקובץ הזה נשמר רק כמצביע. הלוגו נטען תמיד מקובץ ה-SVG בנכסים, ואינו מוטמע בקוד:

| רקע | קובץ |
|---|---|
| כהה (`#141413`) | `../../../design-system/assets/logo/logo-trilingual-on-dark.svg` |
| בהיר (`#F3EFE9` או `#FFFFFF`) | `../../../design-system/assets/logo/logo-trilingual-on-light.svg` |
| אייקון, פוטר, מקום קטן | `logo-square-on-dark.svg` / `logo-square-on-light.svg` |

ב-Figma: קוראים את תוכן הקובץ ומעבירים אותו כמו שהוא ל-`figma.createNodeFromSvg(svgText)`. הקובץ צבוע בעצמו, ולכן לא מחליפים מילוי בקוד ולא בונים לוגו מטקסט.

```javascript
const LOGO_SVG = `<...paste the SVG file contents verbatim...>`;
const LOGO_AR = 1270.0 / 559.6;            // התלת-לשוני. הריבועי: 826.779 / 981.533
const logo = figma.createNodeFromSvg(LOGO_SVG);
logo.resize(160, Math.round(160 / LOGO_AR)); // רוחב 160 בפוסט, 235 בסטורי
```
