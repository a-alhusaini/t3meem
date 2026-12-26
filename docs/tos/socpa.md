# ToS & robots audit — socpa (الهيئة السعودية للمراجعين والمحاسبين)

- **id:** `socpa`
- **authority:** الهيئة السعودية للمراجعين والمحاسبين (SOCPA)
- **listing:** https://socpa.org.sa/Socpa/LQ/2028.aspx (يحوّل 301 إلى صفحة «تعاميم لمكاتب المحاسبة»)
- **audited:** 2026-12-26
- **verdict:** **conditional** (robots.txt مفقود 404 = السماح بكل المسارات؛ الشروط لا تمنع الحصد الآلي صراحةً لكنها تقصر الاستخدام على المأذون وتعلن ملكية المحتويات، والأرشيف العام يعيد نشر 3 PDFs كاملة)

## Approach

راجعنا `_data/fetch_profiles/socpa.json` و`docs/fetch/socpa.md` ومدخل `socpa` في `_data/authorities.json` و`_data/bawadir_window.json` و`_data/inspection_state.json` و`_data/sweep_log.json` و`_data/coverage.json` و`_data/circulars.json` و`_data/manual_items.json` و`_data/arbiter_items.json` و`_data/watch_state.json`، و`_data/tos_profiles/_template.json` و`docs/tos/README.md`. كما فُحصت السكربتات التي تلمس الموقع: `common.py` و`inspect_websites.py` و`verify_site_profile.py` و`monitor.py` (يستدعي `inspect_websites.py`) و`coverage_audit.py` و`sources.py` (`SOCPA_URL`/`parse_socpa`) و`harvest_feeds.py`/`_data/feeds.json` (لا سجل لـ SOCPA)، إضافة إلى `probe_authorities.py` و`auto_ingest.py` و`sync_originals.py`/`harvest_arbiter.py` و`bawadir_probe.py` للتحقق من المكوّنات المشتركة. لم يُعدَّل أي سكربت أو بروفايل.

**جرد الـendpoints الحية المستخدمة فعليًا:**

| المكوّن | المضيف/المسار | ملاحظة |
|---|---|---|
| `_data/fetch_profiles/socpa.json` | `https://socpa.org.sa/Socpa/Licenses-and-Quality/Licensed-Accountants/Circulars-to-accounting-firms.aspx` | القائمة الرسمية (HTTP 200، 92,470 بايت، 10 صفوف حية) |
| `_data/fetch_profiles/socpa.json` | نفس المسار `?page=1` و`?page=2` | الترقيم يعمل: `?page=1` 200/92,508، `?page=2` 200/92,873 (1447/11/17..) |
| `_data/authorities.json` + `sources.py` (`SOCPA_URL`) + `coverage_audit.py` | `https://socpa.org.sa/Socpa/LQ/2028.aspx` | يحوّل HTTP 301 إلى القائمة أعلاه؛ يُستدعى في `coverage_audit._socpa_source` عبر `fetch(src.SOCPA_URL)` |
| `sources.parse_socpa` / `_data/fetch_profiles/socpa.json → discovered.circular_urls` | `https://socpa.org.sa/CMSPages/GetFile.aspx?guid=...` (10 روابط حية) | `431786d9-…`، `3488cd39-…`، `06e60937-…`، `e7b4dd4f-…`، `a1f436c7-…`، `57af0945-…`، `b1d4d4b4-…`، `08f9891d-…`، `f87c89fb-…`، `f3a30941-…`؛ كلها تعيد 200 `application/pdf` بعد تحويل إلى `/SOCPA/files/<hex>/<guid>.pdf` |
| `inspect_websites.py` (اكتشاف حتى رابطين داخليين) | `https://socpa.org.sa/Socpa/About-Socpa/Regulations.aspx` و`https://socpa.org.sa/Socpa/Media-Center.aspx` (والقديم `/Socpa/LQ/2028.aspx`) | `_data/inspection_state.json` يسجل آخر فحص ناجح 2026-12-22 بثلاث صفحات: القائمة + Regulations + Media-Center؛ الاكتشاف الحالي يختار `/Socpa/LQ/2028.aspx` (تحويل) و`Regulations.aspx` |
| `verify_site_profile.py --id socpa --live` | مصادر البروفايل أعلاه | يجلب القائمة و`?page=2` مع كاش مؤقت تحقق |
| `probe_authorities.py` | `listing` القديم | يفحص الصفحة ويكتب `_data/authority_probe.json`؛ لا يتابع ملفات PDF |
| `harvest_feeds.py` + `_data/feeds.json` | — | لا توجد خلاصة RSS/Atom لـ SOCPA في `_data/feeds.json` ولا في الصفحة؛ `SiteMap.aspx` صفحة HTML و`sitemap.xml` يعيد 404 |
| `assets/` + GitHub Pages (إعادة نشر) | `https://a-alhusaini.github.io/t3meem/assets/pdf/socpa-*.pdf` و`/assets/html/socpa-circulars-024-06e60937.html` | 3 ملفات PDF كاملة + لقطة HTML لصفحة arbiter؛ الملفات الثلاثة مطابقة SHA-256 للأصل الرسمي |
| `bawadir_probe.py` (مشترك) | `https://bawadir.io/en/regulators` و`/en/regulators/socpa?from=2026-09-21&to=2026-12-22&sort=newest` | 16 عنصرًا `regulator=socpa` في `_data/bawadir_window.json`؛ GLOBAL/SHARED |
| `harvest_arbiter.py` + `sync_originals.py` (مشترك) | `https://law.arbiter.sa/circulars` و`/circular/socpa-circulars-024-06e60937` | عنصر SOCPA واحد في `_data/arbiter_items.json`؛ GLOBAL/SHARED |
| `watch_indexes.py` (مشترك) | — | `_data/watch_state.json` لا يذكر `socpa` (0) |

