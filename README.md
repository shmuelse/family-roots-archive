# משפחת סגל — עץ שורשים וארכיון

אתר הנצחה וארכיון משפחתי בעברית, המתפרסם ב־GitHub Pages:

https://shmuelse.github.io/family-roots-archive/

האתר מיועד לבני משפחת סגל, לנכדים ולנינים. עץ המשפחה נפתח מסבתא **רחל סגל (לבית בן-אריה / פרוסטקוב)** ועולה אל הוריה, אחותה, ואל ענפי בן-אריה / פרוסטקוב, שפירא, שלוסברג, סולובייצ׳יק, סגלוביץ וברמן.

## מבנה

- `public/data/family-tree.json` — כל האנשים, הקשרים, דפי העד, הארכיון וקצוות החוט
- `public/images/` — דף העד של ישעיהו שפירא, תיק תדהר ומעטפת התצלום
- `src/` — ממשק האתר
- `.github/workflows/deploy.yml` — בנייה ופריסה ל־GitHub Pages בכל דחיפה ל־`main`

## פיתוח מקומי

```bash
npm install
npm run dev
```

בנייה:

```bash
npm run build
npm run preview
```

האתר נבנה עם נתיב בסיס `/family-roots-archive/`.

## עריכה למורשים

האתר לקריאה בלבד. כפתור **מצב עריכה** מבקש אסימון GitHub Fine-Grained, בודק מול API של GitHub שהאסימון כולל `permissions.push === true`, ורק אז מאפשר עריכה. האסימון נשמר בדפדפן בלבד.

שמירה כותבת את `public/data/family-tree.json` לענף `main` דרך Contents API, ופריסת Pages מתעדכנת אוטומטית.

כדי לאפשר עריכה לבן משפחה: Settings → Collaborators במאגר.

## GitHub Pages

יש להגדיר ב־Settings → Pages את המקור ל־GitHub Actions. לאחר מכן כל דחיפה ל־`main` מפרסמת את האתר.
