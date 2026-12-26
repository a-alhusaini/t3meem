# تدقيق الامتثال لـ ToS/robots — الهيئة العامة للمساحة والمعلومات الجيومكانية (`geosa`)

- **المعرّف:** `geosa`
- **الجهة:** الهيئة العامة للمساحة والمعلومات الجيومكانية (GEOSA)
- **الإدراج:** `https://geosa.gov.sa/ar`
- **تاريخ التدقيق:** 2026-12-26
- **الحكم:** `conditional`

## Approach

فُحص البروفايل الرسمي `_data/fetch_profiles/geosa.json` وشرحه `docs/fetch/geosa.md`، ومدخل الجهة في `_data/authorities.json` (`method=manual`، `bawadir_id=geosa`)، و`_data/feeds.json` (لا خلاصة لـ geosa)، وكل السكربتات التي تجلب الموقع: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، و`coverage_audit.py`. تم التحقق الحي بـ`curl`/Python من robots.txt على النطاقين `geosa.gov.sa` و`www.geosa.gov.sa`، ومن كل نقاط النهاية المستخدمة، ومن صفحات الشروط/الخصوصية/البيانات المفتوحة/الحوكمة/اتفاقية مستوى الخدمة/سياسة الوصول بالعربية والإنجليزية، ومن شروط بوادر ولقطة `_data/bawadir_window.json`.

جرد نقاط النهاية الحية المستخدمة لـ geosa:
1. `https://geosa.gov.sa/ar` (إدراج/تحقق → تحويل إلى `/ar/Pages/default.aspx`).
2. `https://geosa.gov.sa/_layouts/GEOSA/MediaCenterHandlers/HomepageHandler.handler?mediasection=getallnews&act=fltr&weburl=/ar/mediacenter/news&itemscount=500&pagenumber=1&defaultimageurl=/&sortorder=Descending&search=` (JSON رسمي: 89 عنصرًا، `Pages=1`، حقول `Title/Description/ArticleStartDate/LastModifiedDate/ReadmoreLink` إلخ).
3. `https://geosa.gov.sa/ar/controlAndcompliance/Pages/organisation.aspx` و`https://geosa.gov.sa/ar/mediacenter/news/Pages/default.aspx` و`https://geosa.gov.sa/sitemap.xml`.
4. تسعة ملفات PDF تحت `/ar/controlAndcompliance/guidelines/` (مثل `surveying-compliance.pdf`) و5 صفحات أخبار مكتشفة (`News227026.aspx` وغيرها) والصفحتان المكتشفتان `Open_data.aspx` و`faq.aspx` حسب الحالة المحفوظة.
5. لا RSS/Atom ولا `_api` (المجرّب 404) ولا `_next/data` ولا Strapi ولا search proxy. `HomepageHandler.handler` هو handler مخصص لـ SharePoint 2019 مكتشف من `custom.js` وليس API موثقًا بشروط.

## Robots.txt

`https://geosa.gov.sa/robots.txt` و`https://www.geosa.gov.sa/robots.txt`: كلاهما **HTTP 200** `text/plain` بحجم 980 بايت (2026-12-26، `ssl_verify_result=0`). القواعد:

```
User-agent: *
Allow: /
# Disallow: /_layouts/
Disallow: /_vti_bin/
Disallow: /_vti_pvt/ ...
Disallow: /Forms/
Disallow: /Lists/
Disallow: /admin/ ...
Disallow: /*/search.aspx
Disallow: /*/results.aspx
Disallow: /*/allitems.aspx
Disallow: /*/viewlsts.aspx
Sitemap: https://www.geosa.gov.sa/sitemap.xml
```

- لا توجد مجموعة User-agent محددة، لذا تسري مجموعة `*` على `common.UA` وأي وكيل تدقيق.
- **قاعدة `/_layouts/` معلّقة كتعليق** (`# Disallow: /_layouts/`) وليست فعّالة، لذا فإن `HomepageHandler.handler` مسموح.
- وفق RFC 9309 longest-match: جميع المسارات المستخدمة فعليًا (`/ar`، `/ar/Pages/default.aspx`، `/_layouts/GEOSA/...`، `/ar/controlAndcompliance/Pages/organisation.aspx`، `/ar/controlAndcompliance/guidelines/*.pdf`، `/ar/mediacenter/news/Pages/*`، `/sitemap.xml`، `/ar/Pages/Open_data.aspx`، `/ar/mediacenter/Pages/faq.aspx`) تطابق `Allow: /` (طول 1) ولا تطابق أي `Disallow` فعّال.
- **لا يوجد أي مسار مستخدم Disallowed**، ولا يوجد **Crawl-delay** (`null`).
- تحقق حي: `/ar` 200 HTML 259,735 بايت، واجهة JSON 200 `application/json` 57,969 بايت (89 عنصرًا)، `organisation.aspx` 200 HTML 204,195 بايت، `news/Pages/default.aspx` 200 HTML 184,648 بايت، `sitemap.xml` 200 `text/xml` 28,533 بايت، و`surveying-compliance.pdf` 200 `application/pdf` 2,898,163 بايت. TLS متحقق (`ssl_verify_result=0`، `tls_insecure=false`).

