# كيف تشغّل الموقع وتفتّشه وتنشره

الهدف: من ملفات البيانات والمصدر إلى موقع منشور **مطابق للأرشيف**، مع فحص يثبت أن الصفحة المبنية والبيانات العامة
والروابط كلها سليمة قبل النشر. كل الأوامر من جذر المشروع `t3meem/`، والسكربتات في
`.opencode/skills/t3meem-expand/scripts/`.

**القاعدة الذهبية:** لا تُعدِّل الملفات المولَّدة يدويًا أبدًا — `_data/circulars.json`، `_data/groups.json`،
`_data/meta.json`، `assets/data/circulars.json`، `_site/`. عدّل **المصادر** فقط
(`_data/manual_items.json`، `_data/arbiter_items.json`، `_data/overrides.json`، `_data/window.json`،
`index.html`، `_config.yml`) ثم أعد البناء.

## خريطة العملية خطوة بخطوة

```mermaid
flowchart TD
    S1["1.جهّز المصادر<br/>_data/*_items.json · overrides.json · window.json · assets/"] --> S2["2.أعد بناء البيانات<br/>rebuild.py"]
    S2 --> S3["3.ابنِ الموقع<br/>jekyll build -d _site<br/>أو jekyll serve --no-watch"]
    S3 --> S4["4.تفقّد الموقع<br/>المتصفح: البحث/التصفية/الرابط الدائم/الوضع الليلي/JSON<br/>والمبني: عدد البطاقات وروابط /assets/"]
    S4 --> S5["5.بوابة التحقق<br/>verify.py (OK / FAILED)"]
    S5 -->|"FAIL"| FIX["6.أصلح المصدر أو index.html أو _config.yml"]
    FIX --> S2
    S5 -->|"OK"| S7["7.التزام ودفعة<br/>git commit && git push origin main"]
    S7 --> S8["8.النشر التلقائي<br/>jekyll-gh-pages.yml: build ← verify ← deploy"]
    S8 --> S9["9.تفقّد المنشور<br/>https://a-alhusaini.github.io/t3meem/"]
```

### جدول الخطوات (المدخل ← المخرج ← بوابة النجاح)

| # | المرحلة | الأمر / الإجراء | المخرج | بوابة النجاح |
|---|---|---|---|---|
| 1 | تجهيز المصادر | تعديل `_data/*_items.json` أو `overrides.json` أو `window.json` أو `assets/` أو `index.html` | مصادر نظيفة | لا تعديل يدوي لأي ملف مولَّد |
| 2 | بناء البيانات | `python3 .opencode/skills/t3meem-expand/scripts/rebuild.py` | `_data/circulars.json`، `_data/groups.json`، `_data/meta.json`، `assets/data/circulars.json` | لا `WARN missing local file`؛ ملخص `items: N` يطابق `_data/meta.json.count` |
| 3 | بناء الموقع | `jekyll build -d _site` (أو `jekyll serve -H 0.0.0.0 -P 4000 --no-watch`) | `_site/index.html` + نسخة `assets/` | خروج `0`؛ `baseurl: "/t3meem"` مطبَّق على روابط الأصول |
| 4 | التفتيش | فتح `<http://localhost:4000/t3meem/>` وتجربة البحث/التصفية/الرابط الدائم/الوضع الليلي/JSON، وفحص `_site/index.html` | موقع يعمل بصريًا وآليًا | عدد البطاقات = `meta.count`، وكل رابط `/assets/` يفتح ملفًا موجودًا |
| 5 | بوابة التحقق | `python3 .opencode/skills/t3meem-expand/scripts/verify.py` (`--json` للإخراج الآلي) | `OK: …` أو `FAILED: …` | رمز خروج `0`؛ أي `FAIL` يمنع النشر |
| 6 | إثبات إضافي | `selftest.py` ثم `reconcile.py` | اختبارات ذاتية + اتساق الوثائق | `Ran … tests … OK` و`reconcile: … -> OK` |
| 7 | الالتزام | `git add -A && git commit` ثم `git push origin main` | `main` محدَّثة بالبيانات والموقع | لا ملفات مولَّدة معدَّلة يدويًا في الالتزام |
| 8 | النشر | `.github/workflows/jekyll-gh-pages.yml` يبني ثم يتحقق ثم يوزّع | <https://a-alhusaini.github.io/t3meem/> | نجاح وظيفتي `build` و`deploy` في Actions |
| 9 | فحص ما بعد النشر | افتح رابط المشروع ورابط `assets/data/circulars.json` | موقع حيّ مطابق للمحلي | HTTP 200، العدد = `meta.count`، والوضع الليلي والبحث يعملان |

