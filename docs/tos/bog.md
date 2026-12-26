# bog — ديوان المظالم (www.bog.gov.sa)

- **id:** `bog`
- **authority:** ديوان المظالم
- **listing:** https://www.bog.gov.sa/
- **audited:** 2026-12-26
- **verdict:** **conditional**

## Approach

راجعنا `_data/fetch_profiles/bog.json`، `docs/fetch/bog.md`، مدخل `bog` في `_data/authorities.json` (method=manual، notes «تعاميم المحاكم الإدارية»)، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، `_data/feeds.json`، و`_data/inspection_state.json` / `_data/authority_probe.json` / `_data/coverage.json` / `_data/sweep_log.json`، وسجلات المجمّعات `_data/bawadir_window.json` / `_data/arbiter_items.json` / `_data/watch_state.json`. وفُحصت السكربتات: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، إضافة إلى `probe_authorities.py` و`bawadir_probe.py`. جرى التحقق الحي عبر `curl` وPython دون `-k` (TLS تحقق بنجاح: `ssl_verify_result=0`، IP 66.9.137.142) — ولم يُعدَّل أي سكربت أو بروفايل أو ملف بيانات.

**جرد المصادر والـendpoints الحية (المضيف المباشر الوحيد `www.bog.gov.sa`؛ `https://bog.gov.sa` يحوّل إليه):**

- **`_data/fetch_profiles/bog.json` — `fetch_urls` الستة (strategy=`json-api`، headers=`Accept: application/json;odata=verbose` + `User-Agent: Mozilla/5.0`):**
  - `https://www.bog.gov.sa/MediaCenter/news/_api/web/lists/getbytitle('%D8%A7%D9%84%D8%B5%D9%81%D8%AD%D8%A7%D8%AA')/items?$select=Title,ArticleStartDate,File/ServerRelativeUrl,File/ListItemAllFields/Title&$expand=File,File/ListItemAllFields&$orderby=ArticleStartDate%20desc&$top=100` (واجهة SharePoint REST لمكتبة «الصفحات»؛ HTTP 200 `application/json;odata=verbose` 163,907 bytes و100 نتيجة `d.results`).
  - `https://www.bog.gov.sa/MediaCenter/news/Pages/default.aspx` (HTML أخبار الديوان؛ HTTP 200 230,464 bytes).
  - `https://www.bog.gov.sa/knowledge-center/JudicialSystems/Regulations/Pages/default.aspx` (صفحة اللوائح؛ HTTP 200 221,507 bytes).
  - `https://www.bog.gov.sa/AdministrativeJusticeCouncil/RulesAndRegulations/Pages/default.aspx` (قواعد ولوائح مجلس القضاء الإداري؛ HTTP 200 218,108 bytes).
  - `https://www.bog.gov.sa/knowledge-center/JudicialSystems/Pages/JudicalSystems.aspx` (الأنظمة القضائية؛ HTTP 200 218,569 bytes).
  - `https://www.bog.gov.sa/MediaCenter/Ads/MoveableItems/Pages/default.aspx` (إعلانات المنقولات؛ HTTP 200 221,964 bytes).
