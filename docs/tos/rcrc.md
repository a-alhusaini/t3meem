# تدقيق شروط الاستخدام وrobots.txt — الهيئة الملكية لمدينة الرياض (`rcrc`)

**الحكم: `conditional`** — المسارات المستخدمة مسموحة في robots.txt ولا يوجد منع صريح للحصد الآلي، لكن شروط الاستخدام تقيد النسخ/إعادة الإنتاج/التوزيع بموافقة كتابية مسبقة والاستخدام بالخاص/غير التجاري، مع مخاطر تشغيلية (UA مزيف، غياب فحص robots/Crawl-delay برمجيًا، insecure_fallback) ومخالفة GLOBAL/SHARED لشروط بوادر. الأرشيف الحالي لا يعيد استضافة محتوى من `rcrc.gov.sa`، والأرشيف الرسمي/الفحص يستخدمان بيانات وصفية وروابط/واجهات عامة فقط.

## Approach

- التدقيق حيّ بتاريخ 2026-12-26 على المضيف الرسمي `https://www.rcrc.gov.sa/` (و`rcrc.gov.sa` يحوّل 301 إلى `www`)، وعلى `bawadir.io` كمكوّن مشترك لأن `rcrc` يظهر فعليًا في لقطة بوادر وتغطيتها.
- فُحصت: `_data/fetch_profiles/rcrc.json`، `docs/fetch/rcrc.md`، مدخل `rcrc` في `_data/authorities.json` (method=manual، bawadir_id=rcrc)، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، السكربتات: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، `harvest_feeds.py`، `bawadir_probe.py`، `probe_authorities.py`، و`_data/feeds.json` (rcrc_rss=/feed/).
- جُردت كل المسارات الحية: مسارات البروفايل الستة (`/wp-json/wp/v2/posts?categories=70...`، `/publications/`، `/publications/feed/`، `/category/news-ar/feed/`، `/sitemap.xml`، `/wp-json/wp/v2/search?...`)، إضافة إلى discovered.feeds (`/feed/`، `/sitemap.rss`، `/en/publications/feed/`) وdiscovered.circular_urls (4 صفحات تفاصيل `/publications/<slug>/` و4 صفحات أخبار و3 ملفات PDF `/static/app/uploads/**/*.pdf`)، ومسارَات الجذر/`/news-ar/`/`/ar/news-ar/` وروابط السياسات. لا SharePoint `_api` ولا Next.js `_next/data` ولا Strapi ولا search proxy. واجهة `/wp-json/wp/v2/*` هي WordPress REST عامة موثقة (الجذر `/wp-json/` يعيد 403 بينما مسارات v2 تعيد 200).
- التحقق الحي عبر `curl` بوكيل وصفي `t3meem-tos-audit/1.0` وبـ`common.py` (UA المزيف)، و`openssl s_client`، و`python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id rcrc --live --json` (نجح: 6/6 مصادر HTTP 200، `tls_insecure=false`).

## Robots.txt

`https://www.rcrc.gov.sa/robots.txt` → **HTTP/1.1 200 text/plain**، 143 بايت مفكوكة (Content-Length مضغوط 111)، `Last-Modified: Sun, 06 Sep 2026 11:15:19 GMT`:

```
User-agent: *
Disallow: /wp-admin/
Allow: /ajax.php

Sitemap: https://www.rcrc.gov.sa/sitemap.xml
Sitemap: https://www.rcrc.gov.sa/sitemap.rss
```