## 1) التشغيل المحلي

```sh
python3 .opencode/skills/t3meem-expand/scripts/rebuild.py
jekyll build -d _site
jekyll serve -H 0.0.0.0 -P 4000 --no-watch
```

- محليًا: <http://localhost:4000/t3meem/>
- من الشبكة: `http://<IP-الجهاز>:4000/t3meem/`
- المسار `/t3meem/` ليس خطأً: `_config.yml` يضبط `baseurl: "/t3meem"` و`url: "https://a-alhusaini.github.io"`
  لأن الموقع منشور كـ **صفحة مشروع** على GitHub Pages، و`index.html` يستخدم `relative_url` لكل روابط الأصول
  (بما فيها رابط JSON في `application/ld+json` والتذييل). زيارة الجذر `/` تُرجع 404.
- `--no-watch` يعني أن الخادم لا يراقب التعديلات: بعد أي تغيير في المصادر أو `index.html` أو `_config.yml`
  نفّذ `rebuild.py` ثم `jekyll build -d _site` ثم أعد تشغيل الخادم.

بناء فقط (بدون خادم): `jekyll build -d _site` ثم انسخ `_site/` إلى أي استضافة ثابتة
(Netlify، Cloudflare Pages، Nginx…). الموقع صفحة واحدة بلا إضافات Jekyll (`plugins: []`).

لإعادة تشغيل الخادم، نفّذ الأمرين في **سطرين منفصلين** (حتى لا يقتل `pkill` صدفة الأمر نفسه):

```sh
pkill -f "[j]ekyll serve"
```

```sh
jekyll serve -H 0.0.0.0 -P 4000 --no-watch
```

## 2) تفتيش الموقع (بصريًا وآليًا)

### أ) في المتصفح

- **البحث النصي** (`#q`، اختصار `/` للتركيز و`Escape` لمسحه): يغطي العنوان، الجهة، الرقم، النوع، التاريخين
  الميلادي والهجري، الملاحظة، المصدر. يتجاهل التشكيل والتطويل ويوحّد الهمزات (أ/إ/آ→ا) والياء (ى→ي)
  والتاء المربوطة (ة→ه)، فاكتب «الموانئ» أو «المواني» أو «الموانى» سواء.
- **قائمة الجهة** (`#entity`): مرتّبة حسب عدد السندات، وكل خيار يعرض العدد.
- **«آخر أسبوعين فقط»** (`#recent`): يبقي السندات الموسومة بشارة `recent_label_ar` في `_data/window.json`
  (تاريخ النشر ≥ `recent_start`). تسمية الشارة والفلتر تأتي من `_data/window.json` لا من نص ثابت في `index.html`.
- **العدّاد** (`#count`): «يعرض X من N سندًا» ويتحدّث مع كل تصفية، مع عدّادات لكل شهر، ورسالة عند عدم وجود نتائج.
- **الرابط الدائم**: أيقونة 🔗 بجانب العنوان تنسخ رابطًا مباشرًا للبطاقة (`#item-<id>`)، وفتحه يبرز البطاقة.
- **الوضع الليلي**: زر «🌙 الوضع الليلي» أعلى الصفحة؛ الاختيار يُحفظ في `localStorage['t3meem-theme']`،
  وأول زيارة تتبع تفضيل النظام (`prefers-color-scheme`). الألوان كلها متغيرات CSS في `:root` و
  `[data-theme="dark"]` داخل `index.html`.
- **حالة التصفية في الرابط**: تُحفظ في query string (`?q=…&entity=…&recent=1`) ويمكن مشاركتها أو إعادة فتحها.
- **كل روابط الأصول والمصادر** تفتح في تبويب جديد (`target="_blank" rel="noopener"`).

### ب) في الملفات المبنية

`jekyll build` ينتج `_site/index.html` وينسخ `assets/` إلى `_site/assets/`. تفقّد:

- عدد بطاقات `<div class="item"` في `_site/index.html` = `site.data.meta.count` = طول `_data/circulars.json`.
- كل رابط `/t3meem/assets/…` في الصفحة يقابله ملف تحت `_site/assets/…` (بعد إزالة بادئة `baseurl`).
- `_site/assets/data/circulars.json` مطابق لـ `_data/circulars.json` و`assets/data/circulars.json`.

هذه الفحوص كلها مؤتمتة في `verify.py` — لا تعتمد على الفحص البصري وحده.

## 3) البيانات للاستخدام البرمجي

- `assets/data/circulars.json` — نسخة عامة من `_data/circulars.json` (مصفوفة سجلات، الحقول كما في
  `.opencode/skills/t3meem-expand/references/site-and-data.md`). متاحة على الموقع عبر
  `/t3meem/assets/data/circulars.json`، ومُعلَن عنها كـ `DataDownload` في `application/ld+json`.
- `_data/groups.json` — نفس السندات مجمّعة شهريًا (`key`: `YYYY-MM`)، وتغذّي عناوين الأشهر في الصفحة.
- `_data/meta.json` — النافذة، العدد، تاريخ الجمع، وعدد الجهات؛ يغذّي السطر التعريفي أعلى الصفحة.
- `_data/circulars.json` — المصدر الذي تبني عليه الصفحة (ينتجه `rebuild.py` من `arbiter_items.json`
  + `manual_items.json` + `overrides.json`، مفلترًا على `[since, until]` ومرتّبًا الأحدث أولًا).

## 4) التحقق قبل النشر

```sh
python3 .opencode/skills/t3meem-expand/scripts/verify.py
python3 .opencode/skills/t3meem-expand/scripts/selftest.py
python3 .opencode/skills/t3meem-expand/scripts/reconcile.py
```

- `verify.py` يفحص: صلاحية كل ملفات JSON؛ النافذة الزمنية والتواريخ الميلادية/الهجرية؛ تفرّد المعرّفات
  وkebab-case؛ الحقول المطلوبة وصحة `source`؛ شارة النافذة؛ وجود أصل محلي لكل سند وعدم فقدان أي ملف مشار إليه؛
  تطابق `assets/data/circulars.json` و`_site/assets/data/circulars.json` مع `_data/circulars.json`؛
  عدد البطاقات في `_site/index.html` وسلامة كل روابط `/assets/` (مع احترام `baseurl`)؛ واتساق سجل الجهات
  (فحص يدوي حديث أو فحص آلي ناجح بلا مرشحين جدد).
- **رمز الخروج:** `0` فقط عند `OK: …`؛ `1` عند أي سطر `FAIL`. سطر `WARN unreferenced assets` تحذير غير مُفشِل
  (مثل ملفات تعاميم المساهمين المستبعدة والمحفوظة للرجوع إليها).
- مع `--json` يُطبع تقريرًا آليًا فقط (`ok`, `items`, `counts`, `fails`, `warnings`, `authorities`) بالرمز نفسه.
- `selftest.py` اختبارات ذاتية سريعة بلا إنترنت (تشمل بناء الصفحة والتحقق و`baseurl`)، و`reconcile.py` يتحقق
  من اتساق الأعداد والأدلة. للتحقق الكامل قبل الالتزام: `./ci.sh` → `t3meem CI: CLEAN`
  (انظر `docs/how-to-automate.md`).

## 5) النشر

### أ) GitHub Pages (الطريق الرسمي)

`.github/workflows/jekyll-gh-pages.yml` يعمل عند الدفع إلى `main` (أو تشغيل يدوي من Actions):

1. `actions/checkout@v4` + `actions/configure-pages@v5` (إعداد `pages: write` و`id-token: write`).
2. `actions/jekyll-build-pages@v1` يبني `_site/` باستخدام `_config.yml`.
3. `python3 .opencode/skills/t3meem-expand/scripts/verify.py` **بوابة نشر**: يفشل النشر إن كانت البيانات
   المولَّدة outdated أو الصفحة المبنية ناقصة أو روابط الأصول مكسورة.
4. `actions/upload-pages-artifact@v3` ثم `actions/deploy-pages@v5` إلى
   <https://a-alhusaini.github.io/t3meem/>.