- **`discovered.circular_urls` (13 رابطًا موثقًا؛ لا يجلبها أي سكربت — link-only):** 7 صفحات أخبار `/MediaCenter/news/Pages/*` (منها `Court-rulings.aspx` و`news-596.aspx`)، صفحتا تعاميم/إعلانات `MoveableItems`، صفحة القرار `ArrangementRules/Pages/DecisionNo111_1438.aspx`، صفحتا `RulesAndRegulations-10.aspx` و`RulesAndRegulations-14.aspx`، وملف PDF المجمّع `https://www.bog.gov.sa/knowledge-center/JudicialSystems/Regulations/PDFs/نظام المرافعات أمام ديوان المظالم ولائحته التنفيذية والقرارات والتعاميم المرتبطة بهما.pdf` (~14.7MB حسب التوثيق؛ لا ينزّله أي سكربت لأن `EXCLUDE_EXT` يستبعد `.pdf`).
- **الإدراج الرسمي:** `https://www.bog.gov.sa/` يعيد 302 إلى `/Pages/default.aspx` ثم HTTP 200 (~350KB)؛ يستخدمه `probe_authorities.py` و`inspect_websites.py` كبديل عند غياب البروفايل و`coverage_audit.py`/`sweep_log.json` كسجل يدوي `auth:bog` (لا جلب شبكي في coverage لـ bog). `_data/authority_probe.json` يسجل bog `ok=true http_status=200 size=348749 title="بوابة ديوان المظالم" hints=["api-hint"]`، و`_data/inspection_state.json` (2026-12-22) يسجل `status=ok` و3 صفحات (`/Pages/default.aspx`، `/knowledge-center/JudicialSystems/Pages/default.aspx`، `Systems.aspx`).
- **روابط غير مستخدمة/تشخيصية:** RSS `https://www.bog.gov.sa/MediaCenter/news/_layouts/15/RssFeed.aspx?List=...` و`https://www.bog.gov.sa/_layouts/15/feed.aspx?xsl=1...` و`https://www.bog.gov.sa/_api/search/query?querytext='تعميم'` — كلها غير موجودة في `fetch_urls` ولا السكربتات؛ RSS/search يعيدان HTTP 200 `text/html` 247 bytes «Request Rejected» (WAF) وfeed.aspx يعيد 400 فارغًا (حسب التوثيق والفحص الحي). لا خلاصات في `_data/feeds.json` ولا `discovered.feeds` (فارغ).
- **الخرائط:** `robots.txt` يعلن `https://www.bog.gov.sa/sitemap.xml` (HTTP 200 `text/xml` 355 bytes، فهرس إلى `sitemap0.xml` و`sitemap_mobile0.xml`، كل منهما 500 `<loc>`؛ 200 `text/xml` 80,329 و91,893 bytes) — غير مستخدمة في `fetch_urls` أو السكربتات ولا تسرد أرشيف التعاميم كاملًا.
- **السكربتات المشتركة:** `inspect_websites.py` يقرأ البروفايل ويجلب الستة (مع رؤوس البروفايل؛ `User-Agent: Mozilla/5.0` override لـ`-A`) ثم يتبع حتى رابطين داخليين مكتشفين (`follow=2`) بترويسات `common.UA` الافتراضية؛ `verify_site_profile.py --live` يجلب أول 6 مصادر بـ`force=True`؛ `monitor.py` يستدعي `inspect_websites.py` بـ`threads=12`؛ `probe_authorities.py` يجلب الإدراج فقط؛ `coverage_audit.py` يقرأ `sweep_log`/`inspection_state` محليًا لـ bog. لا `_next/data` ولا Strapi ولا search proxy ولا SharePoint `_api` آخر غير واجهة REST أعلاه.
- **المجمّعات:** `bog` يظهر في `_data/bawadir_window.json` بـ**48 عنصرًا** `regulator=bog` (42 Press Release، 3 Unclassified، 2 Public Consultation، 1 Press Release·UQN، تواريخ 2026-09-22..2026-12-20، جميع مصادرها `www.bog.gov.sa`)؛ لذلك يُدرَج مكوّن `bawadir_probe.py` كمسألة GLOBAL/SHARED. لا وجود لـ bog في `_data/arbiter_items.json` (0/21) ولا `_data/watch_state.json` (rufof).
- **الأرشيف:** لا عناصر `bog` في `_data/circulars.json` (0/50) أو `_data/manual_items.json` (0/29) أو `_data/arbiter_items.json` (0/21)، ولا ملفات bog في `assets/` (`git ls-tree` يؤكد عدم وجود أصول bog)؛ لا إعادة استضافة حالية.

## Robots.txt

**الفحص الحي (2026-12-26):** `https://www.bog.gov.sa/robots.txt` (وكذلك `https://bog.gov.sa/robots.txt` و`http://www.bog.gov.sa/robots.txt` التي تحوّل إلى HTTPS) يعيد **HTTP 200** `text/plain` بحجم **126 bytes** مع أربعة وكلاء: `t3meem-archive/1.0 (+https://github.com/t3meem)`، `Mozilla/5.0`، `common.UA` (Chrome/122)، و`curl/8.5.0` — كلها نفس النص:

```text
User-agent: *
Disallow: /_layouts/
Disallow: /_vti_bin/
Disallow: /_catalogs/
Sitemap: https://www.bog.gov.sa/sitemap.xml
```