لا توجد SharePoint `_api` ولا `_next/data` ولا Strapi ولا search proxy ولا RSS/Atom ولا JSON API مستخدمة. رابط `https://open.data.gov.sa/ar/home` يظهر في الفوتر فقط ولا يجلب أي سكربت منه شيئًا. لا توجد ترويسات خاصة في البروفايل (`headers: []`)، والخادم أعاد HTTP 200 مع `common.UA` و`t3meem-archive/1.0` و`curl/8.0`.

## Robots.txt

`https://socpa.org.sa/robots.txt` → **HTTP/1.1 404 Not Found**، `Content-Type: text/html; charset=utf-8`، 73,105 بايت، وعنوان الصفحة «الصفحة غير موجودة - الهيئة السعودية للمراجعين والمحاسبين». ليس ملف robots.txt.

- `https://www.socpa.org.sa/robots.txt` → **301** إلى `https://socpa.org.sa/robots.txt` ثم 404.
- `http://socpa.org.sa/robots.txt` → **302** إلى HTTPS ثم 404.
- لا توجد أي قاعدة `Disallow` أو `Crawl-delay`؛ ووفق RFC 9309 §2.3.1.3 فإن استجابة 4xx تعني عدم وجود قيود (السماح بكل المسارات). كل المسارات المستخدمة (القائمة و`?page=2` و`/Socpa/LQ/2028.aspx` و`/CMSPages/GetFile.aspx` والروابط الداخلية المكتشفة) **مسموحة** لكلٍّ من `common.UA` والأوصاف الأخرى، ولا يوجد `Crawl-delay` (`crawl_delay_seconds: null`).
- TLS: `ssl_verify_result=0` (شهادة صحيحة) و`_data/inspection_state.json` يسجل `"tls_insecure": false`؛ لا حاجة إلى `-k`. الترويسات تتضمن `X-Rate-Limit: 1000` و`X-Rate-Limit-Remaining: 500` ولا تتضمن `X-Robots-Tag`.
- `https://socpa.org.sa/sitemap.xml` → 404 HTML؛ `https://socpa.org.sa/Socpa/SiteMap.aspx` → 200 HTML (خريطة موقع بشرية وليست XML) وغير مستخدمة للجلب.
- المكوّنات المشتركة: `https://bawadir.io/robots.txt` 200 ويسمح بمسارات `/en/regulators`؛ `https://law.arbiter.sa/robots.txt` 200 ويسمح بمسارات `/circulars` و`/circular/...`؛ لا `Crawl-delay` في الاثنين.

