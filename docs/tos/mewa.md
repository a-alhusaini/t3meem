# ToS & robots audit — mewa (وزارة البيئة والمياه والزراعة)

- **id:** `mewa`
- **authority:** وزارة البيئة والمياه والزراعة
- **listing:** https://www.mewa.gov.sa/ar/
- **audited:** 2026-12-26
- **verdict:** **noncompliant** (رابط خلاصة SharePoint `feed.aspx` المستخدم في بروفايل mewa محظور صراحة بـ `Disallow: *feed.aspx*` في robots.txt ويُجلب فعليًا عبر `inspect_websites.py` و`verify_site_profile.py --live`؛ مع مخاطر حقوق نشر موثقة: «يمنع نسخ أو إعادة نشر محتوى البوابة دون تصريح»)

## Approach

راجعنا `_data/fetch_profiles/mewa.json`، `docs/fetch/mewa.md`، مدخل `mewa` في `_data/authorities.json`، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، `_data/feeds.json` (لا مدخل لـ mewa)، و`_data/authority_probe.json`/`_data/inspection_state.json`/`_data/bawadir_window.json`/`_data/arbiter_items.json`/`_data/watch_state.json`، وجميع السكربتات ذات الصلة: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، `probe_authorities.py`، `sources.py`، `harvest_feeds.py`، وفحص المجمّعات. أُجري الفحص الحي عبر `curl` وPython على robots.txt والخلاصة وصفحات HTML وsitemap.xml وصفحات الشروط/الخصوصية/إخلاء المسؤولية/اتفاقية مستوى الخدمة/البيانات المفتوحة، وشروط bawadir.io. لم يُعدَّل أي سكربت أو بروفايل في هذه المهمة.

**جرد كل URL/endpoint مستخدم لـ mewa (المضيف الوحيد للجلب الرسمي هو `www.mewa.gov.sa`):**
- `_data/fetch_profiles/mewa.json` (استراتيجية `rss`، 4 `fetch_urls`):
  1. **محظور:** `https://www.mewa.gov.sa/_layouts/15/feed.aspx?xsl=1&web=%2Far%2FMediaCenter%2FAds&page=4cac5af2-c1f9-4e28-9ee4-29aff00c35d6&wp=8a59ae3c-f2d3-4bca-ba28-2b01b5af8c2a&pageurl=%2Far%2FMediaCenter%2FAds%2FPages%2Fdefault%2Easpx` — HTTP 200، `text/xml; charset=utf-8`، 4,773 bytes، 15 `<item>` (خلاصة RSS الرسمية لقسم الإعلانات).
  2. `https://www.mewa.gov.sa/ar/MediaCenter/Ads/Pages/default.aspx` — HTTP 200، `text/html; charset=utf-8`، 278,988 bytes (قائمة الإعلانات HTML، 15 بطاقة، ترقيم PostBack).
  3. `https://www.mewa.gov.sa/ar/MediaCenter/News/Pages/Home.aspx` — HTTP 200، `text/html; charset=utf-8`، 295,345 bytes (الأخبار والأحداث، 12 بطاقة، ترقيم PostBack).
  4. `https://www.mewa.gov.sa/sitemap.xml` — HTTP 200، `text/xml`، 407,749 bytes، 2,681 `<loc>` (مذكور في robots.txt).