- **Crawl-delay: لا يوجد (null).**
- وفق RFC 9309 longest-match لكل من `common.UA` المزيف (Chrome/122) ولأي وكيل وصفي: المسارات المستخدمة فعليًا (`/`، `/news-ar/`، `/ar/news-ar/`، `/wp-json/wp/v2/posts`، `/wp-json/wp/v2/search`، `/publications/`، `/publications/feed/`، `/category/news-ar/feed/`، `/feed/`، `/sitemap.xml`، `/sitemap.rss`، `/en/publications/feed/`، `/publications/<slug>/`، `/static/app/uploads/**/*.pdf`، وصفحات السياسات) لا تطابق `Disallow: /wp-admin/` ولا `Allow: /ajax.php`، ولا يوجد Disallow مطابق => **Allowed** (الافتراض الافتراضي هو السماح). لا يوجد أي مسار Disallowed مستخدم.
- تحقق حي: `/publications/` و`/wp-json/wp/v2/posts...` و`/wp-json/wp/v2/search...` وغيرها أعادت HTTP 200 (أو 206 مع طلب range) و`ssl_verify_result=0`؛ `/wp-json/` الجذر 403 `rest_forbidden` و`/wp-json/wp/v2/publications` 404 ولا يطابقان Disallow.
- `bawadir.io/robots.txt` → HTTP 200 (283 بايت wire)، `User-agent: * / Allow: / / Disallow: /api/ ...` بلا Crawl-delay؛ مساراتنا `/en/regulators`، `/en/regulators/rcrc?...`، `/en/instruments/rcrc-*`، `/en/terms` مسموحة.
- `my.gov.sa` غير مستخدم بواسطة أي سكربت؛ الصفحه المرتبطة «بيان المشاركة الإلكترونية» أعادت 403 Cloudflare challenge.

## Terms of Service

- **شروط الاستخدام (عربي):** https://www.rcrc.gov.sa/terms-of-use-ar/ — HTTP 200 HTML، 72,991 بايت wire (~244KB مفكوكة)، آخر تعديل **01/07/2026 - 1:07 ص**.
- **Terms of Use (إنجليزي):** https://www.rcrc.gov.sa/en/terms-of-use/ — HTTP 200 HTML، 70,800 بايت wire، آخر تعديل **01/07/2026 - 1:08 am**.
- **لا يوجد بند يمنع scraping/crawling/bots/spider/data mining أو الوصول الآلي** في أي من النسختين (بحث نصي مباشر).
- البنود الحاكمة:
  - «تمنح الهيئة المستخدمين الإذن بزيارة الموقع (بما في ذلك استخدام المحتويات) **فقط للاستخدامات غير التجارية**.»
  - «يمكنك الاستفادة من محتوى الموقع **لاستخدامك الخاص فقط؛ وليس لنسخ المحتوى أو تعديله أو إعادة إنتاجه أو توزيعه دون الحصول على موافقتنا الخطية المسبقة**. أنت توافق على **عدم الاستفادة تجارياً** من محتوى الموقع.»
  - English: «RCRC grants Users the permission to visit the Website (including use the Contents) **solely for non-commercial uses**. … You will access its Contents **solely for Your own private use; and not to copy, amend, reproduce or distribute the Content without obtaining Our prior written consent**. You agree **not to benefit commercially** from the Website Content.»
  - استثناء الصحفيين: «يستثنى من قيود استخدام الموقع الإلكتروني في البند (1) أعلاه مراسلي الأخبار والصحفيين والمراسلين شريطة أن يكون الغرض الحقيقي هو إعداد التقارير الصحفية عن فعاليات الهيئة أو الترويج لها؛ واستخدام المحتوى بشكل عادل؛ وأن يكون استخدام المحتوى مصحوباً بإقرار كافٍ عن الغرض.»
