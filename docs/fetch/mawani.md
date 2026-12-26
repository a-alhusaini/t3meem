# الهيئة العامة للموانئ (mawani) — الحصد من واجهة Strapi الرسمية /api/circulars

## الطريقة الأفضل
صفحة التعاميم الرسمية <https://mawani.gov.sa/regulations/circulars> هي تطبيق React SPA لا يحتوي التعاميم في HTML (أعيد ~10KB هيكل فقط)، لذلك الطريقة الأفضل هي استدعاء واجهة Strapi الرسمية مباشرة:

```
GET https://mawani.gov.sa/api/circulars?populate=*&locale=ar&pagination[pageSize]=100&pagination[page]=1&sort=ReleaseDate:desc
```

الاستجابة JSON (HTTP 200) وتحتوي `data[]` و`meta.pagination`. لكل تعميم:
- `id` — المعرّف الرقمي.
- `attributes.CircularNumber` — رقم التعميم.
- `attributes.ReleaseDate` — التاريخ بصيغة `YYYY-MM-DD`.
- `attributes.Description` — عنوان/وصف التعميم.
- `attributes.File.data.attributes.url` — مسار PDF نسبي يبدأ بـ `/uploads/` (يُضاف إليه `https://mawani.gov.sa`).

لجلب كل السجلات تُكرَّر الطلبات على `pagination[page]=1..meta.pagination.pageCount` (بحجم 100 صفحتان/3 صفحات حاليًا، أي 205 عنصرًا). يمكن استخدام فلاتر التاريخ:
`filters[$and][0][ReleaseDate][$gte]=YYYY-MM-DD` و`filters[$and][1][ReleaseDate][$lte]=YYYY-MM-DD`.

لا تلزم ترويسات خاصة؛ يعمل الطلب عبر HTTPS مباشرة (الموقع يعيد كوكي WAF عادي `acw_tc`/`SERVERID`). يوجد سكربت الحصد الجاهز `.opencode/skills/t3meem-expand/scripts/harvest_mawani.py` الذي يستخدم هذه الواجهة.

## الأدلة والروابط المكتشفة
- الاستجابة الحية: `application/json`، `meta.pagination = {"page":1,"pageSize":100,"pageCount":3,"total":205}`.
- أمثلة تعاميم:
  - `id=3049` — رقم 43، 2026-12-27، «تنظيم استخدام منطقة الخدمات البحرية خارج حدود ميناء جدة الإسلامي (OPL)» — PDF: <https://mawani.gov.sa/uploads/temym_rqm_43_leam_2026m_2482_5e78e92d7c.pdf>
  - `id=3046` — رقم 42، 2026-12-26، «زيادة فترة الإعفاء من أجور التخزين بالموانئ» — PDF: <https://mawani.gov.sa/uploads/temym_rqm_42_2605_affbec47bf.pdf>
  - `id=3044` — رقم 41، 2026-10-26 — <https://mawani.gov.sa/uploads/temym_rqm_41_27dee6752c.pdf>
  - `id=1457` — رقم 40، 2026-10-25 — <https://mawani.gov.sa/uploads/temym_rqm_40_leam_2026m_ca4016028b.pdf>
- رابط PDF مباشر أعاد HTTP 200 بحجم ~6MB (`application/pdf`).
- صفحة <https://mawani.gov.sa/regulations/circulars> تعيد هيكل SPA فقط (~10KB) بلا روابط تعاميم.
- <https://mawani.gov.sa/sitemap.xml> يحتوي 58 رابطًا ثابتًا منها `/regulations/circulars` فقط ولا يحوي روابط تعاميم. لا توجد خلاصة RSS/Atom للتعاميم. `robots.txt` يمنع `/*` افتراضيًا ثم يسمح بمسار الصفحة.

## القيود
- الواجهة مقسمة صفحات؛ يجب تكرار الجلب حتى `meta.pagination.pageCount` (أو استخدام `pagination[pageSize]=100`).
- روابط الملفات نسبية (`/uploads/...`) ويلزم إضافة أصل الموقع `https://mawani.gov.sa`.
- لا حاجة لترويسات مخصصة أو حل بديل TLS؛ الاتصال HTTPS قياسي ولا يوجد حجب WAF للطلب.
- الصفحة الأصلية ديناميكية ولا يمكن حصدها من HTML، ولا توجد خلاصة أو خرائط موقع للتعاميم.
- بعض الأوصاف تنتهي بأسطر جديدة أو تستخدم تهجئة عربية مختلفة (ی/ي) فيلزم تطبيع النص عند المقارنة.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id mawani --live
```
