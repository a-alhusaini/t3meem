# NHIC (المركز الوطني للتأمين الصحي) — طريقة الحصد

## الخلاصة
الموقع الرسمي `https://www.cnhi.gov.sa/ar/` مبني على SharePoint ويعيد HTML ثابتًا (SSR) لكل الصفحات المهمة، بلا حاجة إلى JavaScript أو ترويسات خاصة. لا يوجد فيه قسم «تعاميم» مستقل ولا خلاصة RSS/Atom ولا sitemap عامل، لذلك الطريقة الأفضل هي **html-section** من مصدرين رسميين:

1. **الأنظمة والتشريعات:** `https://www.cnhi.gov.sa/ar/Pages/Policies-And-Regulations.aspx` (قسم `section`) — يجمع اللوائح والآليات المعتمدة بقرارات مجلس الإدارة مع بطاقات عنوان وروابط PDF مباشرة.
2. **الأخبار/الإعلانات:** `https://www.cnhi.gov.sa/ar/mediacenter/news/Pages/default.aspx` (قسم `listing`) — يجمع كل إعلانات المركز وأخباره المؤرخة، وبعضها قرارات/لوائح منشورة كإعلان مع PDF.

## الأدلة التي جُمعت حيًا
- صفحة الأنظمة والتشريعات: HTTP 200، HTML ~178KB، بدون JavaScript. فيها بطاقتان (`shared-card--regulation` مع `h3.shared-card__title` ورابط `a.dga-sec-btn`):
  - «لائحة انضمام المؤسسات الصحية إلى شبكة مركز التأمين الصحي الوطني» — قرار مجلس الإدارة رقم (5/م/8/12/2025) بتاريخ 24/12/2025م — `https://www.cnhi.gov.sa/RegulationsLegislation/RegulationsLegislation-File1.pdf` (HTTP 200، `application/pdf`، 566427 بايت).
  - «آلية تنظيم علاقة شراء الرعاية الصحية من القطاع الخاص» — قرار (10-م-7-9-2025) بتاريخ 24-9-2025م — `https://www.cnhi.gov.sa/RegulationsLegislation/RegulationsLegislation-File2.pdf` (HTTP 200، 401783 بايت).
- صفحة الأخبار: HTTP 200، HTML ~186KB، تعرض 14 خبرًا/إعلانًا من 2025-06 إلى 2026-12-23 مع التاريخ الميلادي على البطاقة ورابط تفاصيل `/ar/mediacenter/news/Pages/NewsN.aspx`. مثال تنظيمي مهم: `News8.aspx` (2026-02-15) بعنوان «الموافقة على إقرار لائحة انضمام المؤسسات الصحية إلى شبكة مركز التأمين الصحي الوطني» ويحوي PDF إضافيًا `https://www.cnhi.gov.sa/Documents/ummalqura_pdf-20260319-1.pdf` (HTTP 200، 369431 بايت). و`News12.aspx` (2026-10-05) عن استطلاع آليتي حساب التكاليف وقياس الأداء. لا يوجد ترقيم صفحات (كل العناصر في صفحة واحدة).
- واجهة القائمة `/_layouts/15/External/CNHI.ashx` (Menu/SubMenu): **ممنوعة آليًا** لأنها تقع تحت `Disallow: /_layouts/` في robots.txt؛ لا تُستدعى ولا تُعتمد كطريقة اكتشاف. الاكتشاف يتم عبر روابط القائمة/الصفحات الرسمية المعلنة في الموقع (منها `Policies and Regulations` → `/Pages/Policies-And-Regulations.aspx`). كذلك لا يُستدعى `/_layouts/15/RssGenerator.aspx` أو أي SharePoint REST `_api`.
- خلاصات RSS/Atom: لا توجد روابط `<link rel="alternate">` ولا `RssGenerator` عامل (`/_layouts/15/RssGenerator.aspx` يعيد الصفحة الرئيسية HTML).
- SharePoint REST `/_api/web/lists` يعيد الصفحة الرئيسية HTML لا JSON، فلا يُستخدم.
- `robots.txt`: يمنع `/_layouts/` و`/_vti_bin/` و`/_catalogs/` مع `Crawl-Delay: 10`، ويشير إلى `sitemap.xml`. لكن `sitemap.xml` فهرس يشير إلى `sitemap0.xml` و`sitemap_mobile0.xml` وكلاهما يرد 302 إلى الصفحة الرئيسية، لذا sitemap معطّل فعليًا.
- TLS والترويسات: الشهادة صالحة والتحقق ينجح عاديًا — يُمنع `curl -k`/`insecure_fallback` لهذا المضيف نهائيًا ويُستخدم UA وصفي `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)` بدل انتحال متصفح. لا كوكيز ولا مفاتيح API.

## القيود
- لا يوجد تدفق «تعاميم» مخصص؛ يجب جمع الصفحتين وتصفية عناوين الأخبار ونصوصها بكلمات مثل `لائحة/آلية/قرار/تنظيم/ضوابط/تعميم` ثم فتح صفحات التفاصيل `NewsN.aspx` لاستخراج أي PDF.
- أسماء ملفات PDF في قسم الأنظمة غير مؤرخة (`RegulationsLegislation-FileN.pdf`)؛ احفظ عنوان البطاقة ونص القرار/التاريخ من الصفحة الأم.
- التاريخ في صفحة التفاصيل غير ظاهر في نص المقال؛ خذه من بطاقة صفحة الأخبار (بصيغة `Day, Month D, YYYY`).
- sitemap وRSS وREST غير صالحة كما هو موضح أعلاه؛ لا تعتمد عليها.
- احترام `Crawl-Delay: 10` وعدم إثقال الموقع، خاصة أن الأرشيف صغير (بطاقتان + 14 خبرًا).

## الامتثال ( ملزم لكل جلب مستقبلي )
- الجلب الآلي يقتصر على صفحتي HTML الرسميتين (`Policies-And-Regulations.aspx` و`news/Pages/default.aspx`) — **بدون تنزيل PDFs**، بوتيرة منخفضة (مهلة ≥10 ثوانٍ لكل مضيف، كاش 900 ثانية، retries=1، timeout 20–35 ثانية).
- لا استدعاء لأي مسار تحت `/_layouts/` أو `/_vti_bin/` أو `/_catalogs/` (بما فيه `CNHI.ashx` و`RssGenerator`) ولا SharePoint REST `_api` ولا أي endpoint غير معلن؛ تطبيق robots.txt وفق RFC 9309 (UA + longest-match) برمجيًا في `common.fetch_page`.
- التحقق من TLS صارم دائمًا؛ الامتناع عن `curl -k`/`insecure_fallback` لـ www.cnhi.gov.sa (يتحقق بنجاح دون `-k`).
- الأرشيف **link-only**: حفظ العنوان والتاريخ وإسناد «المركز الوطني للتأمين الصحي» ورابط المصدر الرسمي دون تعديل النص، **ودون إعادة استضافة PDF/HTML كاملًا** احترامًا لـ«يقدم المركز موقعه وخدماته للاستخدام الشخصي» و«جميع الحقوق محفوظة © 2026»؛ تُعطّل مسارات sync_originals/auto_ingest لهذه الجهة وتُفضل الاقتباس/الربط الرسمي حتى يصدر إذن كتابي.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id nhic --live
```