## Terms of Service

**شروط الاستخدام —** `https://socpa.org.sa/Socpa/Pages/Terms-and-Conditions.aspx` (HTTP 200، 86,918 بايت، «آخر تعديل على الصفحة 17 يناير 2026»)، والنسخة الإنجليزية `?lang=en-us` (HTTP 200، 103,456 بايت، «Last Update On: 01 Jul 2021»):

> «01- شروط عامة: لا يمكن استخدام خدمات الموقع ومحتوياته في غير ما تم منح الأذن فيه الا بموافقة الهيئة.»

> «07- حقوق النشر: جميع المحتويات في الموقع الإلكتروني هي ملكية للهيئة ومحمية بموجب الأنظمة المتبعة في المملكة العربية السعودية.»

English:

> "General: The site services and contents shall be used for authorized purposes only, unless otherwise specifically agreed by SOCPA."

> "Copyrights: All contents of the website shall be a property of SOCPA and are protected by laws applicable in the KSA."

الفوتر في كل الصفحات يقول: «جميع الحقوق محفوظة للهيئة السعودية للمراجعين والمحاسبين © 2026».

- **لا يوجد بند صريح** يمنع الحصد الآلي أو الزحف أو الروبوتات أو استخراج البيانات، ولا بند صريح بعنوان «يمنع النسخ/إعادة النشر». لكن بند (01) يقصر الاستخدام على «ما تم منح الأذن فيه» وبند (07) يقرر ملكية المحتويات وحمايتها نظاميًا. هذا قيد عام/غامض وليس منعًا صريحًا للحصد أو إعادة النشر.
- **سياسة الخصوصية —** `https://socpa.org.sa/Socpa/Pages/Privacy-Policy.aspx` (HTTP 200، 99,471 بايت، «السرية والخصوصية»): تخص البيانات الشخصية والكوكيز والتحليلات ولا تتضمن أي بند حول الوصول الآلي/الزحف. رابطا «تعليمات الاستخدام» و«سياسة إخلاء المسؤولية» في الفوتر يشيران إلى نفس صفحة الخصوصية (لا توجد صفحة إخلاء منفصلة).
- **إدارة البيانات —** `https://socpa.org.sa/Socpa/Pages/Open-Data.aspx` (HTTP 200، 75,394 بايت): تعرض روابط «البيانات المفتوحة» وطلبات الوصول/المشاركة؛ لا تمنح ترخيص بيانات مفتوحة لملفات التعاميم ولا تحوي شروط إعادة استخدام. رابط «البوابة الوطنية البيانات المفتوحة» يذهب إلى `https://open.data.gov.sa/ar/home` وهو غير مستخدم في الحصد.
- **صفحات السياسات الأخرى:** `https://socpa.org.sa/Socpa/About-Socpa/3021.aspx` (سياسة الجودة، 200)، `https://socpa.org.sa/Socpa/About-Socpa/3071.aspx` (سياسة خدمة العملاء، 200)، `https://socpa.org.sa/Socpa/Technical-Resources/3040.aspx` (برنامج المحتوى المحلي، 200)، `https://socpa.org.sa/Socpa/LQ/2133.aspx` (يحوّل إلى بيان المرخص لهم، 200)، `https://socpa.org.sa/Socpa/Contact-Us/3145.aspx` (يحوّل إلى Open-Data، 200)، وصفحة شروط التدريب `https://socpa.org.sa/Socpa/Technical-Resources/Training-Course/3248.aspx` (200) — لا تحوي أي منها منعًا للحصد الآلي.
- **ترخيص إعادة النشر:** لا يوجد ترخيص مفتوح لملفات PDF؛ «جميع الحقوق محفوظة» + بند (07) يعنيان أن إعادة النشر الكاملة تحتاج إذنًا/إسنادًا، والأولى الاكتفاء بالروابط الرسمية.
- **المكوّنات المشتركة:** `https://bawadir.io/en/terms` (200، 23,919 بايت، Effective 29 August 2026) البند 8 يمنع صراحةً scraping/crawl/automated means (8b) وcopy/republish/redistribute (8a) واستخدام المحتوى لتدريب نماذج (8c). `https://law.arbiter.sa/terms` يعيد 404، و`/about` و`/privacy` (200) لا يمنعان الحصد الآلي.

