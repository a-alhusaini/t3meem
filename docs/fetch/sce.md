# الهيئة السعودية للمهندسين (sce) — جلب الأخبار والإعلانات عبر SharePoint REST + صفحة الأنظمة

## الطريقة الأفضل
الموقع الرسمي يعمل الآن على **`https://www.sce.gov.sa`** (رابط `www.saudieng.sa/Arabic/` يعيد 302 إلى `https://www.sce.gov.sa/Arabic/Pages/default.aspx`)، وهو SharePoint 2016. لا يوجد قسم منفصل اسمه «تعاميم»؛ التعاميم والإعلانات والضوابط تُنشر كصفحات أخبار في مكتبة **«الصفحات»** على المسار `/Arabic/MediaCenter/News/Pages/*.aspx`، والأنظمة والأدلة الرسمية (23 ملف PDF) في صفحة **`/Arabic/RegulationsAndProcedures/Pages/default.aspx`**.

أفضل طريقة عملية هي الجمع بين:

1. **SharePoint REST JSON (القائمة الكاملة):**
   ```
   https://www.sce.gov.sa/Arabic/MediaCenter/News/_api/web/lists/getbytitle('%D8%A7%D9%84%D8%B5%D9%81%D8%AD%D8%A7%D8%AA')/items?$select=Id,Title,ArticleStartDate,Modified,File/ServerRelativeUrl,File/Name&$expand=File&$orderby=ArticleStartDate%20desc&$top=50
   ```
   مع الترويسة `Accept: application/json;odata=nometadata` (بدونها تُعيد SharePoint خلاصة Atom XML) و`User-Agent` وصفي مثل `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)` — **ممنوع انتحال متصفح**. تعيد أحدث 50 صفحة/خبرًا بحقول `Id`, `Title`, `ArticleStartDate`, `Modified`, و`File.ServerRelativeUrl` (رابط الصفحة). القائمة تضم **1076 صفحة**؛ للأرشيف الكامل اتبع `odata.nextLink` (مثل `$top=100`).
2. **واجهة REST مفلترة على العناوين** عبر `$filter=substringof('تعميم',Title) or substringof('ضوابط',Title) or substringof('لائحة',Title) or substringof('إعلان',Title) or substringof('نظام',Title)` تعيد **48 عنصرًا** من كامل الأرشيف (أحدثها `2026-11-14T21:00:00Z` «هيئة المهندسين تطور ضوابط ممارسة أعمال الخبرة الهندسية…»).
3. **صفحة أخبار HTML المصيَّرة على الخادم** `https://www.sce.gov.sa/Arabic/MediaCenter/News/Pages/default.aspx` كاحتياط مباشر: تعرض أحدث 21 بطاقة بعناوين عربية وروابط `/Arabic/MediaCenter/News/Pages/<slug>.aspx` وتواريخ `calendar_today DD شهر YYYY` دون JavaScript.
4. **صفحة الأنظمة** `https://www.sce.gov.sa/Arabic/RegulationsAndProcedures/Pages/default.aspx` (HTTP 200 بحجم ~196KB) فيها 23 بطاقة PDF مع العناوين وروابط `https://www.sce.gov.sa/Admin/NPDepartmentsDocs/<file>.pdf` **بداخل `onClick="window.open(...)"` وليست في `href`**؛ استخرجها بـ regex لـ `window.open` ثم فك ترميز المسارات العربية. مثال PDF أعاد HTTP 200 بصيغة `application/pdf` بحجم 3,582,579 بايت.

لا توجد خلاصة RSS/Atom للمحتوى (`/_layouts/15/RssFeed.aspx` يعيد 302)، و`sitemap.xml` يسرد 90 عنوان صفحة تنقّل فقط ولا يشمل الأخبار أو ملفات PDF. قائمة مستندات الموقع `/Arabic` («المستندات»، 255 ملفًا) عامة ومتنوعة وليست قسم تعاميم. TLS متحقَّق وسليم دون `-k`، ولا يحتاج REST مصادقة ولا يُحجب (خلافًا لواجهات SharePoint المحجوبة في بعض الجهات).

