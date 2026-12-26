# الهيئة السعودية للفضاء (ssa) — جلب المحتوى الرسمي عبر واجهة JSON في APIGW

## الطريقة الأفضل
الموقع الرسمي <https://ssa.gov.sa/> مبني على Umbraco مع مكوّنات Angular web components، وصفحة الأخبار `/ar/news/?path=/news/` لا تحتوي القائمة في HTML الثابت بل تستدعي بوابة JSON رسمية على:

```
https://ssa.gov.sa/APIGW/<lang>/api/...
```

الواجهات الرسمية مكتشفة من `/style-library/ssa/common/settings.json` ومن حزم JS الرسمية (`news-listing.min.js`، `search-listing.min.js`، `space-goverence.min.js`).

### الواجهة الأساسية للأخبار/الإعلانات (POST)
```
POST https://ssa.gov.sa/APIGW/ar/api/NewsSearch/GetNews
Content-Type: application/json
Accept: application/json

{"filtrationCriteria":{"dateFrom":null,"dateTo":null,"IsAscending":false},"pageSize":300,"pageIndex":0}
```
تعيد `data.searchResult` بحقول `items[]` و`totalCount=210` و`pagesCount=1` (بحجم ~2.4MB)، وكل عنصر يحتوي:
`id`, `url` (نحو `/ar/news/<slug>/`)، `date` (ISO)، `title`, `brief`, `description` (HTML كامل)، `tags`, `updateDate`.
بديل الترقيم: `pageSize=50` مع `pageIndex=0..4`.

### البحث الداخلي الرسمي (POST)
```
POST https://ssa.gov.sa/APIGW/ar/api/Search
Content-Type: application/json
Accept: application/json

{"filtrationCriteria":{"searchTerms":"تعميم"},"pageSize":20,"pageIndex":0}
```
النتائج تحت `data.result.items[]` (حقول `title` و`brief`). نتائج الاختبار:
- `تعميم`: `totalCount=0`
- `التعاميم`: `totalCount=0`
- `أنشطة الفضاء`: `totalCount=417`
- `تنظيم`: `totalCount=54`
- `ترخيص`: `totalCount=2`

### فحص خفيف عبر GET (جديد الأخبار والأقسام)
```
GET https://ssa.gov.sa/APIGW/ar/api/HomepageSections/GetHomepageSections
```
تعيد JSON بحجم ~20KB (`data.sections[]`): قسم `type=1` و`parentUrl=/ar/news/` يحوي أحدث 6 أخبار بحقول `title`, `brief`, `url`, `date` (أحدثها 2026-12-09)، إضافة إلى أقسام الرئيسية. تعمل بدون ترويسات وتصلح للفحص الدوري السريع والإثبات الحي.

### واجهة حوكمة الفضاء (POST)
```
POST https://ssa.gov.sa/APIGW/ar/api/SpaceGovernance/GetSpaceGovernancePage
Content-Type: application/json
Accept: application/json

{"ContentPath":"/space-governance/","PageSize":10,"FirstPageSize":10,"PageIndex":0}
```
تعيد `data.spaceGovernancePageViewModel` مع `title`, `brief`, `sectors[3]` (المجلس الأعلى للفضاء، وكالة الفضاء السعودية، هيئة الاتصالات والفضاء والتقنية) و`updateDate=2024-12-29`؛ لا تحتوي تعاميم أو PDF.

### صفحات/فهارس مساندة (GET)
- صفحة الأنظمة واللوائح والسياسات الرسمية: <https://ssa.gov.sa/ar/informativeContentPage/?path=/rules-regulations/> (HTTP 200، ~99KB) — تعرض فقط تنظيم وكالة الفضاء السعودية الصادر بقرار مجلس الوزراء رقم (821) وتاريخ 1444/11/24هـ، وتحيل إلى موقع هيئة الخبراء: <https://laws.boe.gov.sa/BoeLaws/Laws/LawDetails/db8ba5c5-726b-471a-aeb0-b02800a195fd/1> (HTTP 200).
- خريطة الموقع الرسمية المعلنة في robots.txt: <https://ssa.gov.sa/sitemap.xml> (HTTP 200، 71 رابطًا) — صفحات ومسارات ثابتة فقط، ولا تسرد تعاميم أو مستندات PDF.

