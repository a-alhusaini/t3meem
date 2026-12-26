# جريدة أم القرى (uqn) — جلب عبر خلاصة RSS الرسمية

## الطريقة
الموقع الرسمي `https://www.uqn.gov.sa/` (يحوّل `portal.uqn.gov.sa` إليه) يوفّر خلاصة RSS رسمية لقسم القرارات والأنظمة:

- `https://www.uqn.gov.sa/rssFeed/21` — آخر 50 قرارًا/تعميمًا/لائحة/أمرًا ملكيًا مع العنوان والرابط وتاريخ النشر (`pubDate`).
- `https://www.uqn.gov.sa/rssFeed/pdf` — آخر 20 عددًا من أعداد الجريدة الرسمية بروابط `/digital?date=YYYY-MM-DD` (منها أعداد الجمعة).
- `https://www.uqn.gov.sa/decisions` — صفحة HTML الرسمية لقسم القرارات والأنظمة كبديل.

## الأدلة وما اكتُشف
- خلاصة `rssFeed/21` أعادت 50 عنصرًا، أمثلة:
  - «تعديلات وثيقة دليل تقديم الخدمة الكهربائية» — `https://www.uqn.gov.sa/decisions-and-regulations/rules-and-regulations/4002698`
  - «آلية معالجة أوضاع التراخيص السياحية السارية...» — `https://www.uqn.gov.sa/decisions-and-regulations/rules-and-regulations/4002687`
  - «اعتماد تعديلات وثيقة دليل تقديم الخدمة الكهربائية» — `https://www.uqn.gov.sa/decisions-and-regulations/authorities/4002696`
- خلاصة `rssFeed/pdf` أعادت أعدادًا مثل «العدد 5203» (`https://www.uqn.gov.sa/digital?date=2026-12-25`).
- خلاصات أخرى: `rssFeed/19` (إعلانات)، `rssFeed/20` (أخبار)، `rssFeed/23` (إنفوجرافيك).
- `robots.txt` يشير إلى `https://www.uqn.gov.sa/sitemap_0.xml` (فهرس sitemaps شهرية).
- تصنيفات القسم تشمل `/decisions/royal-orders` و`/decisions/rules-and-regulations` و`/decisions/council-of-ministers-decisions` و`/decisions/ministerial-decisions` وغيرها.

## القيود
- الخلاصة تعرض آخر 50 عنصرًا فقط؛ الحصد التاريخي يحتاج sitemap أو تصفح صفحات القسم.
- يلزم ترويسة `User-Agent` عادية.
- `robots.txt` يستثني مؤقتًا `/pdf-download/` من الفهرسة (ديسمبر 2026)، لذا تُستخدم روابط `/digital?date=...`.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id uqn --live
```