## Terms of Service

شروط الاستخدام متاحة على:
- `https://www.geosa.gov.sa/ar/controlAndcompliance/Pages/terms.aspx` — HTTP 200 HTML 203,846 بايت، «تاريخ آخر تعديل: 24/12/2026 - 12:31 م».
- `https://www.geosa.gov.sa/en/controlAndcompliance/Pages/terms.aspx` — HTTP 200 HTML 247,038 بايت (Terms of Use).

**لا يوجد في الشروط منع صريح لـ scraping/crawling/robots/data mining** (البحث النصي في النسخة الإنجليزية: `scrape=-1`, `automated=-1`, `robot=-1`, `crawl=-1`؛ ولا مقابل صريح في العربية). لكن الشروط تقيد:

1. **الاعتراض والحمل غير المعقول:** «استخدام أية وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لموقع الهيئة» و«القيام بأي إجراء يفرض حملاً غير معقول أو كبير أو بصورة غير مناسبة على البنية التحتية لموقع الهيئة» (وبالإنجليزية: «Using any method, software, or procedure to interfere with or attempt to interfere with the proper operation... Taking any action that imposes an unreasonable, excessive, or inappropriate load...»).
2. **الربط:** «باستثناء ما هو وارد أدناه، يمتنع عليك نقل أو نسخ أو إنشاء روابط إلكترونية ببوابة الهيئة العامة للمساحة والمعلومات الجيومكانية أو أي من محتوياتها، أو عرض أي منها في إطار. يجب عليك تقديم طلب محدد، والحصول على موافقة الهيئة العامة للمساحة والمعلومات الجيومكانية قبل إنشاء روابط إلكترونية لهذه البوابة، أو عرض أي من محتوياتها في إطار، أو الاشتراك في أية نشاطات مماثلة.»
3. **حقوق الملكية:** «وباستثناء ما يبين خلاف ذلك، لا يجوز لك بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو استنساخ أو إعادة طبع أو تحميل أو إعلان أو نقل أو توزيع أو العرض بصورة علنية أو تحرير أو إنشاء أعمال مشتقة من أي مواد أو محتويات من هذه البوابة للجمهور أو لأغراض تجارية، دون الحصول على الموافقة الخطية المسبقة من الهيئة العامة للمساحة والمعلومات الجيومكانية بالمملكة العربية السعودية. ويمنع منعاً باتاً أي تعديل لأي من محتويات البوابة.» والإنجليزية: «you may not sell, license, lease, modify, copy, reproduce, republish, upload, advertise, transmit, distribute, publicly display, edit, or create derivative works from any materials or content on this Portal for public or commercial purposes without obtaining the prior written approval of the General Authority for Survey and Geospatial Information».

صفحات أخرى فُحصت: `Open_data.aspx` (HTTP 200؛ تتيح إعادة استخدام البيانات المفتوحة وتوزيعها بموجب ترخيص البيانات المفتوحة مع إشعار حقوق النشر، لكنها تخص مجموعات XLSX لا الأخبار/الأدلة PDF)، `privacypolicy.aspx` (HTTP 200؛ سياسة بيانات شخصية)، `service-level-agreement.aspx` و`Digital-information-services-access-Policy.aspx` و`Governance.aspx` (HTTP 200؛ لا ترخيص زحف/API). `https://open.data.gov.sa/ar/home` أعاد HTTP 200 HTML 1,245 بايت (هيكل JS) وهو مرشح ما قبل الفحص فقط وغير مستخدم في البروفايل/السكربتات.

## Findings