## Findings

1. **Robots متسامح:** `robots.txt` يعيد 404 HTML (لا ملف)؛ وفق RFC 9309 4xx = السماح بكل المسارات، لا `Disallow` ولا `Crawl-delay`، وكل الروابط المستخدمة مسموحة. ليس هناك خرق robots.
2. **لا منع صريح للحصد في الشروط:** لا توجد عبارة scrape/crawl/robot/automated أو منع صريح للنسخ وإعادة النشر. توجد عبارة عامة «الاستخدام للمصلحة المصرح بها فقط» (01) وعبارة ملكية وحقوق (07) + «جميع الحقوق محفوظة © 2026». لذلك لا يمكن تصنيفها noncompliant بموجب معيار «منع صريح»، لكنها تقييد/غموض يستوجب conditional.
3. **إعادة استضافة كاملة (الخطر الأبرز):** `_data/circulars.json` يحيل إلى `/assets/pdf/socpa-ifrs-sme-third-edition.pdf` (384,475 بايت)، `/assets/pdf/socpa-residency-fees-accounting.pdf` (240,255)، `/assets/pdf/socpa-circulars-024-06e60937.pdf` (161,016)، وهي منشورة علنًا على `https://a-alhusaini.github.io/t3meem/assets/...` ومطابقة **بايتًا ببايت** للأصل الرسمي (SHA-256: `6c4facc9…`، `819a1634…`، `b9cbe98f…`). يوجد حقل `source` وإسناد للجهة، لكن بند (07) و«جميع الحقوق محفوظة» وقصر الاستخدام على المأذون يجعلان النشر العام الكامل خطر حقوق نشر يحتاج إذنًا أو إزالة.
4. **لقطة HTML:** `assets/html/socpa-circulars-024-06e60937.html` (13,165 بايت) هي لقطة صفحة `law.arbiter.sa/circular/socpa-circulars-024-06e60937` وليست صفحة SOCPA، وتعرض فيها «خدمة مقدمة من شركة آربيتر»؛ تعيد نشر صفحة المجمّع كاملة مع بيانات SOCPA.
5. **الإسناد ناقص جزئيًا:** العنصران `socpa-ifrs-sme-third-edition` و`socpa-residency-fees-accounting` يحملان `source: https://socpa.org.sa/Socpa/LQ/2028.aspx` (رابط قديم يحوّل 301) بدل رابط `GetFile.aspx?guid=...` الرسمي المباشر للـPDF. العنصر الثالث يشير إلى صفحة القائمة الحديثة `...Circulars-to-accounting-firms.aspx?page=1`.
6. **User-Agent مزيف:** `common.UA` = Chrome/122 على Windows، والبروفايل بلا ترويسات؛ لا شيء يمنع وكيلًا وصفيًا فقد أعاد `t3meem-archive/1.0` الاستجابة 200. يجب استخدام UA وصفي يذكر t3meem.
7. **لا فرض برمجي لـ robots/Crawl-delay:** `common.fetch_page` و`inspect_websites.py` و`coverage_audit.py` لا تقرأ `robots.txt`؛ السماح الحالي صحيح لأن الملف 404. `common.fetch_page` لديه `insecure_fallback=True` يعيد المحاولة بـ `curl -k` عند أخطاء الشهادة (لم يُفعّل هنا؛ TLS متحقق).
8. **خلل تحليل التعليقات:** `sources.parse_socpa` لا يزيل تعليقات HTML، فيعيد 32 صفًا (10 حية + 22 قديمة داخل تعليق HTML حتى 1436/08/24) بدل 10 صفوف حية. `coverage_audit._socpa_source` يفلتر النافذة (21 سبتمبر–22 ديسمبر 2026) فلا تظهر القديمة في النتيجة (3 مرشحين داخل النافذة: 2026-10-20، 12-01، 12-21؛ الثلاثة مؤرشفة)، لكن يجب إزالة التعليقات.
9. **سلوك الجلب مهذب ولا توجد endpoints داخلية:** `coverage_audit.py` يجلب صفحة القائمة القديمة مرة واحدة لكل تشغيل، و`inspect_websites.py` يجلب البروفايل (القائمة + page=2) ويتبع حتى رابطين داخليين (Regulations وMedia-Center في الحالة المحفوظة)، مع كاش افتراضي 900 ثانية و`retries=1` و`timeout=20–35` وخيوط 12 على مستوى جميع الجهات (متسلسل لكل جهة). لا SharePoint `_api` ولا `_next/data` ولا Strapi ولا search proxy ولا CAPTCHA/تسجيل/جدار دفع ولا `curl -k` مستخدم فعليًا. لا RSS/Atom ولا sitemap.xml (404) ولا API JSON.
10. **GLOBAL/SHARED — بوادر:** يظهر `socpa` كـ 16 عنصرًا `regulator=socpa` في `_data/bawadir_window.json` (النافذة 2026-09-21..2026-12-22) وفي `docs/COVERAGE.md`. `bawadir_probe.py` يجلب `bawadir.io` آليًا، وشروط بوادر البند 8(b) تحظر «scrape, crawl, or use any robot or automated means»، والبند 8(a) يحظر copy/republish/redistribute لغير الاستخدام الداخلي. هذه مخالفة مشتركة عالية الخطورة تُسجَّل هنا ولا تُستخدم وحدها لتحديد حكم SOCPA لأن له مكشطة رسمية مباشرة.
11. **GLOBAL/SHARED — arbiter:** يظهر `socpa` بعنصر واحد في `_data/arbiter_items.json` (`socpa-circulars-024-06e60937`). `law.arbiter.sa/robots.txt` يسمح بالمسارات (Disallow لـ /admin و/account و/api/ فقط) بلا Crawl-delay، و`/terms` يعيد 404، ولا يمنع `/about` أو `/privacy` الحصد. لا يحدد الحكم.

