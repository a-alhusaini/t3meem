# ToS & robots audit — rcmc (الهيئة الملكية لمدينة مكة المكرمة والمشاعر المقدسة)

- **id:** `rcmc`
- **authority:** الهيئة الملكية لمدينة مكة المكرمة والمشاعر المقدسة (RCMC)
- **listing:** https://www.rcmc.gov.sa/
- **audited:** 2026-12-26
- **verdict:** **conditional** (robots allows every in-use path and TLS is valid; ToS restricts use to non-commercial/personal and forbids copying/modifying/reproducing/distributing without prior written approval, fake UA / no programmatic robots enforcement / dormant TLS `-k` fallback / PDF rehosting caution; shared bawadir violation recorded as GLOBAL/SHARED and not used to set this site's verdict because a direct official-site scraper exists)

## Approach

راجعنا `_data/fetch_profiles/rcmc.json`، `docs/fetch/rcmc.md`، مدخل `rcmc` في `_data/authorities.json` (method=manual، listing=https://www.rcmc.gov.sa/، bawadir_id=rcmc)، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، `_data/feeds.json` (لا مدخل لـ rcmc)، والسكربتات المشتركة `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، بالإضافة إلى `bawadir_probe.py` و`probe_authorities.py` و`harvest_feeds.py` و`watch_indexes.py` و`ci.sh` و`.github/workflows/t3meem.yml` والحالة المحفوظة `_data/inspection_state.json` / `_data/authority_probe.json` / `_data/coverage.json` / `_data/bawadir_window.json`. جرى التحقق الحي في 2026-12-26 بـ `curl` وPython (بما فيه تشغيل `verify_site_profile.py --live` و`inspect_websites.py --only rcmc --force` دون تعديل أي ملف دائم)، وTLS متحقق دون `-k` (`ssl_verify_result=0`، `tls_insecure=false`). لم يُعدَّل أي سكربت أو بروفايل.

**جرد المصادر والـendpoints الحية (المضيف المباشر: `www.rcmc.gov.sa`، ومضيف المجمّع المشترك: `bawadir.io`):**

- **`_data/fetch_profiles/rcmc.json` (`strategy: html-section`) — fetch_urls:**
  - `https://www.rcmc.gov.sa/news` (`kind: listing`) — HTTP 200 HTML 126,292 bytes (uncompressed)؛ 6 بطاقات/صفحة وترقيم `?page=1..23` بإجمالي 133 عنصرًا (الصفحة 23 فيها عنصر واحد، والصفحة 24 بلا بطاقات). كل بطاقة تحمل رابط `/news/<slug>`؛ عيّنة حية `/news/central-management-office-1st-meeting` → HTTP 200 24,952 bytes.
  - `https://www.rcmc.gov.sa/media-center/guidelines` (`kind: section`) — HTTP 200 HTML 100,476/103,637 bytes؛ 10 روابط PDF فريدة: 7 تحت `/RCMC/media/RCMCGallery/{PDF,files,Guides}/` و3 تحت `/getattachment/<uuid>/*.pdf?lang=ar-SA`. عيّنة HEAD لـ `اضاحي.pdf`: HTTP 200 `application/pdf` Content-Length 7,239,611. **السكربتات لا تنزّل PDF تلقائيًا** (`EXCLUDE_EXT` في `inspect_websites.py`)، والبروفايل يسرد الروابط كـ `discovered` فقط.
  - `https://www.rcmc.gov.sa/e-services/tnc` (`kind: section`) — HTTP 200 HTML 121,111/124,324 bytes؛ ترقيم `?page=1..4` وروابط `/e-services/tnc/<slug>` (9 روابط فريدة في الصفحة الأولى، وsitemap يضم 35 رابط عنصر).
  - `https://www.rcmc.gov.sa/sitemap.xml` (`kind: sitemap`) — HTTP 200 `application/xml` 45,481 bytes؛ 260 `<loc>`: 133 `/news/` + 35 `/e-services/tnc/` + صفحات ثابتة منها `/pages/terms-of-use` و`/pages/privacy-policy` و`/pages/ohsp`.
  - **نقطة POST رسمية إضافية:** `POST https://www.rcmc.gov.sa/news/getnews` (multipart/form-data بالحقول `page`, `date`, `category`, `keyword`) → HTTP 200 `text/html` 2,089 bytes مع `X-Total-Count: 133`, `X-Current-Page: 1`, `X-Page-Size: 6`؛ GET عليها → HTTP 500 فارغ. **غير مستخدمة في `fetch_urls` أو أي سكربت.**
- **`common.py` + `inspect_websites.py` + `verify_site_profile.py` + `monitor.py`:**
  - الإدراج الرسمي `https://www.rcmc.gov.sa/` (HTTP 200 HTML 100,214 bytes).
  - `inspect_websites.py` يأخذ مصادر البروفايل الأربعة ثم يتبع حتى صفحتين داخليتين عبر `select_discovery_links(follow=2)`؛ التشغيل الحي جلب 6 صفحات HTTP 200 جميعها `tls_insecure=false`: `/news`، `/media-center/guidelines`، `/e-services/tnc`، `/sitemap.xml`، `/about-rcmc/organizational` (122,693 bytes)، `/media-center` (92,442 bytes). لم يُجلب أي مسار محظور.
  - `verify_site_profile.py --id rcmc --live` → `passed=1 failed=0 live=True`، المصادر الأربعة HTTP 200 (`tls_insecure=false`)، `guidelines` أظهر `pdf_links=10`.
- **`_data/feeds.json`:** لا يوجد أي مدخل لـ rcmc (المدخلات فقط hrsd/zatca/misa/hrc/rcrc)، لذا `harvest_feeds.py` لا يجلب الموقع. لا توجد RSS/Atom (`/news/rss` و`/rss.xml` → HTTP 500)، ولا JSON API، ولا SharePoint `_api`، ولا Next.js `_next/data`، ولا Strapi، ولا search proxy.
- **`coverage_audit.py`:** لا يجري طلب HTTP إلى rcmc؛ يقرأ `_data/inspection_state.json`/`_data/sweep_log.json`/`_data/bawadir_window.json` ويكتب `auth:rcmc` (candidates=1، archived=0، excluded=1، gaps=0).
- **`bawadir.io` (مكوّن المجمّع المشترك — rcmc يظهر فعلًا في اللقطة/التغطية):** `https://bawadir.io/en/regulators`، `https://bawadir.io/en/regulators/rcmc?from=2026-09-21&to=2026-12-22&sort=newest` (HTTP 200 HTML 41,769 bytes)، وروابط `/en/instruments/rcmc-...` (14 عنصرًا في `_data/bawadir_window.json`، منها 9 Press Release و4 Unclassified و1 Press Release·UQN، وكلها `source` إلى `www.rcmc.gov.sa/news/...`).
- **arbiter/rufof:** صفر ذكر لـ rcmc في `_data/arbiter_items.json` و`_data/watch_state.json` و`_data/feeds.json`؛ `watch_indexes.py` يغطي sama/ia/moj/momah/hrsd فقط؛ لذلك لم تُضف مكوّنات arbiter/rufof.

## Robots.txt

`https://www.rcmc.gov.sa/robots.txt` → **HTTP 200** `text/plain`، **161 byte** غير مضغوط (gzip Content-Length 139، `Last-Modified: Mon, 19 Oct 2026 18:58:50 GMT`):

```text
User-agent: *
Allow: /
Disallow: /search
Disallow: /en-us/search
Disallow: /en-us/developed-districts-program

Sitemap: https://www.rcmc.gov.sa/sitemap.xml
```

- **Crawl-delay:** لا يوجد (`null`).
- **تقييم RFC 9309 longest-match لوكيلنا `common.UA` (Chrome/122 المزيف) ولـ `User-Agent: Mozilla/5.0` (ترويسة البروفايل) ولأي وكيل وصفي:** كلها لا تطابق مجموعة بوت محددة فتسري `User-agent: *`. القاعدة الأطول لمسار داخل `/search` أو `/en-us/search` أو `/en-us/developed-districts-program` هي `Disallow` (طول 7/13/34)؛ أما بقية المسارات فتطابق `Allow: /` (طول 1).
  - **Allowed (كلها مستخدمة فعليًا):** `/`، `/news`، `/news?page=1..23`، `/news/<slug>`، `/media-center/guidelines`، `/media-center`، `/e-services/tnc`، `/e-services/tnc/<slug>`، `/sitemap.xml`، `/about-rcmc/organizational`، `/pages/terms-of-use`، `/pages/privacy-policy`، `/pages/ohsp`، `/open-data/open-data-policy`، ملفات PDF تحت `/RCMC/media/...` و`/getattachment/...`، و`/news/getnews` (POST).
  - **Disallowed (غير مستخدمة في أي بروفايل/سكربت):** `/search`، `/en-us/search`، `/en-us/developed-districts-program` — اختُبرت حيًا وأعادت HTTP 500 فارغ.
  - **النتيجة:** لا يوجد أي مسار مستخدم محظور في robots.txt ولا `Crawl-delay`. الرابط المكتشف `https://www.rcmc.gov.sa/en-us/media-center/guidelines` (نص «English») مسموح لأنه لا يطابق أي `Disallow`.
- **TLS:** متحقق دون `-k` (`ssl_verify_result=0`، `tls_insecure=false`)، `CN=www.rcmc.gov.sa`، المُصدر `Sectigo Public Server Authentication CA DV R36`، صالح 2026-02-26 إلى 2027-03-09. `common.fetch_page` يحتفظ بـ `insecure_fallback=True` (curl `-k` صامت) لكنه لم يُستخدم هنا.
- **`https://bawadir.io/robots.txt` (للمكوّن المشترك):** HTTP 200 `text/plain` 4,099 byte، `User-agent: * / Allow: /` مع Disallow لـ `/api/` ومسارات signin/verify/settings/digest/confirm/unsubscribe و`/en/browse?` و`/*?*partial=` و`/*?*count=`، بلا `Crawl-delay`. مسارات `/en/regulators` و`/en/regulators/rcmc?...` و`/en/instruments/rcmc-...` مسموحة وفق longest-match؛ الحظر هناك في الشروط لا في robots.

## Terms of Service

صفحات الشروط الرسمية مرتبطة من تذييل الصفحة الرئيسية (مع «جميع الحقوق محفوظة للهيئة الملكية لمدينة مكة المكرمة والمشاعر المقدسة 2026»):

- **`https://www.rcmc.gov.sa/pages/terms-of-use`** — HTTP 200 HTML **107,816 bytes**، «سياسة الاستخدام»، آخر تعديل **10/06/2026**. لا يوجد نص صريح يمنع scraping/crawling/bots/data mining أو يذكر «زحف/حصد/روبوت/وسيلة آلية». البنود ذات الصلة حرفيًا:
  - «تمنح الهيئة المستخدمين الإذن بزيارة الموقع (بما في ذلك استخدام المحتويات) فقط للاستخدامات غير التجارية.»
  - «يمكن للمستخدم الاستفادة من محتوى الموقع لاستخدامه الخاص فقط؛ وليس لنسخ المحتوى، أو تعديله، أو إعادة إنتاجه، أو توزيعه دون الحصول على الموافقة الخطية المسبقة من الهيئة، كما يوافق المستخدم على عدم الاستفادة تجارياً من محتوى الموقع.»
  - «جميع حقوق الطبع محفوظة للهيئة وتخضع الصفحات وشاشات عرض هذه الصفحات وكذلك المعلومات والمواد الواردة في هذه الصفحات والشاشات لأنظمة حقوق الملكية الفكرية، وتحتفظ الهيئة بحقوقها النظامية تجاه أي مخالفة لذلك.»
  - «لا يحق للمستخدم دون الحصول على موافقة مسبقة وإذن كتابي من الهيئة إنشاء إطارات حول الصفحات الإلكترونية على الموقع الإلكتروني…»
  - استثناء للصحفيين والمراسلين لإعداد تقارير صحفية عن فعاليات الهيئة «واستخدام المحتوى بشكل عادل … مصحوباً بإقرار كافٍ عن الغرض».
- **`https://www.rcmc.gov.sa/en-us/pages/terms-of-use`** — HTTP 200 HTML **90,104 bytes**، «Terms of Use»، Last modified **15/09/2026**:
  - «The Commission grants users permission to visit the website (including using its content) solely for non-commercial purposes.»
  - «The user may use website content solely for personal use; and not for copying, modifying, reproducing, or distributing content without prior written approval from the Commission. The user also agrees not to commercially exploit website content.»
  - «All copyrights are reserved by the Commission. Pages, display screens, and the information and materials contained within them are subject to intellectual property regulations, and the Commission reserves its legal rights against any violation thereof.»
- **`https://www.rcmc.gov.sa/pages/privacy-policy`** — HTTP 200 HTML **113,805 bytes**، «الخصوصية وحماية البيانات الشخصية»، آخر تعديل 12/09/2026؛ تخص البيانات الشخصية وحماية البيانات ولا تتضمن منع حصد آلي.
- **`https://www.rcmc.gov.sa/pages/ohsp`** — HTTP 200 HTML **91,120 bytes**، «سياسة السلامة والصحة المهنية»، آخر تعديل 12/09/2026؛ سياسة سلامة وصحة مهنية وليست شروط استخدام (مرشح الفحص المسبق).
- **`https://www.rcmc.gov.sa/open-data/open-data-policy`** — HTTP 200 HTML **96,555 bytes**، «سياسة البيانات المفتوحة»، آخر تعديل 10/06/2026؛ تخص البيانات المفتوحة (CSV/XLS) وتشترط عدم التحريف والإشارة إلى المصدر ورابط البوابة: «يجب الإشارة إلى مصدر المعلومات التي تم إعادة استخدامها عن طريق وضع رابط البوابة الإلكترونية للهيئة…». لا ترخص الأخبار/التعاميم/ملفات PDF. صفحة `/open-data/open-data-request-api` (HTTP 200) نموذج طلب API للبيانات المفتوحة وليست API للأخبار ولا شروط API منشورة.
- **المرشحات المسبقة من نوع «شاهد المزيد -> /news/...»:** هي صفحات أخبار وليست شروط استخدام، وأعادت HTTP 500 عند الجلب الحي (2026-12-26)؛ لا تغيّر نتيجة تدقيق الشروط.
- **`https://bawadir.io/en/terms`** (للمكوّن المشترك) — HTTP 200 HTML **23,919 bytes**، Effective 29 August 2026 — البند 8 «Acceptable use»:
  - «You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.»
  - البند 9: «The Service, its design, software, compilation, summaries, and classifications are owned by Bawadir or its licensors and protected by applicable laws. The underlying official documents remain the property of their respective sources.»

## Findings

1. **Robots متسامح ولا مخالفة robots:** كل مسارات rcmc المستخدمة فعليًا (بما فيها ملفات PDF المكتشفة وPOST `/news/getnews`) مسموحة تحت `User-agent: * / Allow: /` وفق RFC 9309 longest-match؛ لا `Crawl-delay`. المسارات الثلاثة المحظورة (`/search`، `/en-us/search`، `/en-us/developed-districts-program`) غير مستخدمة.
2. **TLS متحقق:** لا حاجة لـ `-k` مع rcmc (`ssl_verify_result=0`، `tls_insecure=false` في كل الطلبات الحية و`inspection_state`). رغم ذلك `common.fetch_page` يحتفظ بـ `insecure_fallback=True` كسقوط صامت إلى `curl -k` لأي خطأ TLS عام.
3. **UA غير وصفي/مزيف:** `common.UA` هو Chrome/122 على Windows مع `BROWSER_HEADERS` (Accept-Language، Upgrade-Insecure-Requests)، وترويسة البروفايل `User-Agent: Mozilla/5.0` تلغيه لمصادر البروفايل؛ الصفحات المكتشفة عبر `follow` تُجلب بدون ترويسات البروفايل فتستخدم `common.UA`. لا يوجد وكيل `t3meem` أو جهة اتصال.
4. **لا احترام برمجي لـ robots/Crawl-delay:** لا `common.py` ولا `inspect_websites.py`/`verify_site_profile.py`/`monitor.py` يقرأ `robots.txt` أو يطبق `Crawl-delay`؛ السماح الحالي متوافق ولكن صدفةً. `select_discovery_links` قد يتبع رابطًا محظورًا لو ظهر مستقبلًا (مثل `/en-us/search`).
5. **سياسة الاستخدام لا تمنع الحصد صراحةً لكنها تقيد النسخ والنشر:** لا بند scraping/crawling/bots/data mining، لكن الاستخدام مقصور على غير التجاري والاستخدام الخاص فقط، ويمنع النسخ/التعديل/إعادة الإنتاج/التوزيع دون موافقة خطية مسبقة، ويمنع الاستفادة التجارية، ويعلن جميع حقوق الطبع للهيئة. هذا خطر قانوني/حقوق نشر قابل للإدارة بالتوثيق والالتزام بعدم إعادة الاستضافة والنشر التجاري.
6. **لا إعادة استضافة حالية:** `_data/circulars.json`، `_data/manual_items.json`، `_data/overrides.json` بلا أي عنصر rcmc (0 ذكر لـ `rcmc.gov.sa`)، ولا مجلد `assets/` في المستودع. البروفايل يوثّق 10 روابط PDF وsitemap 260 عنوانًا كروابط/وصف فقط؛ أي أرشفة أو إعادة استضافة كاملة لـ PDF/HTML مستقبلًا تتطلب موافقة كتابية مسبقة وفق سياسة الاستخدام.
7. **سلوك الحاصد الرسمي مهذب:** ~6 صفحات HTML/XML لكل دورة rcmc (4 مصادر بروفايل + حتى صفحتين مكتشفتين)، كاش 900s، `retries=1`، timeout 20–35s، طلب متسلسل لكل جهة داخل `ThreadPoolExecutor(12)` على مستوى الجهات فقط؛ `verify_site_profile.py --live` يجلب 4 مصادر فقط؛ `EXCLUDE_EXT` يمنع تنزيل PDF تلقائيًا. لا WAF/CAPTCHA/login/paywall bypass ولا كوكيز/ترويسات سرية ولا API داخلية (POST `/news/getnews` غير مستدعى). `inspect_websites.py` أنتج مرشحين كاذبين («English» و«تعرّف أكثر») في حالة الفحص الحالية؛ ليس مخالفة لكنه يحتاج تنظيفًا.
8. **GLOBAL/SHARED — مخالفة شروط بوادر:** `bawadir_probe.py` يسحب `https://bawadir.io/en/regulators` و`/en/regulators/<rid>?...` آليًا عبر `common.fetch` و`ThreadPoolExecutor(8)` ومنها `regulator=rcmc`، بينما البند 8(b) يحظر صراحةً «scrape, crawl, or use any robot or automated means to access the Service». لقطة `_data/bawadir_window.json` (1,478 عنصرًا للنافذة 2026-09-21..2026-12-22) تضم 14 عنصرًا لـ rcmc وتُستخدم في `coverage_audit.py`/`sweep_log` (auth:rcmc candidates=1 excluded=1 gaps=0)، والبند 8(a) يحظر النسخ/إعادة النشر/التوزيع خارج الاستخدام الداخلي. هذه مخالفة مجمّع مشترك تُسجَّل تحت findings ولا تُستخدم لتحديد حكم rcmc لأن للجهة حاصدًا رسميًا مباشرًا عبر `_data/fetch_profiles/rcmc.json` (تُعالج في تدقيق `bawadir` المخصص noncompliant).
9. **عدم وجود مصادر أخرى:** `_data/feeds.json` بلا rcmc؛ `arbiter_items.json`/`watch_state.json` بلا rcmc؛ `watch_indexes.py` لا يغطي rcmc؛ `coverage_audit.py` لا يجلب rcmc مباشرة.
10. **اتساق الحالة المحفوظة:** `_data/authority_probe.json`: `ok=true`, HTTP 200, 98,801 bytes، `tls_insecure=false`، `feeds=[https://www.rcmc.gov.sa/pages/sitemap]`، `hints=[api-hint]` (إشارة سطحية) و`capability=page-no-circ`. `_data/inspection_state.json` (2026-12-22) لـ rcmc: `status=ok`، صفحات `/` و`/about-rcmc/organizational` و`/news`، `tls_insecure=false`.

## Verdict

**conditional** — robots.txt يسمح بكل المسارات المستخدمة لـ rcmc ولا يوجد `Crawl-delay` ولا مخالفة robots، وTLS متحقق دون `-k`، والجلب الرسمي خفيف ومُسنَد ولا يعيد استضافة أي PDF/HTML حاليًا (لا عناصر rcmc في الأرشيف ولا `assets/`). لا يوجد منع صريح للزحف الآلي في سياسة الاستخدام، لكن السياسة تقصر الاستخدام على غير التجاري والاستخدام الخاص وتمنع نسخ/تعديل/إعادة إنتاج/توزيع المحتوى دون موافقة خطية مسبقة مع جميع حقوق الطبع للهيئة؛ وتوجد مخاطر قابلة للإدارة/التوثيق: UA متصفح مزيف، غياب فحص robots/Crawl-delay برمجيًا، سقوط TLS `-k` صامت غير مستخدم هنا، والحذر من أي إعادة استضافة مستقبلية لملفات PDF/HTML. مخالفة شروط بوادر مسجّلة كـ **GLOBAL/SHARED** ولا تحدد حكم rcmc وفق نطاق التدقيق لأن للجهة حاصدًا رسميًا مباشرًا.

## Required changes / Mitigations

**تغييرات مطلوبة (مخاطر قابلة للمعالجة):**

1. استبدال `User-Agent: Mozilla/5.0` في `_data/fetch_profiles/rcmc.json` و`common.UA` الافتراضي (Chrome/122) و`BROWSER_HEADERS` بوكيل وصفي مثل `t3meem-archive/1.0 (+URL/contact)` وإزالة انتحال المتصفح.
2. إضافة قراءة `robots.txt` وتطبيق قواعدها وفق RFC 9309 (مطابقة UA + longest-match) واحترام `Crawl-delay` برمجيًا في `common.fetch_page` و`inspect_websites.py`/`verify_site_profile.py`/`probe_authorities.py`، وتخطي/تسجيل أي مسار `Disallowed` (`/search`، `/en-us/search`، `/en-us/developed-districts-program`) قبل الطلب.
3. جعل `insecure_fallback` صريحًا اختياريًا/مسجلًا لكل مضيف بدل السقوط الصامت إلى `curl -k`؛ لا حاجة لأي `-k` مع rcmc لأن TLS سليم.
4. قبل أي أرشفة أو إعادة استضافة علنية لملفات PDF أو لقطات HTML من rcmc: الاكتفاء بالبيانات الوصفية/مقتطف قصير مع رابط المصدر الرسمي وإسناد الهيئة، أو الحصول على موافقة خطية مسبقة من الهيئة الملكية لمدينة مكة المكرمة والمشاعر المقدسة (`Care@rcmc.gov.sa`) وفق سياسة الاستخدام؛ عدم الاستفادة التجارية وعدم التعديل أو الإيحاء برعاية رسمية.
5. عدم استخدام POST `/news/getnews` آليًا إلا بمعدل منخفض جدًا وموثق (يكفي `GET /news?page=N` للاكتشاف)، وعدم اعتباره API عامًا مرخصًا لغياب شروط API منشورة.
6. **GLOBAL/SHARED (ليس أساس حكم rcmc):** إيقاف `bawadir_probe.py` وعدم أي جلب آلي لـ `bawadir.io` حتى إذن كتابي من `hello@bawadir.io`، وإزالة الاعتماد على `_data/bawadir_window.json` في `coverage_audit.py`/`sweep_log` لصالح المصدر الرسمي rcmc.gov.sa والسجل اليدوي، وعدم نسخ/إعادة نشر محتوى بوادر (المادة 8(a)/(b)).
7. تحسين `select_discovery_links`/`circular_candidates` لتفادي المرشحين الكاذبين («English»، «تعرّف أكثر») والإبقاء على `follow=2` أو تقليله.

**تخفيفات قائمة:**

- الإبقاء على الوتيرة المنخفضة الحالية (~6 صفحات HTML/XML/دورة لـ rcmc، كاش 900s، `retries=1`، timeout 20–35s، طلب متسلسل لكل جهة، بلا تنزيل PDF تلقائي بسبب `EXCLUDE_EXT`) و`verify_site_profile.py --live` على 4 مصادر فقط.
- الحفاظ على روابط المصدر الرسمي وإسناد الهيئة في أي سجل مستقبلي، وعدم تعديل المحتوى أو الإيحاء برعاية رسمية أو استغلال تجاري.
- عدم إعادة استضافة PDF/HTML أو لقطات HTML كاملة علنًا دون موافقة كتابية مسبقة؛ الأرشيف حاليًا بلا عنصر rcmc وبلا `assets/` فلا مخالفة إعادة نشر قائمة.
- عدم تجاوز CAPTCHA/login/paywall/WAF أو استخدام كوكيز/ترويسات سرية أو APIs داخلية؛ الاكتفاء بـ GET العام لـ HTML/XML.
- مراجعة سياسة الاستخدام دوريًا (آخر تعديل عربي 10/06/2026، إنجليزي 15/09/2026) وrobots.txt (Last-Modified 2026-10-19) وإعادة التدقيق عند أي تغيير أو قبل أي أرشفة/نشر جديد.
- توثيق أن TLS لـ rcmc متحقق (`ssl_verify_result=0`، Sectigo DV R36 حتى 2027-03-09) وعدم استخدام `-k`.

## Evidence quotes

```text
# https://www.rcmc.gov.sa/robots.txt (HTTP 200, text/plain, 161 bytes uncompressed, gzip Content-Length 139)
User-agent: *
Allow: /
Disallow: /search
Disallow: /en-us/search
Disallow: /en-us/developed-districts-program

Sitemap: https://www.rcmc.gov.sa/sitemap.xml
```

```text
# https://www.rcmc.gov.sa/pages/terms-of-use (HTTP 200, HTML 107,816 bytes, last modified 10/06/2026)
تمنح الهيئة المستخدمين الإذن بزيارة الموقع (بما في ذلك استخدام المحتويات) فقط للاستخدامات غير التجارية.

يمكن للمستخدم الاستفادة من محتوى الموقع لاستخدامه الخاص فقط؛ وليس لنسخ المحتوى، أو تعديله، أو إعادة إنتاجه، أو توزيعه دون الحصول على الموافقة الخطية المسبقة من الهيئة، كما يوافق المستخدم على عدم الاستفادة تجارياً من محتوى الموقع.

جميع حقوق الطبع محفوظة للهيئة وتخضع الصفحات وشاشات عرض هذه الصفحات وكذلك المعلومات والمواد الواردة في هذه الصفحات والشاشات لأنظمة حقوق الملكية الفكرية، وتحتفظ الهيئة بحقوقها النظامية تجاه أي مخالفة لذلك.
```

```text
# https://www.rcmc.gov.sa/en-us/pages/terms-of-use (HTTP 200, HTML 90,104 bytes, Last modified 15/09/2026)
The Commission grants users permission to visit the website (including using its content) solely for non-commercial purposes.

The user may use website content solely for personal use; and not for copying, modifying, reproducing, or distributing content without prior written approval from the Commission. The user also agrees not to commercially exploit website content.

All copyrights are reserved by the Commission. Pages, display screens, and the information and materials contained within them are subject to intellectual property regulations, and the Commission reserves its legal rights against any violation thereof.
```

```text
# https://www.rcmc.gov.sa/ (HTTP 200, HTML 100,214 bytes, TLS verified: ssl_verify_result=0, tls_insecure=false)
سياسة الاستخدام / الخصوصية وحماية البيانات / سياسة السلامة والصحة المهنية
جميع الحقوق محفوظة للهيئة الملكية لمدينة مكة المكرمة والمشاعر المقدسة 2026
Subject CN=www.rcmc.gov.sa; Issuer Sectigo Public Server Authentication CA DV R36; valid 2026-02-26..2027-03-09
```

```text
# https://www.rcmc.gov.sa/news (HTTP 200, HTML 126,292 bytes)
?page=1..23 = 133 items (6/page; page 23 has 1 item; page 24 has 0)
# https://www.rcmc.gov.sa/media-center/guidelines (HTTP 200, HTML 103,637 bytes)
10 unique PDF links (/RCMC/media/RCMCGallery/{PDF,files,Guides}/ and /getattachment/<uuid>/*.pdf?lang=ar-SA)
sample HEAD اضاحي.pdf: HTTP 200 application/pdf Content-Length 7,239,611
# https://www.rcmc.gov.sa/sitemap.xml (HTTP 200, application/xml, 45,481 bytes)
260 <loc>: 133 /news/ + 35 /e-services/tnc/ + static pages incl. /pages/terms-of-use, /pages/privacy-policy, /pages/ohsp
# POST https://www.rcmc.gov.sa/news/getnews (HTTP 200, text/html, 2,089 bytes)
X-Total-Count: 133, X-Current-Page: 1, X-Page-Size: 6; GET -> HTTP 500 SIZE=0
# /search, /en-us/search, /en-us/developed-districts-program (robots-disallowed, unused) -> HTTP 500 SIZE=0
```

```text
# https://bawadir.io/en/terms (HTTP 200, HTML 23,919 bytes, Effective 29 August 2026) — GLOBAL/SHARED
8. Acceptable use — You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.

9. Intellectual property — The Service, its design, software, compilation, summaries, and classifications are owned by Bawadir or its licensors and protected by applicable laws. The underlying official documents remain the property of their respective sources.
```

```text
# https://bawadir.io/en/regulators/rcmc?from=2026-09-21&to=2026-12-22&sort=newest (HTTP 200, HTML 41,769 bytes)
Published on November 16, 2026 — _data/bawadir_window.json has 14 rcmc items (all source -> www.rcmc.gov.sa/news/...); coverage auth:rcmc candidates=1, excluded=1, gaps=0
```

## Proof command

```sh
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id rcmc
```

يجب أن يطبع `OK   rcmc` ويخرج بالرمز 0.