- `discovered.circular_urls` في البروفايل: 10 صفحات تفاصيل تحت `https://www.mewa.gov.sa/ar/MediaCenter/Ads/Pages/*.aspx` (كلها مسارات مسموحة؛ ليست PDFs).
- `_data/authorities.json`: `method: manual`، `listing: https://www.mewa.gov.sa/ar/` → HTTP 301 إلى `https://www.mewa.gov.sa/` ثم HTTP 200.
- `inspect_websites.py` + `monitor.py`/`ci.sh`: يجلب كل `fetch_urls` في البروفايل (ومنها الخلاصة المحظورة) ثم حتى رابطي اكتشاف من الصفحة الرئيسية؛ `inspection_state.json` (2026-12-22، قبل إضافة البروفايل) يحتفظ بـ `/` و`/ar/Ministry/AboutMinistry/RulesAndConditions/Pages/Policy.aspx` و`/ar/MediaCenter/Ads/Pages/default.aspx`. الكود الحالي `_profile_sources` سيجلب الخلاصة المحظورة في الدورة التالية.
- `verify_site_profile.py --live`: يجلب `sources[:6]` بـ `force=True` (4 مصادر mewa كلها بما فيها الخلاصة المحظورة).
- `probe_authorities.py` + `_data/authority_probe.json`: يجلب `https://www.mewa.gov.sa/ar/` فقط؛ يسجل `feeds` مرشحة `/ar/Pages/SiteMap.aspx` و`.../svg-header.svg#SiteMap` غير موجودة في `_data/feeds.json` (لا مدخل mewa في feeds.json، و`harvest_feeds.py` لا يلمس mewa).
- `coverage_audit.py`: لا يجلب أي URL لـ mewa؛ يقرأ sweep_log/inspection_state المحليين.
- **غير مستخدم:** لا SharePoint `_api`، لا `_next/data`، لا Strapi، لا search proxy، لا PDFs، لا خلاصات RSS/Atom أخرى غير `feed.aspx`. `/ar/Pages/SiteMap.aspx` صفحة HTML وليست فيد.
- **المجمّعات:** لا وجود لـ mewa في `_data/arbiter_items.json` ولا `_data/watch_state.json` (0 مطابقة). لكن `_data/bawadir_window.json` (2026-09-21..2026-12-22) يضم **52 عنصر `regulator=mewa`** و`_data/coverage.json` يضم 3 مرشحات mewa من مصدر `bawadir`، لذا يُدرج مكوّن `bawadir_probe.py` كـ GLOBAL/SHARED فقط ولا يحدد حكم mewa.

## Robots.txt

`https://www.mewa.gov.sa/robots.txt` → **HTTP 200**، `Content-Type: text/plain; charset=UTF-8`، 158 bytes:

```text
User-agent: *

Disallow: /_vti_bin/
Disallow: /_catalogs/
Disallow: *feed.aspx*
Disallow: *DispForm.aspx*

Sitemap: https://www.mewa.gov.sa/sitemap.xml
```

- **Crawl-delay:** غير موجود (`null`)؛ لا `Request-rate` ولا مجموعة `User-agent` خاصة.
- **تقييم RFC 9309 (longest-match) لـ `common.UA`** (`Mozilla/5.0 ... Chrome/122.0 Safari/537.36`) ولأي UA آخر: المجموعة المطابقة هي `User-agent: *`.
  - `/_layouts/15/feed.aspx?xsl=1&...` → **Disallowed** لأن نمط `*feed.aspx*` يطابق المسار (بما فيه الاستعلام) ولا توجد قاعدة `Allow` أطول. هذا هو رابط الخلاصة المستخدم في البروفايل.
  - `/sitemap.xml` → **Allowed** (مذكور أيضًا في توجيه `Sitemap`).
  - `/ar/MediaCenter/Ads/Pages/default.aspx` و`/ar/MediaCenter/News/Pages/Home.aspx` و`/ar/` (301 → `/`) و`/ar/MediaCenter/Ads/Pages/*.aspx` و`/ar/Ministry/AboutMinistry/RulesAndConditions/Pages/Policy.aspx` → **Allowed** (لا تطابق أي Disallow؛ `*DispForm.aspx*` يخص عرض SharePoint فقط).
- **الخلاصة:** يوجد مسار واحد مستخدم **Disallowed** (`feed.aspx` في استراتيجية `rss` وأول `fetch_urls` وفي مسارَي `inspect_websites.py` و`verify_site_profile.py --live`)، وبقية المسارات مسموحة. لا يمكن أن يكون الحكم `compliant`.

## Terms of Service

