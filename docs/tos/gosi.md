# ToS & robots audit — gosi (المؤسسة العامة للتأمينات الاجتماعية)

- **id:** `gosi`
- **authority:** المؤسسة العامة للتأمينات الاجتماعية
- **listing:** https://www.gosi.gov.sa/
- **audited:** 2026-12-26
- **verdict:** **conditional** (robots يسمح بكل المسارات المستخدمة أو يعيد 404 بلا قواعد؛ الشروط لا تمنع الحصد الآلي صراحةً لكنها تمنع التوزيع وإعادة الاستخدام والربط دون إذن خطي مسبق وتتضمن بند عدم التلاعب بالمعرّفات؛ السلوك خفيف عبر واجهة JSON رسمية لكن UA مزيف ولا فحص robots/Crawl-delay وسقوط TLS `-k` محتمل، مع خرق GLOBAL/SHARED لشروط bawadir.io)

## Approach

راجعنا `_data/fetch_profiles/gosi.json` و`docs/fetch/gosi.md` ومدخل `gosi` في `_data/authorities.json` (`method=manual`، `notes`: «تعاميم التأمينات للمنشآت»)، و`_data/tos_profiles/_template.json`، و`docs/tos/README.md`، و`_data/feeds.json` (لا توجد خلاصة RSS/Atom لـ gosi)، إضافةً إلى `_data/inspection_state.json` و`_data/sweep_log.json` و`_data/authority_probe.json` و`_data/bawadir_window.json` و`_data/coverage.json` و`_data/circulars.json` و`_data/manual_items.json` و`_data/arbiter_items.json` و`_data/watch_state.json`. وفحصنا السكربتات ذات الصلة: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، `probe_authorities.py`، و`bawadir_probe.py` (لأن `regulator=gosi` يظهر فعليًا في لقطته)، و`watch_indexes.py` (لا يشمل gosi ولا يوجد gosi في `watch_state.json`). لم يُعدَّل أي سكربت أو بروفايل، وكل الأدلة أدناه من طلبات حية بتاريخ 2026-12-26.

**جرد المصادر والمسارات الحية المستخدمة فعليًا (المضيفات: `www.gosi.gov.sa` و`cmsapi.gosi.gov.sa` و`beta.gosi.gov.sa` و`cmsgosi.gosi.gov.sa`، بالإضافة إلى `bawadir.io` للمجمّع المشترك):**

- **البروفايل الرسمي (`_data/fetch_profiles/gosi.json`) — واجهة JSON على `cmsapi.gosi.gov.sa`:**
  - `https://cmsapi.gosi.gov.sa/api/SharePoint/GetAllNewsList?lang=ar` — HTTP 200 `application/json` (291,007 بايت مفكوكة؛ `ItemsCount=390` و`NewsList` يحوي 381 عنصرًا) بحقول `ID, Title, ArticleAbstract, ArticleDate, PageName, ArticleUrlImage`؛ ونسخة `?lang=en` موثقة في `limits`/`notes` وأعيدت HTTP 200 (33,120 بايت منقولة).
  - `https://cmsapi.gosi.gov.sa/api/SharePoint/GetHomeNewsList?lang=ar` — HTTP 200 JSON (1,408 بايت منقولة) أحدث 5 عناصر.
  - `https://cmsapi.gosi.gov.sa/api/SharePoint/GetMediaReleasesList?lang=ar` — HTTP 200 JSON (1,303 بايت منقولة) 3 نشرات مع `PdfUrl` على `cmsgosi.gosi.gov.sa`.
  - `https://cmsapi.gosi.gov.sa/api/SharePoint/GetNewsContent?lang=ar&pageName=0002122026` — HTTP 200 JSON (1,587 بايت منقولة) يعيد `PageContent` HTML للنص الكامل.
  - كل الاستدعاءات بلا ترويسات/مفاتيح خاصة، مع `cache-control: public, max-age=14400` و`cf-cache-status: HIT` و`server: cloudflare` و`ssl_verify_result=0` بلا `-k`.
