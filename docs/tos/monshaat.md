# تدقيق الشروط وrobots.txt — الهيئة العامة للمنشآت الصغيرة والمتوسطة (monshaat)

**المعرّف:** `monshaat` · **الجهة:** الهيئة العامة للمنشآت الصغيرة والمتوسطة (منشآت) · **تاريخ التدقيق:** 2026-12-26 · **الحكم:** `conditional`

## Approach

فُحصت مصادر الموقع الرسمي فقط: `_data/fetch_profiles/monshaat.json`، مدخل `monshaat` في `_data/authorities.json` (`method: manual`)، `docs/fetch/monshaat.md`، و`_data/feeds.json` (لا يحوي monshaat)، والسكربتات التي تلمس الموقع: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، `probe_authorities.py`، إضافة إلى `_data/inspection_state.json` و`_data/authority_probe.json` و`_data/sweep_log.json` و`_data/coverage.json`. جُردت كل الروابط الحية: المضيفان `monshaat.gov.sa` (الصفحات/JSON:API/الخريطة/السياسات) و`www.monshaat.gov.sa` (ملفات PDF تحت `/sites/default/files/`). لا SharePoint `_api` ولا `_next/data` ولا Strapi ولا search proxy. واجهة `pservices.monshaat.gov.sa` (Real Time API للبيانات المفتوحة) مذكورة في صفحة `/ar/node/12768` فقط ولا يستخدمها البروفايل أو أي سكربت. لا توجد مكوّنات arbiter/bawadir/rufof لهذه الجهة (monshaat غير موجود في `_data/bawadir_window.json` ولا `_data/arbiter_items.json` ولا `_data/watch_state.json`).

جرد المسارات الحية (طلبات 2026-12-26، TLS `ssl_verify_result=0`):

- `https://monshaat.gov.sa/` → 200 نهائي `/ar` HTML 164,570 بايت.
- `https://monshaat.gov.sa/jsonapi` → `/ar/jsonapi` 200 `application/vnd.api+json` 143,087 بايت و`data=[]` (بخلاف ذكر 1013 نوع مورد في summary البروفايل).
- `https://monshaat.gov.sa/jsonapi/node/regulate?sort=-created&page%5Blimit%5D=50` → `/ar/jsonapi/node/regulate` 200 104,469 بايت و18 عنصراً؛ أولها خبر لوائح 2026-11-26 مع `field_regulate_link.uri` إلى PDF.
- `https://monshaat.gov.sa/ar/regulations` → 200 HTML 139,194 بايت و4 روابط PDF مباشرة (`?page=0/1`).
- `https://monshaat.gov.sa/jsonapi/node/content_type_news?sort=-created&page%5Blimit%5D=50` → 200 1,601,562 بايت و49 عنصراً مع `links.next` إلى `page[offset]=50&page[limit]=50`.
- `https://monshaat.gov.sa/ar/news-posts-list` → 200 HTML 141,147 بايت.
- `https://monshaat.gov.sa/sitemap.xml` → `/ar/sitemap.xml` 200 `text/xml` 255,602 بايت و1,145 `<loc>` منها 1,117 `/ar/node`.
- `/ar/node/427326` و`/ar/node/536384` و`/ar/node/13474` → 200 HTML؛ `/ar/sitemap-new` → 200 HTML 329,458 بايت (hint خلاصة في `authority_probe.json` وليس RSS/Atom).
- ملفا PDF: `.../2026-01/Regulation%20of%20the%20Initiative%20for%20Refunding%20Government%20Fees_Revised_Revised_Version%202.0_0.pdf` (200 `application/pdf` 204,575 بايت) و`.../2022-01/SMEs-reg.pdf` (200 `application/pdf` 163,537 بايت).
- `rss.xml` و`/ar/rss.xml` يعيدان 500، و`/feed` و`/atom.xml` و`/ar/feed` و`/api` و`/ar/circulars` تعيد 404/500 حسب `docs/fetch/monshaat.md`؛ لا خلاصات ولا قسم تعاميم.