- **شروط الاستخدام — `https://www.mewa.gov.sa/ar/Ministry/AboutMinistry/RulesAndConditions/Ministrypolicies/Pages/PolicyOfUse.aspx`** (HTTP 200، `text/html; charset=utf-8`، 313,024 bytes، العنوان «شروط الاستخدام | السياسات | MEWA»). نصوص حرفية:
  - «**دارة الروابط والمحتوى**: يمنع نسخ أو إعادة نشر محتوى البوابة دون تصريح — يسمح بمشاركة الروابط الرسمية بشرط عدم إساءة استخدامها — لا تتحمل الوزارة مسؤولية محتوى الجهات الخارجية».
  - «**القيود على الاستخدام** يُمنع على المستخدمين القيام بما يلي: ... **باستخدام أي أداة أو برنامج أو إجراء يقطع أو قد يقطع تشغيل المنصة** — **القيام بأي إجراء يضع حمولة غير معقولة أو يتطلب تخزينا ضخما على البنية التحتية للمنصة**.»
  - «**شروط الاستخدام**: ... يلتزم المستخدم باستخدام الأنظمة للأغراض الرسمية والمصرح بها فقط.»
  - «**إنهاء الاستخدام**: لدينا السلطة وفقا لتقييمنا المطلق للحد من حق المستخدم في تسجيل الدخول أو تعليق أو إنهاء استخدامه دون إشعار مسبق ولأي سبب من الأسباب، بما في ذلك انتهاك شروط الاستخدام ...»
  - لا توجد عبارة تمنع «scraping/crawling/robots» بالاسم، لكن **النسخ/إعادة النشر دون تصريح ممنوع صراحة** ومشاركة الروابط الرسمية هي المسموح.
- **الخصوصية وحماية البيانات — `RulesAndConditions.aspx`** (HTTP 200، 291,915 bytes): «الخصوصية وحماية البيانات ... ويعد استخدام موقع الوزارة الرسمي أو منصة نما بمثابة موافقة من المستخدم على سياسة الخصوصية الخاصة بالمستخدم». سياسة بيانات شخصية/خصوصية ولا تتضمن بندًا يمنع الحصد الآلي.
- **سياسة إخلاء المسؤولية — `PolicyDisclaimers.aspx`** (HTTP 200، 287,265 bytes): «**التنازل عن المطالبات**: mewa.gov وجميع خدماتها ومصادر المعلومات والمواد الأخرى هي **للاستخدام الشخصي** دون إقرار أو ضمان.» و«لا مسؤولية: ... لا يمكن أن نضمن: دقة وموثوقية المعلومات ...».
- **اتفاقية مستوى الخدمة للخدمات الإلكترونية — `EservicesAgreement.aspx`** (HTTP 200، 497,947 bytes): «يعتبر دخول الزائر إلى بوابة وزارة البيئة و المياه و الزراعة بمثابة موافقة واقرار لكل ما تتضمنه من شروط وأحكام استخدام» و«يحظر على زائر بوابة وزارة البيئة و المياه و الزراعة الدخول إليها بغرض الإضرار بها، أو إفساد أي من محتوياتها.»
- **البيانات المفتوحة — `open-Data-Site/Pages/default.aspx`** (HTTP 200، 268,597 bytes): «البيانات المفتوحة هي تلك البيانات التي يُمكن لأي فرد استخدامها بحرية ودون قيود تقنية أو مالية أو قانونية، وأيضًا إعادة استخدامها ونشرها **مع مراعاة متطلبات الرخصة القانونية** التي تم نشر هذه البيانات على أساسها»، وتحيل إلى منصة البيانات المفتوحة الوطنية وسياسة البيانات المفتوحة؛ لا تمنح رخصة لمحتوى الإعلانات/الأخبار.
- **صفحات مرشحات pre-scan أخرى:** `Policy.aspx` (HTTP 200، «السياسات والأنظمة والاستراتيجيات»، صفحة تجميع بلا شروط حصد)، `Subscriptions/Pages/default.aspx` (HTTP 200، «الإشتراك في النشرات والتحذيرات»، نماذج اشتراك)، `DataShareRequest/Pages/home.aspx` و`PersonalDataSubjectRequest/Pages/home.aspx` (HTTP 200، صفحات خدمات/طلبات بيانات شخصية). لم يرد فيها أي بند يخص الحصد الآلي أو إعادة النشر.
- **شروط المجمّعات — GLOBAL/SHARED (لا تحدد حكم mewa):** `https://bawadir.io/en/terms` (HTTP 200، 23,919 bytes) البند 8 Acceptable use: «You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.» و`https://bawadir.io/robots.txt` (HTTP 200، 4,099 bytes) يسمح `/en/regulators` ويحظر `/api/` ومسارات الحساب.

