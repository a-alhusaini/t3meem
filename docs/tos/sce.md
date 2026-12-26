# تدقيق شروط الاستخدام وروبوتات الموقع — sce (الهيئة السعودية للمهندسين)

**المعرّف:** `sce` — **الجهة:** الهيئة السعودية للمهندسين (SCE) — **تاريخ التدقيق:** 2026-12-26 — **الحكم:** `conditional`

## Approach

فُحصت الجهة `sce` (method=manual، listing=https://www.saudieng.sa/Arabic/، bawadir_id=sce) عبر فحص حي بـ curl/Python في 2026-12-26، وشمل:
`_data/fetch_profiles/sce.json`، `docs/fetch/sce.md`، مدخل `_data/authorities.json`، `_data/feeds.json`، `_data/inspection_state.json`، `_data/authority_probe.json`، `_data/bawadir_window.json`، `_data/coverage.json`، وكل السكربتات التي تلمس الموقع: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، `probe_authorities.py`، و`bawadir_probe.py` (مكوّن مجمّع مشترك فقط). لا يوجد سكربت SCE مخصص ولا مدخل لـ sce في `_data/feeds.json`.

**جرد الـendpoints الحية المستخدمة** (المضيفان الرسميان `www.sce.gov.sa` و`www.saudieng.sa` الذي يحوّل 302 إلى `www.sce.gov.sa`؛ apex `sce.gov.sa` لا يحل DNS):
- SharePoint REST JSON (غير موثّق كواجهة عامة، بلا مصادقة):
  - `https://www.sce.gov.sa/Arabic/MediaCenter/News/_api/web/lists/getbytitle('الصفحات')/items?...&$top=50` مع `Accept: application/json;odata=nometadata` (حياً: HTTP 200، 50 عنصرًا + `odata.nextLink`).
  - نفس الواجهة مع `$filter=substringof('تعميم',Title) or substringof('ضوابط',Title) or substringof('لائحة',Title) or substringof('إعلان',Title) or substringof('نظام',Title)&$top=100` (حياً: HTTP 200، 48 عنصرًا).
- HTML: `https://www.sce.gov.sa/Arabic/MediaCenter/News/Pages/default.aspx` (HTTP 200، 21 بطاقة)، و`https://www.sce.gov.sa/Arabic/RegulationsAndProcedures/Pages/default.aspx` (HTTP 200، 23 رابط PDF داخل `window.open`).
- الإدراج الرسمي: `https://www.saudieng.sa/Arabic/` (302) → `https://www.sce.gov.sa/Arabic/Pages/default.aspx` (200، 266,751 بايت)؛ والصفحات المحفوظة/المكتشفة: `/Arabic/AboutSCE/Pages/Regulations.aspx` و`/Arabic/RegulationsAndProcedures/Pages/default.aspx`.
- `probe_authorities.py` يعيد جلب 3 روابط «feeds» وهمية: `/Arabic/Inquiry/Pages/MembersSearch.aspx`، `/English/Inquiry/Pages/MembersSearch.aspx`، `/Arabic/HelpandSupport/SiteInfo/Pages/SiteMap.aspx` (كلها 200؛ بسبب مطابقة regex خاطئة لـ `rss` داخل MembersSearch و`sitemap` داخل SiteMap).
- 23 ملف PDF مستخرج من صفحة الأنظمة (عينة حية `/Admin/NPDepartmentsDocs/RegulationsAndProcedures-ar.pdf` → HTTP 200 `application/pdf` 161,510 بايت): RegulationsAndProcedures-ar.pdf، CoordinationCommitteeRules.pdf، EngOfficesCompaniesClassification.pdf، EngOfficesGuide.pdf، EngineeringChaptersRules.pdf، ExamGuideline.pdf، ImplementingRegulationsOfTheProfessionalCompanisLaw.pdf، Professional-Accreditation-Guide-for-Engineering-Categories.pdf، Rules of Control and Inspection on the Engineering.pdf، SaudiBuildingCode.pdf، Sce-qualification-guide-for-experts-to-practice-engineering-expertise.pdf، SocialInsuranceSystem.pdf، Standardsforqualifyingandclassifyinginstitutes-ar.pdf، Trainer-Join-Standards-Ar.pdf، ZakatJebaya.pdf، ZakatTax.pdf، sce-compliance-requirements-guideline-engineering-sector-ar.pdf، sce-guide-professional-certifications-engineering-sector-2025.pdf، sce-guide-to-engineering-expertise.pdf، sce-training-programs-guide.pdf، دليل التسجيل و الدرجات للفنيين.pdf، ضوابط الاستقدام.pdf، معايير_مزاولة_المهن_الهندسية.pdf. لا سكربت SCE ينزّلها أو يعيد نشرها حاليًا.
- `sitemap.xml`: `https://www.saudieng.sa/sitemap.xml` → `https://www.sce.gov.sa/sitemap.xml` (200، 90 `<loc>`، 0 PDF)؛ غير مستخدم. لا RSS/Atom ولا `_next/data` ولا Strapi ولا search proxy؛ `/_layouts/15/RssFeed.aspx` محظور في robots وغير مستخدم.
- `open.data.gov.sa` يظهر فقط كرابط في التذييل (صفحة ناشر 200 SPA، robots: `Allow: /`) وليس endpoint جلب.

## Robots.txt

- **https://www.sce.gov.sa/robots.txt**: HTTP 200 `text/plain`، 755 بايت مضغوطة / 6,754 مفكوكة، `Last-Modified: Mon, 05 Oct 2026 04:34:36 GMT` (التعليق يقول «For DGA Test»).
- **https://www.saudieng.sa/robots.txt** و**https://saudieng.sa/robots.txt**: 301/302 إلى نفس ملف robots على www.sce.gov.sa (200). **https://sce.gov.sa/robots.txt**: DNS غير قابل للحل (`Could not resolve host: sce.gov.sa`).
- مجموعة `User-agent: *` المطبقة على وكيلنا `common.UA` (Chrome/122) — لأن UA ليس Googlebot/Bingbot/SiteAuditBot/GPTBot/ClaudeBot:
  - `Disallow: /Arabic/Courses/Pages/`، `/English/Courses/Pages/`، `/_layouts/`، `/_catalogs/`، `/_vti_bin/`، `/sites/`، `/personal/`
  - `Allow` لملفات css/js/صور/خطوط داخل `/_layouts` و`/_catalogs`
  - **`Crawl-delay: 30`**
  - `Sitemap: https://www.saudieng.sa/sitemap.xml`
- وفق RFC 9309 longest-match: `/Arabic/`، `/Arabic/Pages/default.aspx`، `/Arabic/MediaCenter/News/_api/...` (بما فيها query strings)، `/Arabic/MediaCenter/News/Pages/*.aspx`، `/Arabic/RegulationsAndProcedures/Pages/default.aspx`، `/Arabic/AboutSCE/Pages/Regulations.aspx`، `/Admin/NPDepartmentsDocs/*.pdf`، `/robots.txt`، `/sitemap.xml` **كلها مسموحة ضمنيًا** (لا Disallow يطابقها). المسارات المحظورة `/_layouts/` و`/_vti_bin/` و`/Arabic/Courses/Pages/` غير مستخدمة.
- **لا يوجد أي مسار مستخدم Disallowed**، لكن **`Crawl-delay: 30` غير مطبّق برمجيًا** في أي سكربت.

## Terms of Service

- **سياسة الاستخدام وإخلاء المسؤولية (الشروط الرسمية):** العربية `https://www.sce.gov.sa/Arabic/HelpandSupport/SiteInfo/Pages/UsagePolicyAndDisclaimer.aspx` (HTTP 200، 48,762 بايت منقولة) والإنجليزية `.../English/.../UsagePolicyAndDisclaimer.aspx` (HTTP 200، 44,712) — مرتبطة في تذييل الرئيسية.
- النصوص الحرفية المهمة:
  - «تعتبر البوابة الإلكترونية للهيئة السعودية للمهندسين والتطبيقات التابعة لها متاحة **لاستخدامك الشخصي**» / «available for your personal use».
  - «باستخدامك لبوابة الهيئة السعودية للمهندسين، تقر بالامتناع عما يلي: … استخدام أي وسيلة، أو برنامج، أو إجراء لاعتراض، أو محاولة اعتراض التشغيل الصحيح لبوابة الهيئة السعودية للمهندسين.» / «Using any means, program, or procedure to intercept, or attempt to intercept, the correct operation».
  - «القيام بأي إجراء يفرض حملاً غير معقول أو كبير بصورة غير مناسبة على البنية التحتية لبوابة الهيئة السعودية للمهندسين.» / «Taking any action that imposes an unreasonable or inappropriately large load».
  - «يمتنع عليك نقل أو نسخ أو إنشاء روابط إلكترونية ببوابة الهيئة السعودية للمهندسين أو أي من محتوياتها» و«يجب عليك تقديم طلب محدد، والحصول على موافقة الهيئة السعودية للمهندسين قبل إنشاء روابط إلكترونية لهذه البوابة».
  - «إن حقوق الطبع والنشر والمعلومات والمواد وكافة حقوق الملكية الفكرية المتوفرة والموجودة على بوابة الهيئة السعودية للمهندسين هي أصول تعود ملكيتها للهيئة أو جهات أخرى تابعة أو تتعامل مع الهيئة ويمنع منعاً باتاً نسخها أو نشرها أو استخدامها بطريقة تخالف ما نشرت لأجله أو أن تستغل لأهداف ومصالح شخصية دون إذن خطي مسبق من الهيئة. وفي حال موافقة الهيئة الخطية، تجب الإشارة إلى بوابة الهيئة السعودية للمهندسين كمصدر لتلك المعلومات خلال الاستخدام.»
  - الإنجليزية: «it is strictly prohibited to copy, publish, or use them in a way that contradicts what they were published for or to be exploited for personal aims and interests without prior written permission from the Council. In the event of written approval from the Council, the Saudi Council of Engineers portal shall be referred to as the source».
- **لا يوجد بند صريح يحظر scraping/crawling/bots/automated access بالاسم** في الشروط أو صفحة الخصوصية `https://www.sce.gov.sa/Arabic/HelpandSupport/SiteInfo/Pages/PrivacyPolicy.aspx` (HTTP 200، آخر تحديث 2025/02/10؛ تُعد جزءًا من الشروط).
- **سياسة البيانات المفتوحة** `https://www.sce.gov.sa/Arabic/HelpandSupport/OpenData/Pages/OpenDataPolicy.aspx` (HTTP 200): تتيح إعادة استخدام «6 مجموعات مختلفة من البيانات» مجانًا مع «ذكر مصدر البيانات وعدم تحريفها ومراعاة حقوق الهيئة» و«استخدام هذه البيانات في الأنشطة المشروعة والتعليمية فقط» و«ذكر مصدرها الهيئة السعودية للمهندسين»؛ لا تشمل الأخبار أو التعاميم أو الأنظمة/PDF ولا تمنح ترخيصًا للزحف الآلي.
- صفحات فُحصت ولا تمنح ترخيص زحف/API: اتفاقية مستوى الخدمة `.../Eservices/Pages/ServiceLevelAgreement.aspx` (200)، اشتراطات التجديد `.../Membership/MembershipsClassification/Pages/ClassificationRenewConditions.aspx` (200)، البيانات المفتوحة `.../OpenData/Pages/default.aspx` و`IntelligenceReports.aspx` (200)، سياسة الوصول للمعلومات `.../SiteInfo/Pages/InfoAccessPolicy.aspx` (200)، وسياسة المشاركة الإلكترونية `.../SiteInfo/Pages/ParticipationPolicy.aspx` (200). لا توجد صفحة شروط API منشورة لواجهة SharePoint REST.

## Findings

1. **robots.txt:** كل المسارات المستخدمة مسموحة وفق RFC 9309 longest-match؛ لا مسار Disallowed. `Crawl-delay: 30` معلن لمجموعة `*` (المنطبقة على وكيلنا) وغير مطبّق.
2. **سلوك السكربتات:** لا يوجد أي كود لقراءة robots.txt أو تطبيق Disallow/Crawl-delay في `common.py` أو `inspect_websites.py` أو `verify_site_profile.py` أو `monitor.py` أو `coverage_audit.py` أو `probe_authorities.py`. `common.UA` = `Mozilla/5.0 (Windows NT 10.0; Win64; x64) ... Chrome/122` (متصفح مزيف)، وترويسة `_data/fetch_profiles/sce.json` = Chrome/120 (متصفح مزيف) مع `BROWSER_HEADERS` محاكية للمتصفح؛ لا يوجد وكيل وصفي.
3. **TLS/تجاوز الحجب:** `common.fetch_page` يملك `insecure_fallback=True` يسقط إلى `curl -k` عند أخطاء TLS، لكن الاختبار الحي أعاد `ssl_verify_result=0` و`tls_insecure=false` للواجهتين وصفحتي HTML وصفحة الشروط والـPDF، فلم يُستخدم `-k`. لا CAPTCHA/login/paywall/WAF bypass ولا ترويسات سرية؛ `Accept: application/json;odata=nometadata` مطلوبة فقط لصيغة JSON. `verify_site_profile.py` و`inspect_websites.py` و`probe_authorities.py` تستخدم كاش 900s وretries=1، لكن `inspect_websites.py` يشغّل `ThreadPoolExecutor(12)` على كل الجهات، و`probe_authorities.py` على 8 خيوط، ولا يوجد تأخير 30 ثانية بين طلبات نفس المضيف.
4. **Endpoint غير موثّق:** `/Arabic/MediaCenter/News/_api/web/lists/getbytitle('الصفحات')/items` واجهة SharePoint REST عامة بلا مصادقة لكنها غير موثقة كواجهة API للجمهور وبلا شروط API منشورة؛ تعمل HTTP 200 وتعيد 50 و48 عنصرًا.
5. **حقوق النشر/إعادة النشر:** لا يوجد حاليًا أي عنصر SCE في `_data/circulars.json` أو `_data/manual_items.json`، ولا مجلد `assets/` في المستودع، ولا SCE في `_data/feeds.json`. الأرشيف يكتفي بالجرد/الفحص والروابط الوصفية في البروفايل و`docs/fetch` و`inspection_state`، لذا لا توجد إعادة استضافة علنية نشطة لـ PDF/HTML من SCE. لكن بند حقوق الملكية والاستخدام الشخصي يجعل أي حفظ مستقبلي لـ PDF/HTML/لقطات في `assets/` أو نشر علني للنص الكامل خطرًا يتطلب إذنًا خطيًا مسبقًا؛ وبند الروابط يشترط طلبًا وموافقة مسبقة قبل إنشاء روابط إلكترونية للبوابة أو أي من محتوياتها (والبروفايل/`docs/fetch/sce.md` يعرضان روابط مباشرة).
6. **بوادر (GLOBAL/SHARED):** `sce` يظهر في `_data/bawadir_window.json` بأربعة عناصر (`Press Release` ×3 + دليل ضوابط الخبرة) جميعها `disposition=excluded` في `_data/coverage.json`/`docs/COVERAGE.md` (0 archived، 0 gaps)، ومصدرها الرسمي صفحات `www.saudieng.sa/...`. `bawadir_probe.py` يخالف البند 8(b) من شروط بوادر (`scrape, crawl, or use any robot or automated means to access the Service`) والبند 8(a) باللقطة — مسجّل كمسألة **GLOBAL/SHARED** في تدقيق `bawadir` ولا يُستخدم لتحديد حكم `sce` لأن `sce` ليس arbiter/bawadir/rufof وللجهة فاحص رسمي مباشر (البروفايل) وليس اعتمادًا حصريًا على المجمّع.
7. **الحالة المحفوظة:** `_data/inspection_state.json` (sce، 2026-12-22، status=ok، HTTP 200، 3 صفحات، tls_insecure=false، feeds=[]) و`_data/authority_probe.json` (ok=true، 200، 264,181 بايت، page-no-circ) و`_data/sweep_log.json` («لا تعاميم داخل النافذة») متسقة مع النتائج الحية.

## Verdict

**`conditional`** — لا يوجد مسار مستخدم محظور في robots.txt ولا بند صريح في الشروط يمنع الزحف/الحصد الآلي بالاسم، ولا يوجد محتوى SCE معاد نشره علنًا في الأرشيف الحالي (0 عناصر في `circulars.json`، لا `assets/`). لكن المخاطر قائمة وقابلة للمعالجة: `Crawl-delay: 30` غير مطبّق برمجيًا، User-Agent متصفح مزيف، `insecure_fallback` (`curl -k`) موجود في الطبقة المشتركة (لم يُستخدم حيًا)، واجهة SharePoint REST غير موثقة، وشروط الاستخدام تقصر البوابة على الاستخدام الشخصي وتمنع نسخ/نشر المحتوى لأهداف شخصية دون إذن خطي وتشترط موافقة للروابط. لهذا لا يصح `compliant`، ولا يوجد سبب لـ `noncompliant` الآن ما دام لا إعادة نشر فعلية ولا مسار Disallowed ولا منع صريح للبوتات.

## Required changes / Mitigations

**Required changes:**
- إضافة قراءة robots.txt وتطبيق RFC 9309 longest-match واحترام `Crawl-delay: 30` قبل كل طلب إلى `www.sce.gov.sa`/`www.saudieng.sa` في `common.fetch_page` أو مستدعيه.
- استبدال `common.UA` وترويسة البروفايل (Chrome/122 وChrome/120) و`BROWSER_HEADERS` بوكيل وصفي مثل `t3meem-archive/1.0 (+repo URL/contact)`.
- تعطيل `insecure_fallback` (`curl -k`) لهذا الموقع/افتراضيًا؛ TLS متحقق حيًا (`ssl_verify_result=0`).
- عدم حفظ أو نشر أي PDF/HTML/لقطة SCE في `assets/` أو المستودع العام دون إذن خطي مسبق؛ الاكتفاء بالوصف والروابط إلى المصدر الرسمي مع الإسناد، وطلب موافقة الهيئة قبل إنشاء الروابط العلنية الواسعة.
- إصلاح false-positive في `probe_authorities.py` الذي يجلب `MembersSearch.aspx` و`SiteMap.aspx` كأنها خلاصات، ومنع الطلبات الزائدة على SCE.

**Mitigations:**
- جميع المسارات المستخدمة مسموحة في robots، والموقع لا يحجب الجلب ولا يحتاج `-k`؛ الكاش 900s وretries=1 يحدّان الحجم.
- الأرشيف الحالي لا يعيد استضافة محتوى SCE أصلًا؛ الإبقاء على ذلك يبقي خطر حقوق النشر محتملًا لا نشطًا.
- استخدام سياسة البيانات المفتوحة فقط لبيانات المنصة المفتوحة الستة مع الإسناد وعدم التحريف والاستخدام المشروع/التعليمي، وعدم اعتبارها ترخيصًا للأخبار/التعاميم/PDF.
- عدم الاعتماد على لقطة بوادر لمقارنة SCE والاكتفاء بالمصادر الرسمية؛ إبقاء إسناد الجهة في أي بيانات مستقبلية.

## Evidence quotes

- **robots.txt** (https://www.sce.gov.sa/robots.txt، HTTP 200، 6,754 بايت مفكوكة):
  `User-agent: *` … `Disallow: /Arabic/Courses/Pages/` / `Disallow: /English/Courses/Pages/` / `Disallow: /_layouts/` / `Disallow: /_catalogs/` / `Disallow: /_vti_bin/` / `Disallow: /sites/` / `Disallow: /personal/` … `Crawl-delay: 30` … `User-agent: GPTBot` `Disallow: /` / `User-agent: ClaudeBot` `Disallow: /` … `Sitemap: https://www.saudieng.sa/sitemap.xml`.
- **سياسة الاستخدام وإخلاء المسؤولية** (https://www.sce.gov.sa/Arabic/HelpandSupport/SiteInfo/Pages/UsagePolicyAndDisclaimer.aspx، HTTP 200):
  «تعتبر البوابة الإلكترونية للهيئة السعودية للمهندسين والتطبيقات التابعة لها متاحة لاستخدامك الشخصي…»؛ «استخدام أي وسيلة، أو برنامج، أو إجراء لاعتراض، أو محاولة اعتراض التشغيل الصحيح…»؛ «القيام بأي إجراء يفرض حملاً غير معقول أو كبير…»؛ «يمتنع عليك نقل أو نسخ أو إنشاء روابط إلكترونية ببوابة الهيئة السعودية للمهندسين أو أي من محتوياتها… يجب عليك تقديم طلب محدد، والحصول على موافقة الهيئة السعودية للمهندسين قبل إنشاء روابط إلكترونية»؛ «يمنع منعاً باتاً نسخها أو نشرها أو استخدامها بطريقة تخالف ما نشرت لأجله أو أن تستغل لأهداف ومصالح شخصية دون إذن خطي مسبق من الهيئة. وفي حال موافقة الهيئة الخطية، تجب الإشارة إلى بوابة الهيئة السعودية للمهندسين كمصدر».
- **النسخة الإنجليزية** (https://www.sce.gov.sa/English/HelpandSupport/SiteInfo/Pages/UsagePolicyAndDisclaimer.aspx، HTTP 200): «available for your personal use»؛ «Using any means, program, or procedure to intercept, or attempt to intercept, the correct operation»؛ «Taking any action that imposes an unreasonable or inappropriately large load»؛ «prohibited from transferring, copying, or creating electronic links»؛ «strictly prohibited to copy, publish, or use them in a way that contradicts what they were published for or to be exploited for personal aims and interests without prior written permission from the Council».
- **سياسة البيانات المفتوحة** (https://www.sce.gov.sa/Arabic/HelpandSupport/OpenData/Pages/OpenDataPolicy.aspx، HTTP 200): «بوابة مفتوحة تحتوي على 6 مجموعات مختلفة من البيانات»؛ «يجب على مستخدم البيانات ذكر مصدر البيانات وعدم تحريفها»؛ «يجب استخدام هذه البيانات في الأنشطة المشروعة والتعليمية فقط»؛ «يجب عند استخدام البيانات ذكر مصدرها "الهيئة السعودية للمهندسين"».
- **SharePoint REST** (واجهة `$top=50`، HTTP 200): `{"odata.nextLink":"...","value":[{"File":{"Name":"sce-detects-603-invalid-and-990-unaccredited-certificates-in-10-months.aspx",...},"Title":"هيئة المهندسين تكشف 603 شهادات غير صحيحة و990 شهادة غير معتمدة خلال عشرة أشهر","ArticleStartDate":"2026-11-16T21:00:00Z"}]}` — 50 عنصرًا؛ الواجهة المفلترة 48 عنصرًا.
- **صفحة الأنظمة** (https://www.sce.gov.sa/Arabic/RegulationsAndProcedures/Pages/default.aspx، HTTP 200، 204,000 بايت): 23 رابط PDF داخل `window.open('https://www.sce.gov.sa/Admin/NPDepartmentsDocs/...pdf','_blank')`؛ عينة PDF 161,510 بايت HTTP 200.
- **sitemap.xml** (https://www.saudieng.sa/sitemap.xml، HTTP 200): 90 `<loc>`، 2 أخبار فقط، 0 PDF؛ غير مستخدم.
- **بوادر** (https://bawadir.io/en/terms، HTTP 200): «8. Acceptable use You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; …» — مخالفة GLOBAL/SHARED لا تحدد حكم sce.

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id sce
```
