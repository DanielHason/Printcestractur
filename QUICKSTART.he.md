<div dir="rtl">

# התחלה מהירה

[English](QUICKSTART.md)

Printcestractur הוא תוסף ל-Claude שעוזר לתכנן, לבדוק ולהדפיס בתלת מימד. כותבים מה רוצים, גם בעברית, והוא בוחר את המומחה המתאים.

## 1. התקנה

**באפליקציה של Claude (דפדפן או מחשב):**

1. נכנסים ל-**Plugins** ולוחצים **Add**.
2. בוחרים **Add marketplace** ומדביקים `DanielHason/Printcestractur`.
3. מתקינים את **printcestractur** ופותחים צ'אט חדש.

מה שמופיע אצלכם תלוי בתוכנית ובהגדרות הארגון.

**ב-Claude Code:**

</div>

```
claude plugin marketplace add DanielHason/Printcestractur
claude plugin install printcestractur@printcestractur
```

<div dir="rtl">

## 2. שימוש

פשוט שואלים:

- "איזה פילמנט מתאים לתושבת לטלפון ברכב שעומד בשמש?"
- "מה השתבש כאן?" ומצרפים תמונה של ההדפסה
- "תבדוק את קובצי ה-STL האלה לפני שאני מדפיס" ומצרפים את הקבצים

או מפעילים תהליך מלא:

| פקודה | מה היא עושה |
|---|---|
| <span dir="ltr">`/3d-full`</span> | מרעיון ועד קבצים מוכנים להדפסה |
| <span dir="ltr">`/3d-qc-cycle`</span> | בודקת עיצוב קיים, מתקנת ובודקת שוב |
| <span dir="ltr">`/3d-test-print`</span> | מתכננת הדפסות ניסיון קטנות לפני הדפסה גדולה |
| <span dir="ltr">`/3d-feedback`</span> | הופכת תמונות ומידות שלכם לתיקונים וללקחים |
| <span dir="ltr">`/3d-filament-refresh`</span> | מעדכנת צבעים, מק"טים ומוצרים חדשים |

ב-Claude Code מוסיפים את שם התוסף: <span dir="ltr">`/printcestractur:3d-full`</span>

## 3. לא חובה, אבל כדאי

- **זיכרון בין פרויקטים:** מעתיקים את התיקייה [`brain-template`](brain-template) למחשב, קוראים לה `3D Print Brain` ומחברים אותה לצ'אט באפליקציית המחשב. היא נשארת אצלכם. אל תעלו אותה לכאן.
- **מידול ב-Fusion:** מפעילים את החיבור ל-Autodesk Fusion בתוך Claude ומשאירים את Fusion פתוח. בלי Fusion אפשר עדיין לתכנן, להתייעץ ולבדוק קבצים.

## חשוב לדעת

- ההגדרות הן נקודת התחלה. לפני קנייה, בדקו צבע, מק"ט ומלאי באתר היצרן.
- אין להשתמש בחלק מודפס במקום שבו כשל עלול לפגוע באדם, בלי תכנון ובדיקה מקצועיים.

## פידבק

מצאתם טעות, חסר לכם משהו או שיש לכם חוויה לשתף? [פתחו Issue](https://github.com/DanielHason/Printcestractur/issues). אפשר בעברית. נא לא לצרף פרטים אישיים.

</div>
