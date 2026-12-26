# ديوان المظالم (bog) — جلب القرارات والتعاميم واللوائح من الموقع الرسمي

## الطريقة الأفضل
الموقع الرسمي <https://www.bog.gov.sa/> مبني على SharePoint ولا يحتوي صفحة أو قسمًا مستقلًا باسم «تعاميم المحاكم الإدارية». لذلك أفضل طريقة مباشرة هي الجمع بين واجهة SharePoint REST الرسمية لمكتبة صفحات «أخبار الديوان» (حيث تُنشر القرارات والإعلانات والتنظيمات) وصفحات HTML الرسمية للوائح والقواعد والأنظمة:

1. **واجهة REST لأخبار الديوان (الطريقة الأساسية — JSON):**
   ```
   https://www.bog.gov.sa/MediaCenter/news/_api/web/lists/getbytitle('%D8%A7%D9%84%D8%B5%D9%81%D8%AD%D8%A7%D8%AA')/items?$select=Title,ArticleStartDate,File/ServerRelativeUrl,File/ListItemAllFields/Title&$expand=File,File/ListItemAllFields&$orderby=ArticleStartDate%20desc&$top=100
   ```
   مع الترويسة `Accept: application/json;odata=verbose` (و`User-Agent: Mozilla/5.0` اختياريًا). تعيد `d.results` بحقول:
   - `Title`: عنوان الخبر/القرار.
   - `ArticleStartDate`: تاريخ النشر بصيغة ISO (مثل `2026-10-26T21:00:00Z`).
   - `File.ServerRelativeUrl` و`File.ListItemAllFields.Title`: مسار الصفحة وعنوانها.
   - أضف `PublishingPageContent` إلى `$select` عند الحاجة لمحتوى الخبر كاملًا.
   استخدم `$top=100` مع `$skip=0,100,200...` لاسترجاع الأرشيف كاملًا (المكتبة تضم 1,709 عناصر). تعمل الواجهة دون مصادقة أو كوكيز.

2. **صفحة أخبار الديوان (HTML بديل):**
   <https://www.bog.gov.sa/MediaCenter/news/Pages/default.aspx> — HTML ثابت، 15 بطاقة تقريبًا في الصفحة، والترقيم من الخادم عبر `?PageIndex=N`.

3. **اللوائح والأنظمة والقواعد الرسمية (HTML + PDF):**
   - اللوائح: <https://www.bog.gov.sa/knowledge-center/JudicialSystems/Regulations/Pages/default.aspx> — 4 روابط محتوى لوائح (`RegulationsContent.aspx`) و4 ملفات PDF، منها الملف المجمّع **«نظام المرافعات أمام ديوان المظالم ولائحته التنفيذية والقرارات والتعاميم المرتبطة بهما.pdf»**، ونصوص مواد اللوائح تتضمن إشارات «( تعميم )».
   - القواعد واللوائح الصادرة عن مجلس القضاء الإداري: <https://www.bog.gov.sa/AdministrativeJusticeCouncil/RulesAndRegulations/Pages/default.aspx> — 9 صفحات قواعد/لوائح/آليات.
   - الأنظمة القضائية: <https://www.bog.gov.sa/knowledge-center/JudicialSystems/Pages/JudicalSystems.aspx> — 10 أنظمة/آليات مع روابط محتوى كل نظام.
   - القرارات التنظيمية: <https://www.bog.gov.sa/knowledge-center/JudicialSystems/ArrangementRules/Pages/default.aspx> (مثال: `DecisionNo111_1438.aspx`).
   - إعلانات المنقولات (تعاميم صريحة): <https://www.bog.gov.sa/MediaCenter/Ads/MoveableItems/Pages/default.aspx> — 5 تعاميم بعناوين «تعميم لجميع الوزارات...».

## الأدلة والروابط المكتشفة
- الموقع SharePoint: `https://www.bog.gov.sa/` يعيد 302 إلى `/Pages/default.aspx` مع ترويسات `X-SharePointHealthScore` و`SPRequestGuid`.
- واجهة REST المذكورة أعادت HTTP 200 بحجم ~164KB لـ100 عنصر و`d.results` بحقول `Title` و`ArticleStartDate` و`File.ServerRelativeUrl`. طلب `$top=1709` أعاد 1593 نتيجة فقط لذا يلزم `$skip` للترقيم. أحدث العناصر في `$top=100` بتاريخ 2026-12-23، ومنها قرارات/أخبار مثل:
  - <https://www.bog.gov.sa/MediaCenter/news/Pages/Court-rulings.aspx> — «مجلس القضاء الإداري يعقد جلسته برئاسة د. الأحيدب ويُقرّ عددًا من القرارات القضائية والتنظيمية» (2026-10-26).
  - <https://www.bog.gov.sa/MediaCenter/news/Pages/The-judges.aspx> — «مجلس القضاء الإداري يُشيد بمنجزات المحكمة الإدارية العليا ويقر عدداً من القرارات» (2026-08-03).
  - <https://www.bog.gov.sa/MediaCenter/news/Pages/Judicial-inspection-list.aspx> — «مجلس القضاء الإداري يُقر لائحة التفتيش القضائي للمظالم» (2025-08-18).
  - <https://www.bog.gov.sa/MediaCenter/news/Pages/Digital-judge-rules.aspx> — «مجلس القضاء الإداري يوافق على قواعد التقاضي الرقمي» (2025-12-01).
  - <https://www.bog.gov.sa/MediaCenter/news/Pages/news-1058.aspx> — «رئيس ديوان المظالم يصدر قرارًا باعتماد ضوابط العمل القضائي عن بُعد» (2022-07-01).
  - <https://www.bog.gov.sa/MediaCenter/news/Pages/news-596.aspx> — «ضوابط التبليغ القضائي بالوسائل الإلكترونية أمام محاكم ديوان المظالم» (2018-07-03).