## Robots.txt

`https://monshaat.gov.sa/robots.txt` و`https://www.monshaat.gov.sa/robots.txt` كلاهما HTTP 200 `text/plain` (2,027 بايت)، بلا `Crawl-delay` وبلا توجيه `Sitemap`. المجموعة الوحيدة `User-agent: *`:

```text
Allow: /core/*.css$ / /core/*.js$ / /core/*.png ... و/profiles/*.css|js|صور
Disallow: /core/
Disallow: /profiles/
Disallow: /README.md
Disallow: /web.config
Disallow: /admin/
Disallow: /comment/reply/
Disallow: /filter/tips
Disallow: /node/add/
Disallow: /search/
Disallow: /user/register
Disallow: /user/password
Disallow: /user/login
Disallow: /user/logout
Disallow: /media/oembed
Disallow: /*/media/oembed
Disallow: /index.php/* (نفس المسارات)
```

وفق RFC 9309 longest-match: كل مسار مستخدم فعلياً أو موثق — `/`، `/ar`، `/jsonapi/node/regulate?...`، `/jsonapi/node/content_type_news?...`، `/ar/regulations`، `/ar/news-posts-list`، `/ar/node/*`، `/sitemap.xml` (`/ar/sitemap.xml`)، `/ar/sitemap-new`، `/sites/default/files/*.pdf` — لا يطابق أي `Disallow`، فهو **Allowed** لكل وكيل ضمن `*` بما فيه `common.UA` (Chrome/122). لا يوجد أي مسار مستخدم محظور. `Crawl-delay`: لا يوجد (`null`). تحقق حي: `curl/8.5.0` وChrome/122 و`t3meem-archive/1.0` كلها أعادت 200 لـ `/robots.txt` و`/jsonapi/node/regulate` و`/ar/terms` بلا WAF وبلا `-k` (`ssl_verify_result=0`).

## Terms of Service

شروط الاستخدام الرسمية في تذييل الموقع:

- **سياسة الاستخدام:** <https://monshaat.gov.sa/ar/terms> (HTTP 200 HTML 149,332 بايت، آخر تحديث 9 أكتوبر 2026) و<https://monshaat.gov.sa/en/terms> (Acceptable Use Policy، HTTP 200 HTML 138,184 بايت، latest changed 9 October 2026).
- **سياسة إخلاء المسؤولية:** <https://monshaat.gov.sa/ar/node/495546> (HTTP 200 HTML 133,115 بايت، 27 أكتوبر 2026) و/en/node/495546 (200).
- **إشعار الخصوصية:** <https://monshaat.gov.sa/ar/policy> و/en/policy (HTTP 200) — للبيانات الشخصية ولا يحظر الحصد.
- **سياسة استخدام البيانات المفتوحة:** <https://monshaat.gov.sa/ar/node/12267> و/en/node/12267 (HTTP 200) — تخص البيانات المفتوحة فقط ولا ترخص الأنظمة/اللوائح أو الأخبار أو PDF.
- الصفحات المرشحة من pre-scan (`/ar/SLA`، `/ar/node/12768`، `/ar/node/13961`→`/ar/node/8883`، `/ar/node/339609`، `/ar/node/12669`، `/ar/eparticipation/alastratyjyt-walsyasat-walanzmt`) فُحصت حياً (200) وليست شروط استخدام للحصد؛ فهرس السياسات يحيل إلى `/ar/terms` و`/ar/policy` و`/ar/node/495546`.

أهم البنود الحرفية:

