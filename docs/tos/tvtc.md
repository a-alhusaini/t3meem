# تدقيق شروط الاستخدام وrobots — المؤسسة العامة للتدريب التقني والمهني (`tvtc`)

**الجهة:** المؤسسة العامة للتدريب التقني والمهني (TVTC) — `id=tvtc`
**تاريخ التدقيق:** 2026-12-26 (فحص حي عبر curl/Python)
**الحكم:** `conditional`

## Approach

فُحص الموقع الرسمي `https://tvtc.gov.sa` (المضيف الحي الوحيد المستخدم؛ `www.tvtc.gov.sa` لا يُحلّ في DNS) وكل ما يلمسه من ملفات وسكربتات:

- `_data/authorities.json`: مدخل `tvtc` بالطريقة `manual`، `listing=https://tvtc.gov.sa/ar`، `bawadir_id=tvtc`، وملاحظة الإضافة من مقارنة بوادر (78 جهة).
- `_data/fetch_profiles/tvtc.json` و`docs/fetch/tvtc.md`: الاستراتيجية `json-api`. المصدر الأساسي واجهة SharePoint REST الرسمية لمجلد المستندات في الإدارة العامة للموارد البشرية:
  `GET https://tvtc.gov.sa/ar/Departments/tvtcdepartments/hr/_api/web/GetFolderByServerRelativeUrl(%27%2Far%2FDepartments%2Ftvtcdepartments%2Fhr%2FDocuments%27)/files`
  بترويسة `Accept: application/json;odata=nometadata` → HTTP 200، 94,171 بايت، JSON `value` بطول **73** (72 PDF + 1 DOCX)، بلا `odata.nextLink`. بدون `Accept` يعيد Atom XML بحجم 656,940 بايت. المصدران الثانويان:
  `https://tvtc.gov.sa/ar/Departments/tvtcdepartments/hr/Pages/Regulations.aspx` (HTTP 200، 132,670 بايت، `WPQ1ListData` 30 صفًا/صفحة مع `NextHref`) و
  `https://tvtc.gov.sa/ar/MediaCenter/Elan/Pages/default.aspx` (HTTP 200، 81,305 بايت).
  البروفايل يوثّق أيضًا 8 روابط عينات PDF ضمن `discovered.circular_urls` وأصلها 72 PDF + docx تحت `/ar/Departments/tvtcdepartments/hr/Documents/`؛ عينة حية أعادت HTTP 200، 96,674 بايت، `application/pdf`، `%PDF-1.7`.
- `_data/feeds.json`: لا يحتوي أي خلاصة لـ `tvtc`. `_data/authority_probe.json` سجّل خطأً إيجابيًا `feeds=[https://tvtc.gov.sa/ar/ContactUS/Pages/SiteMap.aspx]` وهو خريطة HTML وليست RSS/Atom.
- السكربتات التي تلمس الموقع: `common.py` (طبقة HTTP/UA/كاش/TLS)، `inspect_websites.py` (يستخدم البروفايل ويستدعيه `monitor.py` و`ci.sh` و`.github/workflows/t3meem.yml` يوميًا)، `verify_site_profile.py` (الإثبات الحي لمصادر البروفايل)، `probe_authorities.py` (يجلب الإدراج `/ar` فقط)، `monitor.py`، `coverage_audit.py` (يقرأ الحالة المحلية/سجل sweep/bawadir ولا يجلب tvtc.gov.sa مباشرة). لا يوجد سكربت حاصد مخصص لـ TVTC ولا مدخل في `_data/circulars.json` أو `_data/manual_items.json` أو `_data/arbiter_items.json`، ولا مجلد `assets/` في المستودع.
- لا RSS/Atom ولا sitemap ولا `_next/data` ولا Strapi ولا search proxy ولا SharePoint `_api` ثانٍ مستخدم. فحوص غير مستخدمة: `/_api/search/query` يعيد 403؛ `$select/$filter` على items تعيد 403؛ `/ar/rss` و`/en/rss` يعيدان 200 لكنهما قالب 404 HTML بحجم 1,403 بايت وليست خلاصة؛ `/ar/Documents/sitemap_ar-V3.xml` يعيد 200 و133 رابطًا لا يسرد التعاميم/PDF؛ `/ar/MediaCenter/Circulars/Pages/default.aspx` يعيد 200 لكنه فارغ («لا يوجد بيانــات»).

