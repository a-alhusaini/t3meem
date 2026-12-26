# nrrc — هيئة الرقابة النووية والإشعاعية (NRRC) (nrrc.gov.sa)

- **id:** `nrrc`
- **authority:** هيئة الرقابة النووية والإشعاعية (NRRC)
- **listing:** https://nrrc.gov.sa/
- **audited:** 2026-12-26
- **verdict:** **conditional**

## Approach

فُحصت الجهة `nrrc` (authority=هيئة الرقابة النووية والإشعاعية، method=manual، listing=https://nrrc.gov.sa/) عبر:
- `_data/fetch_profiles/nrrc.json` و`docs/fetch/nrrc.md` (البروفايل الوحيد المباشر للموقع، strategy=`html-section`).
- مدخل `_data/authorities.json` (`id=nrrc`, `bawadir_id=nrrc`, notes: أُضيف من مقارنة سجل بوادر (78 جهة)).
- `_data/tos_profiles/_template.json` و`docs/tos/README.md`.
- السكربتات المشتركة: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، وفحص `probe_authorities.py` و`bawadir_probe.py` و`_data/feeds.json` وسكربتات الحصاد (`sources.py`، `auto_ingest.py`، `sync_originals.py`) للتأكد من عدم وجود حاصد مخصص لـ nrrc.
- الحالة المحفوظة: `_data/inspection_state.json`، `_data/authority_probe.json`، `_data/coverage.json`، `_data/bawadir_window.json`، `_data/circulars.json`، `_data/manual_items.json`، `_data/arbiter_items.json`، وقائمة `git ls-files assets`.
- تحقق حي في 2026-12-26 عبر `curl` وPython (`common.fetch_page`) مع TLS متحقق (`ssl_verify_result=0`، `tls_insecure=false`) دون `-k`. لم يُعدَّل أي سكربت أو بروفايل.

**جرد الـendpoints الحية المستخدمة (المضيف الرسمي الوحيد `nrrc.gov.sa`):**
- `_data/fetch_profiles/nrrc.json → fetch_urls` (يجلبها `inspect_websites.py` و`verify_site_profile.py --live` عبر `common.fetch_page`):
  1. `https://nrrc.gov.sa/ar/الإطار-القانوني/اللوائح-الفنية/` — HTTP 200، 125,113 بايت مفكوكة، 178 رابطًا، 62 href PDF (46 فريدًا؛ منها `nrrc-r-NN_rev-01_ar.pdf` ونسخ قديمة).
  2. `https://nrrc.gov.sa/ar/الإطار-القانوني/الأدلة-الإرشادية/` — HTTP 200، 97,963 بايت، 145 رابطًا، 26 href PDF.
  3. `https://nrrc.gov.sa/ar/الإطار-القانوني/الأنظمة-النووية-واللوائح-التنفيذية/` — HTTP 200، 94,849 بايت، 130 رابطًا، 6 PDF.
  4. `https://nrrc.gov.sa/ar/المركز-الإعلامي/الأخبار/` — HTTP 200، 322,459 بايت، 124 رابطًا، 0 PDF.
- صفحة مكتشفة يتابعها `inspect_websites.py` ضمن `follow=2` من الصفحة الأولى: `https://nrrc.gov.sa/ar/الإطار-القانوني/اللوائح-الفنية-الخاصة/` (مسجلة في `inspection_state` HTTP 200، 96,109 بايت).
- `_data/authorities.json` listing `https://nrrc.gov.sa/` — يجلبها `probe_authorities.py` (طلب واحد) وتسجلها الحالة (`HTTP 200`, `tls_insecure=false`, `capability=page-no-circ`). `www.nrrc.gov.sa` يحوّل إلى `nrrc.gov.sa`.
- `discovered.circular_urls` (موثقة في البروفايل ولا تنزّلها السكربتات الحالية): 4 أصول PDF أعادت HTTP 200 `application/pdf` — `https://nrrc.gov.sa/media/urhhiglh/nrrc-r-03_rev-01_ar.pdf` (1,685,052 بايت)، `.../x1vnsgo0/nrrc-r-01_rev-01_ar.pdf` (3,237,349)، `.../bkphwix2/development-of-security-plan-for-radioactive-materialv012233.pdf` (584,377)، `.../4o0p3kxp/نظام-الرقابة-2.pdf` (408,794) — وصفحة خبر `/ar/القوائم/الأخبار/البوابة-الموحدة-للخدمات-الرقمية/` (HTTP 200 HTML 12,246 بايت).
- `https://nrrc.gov.sa/robots.txt` (فحص امتثال) و`https://nrrc.gov.sa/sitemap.xml` (HTTP 200 application/xml 52,061 بايت، 136 `<loc>`، معلن في robots وغير مستخدم).
- لا توجد خلاصات RSS/Atom ولا أي مدخل nrrc في `_data/feeds.json`، ولا JSON API، ولا SharePoint `_api`، ولا Next.js `_next/data`، ولا Strapi، ولا search proxy، ولا تنزيل PDF/HTML من قبل أي سكربت في nrrc. لا حاصد مخصص لـ nrrc في `sources.py`/`auto_ingest.py`/`sync_originals.py`.

## Robots.txt

- **https://nrrc.gov.sa/robots.txt** → HTTP/2 **200** `text/plain`، **369 بايت**، `Last-Modified: Mon, 21 Sep 2026 06:18:18 GMT`. لا يوجد `Crawl-delay`.
- المحتوى:
  - `User-agent: *`
  - `Allow:/` (بلا مسافة بعد النقطتين؛ صيغة RFC 9309 تسمح بذلك اختياريًا)
  - `Disallow: /umbraco`، `/umbracobackoffice`، `/App_Plugins`، `/bin`، `/config`، `/umbraco_client`، `/Views`
  - `Sitemap: https://nrrc.gov.sa/sitemap.xml`
- **تقييم RFC 9309 longest-match** لكل من `common.UA` المزيف (Chrome/122) ولأي وكيل وصفي مثل `t3meem-tos-audit/1.0`: كلاهما يخضع لمجموعة `User-agent: *`. جميع المسارات المستخدمة فعليًا — `/`، `/ar/...` (الأقسام الأربعة + صفحة `اللوائح-الفنية-الخاصة` المكتشفة)، `/media/.../*.pdf` (كروابط/فحص)، وصفحات الشروط — أطول قاعدة مطابقة لها هي `Allow:/` (طول 1) ولا يطابقها أي `Disallow` => **Allowed**. لا يوجد **أي مسار Disallowed مستخدم**. حتى لو تجاهل محلل صارم السطر `Allow:/` بلا مسافة فلا توجد قاعدة `Disallow` مطابقة فتظل المسارات مسموحة. مسارات `/umbraco` ونحوها محجوبة وغير مستخدمة.
- `common.fetch_page`/`_curl_once` لا يقرآن robots.txt ولا يطبقان RFC 9309 أو `Crawl-delay` برمجيًا (بحث نصي: لا ذكر لـ robots/Crawl-delay خارج `verify_tos_profile.py`)، والاعتماد على هذا الفحص اليدوي.

## Terms of Service

- **https://nrrc.gov.sa/ar/عام/شروط-الاستخدام/** → HTTP 200 HTML **86,829 بايت** (آخر تعديل 24/09/2026)، والنسخة الإنجليزية **https://nrrc.gov.sa/en/generic/terms-of-use/** → HTTP 200 HTML **65,656 بايت**.
  - لا يوجد بند صريح يمنع scraping/crawling/bots/data mining.
  - «إن الموقع الإلكتروني الخاص بهيئة الرقابة النووية والإشعاعية وما فيه من خدمات ومواقع فرعية أخرى متاح للإستخدام الشخصي...»
  - قيود الاستخدام تشمل: «تحميل أو رفع ملفات تحتوي على برمجيات أو مواد أو بيانات أو معلومات أخرى ليست مملوكة لك، أو لا تملك ترخيصاً بشأنها»، «استخدام أية وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لموقع الهيئة»، «القيام بأي إجراء يفرض حملاً كبيراً على البنية التحتية للموقع الإلكتروني»، «القيام بكل ما من شأنه التأثير على سلامة المعلومات في الموقع أو موثوقيتها أو استمرار توفرها».
  - الإنجليزية: «...available for personal use»، «Uploading or downloading files that contain software, materials, data, or information that you do not own or for which you do not have a valid license»، «Using any means, software, or procedure to intercept or attempt to intercept the proper operation of the Commission’s website»، «Taking any action that imposes an excessive load on the website’s infrastructure».
- **حقوق الملكية الفكرية — https://nrrc.gov.sa/ar/عن-الهيئة/حقوق-الملكية-الفكرية/** (HTTP 200 HTML 82,096 بايت، آخر تعديل 22/09/2026) و**https://nrrc.gov.sa/en/about-nrrc/intellectual-property-rights/** (HTTP 200 HTML 64,566 بايت):
  - «جميع المحتويات والمواد المنشورة على الموقع الإلكتروني... مملوكة للهيئة أو مرخص للهيئة باستخدامها... ويجوز الاطلاع على محتوى الموقع والاستفادة منه للأغراض الشخصية أو غير التجارية، شريطة عدم تحريفه أو استخدامه على نحو يوهم بصدوره من غير الهيئة، مع الإشارة إلى الهيئة بوصفها مصدرًا للمحتوى عند إعادة الاستخدام المسموح به. ولا يجوز نسخ أو إعادة إنتاج أو تعديل أو نشر أو توزيع أو استغلال أي جزء من محتوى الموقع لأغراض تجارية أو مؤسسية أو إعلامية دون موافقة خطية مسبقة من الهيئة».
  - English: «The website content may be accessed and used for personal or non-commercial purposes, provided that it is not altered or used in a manner that implies it was issued by any entity other than the Commission. Proper attribution to the Commission as the source must be given when reuse is permitted. No part of the website content may be copied, reproduced, modified, published, distributed, or otherwise exploited for commercial, institutional, or media purposes without prior written consent from the Commission.»
- **البيانات المفتوحة — https://nrrc.gov.sa/ar/البيانات-المفتوحة-والمصادر-العامة/البيانات-المفتوحة/** و**https://nrrc.gov.sa/en/open-data/open-data/** (HTTP 200): تجيز إعادة استخدام البيانات المفتوحة بشرط الإسناد وعدم التحريف وعدم الإيحاء بصفة رسمية وعدم الاستخدام غير المشروع، لكنها تخص مجموعات البيانات المفتوحة المنشورة عبر البوابة الوطنية (XLS/CSV/JSON/XML) وليست ترخيصًا عامًا لكل اللوائح/الأخبار.
- **سياسة الخصوصية** (`/ar/عام/سياسة-الخصوصية/` و`/en/generic/privacy-policy/`، HTTP 200) تذكر جمع IP/URL/Referral/التواريخ والكوكيز لأغراض الأمن والحماية ومراقبة النشاط ومنع الوصول غير المصرح به.
- **حدود المسؤولية** (`/ar/عن-الهيئة/حدود-المسؤولية/`، HTTP 200 HTML 82,219 بايت) تخلي مسؤولية الهيئة عن أي خسارة/ضرر من استخدام الموقع أو الاعتماد على محتواه.
- لا توجد صفحة شروط API أو سياسة استخدام آمن منفصلة؛ `/terms` و`/privacy` و`/policies` أعادت 404.

## Findings

1. **robots.txt:** المسارات المستخدمة كلها Allowed وفق RFC 9309 longest-match؛ لا مسار Disallowed ولا Crawl-delay. ملاحظة شكلية: `Allow:/` بلا مسافة بعد النقطتين ولا تؤثر على النتيجة.
2. **شروط الاستخدام:** لا منع صريح للحصد الآلي/الروبوتات، لكن الاستخدام مقيد بالاستخدام الشخصي ومنع اعتراض التشغيل والحمل الكبير والإخلال بسلامة المعلومات/استمرار توفرها. بند «تحميل أو رفع ملفات ... ليست مملوكة لك أو لا تملك ترخيصاً بشأنها» واسع ومحتمل الالتباس بشأن تنزيل أصول PDF مستقبلًا.
3. **حقوق النشر/إعادة الاستضافة:** الأرشيف الحالي لا يعيد استضافة أي أصل من nrrc.gov.sa — لا عناصر nrrc في `_data/circulars.json` (50)، ولا `_data/manual_items.json` (29)، ولا `_data/arbiter_items.json` (21)، ولا أصول nrrc في `assets/` (`git ls-files assets`). `_data/coverage.json` يسجل `auth:nrrc` مرشحًا واحدًا `excluded` و0 `archived`. البروفايل يوثّق PDFs ولا تنزّلها السكربتات؛ أي أرشفة عامة مستقبلية لـ PDF/HTML كاملة أو صور/أخبار ستلامس منع النسخ/النشر/التوزيع لأغراض تجارية أو مؤسسية أو إعلامية دون موافقة خطية مسبقة.
4. **سلوك السكربتات:** `common.UA` متصفح Chrome/122 مزيف مع `BROWSER_HEADERS`؛ الموقع يستجيب HTTP 200 لوكيل وصفي `t3meem-tos-audit/1.0`. لا فحص robots/Crawl-delay برمجيًا. `insecure_fallback=True` يسقط صامتًا إلى `curl -k` عند أخطاء TLS لكنه لم يُستخدم حيًا لأن TLS يتحقق (`ssl_verify_result=0`، `tls_insecure=false`). لا تجاوز CAPTCHA/login/paywall/WAF ولا ترويسات سرية ولا POST ولا API داخلي (`_api`/`_next/data`/Strapi/search proxy)؛ GET عام لصفحات HTML ثابتة من Umbraco. الوتيرة منخفضة (~4-6 طلبات/فحص لـ nrrc، `probe_authorities` طلب واحد، `verify_site_profile --live` 4 طلبات، كاش 900s، `retries=1`، `timeout=35`، و`ThreadPoolExecutor(12)` موزع على كل الجهات) لكن لا حد معدل لكل مضيف.
5. **GLOBAL/SHARED — بوادر:** `nrrc` يظهر ضمن 78 جهة في `https://bawadir.io/en/regulators` وفي `_data/bawadir_window.json` بـ3 عناصر داخل النافذة (`Press Release`×2 و`Unclassified`×1، `source` إلى nrrc.gov.sa)، وصفحة `https://bawadir.io/en/regulators/nrrc?from=2026-09-21&to=2026-12-22&sort=newest` أعادت HTTP 200 HTML 7,172 بايت و`data-pages="1"` و3 أدوات `nrrc-*`. `bawadir_probe.py` يجلبها آليًا ضمن كل تشغيل. شروط بوادر `/en/terms` البند 8(b) تحظر `scrape, crawl, or use any robot or automated means to access the Service` و8(a) تحظر النسخ/إعادة النشر/التوزيع خارج الاستخدام الداخلي؛ هذه مخالفة GLOBAL/SHARED مسجلة في تدقيق `id=bawadir` ولا تحدد حكم `nrrc` لأن له بروفايل رسمي مباشر وفحصًا مستقلًا (وليس scraped exclusively via aggregator). لا يظهر nrrc في `arbiter_items` ولا `watch_state` ولا `feeds.json`.
6. **التغطية والاتساق:** `auth:nrrc` في `coverage.json` يعتمد على لقطة بوادر («فُحص عبر لقطة بوادر (النافذة): 3 إصدارًا — other×3؛ لا تعاميم/Circular») ولا يوجد `sweep_log.authorities.nrrc` مؤرخ؛ `inspection_state.json` (2026-12-22) status=ok، HTTP 200، 3 صفحات، `tls_insecure=false`، `new=[]`؛ `verify_site_profile.py --repo . --id nrrc --live` نجح 4/4 بلا أخطاء.

## Verdict

**conditional** — لا يوجد تعارض مع robots.txt (كل المسارات المستخدمة Allowed ولا Crawl-delay) ولا منع صريح للحصد الآلي في شروط الاستخدام، والأرشيف الحالي لا يعيد نشر أي أصل من nrrc.gov.sa ولا يستخدم تجاوزًا أمنيًا أو TLS غير متحقق. لكن المخاطر قائمة وقابلة للإدارة: UA متصفح مزيف، غياب فحص robots/Crawl-delay برمجيًا، `insecure_fallback (-k)` افتراضي، شروط استخدام تقيد الاستخدام بالشخصي/غير التجاري وتشترط الإسناد/عدم التحريف وتمنع النسخ/النشر/التوزيع لأغراض تجارية أو مؤسسية أو إعلامية دون موافقة خطية (خطر أي إعادة استضافة مستقبلية للـ PDF/HTML/الأخبار)، وبند واسع حول تحميل ملفات غير مملوكة/مرخصة، والاعتماد على لقطة بوادر في التغطية. الحكم `conditional` وليس `noncompliant` لأن المخالفة الوحيدة الصريحة (شروط بوادر) تخص المجمّع المشترك ولا تُنسب لهذا الموقع الذي له بروفايل رسمي مباشر.

## Required changes / Mitigations

**تغييرات مطلوبة:**

- استبدال `common.UA` المزيف (Chrome/122) و`BROWSER_HEADERS` بوكيل وصفي صادق مثل `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)` وإزالة محاكاة المتصفح؛ `nrrc.gov.sa` يستجيب 200 لوكيل وصفي.
- إضافة فحص robots.txt وفق RFC 9309 (مطابقة UA + مجموعات + longest-match + Allow/Disallow) واحترام `Crawl-delay` برمجيًا في `common.fetch_page` أو طبقة تُستدعى قبل أي جلب؛ تخطي/رفض أي مسار Disallowed تلقائيًا وعدم استخدام `/umbraco` `/umbracobackoffice` `/App_Plugins` `/bin` `/config` `/umbraco_client` `/Views`.
- تعطيل `insecure_fallback` (`curl -k`) افتراضيًا أو جعله صريحًا اختياريًا مع تسجيل السبب؛ TLS لـ nrrc.gov.sa يتحقق (`ssl_verify_result=0`).
- عدم إعادة استضافة أو نشر PDF/HTML/صور/أخبار كاملة من nrrc.gov.sa علنًا دون موافقة خطية مسبقة؛ الاكتفاء بالميتاداتا ورابط المصدر الرسمي مع إسناد ظاهر وعدم تحريف/إيحاء بغير الهيئة والاستخدام في حدود شخصي/غير تجاري. أي إضافة مستقبلية لعناصر nrrc إلى `assets/pdf` أو `assets/html` تتطلب إذنًا كتابيًا موثقًا.
- تجنب تنزيل أصول `/media/*.pdf` أو الأخبار برمجيًا في الفحص الدوري ما دام بند «ملفات ليست مملوكة لك أو لا تملك ترخيصاً بشأنها» قائمًا وبلا إذن؛ إبقاء البروفايل على صفحات الأقسام العامة أو فحص الروابط دون حفظ الملفات، وتوثيق ذلك في `docs/fetch/nrrc.md`.
- إضافة حد معدل/فاصل زمني لكل مضيف (تأخير 1–2 ثانية وحد تزامن 1 لـ nrrc) وتقليل إعادة المحاولات على الأخطاء العابرة؛ وعدم تشغيل `verify_site_profile --live` المتكرر بلا داعٍ التزامًا ببند الحمل الكبير/استمرار التوفر.
- عدم الاعتماد على لقطة بوادر وحدها لتغطية `auth:nrrc`؛ تسجيل فحص رسمي/يدوي مؤرخ في `sweep_log.authorities.nrrc` أو اعتماد نتيجة الفحص الرسمي المباشر مع أولوية `nrrc.gov.sa`.
- معالجة مخالفة شروط بوادر (البند 8(b)/(a)) في تدقيق `id=bawadir` (إيقاف `bawadir_probe.py`/الوصول الآلي أو الحصول على إذن كتابي من `hello@bawadir.io`)؛ مخالفة GLOBAL/SHARED لا تُنسب لحكم nrrc.
- إعادة التدقيق عند تغيير robots.txt أو الشروط/حقوق الملكية أو إضافة عناصر nrrc إلى الأرشيف العام.

**تخفيفات قائمة:**

- الإبقاء على وتيرة الجلب المنخفضة الحالية (~4-6 طلبات/فحص لـ nrrc) مع الكاش 900s و`retries=1`.
- الإبقاء على TLS متحقق بلا `-k` فعلي وعدم أي تجاوز CAPTCHA/login/paywall/WAF أو API داخلي.
- الاكتفاء بالصفحات العامة المسموحة في robots وعدم حفظ PDF/HTML كاملة في الأرشيف العام.
- الإبقاء على الإسناد ورابط المصدر الرسمي وعدم التعديل في أي مرجع مستقبلي.

## Evidence quotes

- `https://nrrc.gov.sa/robots.txt` (HTTP/2 200 text/plain، 369 بايت): `User-agent: * / Allow:/ / Disallow: /umbraco / Disallow: /umbracobackoffice / Disallow: /App_Plugins / Disallow: /bin / Disallow: /config / Disallow: /umbraco_client / Disallow: /Views / Sitemap: https://nrrc.gov.sa/sitemap.xml` — بلا Crawl-delay؛ جميع المسارات المستخدمة Allowed وفق RFC 9309 longest-match.
- `https://nrrc.gov.sa/ar/عام/شروط-الاستخدام/` (HTTP 200 HTML 86,829 بايت، آخر تعديل 24/09/2026): «إن الموقع الإلكتروني الخاص بهيئة الرقابة النووية والإشعاعية وما فيه من خدمات ومواقع فرعية أخرى متاح للإستخدام الشخصي...» و«استخدام أية وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لموقع الهيئة» و«القيام بأي إجراء يفرض حملاً كبيراً على البنية التحتية للموقع الإلكتروني» و«تحميل أو رفع ملفات تحتوي على برمجيات أو مواد أو بيانات أو معلومات أخرى ليست مملوكة لك، أو لا تملك ترخيصاً بشأنها».
- `https://nrrc.gov.sa/en/generic/terms-of-use/` (HTTP 200 HTML 65,656 بايت): «...available for personal use» و«Taking any action that imposes an excessive load on the website’s infrastructure.»
- `https://nrrc.gov.sa/ar/عن-الهيئة/حقوق-الملكية-الفكرية/` (HTTP 200 HTML 82,096 بايت): «ويجوز الاطلاع على محتوى الموقع والاستفادة منه للأغراض الشخصية أو غير التجارية، شريطة عدم تحريفه أو استخدامه على نحو يوهم بصدوره من غير الهيئة، مع الإشارة إلى الهيئة بوصفها مصدرًا للمحتوى عند إعادة الاستخدام المسموح به. ولا يجوز نسخ أو إعادة إنتاج أو تعديل أو نشر أو توزيع أو استغلال أي جزء من محتوى الموقع لأغراض تجارية أو مؤسسية أو إعلامية دون موافقة خطية مسبقة من الهيئة».
- `https://nrrc.gov.sa/en/about-nrrc/intellectual-property-rights/` (HTTP 200 HTML 64,566 بايت): «No part of the website content may be copied, reproduced, modified, published, distributed, or otherwise exploited for commercial, institutional, or media purposes without prior written consent from the Commission.»
- `https://nrrc.gov.sa/ar/البيانات-المفتوحة-والمصادر-العامة/البيانات-المفتوحة/` (HTTP 200 HTML 95,122 بايت): «يلتزم مستخدم البيانات بالإشارة إلى مصدر المعلومات التي تم إعادة استخدامها للمحافظة على الملكية الفكرية للبيانات ومصداقيتها وصحة مصدرها» — تخص البيانات المفتوحة (XLS/CSV/JSON/XML) عبر البوابة الوطنية.
- `https://nrrc.gov.sa/ar/عن-الهيئة/حدود-المسؤولية/` (HTTP 200 HTML 82,219 بايت): «ويكون استخدام الموقع وما يتضمنه من معلومات أو خدمات على مسؤولية المستخدم، ولا تتحمل الهيئة أي مسؤولية عن أي خسارة أو ضرر ينشأ عن استخدام الموقع أو تعذر استخدامه أو الاعتماد على محتواه».
- `https://nrrc.gov.sa/ar/الإطار-القانوني/اللوائح-الفنية/` (HTTP 200، 125,113 بايت مفكوكة عبر `common.fetch_page`، `tls_insecure=false`): 178 رابطًا و62 href PDF (46 فريدًا)؛ وصفحة `https://nrrc.gov.sa/ar/المركز-الإعلامي/الأخبار/` (HTTP 200، 322,459 بايت، 0 PDF).
- `https://nrrc.gov.sa/media/urhhiglh/nrrc-r-03_rev-01_ar.pdf` (HTTP 200 application/pdf، 1,685,052 بايت، `ssl_verify_result=0`) — مثال على روابط discovered الموثقة وغير المنزّلة آليًا.
- `https://nrrc.gov.sa/sitemap.xml` (HTTP 200 application/xml، 52,061 بايت، 136 `<loc>`) — معلن في robots وغير مستخدم في أي سكربت.
- `https://nrrc.gov.sa/` (HTTP 200، `ssl_verify_result=0`، ووكيل `t3meem-tos-audit/1.0` مقبول) — `www.nrrc.gov.sa` يحوّل إلى `nrrc.gov.sa`.
- `https://bawadir.io/en/terms` (HTTP 200، 7,739 بايت wire)، البند 8: «You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.»
- `https://bawadir.io/en/regulators/nrrc?from=2026-09-21&to=2026-12-22&sort=newest` (HTTP 200 HTML 7,172 بايت، `data-pages="1"`): الأدوات `nrrc-019517616b5a` و`nrrc-7dc03230e042` و`nrrc-cb15ade7582e`؛ و`_data/bawadir_window.json` يحوي 3 عناصر `regulator=nrrc`.

## Proof command

```sh
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id nrrc
```

يجب أن يطبع `OK   nrrc` ويخرج بالرمز 0.