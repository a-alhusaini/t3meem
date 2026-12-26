# وزارة الاتصالات وتقنية المعلومات (`mcit`) — الحصد عبر صفحات HTML الرسمية

## المنهج المختار

**الاستراتيجية:** `html-section`

لا يوجد على موقع وزارة الاتصالات وتقنية المعلومات (`mcit.gov.sa`) قسم مخصص باسم «التعاميم»، ولا خلاصة RSS/Atom، ولا واجهة JSON/API عامة عاملة. أفضل طريقة رسمية مباشرة هي حصد ثلاث صفحات HTML رسمية من **النطاق بدون `www`**:

1. **الأنظمة واللوائح والسياسات** — <https://mcit.gov.sa/ar/acts-and-regulations>
   - صفحة رسمية (HTTP 200، ~85KB) تعرض:
     - «نظام التعاملات الإلكترونية» (PDF)
     - «نظام الاتصالات وتقنية المعلومات» (PDF)
     - «اللائحة التنفيذية لنظام الاتصالات وتقنية المعلومات» (PDF، ملف 2026-03، ~13MB)
     - «سياسة الحوسبة السحابية أولًا للمملكة العربية السعودية» (PDF)
     - «سياسة الاقتصاد الرقمي» (PDF)
   - تحتوي 5 موضوعات تنظيمية و8 روابط PDF (بسبب تكرار بعض الروابط) ولا ترقيم لها.

2. **أخبار الوزارة** — <https://mcit.gov.sa/ar/news>
   - صفحة الإعلانات والأخبار التنظيمية (HTTP 200، ~97KB)، 9 بطاقات في الصفحة.
   - الترقيم عبر `?combine=&page=N` من `page=0` إلى `page=75` (76 صفحة، نحو 681 عنصرًا).
   - عناوين البطاقات في `span.nds-card__content__title`، ورابط كل خبر في `a.nds-btn.nds-btn-primary` بصيغة `/ar/news/<slug>` مع نص «قراءة المزيد».
   - التواريخ لا تظهر في القائمة بل في صفحة الخبر بصيغة `dd/mm/yyyy` (مثال: `12/21/2026`).

3. **إصدارات الوزارة** — <https://mcit.gov.sa/ar/documents>
   - صفحة الوثائق الرسمية (HTTP 200، ~91KB)، 4 صفحات عبر `?combine=&page=0..3`.
   - تضم اللائحة التنفيذية الإنجليزية `Implementing Regulations of the Telecommunications and Information Technology Law` إضافة إلى أدلة وتقارير ووثائق PDF.

إضافة إلى **خريطة الموقع** — <https://mcit.gov.sa/sitemap.xml> (HTTP 200، `application/xml`، ~22KB، 68 رابطًا) التي تسرد الصفحات الأساسية فقط مثل `/ar/acts-and-regulations` و`/ar/documents` و`/ar/news`.

### الترويسات وTLS

- يُستخدم `User-Agent` متصفح عادي (مثل Chrome 122) مع `Accept-Language: ar,en;q=0.9`؛ هذا يكفي لـ `mcit.gov.sa`.
- TLS يتحقق عاديًا (`tls_insecure=false`) ولا حاجة إلى `-k` ولا مصادقة.
- **مهم:** `www.mcit.gov.sa` يعيد صفحة تحدي WAF من F5/BigIP بعنوان «Unauthorized Access || دخول غير مصرح» مع رمز HTTP 200 وحجم ~45KB. لذلك جميع روابط الحصد تستخدم `https://mcit.gov.sa` (بدون `www`) ويُنصح بفحص العنوان/المحتوى لا رمز HTTP فقط.

## الأدلة والروابط المكتشفة

### أمثلة ملفات PDF تنظيمية

