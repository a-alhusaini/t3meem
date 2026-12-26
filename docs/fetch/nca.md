# الهيئة الوطنية للأمن السيبراني (`nca`) — الجلب عبر واجهة CMS الرسمية JSON

## المنهج المختار

**الاستراتيجية:** `json-api`

موقع `https://nca.gov.sa/` مبني على Next.js App Router، ويعرض الصفحات من خلفية CMS رسمية على:
`https://backend.nca.gov.sa/api` (GET عام، `application/json`، بلا مصادقة ولا WAF). اكتُشفت القاعدة والمسارات من ملفات JavaScript الرسمية للموقع.

لا يوجد قسم منفصل باسم «التعاميم» ولا schema باسم `circulars`/`announcements` (تعيد HTTP 400)، لذلك يُجمع المحتوى التنظيمي الرسمي من:

1. **الوثائق التنظيمية (ضوابط/أطر/أدلة):**
   - `GET https://backend.nca.gov.sa/api/public/cms/content/controls-list?size=100&page=0` — 8 وثائق ضوابط.
   - `GET https://backend.nca.gov.sa/api/public/cms/content/frameworks-and-standard-list?size=100&page=0` — 6 أطر ومعايير.
   - `GET https://backend.nca.gov.sa/api/public/cms/content/guidelines-list?size=100&page=0` — 5 أدلة إرشادية.
2. **الأخبار والإعلانات/التعاميم:**
   - `GET https://backend.nca.gov.sa/api/public/cms/content/news?size=50&page=0&sort=publishDate,desc` — 362 عنصرًا، مع ترقيم `page` (الحد `size` عملي حتى 200).
   - التفاصيل: `GET https://backend.nca.gov.sa/api/public/cms/content/news/{id}` أو `/public/cms/content/{schemaSlug}/{idOrSlug}` (مثل `/public/cms/content/controls-list/175` و`/controls-list/osmacc`).
3. **البحث الداخلي الرسمي:**
   - `GET https://backend.nca.gov.sa/api/public/cms/content/search?q=تعميم&size=100&page=0` — 43 نتيجة مختلطة (أخبار، ضوابط، أطر، أدلة، مرئيات عموم). يعمل مع أي كلمة مثل `ضوابط` أو `أم القرى`.
4. **بدائل HTML رسمية:**
   - `https://nca.gov.sa/ar/regulatory-documents/` و`https://nca.gov.sa/ar/news/` (HTTP 200؛ روابط تفاصيل على شكل «قراءة المزيد»).

الترويسات المستخدمة: `Accept: application/json` و`Accept-Language: ar`. TLS يتحقق عاديًا على `nca.gov.sa` و`backend.nca.gov.sa` دون `tls_insecure`، ولا توجد حاجة إلى ترويسات متصفح خاصة.

## الأدلة والروابط المكتشفة

- `https://nca.gov.sa/` يحوّل 308 إلى `/ar/` ثم 200 (HTML ~650KB).
- `https://nca.gov.sa/sitemap.xml` (HTTP 200، `application/xml`، ~258KB، 1956 رابطًا) يضم 21 رابط `regulatory-documents` و503 أخبار (363 عربيًا + 140 إنجليزيًا) لكنه لا يفصل التعاميم.
- `https://nca.gov.sa/robots.txt` يسمح بـ `/` ويعلن `Sitemap: https://nca.gov.sa/sitemap.xml`.
- `/rss.xml` و`/feed` و`/atom.xml` تعيد صفحة HTML عامة (fallback) وليست خلاصة RSS/Atom؛ لا توجد خلاصة.
- `circulars`/`circular`/`announcements`/`decisions`/`regulations` على `/public/cms/content/...` تعيد HTTP 400.

### حقول JSON المهمة