- البوابة «متاحة لاستخدامك الشخصي» / «available for personal use».
- «استخدام أي وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لبوابة الهيئة العامة للمنشآت الصغيرة والمتوسطة.» / «Using any means, program or procedure to interrupt or attempt to interrupt the proper operation of the portal.»
- «القيام بأي إجراء يفرض حملاً غير معقول أو كبير أو بصورة غير مناسبة على البنية التحتية للبوابة.» / «Taking any action that places an unreasonable, large, or inappropriately heavy load on the portal infrastructure.»
- «... يمنع نقل أو نسخ أي من محتويات بوابة الهيئة العامة للمنشآت الصغيرة والمتوسطة أو إنشاء أي روابط إلكترونية خاصة بها أو عرض أي منها في إطار.» / «Except as mentioned below, it is prohibited to transfer or copy any of the contents of Monsha’at portal, create links to it or display any of the links in a frame.» مع السماح بوضع روابط للموقع في مواقع أخرى غير متعارضة.
- «يمنع منعاً باتاً أي تعديل لأي من محتويات البوابة. كما أن الرسومات والصور في هذه البوابة محمية بموجب حقوق النشر، ولا يجوز استنساخها أو استغلالها بأي طريقة كانت دون موافقة خطية مسبقة من الهيئة...» / «You are strictly prohibited from changing any part of the portal. Moreover, graphics and photos in the portal are protected under copyrights and may not be copied or utilized in any way without the prior written consent of Monsha’at in Saudi Arabia.»
- لا يوجد بند صريح بعبارة scraping/crawling/bots/data mining، ولا توجد شروط API مستقلة. واجهتا JSON:API الرسميتان (Drupal) للقراءة على نفس المضيف وليستا SharePoint/Next/Strapi/search proxy.
- سياسة البيانات المفتوحة: «تخضع البيانات المفتوحة لترخيص يحدد الأساس النظامي لاستخدام البيانات المفتوحة وكذلك الشروط والالتزامات والقيود المفروضة على المستخدم» — لا تنطبق على اللوائح/الأخبار/PDF.

## Findings

1. **robots.txt:** جميع المسارات المستخدمة Allowed وفق RFC 9309، بلا Crawl-delay، ولا يوجد مسار Disallowed. `www.monshaat.gov.sa/robots.txt` مطابق.
2. **لا منع صريح للحصد الآلي:** الشروط لا تمنع scraping/crawling بعبارة مباشرة، لكنها تقصر البوابة على الاستخدام الشخصي وتمنع نقل/نسخ أي من المحتويات وتشترط موافقة خطية مسبقة لاستنساخ/استغلال الرسومات والصور. لذلك أي إعادة استضافة علنية كاملة لملفات PDF أو صفحات HTML/نصوص مستقبلاً قد تتعارض مع الشروط.
3. **لا إعادة استضافة حالية:** `_data/circulars.json` (50) و`_data/manual_items.json` (29) لا يحويان أي عنصر monshaat/www.monshaat؛ لا توجد أصول محلية (`assets/` غير موجود). البروفايل يحفظ روابط/بيانات وصفية فقط.
4. **سلوك الجالب:** `common.UA` متصفح مزيف Chrome/122 غير وصفي ولا يذكر t3meem؛ البروفايل `headers=[]`. لا فحص برمجي لـ robots.txt أو Crawl-delay في `common.py`/`inspect_websites.py`/`verify_site_profile.py`/`monitor.py`/`probe_authorities.py`. لا CAPTCHA/تسجيل دخول/paywall/انتحال Googlebot ولا WAF. TLS صالح دون `-k`؛ `insecure_fallback=True` عام غير مفعّل هنا.
5. **الوتيرة:** منخفضة ومهذبة: 5 مصادر بروفايل + حتى صفحتين مكتشفتين، كاش 900 ثانية، `retries=1`، timeout 30–35s، طلبات تسلسلية لكل جهة، `EXCLUDE_EXT` يمنع تنزيل PDF آلياً، `threads=12` على مستوى الجهات في `monitor.py` بلا فاصل صريح لكل مضيف.
6. **JSON:API:** `/jsonapi/node/regulate` (18 عنصراً) و`/jsonapi/node/content_type_news` (49 في الصفحة الأولى مع `links.next`) واجهتان رسميتان عامتان للقراءة؛ لا شروط API مستقلة. الاستخدام معتدل لكن يلزم عدم الزحف الكامل لـ sitemap (1,145 رابطاً) أو كل صفحات الأخبار بلا حاجة.
7. **أنظمة يدوية/سجل:** `authority_probe.json` يسجل `ok=true`، `tls_insecure=false`، `capability=page-no-circ`، و`feeds=[/ar/sitemap-new]` (HTML وليس feed)؛ `inspection_state.monshaat` (2026-12-22) `status=ok` و3 صفحات و`new=[]`؛ `sweep_log.authorities.monshaat` (2026-12-21) `found=[]`؛ `coverage auth:monshaat` مرشح واحد مستبعد.
8. **المجمّعات:** لا ذكر لـ monshaat في `arbiter_items.json` أو `watch_state.json`، و`bawadir_window.json` لا يحوي regulator=monshaat (ذكر monshaat الوحيد رابط خبر saudieng.sa). لا مكوّنات arbiter/bawadir/rufof ولا خرق GLOBAL/SHARED مرتبط.