- **Crawl-delay:** غير معلن (`null`).
- **تقييم RFC 9309 longest-match:** المجموعة الوحيدة `User-agent: *` تنطبق على كل الوكلاء أعلاه. المسارات المستخدمة فعليًا: `/MediaCenter/news/_api/web/lists/getbytitle('%D8%A7%D9%84%D8%B5%D9%81%D8%AD%D8%A7%D8%AA')/items?...`، `/MediaCenter/news/Pages/default.aspx`، `/knowledge-center/JudicialSystems/Regulations/Pages/default.aspx`، `/AdministrativeJusticeCouncil/RulesAndRegulations/Pages/default.aspx`، `/knowledge-center/JudicialSystems/Pages/JudicalSystems.aspx`، `/MediaCenter/Ads/MoveableItems/Pages/default.aspx`، والروابط الـ13 في `discovered.circular_urls` (صفحات `/MediaCenter/news/Pages/*` و`/MediaCenter/Ads/MoveableItems/Pages/*` و`/AdministrativeJusticeCouncil/RulesAndRegulations/Pages/*` و`/knowledge-center/JudicialSystems/...` وملف PDF تحت `/knowledge-center/JudicialSystems/Regulations/PDFs/`)، والإدراج `/`→`/Pages/default.aspx`، و`/sitemap.xml` / `/sitemap0.xml` / `/sitemap_mobile0.xml`. **لا يبدأ أي منها بـ `/_layouts/` أو `/_vti_bin/` أو `/_catalogs/`، فلا يوجد أي مسار Disallowed.** واجهة REST تحت `/MediaCenter/news/_api/...` لا تبدأ بـ `/_layouts/`؛ ومسار RSS التجريبي `/MediaCenter/news/_layouts/15/RssFeed.aspx` (غير مستخدم) لا يطابق `Disallow: /_layouts/` لأنه لا يبدأ بها. خرائط الموقع الـ500 رابط لا تحوي أي مسار بهذه البادئات.
- **TLS:** `https://www.bog.gov.sa/` يتحقق عاديًا (`ssl_verify_result=0`)؛ لا حاجة إلى `-k`. لكن `common.fetch_page` يقرأ robots.txt؟ **لا** — لا يوجد أي فحص برمجي لـ robots/Crawl-delay في `common.py`/`inspect_websites.py`/`verify_site_profile.py`/`probe_authorities.py`/`monitor.py`؛ الاعتماد حاليًا على أن المسارات المختارة مسموحة، وهذا خطر مستقبلي إن تغيّر robots.
- **خلاصة:** `robots` لكل مكوّنات `www.bog.gov.sa` = `allowed`، مع `crawl_delay_seconds=null`، بلا أي Disallowed.

## Terms of Service

الصفحات الرسمية مربوطة من تذييل الموقع وقسم البيانات المفتوحة، وجميعها **HTTP 200** (فحص حي 2026-12-26):

- **سياسة الاستخدام (شروط الاستخدام الفعلية):** `https://www.bog.gov.sa/ConditionsAndPolicies/Pages/safe-use-policy.aspx` (آخر تحديث 24/05/1446، 262,626 bytes). (ملاحظة: رابط التذييل «شروط الاستخدام و سياسة الخصوصية» `/ConditionsAndPolicies/Pages/default.aspx` يفتح «سياسة الخصوصية» فقط.)
- **سياسة المحتوى (حقوق النشر وإعادة الاستخدام):** `https://www.bog.gov.sa/ConditionsAndPolicies/Pages/content-policy.aspx` (آخر تحديث 27/01/1445، 263,533 bytes).
- **سياسة الخصوصية:** `https://www.bog.gov.sa/ConditionsAndPolicies/Pages/default.aspx` (آخر تحديث 04/12/1447، 274,098 bytes).
- **اتفاقية مستوى الخدمة:** `https://www.bog.gov.sa/Help/Pages/SLA.aspx` (آخر تحديث 09/06/1448، 246,126 bytes).
- **سياسة وكيفية الاستخدام (البيانات المفتوحة):** `https://www.bog.gov.sa/EServices/OpenData/Pages/UsageGuide.aspx` (آخر تحديث 14/08/1447، 217,367 bytes).
- **استخدام API للبيانات المفتوحة:** `https://www.bog.gov.sa/EServices/OpenData/Pages/APIDetails.aspx` (آخر تحديث 25/09/1443، 214,690 bytes).
- **صفحات ما قبل الفحص:** `AboutUs/Pages/TermsOfReference.aspx` (اختصاصات الديوان)، `EServices/judiciaryHiring/Pages/Hiring.aspx` (الشروط العامة للالتحاق بالسلك القضائي)، `EServices/Pages/Survey.aspx` (استبيان)، `EServices/OpenData/Pages/AboutOpenData.aspx` (نبذة عن البيانات المفتوحة) — كلها HTTP 200 لكنها **ليست شروط استخدام للموقع**.

**النتائج الحرفية:**

- **لا يوجد أي منع صريح لـ scraping/crawling/bots/data mining أو الحصد الآلي** في سياسة الاستخدام أو سياسة المحتوى أو الخصوصية أو SLA أو سياسة البيانات المفتوحة.
- **سياسة الاستخدام** تنص:

  > «جميع المعلومات المقدمة على هذا الموقع الإلكتروني مملوكة ومحدثة من قبل ديوان المظالم، ويخضع دخولك أو استخدامك لهذا الموقع لبنود وشروط الاستخدام وللأنظمة المتبعة في المملكة العربية السعودية، وكذلك يعد وصولك إلى هذا الموقع موافقة منك دون قيد أو شرط على بنود وشروط الاستخدام...»

  > «باستخدامك للموقع الإلكتروني لديوان المظالم، تقرّ بالامتناع عما يلي: ... استخدام أي وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح. القيام بأي إجراء يفرض حملًا غير معقول أو كبير بصورة غير مناسبة على البنية التحتية للموقع الإلكتروني لديوان المظالم. كل ما يعد مخالفة لنظام مكافحة جرائم المعلوماتية، أو قواعد وضوابط الأمن السيبراني أو أي نظام آخر ذي علاقة في المملكة.»

  أي أن المحظور هو الاعتراض/الحمل غير المعقول/مخالفة نظام مكافحة جرائم المعلوماتية — والطلبات الحالية قراءة GET منخفضة الحجم لا تعترض التشغيل ولا تفرض حملًا غير معقول.

