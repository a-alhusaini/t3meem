# ToS & robots audit — mos (وزارة الرياضة)

- **id:** `mos`
- **authority:** وزارة الرياضة (Ministry of Sport)
- **listing:** https://mos.gov.sa/ (HTTP 301 → https://www.mos.gov.sa/)
- **audited:** 2026-12-26
- **verdict:** **conditional** (لا مسار محظور بـ robots ولا منع صريح للحصد الآلي، لكن robots.txt مستبدل بصفحة WAF HTML، وUA مزيف، ولا احترام برمجي لـ robots/Crawl-delay، وشروط حقوق الملكية الفكرية تقيد النسخ/إعادة التوزيع/النشر التجاري دون إذن خطي، والـ GraphQL رسمي لكن بلا شروط API منشورة؛ لا توجد إعادة نشر حالية لمحتوى mos)

## Approach

راجعنا `_data/fetch_profiles/mos.json` و`docs/fetch/mos.md` ومدخل `mos` في `_data/authorities.json` (method=manual، notes=تعاميم الرياضة والأندية) و`_data/tos_profiles/_template.json` و`docs/tos/README.md`، وكل السكربتات التي تلامس الموقع: `common.py` و`inspect_websites.py` و`verify_site_profile.py` و`monitor.py` و`coverage_audit.py` إضافةً إلى `probe_authorities.py` و`_data/feeds.json` و`_data/inspection_state.json` و`_data/authority_probe.json` و`_data/sweep_log.json` و`_data/circulars.json` و`_data/manual_items.json` و`_data/assets`. تحققنا حيًا عبر `curl`/Python من robots.txt وsitemap.xml لكل مضيف، ومن كل مسارات البروفايل والإدراج والصفحات المكتشفة وملفات PDF، ومن صفحات الشروط والخصوصية وحقوق الملكية الفكرية واتفاقية مستوى الخدمة وسياسة البيانات المفتوحة وسياسة مشاركة البيانات، ومن واجهة GraphQL الرسمية، ومن شروط المجمّعات.

**جرد المصادر المستخدمة فعليًا:**

- **`www.mos.gov.sa` — البروفايل (Next.js + Sitecore):**
  - `https://www.mos.gov.sa/sitecore/api/graph/edge?sc_apikey=3E84E8D8-D72B-4A26-8758-5D7C19FDE9C7` — POST JSON للعملية الرسمية `RulesAndRegulationsWithFilters`؛ HTTP 200 `application/json` 36,776 bytes، `total=46`؛ المفتاح مأخوذ من حزمة JS الرسمية ولا مصادقة. GET بلا جسم يعيد HTTP 200 `text/html` 30,468 bytes صفحة WAF «تعذّر الوصول | Access Unavailable». المضيف الداخلي `websitepublishing.mos.gov.sa` المذكور في JS لا يُحل DNS ولا يُستخدم.
  - `https://www.mos.gov.sa/ar/about-us/rules-and-regulations` — HTTP 200 `text/html` 68,947 bytes (صفحة «الأنظمة واللوائح»؛ HTML بلا روابط ملفات).
  - `https://www.mos.gov.sa/ar/media/news` — HTTP 200 `text/html` 118,541 bytes (6 أخبار حديثة داخل `__NEXT_DATA__`).
  - نتائج GraphQL الـ46: 43 PDF + DOCX واحد + صفحتا اتحادات (`https://www.mos.gov.sa/ar/federations-regulations-for-sport-clubs` HTTP 200 205,354 bytes، و`https://www.mos.gov.sa/ar/Federations-Regulations-for-Sport-Academies`) وكلها على `www.mos.gov.sa` (44 href نسبية + 2 مطلقة).
  - `discovered.circular_urls` (12): 10 روابط PDF تحت `https://www.mos.gov.sa/-/media/...` (عينة حية HTTP 206 `application/pdf`، `%PDF-1.7`) وصفحتا أخبار `/ar/media/news/2026/10/26/tickets-regulations` (HTTP 200 127,019 bytes) و`/ar/media/news/2026/12/09/football-ecosystem-uplift-program` (HTTP 200 91,161 bytes).
  - لا RSS/Atom ولا `_data/feeds.json` لـ mos، ولا sitemap.xml صالح (يعيد صفحة WAF 30,468 bytes)، ولا `_next/data` ولا SharePoint `_api` ولا Strapi ولا search proxy.