- **`www.gosi.gov.sa` (قائمة الجهة/الصفحات الموثقة في البروفايل):**
  - `https://www.gosi.gov.sa/` — HTTP 200 HTML (14,560 بايت قوقعة Angular SPA)؛ `authority_probe.json` يسجل `capability=page-no-circ` و`kw_hits=0`.
  - صفحات `discovered.circular_urls`: `https://www.gosi.gov.sa/ar/MediaCenter/News/NewsDetails/1/024122026` و`.../24122026` و`.../002412202600` و`.../0024122026` و`.../0002122026` — كلها HTTP 200 قوقعة SPA (~12.8KB) بلا محتوى.
  - `https://www.gosi.gov.sa/ar/MediaCenter/News` و`https://www.gosi.gov.sa/ar/SystemsAndRegulations` — HTTP 200 قوقعة ~12.8KB.
  - `https://www.gosi.gov.sa/assets/sitemap.xml` و`https://www.gosi.gov.sa/sitemap.xml` — HTTP 200 `application/xml` (6,441 بايت) بـ47 رابطًا ثابتًا لا تتضمن الأخبار/التعاميم.
  - مسارات قديمة موثقة/مفحوصة: `/en/Pages/TermsofUse` و`/ar/TermsAndConditions` و`/en/TermsAndConditions` و`/ar/PrivacyPolicy` و`/ar/TermsOfUse` و`/en/StatisticsAndData/OpenedData/policy` — كلها HTTP 200 قوقعة SPA فارغة (~4.3KB منقولة) لا تحوي شروطًا أو بيانات مفتوحة قابلة للقراءة. `/rss` و`/ar/rss` يعيدان HTTP 200 قوقعة HTML لا خلاصة XML.
- **`beta.gosi.gov.sa` (النسخة الرسمية الجديدة الموثقة في البروفايل + صفحات الشروط):**
  - `https://beta.gosi.gov.sa/news/0002122026` — HTTP 200 HTML (224,234 بايت منقولة، SSR كامل للنص).
  - `https://beta.gosi.gov.sa/sitemap.xml` — HTTP 200 `application/xml` (83,823 بايت مفكوكة) بـ182 رابطًا ثابتًا لا يتضمن الأخبار.
  - `https://beta.gosi.gov.sa/` و`/terms-of-use` و`/en/terms-of-use` و`/terms-and-conditions` و`/en/terms-and-conditions` و`/privacy-policy` و`/chacs-policy` و`/platform-security-policy` و`/about` و`/terms` و`/terms-conditions` — كلها HTTP 200. (ملاحظة: `/terms` تعرض «المصطلحات»، و`/terms-conditions` تعرض «الشروط والأحكام».)
- **`cmsgosi.gosi.gov.sa` (روابط PDF من `GetMediaReleasesList`):**
  - `https://cmsgosi.gosi.gov.sa/MediaCenter/MediaReleases/Documents/OccupationalSafetyandHealthv3.pdf` (HEAD HTTP 200 `application/pdf`، وطلب Range أعاد HTTP 206 `application/pdf` يبدأ بـ `%PDF-1.6`)، و`.../SANED.pdf`، و`.../Taqdeer.pdf`.
- **السكربتات:** `inspect_websites.py` يجلب مصادر البروفايل الأربعة متسلسلة للجهة (ضمن 12 خيطًا على مستوى جميع الجهات) عبر `common.fetch_page`، ولا يتتبّع روابط PDF (`EXCLUDE_EXT`). `monitor.py` يستدعي `inspect_websites.py`. `verify_site_profile.py` يجلب نفس المصادر الأربعة في كاش مؤقت ثم ينظفه. `probe_authorities.py` يجلب `https://www.gosi.gov.sa/` فقط. `coverage_audit.py` لا يجلب أي مضيف من مضيفي gosi (يقرأ الملفات المحفوظة). `bawadir_probe.py` يجلب `https://bawadir.io/en/regulators` وصفحة `https://bawadir.io/en/regulators/gosi?from=2026-09-21&to=2026-12-22&sort=newest` (HTTP 200، 15 مقالة) لأن `regulator=gosi` يظهر فعليًا في `_data/bawadir_window.json` (15 عنصرًا: 14 Press Release و1 Unclassified).
- **لا خلاصة RSS/Atom ولا تغطية arbiter/rufof:** `_data/feeds.json` و`_data/arbiter_items.json` و`_data/watch_state.json` بلا gosi؛ `harvest_arbiter.py` و`watch_indexes.py` لا يمسّان gosi.

## Robots.txt

- `https://www.gosi.gov.sa/robots.txt` → **HTTP 200** `text/plain` (79 بايت):

