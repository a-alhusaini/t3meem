# BOE — هيئة الخبراء بمجلس الوزراء (boe)

## Approach / المنهج

هيئة الخبراء بمجلس الوزراء لا تنشر «تعاميم» إدارية في قسم مستقل؛ مخرجاتها الرسمية هي **الوثائق النظامية** (أنظمة، لوائح، تنظيمات، ضوابط، وقرارات مجلس الوزراء) المنشورة على منصة `laws.boe.gov.sa`، بالإضافة إلى **الأخبار والإعلانات** على البوابة `www.boe.gov.sa`.

الطريقة المعتمدة (`html-section`):

1. **الوثائق النظامية (المصدر الأساسي):** صفحة البحث الرسمية
   `https://laws.boe.gov.sa/BoeLaws/Laws/Search?LanguageId=1&SortDirection=DES`
   تعيد HTML ثابتًا (بدون JavaScript) فيه القائمة الكاملة مرتبة بالأحدث: **538 نتيجة** بواقع 25 لكل صفحة (22 صفحة، الأخيرة فيها 13). الترقيم عبر `?PageNumber=2..22` مع نفس المعاملات. كل نتيجة تعرض العنوان وتاريخ الإصدار والنشر ورابط التفاصيل `/BoeLaws/Laws/LawDetails/<uuid>/1`.
2. **صفحة تفاصيل الوثيقة:** `/BoeLaws/Laws/LawDetails/<uuid>/1` تعرض النص الكامل والمواد والحالة وتواريخ الإصدار/النشر، وروابط «أصل الوثيقة» عبر `/BoeLaws/Laws/Viewer/<attId>?lawId=<uuid>` وملف PDF مباشر عبر `/Files/Download/?attId=<attId>`.
3. **الأخبار والإعلانات (JSON API رسمي):** واجهة `PortalHandler.ashx` على `www.boe.gov.sa`:
   - `op=LoadItems&listUrl=/ar/MediaCenter/News/Pages&viewName=Home` تعيد JSON بمصفوفة أخبار بحقول `Title`, `ArticleStartDate` (dd/mm/yyyy), `FileLeafRef`, `Comments`, `ID`, `DocIcon`؛ رابط الخبر `/ar/MediaCenter/News/Pages/<FileLeafRef>`.
   - `op=LatestUpdatedLaws` تعيد JSON لـ 15 عنصرًا من أحدث الأنظمة المحدثة بحقول `id` (uuid), `name`, `issueDate`, `publishDate`, `summary`, `folderId`؛ رابط التفاصيل `https://laws.boe.gov.sa/BoeLaws/Laws/LawDetails/<id>/1`.
4. **بديل HTML للأخبار:** `https://www.boe.gov.sa/ar/MediaCenter/News/Pages/default.aspx` (4 بطاقات أخبار بروابط `.aspx` وتواريخ هجرية).

## Evidence / الأدلة المكتشفة

فحص حي بتاريخ 2026-12-26:

- `laws.boe.gov.sa/BoeLaws/Laws/Search` → HTTP 200 HTML (~70KB)، «عدد النتائج 538»، الأحدث أولًا:
  - `https://laws.boe.gov.sa/BoeLaws/Laws/LawDetails/67dd54bc-c33a-48c8-8356-b44700a9ab55/1` — نظام التنفيذ (إصدار 1447/11/03 هـ، نشر 1447/11/14 هـ)
  - `https://laws.boe.gov.sa/BoeLaws/Laws/LawDetails/b5831be8-4f04-41fc-9c7d-b44900879a0d/1` — تنظيم المركز السعودي للتنافسية والأعمال
  - `https://laws.boe.gov.sa/BoeLaws/Laws/LawDetails/366a4221-3214-4338-b3f2-b35c009f36cd/1` — نظام الحرف والصناعات اليدوية
  - `https://laws.boe.gov.sa/BoeLaws/Laws/LawDetails/a00f1ac8-0f8c-4b46-86b5-b46500a70504/1` — نظام (قانون) التنظيم الصناعي الموحد لدول التعاون
  - `https://laws.boe.gov.sa/BoeLaws/Laws/LawDetails/a62c4bd7-03c7-42fb-8356-b2ec00e341d7/1` — ضوابط شراء واستئجار الجهات الحكومية للمركبات