- **سياسة الخصوصية:** `/privacy-policy-ar/` و`/en/privacy-policy/` (200، آخر تعديل 08/11/2026) — تسجل IP/المتصفح/الصفحات والكوكيز للتحليلات والأمن، ولا تمنع الحصد.
- **إخلاء المسؤولية:** `/disclaimer-ar/` (200، آخر تعديل 30/06/2026) — إخلاء مسؤولية عن دقة/موثوقية المحتوى.
- **اتفاقية مستوى الخدمة:** `/service-level-agreement-ar-2/` (200، آخر تعديل 07/07/2026) — بند مسؤوليات المستفيد لبوابة/واجهات البيانات المفتوحة: «الالتزام بقيود معدل الاستهلاك وحماية مفاتيح الوصول (إن وجدت)، والاقتصار على الاستخدام المشروع للبيانات.»
- **البيانات المفتوحة:** `/about-ar/e-participation-ar/open-data-ar/` (200، آخر تعديل 17/06/2026) — إذن استخدام/إعادة نشر البيانات المفتوحة مشروط بترخيص البيانات المفتوحة عبر البوابة الوطنية السعودية، وليس ترخيصًا عامًا لكل محتوى الموقع.
- **تذييل الرئيسية:** «جميع الحقوق محفوظة للهيئة الملكية لمدينة الرياض 2026 ©».
- **my.gov.sa/ar/content/e-participation** (رابط «بيان المشاركة الإلكترونية») — HTTP/2 403 `cf-mitigated: challenge` (Cloudflare `Just a moment...`)، غير مستخدم بواسطة السكربتات.

## Findings

1. **الجرد:** المضيف الرسمي الوحيد المستخدم مباشرة هو `www.rcrc.gov.sa`. البروفايل (strategy=json-api) يستخدم 6 مصادر HTTP؛ `inspection_state.json` (2026-12-22) يسجل صفحات `/` و`/news-ar/` و`/ar/news-ar/` وfeeds مكتشفة `/feed/` و`/comments/feed/`؛ `authority_probe.json` يسجل أيضًا `/sitemap/`؛ `feeds.json` يستخدم `/feed/` عبر `harvest_feeds.py` في `monitor.py`. `/sitemap.rss` و`/en/publications/feed/` موثقان في discovered.feeds. ملفات PDF الثلاثة وصفحات التفاصيل/الأخبار موثقة في `discovered.circular_urls` فقط ولا يحمّلها أي سكربت حالي.
2. **robots/Crawl-delay:** لا مسار Disallowed مستخدم؛ لا Crawl-delay. لكن `common.py`/`inspect_websites.py`/`verify_site_profile.py`/`monitor.py`/`harvest_feeds.py` **لا تفحص robots.txt ولا تطبق Crawl-delay برمجيًا** — الاعتماد على هذا التدقيق اليدوي.
3. **السلوك:** `common.UA` متصفح Chrome/122 مزيف مع `BROWSER_HEADERS` (Accept-Language وUpgrade-Insecure-Requests)؛ الموقع يقبل وكيلًا وصفيًا `t3meem-tos-audit/1.0` ويعيد 200. لا CAPTCHA/login/paywall/WAF bypass ولا POST/auth/ترويسات سرية ولا نقاط API داخلية. TLS متحقق (DigiCert G5، CN=www.rcrc.gov.sa، صالح 2026-12-10..2027-06-26، `ssl_verify_result=0`، `tls_insecure=false`)؛ `insecure_fallback=True` يسقط صامتًا إلى `curl -k` عند أخطاء TLS لكنه لم يُستخدم فعليًا. الوتيرة منخفضة (6 مصادر/فحص، طلب واحد للجذر، طلب واحد لـ`/feed/`، كاش 900s، retries=1، timeout 20–35، ThreadPoolExecutor(12) موزع على كل الجهات وليس 12 اتصالًا متزامنًا على rcrc) لكن لا يوجد حد معدل لكل مضيف و`verify_site_profile --live` يجلب 6 مصادر دون كاش.
4. **حقوق النشر وإعادة الاستضافة:** الأرشيف الحالي **لا يعيد استضافة أي أصل من rcrc**: 0 عناصر في `circulars.json`/`manual_items.json`/`arbiter_items.json`، و0 ملفات rcrc في `assets/` (81 ملفًا)، و`inspection_state` يحفظ فقط عناوين/روابط/بصمات (`keys=[]`، `new=[]`). `coverage.json` يسجل `auth:rcrc` مرشحًا واحدًا excluded («فُحص عبر لقطة بوادر: 87 إصدارًا — other×87؛ لا تعاميم/Circular»). `docs/fetch/rcrc.md` يوثق إمكانية حصد 572 منشورًا و196 إصدارًا و3 PDFs؛ أي تنزيل/حفظ/نشر كامل مستقبلي سيتعارض مع بند «ليس لنسخ المحتوى أو تعديله أو إعادة إنتاجه أو توزيعه دون الحصول على موافقتنا الخطية المسبقة» و«الاستخدام الخاص/غير التجاري». يجب الاكتفاء بالبيانات الوصفية والرابط الرسمي والإسناد أو الحصول على إذن كتابي مسبق.
5. **التغطية والاعتماد على بوادر:** `sweep_log.authorities.rcrc` (2026-12-22) notes «فُحص عبر لقطة بوادر»، و`coverage_audit` يعتمد على اللقطة المحلية لا على فحص HTTP مباشر. لا يظهر rcrc في arbiter/watch/uqn.
6. **GLOBAL/SHARED — بوادر:** `rcrc` مدرج في `_data/bawadir_window.json` بـ**87 عنصرًا** في النافذة 2026-09-21..2026-12-22 (كلها `RCRC · Press Release`، 87 رابط أداة فريدًا، source إلى `rcrc.gov.sa`) وفي `coverage auth:rcrc`. الصفحة الحية `/en/regulators/rcrc?from=2026-09-21&to=2026-12-22&sort=newest` أعادت HTTP 200 HTML 11,268 بايت wire مع `data-pages="2"` و50 أداة في الصفحة 1 و37 في الصفحة 2. شروط بوادر `https://bawadir.io/en/terms` البند 8(b) تحظر «scrape, crawl, or use any robot or automated means to access the Service» و8(a) تحظر النسخ/إعادة النشر/التوزيع خارج الاستخدام الداخلي؛ `bawadir_probe.py` يخالفها. هذه مخالفة GLOBAL/SHARED مسجلة في تدقيق `bawadir` ولا تحدد حكم `rcrc` لأن له بروفايل رسمي مباشر.
7. **Pre-scan:** صفحات `leadership-ar` والأخبار (`sheikh-jaber...`، `tawazoun...`) ليست شروط استخدام بل محتوى/أخبار وأعادت 200/206. صفحات الشروط الفعلية في التذييل: `terms-of-use-ar` (و`en/terms-of-use`)، `privacy-policy-ar` (و`en/privacy-policy`)، `disclaimer-ar`، `accessibilty-policy`، `service-level-agreement-ar-2`، `open-data-ar`.