- **robots.txt:** كل المسارات المستخدمة مسموحة، ولا Crawl-delay. `/_layouts/` معلّق حاليًا؛ لو أصبح فعّالًا في المستقبل فسيُحظر `HomepageHandler.handler`.
- **لا يوجد harvester مخصص لـ geosa:** الجلب يتم عبر `inspect_websites.py` (يوميًا عبر `monitor.py`/`ci.sh`) و`verify_site_profile.py --live` عبر `common.fetch_page`. الوتيرة مهذبة (~4-6 طلبات متسلسلة لكل تشغيل لـ geosa، كاش 900s، `retries=1`، وThreadPoolExecutor(12) مشترك بين 96 جهة وليس 12 اتصالًا متزامنًا على geosa).
- **UA مزيف:** `common.UA` هو `Mozilla/5.0 ... Chrome/122.0 Safari/537.36` مع `BROWSER_HEADERS`، وليس وكيلًا وصفيًا.
- **لا فحص برمجي لـ robots/Crawl-delay:** لا توجد أي إشارة إلى `robots.txt` أو `Crawl-delay` في `common.py`/`inspect_websites.py`/`verify_site_profile.py`/`monitor.py`/`coverage_audit.py` (فقط مدقق المخرجات `verify_tos_profile.py`).
- **TLS fallback:** `common.fetch_page` يملك `insecure_fallback=True` ويسقط صامتًا إلى `curl -k` عند أخطاء TLS؛ لم يُستخدم حيًا لأن TLS يتحقق (`ssl_verify_result=0`، `tls_insecure=false`)، لكنه خطر سلوكي.
- **نقطة نهاية داخلية/غير موثقة:** `HomepageHandler.handler` مكتشفة من JS الرسمي وتعيد JSON عامًا، لكنها ليست API موثقًا بشروط ولا SharePoint `_api` (404)؛ لا يوجد تجاوز CAPTCHA/login/paywall/WAF أو ترويسات سرية.
- **حقوق النشر/إعادة النشر:** الأرشيف الحالي لا يحتوي أي عنصر geosa (`0` في `assets/data/circulars.json` و`_data/manual_items.json` و`assets/pdf` و`assets/html`)؛ الموجود روابط/ملاحظات وصفية في `_data/sweep_log.json`/`coverage.json`. لا توجد إعادة استضافة PDF/HTML الآن، لكن أي أرشفة مستقبلية أو نشر مقتطفات كاملة أو إنشاء روابط علنية يحتاج مراعاة قيود الشروط والموافقة المسبقة.
- **المجمّعات (GLOBAL/SHARED):** geosa تظهر في `_data/bawadir_window.json` بـ13 عنصرًا (`regulator=geosa`، كلها `source` رسمي إلى `geosa.gov.sa`، `action=No action needed`) وفي `_data/coverage.json`/`docs/COVERAGE.md` ضمن مصدر bawadir، وفي صفحة `https://bawadir.io/en/regulators/geosa?from=2026-09-21&to=2026-12-22&sort=newest` (HTTP 200 HTML 41,102 بايت، `data-pages="1"`, 14 رابط `geosa-*`). شروط بوادر `https://bawadir.io/en/terms` البند 8(b) تحظر «scrape, crawl, or use any robot or automated means to access the Service» و8(a) تمنع النسخ/إعادة النشر/التوزيع خارج الاستخدام الداخلي؛ هذه مخالفة **GLOBAL/SHARED** مسجلة في تدقيق `bawadir` ولا تُستخدم لتحديد حكم geosa لوجود بروفايل رسمي مباشر. لا تظهر geosa في arbiter/rufof/feeds (0 ذكر).

## Verdict

**`conditional`** — لا يوجد تعارض مع robots.txt (كل المسارات المستخدمة مسموحة ولا Crawl-delay)، ولا يوجد منع صريح للزحف الآلي في شروط الاستخدام، ولا توجد إعادة استضافة فعلية لمحتوى geosa. لكن المخاطر قائمة وقابلة للإدارة: UA متصفح مزيف، غياب فرض robots/Crawl-delay برمجيًا، `insecure_fallback` (-k) الخطر، نقطة نهاية handler مخصصة غير موثقة، وقيود الشروط على النسخ/إعادة النشر/العرض العلني والربط التي تستلزم موافقة مسبقة عند أي أرشفة أو نشر مستقبلي.

## Required changes / Mitigations