## Findings

1. **خرق robots نشط (سبب الحكم):** robots.txt يعلن `Disallow: *feed.aspx*`، وبروفايل mewa يستخدم خلاصة `feed.aspx` كأول `fetch_urls` وكاستراتيجية `rss`. `inspect_websites.py` (الذي يشغّله `ci.sh` و`monitor.py` افتراضيًا) يجلب كل `fetch_urls` عبر `_profile_sources`، و`verify_site_profile.py --live` يجلب `sources[:6]` بـ `force=True`. إذن المسار المحظور **يُستخدم فعليًا** في كل فحص/تحقق، وليس مجرد خيار مهجور.
2. **بقية المسارات مسموحة:** صفحتا الإعلانات والأخبار HTML و`sitemap.xml` و`/ar/` وصفحات التفاصيل و`Policy.aspx` كلها لا تطابق أي Disallow وفق RFC 9309، ولا يوجد Crawl-delay. استبدال الخلاصة بهذه المصادر يحل مخالفة robots مباشرة.
3. **شروط حقوق النشر صريحة:** «يمنع نسخ أو إعادة نشر محتوى البوابة دون تصريح» + «يسمح بمشاركة الروابط الرسمية بشرط عدم إساءة استخدامها» + «mewa.gov وجميع خدماتها ... للاستخدام الشخصي» + «جميع الحقوق محفوظة 2026». لا يوجد منع بالاسم لـ scraping/crawling، لكن أي إعادة نشر لمحتوى البوابة علنًا (HTML snapshots أو PDFs كاملة) تتطلب تصريحًا.
4. **لا إعادة استضافة حالية:** لا يوجد أي عنصر mewa في `_data/circulars.json` أو `_data/manual_items.json` أو `_data/overrides.json` (0 مطابقة)، ولا مجلد `assets` في المستودع؛ الأرشيف الحالي لا يعيد نشر PDF/HTML لـ mewa ولا توجد مشكلة إسناد قائمة. أي أرشفة مستقبلية يجب أن تكتفي بالبيانات الوصفية والرابط الرسمي والإسناد الصريح أو تحصل على إذن كتابي.
5. **سلوك المكشطة وUA/TLS:** `common.UA` هو متصفح Chrome/122 مزيف غير وصفي ولا يذكر t3meem؛ `BROWSER_HEADERS` تقتصر على `Accept-Language` و`Upgrade-Insecure-Requests` بلا ترويسات تجاوز WAF/CAPTCHA/تسجيل دخول. TLS لـ mewa سليم (`curl -w ssl_verify_result=0`، HTTP 200؛ `tls_insecure=false`) فلا يُستخدم `curl -k` فعليًا، لكن `insecure_fallback=True` في `common.fetch_page` يسقط صامتًا إلى `-k` عند أي خطأ شهادة مستقبلي.
6. **لا فحص برمجي لـ robots/Crawl-delay:** لا `urllib.robotparser` ولا أي قراءة لـ robots.txt في `common.py` أو `inspect_websites.py` أو `verify_site_profile.py` أو `probe_authorities.py`؛ كما أن `probe_authorities.py` يسجل مرشحات feed غير حقيقية (`/ar/Pages/SiteMap.aspx` صفحة HTML وصورة SVG) ولا يفحص robots عند الاكتشاف.
7. **الوتيرة والحجم:** ~4 مصادر في البروفايل + حتى رابطي اكتشاف لكل دورة، كاش 900s، `retries=1`، معالجة متسلسلة لكل جهة ضمن thread pool 12 عبر ~96 جهة، بلا تنزيل PDF/صور تلقائيًا (`EXCLUDE_EXT`). `sitemap.xml` كبير (~408KB) ويُجلب كاملًا في كل فحص؛ يُفضّل كاش أطول/جلب عند الحاجة. لا توجد معالجة خاصة بـ Crawl-delay (غير موجود أصلًا).
8. **لا واجهات داخلية/API:** لا SharePoint `_api` ولا `_next/data` ولا Strapi ولا search proxy ولا PDFs في البروفايل/السكربتات؛ `authority_probe.json` يذكر `/ar/Pages/SiteMap.aspx` وSVG كمرشحي feed لكنهما غير موجودين في `_data/feeds.json` ولا يُجلبان في الجدولة. `/_api/web` و`/_api/search/query` تعيد HTML وليست API ولا يستخدمها أي سكربت لـ mewa.
9. **GLOBAL/SHARED — bawadir.io:** `bawadir_probe.py` يسحب bawadir.io آليًا رغم البند 8(b) («scrape, crawl, or use any robot or automated means to access the Service») ومخالفة محتملة للبند 8(a) (copy/republish/redistribute). لقطة `_data/bawadir_window.json` تضم 52 عنصر `regulator=mewa` و`coverage.json` يضم 3 مرشحات mewa من بوادر؛ تُسجَّل كمسألة مشتركة تخص تدقيق `bawadir` ولا تُستخدم وحدها لتحديد حكم mewa (للجهة بروفايل رسمي مباشر). لا تغطية لـ mewa في arbiter أو rufof (`0` مطابقة في `_data/arbiter_items.json` و`_data/watch_state.json`).

