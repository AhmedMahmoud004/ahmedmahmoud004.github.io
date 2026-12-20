# Egyptian Blind Technology — تكنولوجيا المكفوفين في مصر

موقع تعريفي بتكنولوجيا المكفوفين في مصر، بإحدى عشرة لغة، ومحتواه مخزَّن في قاعدة بيانات SQLite، ومنه تُبنى نسختان:

1. **تطبيق Flask حقيقي** على PythonAnywhere: https://ahmedmahmoud2005.pythonanywhere.com
2. **صفحات ثابتة** على GitHub Pages: https://ahmedmahmoud004.github.io

## اللغات

العربية (ar)، الإنجليزية (en)، الفرنسية (fr)، الفارسية (fa)، الإسبانية (es)، التركية (tr)، العبرية (he)، الصينية (zh)، الكورية (ko)، السواحيلية (sw)، التشيكية (cs).

العربية والعبرية والفارسية تُعرض باتجاه `dir="rtl"`، والباقي `dir="ltr"`، وكل صفحة تعلن لغتها في `<html lang="…">`، وكل نسخة مرتبطة بأخواتها عبر `hreflang` (في رأس الصفحة وفي `sitemap.xml`).

## البنية

- `translations.py` — نصوص كل الصفحات بكل اللغات (المصدر الذي تُبنى منه قاعدة البيانات).
- `build_db.py` — يبني `site.db` (جداول: `languages`، `settings`، `ui_strings`، `pages`).
- `db.py` — قراءة المحتوى من SQLite.
- `renderer.py` — يبني HTML: `lang`/`dir` لكل صفحة، عنوان ووصف، `hreflang`، Schema (WebSite/WebPage)، رابط تخطي، تنقّل بـ `aria-current`، ومبدّل لغات أصلي (`details/summary`) بكل اللغات.
- `build.py` — يبني نسخة GitHub Pages: مجلد لكل لغة + صفحة اختيار اللغة في الجذر + `404.html` + `sitemap.xml` + `robots.txt` + `.nojekyll`.
- `flask_app.py` — تطبيق Flask: `/<lang>/`، `/<lang>/about`، `/<lang>/contact`، `/sitemap.xml`، `/robots.txt`، `/healthz`، وصفحة 404.
- `assets/style.css` — تباين عالٍ، إطار تركيز واضح، دعم RTL، احترام «تقليل الحركة» و«تباين أعلى».
- `site.db` — قاعدة البيانات المبنية (مشمولة في المستودع).

## تحذير: المفاتيح والأسرار

**لا تضع أي مفتاح API أو كلمة سر أو توكن في هذا المستودع.** كود السيرفر هنا عام ومقصود أن يكون عامًا، لكن المفاتيح تُقرأ وقت التشغيل من متغيّرات البيئة أو من مجلد `instance/` على السيرفر فقط (`instance/ai_key.txt` لمفتاح Gemini)، ومجلد `instance/` مستثنى في `.gitignore` ولا يدخل المستودع. من ينسخ المشروع يضع مفتاحه بنفسه في `instance/` على سيرفره.

## البناء

```bash
python3 build_db.py                 # يبني site.db من translations.py
python3 build.py https://ahmedmahmoud004.github.io
```

## قاعدة البيانات

SQLite عبر وحدة `sqlite3` القياسية: لا مكتبات خارجية ولا خادم قاعدة بيانات. المحتوى كله (النصوص، أسماء اللغات، اتجاهاتها، نصوص الواجهة) في `site.db`، والتطبيقان يقرآن منها مباشرة.

## الإتاحة (WCAG 2.2 مستوى AA)

- لا توجد جداول في أي صفحة بأي لغة؛ المعلومات عناوين وقوائم.
- تباين النص مع الخلفية أعلى من 7:1.
- استخدام كامل بالكيبورد، رابط تخطي، وإطار تركيز ظاهر.
- نص بديل لكل صورة أو أيقونة، وأسماء واضحة للروابط والأزرار.
- `prefers-reduced-motion` و`prefers-contrast` مُحترمان، والتصميم متجاوب بلا عرض أفقي.
- كل صفحة تعلن لغتها واتجاهها، والمبدّل يضع `lang` و`hreflang` على كل رابط لغة.

## التشغيل محليًا

```bash
pip install flask
python3 build_db.py
python3 flask_app.py        # ثم افتح http://127.0.0.1:5000/ar/
```
