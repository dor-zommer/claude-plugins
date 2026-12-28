# תבנית Figma לכרטיס העדכון

> הכללים והבדיקות ב-`../SKILL.md`. הפונקציות והערכים (`THEMES`, `text`, `image`, `fit`, `shade`, `markStrip`, `logo`, `frame`) יושבים במקום אחד, `../../hamakom-graphic/scripts/build_graphics_page.md`, סעיפים 1 ו-2. מדביקים אותם לפני הקוד שכאן, יחד עם פתרון הפונטים מ-`../../../design-system/HAMAKOM-DS-2026.md`.
> `use_figma` דורש פרמטר `description`.

## התבנית

הטקסט מחושב מלמטה למעלה, כדי שהגוש יישאר נמוך והתמונה גלויה. הגדלים הם נקודת פתיחה: מודדים ומסתכלים.

```javascript
const page = figma.createPage(); page.name = "כרטיס עדכון"; await figma.setCurrentPageAsync(page);
const CONTENT = {
  label:  "<עד ארבע מילים>",
  head:   "<שורת העדכון>",
  sub:    "<סטטוס במשפט אחד>",
  time:   null,                                      // "14:20", רק כשהיא ידועה
  byline: "<שם הכותב/ת>",
  credit: "<קרדיט הצילום, מילה במילה>",               // null כשאין צילום
};
const IMG = { sq:"<hash>", feed:"<hash>", story:"<hash>" };   // null: כרטיס בלי צילום
const FILL = null;                                   // בלי צילום: { bg:"#AC604C", ink:"#FFFFFF" }, duo-NN אחד ובדיקת ניגודיות

function card(name, x, W, H, hash, o) {
  const f = frame(name, x, W, H), M = o.m, w = W - 2 * M, story = H === 1920;
  const ink = FILL ? FILL.ink : T.ink, soft = T.inkSoft, faint = T.inkFaint;
  let photo = null;
  if (hash && !FILL) { photo = image({ hash, x:0, y:0, w:W, h:H, name:"צילום" }); f.appendChild(photo); }

  const bottom = story ? H - 340 : H - M;
  const lw = story ? 235 : 160, lh = Math.round(lw / LOGO_AR);
  const L = logo(lw, M, bottom - lh), cx = M + lw + 32, cw = W - M - cx;
  // הלוגו לא יושב על בלוק צבע: המילוי נגמר מעל השורה התחתונה, והיא נשארת על bg
  if (FILL) f.appendChild(rect({ x:0, y:0, w:W, h:bottom - lh - 40, color:FILL.bg, name:"מילוי" }));

  let y = bottom; const nodes = [];
  const up = (t, gap) => { t.y = y - t.height; y = t.y - gap; nodes.push(t); return t; };
  if (CONTENT.credit && photo) up(text({ chars:CONTENT.credit, font:ROLE.reg, size:o.small, color:faint, x:cx, y:0, w:cw, name:"קרדיט" }), 10);
  up(text({ chars:[CONTENT.time, CONTENT.byline].filter(Boolean).join("  |  "), font:ROLE.semi, size:o.byline, color:soft, x:cx, y:0, w:cw, name:"שעה ושם" }), 0);
  y = Math.min(y, bottom - lh) - o.gap - (FILL ? 40 : 0);
  up(text({ chars:CONTENT.sub, font:ROLE.reg, size:o.sub, color:ink, x:M, y:0, w, lh:135, name:"סטטוס" }), 22);
  const head = text({ chars:CONTENT.head, font:headFont(CONTENT.head), size:o.max, color:ink, x:M, y:0, w, lh:106, name:"שורת העדכון" });
  const size = fit(head, { max:o.max, min:72, lines:2, lh:106 });
  up(head, 26);
  const [strip, label] = markStrip({ chars:CONTENT.label, font:labelFont(CONTENT.label), size:o.label, right:W - M, pad:16,
    y:y - Math.round(o.label * 1.3), name:"תווית" });

  if (photo) {
    photo.resize(W, Math.min(H, Math.round(strip.y + 0.12 * H + 60)));
    f.appendChild(shade(W, H, strip.y, o.ramp));
  }
  for (const n of [strip, label, ...nodes, L]) f.appendChild(n);
  page.appendChild(f);
  return { name, id:f.id, chars:head.characters, size, top:Math.round(strip.y), bottom:Math.round(bottom), labelW:Math.round(strip.width) };
}

const post = { m:72, max:112, sub:34, label:40, byline:28, small:22, gap:30, ramp:300 };
const r = [
  card("update-whatsapp-1080x1080",  0,    1080, 1080, IMG.sq,    post),
  card("update-instagram-1080x1350", 1260, 1080, 1350, IMG.feed,  post),
  card("update-story-1080x1920",     2520, 1080, 1920, IMG.story, { ...post, m:90, sub:40, label:46, byline:32, small:24 }),
];
const textsIdentical = new Set(r.map(x => x.chars)).size === 1;
const headOk = r.every(x => x.size !== null);        // null: יותר משתי שורות. מקצרים את הטקסט
const storyMarginsOk = r[2].top >= 250 && r[2].bottom <= 1580;
return { fontFallback, trialCuts, textsIdentical, headOk, storyMarginsOk, frames:r };
```

על רקע כהה נקי התווית יכולה להיות המילים עצמן ב-#F3EF0C, בלי פס: `text` עם `color:MARKER` במקום `markStrip`.

## ניקוי Page 1, לפני מסירה

```javascript
const first = figma.root.children[0];
await figma.setCurrentPageAsync(first);
const removed = [];
for (const c of [...first.children]) { removed.push(c.name); c.remove(); }
return { removed };
```