## Verdict

**conditional** — لا يوجد خرق robots (404 = سماح) ولا منع صريح للحصد أو إعادة النشر في شروط SOCPA. لكن الشروط تقيد الاستخدام بما تأذن به الهيئة وتعلن ملكية المحتويات وحقوقها، والأرشيف العام يعيد نشر 3 PDFs كاملة للعموم مع وجود إسناد ورابط مصدر (لذا الخطر حقوق/شروط لا خرق صريح). إلى جانب UA المزيف، غياب فرض robots/Crawl-delay برمجيًا، سقوط TLS الاختياري `-k`، وخلل قراءة صفوف التعليقات. لذلك الحكم **conditional** مع تغييرات مطلوبة/توصيات أدناه.

## Required changes / Mitigations

**تغييرات مطلوبة (أولوية عالية):**
- إزالة أو إيقاف إعادة الاستضافة العلنية الكاملة لملفات PDF الثلاثة (`assets/pdf/socpa-*.pdf`) من الأرشيف المنشور على GitHub Pages، أو الحصول على إذن كتابي مسبق من الهيئة السعودية للمراجعين والمحاسبين؛ البديل الموصى به هو الاكتفاء ببيانات وصفية وروابط المصدر الرسمية `/CMSPages/GetFile.aspx?guid=...` مع الإسناد.
- تحديث `source` للعنصرين `socpa-ifrs-sme-third-edition` و`socpa-residency-fees-accounting` إلى رابط المصدر الرسمي الحديث/المباشر بدل `/Socpa/LQ/2028.aspx` القديم.
- استخدام User-Agent وصفي مثل `t3meem-archive/1.0 (+contact)` بدل Chrome/122 المزيف، وتعطيل `insecure_fallback` (curl -k) لـ SOCPA أو قصره على سماح صريح (TLS متحقق أصلًا).
- إضافة قراءة `robots.txt` واحترام RFC 9309 و`Crawl-delay` برمجيًا في `common.py`/`inspect_websites.py`/`coverage_audit.py`، مع تسجيل حالة 404 الحالية كسماح.
- **GLOBAL/SHARED:** إيقاف `bawadir_probe.py` (وما يترتب عليه من عرض لقطة بوادر في `docs/COVERAGE.md`) عن الوصول الآلي إلى `bawadir.io` التزامًا بالبند 8(b) وحذف/عدم نشر المحتوى المشتق以避免 8(a)، أو الحصول على إذن كتابي من `hello@bawadir.io`؛ هذه مسألة مشتركة لا تحدد حكم `socpa`.