## Robots.txt

- `GET https://tvtc.gov.sa/robots.txt` (بوكيل `common.UA` = Chrome/122) يعيد **HTTP/1.1 404 NOT FOUND**، 640 بايت `text/html`: صفحة SharePoint «File Not Found» بوسم `<meta name="Robots" content="NOINDEX">` وتحويل JS إلى `/Pages/PageNotFoundError.aspx?requestUrl=https://tvtc.gov.sa/robots.txt`. لا توجد قواعد `Allow`/`Disallow` ولا `Crawl-delay`.
- وفق **RFC 9309 §2.3.1.3** فإن استجابة 4xx تعني تعذّر الوصول إلى `robots.txt` وبالتالي يجوز الزحف إلى كل المسارات دون قيود robots. لا يوجد أي مسار مستخدم Disallowed، و`crawl_delay_seconds = null`.
- المضيف الوحيد المستخدم هو `tvtc.gov.sa`؛ `www.tvtc.gov.sa` يفشل في DNS (curl exit 6) وغير مستخدم.
- ملاحظة سلوكية: `common.py` و`inspect_websites.py` و`verify_site_profile.py` و`probe_authorities.py` لا تقرأ `robots.txt` ولا تطبق RFC 9309/Crawl-delay برمجيًا (بحث شامل في السكربتات لا يجد `robots`/`Crawl-delay` خارج `verify_tos_profile.py`). لا يسبب ذلك انتهاكًا حاليًا لأن robots مفقود (404)، لكنه خطر مستقبلي.

## Terms of Service

الصفحات الرسمية المرتبطة في تذييل الرئيسية/صفحة السياسات (كلها HTTP 200 في 2026-12-26):

- **شروط الاستخدام** `https://tvtc.gov.sa/ar/Pages/TermsCondition.aspx` (78,475 بايت، آخر تحديث 19/08/2026) و`https://tvtc.gov.sa/en/Pages/TermsCondition.aspx` (76,415 بايت). تنص على أن المستخدم يقر بالامتناع عن:
  - «توفير أو تحميل ملفات تحتوى على برمجيات أو مواد أو بيانات أو معلومات أخرى ليست مملوكة لك أو لا تملك ترخيصاً بشأنها.» (الإنجليزية: «Upload or download files containing software, materials, data or other information that you do not own or have license to use.»)
  - «استخدام أي وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لبوابة المؤسسة العامة للتدريب التقني والمهني.»
  - «القيام بأي إجراء يفرض حملاً غير معقول أو كبير بصورة غير مناسبة على البنية التحتية لبوابة المؤسسة العامة للتدريب التقني والمهني.»
  - **لا يوجد بند صريح يحظر scraping/crawling/bots/automated access بالاسم.** لكن بند الحمل غير المعقول يفرض وتيرة مهذبة، وبند الملفات غير المرخّصة يثير حذر حقوق النشر عند تنزيل/إعادة نشر PDF.
