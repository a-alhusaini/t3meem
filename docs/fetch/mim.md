# وزارة الصناعة والثروة المعدنية (mim)

## الطريقة الأفضل
الموقع الرسمي الحالي <https://mim.gov.sa/> (يحوّل 301 إلى <https://www.mim.gov.sa/ar>) مبني على Next.js App Router مع Directus CMS، ولا يوفّر قسمًا مستقلًا للتعاميم ولا خلاصة RSS/Atom. أفضل طريقة رسمية للحصد هي **واجهة JSON الرسمية للأخبار/الإعلانات**:

<https://www.mim.gov.sa/api/news?locale=ar&limit=100>

تعيد استجابة JSON مباشرة (`HTTP 200`، `application/json`، ~748KB) فيها:
- `success: true`, `currentPage`, `totalPages: 1`, `totalCount: 75`
- `data[]` وكل عنصر يحوي: `id`, `title` (العنوان العربي عند `locale=ar`), `description`, `publishedDate`, `slug`, `content`, `category`, `categories[{id,value,name_ar,name_en}]`, `imageUrl`
- رابط الخبر الرسمي يُبنى من `slug`: `https://www.mim.gov.sa/ar/media-center/news/<slug>`
- الترقيم الافتراضي 9 عناصر (`totalPages=9`): <https://www.mim.gov.sa/api/news?locale=ar&page=1> — و`limit=100` يعيد جميع العناصر في استجابة واحدة.

تُضاف إليها الصفحات الرسمية التالية:
- **اللوائح والتقارير**: <https://www.mim.gov.sa/ar/knowledge-legislation/regulations-reports> (3 صفحات: `?page=2` و`?page=3`؛ 19 مستندًا تشمل الأنظمة واللوائح التنفيذية والأدلة والتقارير السنوية مع روابط PDF على `cdn.mim.gov.sa` وبيانات JSON مضمّنة في HTML: `id, title, titleAr, publishDate, sector, documentUrlAr, documentUrlEn, status`).
- **الأخبار HTML**: <https://www.mim.gov.sa/ar/media-center/news> (10 صفحات عبر `?page=2..10`؛ 75 خبرًا مع `ItemList` بصيغة JSON-LD وروابط `/ar/media-center/news/<slug>`).
- **خريطة الموقع**: <https://www.mim.gov.sa/sitemap.xml> (فهرس يحيل إلى `/ar/sitemap.xml` و`/en/sitemap.xml`، 208 روابط لكل لغة).

لا تحتاج الطريقة إلى ترويسات خاصة ولا User-Agent خاص ولا TLS غير آمن: شهادة `*.mim.gov.sa` سليمة (`tls_insecure=false`)، و`robots.txt` يسمح بـ `/` ويعلن `Sitemap: https://www.mim.gov.sa/sitemap.xml`.

## الأدلة والروابط المكتشفة
- **لا يوجد قسم تعاميم منفصل**: المسارات `/ar/circulars` و`/en/circulars` و`/ar/announcements` و`/ar/knowledge-legislation/circulars` و`/ar/knowledge-legislation/decisions` و`/ar/knowledge-legislation/laws` و`/ar/media-center/announcements` كلها ترجع 404، والبحث الداخلي `https://www.mim.gov.sa/ar/search?q=تعميم` يعيد `totalResults: 0`.
- **واجهة `/api/news`**: أعادت `HTTP 200` و`content-type: application/json` و748483 بايت و**75 عنصرًا** (أحدثها `2026-09-16`)، ومنها إعلان تنظيمي/تعميمي واضح:
  - <https://www.mim.gov.sa/ar/media-center/news/industrial-activities-regulations-outside-industrial-sites> — «وزارة الصناعة تعلن ضوابط ممارسة الأنشطة الصناعية خارج المواقع المخصصة» (`2025-07-01`، `slug: industrial-activities-regulations-outside-industrial-sites`)
  - <https://www.mim.gov.sa/ar/media-center/news/suspension-acceptance-silica-sands-exploration-licenses> — إيقاف قبول طلبات رخص كشف الرمال السيليكا
  - <https://www.mim.gov.sa/ar/media-center/news/saudi-ministry-extends-exploration-tender-prequalification-deadline> — تمديد فترة تقديم طلبات التأهيل المسبق للمنافسة على رخص الكشف
  - <https://www.mim.gov.sa/ar/media-center/news/saudi-arabia-extends-window-of-application-submission-eep> — تمديد نافذة تقديم طلبات برنامج تمكين الاستكشاف التعديني
