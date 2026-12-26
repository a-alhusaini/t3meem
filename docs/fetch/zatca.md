# هيئة الزكاة والضريبة والجمارك (zatca) — صفحات الأنظمة والتعاميم الرسمية + واجهات PortalHandler JSON

## الطريقة الأفضل
التعاميم والأنظمة الرسمية منشورة كملفات PDF داخل صفحات HTML ثابتة تحت `/ar/RulesRegulations/Taxes/Pages/`، بينما صفحات القوائم الرئيسية (الأنظمة واللوائح، الإعلانات، الأخبار) تعرض عناصرها عبر JavaScript من واجهة JSON رسمية في `PortalHandler.ashx`.

لذلك أفضل طريقة للحصد تجمع بين:

1. **صفحات HTML الرسمية التي تحتوي روابط PDF مباشرة:**
   - `https://zatca.gov.sa/ar/RulesRegulations/Taxes/Pages/WithholdingTax.aspx` — «القرارات والتعاميم الخاصة بضريبة الاستقطاع»، وتحتوي رابط PDF بعنوان «القرارات والتعاميم»:
     `https://zatca.gov.sa/ar/RulesRegulations/Taxes/Documents/%d8%a7%d9%84%d9%82%d8%b1%d8%a7%d8%b1%d8%a7%d8%aa%20%d9%88%d8%a7%d9%84%d8%aa%d8%b9%d8%a7%d9%85%d9%8a%d9%85%20%d8%a7%d9%84%d8%ae%d8%a7%d8%b5%d8%a9%20%d8%a8%d8%b6%d8%b1%d9%8a%d8%a8%d8%a9%20%d8%a7%d9%84%d8%a7%d8%b3%d8%aa%d9%82%d8%b7%d8%a7%d8%b9.pdf`
   - `https://zatca.gov.sa/ar/RulesRegulations/Taxes/Pages/excise-tax.aspx` — تحتوي `https://zatca.gov.sa/ar/RulesRegulations/Taxes/Documents/ExsiseRules.pdf` («القرارت والتعاميم الخاصة بالضريبة الانتقائية») وقرارًا آخر.
   - `https://zatca.gov.sa/ar/RulesRegulations/Taxes/Pages/ZakatRegulations.aspx` — 4 ملفات PDF منها `ZakatRegulation_1445.pdf`.

2. **واجهات JSON الرسمية عبر `PortalHandler.ashx?op=LoadItems` لفهرسة كل الصفحات والإعلانات والأخبار:**
   - الأنظمة واللوائح والتعاميم (45 عنصرًا):
     `https://zatca.gov.sa/ar/_LAYOUTS/15/GAZTInternet/PortalHandler.ashx?op=LoadItems&listUrl=/ar/RulesRegulations/Taxes/Pages&viewName=Home`
   - الإعلانات Elan (298 عنصرًا):
     `https://zatca.gov.sa/ar/_LAYOUTS/15/GAZTInternet/PortalHandler.ashx?op=LoadItems&listUrl=/ar/MediaCenter/Elan/Pages&viewName=default`
   - الأخبار News (784 عنصرًا):
     `https://zatca.gov.sa/ar/_LAYOUTS/15/GAZTInternet/PortalHandler.ashx?op=LoadItems&listUrl=/ar/MediaCenter/News/Pages&viewName=Home`
   - تعاميم AEOI (11 ملف PDF):
     `https://zatca.gov.sa/ar/_LAYOUTS/15/GAZTInternet/PortalHandler.ashx?op=LoadItems&listUrl=/ar/RulesRegulations/InformationExchange/CircularsDocuments&viewName=Home`

   حقول JSON: `Title`, `Category`, `LinkFilename` (أو `FileLeafRef`), `ArticleStartDate`, `Comments`, `Visibility`. روابط AEOI تحت `/ar/RulesRegulations/InformationExchange/CircularsDocuments/<FileLeafRef>`.

تُضاف الترويسات `Accept: application/json` و`User-Agent: Mozilla/5.0` (الواجهات عملت حتى بدون User-Agent).

## الأدلة والروابط المكتشفة
- صفحة `WithholdingTax.aspx` أعادت HTTP 200 (~245KB) و29 رابطًا منها رابط PDF بعنوان «القرارات والتعاميم» تحت `/ar/RulesRegulations/Taxes/Documents/`.
- صفحة `excise-tax.aspx` أعادت 2 PDFs منها `ExsiseRules.pdf`، وصفحة `ZakatRegulations.aspx` أعادت 4 PDFs.
- واجهة الأنظمة واللوائح أعادت 45 عنصرًا منها `/ar/RulesRegulations/Taxes/Pages/old-zakat.aspx` («القرارات الصادرة بشأن الزكاة») و`VATLaw.aspx` و`VATImplementingRegulations.aspx`.
- واجهة Elan أعادت 298 إعلانًا، منها `Announcment-Almugharazat-17Dec2026.aspx` و`Government-Announcement-18-Nov-2026.aspx`.
- واجهة News أعادت 784 خبرًا، منها `Submit-VAT-Return-for-Nov-2026.aspx`.
- واجهة CircularsDocuments أعادت 11 تعميم PDF منها:
  - `https://zatca.gov.sa/ar/RulesRegulations/InformationExchange/CircularsDocuments/CRS_UndocumentedAccounts.pdf`
  - `https://zatca.gov.sa/ar/RulesRegulations/InformationExchange/CircularsDocuments/CRS_Nationality_Tax_Residency.pdf`
- توجد خلاصة RSS رسمية للأخبار:
  `https://zatca.gov.sa/_layouts/15/feed.aspx?xsl=1&web=%2Far%2FMediaCenter%2FNews&page=62ed3202-ed7e-4482-ba21-788dc4ad641d&wp=66081dc4-0781-4d7e-9e08-f1dbf6af4616&pageurl=%2Far%2FMediaCenter%2FNews%2FPages%2Fdefault%2Easpx`
  لكنها بطيئة وقد تنقطع قبل الاكتمال، لذا لا تُستخدم كمصدر أساسي.
- `/sitemap.xml` يشير إلى `sitemap0.xml` و`sitemap_mobile0.xml` وكلاهما `urlset` فارغ (0 رابط).
- الموقع لا يحجب الطلبات (HTTP 200 دون WAF)، وTLS العادي يعمل.

## القيود
- لا توجد صفحة تعاميم واحدة قابلة للحصر الآلي؛ التعاميم موزعة بين صفحات الأنظمة واللوائح (كل صفحة HTML ثابتة تضم PDF) وقسم تعاميم AEOI (11 ملفًا فقط) والإعلانات والأخبار.
- صفحات القوائم مثل `Taxes/Pages/default.aspx` و`Elan/Pages/default.aspx` تعرض هيكل تحميل فقط، لذا واجهات JSON ضرورية لفهرسة العناصر.
- بعض صفحات الأنظمة تحتوي أكثر من PDF أو نصوص روابط عامة مثل «هنا»، ويلزم استخدام العنوان من سياق الصفحة.
- خلاصة RSS غير مستقرة والـ sitemap فارغ.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id zatca --live
```