- اللائحة التنفيذية لنظام الاتصالات وتقنية المعلومات (2026-03):
  <https://mcit.gov.sa/sites/default/files/2026-03/%D8%A7%D9%84%D9%84%D8%A7%D8%A6%D8%AD%D8%A9%D8%A7%D9%84%D8%AA%D9%86%D9%81%D9%8A%D8%B0%D9%8A%D8%A9%20%D9%84%D9%86%D8%B8%D8%A7%D9%85%20%D8%A7%D9%84%D8%A7%D8%AA%D8%B5%D8%A7%D9%84%D8%A7%D8%AA%20%D9%88%D8%AA%D9%82%D9%86%D9%8A%D8%A9%20%D8%A7%D9%84%D9%85%D8%B9%D9%84%D9%88%D9%85%D8%A7%D8%AA.pdf>
- نظام الاتصالات وتقنية المعلومات:
  <https://mcit.gov.sa/sites/default/files/2023-12/%D9%86%D8%B8%D8%A7%D9%85%20%D8%A7%D9%84%D8%A7%D8%AA%D8%B5%D8%A7%D9%84%D8%A7%D8%AA%20%D9%88%D8%AA%D9%82%D9%86%D9%8A%D8%A9%20%D8%A7%D9%84%D9%85%D8%B9%D9%84%D9%88%D9%85%D8%A7%D8%AA.pdf>
- نظام التعاملات الإلكترونية:
  <https://mcit.gov.sa/sites/default/files/2023-12/%D9%86%D8%B8%D8%A7%D9%85%20%D8%A7%D9%84%D8%AA%D8%B9%D8%A7%D9%85%D9%84%D8%A7%D8%AA%20%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A%D8%A9_0.pdf>
- سياسة الحوسبة السحابية أولًا:
  <https://mcit.gov.sa/sites/default/files/2023-11/%D8%B3%D9%8A%D8%A7%D8%B3%D8%A9%20%D8%A7%D9%84%D8%AD%D9%88%D8%B3%D8%A8%D8%A9%20%D8%A7%D9%84%D8%B3%D8%AD%D8%A7%D8%A8%D9%8A%D8%A9%20%D8%A7%D9%88%D9%84%D8%A7.pdf>
- سياسة الاقتصاد الرقمي:
  <https://mcit.gov.sa/sites/default/files/2023-11/%D8%B3%D9%8A%D8%A7%D8%B3%D8%A9%20%D8%A7%D9%84%D8%A7%D9%82%D8%AA%D8%B5%D8%A7%D8%AF%20%D8%A7%D9%84%D8%B1%D9%82%D9%85%D9%8A.pdf>
- اللائحة التنفيذية (إنجليزي، من صفحة الإصدارات):
  <https://mcit.gov.sa/sites/default/files/2024-01/Implementing%20Regulations%20of%20the%20Telecommunications%20and%20Information%20Technology%20Law%20-.pdf>

### أمثلة روابط أخبار/إعلانات

- <https://mcit.gov.sa/ar/news/%D9%88%D8%B2%D8%A7%D8%B1%D8%A9-%D8%A7%D9%84%D8%A7%D8%AA%D8%B5%D8%A7%D9%84%D8%A7%D8%AA-%D8%AA%D8%B7%D9%84%D9%82-%D9%87%D8%A7%D9%83%D8%A7%D8%AB%D9%88%D9%86-%E2%80%9Cagentic-ai%E2%80%9D-%D9%84%D8%AA%D9%85%D9%83%D9%8A%D9%86-%D8%A7%D9%84%D9%82%D8%B7%D8%A7%D8%B9-%D8%A7%D9%84%D8%AE%D8%A7%D8%B5-%D9%85%D9%86-%D8%AA%D8%B7%D9%88%D9%8A%D8%B1-%D8%AD%D9%84%D9%88%D9%84-%D9%85%D8%A8%D8%AA%D9%83%D8%B1%D8%A9-%D8%A8%D8%A7%D9%84%D8%B0%D9%83%D8%A7%D8%A1>
- <https://mcit.gov.sa/ar/news/%D9%85%D8%AC%D9%84%D8%B3-%D8%A7%D9%84%D8%B5%D8%A7%D8%AF%D8%B1%D8%A7%D8%AA-%D8%A7%D9%84%D8%AA%D9%82%D9%86%D9%8A%D8%A9-%D9%8A%D8%B9%D9%82%D8%AF-%D8%A7%D8%AC%D8%AA%D9%85%D8%A7%D8%B9%D9%87-%D8%A7%D9%84%D8%A3%D9%88%D9%84-%D8%A8%D9%85%D8%B4%D8%A7%D8%B1%D9%83%D8%A9-%D8%A3%D9%83%D8%AB%D8%B1-%D9%85%D9%86-25-%D8%B4%D8%B1%D9%83%D8%A9-%D8%B3%D8%B9%D9%88%D8%AF%D9%8A%D8%A9>