- **`mos.gov.sa` — الإدراج/التحويل:** `https://mos.gov.sa/` يعيد HTTP 301 إلى `https://www.mos.gov.sa/` ثم HTTP 200 (143,382 bytes). `probe_authorities.py` سجّل `ok=true`, `http_status=200`, `tls_insecure=false`, `hints=['js-app']`, `capability=page-no-circ`. `inspect_websites.py` سجّل 3 صفحات ناجحة: listing + `/ar/media/news` + `/ar/media/media-center` (HTTP 200 89,148 bytes) مع `tls_insecure=false`. `coverage_audit.py` يتعامل مع `auth:mos` يدويًا (sweep_log.authorities.mos بتاريخ 2026-12-21، `found=[]`).
- **`opendata.mos.gov.sa` — تذييل/سياسات فقط:** `https://opendata.mos.gov.sa/` و`/OpenData/OpenDataPolicy` و`/ShareData/Index` و`/ShareData/Policy` كلها HTTP 200 `text/html`؛ لا يجلبها البروفايل أو أي سكربت حاصد (مرجعية فقط).
- **المجمّعات:** mos غير موجود في `_data/bawadir_window.json` ولا `_data/arbiter_items.json` ولا `_data/watch_state.json` ولا `_data/feeds.json` (0 ذكر)، و`_data/circulars.json` و`_data/manual_items.json` و`assets/` خالية من mos (0 عنصر/ملف). لذلك لم يُدرج أي مكوّن مجمّع.

## Robots.txt

**`www.mos.gov.sa` / `mos.gov.sa`** — `https://www.mos.gov.sa/robots.txt` و`https://mos.gov.sa/robots.txt` (بعد 301) يعيدان **HTTP 200** لكن `Content-Type: text/html; charset=utf-8` بحجم **30,468 bytes** وعنوان:

```text
تعذّر الوصول | Access Unavailable
```

جرّبنا UA الافتراضي لـ `curl` و`curl/8.5.0` و`common.UA` (Chrome/122) و`t3meem-compliance-audit/1.0` وGooglebot، وكلها أعادت نفس صفحة WAF. النص لا يحوي أي سطر `User-agent` أو `Allow` أو `Disallow` أو `Crawl-delay` أو `Sitemap` (عدّاد 0). و`https://www.mos.gov.sa/sitemap.xml` يعيد نفس صفحة WAF. وفق RFC 9309 فإن robots غير قابل للتطبيق/غير متاح فعليًا ولا توجد قواعد Disallow، فالقاعدة الافتراضية سماح لكل المسارات المستخدمة: `/ar/about-us/rules-and-regulations`، `/sitecore/api/graph/edge` (مع query string)، `/ar/media/news`، `/ar/media/news/...`، `/ar/federations-regulations-for-sport-clubs`، `/ar/Federations-Regulations-for-Sport-Academies`، و`/-/media/...pdf`. لا `Crawl-delay` (null). الحالة الفنية للمكوّنات على هذا المضيف: **unreachable** لأن الملف مستبدل بصفحة WAF HTML وليس `text/plain` قابلة للتحليل، وليس لأنه محظور.

**`opendata.mos.gov.sa`** — `https://opendata.mos.gov.sa/robots.txt` يعيد **HTTP 404** `text/html` بحجم 1,245 bytes («404 - File or directory not found»). وفق RFC 9309 استجابة 4xx تعني robots غير متاح (unreachable) ولا قواعد Allow/Disallow ولا `Crawl-delay`؛ الافتراضي السماح. المضيف مرجعي فقط لا يستخدمه أي حاصد.

**تقييم RFC 9309 (longest-match):** لا توجد أي قاعدة `Disallow` على أي مضيف، وبالتالي **لا يوجد مسار مستخدم محظور**؛ لا يوجد `Crawl-delay` على أي مضيف (null). المسارات كلها على `www.mos.gov.sa` بعد تحويل `mos.gov.sa` 301.

## Terms of Service

الصفحات الرسمية الحية في التذييل/الرئيسية (كلها HTTP 200):