```text
User-agent: *
Disallow:
Sitemap: https://www.gosi.gov.sa/assets/sitemap.xml
```

  `Disallow:` فارغ تحت `User-agent: *` = السماح بكل المسارات؛ **لا يوجد `Crawl-delay`**.

- `https://beta.gosi.gov.sa/robots.txt` → **HTTP 200** `text/plain` (24 بايت):

```text
User-Agent: *
Allow: /
```

  السماح بكل المسارات وبلا `Crawl-delay`.

- `https://cmsapi.gosi.gov.sa/robots.txt` → **HTTP 404** (0 بايت، بلا قواعد).
- `https://cmsgosi.gosi.gov.sa/robots.txt` → **HTTP 404** `text/html` (1,620 بايت صفحة SharePoint `PageNotFoundError` بها `<meta name="Robots" content="NOINDEX">`، بلا قواعد robots).
- وفق **RFC 9309**: `www.gosi.gov.sa` تسمح بكل المسارات ضمن `User-agent: *`؛ `beta.gosi.gov.sa` تسمح بـ `Allow: /`؛ و**4xx على cmsapi/cmsgosi تعني robots غير متاح ويمكن للزاحف الوصول لأي مسار** (unavailable). لا توجد قاعدة `Disallow` ولا `Crawl-delay` على أي مضيف. الوكيل الفعلي `common.UA` (Chrome 122 المزيف) وأي وكيل آخر يقعان تحت `User-agent: *`/`User-Agent: *` (و`common.UA` ليس وكيل Googlebot/OAI/Perplexity المذكورين في robots بوادر).
- **النتيجة:** كل المسارات المستخدمة **مسموحة**: `/`، `/ar/MediaCenter/News/NewsDetails/1/<PageName>`، `/ar/MediaCenter/News`، `/ar/SystemsAndRegulations`، `/assets/sitemap.xml` و`/sitemap.xml`، `/api/SharePoint/GetAllNewsList` و`GetHomeNewsList` و`GetMediaReleasesList` و`GetNewsContent` على cmsapi، `/news/<PageName>` و`/sitemap.xml` وصفحات الشروط على beta، وملفات PDF على cmsgosi. `crawl_delay_seconds = null` في كل المكوّنات.
- **رويوت المجمّع bawadir.io (GLOBAL/SHARED):** `https://bawadir.io/robots.txt` → HTTP 200 `text/plain; charset=utf-8` (4,099 بايت): `User-agent: * / Allow: /` مع `Disallow` لـ `/api/` و`/en/signin` و`/ar/signin` و`/en/verify` و`/ar/verify` و`/en/settings` و`/ar/settings` و`/en/digest` و`/ar/digest` و`/en/confirm` و`/ar/confirm` و`/en/unsubscribe` و`/ar/unsubscribe` و`/en/browse?` و`/ar/browse?` و`/*?*partial=` و`/*?*count=` (ونفس القواعد لعدد من وكلاء AI). مسار `/en/regulators/gosi?from=...&to=...&sort=newest` مسموح وبلا `Crawl-delay`.

## Terms of Service

- **اتفاقية الاستخدام** — `https://beta.gosi.gov.sa/terms-of-use` (HTTP 200) و`https://beta.gosi.gov.sa/en/terms-of-use` (HTTP 200). الصفحة مرتبطة من فوتر beta. **لا توجد فيها أي عبارة عن الحصد الآلي أو الزحف أو الروبوتات أو Data Mining أو API**. البنود ذات الصلة:

  > «إن حقوق الطبع في الصفحات والشاشات والمعلومات وجميع المواد في الاتفاقية بما فيها الموقع أو أي صفحة فرعية تمتلكها المؤسسة من خلال ترخيص، فيما عدا ما يشار إليه بخلاف ذلك. ويمكن طباعة أو نسخ أو تحميل أو التخزين مؤقتاً من الموقع أو أي صفحة فرعية لأجل المعلومات الشخصية أو عند استخدام أي منتجات أو خدمات لأي صفحة فرعية. ولا يمكن تعديل أو تغيير أي مواد تقوم بطباعتها أو تحميلها من الموقع أو الصفحات الفرعية ... ولا يمكن توزيع هذه المواد على الآخرين، ويمنع أي استخدام آخر لها إلا إذا طلبت إذناً خطياً مسبقاً بذلك وحصلت عليه. لا يجوز لأي شخص استخدام أي قسم من أقسام الموقع في أي موقع آخر أو ربط أي موقع آخر بالموقع أو صفحاته الفرعية دون الحصول على إذن خطي مسبق بذلك أو موافقة المؤسسة العامة للتأمينات الاجتماعية.»

  النسخة الإنجليزية تؤكد: «This material may not be distributed to others, and any other use of it is prohibited unless you request and obtain prior written permission. No person may use any part of the site on any other site or link any other site to the site or its sub-pages without prior written permission or the approval of the General Organization for Social Insurance.»

  وتحت «تجنب سوء الاستخدام»:

  > «عدم التلاعب بالمعرّفات بهدف إخفاء مصدر أي محتويات يتم نقلها من خلال الإنترنت. عدم التدخل أو تعطيل الخدمة أو الخادم أو الشبكات المرتبطة مع الخدمة أو عدم الامتثال لأي متطلبات أو إجراءات أو سياسات أو لوائح الشبكات التي ترتبط مع الخدمة.»

  English: «Not to manipulate identifiers to disguise the origin of any content transmitted over the Internet.» كما تحتفظ المؤسسة بحق إلغاء الدخول «إذا كان استهلاك المستخدم لهذه الوسيلة يتجاوز شروط هذه الاتفاقية أو الاستخدام المألوف والمعقول لهذه الخدمة». تاريخ آخر تحديث: 2026/06/07، وآخر تعديل للصفحة 21 ديسمبر 2026.