## Verdict

**`conditional`** — لا يوجد مسار محظور في robots.txt، ولا منع صريح للحصد الآلي، ولا إعادة استضافة علنية حالية لمحتوى monshaat؛ لكن المخاطر قائمة وقابلة للإدارة: UA متصفح مزيف غير وصفي، غياب فحص robots/Crawl-delay برمجياً، غياب شروط API مستقلة لواجهة JSON:API الرسمية، وشروط الاستخدام التي تقصر البوابة على الاستخدام الشخصي وتمنع نقل/نسخ أي من المحتويات وتشترط موافقة كتابية مسبقة لحقوق النشر. لا تستوفي شروط `compliant` (سلوك UA/غياب robots/تحفظ حقوق النشر) ولا `noncompliant` (لا مسار محظور ولا منع صريح ولا إعادة نشر قائمة).

## Required changes / Mitigations

**مطلوب:**
1. استبدال `common.UA` المزيف (Chrome/122) بوكيل وصفي صادق مثل `t3meem-archive/1.0 (+رابط/بريد تواصل)` — المضيف يقبل الوكيل الصادق (200) ولا يحتاج انتحال متصفح.
2. إضافة قراءة robots.txt وتطبيق RFC 9309 longest-match وCrawl-delay برمجياً قبل كل طلب في `common.fetch_page` واستعماله في `inspect_websites.py` و`verify_site_profile.py` و`monitor.py` و`probe_authorities.py`، مع تسجيل وتخطي أي مسار Disallowed.
3. الإبقاء على النشر link-only: عدم إعادة استضافة PDF كامل أو لقطات HTML/نصوص كاملة علناً دون موافقة خطية مسبقة؛ الاكتفاء ببيانات وصفية/مقتطف قصير + رابط المصدر الرسمي + إسناد «الهيئة العامة للمنشآت الصغيرة والمتوسطة (منشآت)»، والالتزام بالاستخدام الشخصي غير التجاري وعدم التعديل أو الإيحاء برعاية رسمية.
4. عدم استخدام الرسومات/الصور إلا بموافقة خطية مسبقة، وطلب إذن كتابي عبر `Info@monshaat.gov.sa` قبل أي أرشفة كاملة مستقبلية وتوثيقه.
5. تقصير/تعطيل السقوط الصامت إلى `curl -k` لـ monshaat (الشهادة سليمة `ssl_verify_result=0`)، وإضافة حد معدل مهذب/فاصل زمني لكل مضيف، وعدم الزحف الكامل للخريطة/الأخبار إلا ضمن النافذة.
6. تصحيح وصف `/jsonapi` في البروفايل (يعيد `data=[]` بعد التحويل إلى `/ar/jsonapi`) وعدم الاعتماد على ذكر 1013 نوع مورد.

