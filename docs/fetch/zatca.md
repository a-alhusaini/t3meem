# هيئة الزكاة والضريبة والجمارك (zatca) — الجلب عبر واجهات PortalHandler JSON الرسمية

## الطريقة الأفضل
موقع `zatca.gov.sa` مبني على SharePoint Publishing، وصفحات القوائم (الأنظمة واللوائح، الإعلانات، الأخبار) لا تحتوي العناصر في HTML الثابت؛ بل يجلبها سكربت الموقع من واجهة JSON رسمية عبر `PortalHandler.ashx`. لذلك أفضل طريقة للحصد هي استدعاء الواجهات التالية مباشرة:

1. **الأنظمة واللوائح والقرارات والتعاميم** (45 عنصرًا):
   ```
   https://zatca.gov.sa/ar/_LAYOUTS/15/GAZTInternet/PortalHandler.ashx?op=LoadItems&listUrl=/ar/RulesRegulations/Taxes/Pages&viewName=Home
   ```
   الحقول: `Title`, `Category`, `LinkFilename`, `Comments`, `ArticleStartDate`, `Visibility`, `DocIcon`.

2. **الإعلانات الرسمية Elan** (298 عنصرًا):
   ```
   https://zatca.gov.sa/ar/_LAYOUTS/15/GAZTInternet/PortalHandler.ashx?op=LoadItems&listUrl=/ar/MediaCenter/Elan/Pages&viewName=default
   ```
   الحقول: `Title`, `ArticleStartDate`, `FileLeafRef`, `DocIcon`.

3. **الأخبار الرسمية News** (784 عنصرًا):
   ```
   https://zatca.gov.sa/ar/_LAYOUTS/15/GAZTInternet/PortalHandler.ashx?op=LoadItems&listUrl=/ar/MediaCenter/News/Pages&viewName=Home
   ```

4. **تعاميم بوابة التبادل التلقائي للمعلومات AEOI** (11 ملف PDF):
   ```
   https://zatca.gov.sa/ar/_LAYOUTS/15/GAZTInternet/PortalHandler.ashx?op=LoadItems&listUrl=/ar/RulesRegulations/InformationExchange/CircularsDocuments&viewName=Home
   ```
   الحقول: `Title`, `FileCategory`, `FileLeafRef`, `ID`. روابط الملفات تحت `/ar/RulesRegulations/InformationExchange/CircularsDocuments/<FileLeafRef>`.

تُضاف الترويسات `Accept: application/json` و`User-Agent: Mozilla/5.0` للاحتياط (الواجهات عملت حتى بدون User-Agent).

## الأدلة والروابط المكتشفة
- واجهة الأنظمة واللوائح أعادت 45 عنصرًا منها:
  - `/ar/RulesRegulations/Taxes/Pages/WithholdingTax.aspx` — «القرارات والتعاميم الخاصة بضريبة الاستقطاع» (تحتوي PDF للقرارات والتعاميم).
  - `/ar/RulesRegulations/Taxes/Pages/old-zakat.aspx` — «القرارات الصادرة بشأن الزكاة».
  - `/ar/RulesRegulations/Taxes/Pages/VATLaw.aspx` و`VATImplementingRegulations.aspx` وغيرها من الأنظمة واللوائح.
- واجهة Elan أعادت 298 إعلانًا، منها `Announcment-Almugharazat-17Dec2026.aspx` و`Government-Announcement-18-Nov-2026.aspx`.
- واجهة News أعادت 784 خبرًا، منها `Submit-VAT-Return-for-Nov-2026.aspx`.
- واجهة CircularsDocuments أعادت 11 تعميمًا PDF منها:
  - `/ar/RulesRegulations/InformationExchange/CircularsDocuments/CRS_UndocumentedAccounts.pdf` — الحسابات غير الموثقة.
  - `/ar/RulesRegulations/InformationExchange/CircularsDocuments/CRS_Nationality_Tax_Residency.pdf` — الجنسية مقابل الإقامة الضريبية.
- توجد خلاصة RSS رسمية للأخبار:
  `https://zatca.gov.sa/_layouts/15/feed.aspx?xsl=1&web=%2Far%2FMediaCenter%2FNews&page=62ed3202-ed7e-4482-ba21-788dc4ad641d&wp=66081dc4-0781-4d7e-9e08-f1dbf6af4616&pageurl=%2Far%2FMediaCenter%2FNews%2FPages%2Fdefault%2Easpx`
  لكنها بطيئة وقد تنقطع قبل الاكتمال (SSL unexpected eof بعد ~30 ثانية)، لذلك لا تُستخدم كمصدر أساسي.
- `/sitemap.xml` يعيد `sitemapindex` يشير إلى `sitemap0.xml` و`sitemap_mobile0.xml`، وكلاهما `urlset` فارغ (0 رابط)، فلا يفيد للحصد.
- `robots.txt` يمنع `/_layouts/` و`/_vti_bin/` لكنه لا يمنع `/_LAYOUTS/15/GAZTInternet/PortalHandler.ashx`، والموقع لا يحجب الطلبات (HTTP 200 دون WAF).

## القيود
- لا توجد صفحة تعاميم واحدة قابلة للحصر الآلي؛ التعاميم موزعة بين صفحات الأنظمة واللوائح (بعضها صفحات HTML تضم PDF) وقسم تعاميم AEOI (11 ملفًا) والإعلانات والأخبار.
- HTML لصفحات القوائم يعرض هياكل تحميل (skeleton) فقط، لذا يجب استخدام واجهات JSON بدلًا من استخراج الروابط من HTML.
- بعض صفحات الأنظمة تحتوي ملفات PDF داخل الصفحة نفسها (مثل صفحة تعاميم ضريبة الاستقطاع) ويلزم متابعتها لاحقًا لجمع المرفقات.
- اتصال TLS العادي بـ`zatca.gov.sa` نجح (HTTP 200) دون الحاجة إلى `-k`، وأداة `common.fetch_page` تتضمن fallback غير متحقق منه تلقائيًا عند فشل التحقق.
- خلاصة RSS غير مستقرة والـ sitemap فارغ؛ لذا واجهات JSON هي المصدر الرسمي الأفضل.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id zatca --live
```
