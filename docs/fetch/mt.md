# وزارة السياحة (mt) — جلب التعاميم عبر واجهة CMS الرسمية (JSON API)

## الطريقة الأفضل
صفحة الأطر التنظيمية الرسمية <https://mt.gov.sa/ar/guidelines-and-regulations> تعرض في HTML المضمّن أحدث **10 مستندات فقط** ضمن عناصر `<li class="doc">` (العنوان، التاريخ، التصنيف، ورابط الملف على `cdn.mt.gov.sa`)، وتحميها Cloudflare/WAF فلا تعمل إلا بترويسات متصفح كاملة (بدونها ترجع 403 صفحة «Attention»). كما أن الـ HTML يحتوي حالة Angular `ng-state` التي تكشف أن المصدر الفعلي للبيانات هو واجهة Strapi الرسمية على `cms.tourism.sa`:

```
GET https://cms.tourism.sa/api/tourism-regulations?locale=ar&populate=%2A&filters%5Bcategories%5D%5Bslug%5D%5B%24eq%5D=circulars&sort=date%3Adesc&pagination%5BpageSize%5D=100
```

هذه هي أفضل طريقة رسمية مباشرة: تعيد **129 تعميمًا** عربيًا كاملًا في صفحتين (100 + 29) بصيغة JSON دون ترويسات خاصة، مع رابط الملف المرفق لكل تعميم.

المعاملات المهمة:
- `locale=ar`: النسخة العربية (النسخة الإنجليزية `locale=en` تعيد عناصر مختلفة/أقل).
- `populate=*`: يضيف `attachment` (وفيه `url` و`mime` و`name`) و`categories` (وفيه `title` و`slug`) و`download_icon` و`background`.
- `filters[categories][slug][$eq]=circulars`: يحصر النتائج في فئة «التعاميم» (slug=`circulars`). بدونه تعيد الواجهة 171 مستندًا تشمل «الأدلة و النماذج» (slug=`regulation-category`).
- `sort=date:desc`: الترتيب الافتراضي ليس بالتاريخ؛ هذا المعامل يرتب من الأحدث (2026-12-14) إلى الأقدم.
- `pagination[pageSize]=100&pagination[page]=2`: Strapi يحدّ `pageSize` بحد أقصى 100؛ الصفحة الثانية تعيد 29 عنصرًا.
- يجب ترميز `[ ]` و`$` في الاستعلام (`%5B` `%5D` `%24`) لأن curl يفسر `[ ]` كنطاق ويُخفق، كما أن الترميز يمنع أخطاء 400.

بنية كل عنصر في `data[]`: `id`, `documentId`, `title`, `slug`, `subtitle`, `description`, `date` (`YYYY-MM-DD`), `attachment.url` (ملف PDF/WEBP/PNG على `https://cdn.mt.gov.sa/mtweb/prod/uploads/...`), `categories[]` (منها `title=التعاميم`, `slug=circulars`), و`localizations`. الإجمالي في `meta.pagination` (`total=129`, `pageCount=2`, `pageSize=100`).

## الأدلة والروابط المكتشفة
- الواجهة أعادت **129 تعميمًا** (صفحة 1: 100، صفحة 2: 29)، وأنواع المرفقات: **89 PDF** و**10 WEBP** و**1 PNG**، ولا يوجد تعميم بلا مرفق. أحدثها:
  - «مشاركة بيانات البرامج والرحلات السياحية مع الوزارة» — 2026-12-14 — <https://cdn.mt.gov.sa/mtweb/prod/uploads/msharkt_byanat_albramj_walrhlat_alsyahyt_me_alwzart_bb3371d97d.pdf>
  - «استثناء مخالفة عدم اجتياز كشف وزيارة الجاهزية التشغيلية من النطاق الزمني» — 2026-12-11 — <https://cdn.mt.gov.sa/mtweb/prod/uploads/1711_5fbb19e04b.pdf>
  - «قرار إداري بشأن إيقاف استقبال طلبات زيادة الطاقة الاستيعابية وطلبات الترخيص لمرفق الضيافة السياحي من نوع (النُزُل) خلال فترة موسم الحج.» — 2026-12-09 — <https://cdn.mt.gov.sa/mtweb/prod/uploads/qrar_ayqaf_rfe_altaqt_alastyeabyt_wtrkhys_alnzl_khlal_mwsm_alhj_1448h_40f2d9945b.pdf>
  - «تعزيز تغطية خدمات الاتصالات داخل مرافق الضيافة السياحية في العاصمة المقدسة والمدينة المنورة.» — 2026-11-23 — <https://cdn.mt.gov.sa/mtweb/prod/uploads/Strengthening_Telecommunications_Coverage_in_Tourism_Accommodation_Facilities_e63df62713.pdf>
  - «إزالة الشعار السابق للهيئة العامة للسياحة والتراث الوطني، وعدم استخدام شعار الوزارة إلا بعد أخذ الموافقات اللازمة.» — 2026-11-16 — <https://cdn.mt.gov.sa/mtweb/prod/uploads/24939_0a1f5c23c2.png>
- بدون الفلتر: `locale=ar&populate=*` تعيد 171 مستندًا (منها 129 تعاميم و42 دليل/نموذج) على 18 صفحة افتراضيًا (10 لكل صفحة).
- خلاصة RSS الرسمية <https://mt.gov.sa/ar/rss.xml> تعمل (HTTP 200، `application/rss+xml`، 50 عنصرًا) لكنها **أخبار فقط** ولا تحتوي أي تعميم أو ملف PDF؛ وتحتاج ترويسات المتصفح الكاملة (بدونها 403). الخلاصة معلنة في HTML عبر `<link rel="alternate" type="application/rss+xml" href="/rss.xml">` لكن المسار `/rss.xml` نفسه يعيد 404 بينما `/ar/rss.xml` يعمل.
- `https://mt.gov.sa/sitemap.xml` يعيد HTTP 200 لكن بنوع `text/html` (صفحة «XML Sitemap» وليست XML صالحًا)، و`cms.tourism.sa/api/sitemap?pLevel=5` يعيد قائمة تنقّل JSON فقط. `robots.txt` معلن عبر المتصفح ويحجب `/sessions/` فقط.
- صفحة HTML الرسمية تعيد 200 (~292KB) بترويسات المتصفح وفيها 10 عناصر `<li class="doc">` فقط؛ طلب curl بلا ترويسات يعيد 403 صفحة WAF «Attention».
- TLS سليم على النطاقين (`tls_insecure=false`) بلا حاجة إلى `-k`.

## القيود
- يجب ترميز أقواس الاستعلام في URL عند تمريره لـ curl؛ وبدون الترميز يفشل curl أو ترجع الواجهة 400.
- Strapi يقيّد `pageSize` بحد أقصى 100، لذا يلزم طلب صفحتين (100 + 29) للحصول على كل التعاميم.
- `date` تاريخ فقط (`YYYY-MM-DD`) بلا وقت نشر، وبعض الملفات صور (WEBP/PNG) وليست PDF.
- الخلاصة RSS للأخبار فقط ولا تصلح لاستخراج التعاميم؛ وHTML الصفحة الرسمية يعرض أحدث 10 مستندات فقط ومحمي بـ WAF يتطلب ترويسات متصفح كاملة.
- الواجهة تعتمد `cms.tourism.sa` (النطاق الرسمي للـ CMS المستخدم في `appConfig.cms.url` داخل الصفحة)، وليست على `mt.gov.sa` نفسه.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id mt --live
```