- **الشروط والأحكام** — `https://beta.gosi.gov.sa/terms-and-conditions` (HTTP 200، النسخة الإنجليزية `/en/terms-and-conditions` HTTP 200) وتشمل الموقع والتطبيقات. في قسم شبكات التواصل:

  > «يجوز إعادة نشر مشاركات المؤسسة عبر صفحاتها في شبكات التواصل الاجتماعي وإبداء الرأي حيالها شريطة ألا يتم التعديل عليها أو العبث بها، وأن يذكر اسم حساب مالك تلك المشاركات.»

  > «إن جميع العلامات التجارية والشعارات والصور المستخدمة في حساباتنا على مواقع التواصل الاجتماعي وحقوق النشر في المحتوى الذي ننشره عبر حساباتنا هي ملكية فكرية للمؤسسة العامة للتأمينات الاجتماعية، ولا يجوز نسخ هذه المواد أو إساءة استخدامها بأي طريقة كانت، أو حتى استخدامها لأغراض تجارية دون الحصول على موافقة مسبقة من المؤسسة، ما لم يُنَصّ على خلاف ذلك.»

  وتعرض بندًا مماثلًا لحقوق الطبع ومنع التوزيع والاستخدام الآخر والربط دون إذن خطي مسبق في قسم شروط استخدام الموقع والتطبيقات.

- **سياسة الخصوصية** — `https://beta.gosi.gov.sa/privacy-policy` (HTTP 200): تخص البيانات الشخصية وفق نظام حماية البيانات الشخصية، ولا تمنع قراءة الصفحات العامة أو الحصد الآلي. **سياسة أمن المنصة** `/platform-security-policy` و**سياسة الشكاوى** `/chacs-policy` و**شروط تقدير** `/taqdeer-terms` (HTTP 200) لا تضيف منعًا للحصد.
- **البيانات المفتوحة:** رابط `https://www.gosi.gov.sa/en/StatisticsAndData/OpenedData/policy` (والمسار العربي) يعيد HTTP 200 قوقعة SPA فارغة (~4.3KB منقولة) بلا نص سياسة؛ و`https://open.data.gov.sa/ar/terms` يعيد HTTP 200 `text/html` (247 بايت) صفحة WAF «Request Rejected». لا يستخدم السكربت البوابة الوطنية ولا يجلب سياسة البيانات المفتوحة، ولا يوجد ترخيص مفتوح خاص بالتعاميم/PDFs.
- **شروط المجمّع bawadir.io (GLOBAL/SHARED)** — `https://bawadir.io/en/terms` (HTTP 200 HTML 23,919 بايت)، البند 8 Acceptable use:

  > «You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.»

## Findings

