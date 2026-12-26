# ToS & robots audit — ssa (الهيئة السعودية للفضاء)

- **id:** `ssa`
- **authority:** الهيئة السعودية للفضاء (الموقع يسمي نفسه «وكالة الفضاء السعودية»)
- **listing:** https://ssa.gov.sa/
- **audited:** 2026-12-26
- **verdict:** **noncompliant** (robots.txt يسمح بكل المسارات المستخدمة ولا Crawl-delay، لكن الشروط والأحكام الرسمية تحظر صراحةً نسخ/حفظ/إعادة استخدام أي جزء من الموقع أو محتواه «في أي موقع آخر أو في أي نظام إلكتروني عام أو خاص لاستخلاص البيانات أو إعادة نشرها دون موافقة خطية مسبقة»، والجالب النشط يجلب واجهات APIGW ويستخلص/يخزن محتواها دون إذن؛ إضافة إلى UA مزيف وcurl -k فعلي وغياب فحص robots برمجيًا)

## Approach

راجعنا `_data/fetch_profiles/ssa.json`، `docs/fetch/ssa.md`، مدخل `ssa` في `_data/authorities.json` (method=manual، listing=https://ssa.gov.sa/، notes «تعاميم أنشطة الفضاء»)، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، `_data/feeds.json` (لا مدخل لـ ssa)، `_data/authority_probe.json`، `_data/inspection_state.json`، `_data/sweep_log.json`، `_data/coverage.json`، `_data/coverage_summary.json`، `_data/bawadir_window.json`، `_data/arbiter_items.json`، `_data/watch_state.json`، و`_data/circulars.json` و`_data/manual_items.json`، إضافةً إلى السكربتات المشتركة: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، و`probe_authorities.py`. لم يُعدَّل أي سكربت أو بروفايل أو ملف مصدر.

**جرد المصادر الحية (المضيف الأساسي ssa.gov.sa):**

- `fetch_urls` الستة في البروفايل:
  - `GET https://ssa.gov.sa/APIGW/ar/api/HomepageSections/GetHomepageSections` → HTTP 200 `application/json; charset=utf-8` 19,830 byte (21 رابطًا مستخرجًا، json_ok=true).
  - `https://ssa.gov.sa/APIGW/ar/api/NewsSearch/GetNews` → GET HTTP 405 `text/plain` 536 byte؛ POST بالحمولة الموثقة `{"filtrationCriteria":{"dateFrom":null,"dateTo":null,"IsAscending":false},"pageSize":50,"pageIndex":0}` → HTTP 200 `application/json` 597,965 byte (بحقول title/url/date/brief/description HTML).
  - `https://ssa.gov.sa/APIGW/ar/api/Search` → GET HTTP 405؛ POST `{"filtrationCriteria":{"searchTerms":"تعميم"},"pageSize":20,"pageIndex":0}` → HTTP 200 JSON 226 byte وtotalCount=0.
  - `https://ssa.gov.sa/APIGW/ar/api/SpaceGovernance/GetSpaceGovernancePage` → GET HTTP 405؛ POST `{"ContentPath":"/space-governance/","PageSize":10,"FirstPageSize":10,"PageIndex":0}` → HTTP 200 JSON 9,217 byte.
  - `GET https://ssa.gov.sa/ar/informativeContentPage/?path=/rules-regulations/` → HTTP 200 HTML 99,320 byte (76 رابطًا، بلا PDF).
  - `GET https://ssa.gov.sa/sitemap.xml` → HTTP 200 `application/xml; charset=utf-8` 13,182 byte، 71 `<loc>` (لا تعاميم ولا PDF).
- الإدراج `https://ssa.gov.sa/` → HTTP 301 إلى `/ar/home/?path=/` ثم HTTP 200 HTML 70,833 byte (تذييل «© 2026 وكالة الفضاء السعودية | جميع الحقوق محفوظة»).
- `discovered.circular_urls`: `https://ssa.gov.sa/ar/news/al-madinah-astronomy-association-as-winner/` و`https://ssa.gov.sa/ar/news/sari-initiative/` (يحولان 301 إلى `/ar/newsItem/?path=/news/...`)، صفحة الأنظمة 200، `https://ssa.gov.sa/media/sclb0sav/ssa-training-programs-guide-ar.pdf` → HTTP 200 `application/pdf` 8,090,339 byte، والرابط الخارجي `https://laws.boe.gov.sa/BoeLaws/Laws/LawDetails/db8ba5c5-726b-471a-aeb0-b02800a195fd/1` → HTTP 200 HTML 70,768 byte (مرجع فقط، لا يجلبه أي سكربت ssa).
- صفحات السياسات: الشروط عربي/إنجليزي، الخصوصية، حرية المعلومات، مشاركة البيانات، سياسة البيانات المفتوحة، صفحة تعريف البيانات المفتوحة (كلها HTTP 200 HTML).
- `_data/feeds.json`: لا خلاصة RSS/Atom لـ ssa؛ `discovered.feeds=[]`، و`/rss.xml` و`/feed` و`/sitemap_index.xml` ليست XML وفق `docs/fetch/ssa.md`.
- لا SharePoint `_api` ولا Next.js `_next/data` ولا Strapi ولا search proxy. واجهات `/APIGW/<lang>/api/...` هي gateway الموقع الرسمي العام المستخدم من حزم JS، ومكتشفة من `/style-library/ssa/common/settings.json`، وCSP يتضمن `connect-src 'self' ... https://ssa.gov.sa/APIGW/`.
- `coverage_audit.py` لا يجلب ssa؛ يعتمد على `sweep_log.authorities.ssa` (checked 2026-12-21، «لا تعاميم داخل النافذة») و`inspection_state.authorities.ssa` (2026-12-22، صفحة واحدة، HTTP 200، `tls_insecure=true`).
- الأرشيف الحالي: لا عناصر ssa في `_data/circulars.json` (50) ولا `_data/manual_items.json` (29)، ولا مجلد assets/ ولا PDF/HTML محفوظ.
- المجمّعات: ssa غير موجود في `_data/arbiter_items.json` ولا `_data/bawadir_window.json` ولا `_data/watch_state.json`، ولا يحمل مدخل authorities `bawadir_id`؛ لا مكوّنات مجمّعات في هذا التدقيق.

## Robots.txt

`https://ssa.gov.sa/robots.txt` → HTTP 200 `text/plain` 299 byte. التحقق الصارم فشل محليًا بـ `curl: (60) SSL certificate problem: unable to get local issuer certificate` وتم الجلب بـ `-k`. `https://www.ssa.gov.sa/robots.txt` يحول 301 إلى `https://ssa.gov.sa/robots.txt` بنفس المحتوى.

```text
User-agent: *
Allow: /

# Disallow administrative and system endpoints
Disallow: /umbraco/
Disallow: /App_Plugins/
Disallow: /bin/
Disallow: /api/
Disallow: /internalapi/

# Disallow error pages
Disallow: /ar/ErrorPage/
Disallow: /en/ErrorPage/

Sitemap: https://ssa.gov.sa/sitemap.xml
```

- وفق RFC 9309 (longest-match؛ الحقول بادئات حرفية من بداية المسار وحساسة لحالة الأحرف): كل المسارات المستخدمة **مسموحة**. `/APIGW/ar/api/HomepageSections/GetHomepageSections` و`/APIGW/ar/api/NewsSearch/GetNews` و`/APIGW/ar/api/Search` و`/APIGW/ar/api/SpaceGovernance/GetSpaceGovernancePage` **لا تبدأ بـ `/api/`** فلا يطابقها `Disallow: /api/`؛ وصفحة `/ar/informativeContentPage/?path=/rules-regulations/` و`sitemap.xml` و`/media/...pdf` و`/` و`/ar/home/?path=/` تطابق `Allow: /` فقط. المجموعة المنطبقة على `common.UA` (Chrome/122) وعلى أي UA آخر هي `User-agent: *`.
- **Crawl-delay:** غير موجود (`null`). لا 403/404 ولا WAF/JS block لملف robots.

## Terms of Service

الشروط الفعلية في تذييل الرئيسية: **«الشروط والأحكام»** `https://ssa.gov.sa/ar/contentTemplate/?path=/terms-of-use/` (HTTP 200، 124,019 byte؛ و`/ar/terms-of-use/` و`/terms-of-use` و`/terms` تحول 301 إليها) ونسختها الإنجليزية `https://ssa.gov.sa/en/contentTemplate/?path=/terms-of-use/` (HTTP 200، 105,852 byte). مُدرجة في `sitemap.xml`.

البنود الحرفية الأهم:

- **حقوق النشر والملكية الفكرية:** «ويتعهد المستخدم بعدم نسخ أو طباعة أو تحميل أي من محتويات الموقع أو خدماته أو مواده إلا في حال كان ذلك للاستعمال الشخصي أو للاستعمال داخل الجهة التي يعمل فيها المستخدم، وفي جميع الأحوال يجب أن تحتفظ أي نسخ تتم لهذا الغرض بجميع علامات وإشعارات حقوق النشر والملكية الخاصة بالوكالة.»
- **الحظر الصريح لاستخلاص البيانات:** «كما يحظر على مستخدم الموقع نسخ أو حفظ أو إعادة استخدام أي جزء من هذا الموقع أو محتوياته أو خدماته أو مواده في أي موقع آخر أو في أي نظام إلكتروني عام أو خاص لاستخلاص البيانات أو إعادة نشرها، دون موافقة خطية مسبقة من الوكالة ما لم يتم النص على غير ذلك.»
- **النسخة الإنجليزية:** «The user is prohibited from copying, storing, or reusing any part of this website, its content, services, or materials on any other website or within any public or private electronic system for data extraction or republication purposes without prior written consent from the Agency, unless otherwise stated.»
- **قيود الاستخدام:** «استخدام أي وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لموقع الوكالة.» و«القيام بأي إجراء يفرض تحميلاً غير معقول أو يكون حجم التحميل كبيراً أو يستخدم بصورة غير مناسبة على البنية التحتية لموقع الوكالة.»
- **المسؤولية/الملكية:** «تحتفظ الوكالة بحقوق النشر وأي حقوق ملكية فكرية أخرى في جميع محتويات هذا الموقع... وتحظر إعادة إنتاج هذه المواد أو استخدامها أو تعديلها أو إعادة نشرها إلا وفقاً لشروط إشعار حقوق الملكية المحفوظة»؛ والتذييل «© 2026 وكالة الفضاء السعودية | جـمـيـع الـحقـوق محفـوظـة» / «© 2026 Saudi Space Agency | All rights reserved».

السياسات الأخرى المنشورة:

- **سياسة الخصوصية** `https://ssa.gov.sa/ar/contentTemplate/?path=/privacy-policy/` (HTTP 200، 101,561 byte) للبيانات الشخصية.
- **سياسة حرية المعلومات** `https://ssa.gov.sa/ar/contentTemplate/?path=/freedom-of-information-policy/` (HTTP 200، 106,076 byte) لإجراءات طلب المعلومات.
- **سياسة مشاركة البيانات** `https://ssa.gov.sa/ar/contentTemplate/?path=/datasharingpolicy/` (HTTP 200، 102,361 byte) لمشاركة البيانات بين الجهات.
- **سياسة البيانات المفتوحة** `https://ssa.gov.sa/ar/informativeContentPage/?path=/introduction-to-open-data/open-data-policy/` (HTTP 200، 104,861 byte): «تنطبق أحكام هذي السياسة على جميع البيانات والمعلومات العامة - غير المحمية - التي تنتجها الوكالة»؛ وتشترط «صيغة مقروءة آلياً... مثل: CSV أو XLS أو JSON أو XML» و«تخضع البيانات المفتوحة لترخيص يحدد الأساس النظامي لاستخدام البيانات المفتوحة». صفحة التعريف `https://ssa.gov.sa/ar/openDataContentPages/?path=/introduction-to-open-data/` (HTTP 200، 97,344 byte؛ و`/ar/introduction-to-open-data/` يحول إليها) تعرف البيانات المفتوحة بأنها «مقروءة آلياً» ومتاحة «مجاناً ودون قيود فنية أو مالية أو قانونية». هذه السياسة لا تمنح ترخيصًا لأخبار/إعلانات/تعاميم/ملفات PDF.
- لا توجد صفحة شروط استخدام خاصة بـ API/APIGW.

## Findings

1. **robots.txt متسامح:** 0 مسارات مستخدمة محظورة ولا Crawl-delay. `/api/` لا يطابق `/APIGW/ar/api/...`. لا مشكلة robots، لكن هذا لا يكفي للحكم compliant بسبب الشروط.
2. **حظر ToS صريح لاستخلاص البيانات:** بند «حقوق النشر والملكية الفكرية» يمنع صراحةً نسخ/حفظ/إعادة استخدام أي جزء من الموقع أو محتواه أو خدماته أو مواده «في أي موقع آخر أو في أي نظام إلكتروني عام أو خاص لاستخلاص البيانات أو إعادة نشرها، دون موافقة خطية مسبقة». عبارة «استخلاص البيانات» / «data extraction» و«أي نظام إلكتروني عام أو خاص» تجعل البند منعًا صريحًا لاستخلاص/حفظ المحتوى آليًا في أرشيف/كاش، لا مجرد تحذير حقوق نشر عام. الجالب النشط (بروفايل ssa/APIGW + inspect/verify/probe) يجلب ويستخلص ويخزن محتوى الموقع (حتى `description` HTML للأخبار) دون إذن كتابي => مخالفة قائمة.
3. **بنود مساندة:** النسخ/التحميل مسموح فقط للاستعمال الشخصي أو داخل جهة المستخدم مع حفظ إشعارات حقوق النشر؛ والأرشيف العام t3meem ليس استعمالًا شخصيًا ولا داخل جهة الوكالة. كما يمنع اعتراض التشغيل والحمل غير المعقول، والتذييل يعلن جميع الحقوق محفوظة.
4. **User-Agent مزيف:** `common.UA` = `Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36`، والبروفايل `headers=[]`. اختبار حي أثبت أن UA وصفي `t3meem-archive/1.0 (+https://t3meem.example)` و`curl/8.5.0` و`Mozilla/5.0` تعيد HTTP 200 على الشروط وHomepageSections وrobots.txt، فلا حاجة لانتحال متصفح.
5. **TLS -k فعلي وصامت:** السلسلة ناقصة (`curl exit 60`، openssl Verify return code 21؛ subject `CN=*.ssa.gov.sa`، issuer `DigiCert G5 TLS RSA4096 SHA384 2021 CA1`)؛ `common.fetch_page` يعيد المحاولة تلقائيًا بـ `-k` عبر `insecure_fallback=True`، و`verify_site_profile --live` و`authority_probe` و`inspection_state` سجلوا `tls_insecure=true`. لا WAF/CAPTCHA/login/paywall/header tricks.
6. **لا فحص برمجي لـ robots/Crawl-delay:** `common.py` و`inspect_websites.py` و`verify_site_profile.py` و`monitor.py` و`coverage_audit.py` و`probe_authorities.py` لا تقرأ robots.txt؛ السماح الحالي ناتج عن المسارات المختارة صدفةً.
7. **تعارض GET/POST في البروفايل:** ثلاث واجهات في `fetch_urls` تقبل POST فقط؛ `verify_site_profile.py` و`inspect_websites.py` يجلبان بـ GET فقط فتعيد 405 `text/plain` (سجل التشغيل الحي: 3 مصادر ok و3 فشل http_405، والأداة تعتبر البروفايل proven لأن مصدرًا واحدًا يكفي). الحمولات POST موثقة في `docs/fetch/ssa.md` لكن لا سكربت ssa مخصص ينفذها.
8. **APIGW عامة لكن بلا شروط API:** واجهات JSON على نفس المضيف يستدعيها المتصفح (CSP يسمح `/APIGW/`) وتستخدمها حزم JS الرسمية (settings.json، news-listing، search-listing، space-goverence)؛ ليست SharePoint `_api` ولا `_next/data` ولا Strapi ولا search proxy. مع ذلك لا توجد شروط API منشورة، والبروفايل يوثق حمولات POST للاستخلاص.
9. **الوتيرة والأرشيف:** الوتيرة منخفضة (6 مصادر/دورة، verify لقطة واحدة، probe طلب واحد، كاش 900s، retries=1، timeout 20–35s، تسلسل داخل الجهة مع ThreadPool 12 على مستوى الجهات، EXCLUDE_EXT يمنع تنزيل PDF تلقائيًا). الأرشيف لا يعيد نشر أي محتوى ssa حاليًا (0 عناصر في circulars/manual_items، لا assets، وcoverage يدوي «لا تعاميم داخل النافذة»). لكن الاستخلاص/الحفظ المحلي الآلي قائم وهو ما يخالف بند «استخلاص البيانات».
10. **المرجع الخارجي laws.boe.gov.sa:** robots يعيد HTTP 200 مع `Crawl-delay: 10` وDisallow لمسارات إدارية/بحث؛ مسار `/BoeLaws/Laws/LawDetails/...` مسموح، ولا يجلبه أي سكربت ssa (مجرد رابط في discovered.circular_urls). أي جلب مستقبلي يجب أن يحترم Crawl-delay: 10 ويُراجع شروطه.
11. **GLOBAL/SHARED — bawadir.io:** `bawadir_probe.py` يزحف آليًا إلى bawadir.io بينما البند 8 من `https://bawadir.io/en/terms` (HTTP 200) ينص: «You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure». ssa غير موجود في `_data/bawadir_window.json` ولا في arbiter/rufof، فلا يُدرج مكوّن مجمّع ولا تُستخدم هذه المخالفة لتعيين حكم ssa.

## Verdict

**noncompliant** — لا يوجد مسار محظور في robots.txt (كل المسارات المستخدمة مسموحة وفق RFC 9309 ولا Crawl-delay) ولا إعادة استضافة عامة حالية لمحتوى ssa. لكن الشروط والأحكام الرسمية تحظر صراحةً «نسخ أو حفظ أو إعادة استخدام أي جزء من هذا الموقع أو محتوياته أو خدماته أو مواده في أي موقع آخر أو في أي نظام إلكتروني عام أو خاص لاستخلاص البيانات أو إعادة نشرها، دون موافقة خطية مسبقة من الوكالة» (والنسخة الإنجليزية تذكر «data extraction or republication purposes»)، والجالب النشط يجلب واجهات APIGW ويستخلص ويخزن محتواها آليًا دون موافقة كتابية مسبقة. يضاف إلى ذلك UA متصفح مزيف، وfallback TLS `-k` فعلي وصامت، وغياب فحص robots/Crawl-delay برمجيًا. لا يمكن للمكوّن أن يكون compliant ما دام الاستخلاص الآلي جاريًا دون إذن.

## Required changes / Mitigations

**تغييرات مطلوبة:**
- إيقاف الجلب الآلي لـ ssa.gov.sa فورًا (تعطيل/إيقاف مصادر ssa في `_data/fetch_profiles/ssa.json`، وتشغيل `inspect_websites.py`/`monitor.py`/`verify_site_profile.py --live`/`probe_authorities.py` على ssa، وأي POST إلى APIGW) حتى الحصول على موافقة خطية مسبقة من الهيئة أو رأي قانوني يسمح بالاستخلاص/الأرشفة، التزامًا بالبند الحرفي أعلاه.
- بعد الإذن فقط: إبقاء ssa link-only/بيانات وصفية (رابط المصدر الرسمي + إسناد «الهيئة السعودية للفضاء/وكالة الفضاء السعودية»)، وعدم إعادة نشر PDF كامل (مثل `ssa-training-programs-guide-ar.pdf`) أو لقطات HTML أو نصوص كاملة علنًا دون إذن، وعدم تعديل المحتوى أو استخدامه تجاريًا.
- إصلاح تعارض البروفايل مع الأدوات: عدم إدراج واجهات POST فقط ضمن `fetch_urls` التي تجلبها الأدوات بـ GET (تعيد 405)؛ إما الاكتفاء بمصادر GET (HomepageSections/rules/sitemap) بعد الإذن أو هارفيستر منفصل يرسل POST بالحمولات الموثقة.
- استبدال `common.UA` المزيف (Chrome/122) بوكيل وصفي صادق مع جهة اتصال؛ الموقع يقبل UA الوصفي بـ 200.
- إضافة قراءة robots.txt وفق RFC 9309 وتطبيق longest-match وCrawl-delay قبل كل طلب في `common.fetch_page` واستدعاؤها من سكربتات الفحص.
- جعل `insecure_fallback`/`curl -k` قرارًا صريحًا مسجلًا لكل مضيف أو إصلاح سلسلة شهادة ssa (DigiCert G5) بدل السقوط الصامت؛ ومراقبة `tls_insecure`.
- عدم اعتبار سياسة البيانات المفتوحة ترخيصًا لأخبار/تعاميم/PDF؛ الالتزام بترخيص البيانات المفتوحة (CSV/XLS/JSON/XML) وشروط النسبة/عدم التحريف إن استُخدمت لاحقًا، ومراجعة أي شروط API قبل الجلب.
- **GLOBAL/SHARED:** إيقاف `bawadir_probe.py` أو الحصول على إذن خطي من bawadir.io لالتزام البند 8(a)-(d)؛ لا يؤثر في حكم ssa.

**مخففات:**
- الإبقاء على التغطية الحالية صفرية الجلب لحين الإذن، وتوثيق أن ssa غير موجود في الأرشيف ولا في المجمّعات.
- الحفاظ على الوتيرة المنخفضة إن أُذن بها (6 مصادر/دورة، كاش 900s، retries=1، بلا تنزيل PDF تلقائي) وإضافة مهلة مهذبة لكل مضيف.
- مراجعة robots.txt والشروط والسياسات دوريًا (الشروط قابلة للتعديل دون إشعار حسب نصها) وتحديث `sweep_log` بهذا التدقيق.
- الالتزام بـ `Crawl-delay: 10` ومراجعة شروط `laws.boe.gov.sa` إن أُضيف جلب آلي لهذا المرجع الخارجي مستقبلًا.

## Evidence quotes

```text
# https://ssa.gov.sa/robots.txt (HTTP 200 text/plain, 299 bytes; strict TLS curl exit 60, fetched with -k)
User-agent: *
Allow: /

# Disallow administrative and system endpoints
Disallow: /umbraco/
Disallow: /App_Plugins/
Disallow: /bin/
Disallow: /api/
Disallow: /internalapi/

# Disallow error pages
Disallow: /ar/ErrorPage/
Disallow: /en/ErrorPage/

Sitemap: https://ssa.gov.sa/sitemap.xml
# لا Crawl-delay. /APIGW/ar/api/... لا يبدأ بـ /api/ => مسموح وفق RFC 9309 longest-match.
```

```text
# https://ssa.gov.sa/ar/contentTemplate/?path=/terms-of-use/ (HTTP 200 HTML, 124,019 bytes)
كما يحظر على مستخدم الموقع نسخ أو حفظ أو إعادة استخدام أي جزء من هذا الموقع أو محتوياته أو خدماته أو مواده في أي موقع آخر أو في أي نظام إلكتروني عام أو خاص لاستخلاص البيانات أو إعادة نشرها، دون موافقة خطية مسبقة من الوكالة ما لم يتم النص على غير ذلك.
ويتعهد المستخدم بعدم نسخ أو طباعة أو تحميل أي من محتويات الموقع أو خدماته أو مواده إلا في حال كان ذلك للاستعمال الشخصي أو للاستعمال داخل الجهة التي يعمل فيها المستخدم، وفي جميع الأحوال يجب أن تحتفظ أي نسخ تتم لهذا الغرض بجميع علامات وإشعارات حقوق النشر والملكية الخاصة بالوكالة.
استخدام أي وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لموقع الوكالة.
القيام بأي إجراء يفرض تحميلاً غير معقول أو يكون حجم التحميل كبيراً أو يستخدم بصورة غير مناسبة على البنية التحتية لموقع الوكالة.
© 2026 وكالة الفضاء السعودية | جـمـيـع الـحقـوق محفـوظـة
```

```text
# https://ssa.gov.sa/en/contentTemplate/?path=/terms-of-use/ (HTTP 200 HTML, 105,852 bytes)
The user is prohibited from copying, storing, or reusing any part of this website, its content, services, or materials on any other website or within any public or private electronic system for data extraction or republication purposes without prior written consent from the Agency, unless otherwise stated.
The user undertakes not to copy, print, or download any content, services, or materials from this website except for personal use or for use within the entity in which the user is employed.
© 2026 Saudi Space Agency | All rights reserved
```

```text
# https://ssa.gov.sa/ar/informativeContentPage/?path=/introduction-to-open-data/open-data-policy/ (HTTP 200 HTML, 104,861 bytes)
سياسة البيانات المفتوحة مستمدة من سياسات حوكمة البيانات الوطنية الصادرة من مكتب إدارة البيانات الوطنية. ... تنطبق أحكام هذي السياسة على جميع البيانات والمعلومات العامة - غير المحمية - التي تنتجها الوكالة ...
الصيغة المفتوحة وإمكانية القراءة آلياً: ... CSV أو XLS أو JSON أو XML ... ترخيص البيانات المفتوحة في المملكة: تخضع البيانات المفتوحة لترخيص يحدد الأساس النظامي لاستخدام البيانات المفتوحة.
```

```text
# واجهات APIGW (فحص حي 2026-12-26)
GET  https://ssa.gov.sa/APIGW/ar/api/HomepageSections/GetHomepageSections -> HTTP 200 application/json 19,830 bytes
GET  https://ssa.gov.sa/APIGW/ar/api/NewsSearch/GetNews -> HTTP 405 text/plain 536 bytes
POST https://ssa.gov.sa/APIGW/ar/api/NewsSearch/GetNews (pageSize=50,pageIndex=0) -> HTTP 200 application/json 597,965 bytes
POST https://ssa.gov.sa/APIGW/ar/api/Search (searchTerms=تعميم) -> HTTP 200 JSON 226 bytes, totalCount=0
POST https://ssa.gov.sa/APIGW/ar/api/SpaceGovernance/GetSpaceGovernancePage -> HTTP 200 JSON 9,217 bytes
GET  https://ssa.gov.sa/ar/informativeContentPage/?path=/rules-regulations/ -> HTTP 200 HTML 99,320 bytes
GET  https://ssa.gov.sa/sitemap.xml -> HTTP 200 XML 13,182 bytes (71 <loc>)
GET  https://ssa.gov.sa/media/sclb0sav/ssa-training-programs-guide-ar.pdf -> HTTP 200 application/pdf 8,090,339 bytes
GET  https://ssa.gov.sa/ -> HTTP 301 Location: /ar/home/?path=/ -> HTTP 200 HTML 70,833 bytes
```

```text
# TLS (curl strict + openssl)
curl: (60) SSL certificate problem: unable to get local issuer certificate
subject=C=SA, L=Riyadh, O=Saudi Space Commission, CN=*.ssa.gov.sa
issuer=C=US, O=DigiCert, Inc., CN=DigiCert G5 TLS RSA4096 SHA384 2021 CA1
Verify return code: 21 (unable to verify the first certificate)
# verify_site_profile.py --live: 3 sources ok (HomepageSections/rules/sitemap) + 3 http_405 (POST-only APIs), tls_insecure=true للجميع
```

```text
# https://laws.boe.gov.sa/robots.txt (HTTP 200 text/plain, 808 bytes; strict TLS curl 60, fetched with -k)
User-agent: *
Crawl-delay: 10
Disallow: /Identity/
Disallow: /CHANGELOG.txt
Disallow: /admin/
Disallow: /comment/reply/
Disallow: /filter/tips/
Disallow: /node/add/
Disallow: /search/
Disallow: /user/register/
Disallow: /user/password/
# /BoeLaws/Laws/LawDetails/db8ba5c5-726b-471a-aeb0-b02800a195fd/1 مسموح لكنه مرجع خارجي غير مجلوب آليًا ضمن ssa
```

```text
# https://bawadir.io/en/terms (HTTP 200 HTML, 23,919 bytes) — GLOBAL/SHARED، لا يحدد حكم ssa
8. Acceptable use You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id ssa
```