- **سياسة المحتوى** تقيّد النسخ/النشر/التعديل بقوة:

  > «إن جميع المواد المنشورة على الموقع الإلكتروني لديوان المظالم تخضع لحقوق الملكية الفكرية للديوان... يمنع منعا باتًا إجراء تعديل لأي من محتويات الموقع الإلكتروني للديوان، كما أن المواد والمحتويات والصور في هذا الموقع محمية بموجب حقوق النشر، ولا يجوز للمستخدم استنساخها أو استغلالها أو إنشاء أعمال مشتقة منها بأي طريقة كانت لأغراض تجارية دون الحصول على الموافقة الخطية المسبقة من الديوان.»

  > «إن كل المواد والمعلومات والمحتويات والصور المتوفرة على الموقع الإلكتروني لديوان المظالم توعويّة وغير هادفة للربح، فيسمح فقط للمستخدم الشخصي بالاستفادة من محتوى الموقع وأية معلومات أو صور أو محتويات منشورة عليه، مع ضرورة الإشارة إلى أن موقع ديوان المظالم هو مصدر ذلك المحتوى وتلك المعلومات والصور والمواد.»

  والتذييل: **«جميع الحقوق محفوظة لديوان المظالم ©»**. هذا يعني أن الإسناد وحده قد لا يكفي لإعادة النشر/إعادة الاستضافة التجارية أو المعدّلة، وأن أي أرشفة مستقبلية لملفات PDF كاملة (~14.7MB) أو HTML snapshots أو نصوص معدّلة علنًا محفوفة بمخالفة صريحة دون موافقة كتابية مسبقة.

- **سياسة البيانات المفتوحة** (`UsageGuide`) تجيز إعادة استخدام البيانات المفتوحة بشروط:

  > «يتيح ديوان المظالم لمستخدمي البوابة الاطلاع على البيانات المفتوحة، كما أن لهم الحق في استخدام هذه البيانات على مسؤوليتهم الشخصية... شروط إعادة الاستخدام: يجب على المستخدم عدم تحريف هذه البيانات أو مصدرها. يجب ألا تستخدم هذه البيانات في أغراض سياسية أو لدعم نشاط غير مشروع أو إجرامي... يجب الإشارة إلى مصدر المعلومات التي تم إعادة استخدامها عن طريق وضع رابط البوابة الإلكترونية لديوان المظالم للمحافظة على الملكية الفكرية للبيانات ومصداقيتها وصحة مصدرها. سياسة البيانات المفتوحة مستمدة من سياسات حوكمة البيانات الوطنية الصادر عن الهيئة السعودية للبيانات والذكاء الإصطناعي...»

  وهي تخص البيانات المفتوحة (إحصاءات القضايا/الجلسات) وليست ترخيصًا عامًا لكل محتوى الأخبار واللوائح/التعاميم.

- **سياسة الخصوصية** (`/ConditionsAndPolicies/Pages/default.aspx`) تخص البيانات الشخصية/الكوكيز/حقوق المستخدم ولا تحظر الحصد؛ **اتفاقية مستوى الخدمة** (`/Help/Pages/SLA.aspx`) تخص مستويات الخدمة والخصوصية ولا تحظر الحصد؛ **APIDetails** تشير إلى دليل API البيانات المفتوحة ولا تنشر شروطًا لواجهة SharePoint REST المستخدمة فعليًا.
- **الخلاصة:** لا منع صريح للزحف/الحصد الآلي يجعل الحكم `noncompliant`، لكن سياسة المحتوى تقيّد الاستنساخ/التعديل/الاستخدام غير الشخصي/التجاري دون إذن وتؤكد حقوق النشر؛ لذلك يلزم الإبقاء على link-only/بيانات وصفية وإسناد رسمي وعدم إعادة نشر PDF/HTML/نصوص كاملة دون إذن كتابي.

## Findings