1. **Robots مسموح بالكامل:** `www.gosi.gov.sa/robots.txt` HTTP 200 (79 بايت) بـ `User-agent: *` و`Disallow:` فارغ؛ `beta.gosi.gov.sa/robots.txt` HTTP 200 بـ `Allow: /`؛ `cmsapi.gosi.gov.sa/robots.txt` و`cmsgosi.gosi.gov.sa/robots.txt` HTTP 404 بلا قواعد. لا `Crawl-delay`؛ كل المسارات المستخدمة مسموحة وفق RFC 9309.
2. **لا منع صريح للحصد الآلي، لكن تقييد قوي للتوزيع والاستخدام والربط:** اتفاقية الاستخدام والشروط والأحكام لا تذكر scraping/crawling/bots/API، لكنها تمنع صريحًا توزيع مواد الموقع على الآخرين وأي استخدام آخر إلا بإذن خطي مسبق، وتمنع استخدام أي قسم من الموقع في أي موقع آخر أو ربط أي موقع آخر بالموقع دون إذن خطي مسبق. لذلك أي إعادة نشر علنية لمحتوى GOSI أو نشر روابطه في مواد t3meem العامة يستوجب إذنًا كتابيًا مسبقًا أو الاكتفاء بعدم النشر/المرجع النصي.
3. **بند التلاعب بالمعرّفات:** الشروط تلتزم «عدم التلاعب بالمعرّفات بهدف إخفاء مصدر أي محتويات يتم نقلها من خلال الإنترنت»؛ `common.UA` هو Chrome/122 مزيف غير وصفي يخفي هوية t3meem.
4. **سلوك الحصد:** الطلبات عبر واجهة JSON الرسمية `cmsapi.gosi.gov.sa/api/SharePoint/*` وصفحات www/beta العامة فقط؛ لا WAF/CAPTCHA/login/paywall bypass، لا ترويسات خاصة أو مفاتيح، ولا `curl -k` مستخدم فعليًا (كل المضيفين `ssl_verify_result=0` بلا `-k`). لكن `common.fetch_page` يحتفظ بـ `insecure_fallback=True` الذي يسقط صامتًا إلى `curl -k` عند أي خطأ شهادة.
5. **واجهة JSON غير موثقة بشروط API:** `/api/SharePoint/*` تسمية SharePoint لكنها JSON مخصص بلا شروط API عامة ولا ترخيص إعادة استخدام؛ كمصدر فحص خفيف والاستدعاءات محدودة الأربعة مقبولة مبدئيًا، لكن يجب عدم التوسع إلى استدعاء `GetNewsContent` لكل الـ381 عنصرًا أو زحف شامل.
6. **الوتيرة والكاش:** 4 طلبات API متسلسلة للجهة في `inspect_websites.py`/`verify_site_profile.py` ضمن 12 خيطًا على مستوى جميع الجهات، كاش 900 ثانية، `retries=1`، timeout 20-30 ثانية، و`EXCLUDE_EXT` يمنع تنزيل PDFs آليًا. استجابة `GetAllNewsList` مفكوكة 291,007 بايت مع `cache-control: public, max-age=14400`؛ TTL=900 أقصر من `max-age` لكنه لا يسبب تحميلًا كبيرًا.
7. **لا إعادة استضافة حالية لمحتوى GOSI:** العنصر الوحيد المرتبط بـ gosi في `_data/circulars.json` هو `gosi-service-improvements` ومصدره `https://www.okaz.com.sa/economy/na/2275795` ولقطته HTML من عكاظ (`assets/html/gosi-service-improvements.html`) وليس من `gosi.gov.sa`؛ لا توجد PDFs أو HTML snapshots من gosi.gov.sa/cmsgosi.gosi.gov.sa في الأرشيف ولا عناصر gosi في `arbiter_items.json`. هذا يمنع اعتبار التقييد التعاقدي مخالفة نشطة الآن، لكن الخطر المستقبلي قائم لأن البروفايل يوثّق `GetNewsContent` وروابط PDF وSSR.
8. **قوقعة SPA ولا خلاصات:** `www.gosi.gov.sa` وصفحاتها القديمة تعيد 200 بقوقعة Angular ~12.8KB بلا محتوى؛ `/rss` و`/ar/rss` يعيدان قوقعة HTML؛ `sitemap.xml` القديم (47 رابطًا) والجديد (182 رابطًا) لا يتضمنان الأخبار/التعاميم. `inspection_state.json` الأخير (2026-12-22) يسجل صفحة listing واحدة فقط 14,560 بايت capability=`page-no-circ`؛ monitor سيستخدم البروفايل الجديد.
9. **GLOBAL/SHARED — bawadir.io:** `bawadir_probe.py` يسحب bawadir.io آليًا لـ78 جهة منها gosi؛ `bawadir_window.json` يضم 15 عنصر `regulator=gosi` (14 Press Release و1 Unclassified) والصفحة الحية 200 HTML 15 مقالة. البند 8(b) يمنع scrape/crawl/automated means والبند 8(a) يمنع النسخ/إعادة التوزيع خارج الاستخدام الداخلي؛ هذا خرق مشترك لا يحدد حكم gosi لوجود مكشطة رسمية مباشرة، والعناصر تحمل روابط مصدر وصفية إلى `www.gosi.gov.sa` ولا يجلب `bawadir_probe.py` موقع gosi.
10. **`coverage_audit.py`:** لا يجلب أي مضيف من مضيفي gosi؛ يقرأ الحالة واللقطات المحفوظة فقط.
11. **لا تغطية arbiter/rufof:** `arbiter_items.json` و`watch_state.json` و`feeds.json` بلا gosi؛ `watch_indexes.py` لا يشمل gosi.
12. **دليل حي للبروفايل:** `verify_site_profile.py --live` أعاد `[OK ] gosi (المؤسسة العامة للتأمينات الاجتماعية) | http=200 bytes=291007 candidates=0 kw=8` و`PROFILES: total=1 passed=1 failed=0 live=True` مع EXIT=0.