**تحسينات ومخاطر متبقية:**
- إزالة تعليقات HTML قبل `parse_socpa` والاعتماد على الجدول الحي فقط، مع اختبار يضمن استخراج 10 صفوف بدل 32.
- الإبقاء على معدل الطلبات المنخفض (صفحة قائمة واحدة + page=2 كحد أقصى، بلا توازٍ داخل الموقع) وعلى الكاش و`retries=1`.
- الحفاظ على رابط المصدر الرسمي وإسناد الجهة في كل سند، وإضافة رابط الملف الرسمي المباشر إلى البيانات الوصفية.
- عند ظهور `robots.txt` أو تغير الشروط، تحديث هذا الملف فورًا وتقليل الجلب؛ وعدم استخدام أي endpoint داخلي أو تجاوز حماية.
- مراجعة دورية لشروط الاستخدام (آخر تحديث عربي 17 يناير 2026) وتوثيق أي إذن كتابي قبل أي إعادة نشر كاملة مستقبلية.

## Evidence quotes

- **robots.txt (404 HTML):** `https://socpa.org.sa/robots.txt` → `HTTP/1.1 404 Not Found`، `Content-Type: text/html; charset=utf-8`، 73,105 بايت، `<title>الصفحة غير موجودة - الهيئة السعودية للمراجعين والمحاسبين</title>`. و`www.socpa.org.sa/robots.txt` → 301 إلى النطاق الأعلى ثم 404؛ `http://` → 302 إلى HTTPS. لا `Disallow` ولا `Crawl-delay`.
- **القائمة الحية:** `https://socpa.org.sa/Socpa/Licenses-and-Quality/Licensed-Accountants/Circulars-to-accounting-firms.aspx` → `HTTP/1.1 200 OK`، `text/html; charset=utf-8`، 92,470 بايت، `<title>تعاميم لمكاتب المحاسبة - الهيئة السعودية للمراجعين والمحاسبين</title>`؛ 10 صفوف حية (1448/07/11 إلى 1447/12/22). `?page=2` → 200 و92,873 بايت (1447/11/17..). `/Socpa/LQ/2028.aspx` → 301 إلى القائمة.
- **شروط الاستخدام (عربي):**
  > «01- شروط عامة: لا يمكن استخدام خدمات الموقع ومحتوياته في غير ما تم منح الأذن فيه الا بموافقة الهيئة.»
  > «07- حقوق النشر: جميع المحتويات في الموقع الإلكتروني هي ملكية للهيئة ومحمية بموجب الأنظمة المتبعة في المملكة العربية السعودية.»
  > الفوتر: «جميع الحقوق محفوظة للهيئة السعودية للمراجعين والمحاسبين © 2026»
  (HTTP 200، 86,918 بايت، آخر تعديل 17 يناير 2026)