## الأدلة والنتائج المكتشفة
- **لا يوجد قسم تعاميم على الموقع الحالي**: البحث الرسمي عن «تعميم» و«التعاميم» يعيد 0 نتائج، والمسارات `/circulars` و`/regulations` و`/announcements` و`/ar/circulars/` تعيد صفحة 404. `sitemap.xml` لا يتضمن أي تعميم أو PDF.
- **الأخبار/الإعلانات**: `GetNews` تعيد 210 عناصر من 2018-12-27 إلى 2026-12-09. أحدث العناصر:
  - 2026-12-09 — «وكالة الفضاء السعودية تعلن فوز الجمعية الفلكية بالمدينة المنورة بجائزة «مدار الأثر 2026»» — <https://ssa.gov.sa/ar/news/al-madinah-astronomy-association-as-winner/>
  - 2026-12-02 — «وكالة الفضاء السعودية تعلن فوز فريق فلكسات من جامعة الملك فهد للبترول والمعادن في النسخة الثانية من مبادرة «ساري»» — <https://ssa.gov.sa/ar/news/sari-initiative/>
  - 2026-10-22 — «وكالة الفضاء السعودية تشارك في الحدث العالمي لاتصال الفضاء واستدامته 2026» — <https://ssa.gov.sa/ar/news/international-non-terrestrial-networks/>
  - 2026-10-17 — مذكرة تعاون مع وكالة استكشاف الفضاء اليابانية — <https://ssa.gov.sa/ar/news/saudi-space-agency-and-japan-aerospace-exploration-agency-sign-memorandum-of-cooperation-in-the-space-sector/>
- **ملفات PDF**: لم يظهر أي تعميم PDF؛ الملف الوحيد داخل أوصاف الأخبار هو دليل البرامج التدريبية <https://ssa.gov.sa/media/sclb0sav/ssa-training-programs-guide-ar.pdf>.
- **RSS/Atom غير متوفرة**: `/rss.xml` و`/feed` و`/sitemap_index.xml` تعيد صفحة HTML للرئيسية (`Content-Type: text/html`) وليست XML، و`/ar/rss.xml` يعيد HTTP 500. لا توجد خلاصة RSS/Atom.
- **واجهات غير متاحة**: `/api/Announcements/GetAnnouncementsList` و`/api/NewsSearch/GetLatestNews/` تعيد 404. صفحة `/ar/news/?path=/news/` قوقعة Angular فقط (لا تعرض الأخبار في HTML) وتُحمّل عبر `GetNews`.
- **TLS**: الشهادة لا تكتمل سلسلتها في بيئة الفحص (`curl` الصارم يفشل بـ `unable to get local issuer certificate`)؛ `cm.fetch_page` يعيد المحاولة تلقائيًا بخيار `-k` (`tls_insecure=true`). لا حاجة لترويسات خاصة لطلبات GET، وللـ POST يكفي `Content-Type: application/json` و`Accept: application/json`.

## القيود
- واجهات `GetNews` و`Search` و`SpaceGovernance` تقبل **POST فقط** (طلب GET يعيد HTTP 405)، وأداة `verify_site_profile.py` تجرّب GET فقط؛ لذلك يعتمد الإثبات الحي على `GetHomepageSections` و`sitemap.xml` وصفحة الأنظمة، بينما تُستدعى واجهات POST بالحمولات الموثقة أعلاه.
- استجابة `GetNews` كبيرة (~2.4MB عند `pageSize=300`)؛ استخدم `pageSize=50` مع `pageIndex=0..4` أو تخزينًا مؤقتًا.
- الموقع لا ينشر تعاميم حاليًا حسب البحث الرسمي؛ يجب تصفية الأخبار/الإعلانات التنظيمية يدويًا، أو الرجوع إلى رابط التنظيم على `laws.boe.gov.sa` للنصوص التنظيمية.
- الموقع يعيد صفحة 404 مع HTTP 200 لبعض المسارات غير الموجودة (soft 404)؛ تحقق من المحتوى لا من رمز الحالة فقط.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id ssa --live
```