`concurrency.group: "pages"` مع `cancel-in-progress: false` يمنع تداخل عمليتي نشر دون إلغاء نشر جارٍ.
لذا انسخ `_site/` وتأكد من `verify.py` محليًا **قبل** `git commit && git push origin main`، فالالتزام يجب أن
يحمل البيانات المولَّدة المتسقة مع المصادر لأن Workflow لا يعيد تشغيل `rebuild.py`.

### ب) استضافة ثابتة أخرى

انسخ محتوى `_site/` فقط (وليس جذر المشروع) إلى الاستضافة، مع التأكد من أن `baseurl: "/t3meem"` يطابق مسار
النشر؛ إن نُشر الموقع على جذر نطاق آخر اضبط `baseurl: ""` في `_config.yml` ثم أعد `jekyll build -d _site`
و`verify.py`.

## تعريف الإنجاز (Definition of done)

- [ ] المصادر محدَّثة، و`rebuild.py` أُعيد تشغيله بلا `WARN missing local file`، والملفات الأربعة المولَّدة متطابقة.
- [ ] `jekyll build -d _site` نجح، و`<http://localhost:4000/t3meem/>` يعرض البحث والتصفية والروابط الدائمة والوضع الليلي.
- [ ] رابط JSON (`/t3meem/assets/data/circulars.json`) يعيد نفس عدد السندات في `_data/meta.json`.
- [ ] `verify.py` → `OK` (رمز `0`)؛ `selftest.py` → `OK`؛ `reconcile.py` → `OK`.
- [ ] الخادم أُعيد تشغيله إن كان يعمل (`--no-watch`)، والتغييرات مُلتزَم بها ومدفوعة إلى `main`.
- [ ] وظيفة `deploy` في `jekyll-gh-pages.yml` نجحت، ورابط <https://a-alhusaini.github.io/t3meem/> يستجيب بـ 200.

## استكشاف الأخطاء

| الرسالة / العَرَض | السبب والإصلاح |
|---|---|
| 404 عند `http://localhost:4000/` | الموقع صفحة مشروع: افتح `/t3meem/` (أو اضبط `baseurl: ""` للنشر على جذر نطاق) |
| الخادم يعرض بيانات قديمة | `jekyll serve` يعمل بـ `--no-watch`: نفّذ `rebuild.py` ← `jekyll build -d _site` ثم أعد التشغيل بأمرين منفصلين |
| `pkill -f "jekyll serve"` يقتل الصدفة | استخدم `pkill -f "[j]ekyll serve"` في أمر مستقل عن أمر التشغيل |
| `verify.py: FAIL built page has N cards` | `_site/index.html` قديم أو `rebuild.py` لم يُشغَّل بعد تعديل المصادر |
| `verify.py: FAIL broken built link: /t3meem/assets/…` | ملف مفقود في `assets/`، أو `_config.yml.baseurl` لا يطابق مسار النشر، أو بناء Jekyll لم ينسخ الأصول |
| `verify.py: FAIL out of sync` / `FAIL … circulars.json` | البيانات العامة أو نسخة `_site/` غير محدَّثة — شغّل `rebuild.py` ثم `jekyll build -d _site` |
| `verify.py: WARN unreferenced assets` | ملفات محفوظة بلا سند مُدرج (مثل تعاميم المساهمين المستبعدة) — تحذير غير مُفشِل، لا تحذفها بلا مراجعة |
| `jekyll` غير موجود | ثبّت Jekyll 4.3.4 (`gem install jekyll -v 4.3.4`)؛ في Actions يُبنى الموقع بـ `actions/jekyll-build-pages@v1` |
| فشل `verify.py` داخل `jekyll-gh-pages.yml` | الدفعة لا تحمل بيانات مولَّدة متسقة مع المصادر — أعد `rebuild.py` + `jekyll build -d _site` + `verify.py` محليًا ثم ادفع مجددًا |
| البحث لا يجد كلمة بصيغة أخرى | تحقّق من تطبيع العربية في `norm()` داخل `index.html` ومن أن الحقل موجود في `data-q` |

التفاصيل التقنية: `.opencode/skills/t3meem-expand/references/site-and-data.md`،
و`docs/how-to-add-one-circular.md` لتعديل سند واحد، و`docs/how-to-automate.md` للجدولة و`ci.sh`.