## الأدلة والروابط المكتشفة
- أمثلة على صفحات تعاميم/إعلانات من الأخبار:
  - <https://www.sce.gov.sa/Arabic/MediaCenter/News/Pages/updated-engineering-expert-services-regulations.aspx> (2026-11-15، ضوابط الخبرة الهندسية)
  - <https://www.sce.gov.sa/Arabic/MediaCenter/News/Pages/OfficesCompanies.aspx> (2020-03-16، «تعميم هام للمكاتب والشركات الهندسية»)
  - <https://www.sce.gov.sa/Arabic/MediaCenter/News/Pages/OfficesEngineeringCompanies.aspx> (2020-03-18، تعميم هام)
  - <https://www.sce.gov.sa/Arabic/MediaCenter/News/Pages/CompanyOfficesRegulation.aspx> (2019-09-04، لائحة عمل لجنة المكاتب والشركات)
  - <https://www.sce.gov.sa/Arabic/MediaCenter/News/Pages/Regulations-and-Conditions-Governing-Candidate-Introductions-in-Board-of-Directors-Elections.aspx> (2025-12-14، ضوابط الترشح)
- أمثلة على ملفات PDF من صفحة الأنظمة:
  - <https://www.sce.gov.sa/Admin/NPDepartmentsDocs/RegulationsAndProcedures-ar.pdf>
  - <https://www.sce.gov.sa/Admin/NPDepartmentsDocs/sce-compliance-requirements-guideline-engineering-sector-ar.pdf>
  - <https://www.sce.gov.sa/Admin/NPDepartmentsDocs/معايير_مزاولة_المهن_الهندسية.pdf>
  - <https://www.sce.gov.sa/Admin/NPDepartmentsDocs/ضوابط الاستقدام.pdf>

## القيود
- استخدم `www.sce.gov.sa` مباشرة؛ نطاق `saudieng.sa` يعيد تحويل 302 فقط.
- واجهة REST تتطلب `Accept: application/json;odata=nometadata`، وتُعيد النصوص العربية كتسلسلات `\uXXXX` فيجب فك ترميز JSON؛ كما أن حقل رابط الصفحة هو `File.ServerRelativeUrl` عبر `$expand=File` وليس `href`، لذا استخدم HTML الأخبار لأخذ العنوان العربي مباشرة.
- صفحة الأنظمة لا تضع روابط PDF في `href` بل في `window.open` داخل `onClick`، وبطاقاتها بلا تواريخ نشر (التاريخ يُقرأ من PDF).
- صفحة الأخبار HTML تعرض 21 بطاقة فقط والباقي عبر REST مع `odata.nextLink`.
- `robots.txt` يشير إلى `sitemap.xml` (صفحات تنقّل فقط)، ويضع `Crawl-delay: 30` ويمنع `/_layouts/` و`/_vti_bin/` ويمنع GPTBot/ClaudeBot بالكامل؛ اجعل الطلبات قليلة ومخزّنة مؤقتًا.
- TLS لا يحتاج سقوطًا غير متحقق، ولا توجد ترويسات إلزامية غير `User-Agent` و`Accept` لواجهة JSON.

## الامتثال (link-only)
- `common.fetch_page` يفرض robots.txt وفق RFC 9309 (مطابقة UA + longest-match) و`Crawl-delay: 30` لـ www.sce.gov.sa وwww.saudieng.sa قبل كل طلب، بتأخير ≥30 ثانية لكل مضيف؛ لا طلبات متتابعة أقل من ذلك.
- الواجهة REST `/_api/web/lists/getbytitle('الصفحات')/items` غير موثّقة رسميًا: استخدمها بالحد الأدنى من الصفحات/الحقول (4 مصادر في البروفايل فقط، كاش 900s)، واعتمد على الصفحات العلنية (HTML الأخبار/الأنظمة) عند تعذّرها؛ لا تجتهد `odata.nextLink` على كامل الـ1076 عنصرًا إلا بعد إذن/مراجعة.
- **لا تُحمَّل ولا تُعاد استضافتها ملفات PDF/HTML/لقطات** إلى المستودع؛ الأرشيف link-only: بيانات وصفية + رابط المصدر الرسمي مع إسناد الهيئة، ولا يُنشر نص كامل. أي إعادة نشر أو إنشاء روابط علنية واسعة يتطلب إذنًا خطيًا مسبقًا من الهيئة وفق بندي «الروابط» و«حقوق الملكية» في سياسة الاستخدام وإخلاء المسؤولية (سياسة الاستخدام تحصر البوابة في الاستخدام الشخصي).
- HTTPS متحقق دائمًا (ssl_verify_result=0)؛ لا `curl -k`/`insecure_fallback` لهذا الموقع.
- لا خلاصات RSS/Atom لهذا الموقع في `_data/feeds.json`، ولا تُفحص `MembersSearch.aspx`/`SiteMap.aspx` كخلاصات (أُصلح regex الكشف في probe_authorities.py).
- البيانات المفتوحة (منصة البيانات المفتوحة) تُستخدم فقط مع ذكر المصدر وعدم التحريف، ولا تشمل الأخبار/التعاميم/PDF.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id sce --live
```