1. **الجرد الكامل:** المضيف المباشر الوحيد `www.bog.gov.sa` (6 `fetch_urls` + 13 رابط discovered + الإدراج + خرائط sitemap)؛ `feeds.json` بلا bog ولا RSS/Atom؛ واجهة SharePoint REST `_api` هي الـendpoint غير HTML الوحيد المستخدم؛ لا `_next/data` ولا Strapi ولا search proxy؛ PDF المجمّع وروابط discovered لا تُجلب آليًا.
2. **robots.txt:** HTTP 200 `text/plain` 126 bytes بأربعة وكلاء؛ `Disallow: /_layouts/` و`/_vti_bin/` و`/_catalogs/` فقط + `Sitemap`؛ لا Crawl-delay. لا مسار مستخدم Disallowed وفق RFC 9309 longest-match. `allowed` لكل المكوّنات.
3. **الشروط:** صفحات السياسات جميعها 200؛ لا منع صريح لـ scraping/crawling/bots؛ سياسة الاستخدام تحظر اعتراض التشغيل/الحمل غير المعقول/مخالفة نظام مكافحة جرائم المعلوماتية؛ سياسة المحتوى تقصر الاستغلال على «المستخدم الشخصي» وتمنع التعديل والاستنساخ التجاري/الأعمال المشتقة دون موافقة خطية مسبقة وتذكر «جميع الحقوق محفوظة»؛ البيانات المفتوحة لها شروط إسناد/عدم تحريف منفصلة؛ لا شروط API منشورة لواجهة SharePoint REST.
4. **سلوك الجالب:** `common.UA` متصفح Chrome/122 مزيف بالكامل، والبروفايل يفرض `User-Agent: Mozilla/5.0`؛ الموقع يستجيب 200 لوكيل وصفي `t3meem-archive/1.0` وcurl، فلا حاجة للتمويه. لا CAPTCHA/login/paywall/WAF bypass ولا ترويسات خفية؛ TLS سليم دون `-k` لكن `insecure_fallback=True` (curl -k) افتراضي؛ لا فحص robots/Crawl-delay برمجيًا.
5. **واجهة SharePoint REST:** `/MediaCenter/news/_api/web/lists/getbytitle('الصفحات')/items` تعيد 200 JSON دون مصادقة/كوكيز وتعمل مع `$top=100`؛ robots يسمح بها لكنها داخلية/غير منشورة كـAPI رسمي بشروط؛ يُفضّل توثيقها/الاكتفاء بـHTML أو طلب إذن، وعدم إضافة `$skip` كثيف أو نقاط search/RSS المحجوبة.
6. **الوتيرة:** 6 مصادر + حتى رابطين discovery لكل دورة، كاش 900s، `retries=1`، timeout 20–35s، معالجة متسلسلة لكل جهة ضمن `ThreadPoolExecutor(12)` على مستوى الجهات، بلا تنزيل PDF؛ منخفضة ومهذبة لكن بلا مهلة/حد معدل لكل مضيف.
7. **حقوق النشر/إعادة النشر:** الأرشيف خالٍ من bog (0 في circulars.json/manual_items.json/arbiter_items.json ولا ملفات bog في assets) والبروفايل link-only؛ لا إعادة نشر قائمة الآن. أي نشر مستقبلي كامل لـPDF/HTML/نص معدّل يتعارض مع سياسة المحتوى ما لم يوجد إذن كتابي؛ يجب الإسناد «ديوان المظالم — www.bog.gov.sa» ورابط المصدر.
8. **خلل WAF مشترك:** نقاط RSS/search غير المستخدمة تعيد HTTP 200 «Request Rejected» بحجم 247 bytes، و`common.is_blocked_page` لا يطابق «Request Rejected»؛ لا أثر حاليًا لأنها غير مستخدمة لكن يجب إصلاحه لتجنب نجاح زائف مستقبلًا.
9. **المجمّعات (GLOBAL/SHARED):** `bog` يظهر في `_data/bawadir_window.json` بـ48 عنصرًا `regulator=bog` (مصادرها `www.bog.gov.sa`)؛ `bawadir_probe.py` يزحف bawadir.io آليًا بـ8 خيوط ويخزن اللقطة، مخالفًا شروط bawadir.io البند 8(b) «scrape, crawl, or use any robot or automated means to access the Service» والبند 8(a) النسخ/إعادة النشر خارج الاستخدام الداخلي والبند 8(c) تدريب نماذج AI. robots الخاص بـ bawadir يسمح بالمسار وبلا Crawl-delay، لكن الشروط تمنع الوصول الآلي. لا يُستخدم هذا لتحديد حكم bog لوجود بروفايل رسمي مباشر، ولا وجود لـ bog في arbiter/rufof.
10. **اتساق الحالة:** `inspection_state.json` (2026-12-22) و`authority_probe.json` و`sweep_log.json` (checked 2026-12-21، لا تعاميم) متسقة ولا تعرض حجبًا؛ لكن `inspection_state` يعكس الفحص قبل إضافة بروفايل REST، و`coverage_audit.py` يعامل `auth:bog` كفحص يدوي بلا جلب شبكي.

## Verdict

