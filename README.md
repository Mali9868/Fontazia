<div align="center" dir="rtl">

<img src="create-hebrew-font/assets/icon.svg" width="56" alt="">

# פונטזיה · Fontazia

**סקיל ל־Codex ול־Claude לעיצוב, בנייה ובדיקה של פונטים עבריים**

[![Stars](https://img.shields.io/github/stars/Mali9868/Fontazia?style=flat&label=Stars)](https://github.com/Mali9868/Fontazia/stargazers) [![Downloads](https://img.shields.io/github/downloads/Mali9868/Fontazia/v1.0.0/total?style=flat&label=Downloads)](https://github.com/Mali9868/Fontazia/releases)

[הורדה ישירה](https://github.com/Mali9868/Fontazia/raw/refs/heads/main/create-hebrew-font.zip) · [בריף לעיצוב פונט](create-hebrew-font/projects/brief.md) · [מבחן הכיסא](create-hebrew-font/quality-control/impact.md)

</div>

<div dir="rtl">

איך יודעים אם האות ש׳ שמצאה חן בעינינו במילה ״שמש״ תעבוד גם ב״שלושים ושש״?

פונטזיה מתחילה בכמה אותיות, בוחנת אותן במילים חדשות ומלווה את העיצוב עד לקובץ שאפשר להתקין. אפשר גם להביא פונט קיים, לצרף צילום מסך ולבקש ביקורת ממוקדת.

**המלצה שלי לפני שמתחילות** · אם יש לכן גישה ל־**GPT ASTRA**, אני ממליצה לעבוד איתו כשתיצרו את הפונט.

## הורדת הסקיל

לחצו על [הורדה ישירה של קובץ ה־ZIP](https://github.com/Mali9868/Fontazia/raw/refs/heads/main/create-hebrew-font.zip). הקובץ יורד לתיקיית ההורדות של הדפדפן.

אם ההורדה לא מתחילה, פתחו את [קובץ ההתקנה ב־GitHub](create-hebrew-font.zip) ולחצו על **Download raw file**.

## התקנה מומלצת ב־Codex במחשב

1. חלצו את <code>create-hebrew-font.zip</code>. מצאו את התיקייה <code>create-hebrew-font</code> שמכילה ישירות את <code>SKILL.md</code>.
2. העתיקו את התיקייה כולה לנתיב המתאים. אם תיקיית היעד חסרה, צרו אותה.
   - **macOS ו־Linux** · <code>~/.agents/skills/</code>
   - **Windows** · הדביקו בשורת הכתובת של סייר הקבצים <code>%USERPROFILE%\.agents\skills\</code>
3. פתחו שיחה ב־Codex, הקלידו <code>$</code> ובחרו <code>$create-hebrew-font</code>.

**הסקיל לא מופיע?** ודאו שהנתיב מסתיים ב־<code>.agents/skills/create-hebrew-font/SKILL.md</code> בלי תיקייה כפולה, והפעילו מחדש את Codex. [מדריך Codex](https://developers.openai.com/codex/skills/)

## התקנה ב־Claude בדפדפן

להתקנה בדפדפן השאירו את קובץ ה־ZIP דחוס.

1. פתחו את [Plugins](https://claude.ai/plugins) בסרגל הצד.
2. לחצו על **Add** ובחרו **Upload plugin**.
3. העלו את <code>create-hebrew-font.zip</code> כמו שהוא.
4. ודאו שהסקיל מופיע תחת **Your plugins** ושהוא מופעל. אפשר לפתוח שיחה חדשה ולבקש לעבוד עם פונטזיה.

**מופיע אצלכם Customize?** עברו אל <bdi>Customize → Skills → + → Create skill → Upload a skill</bdi> והעלו את אותו קובץ.

אם אפשרות ההעלאה חסרה בחשבון ארגוני, בדקו עם מנהלי החשבון שהפעלת סקילים והרצת קוד בענן מותרות. [מדריך Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

## התקנה ב־Claude Code

חלצו את הקובץ והעתיקו את התיקייה <code>create-hebrew-font</code> בשלמותה אל <code>~/.claude/skills/</code> בתיקיית הבית. להתקנה בפרויקט יחיד אפשר להעתיק אותה אל <code>.claude/skills/</code> בשורש הפרויקט. פתחו את Claude Code והקלידו <code>/create-hebrew-font</code> כדי להפעיל את הסקיל. [מדריך Claude Code](https://code.claude.com/docs/en/skills)

## נסו את זה אחרי ההתקנה

> השתמשי ב־פונטזיה כדי לעצב פונט לשלט של מאפיית ״לחם חם״. אני רוצה אותיות שמנמנות עם פינות רכות, שאפשר לקרוא מהצד השני של הרחוב. הציגי שלוש סקיצות בשחור על לבן עם אותן מילים. הוסיפי את המילה ״חלום״ כדי שאוכל לראות איך ו׳ משתלבת בין האותיות הרחבות. עצרי לבחירה שלי.

**אחרי שבחרתם כיוון**, נסו לבקש עוד סבב.

> פתחי את הסקיצה שבחרתי למשקל אחד עם כל האותיות העבריות, כולל סופיות. בדקי את המשפט ״ביום שישי הלחם יוצא מוקדם״ גם על שקית קטנה. מסרי קובץ להתקנה, גרסת רשת, מקורות לעריכה ודף תצוגה. צייני אילו סימנים עדיין חסרים.

## הכנת כלי הבנייה במחשב

ב־Claude בדפדפן בניית קבצים תלויה בהרשאות הרצת הקוד ובספריות הזמינות בסביבה. במחשב אפשר להכין את הכלים לפי ההוראות הבאות.

לבנייה ולבדיקות השתמשו בסביבת Python של הפרויקט. הכלים נבדקו עם Python 3.12. אפשר לבקש מ־Codex או מ־Claude Code ליצור סביבה וירטואלית ולהתקין בה את התלויות, או להריץ בסביבה פעילה את הפקודה הבאה.

</div>

```sh
python -m pip install fonttools brotli pillow
```

<div dir="rtl">

להשוואות חזותיות בעברית נדרשת תמיכת RAQM ב־Pillow. לבדיקת ההתקנה, פתחו מסוף בתיקיית הסקיל והריצו את שתי הפקודות. הראשונה אמורה להדפיס <code>True</code> והשנייה בודקת בנייה וייצוא של פונט לדוגמה.

</div>

```sh
python -c "from PIL import features; print(features.check('raqm'))"
python tests/smoke.py
```

<div dir="rtl">

## מה כדאי לבדוק לפני שמשתמשים בפונט?

- **זיהוי אותיות** · הקטינו את הטקסט ובדקו אם קל להבדיל בין ד׳ לר׳, בין ו׳ לז׳ ובין ה׳ לח׳.
- **קצב וריווח** · קראו ״שלום״, ״תשלום״ ו״משלוח״ בגודל שבו ישמש הפונט. האם השי״ן נראית גבוהה או כבדה מדי? האם הרווח בינה לבין הלמ״ד נראה צפוף בכל שלוש המילים? גם מרחקים שווים במדידה יכולים להיראות שונים לעין.
- **אופי** · השוו שתי גרסאות בלי לחשוף את השמות. איזו מהן הייתם בוחרים לשלט, ומה הכריע את הבחירה? כשאפשר, פונטזיה נעזרת בסוכן AI נוסף לביקורת עצמאית.
- **כיסוי** · אם צריך ניקוד, מספרים, אנגלית או סימני מטבע, בקשו אותם במפורש ובדקו אותם בתוכנה שבה תעבדו.

## מה מקבלים בבנייה מלאה?

**TTF** להתקנה במחשב, **WOFF2** להטמעה באתר, דף **HTML** להתנסות בהקלדה מימין לשמאל, מקורות לעריכה ודוח בדיקות. לפני הפרסום בדקו את התוצאה בגודל האמיתי.

---

**פונטזיה עזרה לכם?** לחצו על **☆ Star** בראש העמוד כדי לשמור את הפרויקט ולפרגן. מצאתם תקלה? [פתחו דיווח](https://github.com/Mali9868/Fontazia/issues/new) עם מערכת ההפעלה, הבקשה שכתבתם ומה קרה בפועל. השמיטו פרטים פרטיים וחומר של לקוחות.

**נ.ב.** גם כשאתן מייצרות פונט בעצמכן, שימו לב לזכויות יוצרים :)

© Mali9868 · כל הזכויות שמורות. [פרטי הזכויות](LICENSE)

</div>