## Verdict

**conditional** — لا يوجد خرق robots (كل المسارات المستخدمة مسموحة أو مضيفوها يعيدون 404 بلا قواعد وبلا Crawl-delay)، ولا يوجد منع صريح للحصد الآلي/الزحف في شروط gosi، والأرشيف الحالي لا يعيد استضافة أي PDF/HTML/لقطة من gosi.gov.sa، والسلوك المباشر خفيف ومتسلسل عبر واجهة JSON رسمية مع TLS متحقق. لكن المخاطر القابلة للإدارة قائمة: الشروط تمنع صريحًا التوزيع والاستخدام الآخر والربط دون إذن خطي مسبق، وبند عدم التلاعب بالمعرّفات يستدعي UA وصفيًا، و`common.UA` مزيف، ولا فحص برمجي لـ robots/Crawl-delay، و`insecure_fallback=True` قد يسقط صامتًا إلى `curl -k`، والواجهات `SharePoint` غير موثقة بشروط API، مع خرق GLOBAL/SHARED لشروط bawadir.io من `bawadir_probe.py` (لا يحدد حكم gosi لوجود مكشطة رسمية مباشرة). لا توجد تغييرات إلزامية حالية بموجب robots/الشروط، والتوصيات أدناه لازمة لإدارة المخاطر ومنع أي مخالفة مستقبلية عند الأرشفة/النشر.

## Required changes / Mitigations