- **شروط الاستخدام / الشروط والأحكام:** `https://www.mos.gov.sa/ar/terms-and-conditions` (77,635 bytes؛ العنوان «شروط الإستخدام»؛ الإنجليزية `/en/terms-and-conditions` تعيد 200).
- **حقوق الملكية الفكرية:** `https://www.mos.gov.sa/ar/property-rights` (71,296 bytes؛ `/en/property-rights` 200).
- **إشعار الخصوصية:** `https://www.mos.gov.sa/ar/privacy-notice` (88,766 bytes).
- **اتفاقية مستوى الخدمة:** `https://www.mos.gov.sa/ar/service-level-agreement` (69,182 bytes).
- **سياسة البيانات المفتوحة:** `https://opendata.mos.gov.sa/OpenData/OpenDataPolicy` (13,229 bytes).
- **سياسة مشاركة البيانات:** `https://opendata.mos.gov.sa/ShareData/Policy` (21,237 bytes).

**النتائج:**

- **شروط الاستخدام:** تنطبق على جميع الزوار، وتمنع انتهاك إجراءات حماية الموقع بما يشمل «الوصول إلى البيانات التي لا يقصد تقديمها لهذا المستخدم»، و«محاولة إجراء اختبار أو مسح أو فحص لإمكانية إصابة نقاط الضعف في نظام أو شبكة البوابة»، و«محاولة التدخل في الخدمة المقدمة لأي مستخدم، أو مستضيف، أو شبكة، ... أو زيادة الحمل عليه»، وتذكر المسؤولية المدنية/الجنائية وإنهاء الاستخدام. **لا يوجد بند صريح يمنع الزحف أو الحصد أو الروبوتات أو data mining**، ولا توجد شروط API منشورة لواجهة Sitecore GraphQL.
- **حقوق الملكية الفكرية:** «يمنع منعاً باتاً الحصول على أي جزء من البيانات الموجودة على موقع الوزارة، سواء عن طريق النسخ، أو إعادة التوزيع، أو النشر، أو أي طريقة أخرى للاستخدام التجاري، إلا بموافقة خطية صريحة من الوزارة، مع مراعاة عدم إجراء أي تعديل، أو شطب، أو استعمال لأي شعار أو مادة يتم نسخها من موقع الوزارة. ويجوز طباعة أو تحميل أجزاء من البيانات الموجودة على موقع الوزارة بغرض الاستخدام غير التجاري، طالما ظلت هذه النسخ تحمل شعار حقوق النشر والتأليف والحقوق الأخرى». تذييل كل الصفحات: «جميع الحقوق محفوظة لوزارة الرياضة © 2026».
- **سياسة البيانات المفتوحة:** تعرّف البيانات المفتوحة بأنها «تلك البيانات التي يمكن لأي فرد استخدامها بحرية ودون قيود تقنية أو مالية أو قانونية وأيضاً إعادة استخدامها ونشرها مع مراعاة متطلبات الرخصة القانونية»، وتشترط عدم الاستخدام في أغراض سياسية/غير مشروعة/عنصرية/تمييزية أو التأجيج أو التأثير السلبي في الثقافة أو المساواة أو التحريض، والمحافظة على البيانات وعدم تحريفها، والإشارة إلى مصدر البيانات عند إعادة الاستخدام أو النشر. هي تخص ملفات صفحة البيانات المفتوحة وليست ترخيصًا تلقائيًا لكل PDF/الأخبار على `www.mos.gov.sa`.
- **سياسة مشاركة البيانات:** تنظم مشاركة البيانات بين الجهات عبر الشبكة الحكومية/القنوات الآمنة/قناة التكامل الحكومية/شبكة مركز المعلومات الوطني، وليست إذنًا للجمهور بالحصد الآلي.
- **الخصوصية وSLA:** لا بند يمنع الزحف أو الوصول الآلي؛ الخصوصية للبيانات الشخصية والكوكيز، وSLA لمستويات الخدمة.

## Findings