- صفحة تفاصيل نظام التنفيذ أعادت HTTP 200 (~145KB) وفيها روابط:
  - `/BoeLaws/Laws/Viewer/212d6cb4-2186-4f67-aa7a-b44700a9ac8a?lawId=67dd54bc-c33a-48c8-8356-b44700a9ab55`
  - `/Files/Download/?attId=fd994824-0c2c-4423-b86d-b49d00d779eb` (أعاد HTTP 200، `application/pdf`، 1,046,528 بايت، 28 صفحة)
- `PortalHandler.ashx?op=LoadItems&listUrl=/ar/MediaCenter/News/Pages&viewName=Home` → HTTP 200 `application/json`، 4 أخبار (أحدثها `Singaporean-delegation-headed.aspx` بتاريخ 02/03/2025 و`News_003.aspx` بتاريخ 01/01/2025).
- `PortalHandler.ashx?op=LatestUpdatedLaws` → HTTP 200 `application/json`، 15 عنصرًا.
- `https://www.boe.gov.sa/ar/MediaCenter/News/Pages/default.aspx` → HTTP 200 (~47KB) وفيها 4 روابط أخبار.
- لا توجد خلاصة RSS/Atom؛ `sitemap.xml` يحوّل إلى صفحة 404 (`/_layouts/15/boe/404/404.html`). `robots.txt` في laws يمنع `/Identity/` ويطلب `Crawl-delay: 10` ويسمح بـ `/BoeLaws/`.

## Limits / القيود

- لا يوجد قسم «تعاميم» مستقل ولا RSS/Atom ولا API JSON لقائمة الوثائق النظامية؛ القائمة HTML فقط (25 لكل صفحة، 22 صفحة). التزم بـ `Crawl-delay: 10` في robots.txt.
- صفحة البحث تعرض الملخص والعنوان والتواريخ؛ النص الكامل وملفات PDF في صفحة التفاصيل.
- شهادة TLS لكلا المضيفين (`*.boe.gov.sa`) من DigiCert Global G2 لكن السلسلة الوسيطة ناقصة (`openssl s_client` → `Verify return code: 21`)، فيفشل curl الافتراضي برمز 60. **الالتزام**: التحري صارم افتراضيًا — لا `curl -k` ولا سقوط TLS تلقائي. يُستثنى نطاق `*.boe.gov.sa` فقط عبر تفعيل صريح `T3MEEM_ALLOW_INSECURE_TLS=1` (مع تفضيل تثبيت السلسلة الوسيطة محليًا) وتُسجَّل نتيجة `tls_insecure` في `_data/inspection_state.json`. لا توجد ترويسات إلزامية؛ يُستخدم الوكيل الوصفي الصادق `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)` بدل انتحال متصفح، ويُحترم `Crawl-delay: 10` بين كل طلبات `laws.boe.gov.sa` (البحث/التفاصيل/العارض/PDF) وفق RFC 9309 longest-match.
- `PortalHandler.ashx` يعيد `{"Message":"Unexpected error has occurred..."}` مع HTTP 200 إذا مُرِّر `viewName=Archive` أو مسار قائمة غير صحيح؛ استخدم القيم الموثقة حرفيًا.
- المحتوى على laws هو أنظمة/لوائح/تنظيمات/ضوابط وليس تعاميم إدارية بالمعنى الضيق؛ يُنصح بتصفية العناوين بالكلمات المفتاحية عند الحاجة.
- **الالتزام بالسياسات**: لا تنزيل تلقائي لملفات PDF أو لقطات HTML/صور (تُستبعد بـ `EXCLUDE_EXT`)، والأرشفة **رابط فقط** (metadata + رابط المصدر الرسمي + الإسناد لهيئة الخبراء بمجلس الوزراء) — لا إعادة استضافة عامة لنصوص/ملفات `laws.boe.gov.sa` أو `www.boe.gov.sa` دون إذن كتابي أو مراجعة قانونية، لأن الشروط الحالية لا تمنح ترخيص إعادة نشر. الوتيرة منخفضة (~6 طلبات/دورة، تتبع ≤ صفحتين داخليتين، بلا طلبات متزامنة على laws)، و`PortalHandler.ashx` ضمن حدوده الحالية دون توسيع أو إضافة نقاط `_api` داخلية، والمستخدمون `/_layouts/` و`/Identity/` المحظورة في robots ممنوعون.

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id boe --live
```