- استبدال `common.UA` (Chrome/122 المزيف) بوكيل وصفي مثل `t3meem-archive/1.0 (+contact)` وعدم انتحال متصفح؛ الشروط تمنع التلاعب بالمعرّفات لإخفاء المصدر.
- إضافة فحص برمجي لـ `robots.txt` في `common.fetch_page` يطبق RFC 9309 longest-match و`Crawl-delay` لكل مضيف (مع معالجة 404 كـ«غير متاح/مسموح») وتسجيل/مراقبة تغيّر robots لكل من `www.gosi.gov.sa` و`beta.gosi.gov.sa` و`cmsapi.gosi.gov.sa` و`cmsgosi.gosi.gov.sa`.
- تقييد `insecure_fallback` في `common.py` وتسجيل سبب أي استخدام لـ `curl -k` لكل مضيف بدل السقوط الصامت؛ والإبقاء على تحقق TLS مفعّلًا للمضيفات الأربعة (ناجح حاليًا `ssl_verify_result=0`).
- الإبقاء على استخدام GET البسيط بلا ترويسات/مفاتيح لواجهة cmsapi الرسمية وعدم إضافة `_api`/`_next/data`/Strapi/search proxies أو محاولات تجاوز WAF/CAPTCHA/login؛ مراعاة `cache-control: max-age=14400` وعدم استدعاء `GetNewsContent` لكل PageName دفعة واحدة.
- عدم إعادة استضافة أي PDF من `cmsgosi.gosi.gov.sa` أو `PageContent` HTML كامل أو لقطة SSR من `beta.gosi.gov.sa` علنًا دون إذن خطي مسبق؛ الاكتفاء برابط المصدر الرسمي وإسناد «المؤسسة العامة للتأمينات الاجتماعية» ومقتطف قصير، أو طلب موافقة كتابية قبل أي أرشفة كاملة.
- مراجعة شرط الروابط (منع استخدام أي قسم من الموقع في موقع آخر أو ربط أي موقع آخر بالموقع دون إذن خطي مسبق) قبل نشر روابط gosi.gov.sa في مواد t3meem العامة؛ الأفضل طلب إذن كتابي أو تجنب نشر الروابط المباشرة.
- عند إضافة أي سند GOSI مستقبلًا من مصدر رسمي: حفظ `source` الرسمي ورابط الصفحة/الملف وإسناد الجهة وعدم الإيحاء بالصفة الرسمية، ومراعاة منع التعديل/العبث والاستخدام التجاري وشرط الإسناد عند استخدام مشاركات التواصل الاجتماعي.
- الإبقاء على الحجم المنخفض (4 طلبات متسلسلة للجهة، كاش 900 ثانية أو احترام 14400، `retries=1`) وعدم تنزيل PDFs آليًا (`EXCLUDE_EXT` قائم) وعدم إضافة auto_ingest لـ gosi.
- عدم إضافة RSS/Atom من `/rss` أو `/ar/rss` (قوقعة SPA HTML) وعدم توسيع الفهرسة إلى الـ sitemaps الثابتة، وعدم محاولة تجاوز WAF على `open.data.gov.sa/ar/terms`.
- **GLOBAL/SHARED:** إيقاف `bawadir_probe.py` أو الحصول على إذن خطي من bawadir.io، وعدم نسخ/إعادة توزيع محتوى بوادر خارج الاستخدام الداخلي التزامًا بالبند 8(a)-(c)، ومعالجة ذلك في تدقيق المجمّعات المستقل دون تعليق حكم gosi عليه.

## Evidence quotes

```text
# https://www.gosi.gov.sa/robots.txt (HTTP 200, text/plain, 79 bytes)
User-agent: *
Disallow:
Sitemap: https://www.gosi.gov.sa/assets/sitemap.xml

# https://beta.gosi.gov.sa/robots.txt (HTTP 200, text/plain, 24 bytes)
User-Agent: *
Allow: /

# https://cmsapi.gosi.gov.sa/robots.txt → HTTP 404 (0 bytes, no rules)
# https://cmsgosi.gosi.gov.sa/robots.txt → HTTP 404 text/html (1,620 bytes, SharePoint PageNotFoundError with Robots NOINDEX)
# RFC 9309: 4xx robots = unavailable, crawler MAY access any resource; no Crawl-delay on any host.
```

```text
# https://beta.gosi.gov.sa/terms-of-use (HTTP 200; last updated 2026/06/07, page modified 2026-12-21)
ولا يمكن تعديل أو تغيير أي مواد تقوم بطباعتها أو تحميلها من الموقع أو الصفحات الفرعية، بما فيها وليس حصراً، استبعاد أي علامات تعريفية أو عناوين تتعلق بهذه المواد. ولا يمكن توزيع هذه المواد على الآخرين، ويمنع أي استخدام آخر لها إلا إذا طلبت إذناً خطياً مسبقاً بذلك وحصلت عليه. لا يجوز لأي شخص استخدام أي قسم من أقسام الموقع في أي موقع آخر أو ربط أي موقع آخر بالموقع أو صفحاته الفرعية دون الحصول على إذن خطي مسبق بذلك أو موافقة المؤسسة العامة للتأمينات الاجتماعية.

عدم التلاعب بالمعرّفات بهدف إخفاء مصدر أي محتويات يتم نقلها من خلال الإنترنت. ... تحتفظ المؤسسة بحقها في إلغاء دخول حساب المستخدم إلى الخدمة ، إذا كان استهلاك المستخدم لهذه الوسيلة يتجاوز شروط هذه الاتفاقية أو الاستخدام المألوف والمعقول لهذه الخدمة.

# https://beta.gosi.gov.sa/en/terms-of-use (HTTP 200)
This material may not be distributed to others, and any other use of it is prohibited unless you request and obtain prior written permission. No person may use any part of the site on any other site or link any other site to the site or its sub-pages without prior written permission or the approval of the General Organization for Social Insurance.
Not to manipulate identifiers to disguise the origin of any content transmitted over the Internet.
```