لكل عنصر في `content[]`:
- `id` — المعرّف الرقمي (مثل `186`).
- `schemaSlug` / `schemaId` — نوع المحتوى (`controls-list`=4، `frameworks-and-standard-list`=6، `guidelines-list`=8، `news`=16، `new-public-consultations`=631).
- `detailsPage.byId` و`detailsPage.bySlug` — رابط الصفحة الرسمية، مثل `/regulatory-documents/frameworks-and-standard-list/186` و`/news/registration`.
- `publishDate` / `modifiedAt` — التواريخ بصيغة ISO.
- `values.title.value` — العنوان العربي.
- `values.content.value` — محتوى HTML مع روابط PDF.
- `values.attachments.value[]` — مرفقات بصيغة `FILE_LIST` تحتوي `name` و`directLink` و`externalLink` و`mimeType` و`contentLength`.
- `totalElements`, `totalPages`, `pageable`, `content` — بنية Spring Data للترقيم.
- ملفات CDN: `https://cdn.nca.gov.sa/api/public/cms/files/{contentId}` أو `directLink`/`externalLink`.

### أمثلة روابط/وثائق مكتشفة

- «الضوابط الأساسية للأمن السيبراني» — <https://nca.gov.sa/ar/regulatory-documents/controls-list/ecc/> (id=176)
- «ضوابط الأمن السيبراني لجهات القطاع الخاص من غير ذوات البنى التحتية الحساسة» — <https://nca.gov.sa/ar/regulatory-documents/controls-list/ncnicc/> (id=2085، 2025-12-28)
- «المعايير الوطنية للتشفير NCS-2: 2026» (محدثة 2026-12-13) — <https://nca.gov.sa/ar/regulatory-documents/frameworks-and-standard-list/ncs/> (id=186)
  - PDF: <https://cdn.nca.gov.sa/api/public/cms/files/5cf65ef5-2be6-4d20-abf5-b1385eb6abb5_NCS-2-ar_13-12-2026-.pdf>
- «الأدلة الإرشادية لتطبيق ضوابط الأمن السيبراني» — <https://nca.gov.sa/ar/regulatory-documents/guidelines-list/igcc/> (id=1334)
- إعلان التسجيل لمزاولي أنشطة الأمن السيبراني — <https://nca.gov.sa/ar/news/registration/> (id=2656، 2026-10-02)
- «جدول تصنيف مخالفات الأمن السيبراني وما يقابلها من العقوبات» — <https://nca.gov.sa/ar/news/cybersecurity-violations/> (id=2701، 2026-10-30)

## الحدود والقيود

- لا يوجد قسم «تعاميم» مستقل ولا حقول موحدة للتعاميم؛ يجب الجمع بين الوثائق التنظيمية الثلاث وأخبار/إعلانات الهيئة وتصفية العناوين/النصوص (تعميم، ضوابط، إلزام، تسجيل، مخالفات) واستبعاد الأخبار العامة والمرئيات.
- الأخبار 362 عنصرًا؛ يلزم الترقيم عبر `page`/`size` وطلب تفاصيل كل خبر عبر `/public/cms/content/news/{id}`. الترتيب الافتراضي ليس بالأحدث، لذا يجب تمرير `sort=publishDate,desc`.
- مستخرج `inspect_websites.py` الافتراضي لا يستخرج روابط من JSON الهيئة لأن الروابط داخل `detailsPage.byId/bySlug` وليست ضمن مفاتيح `url/href/link`؛ يلزم هارفيستر JSON مخصص يقرأ `detailsPage` و`values.title.value` و`values.content.value`، أو استخدام صفحة HTML الرسمية كبديل.
- صفحة `regulatory-documents` HTML تعرض البطاقات بروابط «قراءة المزيد» لكنها لا تُظهر كل العناصر في الصفحة الرئيسية (تعرض جزءًا فقط)، والواجهة JSON تعيد القائمة الكاملة.
- `sitemap.xml` لا يفصل التعاميم، ولا توجد خلاصة RSS/Atom. TLS سليم ولا حاجة إلى `tls_insecure` أو ترويسات خاصة.

## أمر الإثبات

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id nca --live
```