## Verdict

**noncompliant** — المكوّن `_data/fetch_profiles/mewa.json` (استراتيجية `rss`) يستخدم رابط `https://www.mewa.gov.sa/_layouts/15/feed.aspx?...` المحظور صراحة في robots.txt بالقاعدة `Disallow: *feed.aspx*` لـ `common.UA` ولأي UA، ويُجلب هذا المسار فعليًا عبر `inspect_websites.py` (الذي يشغّله `ci.sh`/`monitor.py`) وعبر `verify_site_profile.py --live` بـ `force=True`. هذا يطابق تعريف `noncompliant`: استخدام فعلي لمسار Disallowed بواسطة robots.txt. تنضاف إليه مخاطر موثقة: شروط الاستخدام تمنع صراحة «نسخ أو إعادة نشر محتوى البوابة دون تصريح» وتسمح فقط بمشاركة الروابط الرسمية؛ الأرشيف لا يعيد نشر أي محتوى mewa حاليًا (0 عناصر) لكن أي إضافة مستقبلية يجب أن تلتزم بالرابط الرسمي والإسناد أو الحصول على إذن. كما أن UA مزيف وغياب فحص robots/Crawl-delay برمجيًا وسقوط TLS الصامت إلى `-k` مخاطر يجب إصلاحها. يوجد خرق مشترك لشروط bawadir.io لا يحدد حكم mewa.

## Required changes / Mitigations

