# هيئة تطوير بوابة الدرعية (`dgda`) — الجلب عبر واجهة المركز الإعلامي JSON

## المنهج المختار

**الاستراتيجية:** `json-api`

موقع `https://www.dgda.gov.sa/` مبني على Next.js، ولا يوجد فيه قسم مستقل باسم «التعاميم» أو «اللوائح»، ولا خلاصة RSS/Atom. المحتوى الرسمي من الإعلانات والأخبار منشور في **المركز الإعلامي**: `https://www.dgda.gov.sa/ar/media-room`.

أفضل طريقة آلية هي استدعاء واجهة JSON الرسمية العامة التي يستخدمها زر «تحميل المزيد» في الصفحة:

```text
GET https://www.dgda.gov.sa/api/news-articles?locale=ar&limit=50
```

- بلا مصادقة، وتعيد `application/json`.
- البنية: `{"articles": [...], "paginationInfo": {"endCursor": "...", "hasNext": true}, "total": 159}`.
- الصفحة التالية: أضف `&cursor={endCursor}`. الحد الأقصى الفعلي لـ `limit` هو 50، لذا تُجلب القائمة العربية كاملة (159 عنصرًا) في 4 طلبات.
- لكل مقال: `id`، `path`، `cardHeading`، `date`، `metadata.title/description`، `cardImage`، `articleCategoryLabels`.
- رابط المقال الرسمي يُبنى من `path`:
  `https://www.dgda.gov.sa/ar/media-room/{path}`.
- تفاصيل المقال الكاملة (النص، روابط الخرائط/PDF، الأخبار ذات الصلة) موجودة في صفحة المقال داخل `__NEXT_DATA__.newsArticleData` (`heading`, `date`, `articleContent`, `relatedNews`).

الترويسات المستخدمة: `Accept: application/json` و`Accept-Language: ar,en;q=0.9` و`Referer: https://www.dgda.gov.sa/ar/media-room` مع User-Agent متصفح كامل. TLS يتحقق عاديًا دون `tls_insecure`.

### بدائل رسمية

1. **صفحة المركز الإعلامي HTML:** `https://www.dgda.gov.sa/ar/media-room` (HTTP 200، ~268KB). تعرض أول 7 مقالات في SSR داخل `__NEXT_DATA__.newsArticlesData` (نفس بنية الواجهة: `articles`, `paginationInfo`, `total`) وزر «تحميل المزيد» يستدعي `/api/news-articles`.
2. **الصفحة الرئيسية:** `https://www.dgda.gov.sa/ar` (تحويل 308 إلى `/ar` ثم 200). تحتوي `__NEXT_DATA__` قسم `DccAnnouncementsNewsTicker.announcementsList` لإعلانات حالية قصيرة (نقل مركز الخدمات الحكومية، إغلاق طرق، تأجيل إخلاء العقارات) مع روابط «اقرأ المزيد» للمقالات.

## الأدلة والروابط المكتشفة

اكتُشفت الواجهة من ملف JavaScript الرسمي `/_next/static/chunks/5519.86c8d3f02e2ab9ff.js` الذي ينفّذ `fetch('/api/news-articles?...')` بمعاملات `locale`, `limit`, `cursor`.

### روابط/مقالات رسمية مكتشفة

- أمر ملكي بتعديل مسمى الهيئة (2026-11-29): <https://www.dgda.gov.sa/ar/media-room/ro-renames-dgda-to-dda-2026>
- إعلان هام بتأجيل موعد إخلاء العقارات (2024-04-03): <https://www.dgda.gov.sa/ar/media-room/an-important-announcement-regarding-the-postponement-of-the-expropriation>
- البدء في إجراءات صرف التعويضات لملاك العقارات — الخزامى/النخيل/عرقة (2024-01-13): <https://www.dgda.gov.sa/ar/media-room/compensation-begins-for-landowners-of-certain-areas-within-the-districts-of-alkhuzama-alnakheel-irqa>
- إعلان هام ببدء إجراءات نزع الملكية — الخزامى/النخيل/عرقة (2021-06-25): <https://www.dgda.gov.sa/ar/media-room/announcement-on-the-start-of-expropriation-of-areas-within-the-districts-of-khozama-nakheel-irqah>
- إعلان هام ببدء إجراءات نزع الملكية — حي الفيصلية (2020-04-07): <https://www.dgda.gov.sa/ar/media-room/announcement-on-the-start-of-expropriation-within-alfaisaliyah-districts-in-diriyah-area>
- افتتاح طرق بديلة لطريق الأمير عبدالعزيز بن ثنيان (2025-03-12): <https://www.dgda.gov.sa/ar/media-room/road-closure>
- إعلان إغلاق الطرق المؤدية لدوار العلم (2021-12-23): <https://www.dgda.gov.sa/ar/media-room/public-notice-road-closures-near-diriyah-flagpole-roundabout>
- الإعلانات (2022-11-30): <https://www.dgda.gov.sa/ar/media-room/important-announcement>

### مسارات جُرّبت ولا تصلح

- `sitemap.xml` (HTTP 200، ~19KB) يحوي 60 رابطًا فقط للصفحات الثابتة ولا يضم مقالات المركز الإعلامي؛ `robots.txt` يعلن `Sitemap: undefined/sitemap.xml`.
- `/rss.xml` و`/feed` و`/ar/rss.xml` و`/atom.xml` تعيد HTTP 404 (لا توجد خلاصة).
- `/ar/announcements` و`/ar/circulars` و`/ar/regulations` و`/ar/news` تعيد 404.
- `/api/graphql` موجود لكن introspection معطّل في الإنتاج (HTTP 403) وغير مطلوب.
- `/api/announcements` يعيد 404 مع HTML عام (غير موجود).

## الحدود والقيود

- لا يوجد قسم مستقل للتعاميم/اللوائح ولا حقول موحّدة لها؛ المركز الإعلامي يخلط الأخبار العامة بالإعلانات الرسمية. يلزم تصفية العنوان/النص بكلمات مثل: إعلان، نزع الملكية، تعويض، إخلاء، إغلاق، طرق، أمر ملكي، تعميم، لائحة، قرار، واستبعاد الأخبار الترويجية والمبادرات.
- حقل `path` في الواجهة نسبي فقط، ويجب تركيب الرابط `https://www.dgda.gov.sa/ar/media-room/{path}`؛ ولا يحتوي JSON على نص المقال الكامل، بل في صفحة المقال (`newsArticleData.articleContent`).
- حد `limit` الأقصى 50، و`total=159` يتطلب 4 طلبات `cursor`. ترتيب النتائج من الأحدث إلى الأقدم.
- Cloudflare قد يرد 403 «Just a moment» عند الطلبات السريعة/المتكررة أو عند استخدام User-Agent مختصر جدًا؛ استخدم User-Agent متصفح كامل مع `Referer` وفاصل زمني قصير.
- لا توجد خلاصة RSS/Atom ولا sitemap للمقالات. TLS سليم ولا حاجة إلى `tls_insecure` أو مصادقة.

## أمر الإثبات

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id dgda --live
```