- صفحة أخبار الديوان HTML أعادت 200 بحجم ~224KB، والترقيم `PageIndex=2` و`5` و`10` يعمل من الخادم.
- صفحة اللوائح أعادت 200 (~216KB) وملف PDF المجمّع <https://www.bog.gov.sa/knowledge-center/JudicialSystems/Regulations/PDFs/نظام المرافعات أمام ديوان المظالم ولائحته التنفيذية والقرارات والتعاميم المرتبطة بهما.pdf> أعاد HTTP 200 بحجم 14,747,614 بايت ونوع `application/pdf`. صفحة `RegulationsContent.aspx?RegulationTitle=...` أعادت 200 (~340KB) وتحتوي نصًا يتضمن «( تعميم )».
- صفحة قواعد مجلس القضاء الإداري أعادت 200 (~213KB) ومنها:
  - <https://www.bog.gov.sa/AdministrativeJusticeCouncil/RulesAndRegulations/Pages/RulesAndRegulations-10.aspx> — آلية النظر في التظلمات من قرارات نزع ملكية العقارات للمنفعة العامة.
  - <https://www.bog.gov.sa/AdministrativeJusticeCouncil/RulesAndRegulations/Pages/RulesAndRegulations-14.aspx> — ضوابط الاستعانة بمقدمي خدمات التنفيذ أمام ديوان المظالم.
- صفحة إعلانات المنقولات أعادت 200 (~216KB) وتضم 5 تعاميم، منها <https://www.bog.gov.sa/MediaCenter/Ads/MoveableItems/Pages/circular-ministries-utilization-surplus-furniture.aspx> (2026-06-21).
- تصنيفات الإعلانات الفرعية منفصلة ولها واجهات REST خاصة بمكتبة صفحاتها: `CouncilAds` (7 صفحات)، `EmployeeAffairsAds` (36)، `TenderAds` (370)، `MoveableItems` (9 منها 5 تعاميم)، `BuildingRent` (2)، `OtherAds` (2). صفحة الإعلانات الرئيسية `/MediaCenter/Ads/Pages/Default.aspx` تعرض التصنيفات والتنقل فقط.
- خريطة الموقع: `robots.txt` يعلن `https://www.bog.gov.sa/sitemap.xml` وهو فهرس لـ`sitemap0.xml` (500 رابط فقط) و`sitemap_mobile0.xml`؛ لا يسرد أرشيف التعاميم كاملًا.
- لا توجد خلاصة RSS/Atom: `/MediaCenter/news/_layouts/15/RssFeed.aspx?List=...` يعيد صفحة WAF «Request Rejected» بحجم 247 بايت مع HTTP 200، و`/_layouts/15/feed.aspx?xsl=1...` يعيد HTTP 400 فارغًا، وواجهة البحث `/_api/search/query` محجوبة WAF.

## القيود
- لا يوجد قسم رسمي مستقل للتعاميم؛ يجب دمج الأخبار/القرارات مع اللوائح والأنظمة وقواعد المجلس وتصفية العناوين بالكلمات المفتاحية (تعميم/قرار/آلية/ضوابط/تنظيم/لائحة).
- معظم أخبار الديوان أخبار إدارية وليست تعاميم؛ وبعض القرارات تُنشر كخبر دون ملف PDF منفصل.
- واجهة REST تعيد النصوص العربية بصيغة `\uXXXX` مع `odata=verbose`، ويجب استخدام `$expand=File,File/ListItemAllFields` و`File/ServerRelativeUrl` لاستخراج الروابط والعناوين. طلب كل العناصر دفعة واحدة (`$top=1709`) أعاد 1593 نتيجة فقط، لذا استخدم `$skip` بدفعات 100 أو 500.
- معظم إعلانات التصنيفات الفرعية منافسات/توظيف/تأجير وليست تعاميمًا؛ التعاميم الصريحة تتركز في `MoveableItems` (5 فقط).
- الملف المجمّع للتعاميم المرتبطة بنظام المرافعات كبير (14.7MB).
- لا RSS/Atom، وsearch API محجوب بـWAF، وsitemap ناقص (500 رابط)؛ لا يغنيان عن REST وصفحات الأقسام.
- TLS صالح دون `-k`، ولا توجد ترويسات إلزامية؛ `User-Agent` متصفح اختياري و`Accept: application/json;odata=verbose` مطلوب لواجهة REST.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id bog --live
```