```text
# https://beta.gosi.gov.sa/terms-and-conditions (HTTP 200)
يجوز إعادة نشر مشاركات المؤسسة عبر صفحاتها في شبكات التواصل الاجتماعي وإبداء الرأي حيالها شريطة ألا يتم التعديل عليها أو العبث بها، وأن يذكر اسم حساب مالك تلك المشاركات.
إن جميع العلامات التجارية والشعارات والصور المستخدمة في حساباتنا على مواقع التواصل الاجتماعي وحقوق النشر في المحتوى الذي ننشره عبر حساباتنا هي ملكية فكرية للمؤسسة العامة للتأمينات الاجتماعية، ولا يجوز نسخ هذه المواد أو إساءة استخدامها بأي طريقة كانت، أو حتى استخدامها لأغراض تجارية دون الحصول على موافقة مسبقة من المؤسسة، ما لم يُنَصّ على خلاف ذلك.
```

```text
# https://cmsapi.gosi.gov.sa/api/SharePoint/GetAllNewsList?lang=ar
HTTP 200 application/json; charset=utf-8; 291,007 bytes uncompressed; ItemsCount=390, NewsList len=381;
cache-control: public, max-age=14400; cf-cache-status: HIT; server: cloudflare; ssl_verify_result=0
# GetHomeNewsList?lang=ar → 200; GetMediaReleasesList?lang=ar → 200 (3 PDF URLs);
# GetNewsContent?lang=ar&pageName=0002122026 → 200 with PageContent HTML; GetAllNewsList?lang=en → 200.

# https://cmsgosi.gosi.gov.sa/MediaCenter/MediaReleases/Documents/OccupationalSafetyandHealthv3.pdf
HEAD HTTP 200 application/pdf; Range request HTTP 206 application/pdf; starts with %PDF-1.6; ssl_verify_result=0
```

```text
# https://www.gosi.gov.sa/ (HTTP 200 HTML, 14,560 bytes Angular SPA shell)
https://www.gosi.gov.sa/assets/sitemap.xml → HTTP 200 application/xml, 6,441 bytes, 47 static URLs (no news)
https://beta.gosi.gov.sa/sitemap.xml → HTTP 200 application/xml, 83,823 bytes uncompressed, 182 static URLs (no news)
https://beta.gosi.gov.sa/news/0002122026 → HTTP 200 text/html, 224,234 bytes downloaded (full SSR)
https://www.gosi.gov.sa/rss and /ar/rss → HTTP 200 text/html SPA shell (not a feed)
# Old www routes: /ar/MediaCenter/News, /ar/SystemsAndRegulations, /en/Pages/TermsofUse,
# /ar/TermsAndConditions, /en/StatisticsAndData/OpenedData/policy → 200 SPA shells (~12.8KB)
# https://open.data.gov.sa/ar/terms → HTTP 200 text/html 247 bytes: "Request Rejected" (WAF; not used)
```

```text
# https://bawadir.io/robots.txt (HTTP 200 text/plain; charset=utf-8, 4,099 bytes)
User-agent: *
Allow: /
Disallow: /api/
Disallow: /en/signin
Disallow: /ar/signin
...
Sitemap: https://bawadir.io/sitemap.xml
# (path /en/regulators/gosi?from=2026-09-21&to=2026-12-22&sort=newest allowed, no Crawl-delay)

# https://bawadir.io/en/terms (HTTP 200 HTML, 23,919 bytes)
8. Acceptable use You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.

# https://bawadir.io/en/regulators/gosi?from=2026-09-21&to=2026-12-22&sort=newest
HTTP 200 text/html; 15 articles (data-pages=1); _data/bawadir_window.json has 15 regulator=gosi items
(14 GOSI · Press Release, 1 GOSI · Unclassified), all with descriptive gosi.gov.sa source links.
```

```text
# Archive check
_data/circulars.json → only gosi-related item: gosi-service-improvements, source=https://www.okaz.com.sa/economy/na/2275795
(HTML snapshot from Okaz, not gosi.gov.sa); no gosi.gov.sa / cmsgosi.gosi.gov.sa PDF/HTML in archive.

# Live proof
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id gosi --live
[OK ] gosi (المؤسسة العامة للتأمينات الاجتماعية) | http=200 bytes=291007 candidates=0 kw=8
PROFILES: total=1 passed=1 failed=0 live=True
EXIT=0
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id gosi
```