## Verdict

**`conditional`** — لا يوجد مسار Disallowed في robots.txt ولا بند صريح يمنع الحصد الآلي في شروط الاستخدام، والأرشيف الحالي لا يعيد نشر محتوى rcrc؛ لكن شروط الاستخدام تقصر الاستخدام على الخاص/غير التجاري وتمنع النسخ/التعديل/إعادة الإنتاج/التوزيع دون موافقة كتابية مسبقة (خطر واضح عند أي أرشفة كاملة مستقبلية)، إضافة إلى UA مزيف وغياب فحص robots/Crawl-delay البرمجي و`insecure_fallback` والاعتماد على لقطة بوادر المخالفة لشروط المجمّع. لا يستوفي شروط `compliant` لوجود هذه المخاطر، ولا `noncompliant` لعدم وجود مسار Disallowed أو منع صريح للحصد أو إعادة نشر فعلية. مخالفة بوادر GLOBAL/SHARED لا تحدد حكم rcrc.

## Required changes / Mitigations

- استبدال `common.UA` المزيف (Chrome/122) و`BROWSER_HEADERS` بوكيل وصفي صادق مثل `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)`؛ الموقع يقبل وكيلًا وصفيًا.
- إضافة فحص robots.txt وفق RFC 9309 (مطابقة UA، longest-match، Allow/Disallow) واحترام Crawl-delay برمجيًا قبل الجلب في `common.py`/`inspect_websites.py`/`verify_site_profile.py`/`probe_authorities.py`/`harvest_feeds.py`، ورفض أي مسار Disallowed (حاليًا `/wp-admin/` فقط).
- تعطيل `insecure_fallback` (`curl -k`) افتراضيًا أو جعله صريحًا اختياريًا مع تسجيل السبب؛ TLS لـ rcrc يتحقق سليمًا فلا حاجة لـ`-k`.
- عدم إعادة استضافة أو نشر PDF/HTML/صور/نصوص أخبار كاملة من `rcrc.gov.sa` علنًا دون موافقة خطية مسبقة؛ الاكتفاء بالبيانات الوصفية ورابط المصدر الرسمي والإسناد وعدم التحريف، والاستخدام في حدود خاص/غير تجاري. طلب إذن كتابي من `info@rcrc.gov.sa` قبل أي حفظ في `assets/pdf` أو `assets/html`.
- إبقاء البروفايل على الصفحات/الواجهات العامة وعدم تنزيل `/static/app/uploads/**/*.pdf` أو الحصد الكامل (572 منشورًا/196 إصدارًا/58 صفحة RSS) دون إذن، وتوثيق ذلك في `docs/fetch/rcrc.md`.
- إضافة حد معدل/فاصل 1–2 ثانية وحد تزامن 1 لكل مضيف، وعدم تشغيل `verify_site_profile --live` أو `inspect_websites` أو `harvest_feeds` بالتوازي/التكرار على rcrc، واحترام `per_page=100` في REST.
- إزالة تكرار `/news-ar/` مع `/ar/news-ar/` (يحوّل 301) ومراجعة feeds المكتشفة غير المستخدمة (`/sitemap/`، `/comments/feed/`).
- عدم الاعتماد على لقطة بوادر وحدها في `auth:rcrc`؛ تسجيل فحص رسمي مؤرخ في `sweep_log.authorities.rcrc` مع أولوية المصدر الرسمي.
- معالجة خرق شروط بوادر (البند 8(b)/(a)) في تدقيق `id=bawadir` عبر إيقاف `bawadir_probe.py`/الوصول الآلي أو الحصول على إذن كتابي من `hello@bawadir.io`؛ يبقى GLOBAL/SHARED ولا يُنسب لحكم rcrc.
- إعادة التدقيق عند أي تغيير في robots/الشروط/السياسات أو عند إضافة عناصر rcrc إلى الأرشيف العام أو استخدام API/خلاصة جديدة.

