# الهيئة العامة للنقل (tga) — جلب التعاميم البحرية عبر طلب MediaContent الرسمي

## الامتثال (لا تُنسخ الملفات علنًا)
- Job الإلي: طلب AJAX رسمي واحد بـ `pagesize=100` + صفحة القسم + حتى صفحتين داخليتين، كاش 900 ثانية، retries=1، timeout 20–35 ثانية، مع احترام robots.txt (مسموح بالكامل وفق RFC 9309 — الملف سطر Sitemap فقط) وترويسة `X-Requested-With` المطابقة لاستدعاء الموقع، دون تجاوز CAPTCHA/WAF أو استخدام endpoints داخلية.
- الأرشيف **link-only**: تُحفظ البيانات الوصفية (العنوان/رقم التعميم/السنة) مع رابط المصدر الرسمي (`maritime-circulars` أو `/ar/WebSiteFile/<guid>`) وإسناد «الهيئة العامة للنقل»؛ **يُمنع إعادة نشر ملفات PDF أو لقطات HTML كاملة دون ترخيص/إذن من الهيئة** (شروط الاستخدام تقصر المحتوى على الاستخدام الشخصي وتمنع الاستخدام التجاري دون ترخيص، وتشترط الاحتفاظ بإشعارات حقوق النشر). لا تُستخدم `sync_originals`/`auto_ingest`/`uqn_issue` مع هذا الموقع.
- روابط ملفات `/ar/WebSiteFile/<guid>` أعلاه روابط مصدر رسمية للإسناد فقط؛ لا تُنَزَّل ولا تُخزَّن نسخ عامة. شروط البيانات المفتوحة غير قابلة للتطبيق على ملفات التعاميم PDF — راجع الشروط دوريًا.
- الصفحات `data-sharing-request` و`information-access-request` خدمات تتطلب تسجيل دخول وليست صفحات شروط، و`sitemap.xml` غير مستخدم في الجلب النشط.

## الطريقة الأفضل
صفحة القسم الرسمية <https://tga.gov.sa/ar/activities-services/maritime-circulars> («التعليمات والتعاميم» ضمن النقل البحري) لا تتضمن قائمة التعاميم في HTML الأولي؛ تحتوي فقط على النص التعريفي ثم يستدعي JavaScript الرسمي الطلب:

```
GET https://tga.gov.sa/ar/MediaCenter/MediaContent?page=1&recordId=27&recordType=ActivitiesServices&isFile=true&sortType=descending&pagesize=100
Header: X-Requested-With: XMLHttpRequest
```

هذا هو نفس الطلب الذي يستخدمه الموقع (في `Framework.Communicator.loadHTMLContent` بمعرّف `recordId=27` و`recordType=ActivitiesServices` و`isFile=true`). الاستجابة جزء HTML (fragment) يحتوي بطاقات التعاميم. المعاملات المهمة:
- `recordId=27` و`recordType=ActivitiesServices`: معرّف قسم التعليمات والتعاميم البحرية.
- `sortType=descending`: ترتيب من الأحدث إلى الأقدم (بدونه يبدأ من تعميم 1 لسنة 2019).
- `pagesize=100`: يعيد جميع التعاميم (84 حاليًا) في استجابة واحدة بدل 6 بطاقات لكل صفحة على 14 صفحة.
- `searchKey=...`: بحث نصي اختياري داخل عناوين التعاميم.
- `X-Requested-With: XMLHttpRequest`: مطلوب للحصول على جزء القائمة؛ بدونه يعيد المسار صفحة الهيكل الكامل (~186KB) دون بطاقات التعاميم. يجب إرسال الترويسة مرة واحدة فقط؛ إرسالها مرتين يجعل الخادم يحوّل إلى `/ar/media-center/news`.

كل بطاقة (`div.card`) تحتوي: العنوان (`div.fs-18.fw-bold`)، «رقم التعميم»، «سنة التعميم»، ورابط «تحميل الملف» إلى `/ar/WebSiteFile/<guid>`. روابط الملفات تعيد `Content-Type: application/pdf`.

