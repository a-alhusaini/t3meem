# تدقيق شروط الاستخدام وrobots.txt — المركز السعودي للاعتماد (`saac`)

**الحكم: `conditional`** — جميع المسارات التي يستخدمها البروفايل الرسمي مسموحة في robots.txt ولا يوجد Crawl-delay، ولا توجد صفحة شروط استخدام تمنع الحصد الآلي صراحةً، والأرشيف الحالي لا يعيد استضافة أي أصل من `saac.gov.sa`. لكن الحكم ليس `compliant` بسبب غموض/غياب شروط الاستخدام مع «جميع الحقوق محفوظة © 2026»، واستخدام UA مزيف/غير وصفي، وغياب فحص robots/Crawl-delay برمجيًا، و`insecure_fallback` (`curl -k`) الافتراضي رغم سلامة TLS، إضافة إلى مخالفة GLOBAL/SHARED لشروط بوادر لأن `saac` يظهر فعليًا في لقطة بوادر وتغطيتها (13 عنصرًا) دون أن تحدد حكم `saac`. لا يوجد سبب `noncompliant` حاليًا: لا مسار Disallowed مستخدم، ولا بند تعاقدي صريح يمنع الزحف، ولا إعادة نشر فعلية لمحتوى SAAC.

## Approach

- التدقيق حيّ بتاريخ 2026-12-26 على المضيف الرسمي `saac.gov.sa` (و`www.saac.gov.sa` يحوّل 301 عبر مرحلتين إلى `https://saac.gov.sa/ar/homesaac/`)، وعلى `bawadir.io` كمكوّن مشترك لأن `saac` يظهر في لقطة بوادر وتغطية `auth:saac`.
- فُحصت: `_data/fetch_profiles/saac.json`، `docs/fetch/saac.md`، مدخل `saac` في `_data/authorities.json` (method=manual، bawadir_id=saac، listing=https://www.saac.gov.sa/ar)، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، السكربتات: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، `probe_authorities.py`، و`_data/feeds.json` (لا مدخل لـ saac)، و`_data/inspection_state.json`، `_data/authority_probe.json`، `_data/sweep_log.json`، `_data/coverage.json`، `_data/bawadir_window.json`.
- جُردت كل المسارات الحية: مصدرا البروفايل `https://saac.gov.sa/ar/media-center/news/` (HTTP 200 HTML 940,881 بايت، 151 رابط خبر فريدًا) و`https://saac.gov.sa/ar/knowledge/` (HTTP 200 HTML 1,068,777 بايت، 68 رابط PDF فريدًا تحت `/media/<hash>/` و305 روابط href)؛ `discovered.circular_urls` يضم 5 صفحات تفاصيل `/ar/media-center/news/161/..157/` (العينة `/news/161/` HTTP 200 137,705 بايت) و5 ملفات PDF (العينة `/media/odrib42y/...pdf` HTTP 200 application/pdf 563,313 بايت، 12 صفحة)؛ الإدراج `https://www.saac.gov.sa/ar` → `/ar/homesaac/` (200 HTML 157,569 بايت)؛ رابط discovery الذي يختاره `inspect_websites.py` من صفحة الأخبار: `https://saac.gov.sa/ar/media-center/` (200 HTML 133,493 بايت)؛ `https://saac.gov.sa/sitemap.xml` (200 application/xml 205,916 بايت، 501 عنوانًا على saac.gov.sa، لا PDFs، غير مستخدم)؛ والخلاصات/API غير موجودة (`/ar/rss` و`/ar/feed` و`/feed` و`/rss.xml` كلها 404؛ `_data/feeds.json` 6 مدخلات بلا saac). لا SharePoint `_api` ولا Next.js `_next/data` ولا Strapi ولا search proxy ولا JSON API؛ `/api/` و`/umbraco/` و`/surface/` محظورة في robots وغير مستخدمة، و`umbraco/surface/RatingUpdate/sendRate` المذكور في ملاحظات البروفايل غير مستدعى.
- التحقق الحي عبر `curl` بوكيل وصفي `t3meem-tos-audit/1.0` وبوكيلَي `Mozilla/5.0` وChrome/122 المزيف، و`openssl s_client`، و`python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id saac --live --json` (نجح: `PROFILES: total=1 passed=1 failed=0 live=True`، المصدران HTTP 200، `tls_insecure=false`). لم تُعدّل أي سكربتات أو بروفايلات أو ملفات بيانات.

## Robots.txt

`https://saac.gov.sa/robots.txt` (و`https://www.saac.gov.sa/robots.txt` يحوّل إلى apex) → **HTTP 200** `text/plain`، **271 بايت**، `Last-Modified: Tue, 17 Feb 2026 12:57:49 GMT`:

```
User-agent: *

Disallow: /umbraco/
Disallow: /Umbraco/
Disallow: /install/
Disallow: /config/
Disallow: /App_Data/
Disallow: /bin/
Disallow: /backoffice/
Disallow: /surface/
Disallow: /api/

Allow: /

Sitemap: https://www.saac.gov.sa/sitemap.xml
```

- **Crawl-delay: لا يوجد (null).**
- وفق RFC 9309 longest-match: لا توجد مجموعة بوت خاصة تنطبق على `common.UA` (Chrome/122 المزيف) ولا على ترويسة البروفايل `User-Agent: Mozilla/5.0` ولا على أي وكيل وصفي، فتسري `User-agent: *`. قاعدة `Allow: /` (طول 1) تطابق كل المسارات المستخدمة ولا توجد قاعدة `Disallow` أطول تطابقها:
  - `/ar/media-center/news/` (200)، `/ar/knowledge/` (200)
  - `/ar/media-center/news/<id>/` (151 رابطًا؛ العينة `/news/161/` 200)
  - `/media/<hash>/*.pdf` (68 رابطًا فريدًا؛ العينة 200 application/pdf)
  - `/ar/media-center/` (200)، `/ar/homesaac/` و`www.saac.gov.sa/ar` المحوّلان (200)
  - `/sitemap.xml` (200) وصفحات السياسات (200)
  - النتيجة: **جميعها Allowed؛ لا يوجد أي مسار Disallowed مستخدم.**
- المسارات المحظورة `/umbraco/` و`/install/` و`/config/` و`/App_Data/` و`/bin/` و`/backoffice/` و`/surface/` و`/api/` غير مستخدمة في أي بروفايل/سكربت. لا يوجد فحص برمجي لـ robots.txt أو Crawl-delay في `common.py` أو أي سكربت مفحوص (بحث نصي: لا `RobotFileParser` ولا `robots`/`Crawl-delay`).

## Terms of Service

- **لا توجد صفحة شروط استخدام مستقلة:** `/ar/terms/` و`/ar/terms-of-use/` و`/ar/terms-and-conditions/` و`/ar/disclaimer/` و`/ar/privacy/` كلها **HTTP 404** (HTML 131,832 بايت).
- الصفحات الرسمية المتاحة (HTTP 200) من تذييل الرئيسية/خريطة الموقع:
  - **سياسة الخصوصية:** `https://saac.gov.sa/ar/privacy-policy/` (144,534 بايت، آخر تعديل 07-04-2026 03:40 م) و`https://saac.gov.sa/en/privacy-policy/` (132,800 بايت). لا توجد فيها أي عبارة تحظر scraping/crawling/bots/data mining أو تمنع الوصول الآلي؛ البند الثاني عشر:
    > «استخدامك لموقع المركز يعني تلقائيًا موافقتك على هذه السياسة، والضوابط والشروط المتعلقة به، وفي حال عدم موافقتك على هذه السياسة يتوجب عليك عدم استخدام خدماته.»
    النسخة الإنجليزية تتضمن بند أمن معلوماتي:
    > «The center also monitors data and its movement within the site to secure it and detect any hacking attempts, unauthorized access, or any attempts that may harm the site or its visitors. The center reserves the right to take legal action and seek legal claims against anyone responsible for such actions under the (Cybercrime Law) and relevant local regulations.»
    (تحذير من الاختراق/الوصول غير المصرح/الإضرار، وليس منعًا للحصد العادي؛ النسخة الإنجليزية فيها أثر قالب «SaudiNIC».)
  - **البيانات المفتوحة:** `https://saac.gov.sa/ar/open-data/` (137,606 بايت، 07-05-2026) و`/en/open-data/`:
    > «البيانات المفتوحة هي تلك البيانات التي يُمكن لأي فرد استخدامها بحرية ودون قيود تقنية أو مالية أو قانونية، وأيضًا إعادة استخدامها ونشرها مع مراعاة متطلبات الرخصة القانونية التي تم نشر هذه البيانات بموجبها من خلال البوابة الوطنية للبيانات المفتوحة.»
    > «المبدأ السابع: ترخيص البيانات المفتوحة في المملكة تخضع البيانات المفتوحة لترخيص يحدد الأساس النظامي لاستخدام البيانات المفتوحة وكذلك الشروط والإلتزامات والقيود المفروضة على المستخدم. كما يدل استخدام البيانات المفتوحة على قبول شروط الترخيص.»
    هذا ترخيص للبيانات المفتوحة عبر البوابة الوطنية فقط، وليس ترخيصًا عامًا لكل أخبار/PDF/صفحات الموقع.
  - **اتفاقية مستوى الخدمات الإلكترونية:** `https://saac.gov.sa/ar/sla/` (144,137 بايت، 08-04-2026 09:31 ص) و`/en/sla/`:
    > «يعتبر دخول الزائر إلى البوابة الإلكترونية للمركز بمثابة موافقة وإقرار لكل ما تتضمنه من شروط وأحكام للاستخدام .»
    > «تعتبر سياسات الخصوصية وسرية المعلومات من شروط استخدام البوابة الإلكترونية للمركز.»
    > «كما يجب على المستفيدين الالتزام بشروط ومتطلبات كل خدمة كما هو موضح في دليل الخدمات الإلكترونية .»
    لا يوجد بند يمنع الحصد الآلي أو النسخ/إعادة النشر؛ الاتفاقية عن مستوى الخدمات الإلكترونية وحسابات المستفيدين.
  - **سياسة المشاركة الإلكترونية:** `https://saac.gov.sa/ar/e-participation/e-participation-policy/` (137,131 بايت، 30-09-2026) و`/en/e-participation/e-participation-policy/` (200، 126,504 بايت) — تنظم المشاركات/التعليقات ولا تحظر الحصد الآلي.
  - **`/ar/saac/ai-usage/`** (200، 217,918 بايت، 13-12-2026): عنوانه «استبيان استخدامات الذكاء الاصطناعي في بيئة العمل» وهو استبيان داخلي وليس سياسة استخدام AI أو شروط API.
- **تذييل الموقع:** «جميع الحقوق محفوظة للمركز السعودي للاعتماد © 2026» / «All rights reserved to the Saudi Accreditation Center © 2026» — يحفظ الحقوق دون منح ترخيص إعادة نشر.
- **الخلاصة:** الشروط صامتة/غامضة حيال الحصد الآلي؛ لا يوجد منع تعاقدي صريح للزحف، ولا ترخيص لإعادة نشر كامل المحتوى، ولا صفحة شروط API/بيانات مفتوحة منفصلة لغير البيانات المفتوحة.

## Findings

1. **الجرد:** المضيف الرسمي الوحيد المستخدم مباشرة هو `saac.gov.sa` (و`www.saac.gov.sa` يحوّل 301 عبر مرحلتين إلى apex). البروفايل (strategy=html-section) يستخدم طلبين فقط: `/ar/media-center/news/` و`/ar/knowledge/`؛ `discovered.circular_urls` يضم 5 صفحات أخبار و5 ملفات PDF؛ `inspect_websites.py` يجلب مصدرَي البروفايل ثم يتبع رابط discovery واحدًا `/ar/media-center/`؛ `probe_authorities.py` يجلب `https://www.saac.gov.sa/ar`؛ `verify_site_profile.py --live` يجلب المصدرين؛ `monitor.py`/`ci.sh` يشغّلان `inspect_websites.py` يوميًا؛ `coverage_audit.py` لا يجري طلب HTTP إلى saac. لا feeds/JSON API/RSS/SharePoint/_next/Strapi/search proxy؛ `_data/feeds.json` بلا saac؛ `sitemap.xml` معلن/موثق وغير مستخدم ولا يسرد PDFs.
2. **robots/Crawl-delay:** جميع المسارات المستخدمة Allowed وفق RFC 9309، ولا Crawl-delay، ولا مسار Disallowed مستخدم. لكن `common.py` والسكربتات لا تقرأ robots.txt ولا تطبق Crawl-delay برمجيًا — الاعتماد على هذا التدقيق اليدوي.
3. **السلوك:** `common.UA` متصفح Chrome/122 مزيف مع `BROWSER_HEADERS` (Accept-Language ar,en وUpgrade-Insecure-Requests)، وبروفايل saac يضيف `User-Agent: Mozilla/5.0` (أقل وصفًا). الموقع يقبل الوكلاء الثلاثة ويعيد 200 للوكيل الوصفي `t3meem-tos-audit/1.0`. لا CAPTCHA/login/paywall/WAF bypass ولا POST/auth/ترويسات سرية ولا نقاط API داخلية. TLS متحقق: `CN=*.saac.gov.sa`، issuer `DigiCert Global G2 TLS RSA SHA256 2020 CA1`، صالح 2026-11-11..2027-05-28، `ssl_verify_result=0`، `tls_insecure=false`؛ لكن `common.fetch_page` يحتفظ `insecure_fallback=True` الذي يسقط صامتًا إلى `curl -k` عند أخطاء TLS (لم يُستخدم فعليًا). الوتيرة منخفضة: طلبا صفحتين كبيرتين (~941KB و~1.07MB) لكل inspect/verify، طلب جذر واحد للـ probe، كاش 900s، retries=1، timeout 20–35s، `ThreadPoolExecutor(12)` موزع على كل الجهات وليس 12 اتصالًا متزامنًا على saac، لكن لا حد معدل/تزامن 1 لكل مضيف ولا احترام Retry-After.
4. **حقوق النشر وإعادة الاستضافة الحالية:** الأرشيف الحالي **لا يعيد استضافة أي أصل من saac.gov.sa**: 0 عناصر في `_data/circulars.json` (50) و`_data/manual_items.json` (29) و`_data/arbiter_items.json` (21)؛ `git ls-files assets` 81 ملفًا بلا أي ملف saac/اعتماد؛ `coverage.json` يسجل `auth:saac` مرشحًا واحدًا excluded («13 إصدارًا — other×13؛ لا تعاميم/Circular») و0 archived؛ `inspection_state.json` (2026-12-22، status=ok، 200) يحفظ فقط عناوين/روابط/بصمات لصفحتين `/ar/homesaac/` و`/ar/media-center/` بلا PDFs؛ `sweep_log.authorities.saac` (2026-12-22) `found=[]` وملاحظته مبنية على لقطة بوادر. الكاش المؤقت في `/tmp` لا يُنشر. الاستثناء الوحيد ميتاداتا 13 خبرًا في `_data/bawadir_window.json` مع `source` رسمي إلى `www.saac.gov.sa/en/media-center/news/<id>/`. أي أرشفة مستقبلية تنشر PDF/HTML/صور/أخبار كاملة ستصطدم بحقوق النشر المحفوظة وبغياب ترخيص إعادة النشر؛ يجب الاكتفاء بالميتاداتا/الرابط والإسناد أو الحصول على إذن كتابي.
5. **اتساق البروفايل/الحالة:** `verify_site_profile.py --id saac --live` نجح (`total=1 passed=1 failed=0 live=True`، المصدران 200، `tls_insecure=false`). `docs/fetch/saac.md` و`discovered.notes` يذكران 67 PDF بينما الفحص الحي وجد **68** PDF فريدًا (305 روابط) و151 خبرًا؛ `sitemap.xml` 501 عنوانًا؛ `authority_probe.json` يسجل `ok=true`، HTTP 200، 155,617 بايت، `capability=page-no-circ`، `feeds=[]`. `inspection_state.json` (2026-12-22) يسبق البروفايل الحالي ويحفظ صفحتي home/media-center بدل news/knowledge؛ الفحص القادم سيجلب news+knowledge ثم discovery `/ar/media-center/` (3 طلبات كحد أقصى).
6. **GLOBAL/SHARED — بوادر:** `saac` مدرج فعلًا في `_data/bawadir_window.json` بـ**13 عنصرًا** `SAAC · Press Release` داخل نافذة 2026-09-21..2026-12-22، كل عنصر يحمل `source` رسميًا إلى `www.saac.gov.sa/en/media-center/news/<id>/`، وفي تغطية `auth:saac`. الصفحة الحية `/en/regulators/saac?from=2026-09-21&to=2026-12-22&sort=newest` أعادت HTTP 200 HTML 8,111 بايت مع `data-pages="1"` و13 مقالًا و13 رابط أداة فريدًا. `bawadir.io/robots.txt` (200، 283 بايت) يسمح بالمسارات المستخدمة وبلا Crawl-delay، لكن شروط `https://bawadir.io/en/terms` (200، 7,743 بايت) البند 8(b) تحظر «scrape, crawl, or use any robot or automated means to access the Service» و8(a) تحظر النسخ/إعادة النشر/التوزيع خارج الاستخدام الداخلي؛ `bawadir_probe.py` يخالفها. هذه مخالفة **GLOBAL/SHARED** مسجلة في تدقيق `id=bawadir` ولا تحدد حكم `saac` لأن `id=saac` له `method=manual` وبروفايل رسمي مباشر وليس `arbiter/bawadir/rufof` ولا يُفحص حصريًا عبر المجمّع.
7. **Pre-scan:** الصفحات المرشحة «سياسة الخصوصية» `/ar/privacy-policy/` و«البيانات المفتوحة» `/ar/open-data/` و«اتفاقية مستوى الخدمات الإلكترونية» `/ar/sla/` هي فعلًا صفحات السياسات الرسمية (200) وليست شروط استخدام كاملة؛ لا صفحة شروط استخدام/إخلاء مسؤولية منفصلة (404).

## Verdict

**`conditional`** — لا يوجد مسار Disallowed في robots.txt ولا Crawl-delay، ولا بند صريح يمنع الحصد الآلي في السياسات المتاحة، والأرشيف الحالي لا يعيد نشر محتوى SAAC. لكن الحكم يبقى `conditional` لا `compliant` بسبب: غياب/غموض شروط الاستخدام مع «جميع الحقوق محفوظة © 2026» وخطر أي إعادة استضافة مستقبلية لـPDF/HTML/أخبار؛ استخدام UA مزيف/غير وصفي (`common.UA` Chrome/122 و`User-Agent: Mozilla/5.0`) رغم قبول وكيل وصفي؛ غياب فحص robots/Crawl-delay برمجيًا؛ `insecure_fallback` (`curl -k`) الافتراضي رغم سلامة TLS؛ وغياب حد معدل لكل مضيف. لا يوجد سبب `noncompliant` حاليًا لأن لا مسار Disallowed مستخدم، ولا منع تعاقدي صريح للحصد، ولا إعادة نشر فعلية لمحتوى SAAC. مخالفة شروط بوادر GLOBAL/SHARED لا تحدد حكم `saac`.

## Required changes / Mitigations

**تغييرات مطلوبة:**

- استبدال `common.UA` المزيف (Chrome/122) و`BROWSER_HEADERS` بوكيل وصفي صادق مثل `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)`، وإزالة/استبدال ترويسة البروفايل `User-Agent: Mozilla/5.0`؛ `saac.gov.sa` يقبل الوكيل الوصفي ويعيد 200.
- إضافة فحص robots.txt وفق RFC 9309 (مطابقة UA + longest-match + Allow/Disallow) واحترام Crawl-delay برمجيًا في `common.fetch_page` أو طبقة تُستدعى قبل `inspect_websites.py`/`verify_site_profile.py`/`probe_authorities.py`/`monitor.py`/`coverage_audit.py`؛ منع `/umbraco/` و`/install/` و`/config/` و`/App_Data/` و`/bin/` و`/backoffice/` و`/surface/` و`/api/` تلقائيًا.
- تعطيل `insecure_fallback` (`curl -k`) افتراضيًا أو جعله اختياريًا صريحًا؛ TLS لـ SAAC يتحقق سليمًا (`ssl_verify_result=0`) فلا حاجة لـ`-k`.
- إبقاء أرشيف SAAC على الميتاداتا/الروابط فقط مع إسناد ظاهر ورابط المصدر الرسمي، وعدم تنزيل/نشر PDF/HTML/صور/نصوص أخبار كاملة علنًا دون موافقة كتابية مسبقة من المركز؛ عدم تفسير صفحة البيانات المفتوحة كترخيص عام لكل المحتوى (الترخيص للبيانات المفتوحة عبر البوابة الوطنية فقط).
- إضافة حد معدل/فاصل 1–2 ثانية وتزامن 1 لكل مضيف لـ saac وعدم تشغيل `verify_site_profile --live` و`inspect_websites`/`probe_authorities` بالتوازي على saac؛ احترام `Retry-After` عند 429/503.
- عدم استخدام `umbraco/surface/RatingUpdate/sendRate` أو أي endpoint تحت `/umbraco/` أو `/surface/` أو `/api/`، وتحديث البروفايل/الدليل ليعكس 68 PDF فريدًا و151 خبرًا بدل 67، مع الإبقاء على الصفحتين الرسميتين وعدم تنزيل كل PDFs/صفحات التفاصيل آليًا.
- معالجة خرق شروط بوادر (البند 8(b)/(a)) في تدقيق `id=bawadir` عبر إيقاف `bawadir_probe.py`/الوصول الآلي أو إذن كتابي من `hello@bawadir.io`، وعدم جعل لقطة بوادر أساس تغطية `auth:saac` بل تفضيل الفحص الرسمي المباشر وتحديث `sweep_log`.
- إعادة التدقيق عند تغيير robots.txt أو السياسات أو إضافة أي أصل SAAC إلى الأرشيف العام أو استخدام API/خلاصة/وكيل/TLS جديد.

**تخفيفات قائمة:**

- الوتيرة منخفضة جدًا: طلبان فقط لصفحتي البروفايل لكل inspect/verify، طلب جذر واحد في probe، كاش 900s، retries=1، timeout 20–35s؛ لا تنزيل PDFs/صفحات تفاصيل بواسطة أي سكربت.
- TLS متحقق فعليًا بلا `-k` (`tls_insecure=false`)؛ لا CAPTCHA/login/paywall/WAF bypass ولا POST/auth/ترويسات سرية ولا API داخلي.
- جميع المسارات المستخدمة مسموحة في robots وبلا Crawl-delay؛ المسارات المحظورة غير مستخدمة.
- الأرشيف الحالي لا يعيد استضافة أي أصل من SAAC (0 عناصر/0 ملفات assets)؛ لقطة بوادر وصفية فقط مع `source` رسمي.
- لا feeds.json/RSS/API/sitemap مستخدم لـ saac؛ `coverage_audit.py` لا يجري طلبات HTTP إضافية إلى saac.

## Evidence quotes

- **robots.txt** (`https://saac.gov.sa/robots.txt`, HTTP 200, `text/plain`, 271 بايت، بلا Crawl-delay):
  ```
  User-agent: *

  Disallow: /umbraco/
  Disallow: /Umbraco/
  Disallow: /install/
  Disallow: /config/
  Disallow: /App_Data/
  Disallow: /bin/
  Disallow: /backoffice/
  Disallow: /surface/
  Disallow: /api/

  Allow: /

  Sitemap: https://www.saac.gov.sa/sitemap.xml
  ```
- **صفحة الأخبار** (`https://saac.gov.sa/ar/media-center/news/`, HTTP 200, HTML 940,881 بايت): 151 رابطًا فريدًا `/ar/media-center/news/<id>/`، بلا feeds؛ مصدر البروفايل الأول.
- **صفحة المعرفة** (`https://saac.gov.sa/ar/knowledge/`, HTTP 200, HTML 1,068,777 بايت): 305 روابط PDF (68 فريدًا تحت `/media/`)، بلا feeds؛ مصدر البروفايل الثاني.
- **خبر تفصيلي** (`https://saac.gov.sa/ar/media-center/news/161/`, HTTP 200, 137,705 بايت) و**PDF عينة** (`https://saac.gov.sa/media/odrib42y/...pdf`, HTTP 200 `application/pdf` 563,313 بايت، PDF 1.7 12 صفحة).
- **سياسة الخصوصية** (`https://saac.gov.sa/ar/privacy-policy/`, HTTP 200, 144,534 بايت، آخر تعديل 07-04-2026):
  > «استخدامك لموقع المركز يعني تلقائيًا موافقتك على هذه السياسة، والضوابط والشروط المتعلقة به، وفي حال عدم موافقتك على هذه السياسة يتوجب عليك عدم استخدام خدماته.»
- **الخصوصية EN** (`https://saac.gov.sa/en/privacy-policy/`, HTTP 200, 132,800 بايت):
  > «The center also monitors data and its movement within the site to secure it and detect any hacking attempts, unauthorized access, or any attempts that may harm the site or its visitors. The center reserves the right to take legal action and seek legal claims against anyone responsible for such actions under the (Cybercrime Law) and relevant local regulations.»
- **اتفاقية مستوى الخدمة** (`https://saac.gov.sa/ar/sla/`, HTTP 200, 144,137 بايت، آخر تعديل 08-04-2026):
  > «يعتبر دخول الزائر إلى البوابة الإلكترونية للمركز بمثابة موافقة وإقرار لكل ما تتضمنه من شروط وأحكام للاستخدام .»
  > «تعتبر سياسات الخصوصية وسرية المعلومات من شروط استخدام البوابة الإلكترونية للمركز.»
- **البيانات المفتوحة** (`https://saac.gov.sa/ar/open-data/`, HTTP 200, 137,606 بايت، آخر تعديل 07-05-2026):
  > «البيانات المفتوحة هي تلك البيانات التي يُمكن لأي فرد استخدامها بحرية ودون قيود تقنية أو مالية أو قانونية، وأيضًا إعادة استخدامها ونشرها مع مراعاة متطلبات الرخصة القانونية التي تم نشر هذه البيانات بموجبها من خلال البوابة الوطنية للبيانات المفتوحة.»
- **تذييل الموقع** (`https://saac.gov.sa/ar/homesaac/`, HTTP 200, 157,569 بايت):
  > «جميع الحقوق محفوظة للمركز السعودي للاعتماد © 2026»
- **شروط مفقودة** (`https://saac.gov.sa/ar/terms/` و`/ar/terms-of-use/` و`/ar/terms-and-conditions/` و`/ar/disclaimer/`): HTTP 404 HTML 131,832 بايت.
- **استبيان AI** (`https://saac.gov.sa/ar/saac/ai-usage/`, HTTP 200, 217,918 بايت): «استبيان استخدامات الذكاء الاصطناعي في بيئة العمل» وليس سياسة AI.
- **sitemap** (`https://saac.gov.sa/sitemap.xml`, HTTP 200 `application/xml` 205,916 بايت): 501 عنوانًا كلها على saac.gov.sa، بلا PDFs.
- **خلاصات** (`https://saac.gov.sa/ar/rss` و`/ar/feed` و`/feed` و`/rss.xml`): HTTP 404؛ `_data/feeds.json` بلا saac.
- **TLS/UA** (`https://saac.gov.sa/ar/media-center/news/161/`): HTTP 200 و`TLSVERIFY=0` لـ `Mozilla/5.0` وChrome/122 و`t3meem-tos-audit/1.0`؛ الشهادة `CN=*.saac.gov.sa` من `DigiCert Global G2 TLS RSA SHA256 2020 CA1` صالحة 2026-11-11..2027-05-28.
- **بوادر robots/شروط** (`https://bawadir.io/robots.txt` HTTP 200 283 بايت؛ `https://bawadir.io/en/terms` HTTP 200 7,743 بايت):
  > «8. Acceptable use You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.»
- **بوادر صفحة saac** (`https://bawadir.io/en/regulators/saac?from=2026-09-21&to=2026-12-22&sort=newest`, HTTP 200, 8,111 بايت): `data-pages="1"`، 13 مقالًا و13 رابط أداة، و`_data/bawadir_window.json` يضم 13 عنصرًا `SAAC · Press Release` بمصدر رسمي إلى `www.saac.gov.sa`.
- **التحقق الحي للبروفايل:** `verify_site_profile.py --repo . --id saac --live --json` → `PROFILES: total=1 passed=1 failed=0 live=True`، المصدران HTTP 200 (940,881 و1,068,777 بايت)، `tls_insecure=false`.

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id saac
```

يجب أن يطبع `OK   saac` ويخرج بالرمز 0.

وللتحقق من البروفايل الرسمي حيًا (اختياري، طلبان):

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id saac --live
```