## Evidence quotes

- **robots.txt** (`https://www.rcrc.gov.sa/robots.txt`, HTTP 200, 143 بايت مفكوكة، بلا Crawl-delay):
  ```
  User-agent: *
  Disallow: /wp-admin/
  Allow: /ajax.php

  Sitemap: https://www.rcrc.gov.sa/sitemap.xml
  Sitemap: https://www.rcrc.gov.sa/sitemap.rss
  ```
- **شروط الاستخدام** (`https://www.rcrc.gov.sa/terms-of-use-ar/`, HTTP 200, آخر تعديل 01/07/2026):
  > «تمنح الهيئة المستخدمين الإذن بزيارة الموقع (بما في ذلك استخدام المحتويات) فقط للاستخدامات غير التجارية.»
  > «يمكنك الاستفادة من محتوى الموقع لاستخدامك الخاص فقط؛ وليس لنسخ المحتوى أو تعديله أو إعادة إنتاجه أو توزيعه دون الحصول على موافقتنا الخطية المسبقة. أنت توافق على عدم الاستفادة تجارياً من محتوى الموقع.»
- **Terms of Use EN** (`https://www.rcrc.gov.sa/en/terms-of-use/`, HTTP 200, Last Modified 01/07/2026):
  > «RCRC grants Users the permission to visit the Website (including use the Contents) solely for non-commercial uses. … You will access its Contents solely for Your own private use; and not to copy, amend, reproduce or distribute the Content without obtaining Our prior written consent. You agree not to benefit commercially from the Website Content.»