**مطلوب (Required changes):**
1. **إزالة/تعطيل `feed.aspx`:** حذف رابط الخلاصة من `_data/fetch_profiles/mewa.json` (أو إيقافه/وسمه محظورًا) وتغيير الاستراتيجية من `rss` إلى `html-listing` مع جعل `https://www.mewa.gov.sa/ar/MediaCenter/Ads/Pages/default.aspx` و`sitemap.xml` المصدر الرئيسي؛ يجب ألا يجلب أي سكربت (`inspect_websites.py`, `verify_site_profile.py`, `probe_authorities.py`) مسار `*feed.aspx*`.
2. **تطبيق robots.txt برمجيًا (RFC 9309):** قراءة robots.txt لكل مضيف واختيار مجموعة User-agent المطابقة، longest-match، احترام `Crawl-delay` إن وجد، ومعالجة 403/404 كـ unavailable مع تسجيل النتيجة، ورفض أي مسار Disallowed قبل الطلب في `common.fetch_page`/`inspect_websites.py`/`verify_site_profile.py`.
3. **UA وصفي:** استبدال `common.UA` (Chrome/122 المزيف) بوكيل يذكر t3meem والغرض وجهة اتصال مثل `t3meem-archive/1.0 (+contact)` وإزالة ترويسات المتصفح غير الضرورية.
4. **TLS آمن:** تقييد `insecure_fallback` في `common.py` كي لا يسقط صامتًا إلى `curl -k`؛ الإبقاء على تحقق TLS السليم لـ mewa (`ssl_verify_result=0`) وعدم تجاوز أي حظر/WAF/TLS.
5. **الالتزام بحقوق النشر:** الاكتفاء بالعنوان والتاريخ ورابط المصدر الرسمي والإسناد الصريح لوزارة البيئة والمياه والزراعة؛ عدم نشر HTML snapshots أو PDFs كاملة لـ mewa علنًا دون إذن كتابي، تطبيقًا لبند «يمنع نسخ أو إعادة نشر محتوى البوابة دون تصريح» (مشاركة الروابط الرسمية مسموحة «بشرط عدم إساءة استخدامها»).
6. **الوتيرة:** إضافة فاصل/حد معدل لكل مضيف وعدم جلب `sitemap.xml` الكبير في كل دورة إلا عند الحاجة مع كاش أطول، وتفادي ازدواج الجلب بين `inspect_websites` و`probe_authorities`.
7. **GLOBAL/SHARED:** إيقاف `bawadir_probe.py` أو الحصول على إذن خطي من bawadir.io التزامًا بالبند 8(b) (وملامس 8(a)) من شروط `https://bawadir.io/en/terms`؛ يُعالج في تدقيق المجمّعات المخصص ولا يحدد حكم mewa.

**تخفيفات (لم تُعدّل أي سكربتات في هذه المهمة):**
- الوتيرة الحالية منخفضة نسبيًا: ~4 مصادر بروفايل + حتى رابطي اكتشاف لكل دورة، كاش 900s، `retries=1`، بلا تنزيل PDF/صور تلقائي.
- TLS متحقق فعليًا مع mewa دون `-k` (`ssl_verify_result=0`، `tls_insecure=false`)؛ لا ترويسات سرية ولا تجاوز CAPTCHA/تسجيل دخول/WAF.
- لا يوجد حاليًا أي عنصر mewa في الأرشيف ولا إعادة استضافة PDF/HTML؛ الإسناد الرسمي ورابط المصدر مطلوبان لأي سند مستقبلي والامتناع عن الاستخدام التجاري والتعديل.
- استبدال الخلاصة بصفحتي الإعلانات/الأخبار HTML و`sitemap.xml` يلغي مخالفة robots فورًا لأن هذه المسارات مسموحة وفق RFC 9309.
- عدم استخدام SharePoint `_api` أو `_next/data` أو Strapi أو PDFs أو search proxies؛ لا مدخل mewa في `feeds.json` ولا تغطية arbiter/rufof.
- مراقبة robots.txt والشروط دوريًا وإعادة التدقيق عند أي تغيير في robots أو صفحات الشروط أو عند إضافة أرشفة/مرفقات لـ mewa.

## Evidence quotes

```text
# https://www.mewa.gov.sa/robots.txt (HTTP 200, text/plain; charset=UTF-8, 158 bytes)
User-agent: *

Disallow: /_vti_bin/
Disallow: /_catalogs/
Disallow: *feed.aspx*
Disallow: *DispForm.aspx*

Sitemap: https://www.mewa.gov.sa/sitemap.xml
```