## الأدلة والروابط المكتشفة
- الطلب أعلاه أعاد **84 تعميمًا** (84 رابط PDF فريدًا من نوع `/ar/WebSiteFile/<guid>`)، مرتبة من الأحدث:
  - تعميم **84** لسنة **2026** — «الحد من نداءات الاستغاثة الخاطئة ورفع مستوى الوعي بإجراءات استخدام أجهزة الاتصال اللاسلكية» — <https://tga.gov.sa/ar/WebSiteFile/1e6e52cb-236c-410b-a0dd-7f6bd0d42322>
  - تعميم **83** لسنة **2026** — «الدليل المحدث المتعلق بمصطلح قناعة الإدارة» — <https://tga.gov.sa/ar/WebSiteFile/eb8cecd3-f4c6-4373-91bd-24e5f0f2dd64>
  - تعميم **82** لسنة **2026** — المتطلبات الوطنية لنقل/وصول المواد النووية أو المشعة بحرًا — <https://tga.gov.sa/ar/WebSiteFile/509a9f74-4b0d-4fd0-ba2e-277442284190>
  - تعميم **81** لسنة **2026** — تأشيرات البحارة العاملين في المملكة — <https://tga.gov.sa/ar/WebSiteFile/32ca270b-83f9-48cc-8f2f-438faf0ac67b>
  - تعميم **80** لسنة **2026** — الخطوط التوجيهية للمعاينات وفق النظام المنسّق HSSC 2025 — <https://tga.gov.sa/ar/WebSiteFile/9bf94449-f437-4639-b346-500d12e232e3>
  - تعميم **79** لسنة **2025** — الدروس المستفادة من الحوادث البحرية — <https://tga.gov.sa/ar/WebSiteFile/06f369bb-fd3c-4dfb-a7e1-caa2b23417ca>
  - وأقدمها التعميم **1** لسنة **2019** (صفحة 14).
- الصفحة الافتراضية (بدون `pagesize`) تعرض 6 بطاقات وتشير إلى 14 صفحة؛ `page=2` مع `pagesize=100` يعيد 0 بطاقات، ما يؤكد أن العدد الكلي 84.
- لا توجد خلاصة RSS/Atom: `https://tga.gov.sa/ar/rss` و`https://tga.gov.sa/rss.xml` يعيدان 404، ولا يوجد feed في HTML الصفحة.
- `robots.txt` يشير إلى sitemap رسمي: <https://tga.gov.sa/sitemap.xml> (983 رابطًا). يضم صفحة `maritime-circulars` فقط ولا يضم صفحات تفاصيل أو ملفات التعاميم.
- توجد نسخة إنجليزية من نفس الطلب: `/en/MediaCenter/MediaContent?page=1&recordId=27&recordType=ActivitiesServices&isFile=true&sortType=descending` (تعيد 6 بطاقات افتراضيًا وروابط `/en/WebSiteFile/<guid>`).

## القيود
- الاستجابة HTML وليست JSON، وتحتاج تحليل بطاقات `div.card` مع فك ترميز HTML entities (العناوين العربية تصل كمراجع رقمية مثل `&#x...;`).
- يجب إرسال ترويسة `X-Requested-With: XMLHttpRequest`؛ بدونها لا تظهر بطاقات التعاميم.
- البطاقة تعرض رقم التعميم والسنة فقط دون تاريخ نشر منفصل؛ لاستخراج تاريخ النشر يجب قراءة ملف PDF المرتبط.
- هذا القسم يغطي التعاميم البحرية تحديدًا؛ تعاميم أنشطة النقل الأخرى قد تظهر ضمن الأخبار/الأنظمة أو صفحات أخرى.
- الموقع يعمل عبر HTTPS عادي بشهادة صالحة (لا حاجة لـ `-k`) ويحجب الطلبات غير المتوقعة أحيانًا إن غابت الترويسة، لذا يُفضّل استخدام الطلب الرسمي أعلاه مباشرة.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id tga --live
```