**مطلوب:**
1. استبدال `common.UA` المزيف و`BROWSER_HEADERS` بوكيل وصفي مثل `t3meem-archive/1.0 (+URL/contact)`.
2. تعطيل `insecure_fallback` (`curl -k`) افتراضيًا أو جعله صريحًا اختياريًا بعد تسجيل الخطأ؛ TLS سليم لـ geosa.
3. إضافة فحص `robots.txt` وفق RFC 9309 وطول المطابقة واحترام Crawl-delay برمجيًا قبل الجلب، وعدم الاعتماد على أن `/_layouts/` سيبقى معلّقًا.
4. عدم إعادة استضافة PDF/HTML كاملة أو نشر مقتطفات كاملة علنًا من geosa دون موافقة خطية مسبقة؛ الاكتفاء بالبيانات الوصفية/الرابط للمصدر الرسمي مع الإسناد، ومراجعة/طلب إذن بخصوص إنشاء الروابط وفق قسم «الروابط من وإلى بوابتنا».

**تخفيفات مستمرة:**
- الإبقاء على الوتيرة المنخفضة والكاش وعدم تشغيل harvester متزامن/ضخم على geosa.gov.sa.
- توثيق أن `HomepageHandler.handler` واجهة عرض عامة من `custom.js` وليست تجاوزًا، وتفضيل المصادر الستاتيكية عند تغيرها.
- الاحتفاظ بالإسناد ورابط المصدر الرسمي لأي مرجع مستقبلي، ومراجعة ترخيص البيانات المفتوحة إن استُخدمت مجموعاتها فعلًا.
- متابعة إصلاح مخالفة شروط بوادر ضمن تدقيق `id=bawadir` (GLOBAL/SHARED)، وإعادة التدقيق عند أي تغيير في robots/الشروط.

## Evidence quotes

- **robots.txt** (`https://geosa.gov.sa/robots.txt`, HTTP 200, 980 bytes):
  `User-agent: *` / `Allow: /` / `# Disallow: /_layouts/` / `Disallow: /_vti_bin/` / … / `Disallow: /*/search.aspx` / `Sitemap: https://www.geosa.gov.sa/sitemap.xml` — لا Crawl-delay؛ `/_layouts/` تعليق.
- **واجهة JSON** (`HomepageHandler.handler?...`): `HTTP 200 application/json; charset=utf-8; 57,969 bytes; 89 items; Pages=1` — مسار مسموح.
- **شروط الاستخدام — القيود** (`ar/controlAndcompliance/Pages/terms.aspx`):
  «استخدام أية وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لموقع الهيئة.» و«القيام بأي إجراء يفرض حملاً غير معقول أو كبير أو بصورة غير مناسبة على البنية التحتية لموقع الهيئة.»
- **شروط الاستخدام — الروابط**:
  «باستثناء ما هو وارد أدناه، يمتنع عليك نقل أو نسخ أو إنشاء روابط إلكترونية ببوابة الهيئة العامة للمساحة والمعلومات الجيومكانية أو أي من محتوياتها، أو عرض أي منها في إطار. يجب عليك تقديم طلب محدد، والحصول على موافقة الهيئة العامة للمساحة والمعلومات الجيومكانية قبل إنشاء روابط إلكترونية لهذه البوابة...»
- **شروط الاستخدام — حقوق الملكية**:
  «وباستثناء ما يبين خلاف ذلك، لا يجوز لك بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو استنساخ أو إعادة طبع أو تحميل أو إعلان أو نقل أو توزيع أو العرض بصورة علنية أو تحرير أو إنشاء أعمال مشتقة من أي مواد أو محتويات من هذه البوابة للجمهور أو لأغراض تجارية، دون الحصول على الموافقة الخطية المسبقة من الهيئة العامة للمساحة والمعلومات الجيومكانية...»
- **النسخة الإنجليزية** (`en/controlAndcompliance/Pages/terms.aspx`):
  «Using any method, software, or procedure to interfere with or attempt to interfere with the proper operation of the Authority's website. Taking any action that imposes an unreasonable, excessive, or inappropriate load on the infrastructure of the Authority's website.» و«you may not sell, license, lease, modify, copy, reproduce, republish, upload, advertise, transmit, distribute, publicly display, edit, or create derivative works from any materials or content on this Portal for public or commercial purposes without obtaining the prior written approval...»
- **البيانات المفتوحة** (`ar/Pages/Open_data.aspx`):
  «هي البيانات التي يمكن لأي شخص استخدامها بحرية دون قيود فنية أو مالية أو قانونية. كما يمكن إعادة استخدامها وتوزيعها مع مراعاة متطلبات ترخيص البيانات المفتوحة... تضمين نسخة من إشعار حقوق النشر وترخيص البيانات المفتوحة عند نقل أو نشر البيانات.»
- **شروط بوادر (GLOBAL/SHARED)** (`https://bawadir.io/en/terms`, HTTP 200, 23,919 bytes):
  «You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; ...»

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id geosa
```