- **سياسة البيانات المفتوحة** `https://tvtc.gov.sa/ar/OpenData/Pages/OpenDataHome.aspx` (96,829 بايت) فيها «شروط الاستخدام»: «إن هذه البيانات المفتوحة وما تحتويها من بيانات هي متاحة للاستخدام...»، «يجب عند استخدام هذه البيانات عدم تحريفها أو تحريف مصدرها»، و«يجب الإشارة إلى مصدر البيانات (المؤسسة العامة للتدريب التقني والمهني) عند استخدامها... ويمكن الإشارة إلى المصدر عن طريق توضيح الرابط لبوابة المؤسسة العامة للتدريب التقني والمهني». صفحة `default.aspx` (81,694 بايت) تصف البيانات المفتوحة بأنها «مقروءة آلياً- تكون متاحة للعموم مجاناً ودون قيود ويمكن لأي فرد أو جهة عامة أو خاصة استخدامها أو مشاركتها». هذه السياسة تخص مجموعات البيانات المفتوحة (CSV/XLS/JSON/XML) وليست ترخيصًا صريحًا لتعاميم PDF.
- **واجهات API** `https://tvtc.gov.sa/ar/OpenData/Pages/OpenDataAPIs.aspx` (82,654 بايت) تذكر واجهة Open Data واحدة (إحصائيات خريجي الكليات التقنية على `tvtcmws.tvtc.gov.sa`) ولا توثق SharePoint REST `/_api` للمجلدات ولا تضع شروط API منفصلة.
- **إخلاء المسؤولية** `https://tvtc.gov.sa/ar/Pages/Disclaimer.aspx` (81,545 بايت): «تقع مسؤولية الاستخدام، والتصفح، وتحميل المواد، وتقديم المعلومات، وكافة السلوكيات التي تصدر منك تجاه هذا الموقع على عاتق مسؤوليتك الشخصية» — لا منع للحصد.
- **سياسة الخصوصية** `https://tvtc.gov.sa/ar/Pages/PrivacyPolicy.aspx` (130,774 بايت، الإصدار 2.0، 23 يناير 2025) تتناول البيانات الشخصية وملفات تعريف الارتباط ولا تحظر الحصد الآلي.
- فُحصت أيضًا `سياسة حرية المعلومات` (`/ar/FOI/Pages/default.aspx`) و`اتفاقية مستوى تقديم الخدمة` (`/ar/Pages/SLA.aspx`) و`السياسات الأمنية` (`/ar/Departments/tvtcdepartments/CyberSecurity/Pages/policy.aspx`)؛ لا يوجد فيها منع صريح للزحف الآلي.
- **لا توجد صفحة شروط API منفصلة** ولا ترخيص إعادة نشر صريح للتعاميم.

## Findings