**تخفيفات قائمة:**
- الحجم الحالي منخفض (5 مصادر/دورة، كاش 900s، `retries=1`، معالجة تسلسلية، لا تنزيل PDF آلي).
- الأرشيف الحالي link-only بصفر عناصر/أصول monshaat؛ مراجعة الشروط دورياً (آخر تحديث 9 أكتوبر 2026، إخلاء المسؤولية 27 أكتوبر 2026) وتسجيل المراجعة في `sweep_log.json`.
- التحقق الصارم من TLS دون `-k`، وعدم استخدام `pservices.monshaat.gov.sa` أو أي بيانات مفتوحة إلا وفق ترخيصها.
- عرض إسناد الجهة ورابط المصدر الرسمي في أي بطاقة مستقبلية وعدم الاستخدام التجاري.
- لا اعتماد على arbiter/bawadir/rufof لهذه الجهة.

## Evidence quotes

```text
# https://monshaat.gov.sa/robots.txt (HTTP 200 text/plain 2,027 bytes) — نفس المحتوى على www.monshaat.gov.sa
User-agent: *
Allow: /core/*.css$
...
Disallow: /core/
Disallow: /profiles/
Disallow: /README.md
...
Disallow: /admin/
Disallow: /comment/reply/
Disallow: /filter/tips
Disallow: /node/add/
Disallow: /search/
Disallow: /user/register
Disallow: /user/password
Disallow: /user/login
Disallow: /user/logout
Disallow: /media/oembed
Disallow: /*/media/oembed
# لا Crawl-delay ولا Disallow يطابق /jsonapi أو /ar/regulations أو /ar/news-posts-list أو /sitemap.xml أو /ar/sitemap-new أو /sites/default/files/*.pdf
```

```text
# https://monshaat.gov.sa/ar/terms (HTTP 200 HTML 149,332 bytes، آخر تحديث 9 أكتوبر 2026) — و/en/terms (HTTP 200 HTML 138,184 bytes، 9 October 2026)
هذه البوابة الإلكترونية للهيئة العامة للمنشآت الصغيرة والمتوسطة بالمملكة العربية السعودية ... متاحة لاستخدامك الشخصي.
استخدام أي وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لبوابة الهيئة العامة للمنشآت الصغيرة والمتوسطة.
القيام بأي إجراء يفرض حملاً غير معقول أو كبير أو بصورة غير مناسبة على البنية التحتية لبوابة الهيئة العامة للمنشآت الصغيرة والمتوسطة.
... يمنع نقل أو نسخ أي من محتويات بوابة الهيئة العامة للمنشآت الصغيرة والمتوسطة أو إنشاء أي روابط إلكترونية خاصة بها أو عرض أي منها في إطار.
يمنع منعاً باتاً أي تعديل لأي من محتويات البوابة. كما أن الرسومات والصور في هذه البوابة محمية بموجب حقوق النشر، ولا يجوز استنساخها أو استغلالها بأي طريقة كانت دون موافقة خطية مسبقة من الهيئة العامة للمنشآت الصغيرة والمتوسطة بالمملكة العربية السعودية.
# EN AUP: "is available for personal use" / "Using any means, program or procedure to interrupt or attempt to interrupt the proper operation of the portal." / "Except as mentioned below, it is prohibited to transfer or copy any of the contents of Monsha’at portal, create links to it or display any of the links in a frame." / "You are strictly prohibited from changing any part of the portal. Moreover, graphics and photos in the portal are protected under copyrights and may not be copied or utilized in any way without the prior written consent of Monsha’at in Saudi Arabia."
```

```text
# https://monshaat.gov.sa/ar/node/495546 (HTTP 200 HTML 133,115 bytes، 27 أكتوبر 2026) — إخلاء المسؤولية
تبذل الهيئة العامة للمنشآت الصغيرة والمتوسطة «منشآت» العناية اللازمة لضمان دقة المعلومات والخدمات المنشورة عبر موقعها الإلكتروني ... إلا أنها لا تقدم أي ضمان، صريحًا أو ضمنيًا، بشأن اكتمال تلك المعلومات أو دقتها أو ملاءمتها لأي غرض محدد.
```