**conditional** لـ **bog** — لا يوجد مسار مستخدم محظور في robots.txt (HTTP 200، Disallow على `/_layouts/`, `/_vti_bin/`, `/_catalogs/` فقط، بلا Crawl-delay، وكل المسارات المستخدمة مسموحة وفق RFC 9309 longest-match)، ولا يوجد بند صريح في سياسات الديوان يمنع الحصد/الزحف الآلي، والأرشيف الحالي link-only وخالٍ من أي عنصر أو أصل bog فلا إعادة نشر عامة قائمة. لكن الحكم ليس `compliant` بسبب: (أ) UA مزيف/عام (`common.UA` Chrome/122 و`User-Agent: Mozilla/5.0`) رغم قبول الموقع لوكيل وصفي؛ (ب) غياب فحص robots/Crawl-delay برمجيًا؛ (ج) `insecure_fallback=True` (curl -k) كخطر افتراضي رغم سلامة TLS؛ (د) استخدام واجهة SharePoint REST `_api` داخلية غير مشمولة بشروط API منشورة؛ (هـ) سياسة المحتوى تقيّد الاستخدام بالشخصي وتمنع التعديل/الاستنساخ التجاري/الأعمال المشتقة دون موافقة كتابية وتؤكد «جميع الحقوق محفوظة» ⇒ خطر copyright إن أُعيد نشر PDF/HTML مستقبلًا؛ (و) بند اعتراض التشغيل/الحمل غير المعقول في سياسة الاستخدام يفرض إبقاء الوتيرة منخفضة؛ (ز) مخالفة GLOBAL/SHARED مستقلة في مجمّع بوادر لا تحدد حكم bog. لا يوجد فعل مخالف صريح قائم يوجب `noncompliant`.

## Required changes / Mitigations

**تغييرات مطلوبة:**

- **استبدال UA المزيّف:** إزالة `User-Agent: Mozilla/5.0` من `_data/fetch_profiles/bog.json` وتغيير `common.UA` (Chrome/122) إلى وكيل وصفي مثل `t3meem-archive/1.0 (+رابط/بريد تواصل)` وإزالة حشو `BROWSER_HEADERS` غير الضروري؛ `www.bog.gov.sa` يقبل الوكيل الوصفي وcurl عاديًا (200).
- **إضافة احترام robots/Crawl-delay برمجيًا:** قراءة `robots.txt` وتطبيق RFC 9309 (مطابقة UA + longest-match) و`Crawl-delay` قبل كل طلب في `common.fetch_page` وتعيميمها على `inspect_websites.py` و`verify_site_profile.py` و`probe_authorities.py`؛ المسارات الحالية مسموحة وبلا Crawl-delay لكن يجب ألا يعتمد ذلك على الفحص اليدوي.
- **تعطيل/تقييد `insecure_fallback`:** منع السقوط الصامت إلى `curl -k` لـ`www.bog.gov.sa` لأن TLS يتحقق (`ssl_verify_result=0`، `tls_insecure=false`)، وجعله قرارًا صريحًا لكل مضيف.
- **إبقاء الأرشيف link-only:** عدم تنزيل أو إعادة استضافة ملف PDF المجمّع (~14.7MB) أو PDF/HTML snapshots أو نصوص كاملة/معدّلة علنًا؛ ربط كل سند بالمصدر الرسمي وإسناد «ديوان المظالم — www.bog.gov.sa»، وعدم الإيحاء برعاية رسمية؛ أي نشر كامل/تعديل/تجاري يتطلب موافقة كتابية مسبقة وفق سياسة المحتوى.
- **ضبط واجهة SharePoint REST:** توثيق أن `_api/web/lists/getbytitle('الصفحات')/items` واجهة SharePoint عامة غير مصادقة وليست API معلنة بشروط، أو الانتقال إلى صفحة HTML الرسمية؛ عدم إضافة نقاط search/RSS المحجوبة ولا سحب `$skip` كثيف آلي؛ الاكتفاء بـ`$top=100`.
- **إضافة مهلة/حد معدل لكل مضيف:** إبقاء 6 مصادر + حتى رابطي discovery لكل دورة، كاش 900s، `retries=1`، timeout 20–35s، وعدم تنزيل PDF آليًا.
- **إصلاح `is_blocked_page`** لاكتشاف «Request Rejected» وتواقيع WAF المشابهة (247/244/6605 bytes مع HTTP 200) ومنع اعتبارها نجاحًا/حالة صحية.
- **GLOBAL/SHARED (bawadir):** إيقاف `bawadir_probe.py` أو الحصول على إذن كتابي من bawadir.io قبل الزحف الآلي، وعدم نسخ/إعادة نشر اللقطة خارج الاستخدام الداخلي وعدم استخدامها لتدريب نماذج AI؛ يُعالج في تدقيق المجمّع ولا يغيّر حكم bog.

**تخفيفات حالية:**

