# Build Update Card - תבנית Figma לכרטיס העדכון (HaMakom DS 2026, מצב קמפיין)

> עמוד Figma אחד עם 3 פריימים: `update-whatsapp-1080x1080`,
> `update-instagram-1080x1350`, `update-story-1080x1920`.
> **קרא קודם** את SKILL.md ואת `../../../design-system/HAMAKOM-DS-2026.md`.
> `use_figma` דורש פרמטר `description` - בלעדיו הקריאה נופלת ב-validation.

---

## Flow

```
1. whoami -> planKey
2. create_new_file (editorType=design)
3. crop_for_formats.py base.png <YV>   -> sq.png / feed.png / story.png
4. upload_assets count=3 (בלי nodeId) -> POST כל קובץ -> 3 imageHashes
5. use_figma -> בונה את שלושת הפריימים (הלוגו נטען מ-SVG, לא מועלה)
6. תיקון ה-pill לפי רוחב הטקסט (ראה "מלכודת ה-pill" ב-SKILL.md)
7. get_screenshot x3 ל-QA -> ניקוי Page 1
```

---

## תבנית JS

```javascript
// ============================ INPUTS ============================
const IMG = { sq:"<hash>", feed:"<hash>", story:"<hash>" };
const hex = h => ({ r:parseInt(h.slice(1,3),16)/255, g:parseInt(h.slice(3,5),16)/255, b:parseInt(h.slice(5,7),16)/255 });

// טוקני DS, מצב קמפיין. שמות תפקיד בלבד.
const C = {
  bg: hex("#141413"), ink: hex("#F3EFE9"), inkSoft: hex("#B5B5B0"),
  action: hex("#5E7344"), onAction: hex("#FFFFFF"),
  accent: hex("#D97757"), opinion: hex("#A98CC0"), investigations: hex("#83A25D"),
  duo03: hex("#AC604C"),   // דואוטון חדשות ועדכון
};
const KIND = "update";                                   // update | opinion | investigation
const BYLINE_COLOR = { update:C.accent, opinion:C.opinion, investigation:C.investigations }[KIND];
const CONTENT = {
  pill:  "עכשיו ב<מקום>",
  head:  "<שורת העדכון - שורה אחת>",
  sub:   "<סטטוס במשפט אחד>",
  byline:"<שם הכותב/ת>",                                // שם בלבד
};

// הלוגו התלת-לשוני: הדביקו כאן את תוכן הקובץ כמו שהוא
// design-system/assets/logo/logo-trilingual-on-dark.svg (viewBox 1270.0 x 559.6)
const LOGO_SVG = `<...paste the SVG file contents verbatim...>`;
const LOGO_AR = 1270.0 / 559.6;

// ============================ FONTS ============================
// הדביקו את ה-resolver מ-SKILL.md (DS סעיף 4: ROLE + dispFont).
// נפילה ל-Inter היא כשל. חיתוכי TRIAL: לדווח trial_cuts_used.

// ============================ PAGE ============================
const page = figma.createPage();
page.name = "Update card - 3 פורמטים";
await figma.setCurrentPageAsync(page);

// ============================ HELPERS ============================
function R(o){ const r=figma.createRectangle(); r.x=o.x; r.y=o.y; r.resize(o.w,o.h);
  if(o.fills) r.fills=o.fills;
  else r.fills=[{type:"SOLID",color:o.color,opacity:o.opacity==null?1:o.opacity}];
  if(o.cornerRadius!=null) r.cornerRadius=o.cornerRadius; return r; }

async function T(o){ const t=figma.createText();
  try{ t.fontName=o.font; }catch(e){ t.fontName={family:"Inter",style:"Regular"}; }
  t.fontSize=o.size; if(o.lhPct) t.lineHeight={unit:"PERCENT",value:o.lhPct};
  t.characters=o.chars; t.textAlignHorizontal=o.align;
  t.fills=[{type:"SOLID",color:o.color,opacity:o.opacity==null?1:o.opacity}];
  t.textAutoResize="HEIGHT"; t.resize(o.w,t.height); t.x=o.x; t.y=o.y; return t; }

// לוגו מקובץ ה-SVG. הקובץ צבוע בעצמו - לא צובעים בקוד.
function LOGO(f, x, y, w){
  const n = figma.createNodeFromSvg(LOGO_SVG);
  n.resize(w, Math.round(w / LOGO_AR)); n.x = x; n.y = y; n.name = "logo"; f.appendChild(n); return n; }

// ============================ BUILD FRAME ============================
// מלמטה למעלה: byline -> sub -> head -> pill -> גרדיאנט. הלוגו לפי DS סעיף 5.
async function buildCard(name, posX, W, H, imgHash, S, isStory) {
  const f = figma.createFrame(); f.name=name; f.resize(W,H); f.x=posX; f.y=0;
  f.fills=[{type:"SOLID",color:C.bg}]; f.clipsContent=true;

  const photo = R({x:0,y:0,w:W,h:H,color:C.bg}); photo.name="photo";
  photo.fills=[{type:"IMAGE",scaleMode:"FILL",imageHash:imgHash,filters:{saturation:-1}}];
  f.appendChild(photo);
  // קירוב דואוטון (זמני): שכבת גוון מעל התמונה בגווני בהירות בלבד. הדואוטון המלא נעשה בקוד לפני ההעלאה.
  const tone = R({x:0,y:0,w:W,h:H,color:C.duo03}); tone.name="duotone-approx";
  tone.blendMode="MULTIPLY"; f.appendChild(tone);

  // לוגו: פוסט - פינה שמאלית תחתונה (רוחב 160, שוליים 72). סטורי - מרכז עליון (רוחב 235, y=250).
  const tx = S.padX, tw = W - 2*S.padX;
  let bottom = S.textBottom;
  if (isStory) {
    LOGO(f, Math.round((W-S.logoW)/2), 250, S.logoW);
  } else {
    const lh = Math.round(S.logoW / LOGO_AR);
    LOGO(f, 72, H - 72 - lh, S.logoW);
  }

  const byline = await T({chars:CONTENT.byline, font:ROLE.semi, size:S.bylineSize,
    color:BYLINE_COLOR, x:tx, y:0, w:tw, align:"RIGHT"});
  byline.y = bottom - byline.height; f.appendChild(byline);

  const sub = await T({chars:CONTENT.sub, font:ROLE.reg, size:S.subSize,
    color:C.ink, x:tx, y:0, w:tw, align:"RIGHT", lhPct:142});
  sub.y = byline.y - S.subGap - sub.height; f.appendChild(sub);

  const head = await T({chars:CONTENT.head, font:dispFont(CONTENT.head), size:S.headSize,
    color:C.ink, x:tx, y:0, w:tw, align:"RIGHT", lhPct:112});
  head.y = sub.y - S.headGap - head.height; f.appendChild(head);

  // --- pill: מודדים את הטקסט ברוחב טבעי, לא מניחים ---
  const pillTxt = await T({chars:CONTENT.pill, font:ROLE.semi, size:S.pillSize,
    color:C.onAction, x:0, y:0, w:600, align:"RIGHT"});
  pillTxt.textAutoResize = "WIDTH_AND_HEIGHT";          // עכשיו width אמיתי
  const pillW = Math.ceil(pillTxt.width) + 2*S.pillPadH;
  const pillX = W - S.padX - pillW, pillY = head.y - S.pillGap - S.pillH;
  const pill = R({x:pillX, y:pillY, w:pillW, h:S.pillH, color:C.action, cornerRadius:3});
  pill.name="pill"; f.appendChild(pill);
  pillTxt.textAutoResize = "HEIGHT";
  pillTxt.resize(pillW, pillTxt.height);
  pillTxt.textAlignHorizontal = "CENTER";
  pillTxt.x = pillX;
  pillTxt.y = Math.round(pillY + (S.pillH - pillTxt.height)/2);
  f.appendChild(pillTxt);

  // גרדיאנט מעוגן ב-pill, מוזרק מעל התמונה והגוון ומתחת לטקסט (הצללה בלבד)
  const anchor = pillY / H;
  const p2 = Math.max(0.01, anchor - 0.22), p3 = Math.max(p2+0.01, anchor + 0.02);
  const grad = R({x:0,y:0,w:W,h:H,fills:[{type:"GRADIENT_LINEAR",
    gradientTransform:[[0,1,0],[-1,0,1]], gradientStops:[
      {position:0.0, color:{...C.bg,a:0.0}},
      {position:p2,  color:{...C.bg,a:0.0}},
      {position:p3,  color:{...C.bg,a:0.78}},
      {position:1.0, color:{...C.bg,a:1.0}},
    ]}]});
  grad.name="gradient"; f.insertChild(2, grad);

  page.appendChild(f);
  return { name, id:f.id, pillW, headH:Math.round(head.height), chars:CONTENT.head, textTop:Math.round(pillY) };
}

// ============================ 3 FORMATS ============================
const SQ    = { padX:72, textBottom:1008, logoW:160, bylineGap:34, bylineSize:26,
                subGap:20, subSize:34, headGap:20, headSize:62,
                pillGap:22, pillH:52, pillSize:26, pillPadH:26 };
const FEED  = { ...SQ, textBottom:1278 };
const STORY = { padX:90, textBottom:1580, logoW:235, bylineGap:40, bylineSize:30,
                subGap:24, subSize:38, headGap:24, headSize:70,
                pillGap:26, pillH:60, pillSize:30, pillPadH:30 };

const r1 = await buildCard("update-whatsapp-1080x1080",  0,    1080, 1080, IMG.sq,    SQ,    false);
const r2 = await buildCard("update-instagram-1080x1350", 1260, 1080, 1350, IMG.feed,  FEED,  false);
const r3 = await buildCard("update-story-1080x1920",     2520, 1080, 1920, IMG.story, STORY, true);

const headsIdentical = new Set([r1,r2,r3].map(r=>r.chars)).size === 1;
const headOneLine = [r1,r2,r3].every(r => r.headH < 100);   // שורה אחת בלבד
const storyClear = r3.textTop >= 250;                        // אין טקסט באזור העליון

return { status:"ok", pageId:page.id, fontFallback, headsIdentical, headOneLine, storyClear,
  frames:[r1,r2,r3], createdNodeIds:[r1.id,r2.id,r3.id] };
```

---

## ניקוי Page 1 (חובה לפני מסירה)

```javascript
const first = figma.root.children[0];
await figma.setCurrentPageAsync(first);
const removed = [];
for (const c of [...first.children]) { removed.push(c.name); c.remove(); }
return { removed };
```

---

## עיצוב - כן/לא

כן: תמונה full-bleed עם הנושא בשליש העליון, גרדיאנט `#141413` מעוגן ב-pill, pill מלבני ב-`#5E7344` צמוד לטקסט שלו, שורת עדכון אחת ב-Graphik 700, שורת משנה, byline בצבע התפקיד, לוגו תלת-לשוני מהקובץ במיקום DS סעיף 5.

לא: h1 verbatim (זה `hamakom-graphic`); pill ברוחב קבוע או קפסולה; כותרת בשתי שורות; לוגו מטקסט; פס חתימה; שורת כתובת ליד הלוגו; נפילה ל-Inter; אימוג'ים; טקסט ב-340 הפיקסלים התחתונים או ב-250 העליונים בסטורי.