1. **Robots غير قابل للاعتماد لكنه لا يحظر شيئًا:** `www.mos.gov.sa/robots.txt` و`mos.gov.sa/robots.txt` يعيدان HTTP 200 `text/html` صفحة WAF «تعذّر الوصول | Access Unavailable» (30,468 bytes) بلا أي قواعد؛ `opendata.mos.gov.sa/robots.txt` HTTP 404 (1,245 bytes). وفق RFC 9309 لا قواعد Disallow ولا Crawl-delay؛ لا مسار مستخدم محظور.
2. **الشروط لا تمنع الحصد صراحةً لكنها تقيد إعادة النشر:** شروط الاستخدام تحظر انتهاك حماية الموقع/زيادة الحمل فقط؛ حقوق الملكية الفكرية تمنع النسخ/إعادة التوزيع/النشر لأي استخدام تجاري دون موافقة خطية صريحة، وتشترط عدم التعديل/شطب الشعارات وبقاء إشعار حقوق النشر، وتجيز تحميل/طباعة أجزاء للاستخدام غير التجاري. سياسة البيانات المفتوحة مشروطة بالإسناد وعدم التحريف وتخص البيانات المفتوحة.
3. **GraphQL رسمي بلا شروط API:** `https://www.mos.gov.sa/sitecore/api/graph/edge?sc_apikey=...` واجهة Sitecore عامة من حزمة الموقع بلا مصادقة، POST JSON يعيد 46 عنصرًا (43 PDF + DOCX + صفحتا اتحادات)؛ ليست SharePoint `_api` ولا `_next/data` ولا Strapi ولا search proxy. GET بلا جسم يعيد صفحة WAF 30,468 bytes، والبروفايل يوجّه لإرسال UA متصفح و`Origin`/`Referer` وPOST لتفادي WAF؛ لا شروط API منشورة. `websitepublishing.mos.gov.sa` لا يُحل DNS ولا يُستخدم.
4. **سلوك السكربتات:** `common.UA` متصفح Chrome/122 مزيف غير وصفي؛ لا قراءة برمجية لـ robots أو تطبيق RFC 9309/Crawl-delay في `common.py`/`inspect_websites.py`/`verify_site_profile.py`/`probe_authorities.py`؛ لا CAPTCHA/login/paywall bypass ولا ترويسات خفية؛ TLS متحقق على mos (`tls_insecure=false`) مع وجود `insecure_fallback` مشترك في `common.py`؛ الحجم منخفض (3 مصادر بروفايل لكل دورة، كاش 900s، retries=1، تسلسل داخل الجهة مع thread pool 12 على مستوى الجهات) ولا تنزيل PDF تلقائي (`EXCLUDE_EXT` يتضمن `.pdf` و`.docx`).
5. **خلل مراقبة:** `inspect_websites.py` يجلب مصدر `kind=api` بـ GET بلا جسم POST فيحصل على صفحة WAF 30,468 bytes، و`common.is_blocked_page` تعيد False لأي جسم >6000 bytes، فتُسجَّل الصفحة كأنها ناجحة بلا بيانات فعلية؛ `verify_site_profile.py` يفحص البروفايل بـ GET كذلك ولا يثبت GraphQL POST إلا بأمر curl الموثق.
6. **لا إعادة نشر حالية:** 0 عناصر mos.gov.sa/«وزارة الرياضة» في `_data/circulars.json` و`_data/manual_items.json` و`_data/arbiter_items.json` و`_data/bawadir_window.json` و`_data/feeds.json`، و0 ملفات في `assets/`. `index.html` يعرض «المصدر الرسمي» عند وجود `source`؛ يجب إبقاء الأرشيف link-only/بيانات وصفية عند أي إضافة مستقبلية وعدم إعادة استضافة PDF/HTML كاملة أو الاستخدام التجاري دون إذن كتابي.
7. **GLOBAL/SHARED (لا يحدد الحكم):** شروط `bawadir.io/en/terms` البند 8 «Acceptable use» تمنع «(a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure». ينطبق على `bawadir_probe.py` كمسألة مشتركة؛ mos غير موجود في أي لقطة/تغطية للمجمّعات (0 ذكر في bawadir/arbiter/watch/feeds)، لذلك لم يُدرج مكوّن مجمّع ولم يُستخدم البند لتحديد حكم mos. `law.arbiter.sa/terms` يعيد 404 و`rufof.sa` لا يُحل DNS.

## Verdict

**conditional** — لا يوجد مسار مستخدم محظور بـ robots ولا منع صريح للزحف/الحصد الآلي في الشروط، ولا توجد إعادة نشر حالية لمحتوى mos. لكن المخاطر قابلة للإدارة وتفرض conditional: `robots.txt` مستبدل بصفحة WAF HTML ولا يمكن الاعتماد عليه، وUA مزيف، وغياب احترام robots/Crawl-delay برمجيًا، وواجهة GraphQL بلا شروط API منشورة وتعتمد ترويسات شبيهة بالمتصفح لتفادي WAF، وشروط حقوق الملكية الفكرية تمنع النسخ/إعادة التوزيع/النشر التجاري دون موافقة خطية صريحة وتشترط عدم التعديل/شطب الشعارات وبقاء إشعار الحقوق، وسياسة البيانات المفتوحة ليست ترخيصًا عامًا لكل PDF/الأخبار. المطلوب تصحيح UA وإضافة احترام robots والاكتفاء بالبيانات الوصفية/الروابط الرسمية مع الإسناد وعدم إعادة استضافة PDF/HTML أو الاستخدام التجاري دون إذن كتابي.

## Required changes / Mitigations

**Required changes:**
- استبدال `common.UA` المزيف (Chrome/122) بمعرّف وصفي يذكر t3meem والغرض ورابط المشروع/جهة اتصال.
- إضافة قراءة `robots.txt` وتطبيق RFC 9309 (مطابقة UA + longest-match + wildcards) و`Crawl-delay` برمجيًا قبل الطلبات في `common.fetch_page` (أو طبقة مشتركة)، ومعالجة صفحة WAF HTML بدل robots.txt كملف غير متاح، واستخدامه في `inspect_websites.py` و`verify_site_profile.py` و`probe_authorities.py`.
- عدم إعادة نشر أو استضافة PDF/HTML كاملة لمحتوى وزارة الرياضة علنًا أو استخدامها تجاريًا دون موافقة خطية صريحة؛ الاكتفاء بالبيانات الوصفية والمقتطفات القصيرة والروابط الرسمية مع الإسناد لوزارة الرياضة وعدم التعديل أو شطب الشعارات وبقاء إشعار حقوق النشر.
- تصحيح `inspect_websites.py` ليستدعي GraphQL عبر POST JSON كما في البروفايل أو يتخطى `kind=api` غير المدعوم بـ GET، وتعديل كشف WAF/صفحة «تعذّر الوصول» ليعمل مع الأجسام الأكبر من 6000 بايت.
- عدم اعتبار سياسة البيانات المفتوحة ترخيصًا عامًا لكل ملفات/أخبار `www.mos.gov.sa`؛ وإبقاء أي أرشفة لاحقة link-only مع رابط المصدر الرسمي canonical وإسناد «وزارة الرياضة» وعدم الإيحاء برعاية رسمية.
- GLOBAL/SHARED (لا يحدد حكم mos): إيقاف/تعليق `bawadir_probe.py` أو الحصول على إذن من bawadir.io وعدم نسخ/إعادة توزيع محتوى بوادر خارج الاستخدام الداخلي.

**Mitigations:**
- الإبقاء على الحجم الحالي المنخفض (3 مصادر بروفايل لكل دورة، كاش 900 ثانية، retries=1، بلا تنزيل PDF تلقائي) وتجنب الطلبات المتكررة السريعة واعتماد تباعد/توقف عند صفحات WAF.
- استخدام استدعاء GraphQL POST مرة واحدة `first=100` للحصول على 46 عنصرًا بدل جلب تفاصيل متعددة، وعدم استدعاء SharePoint `_api` أو `_next/data` أو Strapi أو search proxies.
- الإبقاء على التحقق من TLS مفعّلًا لـ `www.mos.gov.sa` (يعمل دون `-k`؛ `tls_insecure=false`) وتقييد `insecure_fallback` في `common.py` أو استثنائه لهذا النطاق.
- الاكتفاء بالبيانات الوصفية (العنوان/التاريخ/النوع) ورابط المصدر الرسمي canonical والإسناد الصريح لوزارة الرياضة في أي بطاقة مستقبلية، وعدم التعديل أو استخدام الشعارات أو الإيحاء برعاية رسمية.
- مراجعة robots.txt والشروط وحقوق الملكية الفكرية وسياسة البيانات المفتوحة دوريًا (تاريخ التدقيق 2026-12-26) قبل أي تغيير في المسارات أو إضافة حاصد ينزّل PDFs؛ الامتناع عن أي استخدام تجاري دون موافقة خطية.

## Evidence quotes

```text
# https://www.mos.gov.sa/robots.txt (HTTP 200 text/html; charset=utf-8, 30,468 bytes; mos.gov.sa/robots.txt 301 → same)
<title>تعذّر الوصول | Access Unavailable</title>
# لا يوجد أي سطر User-agent / Allow / Disallow / Crawl-delay / Sitemap — صفحة WAF بدل robots.txt
```

```text
# https://opendata.mos.gov.sa/robots.txt (HTTP 404 text/html, 1,245 bytes)
404 - File or directory not found.
```

```text
# https://www.mos.gov.sa/ar/terms-and-conditions (HTTP 200 text/html, 77,635 bytes)
تنطبق قواعد استخدام البوابة الرسمية لوزارة الرياضة على جميع الزوار والمستخدمين...
ويُحظر على المستخدمين انتهاك أو محاولة انتهاك الإجراءات والقواعد المعمول بها لحماية الموقع...
● الوصول إلى البيانات التي لا يقصد تقديمها لهذا المستخدم...
● محاولة إجراء اختبار أو مسح أو فحص لإمكانية إصابة نقاط الضعف...
● محاولة التدخل في الخدمة المقدمة لأي مستخدم، أو مستضيف، أو شبكة، ... أو زيادة الحمل عليه...
```

```text
# https://www.mos.gov.sa/ar/property-rights (HTTP 200 text/html, 71,296 bytes)
يمنع منعاً باتاً الحصول على أي جزء من البيانات الموجودة على موقع الوزارة، سواء عن طريق النسخ، أو إعادة التوزيع، أو النشر، أو أي طريقة أخرى للاستخدام التجاري، إلا بموافقة خطية صريحة من الوزارة، مع مراعاة عدم إجراء أي تعديل، أو شطب، أو استعمال لأي شعار أو مادة يتم نسخها من موقع الوزارة. ويجوز طباعة أو تحميل أجزاء من البيانات الموجودة على موقع الوزارة بغرض الاستخدام غير التجاري، طالما ظلت هذه النسخ تحمل شعار حقوق النشر والتأليف والحقوق الأخرى.
```

```text
# https://opendata.mos.gov.sa/OpenData/OpenDataPolicy (HTTP 200 text/html, 13,229 bytes)
تعريف البيانات المفتوحة: تلك البيانات التي يمكن لأي فرد استخدامها بحرية ودون قيود تقنية أو مالية أو قانونية وأيضاً إعادة استخدامها ونشرها مع مراعاة متطلبات الرخصة القانونية...
شروط إعادة الاستخدام: ... المحافظة على البيانات وعدم تحريفها. الإشارة إلى مصدر البيانات عند إعادة استخدامها أو نشرها.
```

```text
# https://opendata.mos.gov.sa/ShareData/Policy (HTTP 200 text/html, 21,237 bytes)
تكون مشاركة أو تبادل البيانات من خلال قنوات الربط وتبادل البيانات المعتمدة من قبل الوزارة، وتشمل الشبكة الحكومية أو القنوات الآمنة لتبادل البيانات أو قناة التكامل الحكومية أو شبكة مركز المعلومات الوطني.
```

```text
# https://www.mos.gov.sa/sitecore/api/graph/edge?sc_apikey=3E84E8D8-D72B-4A26-8758-5D7C19FDE9C7
POST JSON → HTTP 200 application/json 36,776 bytes; data.search.total=46
(43 pdf + 1 docx + 2 union-regulation HTML pages; all on www.mos.gov.sa)
GET without body → HTTP 200 text/html 30,468 bytes «تعذّر الوصول | Access Unavailable»
```

```text
# https://bawadir.io/en/terms (HTTP 200 text/html, 23,919 bytes) — GLOBAL/SHARED only
8. Acceptable use You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id mos
```

ولإثبات استدعاء GraphQL الحي:

```bash
curl -sS -X POST 'https://www.mos.gov.sa/sitecore/api/graph/edge?sc_apikey=3E84E8D8-D72B-4A26-8758-5D7C19FDE9C7' \
  -H 'Content-Type: application/json' -H 'Accept: application/json' \
  -H 'Origin: https://www.mos.gov.sa' \
  -H 'Referer: https://www.mos.gov.sa/ar/about-us/rules-and-regulations' \
  -H 'User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36' \
  --data '{"operationName":"RulesAndRegulationsWithFilters","variables":{"where":{"AND":[{"name":"_templates","value":"{587D0BE0-6204-4FE1-926A-2C5F88FB787B}","operator":"EQ"},{"name":"_language","value":"ar"}]},"orderBy":{"name":"Date","direction":"DESC"},"first":100},"query":"query RulesAndRegulationsWithFilters($where: ItemSearchPredicate!, $orderBy: ItemSearchOrderByInput, $first: Int){ search(where: $where, orderBy: $orderBy, first: $first){ total results{ id title: field(name: \"Title\"){value} file: field(name: \"File\"){jsonValue} } } }"}'
```