- البروفايل link-only والأرشيف خالٍ تمامًا من bog (0 عناصر/أصول) فلا إعادة استضافة PDF/HTML/نصوص قائمة.
- الوتيرة منخفضة (6 `fetch_urls` + حتى رابطي discovery، كاش 900s، `retries=1`، timeout 20–35s، معالجة متسلسلة لموارد الجهة، ولا تنزيل PDF عبر `EXCLUDE_EXT`).
- TLS متحقق عادي دون `-k` (`ssl_verify_result=0`)، وطلبات GET عامة بلا CAPTCHA/login/paywall/WAF bypass أو ترويسات خفية.
- robots الحالي يسمح بكل المسارات المستخدمة وبلا Crawl-delay؛ يُعاد فحصه يدويًا دوريًا لحين إضافة الفحص البرمجي.
- عند أي استخدام مستقبلي للبيانات المفتوحة: الالتزام بشروط `UsageGuide` (عدم التحريف، عدم الاستخدام السياسي/غير المشروع، الإشارة إلى رابط البوابة).
- عند أي إدراج مستقبلي: إسناد «ديوان المظالم — www.bog.gov.sa» ورابط المصدر الرسمي وعدم التعديل/الاستخدام التجاري دون إذن.

## Evidence quotes

```text
# https://www.bog.gov.sa/robots.txt (live 2026-12-26, HTTP 200 text/plain 126 bytes, ssl_verify_result=0)
User-agent: *
Disallow: /_layouts/
Disallow: /_vti_bin/
Disallow: /_catalogs/
Sitemap: https://www.bog.gov.sa/sitemap.xml
# Tested UAs: t3meem-archive/1.0, Mozilla/5.0, Chrome/122 (common.UA), curl/8.5.0 -> identical 200.
# No Crawl-delay. No in-use path starts with /_layouts/, /_vti_bin/, or /_catalogs/.
```

```text
# https://www.bog.gov.sa/ConditionsAndPolicies/Pages/safe-use-policy.aspx (HTTP 200, 262,626 bytes)
جميع المعلومات المقدمة على هذا الموقع الإلكتروني مملوكة ومحدثة من قبل ديوان المظالم، ويخضع دخولك أو استخدامك
لهذا الموقع لبنود وشروط الاستخدام وللأنظمة المتبعة في المملكة العربية السعودية...
باستخدامك للموقع الإلكتروني لديوان المظالم، تقرّ بالامتناع عما يلي:
... استخدام أي وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح.
القيام بأي إجراء يفرض حملًا غير معقول أو كبير بصورة غير مناسبة على البنية التحتية للموقع الإلكتروني لديوان المظالم.
كل ما يعد مخالفة لنظام مكافحة جرائم المعلوماتية، أو قواعد وضوابط الأمن السيبراني أو أي نظام آخر ذي علاقة في المملكة.
# لا توجد عبارة scraping/crawling/bots/data mining في النص.
```

```text
# https://www.bog.gov.sa/ConditionsAndPolicies/Pages/content-policy.aspx (HTTP 200, 263,533 bytes)
إن جميع المواد المنشورة على الموقع الإلكتروني لديوان المظالم تخضع لحقوق الملكية الفكرية للديوان...
يمنع منعا باتًا إجراء تعديل لأي من محتويات الموقع الإلكتروني للديوان، كما أن المواد والمحتويات والصور
في هذا الموقع محمية بموجب حقوق النشر، ولا يجوز للمستخدم استنساخها أو استغلالها أو إنشاء أعمال مشتقة
منها بأي طريقة كانت لأغراض تجارية دون الحصول على الموافقة الخطية المسبقة من الديوان.
...
إن كل المواد والمعلومات والمحتويات والصور المتوفرة على الموقع الإلكتروني لديوان المظالم توعويّة وغير
هادفة للربح، فيسمح فقط للمستخدم الشخصي بالاستفادة من محتوى الموقع وأية معلومات أو صور أو محتويات
منشورة عليه، مع ضرورة الإشارة إلى أن موقع ديوان المظالم هو مصدر ذلك المحتوى وتلك المعلومات والصور والمواد.
# Footer: جميع الحقوق محفوظة لديوان المظالم ©
```

```text
# https://www.bog.gov.sa/EServices/OpenData/Pages/UsageGuide.aspx (HTTP 200, 217,367 bytes)
مستخدمو البيانات المفتوحة: يتيح ديوان المظالم لمستخدمي البوابة الاطلاع على البيانات المفتوحة، كما أن لهم
الحق في استخدام هذه البيانات على مسؤوليتهم الشخصية...
شروط إعادة الاستخدام: يجب على المستخدم عدم تحريف هذه البيانات أو مصدرها. يجب ألا تستخدم هذه البيانات
في أغراض سياسية أو لدعم نشاط غير مشروع أو إجرامي... يجب الإشارة إلى مصدر المعلومات التي تم إعادة
استخدامها عن طريق وضع رابط البوابة الإلكترونية لديوان المظالم للمحافظة على الملكية الفكرية للبيانات
ومصداقيتها وصحة مصدرها. سياسة البيانات المفتوحة مستمدة من سياسات حوكمة البيانات الوطنية...
```