1. **الجرد:** المضيف المستخدم `tvtc.gov.sa` فقط. الـendpoints المستخدمة: REST JSON للمجلد، صفحتا HTML (Regulations.aspx وElan.aspx)، روابط PDFs تحت `/ar/Departments/tvtcdepartments/hr/Documents/` (8 عينات في البروفايل)، وصفحة الإدراج `https://tvtc.gov.sa/ar` (تحوّل إلى `/ar/Pages/default1.aspx`). الصفحات المكتشفة سابقًا في `inspection_state`: Elan وNews. لا `feeds.json` ولا RSS/sitemap/API آخر.
2. **robots.txt:** HTTP 404 (SharePoint File Not Found، 640 بايت)؛ RFC 9309 4xx = بلا قيود، لا Disallow ولا Crawl-delay؛ لا مسار مستخدم محظور. لا يوجد أي مكوّن `robots=disallowed`.
3. **الشروط:** لا منع صريح للوصول الآلي؛ توجد بنود تمنع اعتراض التشغيل الصحيح وفرض حمل غير معقول، وبند الملفات غير المرخّصة؛ سياسة البيانات المفتوحة تشترط الإسناد وعدم التحريف.
4. **السلوك الفعلي:** `common.UA` متصفح Chrome/122 مزيف مع `BROWSER_HEADERS` محاكية؛ لا قراءة robots/Crawl-delay؛ `insecure_fallback=True` يسقط صامتًا إلى `curl -k` عند أخطاء TLS لكنه **لم يُستخدم حيًا** لـ TVTC (فحص TLS صارم دون `-k`: `ssl_verify_result=0`، `remote_ip=132.220.26.128`، `tls_insecure=false`). لا CAPTCHA/login/paywall/WAF bypass ولا ترويسات سرية. ترويسة `Accept: application/json;odata=nometadata` تفاوض محتوى قياسي. REST endpoint قياسي رسمي من SharePoint يعمل مجهولًا (HTTP 200)، لكنه غير مذكور في صفحة Open Data APIs ولا توجد له شروط API منشورة. الوتيرة مهذبة: 3 مصادر بروفايل فقط لكل دورة، REST واحد يعيد 73 عنصرًا، بلا تنزيل PDF تلقائي، كاش 900 ثانية، `retries=1`، وحد أقصى صفحتين مكتشفتين في `inspect_websites.py`؛ لكن لا حد معدل لكل مضيف مع `ThreadPoolExecutor(12)` في `inspect_websites.py` و`ThreadPoolExecutor(8)` في `probe_authorities.py`.
5. **حقوق النشر/إعادة النشر:** الأرشيف العام **لا يعيد استضافة أي PDF أو HTML لـ TVTC حاليًا** (0 عناصر tvtc في `circulars.json`/`manual_items.json`/`arbiter_items.json`، ولا مجلد `assets/`). `index.html` يعرض لكل عنصر رابط «المصدر الرسمي» والنسخة المحلية إن وجدت؛ أي إضافة مستقبلية عبر التدفق اليدوي تحفظ الأصل محليًا تحت `assets/` مما يعني إعادة استضافة PDF كامل — خطر يتطلب إذنًا أو الاكتفاء بالوصف/المقتطف والرابط.
6. **بوادر GLOBAL/SHARED:** TVTC يظهر في `_data/bawadir_window.json` بـ22 إصدارًا داخل النافذة (2026-09-21..2026-12-22) كلها Press Release/other ومستبعدة في تغطية `auth:tvtc` (candidates=1 excluded=1 gaps=0)؛ رابط جهة `https://bawadir.io/en/regulators/tvtc?from=2026-09-21&to=2026-12-22&sort=newest` يعيد HTTP 200 و47,463 بايت مع 22 رابط `/en/instruments/tvtc-*`. `bawadir_probe.py` يخالف البند 8(b) من شروط بوادر (`scrape, crawl, or use any robot or automated means to access the Service`) ولقطة `bawadir_window.json` المنشورة تخالف البند 8(a)؛ هذه مسجلة في تدقيق `id=bawadir` (noncompliant) ولا تُستخدم لتحديد حكم `tvtc` لأن `id=tvtc` ليس arbiter/bawadir/rufof وللجهة فاحص رسمي مباشر وليس اعتمادًا حصريًا على المجمّع.
7. **حالة محفوظة:** `_data/inspection_state.json` لـ tvtc (2026-12-22، status=ok، 3 صفحات، tls_insecure=false، new=[])، `authority_probe.json` (ok=true، 200، capability=page-no-circ، feeds خطأ إيجابي SiteMap.aspx)، `sweep_log.authorities.tvtc` (2026-12-22: 22 إصدارًا other×22) متسقة مع الفحص الحي.

## Verdict

**`conditional`** — لا يوجد تعارض مع robots.txt (404 بلا قواعد، لا مسار Disallowed) ولا منع صريح للزحف الآلي في الشروط الرسمية، والسلوك الحالي مهذب ولا يعيد نشر أي PDF/HTML لـ TVTC. لكن المخاطر قابلة للمعالجة وتبرر `conditional`: User-Agent مزيف (Chrome/122)، غياب فحص robots/Crawl-delay برمجيًا، وجود `insecure_fallback` إلى `curl -k` (غير مستخدم هنا)، استخدام SharePoint REST `/_api` غير الموثق كواجهة عامة، وبند حقوق/ترخيص الملفات مع غياب ترخيص إعادة نشر للتعاميم. لا يُرفع الحكم إلى `noncompliant` لأن المخالفات المذكورة في بوادر (بند 8(b)) GLOBAL/SHARED ومسجلة في تدقيق `bawadir` ولا تُستخدم لحكم `tvtc`.

## Required changes / Mitigations

**تغييرات مطلوبة (recommended before any expansion):**