- **اللوائح والتقارير**: الصفحة تعيد `HTTP 200` (~347KB) و19 مستندًا على 3 صفحات؛ أحدثها بتاريخ `2026-12-16` («دليل لإدارة الأزمات» و«الدليل الإرشادي لإدارة استمرارية الأعمال»)، ومن أمثلة الملفات: `https://cdn.mim.gov.sa/invLawAR.pdf` و`https://cdn.mim.gov.sa/executiveregulationsAR.pdf` و`https://cdn.mim.gov.sa/u/718ISz`.
- **الخلاصات**: `/rss.xml` و`/feed` و`/atom.xml` و`/ar/rss.xml` و`/en/rss.xml` كلها 404، ولا توجد `<link rel="alternate">` لخلاصة في الصفحات.
- **مسارات API أخرى**: `/api/regulations` و`/api/regulations-reports` و`/api/reports` و`/api/documents` و`/api/guidelines` و`/api/laws` و`/api/policies` و`/api/search` و`/api/services` كلها 404؛ `/api/news` هي الواجهة العامة المتاحة. مضيف CMS الداخلي `mim-cms-directus.mim.gov.sa` غير قابل للحل عبر DNS العام فلا يُستخدم مباشرة.
- **sitemap.xml**: `HTTP 200` ونوع `application/xml`؛ فهرس يشير إلى `/ar/sitemap.xml` و`/en/sitemap.xml` (208 روابط فريدة لكل لغة، منها 75 خبرًا لكل لغة وصفحة اللوائح والتقارير).
- **TLS والترويسات**: تعمل بـ curl افتراضي (بلا UA خاص ولا ترويسات)؛ الشهادة `CN=*.mim.gov.sa` من GoDaddy سارية (12 ديسمبر 2026 – 28 يونيو 2027)، ولا يوجد WAF أو تحدٍّ JavaScript في الاستجابة.

## الاستخراج المقترح
1. اجلب `https://www.mim.gov.sa/api/news?locale=ar&limit=100` واقرأ `data[]`.
2. صنّف العناصر بالكلمات المفتاحية في `title`/`content` (`تعميم|تعاميم|ضوابط|آليات|توجيه|تعليمات|اشتراطات|إلزام`) واستبعد الأخبار المؤسسية والفعاليات والاجتماعات والجوائز.
3. ابنِ رابط الخبر من `slug` وأرشف الأصل الرسمي (صفحة الخبر/المرفقات) تحت `assets/`.
4. للأنظمة واللوائح والأدلة والتقارير، اجلب `/ar/knowledge-legislation/regulations-reports` وصفحاتها `?page=2` و`?page=3`، واستخرج كائنات JSON المضمّنة (`titleAr`, `publishDate`, `documentUrlAr`/`documentUrlEn`) **كبيانات وصفية وروابط رسمية فقط (link-only)**. **ممنوع تنزيل PDF من `cdn.mim.gov.sa` آليًا**: `robots.txt` على `cdn.mim.gov.sa` يعيد `Disallow: /` لكل الوكلاء، والمضيف مُدرج في `_data/compliance_blocklist.json`. تُستخدم روابط PDF كإشارات للإشارة إلى المستند الرسمي دون جلبها أو إعادة استضافتها؛ أي أرشفة كاملة (PDF/HTML) تتطلب إذنًا كتابيًا من الوزارة (`info@mim.gov.sa` / 199001)، مع الإسناد لـ«وزارة الصناعة والثروة المعدنية» ورابط المصدر الرسمي دون الإيحاء برعاية رسمية.

## القيود
- لا يوجد قسم تعاميم/قرارات مخصص على `mim.gov.sa`؛ التعاميم التنظيمية تظهر ضمن الأخبار/الإعلانات أو مستندات اللوائح، ويلزم التصنيف بالكلمات المفتاحية.
- `/api/news` تعيد 75 خبرًا فقط (من الأحدث إلى `2026-09-16`) ولا تحتوي حقل `url` صريحًا؛ استخدم `slug`. الترقيم الافتراضي 9 عناصر و`limit=100` يعيد الكل.
- قسم اللوائح والتقارير لا يملك واجهة JSON منفصلة (البيانات مضمّنة في HTML على 3 صفحات فقط) والملفات على `cdn.mim.gov.sa`.
- لا توجد خلاصة RSS/Atom ولا sitemap مخصص للأخبار (sitemap الموقع 208 روابط).
- بعض الخدمات والتعاميم القطاعية تُنشر على منصات تابعة مثل `taadeen.sa` و`industry.sa` وليست ضمن `mim.gov.sa`.
- لا توجد حاجة لترويسات خاصة أو TLS fallback.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id mim --live
```