```text
# https://www.bog.gov.sa/ConditionsAndPolicies/Pages/default.aspx (HTTP 200, 274,098 bytes)
سياسة الخصوصية ... نحن نحترم خصوصيتك ونلتزم بحمايتها... جميع الحقوق محفوظة لديوان المظالم ©
# https://www.bog.gov.sa/Help/Pages/SLA.aspx (HTTP 200, 246,126 bytes)
اتفاقية مستوى الخدمة ... الخصوصية وسرية المعلومات... يعتبر استخدامك لخدمات الديوان اطلاعك وموافقتك...
# https://www.bog.gov.sa/EServices/OpenData/Pages/APIDetails.aspx (HTTP 200, 214,690 bytes)
لقد قمنا بنشر خدمة البيانات المفتوحة ك API ... برجاء اتباع الخطوات فى الدليل التالي
```

```text
# Live profile endpoints (2026-12-26, UA Mozilla/5.0 + Accept: application/json;odata=verbose)
REST /MediaCenter/news/_api/web/lists/getbytitle('الصفحات')/items?...&$top=100
  -> HTTP 200 application/json;odata=verbose;charset=utf-8 163,907 bytes
  d.results[0]: Title="ديوان المظالم يختتم ورشة عمل لتطوير الخدمات الذكية للمستفيدين",
                 ArticleStartDate="2026-12-23T21:00:00Z",
                 File.ServerRelativeUrl="/MediaCenter/news/Pages/Smart.aspx" (100 results)
/MediaCenter/news/Pages/default.aspx                                   -> 200 text/html 230,464 bytes
/knowledge-center/JudicialSystems/Regulations/Pages/default.aspx       -> 200 text/html 221,507 bytes
/AdministrativeJusticeCouncil/RulesAndRegulations/Pages/default.aspx   -> 200 text/html 218,108 bytes
/knowledge-center/JudicialSystems/Pages/JudicalSystems.aspx            -> 200 text/html 218,569 bytes
/MediaCenter/Ads/MoveableItems/Pages/default.aspx                      -> 200 text/html 221,964 bytes
https://www.bog.gov.sa/ -> 302 -> /Pages/default.aspx                  -> 200 text/html 350,144 bytes
# TLS: ssl_verify_result=0, remote_ip=66.9.137.142 (no -k needed)
# sitemap.xml 200 text/xml 355 bytes; sitemap0.xml 200 80,329 (500 loc); sitemap_mobile0.xml 200 91,893 (500 loc)
```

```text
# Unused auxiliary endpoints (not in profile/scripts)
/MediaCenter/news/_layouts/15/RssFeed.aspx?List=... -> HTTP 200 text/html 247 bytes "Request Rejected"
/_api/search/query?querytext='تعميم'                  -> HTTP 200 text/html 247 bytes "Request Rejected"
/_layouts/15/feed.aspx?xsl=1&web=...                  -> HTTP 400 0 bytes
# common.is_blocked_page does not include "Request Rejected".
```

```text
# Scraper behaviour (code)
common.py: UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36'
common.py: insecure_fallback: bool = True, retries: int = 1, cache TTL 900s
_data/fetch_profiles/bog.json headers = ["Accept: application/json;odata=verbose", "User-Agent: Mozilla/5.0"]
inspect_websites.py: follow=2, ThreadPoolExecutor(12); verify_site_profile.py: force=True for profile sources
grep robots/Crawl-delay in t3meem-expand scripts -> no programmatic robots.txt handling
# No CAPTCHA/login/paywall/WAF bypass or hidden headers; GET only; PDF excluded by EXCLUDE_EXT.
```

```text
# Archive / attribution state
_data/circulars.json: 0 bog items (50 total)
_data/manual_items.json: 0 bog items (29 total)
_data/arbiter_items.json: 0 bog items (21 total)
_data/watch_state.json: no bog (rufof)
git ls-tree -r HEAD assets | grep -i bog -> no bog assets tracked
_data/inspection_state.json bog (2026-12-22): status=ok, http_status=200, bytes=348749, tls_insecure=false, 3 pages
_data/authority_probe.json bog: ok=true, http_status=200, size=348749, title="بوابة ديوان المظالم", hints=["api-hint"]
```

```text
# https://bawadir.io/en/terms (HTTP 200, 23,919 bytes)
8. Acceptable use You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content
other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the
Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any
access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.
# _data/bawadir_window.json: 48 items with regulator=bog (Press Release/Unclassified/Public Consultation,
# 2026-09-22..2026-12-20, sources all www.bog.gov.sa). GLOBAL/SHARED, does not set bog verdict.
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id bog
```