- **إخلاء المسؤولية** (`https://www.rcrc.gov.sa/disclaimer-ar/`, HTTP 200, آخر تعديل 30/06/2026):
  > «موقع (www.rcrc.gov.sa) هو أحد المواقع الإلكترونية التابعة للهيئة الملكية لمدينة الرياض (الهيئة)... وعلى الرغم من ذلك فإن الهيئة لا يمكن لها ضمان موثوقية محتوى الموقع ولا تتحمل المسؤولية الناتجة عن استخدام المعلومات الواردة فيه.»
- **سياسة الخصوصية** (`https://www.rcrc.gov.sa/privacy-policy-ar/`, HTTP 200, آخر تعديل 08/11/2026):
  > «عند زيارة موقعنا الإلكتروني، فإننا وبشكل تلقائي نقوم بجمع البيانات التي يرسلها إلينا جهاز الحاسب الخاص بك... وتتضمن هذه البيانات: عنوان بروتوكول الإنترنت (IP)... ونوع المتصفح المستخدم والصفحات التي تتصفحها.»
- **البيانات المفتوحة** (`https://www.rcrc.gov.sa/about-ar/e-participation-ar/open-data-ar/`, HTTP 200, آخر تعديل 17/06/2026):
  > «تمكنهم من استخدامها وإعادة نشرها وتطويرها بحرية كاملة، دون أية قيود تقنية أو مالية أو قانونية، شريطة التزام المستخدمين بـ شروط ترخيص البيانات المفتوحة... بوابة البيانات المفتوحة السعودية»
- **اتفاقية مستوى الخدمة** (`https://www.rcrc.gov.sa/service-level-agreement-ar-2/`, HTTP 200, آخر تعديل 07/07/2026):
  > «بوابة وواجهات البيانات المفتوحة: الالتزام بقيود معدل الاستهلاك وحماية مفاتيح الوصول (إن وجدت)، والاقتصار على الاستخدام المشروع للبيانات.»
- **my.gov.sa** (`https://my.gov.sa/ar/content/e-participation`): HTTP/2 403، `cf-mitigated: challenge`، الجسم `<title>Just a moment...</title> ... Enable JavaScript and cookies to continue` (غير مستخدم بواسطة السكربتات).
- **تذييل الرئيسية** (`https://www.rcrc.gov.sa/`, HTTP 200، 278,752 بايت مفكوكة):
  > «جميع الحقوق محفوظة للهيئة الملكية لمدينة الرياض 2026 ©»
- **التحقق الحي للبروفايل:** `verify_site_profile.py --repo . --id rcrc --live --json` → `PROFILES: total=1 passed=1 failed=0 live=True`، 6/6 مصادر HTTP 200، `tls_insecure=false`؛ TLS: `issuer=DigiCert G5 TLS RSA4096 SHA384 2021 CA1`, `notAfter=Jun 26 23:59:59 2027 GMT`, CN=www.rcrc.gov.sa.
- **بوادر robots** (`https://bawadir.io/robots.txt`, HTTP 200): `User-agent: * / Allow: / / Disallow: /api/ ... / Sitemap: https://bawadir.io/sitemap.xml` (بلا Crawl-delay؛ مساراتنا مسموحة).
- **شروط بوادر** (`https://bawadir.io/en/terms`, HTTP 200, 7,786 بايت wire):
  > «8. Acceptable use You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.»
- **بوادر صفحة rcrc** (`https://bawadir.io/en/regulators/rcrc?from=2026-09-21&to=2026-12-22&sort=newest`, HTTP 200): `data-pages="2"`، 50 أداة في الصفحة 1 و37 في الصفحة 2 (المجموع 87)، و`_data/bawadir_window.json` يحتوي 87 عنصرًا `RCRC · Press Release`.

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id rcrc
```

وللتحقق من البروفايل الرسمي حيًا (اختياري، 6 طلبات):

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id rcrc --live
```