### ما تم نفيه (لا خلاصات/API/قسم تعاميم)

- **RSS/Atom:** `/rss.xml` و`/ar/rss.xml` و`/ar/feed` و`/ar/news/rss.xml` و`/ar/acts-and-regulations/rss.xml` كلها HTTP 404. لا توجد خلاصة.
- **JSON/API:** `/jsonapi` و`/ar/jsonapi` و`/jsonapi/node/article` تقطع الاتصال (OpenSSL unexpected eof)؛ `?_format=json` يعيد HTTP 406 «Not acceptable format: json» مع «Supported formats: html»؛ `/ar/rest` و`/api` و`/ar/api` تعيد 404.
- **مسارات أقسام محتملة:** `/ar/circulars` و`/ar/announcements` و`/ar/regulations` و`/ar/decisions` و`/ar/policies` تعيد 404.
- **البحث في الأخبار:** `/ar/news?combine=تعميم` و`combine=تعاميم` يعيدان صفر بطاقات.
- **robots.txt:** يسمح بالزحف، يحجب `/search/` و`/node/add/` و`/admin/` و`/user/`، ويعلن `Sitemap: https://mcit.gov.sa/sitemap.xml`.
- **sitemap.xml:** 68 رابطًا فقط للصفحات الأساسية (منها `/ar/news` و`/ar/acts-and-regulations` و`/ar/documents`) ولا يتضمن صفحات الأخبار التفصيلية ولا ملفات PDF.

## الحدود والقيود

- لا يوجد قسم أو حقل موحد للتعاميم؛ التعاميم/الأنظمة التنظيمية تظهر في «الأنظمة واللوائح والسياسات» و«الإصدارات» وبعض الإعلانات ضمن «الأخبار»، ويلزم تصفية العناوين/النصوص بالكلمات المفتاحية (تعميم، تعاميم، ضوابط، لائحة، نظام، سياسة، إعلان) واستبعاد الأخبار العامة.
- صفحة `acts-and-regulations` ثابتة ونادرة التحديث وبلا ترقيم.
- `news` تحتاج ترقيمًا كاملًا (`?combine=&page=0..75`) وجلب صفحة كل خبر للتاريخ والنص؛ عناوين البطاقات في القائمة لا تُلتقط من نص الرابط «قراءة المزيد» بل من `span.nds-card__content__title` و`href` البطاقة.
- `documents` 4 صفحات وتحتوي تقارير وأدلة عامة إضافة إلى اللوائح؛ يلزم فرز ملفات اللوائح/السياسات.
- `sitemap.xml` صغير ولا يصلح كفهرس وحيد للأخبار أو PDF.
- `www.mcit.gov.sa` يعيد صفحة تحدي WAF (F5/BigIP) برمز HTTP 200 وعنوان «Unauthorized Access || دخول غير مصرح»؛ استخدم `https://mcit.gov.sa` مع ترويسات متصفح. TLS سليم ولا حاجة إلى `tls_insecure`.

## أمر الإثبات

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id mcit --live
```