1. استبدال `common.UA` المزيف (Chrome/122) بمعرّف وصفي مثل `t3meem-archive/1.0 (+URL/contact)` عبر `common.py` أو ترويسة UA خاصة بالبروفايل.
2. إضافة قراءة `robots.txt` وكاش وتطبيق RFC 9309 (مطابقة UA + longest-match + wildcards) واحترام `Crawl-delay` برمجيًا في `common.fetch_page` قبل الطلبات، وتخطي/تسجيل أي مسار Disallowed في `inspect_websites.py` و`verify_site_profile.py` و`probe_authorities.py`.
3. تعطيل `insecure_fallback` افتراضيًا أو حصره باستثناء موثق لكل جهة؛ TVTC لا يحتاجه (`ssl_verify_result=0`).
4. عدم تنزيل/إعادة استضافة ملفات PDF الكاملة أو لقطات HTML الكاملة لتعاميم TVTC علنًا دون إذن كتابي أو ترخيص؛ الاكتفاء ببيانات وصفية ومقتطفات قصيرة وروابط رسمية مع إسناد صريح «المؤسسة العامة للتدريب التقني والمهني (TVTC)» وعدم التحريف أو الإيحاء برعاية رسمية؛ وطلب إذن قبل أي أرشفة جماعية للـ72 PDF.
5. إضافة حد معدل/تأخير مهذب لكل مضيف ومنع الطلبات المتزامنة لنفس المضيف في `inspect_websites.py`/`probe_authorities.py`/`verify_site_profile.py`، وعدم جلب `SiteMap.aspx` كخلاصة عند `--update-feeds`، والاكتفاء بمصادر البروفايل الثلاثة.
6. **GLOBAL/SHARED (بوادر):** إيقاف `bawadir_probe.py` أو الحصول على إذن كتابي من `bawadir.io`، وعدم نسخ/إعادة نشر محتوى بوادر أو لقطة `bawadir_window.json` خارج الاستخدام الداخلي؛ مسجّل في تدقيق `id=bawadir` ولا يغيّر حكم `tvtc`.

**تخفيفات قائمة:**

- الإبقاء على الحجم المنخفض: 3 مصادر بروفايل فقط لكل دورة، REST واحد يعيد 73 عنصرًا، بلا تنزيل PDF تلقائي، كاش 900s، `retries=1`، وحد أقصى صفحتين مكتشفتين.
- الإبقاء على الإسناد الرسمي «المؤسسة العامة للتدريب التقني والمهني (TVTC)» ورابط المصدر الرسمي على `tvtc.gov.sa` في كل عنصر مستقبلي، وعدم الإيحاء بأن الأرشيف جهة رسمية أو مرخّص.
- إجراء فحص TLS صارم دون `-k` في كل تحقق حي وتوثيق أي فشل TLS بدل تجاوزه.
- الاكتفاء بالمسارات العلنية المذكورة وعدم استدعاء `/_api/search/query` (403) أو واجهات إدارية أو search proxies أو `_next/data`/Strapi.
- إبقاء الأرشيف خاليًا من إعادة استضافة PDF/HTML لـ TVTC، وإعادة فحص robots والشروط وسياسة البيانات المفتوحة دوريًا (آخر تدقيق 2026-12-26).

## Evidence quotes

- **robots.txt:** `https://tvtc.gov.sa/robots.txt` → HTTP/1.1 404 NOT FOUND، 640 بايت `text/html`، SharePoint «File Not Found» + `<meta name="Robots" content="NOINDEX">` وتحويل إلى `PageNotFoundError.aspx?requestUrl=https://tvtc.gov.sa/robots.txt`؛ لا Allow/Disallow/Crawl-delay. RFC 9309 4xx = بلا قيود.
- **شروط الاستخدام:** `https://tvtc.gov.sa/ar/Pages/TermsCondition.aspx` (HTTP 200، 78,475 بايت) →
  «باستخدامك لبوابة المؤسسة العامة للتدريب التقني والمهني، تقر بالامتناع عما يلي: توفير أو تحميل ملفات تحتوى على برمجيات أو مواد أو بيانات أو معلومات أخرى ليست مملوكة لك أو لا تملك ترخيصاً بشأنها.»
  «استخدام أي وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لبوابة المؤسسة العامة للتدريب التقني والمهني.»
  «القيام بأي إجراء يفرض حملاً غير معقول أو كبير بصورة غير مناسبة على البنية التحتية لبوابة المؤسسة العامة للتدريب التقني والمهني.»