```text
# https://monshaat.gov.sa/ar/node/12267 (HTTP 200 HTML 139,741 bytes) — سياسة استخدام البيانات المفتوحة
1.7. ترخيص البيانات المفتوحة في المملكة: تخضع البيانات المفتوحة لترخيص يحدد الأساس النظامي لاستخدام البيانات المفتوحة وكذلك الشروط والالتزامات والقيود المفروضة على المستخدم.
# تخص البيانات المفتوحة فقط؛ ليست رخصة للوائح/الأنظمة أو الأخبار أو PDF
```

```text
# Live fetches (2026-12-26، TLS ssl_verify_result=0، UA Chrome/122 وcurl/8.5.0 وt3meem-archive/1.0 كلها 200)
/jsonapi/node/regulate?sort=-created&page[limit]=50 -> /ar/jsonapi/node/regulate HTTP 200 application/vnd.api+json 104,469 bytes; data=18
/jsonapi/node/content_type_news?sort=-created&page[limit]=50 -> HTTP 200 1,601,562 bytes; data=49; links.next=...page[offset]=50&page[limit]=50&sort=-created
/jsonapi -> /ar/jsonapi HTTP 200 application/vnd.api+json 143,087 bytes; data=[]
/ar/regulations HTTP 200 text/html 139,194 bytes; 4 PDF links; ?page=0/1
/ar/news-posts-list HTTP 200 text/html 141,147 bytes
/sitemap.xml -> /ar/sitemap.xml HTTP 200 text/xml 255,602 bytes; 1,145 <loc>; 1,117 /ar/node
/ar/sitemap-new HTTP 200 text/html 329,458 bytes (hint وليس feed)
https://www.monshaat.gov.sa/sites/default/files/2022-01/SMEs-reg.pdf -> 200 application/pdf 163,537 bytes
https://www.monshaat.gov.sa/sites/default/files/2026-01/Regulation%20of%20the%20Initiative%20for%20Refunding%20Government%20Fees_Revised_Revised_Version%202.0_0.pdf -> 200 application/pdf 204,575 bytes
verify_site_profile.py --live: [OK ] monshaat | http=200 bytes=104469 candidates=0 kw=0 | PROFILES total=1 passed=1 failed=0 live=True
```

```text
# سلوك البروفايل والأرشيف والمجمّعات
_data/fetch_profiles/monshaat.json: headers=[]، لا UA مخصص؛ common.UA = Mozilla/5.0 ... Chrome/122.0 Safari/537.36
_data/tos_profiles/_template.json وcommon.py/inspect_websites.py/verify_site_profile.py/monitor.py/coverage_audit.py/probe_authorities.py: لا قراءة لـ robots.txt ولا فرض Crawl-delay
inspection_state.monshaat: checked=2026-12-22T01:55:19 status=ok http_status=200 pages=[/ar, /ar/node/13474, /ar/regulations] circular_links=0 new=[] tls_insecure=false
authority_probe.monshaat: ok=true http_status=200 tls_insecure=false kw_hits=0 pdf_links=2 candidates=[] feeds=[https://monshaat.gov.sa/ar/sitemap-new] capability=page-no-circ
sweep_log.authorities.monshaat: checked=2026-12-21 found=[] notes="لا تعاميم داخل النافذة."
coverage auth:monshaat: candidates=1 archived=0 excluded=1 gaps=0
circulars.json (50) / manual_items.json (29): 0 عناصر monshaat/www.monshaat.gov.sa؛ assets/ غير موجود
bawadir_window.json (1,478 عنصرًا): regulators لا تشمل monshaat؛ arbiter_items.json (21): entities لا تشمل monshaat؛ watch_state.json: sama/ia/moj/momah/hrsd فقط
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id monshaat
```

يجب أن يطبع `OK   monshaat` ويخرج بالرمز 0.