```text
# https://www.mewa.gov.sa/_layouts/15/feed.aspx?xsl=1&web=%2Far%2FMediaCenter%2FAds&page=4cac5af2-c1f9-4e28-9ee4-29aff00c35d6&wp=8a59ae3c-f2d3-4bca-ba28-2b01b5af8c2a&pageurl=%2Far%2FMediaCenter%2FAds%2FPages%2Fdefault%2Easpx
HTTP 200, text/xml; charset=utf-8, 4,773 bytes, 15 <item>
<title>مشروع دليل الرقابة الفنية على التعاونيات الزراعية في المملكة العربية السعودية</title>
# NOTE: path matches Disallow: *feed.aspx* => Disallowed for common.UA (and any UA)
```

```text
# https://www.mewa.gov.sa/ar/Ministry/AboutMinistry/RulesAndConditions/Ministrypolicies/Pages/PolicyOfUse.aspx
# (HTTP 200, text/html; charset=utf-8, 313,024 bytes)
دارة الروابط والمحتوى: يمنع نسخ أو إعادة نشر محتوى البوابة دون تصريح
يسمح بمشاركة الروابط الرسمية بشرط عدم إساءة استخدامها
لا تتحمل الوزارة مسؤولية محتوى الجهات الخارجية
...
القيود على الاستخدام يُمنع على المستخدمين القيام بما يلي:
... باستخدام أي أداة أو برنامج أو إجراء يقطع أو قد يقطع تشغيل المنصة
القيام بأي إجراء يضع حمولة غير معقولة أو يتطلب تخزينا ضخما على البنية التحتية للمنصة.
```

```text
# https://www.mewa.gov.sa/ar/Ministry/AboutMinistry/RulesAndConditions/Ministrypolicies/Pages/PolicyDisclaimers.aspx
# (HTTP 200, text/html; charset=utf-8, 287,265 bytes)
التنازل عن المطالبات: mewa.gov وجميع خدماتها ومصادر المعلومات والمواد الأخرى هي للاستخدام الشخصي دون إقرار أو ضمان.
```

```text
# https://www.mewa.gov.sa/ar/Ministry/AboutMinistry/RulesAndConditions/Ministrypolicies/Pages/RulesAndConditions.aspx
# (HTTP 200, 291,915 bytes)
الخصوصية وحماية البيانات ... ويعد استخدام موقع الوزارة الرسمي أو منصة نما بمثابة موافقة من المستخدم على سياسة الخصوصية الخاصة بالمستخدم.
```

```text
# https://www.mewa.gov.sa/ar/MinistryServices/Pages/EservicesAgreement.aspx
# (HTTP 200, 497,947 bytes)
يعتبر دخول الزائر إلى بوابة وزارة البيئة و المياه و الزراعة بمثابة موافقة واقرار لكل ما تتضمنه من شروط وأحكام استخدام ...
يحظر على زائر بوابة وزارة البيئة و المياه و الزراعة الدخول إليها بغرض الإضرار بها، أو إفساد أي من محتوياتها.
```

```text
# https://www.mewa.gov.sa/ar/InformationCenter/Researchs/open-Data-Site/Pages/default.aspx
# (HTTP 200, 268,597 bytes)
البيانات المفتوحة هي تلك البيانات التي يُمكن لأي فرد استخدامها بحرية ودون قيود تقنية أو مالية أو قانونية، وأيضًا إعادة استخدامها ونشرها مع مراعاة متطلبات الرخصة القانونية التي تم نشر هذه البيانات على أساسها.
```

```text
# https://bawadir.io/en/terms (HTTP 200, 23,919 bytes) — GLOBAL/SHARED فقط
8. Acceptable use — You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.
```

```text
# https://bawadir.io/robots.txt (HTTP 200, text/plain; charset=utf-8, 4,099 bytes)
User-agent: *
Allow: /
Disallow: /api/
Disallow: /en/signin
...
# /en/regulators allowed; no Crawl-delay
```

## Proof command

```sh
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id mewa
```