- **النسخة الإنجليزية:** `https://tvtc.gov.sa/en/Pages/TermsCondition.aspx` (HTTP 200، 76,415 بايت) →
  «Upload or download files containing software, materials, data or other information that you do not own or have license to use.»
  «Use any means, program or procedure to interfere with, or try to interfere with, the correct operation of the TVTC Portal.»
  «Take any action that imposes an unreasonable or disproportionately large load on the infrastructure of the TVTC Portal.»
- **سياسة البيانات المفتوحة:** `https://tvtc.gov.sa/ar/OpenData/Pages/OpenDataHome.aspx` (HTTP 200، 96,829 بايت) →
  «شروط الاستخدام: إن هذه البيانات المفتوحة وما تحتويها من بيانات هي متاحة للاستخدام، ويخضع دخولك واستخدامك لها لبنود وشروط الاستخدام هذه، كما تخضع لمقتضيات جميع الأنظمة والقوانين المعمول بها في المملكة.»
  «يجب عند استخدام هذه البيانات عدم تحريفها أو تحريف مصدرها.»
  «يجب الإشارة إلى مصدر البيانات (المؤسسة العامة للتدريب التقني والمهني) عند استخدامها للمحافظة على ملكية المؤسسة للبيانات وعلى مصداقيتها وصحة مصدرها، ويمكن الإشارة إلى المصدر عن طريق توضيح الرابط لبوابة المؤسسة العامة للتدريب التقني والمهني.»
- **البيانات المفتوحة:** `https://tvtc.gov.sa/ar/OpenData/Pages/default.aspx` (HTTP 200، 81,694 بايت) →
  «البيانات المفتوحة هي مجموعة محددة من المعلومات العامة - مقروءة آلياً- تكون متاحة للعموم مجاناً ودون قيود ويمكن لأي فرد أو جهة عامة أو خاصة استخدامها أو مشاركتها»
- **إخلاء المسؤولية:** `https://tvtc.gov.sa/ar/Pages/Disclaimer.aspx` (HTTP 200، 81,545 بايت) →
  «تقع مسؤولية الاستخدام، والتصفح، وتحميل المواد، وتقديم المعلومات، وكافة السلوكيات التي تصدر منك تجاه هذا الموقع على عاتق مسؤوليتك الشخصية.»
- **REST API:** `https://tvtc.gov.sa/ar/Departments/tvtcdepartments/hr/_api/web/GetFolderByServerRelativeUrl(%27%2Far%2FDepartments%2Ftvtcdepartments%2Fhr%2FDocuments%27)/files` →
  HTTP 200، 94,171 بايت `application/json;odata=nometadata`، `value` بطول 73 (72 PDF + 1 DOCX)، بلا `odata.nextLink`؛ بدون Accept → Atom XML 656,940 بايت.
- **صفحة التعاميم:** `https://tvtc.gov.sa/ar/Departments/tvtcdepartments/hr/Pages/Regulations.aspx` → HTTP 200، 132,670 بايت، `WPQ1ListData` 30 صفًا/صفحة مع `NextHref`.
- **عينة PDF:** `https://tvtc.gov.sa/ar/Departments/tvtcdepartments/hr/Documents/%D8%A7%D9%84%D8%AD%D9%81%D8%A7%D8%B8%20%D8%B9%D9%84%D9%89%20%D8%B3%D8%B1%D9%8A%D8%A9%20%D8%AA%D8%AF%D8%A7%D9%88%D9%84%20%D8%A7%D9%84%D9%88%D8%AB%D8%A7%D8%A6%D9%82%20%D8%A7%D9%84%D8%B1%D8%B3%D9%85%D9%8A%D8%A9.pdf` → HTTP 200، 96,674 بايت، `application/pdf`، `%PDF-1.7`.
- **TLS:** `https://tvtc.gov.sa/ar/Pages/TermsCondition.aspx` دون `-k` → HTTP 200، `ssl_verify_result=0`، `remote_ip=132.220.26.128`.
- **بوادر (GLOBAL/SHARED):** `https://bawadir.io/en/terms` (HTTP 200، 23,919 بايت) →
  «8. Acceptable use You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.»
  `https://bawadir.io/robots.txt` (HTTP 200، 4,099 بايت) يسمح بمسارات `/en/regulators*` المستخدمة ولا Crawl-delay.

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id tvtc
```