- **Terms (English):**
  > "General: The site services and contents shall be used for authorized purposes only, unless otherwise specifically agreed by SOCPA."
  > "Copyrights: All contents of the website shall be a property of SOCPA and are protected by laws applicable in the KSA."
  (HTTP 200، 103,456 بايت، Last Update On: 01 Jul 2021)
- **الخصوصية:** `https://socpa.org.sa/Socpa/Pages/Privacy-Policy.aspx` → HTTP 200، 99,471 بايت، «السرية والخصوصية»؛ لا بند حصد آلي/زحف. ورابطا «تعليمات الاستخدام» و«سياسة إخلاء المسؤولية» يشيران إليها.
- **إدارة البيانات:** `https://socpa.org.sa/Socpa/Pages/Open-Data.aspx` → HTTP 200، 75,394 بايت؛ لا ترخيص إعادة استخدام لملفات التعاميم.
- **ملف PDF رسمي:** `https://socpa.org.sa/CMSPages/GetFile.aspx?guid=431786d9-8024-4913-bb71-9a9a6785ef11` → HTTP 200، `application/pdf`، 384,475 بايت، `%PDF-1.7`، SHA-256 `6c4facc98144c498cbd5b35ebfb31f9f88483c1de958c8c7099c634684afc40e`؛ والملفان `3488cd39…` (240,255 بايت، `819a1634…`) و`06e60937…` (161,016 بايت، `b9cbe98f…`).
- **إعادة الاستضافة العامة:** `https://a-alhusaini.github.io/t3meem/assets/pdf/socpa-ifrs-sme-third-edition.pdf` → `HTTP/2 200`، `application/pdf`، `content-length: 384475`، SHA-256 مطابق تمامًا؛ وكذلك `socpa-residency-fees-accounting.pdf` و`socpa-circulars-024-06e60937.pdf`. واللقطة `.../assets/html/socpa-circulars-024-06e60937.html` → 200 `text/html` 13,165 بايت، وهي لقطة `law.arbiter.sa/circular/socpa-circulars-024-06e60937` («خدمة مقدمة من شركة آربيتر»).
- **تعليقات HTML / parse_socpa:** الصفحة الحية تحوي 26 تعليق HTML؛ `sources.parse_socpa(page)` أعاد 32 صفًا (10 حية + 22 قديمة حتى 1436/08/24) بينما إزالة التعليقات تعيد 10 صفوف فقط.
- **بوادر (GLOBAL/SHARED):** `https://bawadir.io/en/terms` → HTTP 200، 23,919 بايت، Effective 29 August 2026:
  > "You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation."
  و`_data/bawadir_window.json` يضم 16 عنصرًا `regulator=socpa` (النافذة 2026-09-21..2026-12-22).
- **آربيتر (GLOBAL/SHARED):** `https://law.arbiter.sa/robots.txt` → 200، `User-agent: * / Allow: / / Disallow: /admin / Disallow: /account / Disallow: /api/`؛ `/terms` → 404، و`/about` و`/privacy` → 200 بلا منع حصد. `_data/arbiter_items.json` يضم عنصر SOCPA واحدًا `socpa-circulars-024-06e60937`.
- **sitemap:** `https://socpa.org.sa/sitemap.xml` → 404 (73,099 بايت HTML)؛ `https://socpa.org.sa/Socpa/SiteMap.aspx` → 200 HTML 106,449 بايت وليس XML.

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id socpa
```

## المراجع المحلية

- `_data/tos_profiles/socpa.json`
- `_data/fetch_profiles/socpa.json` و`docs/fetch/socpa.md`
- `_data/authorities.json` (`id=socpa`)
- `_data/inspection_state.json` (سجل SOCPA بتاريخ 2026-12-22)
- `_data/bawadir_window.json` (16 عنصرًا `regulator=socpa`) و`_data/arbiter_items.json` (عنصر واحد)
- `_data/circulars.json` / `_data/manual_items.json` (3 عناصر SOCPA)
