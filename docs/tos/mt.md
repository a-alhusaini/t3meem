# ToS & robots audit — mt (وزارة السياحة)

- **id:** `mt`
- **authority:** وزارة السياحة
- **listing:** https://mt.gov.sa/ar/guidelines-and-regulations
- **audited:** 2026-12-26
- **verdict:** **noncompliant** (شروط الاستخدام تحظر صراحةً نسخ/حفظ المحتوى في موقع آخر أو نظام إلكتروني عام/خاص لاستخلاص البيانات دون موافقة خطية مسبقة، والأرشيف يعيد نشر 7 PDF و3 صور رسمية كاملة علنًا مع لقطات HTML، و`auto_ingest.py` ما زال ينزّل المرفقات ويحفظها محليًا؛ robots على mt.gov.sa يسمح بكل المسارات المستخدمة ولا Crawl-delay)

## Approach

راجعنا `_data/fetch_profiles/mt.json`، `docs/fetch/mt.md`، مدخل `mt` في `_data/authorities.json`، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، والسكربتات التي تلامس الموقع: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، `harvest_mt.py`، `auto_ingest.py`، `harvest_feeds.py`، `probe_authorities.py`، `sync_originals.py`، `update_arbiter_data.py`، `harvest_arbiter.py`، و`_data/feeds.json`، إضافةً إلى لقطات الأرشيف والمجمّعات. تحققنا حيًا عبر `curl`/Python من robots.txt، وكل واجهة/مضيف ومرفق، ومن صفحات شروط الاستخدام والخصوصية وسياسة البيانات المفتوحة، ومن `law.arbiter.sa` لأن وزارة السياحة تظهر في لقطة arbiter.

**جرد المضيفات والمسارات المستخدمة فعليًا:**
- **mt.gov.sa (listing HTML):** `https://mt.gov.sa/ar/guidelines-and-regulations` — HTTP 200 text/html مع ترويسات المتصفح الكاملة (عنوان «الأطر التنظيمية لقطاع السياحة | وزارة السياحة»)، وHTTP 403 صفحة «MT :: Attention» بدونها. يستخدمه `harvest_mt.py` و`auto_ingest.py` و`coverage_audit.py` و`monitor.py`/`inspect_websites.py` و`verify_site_profile.py` (fetch_urls[2]). كما يتابع `inspect_websites.py` روابط داخلية مكتشفة: `/ar/media-center/news` و`/ar/media-center/events` (كلتاهما HTTP 403 بدون ترويسات المتصفح). الروابط المكتشفة فقط: `/ar/rss.xml` (HTTP 200 application/rss+xml، أخبار فقط وغير مستخدمة) و`/sitemap.xml` (HTTP 200 text/html صفحة XML Sitemap وليست XML، غير مستخدم).
- **cms.tourism.sa (Strapi JSON API):** صفحتان في `_data/fetch_profiles/mt.json` `fetch_urls[0..1]`:
  - `https://cms.tourism.sa/api/tourism-regulations?locale=ar&populate=%2A&filters%5Bcategories%5D%5Bslug%5D%5B%24eq%5D=circulars&sort=date%3Adesc&pagination%5BpageSize%5D=100` — HTTP 200 `application/json`، 100 عنصر.
  - نفس العنوان مع `&pagination%5Bpage%5D=2` — HTTP 200، 29 عنصرًا؛ `meta.pagination={"page":1,"pageSize":100,"pageCount":2,"total":129}`.
  يجلبها `inspect_websites.py` و`verify_site_profile.py` تلقائيًا من البروفايل.
- **cdn.mt.gov.sa (المرفقات):** 8 روابط مستخدمة/مكتشفة تحت `/mtweb/prod/uploads/` (PDF/PNG/WEBP)، كلها HTTP 200 بأحجام `449,266–10,722,329` بايت. `auto_ingest.py` (يُشغَّل في مهمة `mt` بدورة `cycle_runner.py`) و`sync_originals.py` ينزّلان هذه الملفات إلى `assets/pdf|img`.
- **law.arbiter.sa (مكوّن مجمّع arbiter فقط):** `https://law.arbiter.sa/circulars` وصفحات `/circular/mt-circulars-3680/3682/3684/3686` (HTTP 200)؛ تظهر وزارة السياحة في `_data/arbiter_items.json` (4 عناصر) وفي `coverage.json`.
- **`_data/feeds.json`:** لا يحوي `mt`؛ `harvest_feeds.py` لا يجلب أي خلاصة لهذه الجهة. `bawadir_window.json` لا يحوي mt، و`rufof` AGENCIES لا تشمل وزارة السياحة.

## Robots.txt

**mt.gov.sa:** `https://mt.gov.sa/robots.txt` → **HTTP 200** `text/plain` 196 bytes:

```text
# OpenAI - ChatGPT Search
User-agent: OAI-SearchBot
Allow: /

# OpenAI - ChatGPT User Requests
User-agent: ChatGPT-User
Allow: /

# Anthropic - Claude
User-agent: ClaudeBot
Allow: /

# Anthropic - Claude Search
User-agent: Claude-SearchBot
Allow: /

# Perplexity AI - Search
User-agent: PerplexityBot
Allow: /

# Google - Search Engine
User-agent: Googlebot
Allow: /

User-agent: *
Disallow: /sessions/

Sitemap: https://mt.gov.sa/sitemap.xml
```

**تقييم RFC 9309 (longest-match):** `common.UA` (Chrome/122) وأي UA آخر يطابق `User-agent: *` (لا يطابق المجموعات المسماة). المسارات المستخدمة `/ar/guidelines-and-regulations` و`/ar/media-center/news` و`/ar/media-center/events` (وكذلك `/ar/rss.xml` و`/sitemap.xml` المكتشفان) لا تطابق `Disallow: /sessions/`؛ أطول قاعدة مطابقة هي السماح الافتراضي. **لا مسار مستخدم محظور، ولا `Crawl-delay`.**

**cms.tourism.sa:** `https://cms.tourism.sa/robots.txt` → **HTTP 403** `text/html; charset=UTF-8` 1,730 bytes، عنوان «Attention Required! | Cloudflare» و«Sorry, you have been blocked» مع `common.UA` ومع ترويسات المتصفح الكاملة. لا يحتوي أي سطر `User-agent/Allow/Disallow/Crawl-delay/Sitemap`. وفق RFC 9309 استجابة 4xx (عدا 429) تعني أن robots غير متاح/غير مطبق، لكن الملف محجوب فعليًا ولا يمكن التحقق من السياسة → سُجّل `unreachable`. مسارا API المستخدمان يعيدان HTTP 200 ولا `Crawl-delay`.

**cdn.mt.gov.sa:** `https://cdn.mt.gov.sa/robots.txt` → **HTTP 401** `application/xml` 302 bytes من Azure Blob: `<Code>NoAuthenticationInformation</Code>`. لا قواعد robots قابلة للتحليل → `unreachable`؛ المرفقات نفسها HTTP 200. لا `Crawl-delay`.

**law.arbiter.sa:** `https://law.arbiter.sa/robots.txt` → **HTTP 200** `text/plain` 125 bytes: `User-agent: *`, `Allow: /`, `Disallow: /admin`, `Disallow: /account`, `Disallow: /api/`, وsitemap.xml. مسارات `/circulars` و`/circular/<slug>` المستخدمة مسموحة، و`/api/` محظور ولا يُستخدم. لا `Crawl-delay`.

## Terms of Service

**شروط الاستخدام الرسمية:**
- `https://mt.gov.sa/ar/terms-of-use` — HTTP 200 `text/html`، آخر تعديل 24/12/2026.
- `https://mt.gov.sa/en/terms-of-use` — HTTP 200 `text/html`.
- `https://mt.gov.sa/ar/privacy-policy` و`/en/privacy-policy` — HTTP 200؛ بيانات شخصية وكوكيز، لا بند يمنع الزحف.
- `https://mt.gov.sa/ar/opendata/usage-policy` — HTTP 200 (مع ترويسات المتصفح وReferer)؛ `https://mt.gov.sa/ar/opendata/about` — HTTP 200؛ `https://mt.gov.sa/ar/data-protection-charter` و`/ar/cookies-policy` — HTTP 200. لا توجد شروط API منشورة على `cms.tourism.sa`.

**عبارات الشروط الحرفية ذات الصلة:**
- حقوق النشر والملكية الفكرية (عربي): «إن جميع المحتويات والتي تشمل -على سبيل المثال لا الحصر- البيانات، المعلومات والتصاميم والرسومات والصور والبرامج والملفات وغيرها من المحتويات تكون مملوكة للوزارة أو بإذن من مالكها لتضمينها في هذا الموقع. بموجب أنظمة الملكية الفكرية.»
- «لا يحق لمستخدم هذا الموقع القيام بنسخ أو طباعة أو تحميل أي من محتوياته إلا للاستعمال الشخصي أو للاستعمال داخل الشركة أو الجهة التي يعمل فيها المستخدم، ويجب أن تتضمن أي عملية نسخ تتم لهذا الغرض جميع العلامات والشعارات الخاصة بالوزارة.»
- **الحظر الحاسم:** «يحظر على مستخدم هذا الموقع نسخ أو حفظ أي جزء منه، أو أي من محتوياته في أي موقع آخر أو حفظها في أي نظام إلكتروني عام أو خاص لاستخلاص البيانات دون موافقة خطية مسبقة من الوزارة، ما لم يتم النص على غير ذلك.»
- بالإنجليزية: «It's prohibited to copy or save any part of this site or its contents in any other site; or deploying it in any public or private portal to extract data without the prior written consent of the Ministry, unless otherwise stipulated.»
- «يحظر على المستخدم سوء استخدام هذا الموقع وإلحاق الضرر بالشبكة المعلوماتية من خلال الدخول غير المشروع أو الوصول دون مسوغ نظامي صحيح.»
- التذييل: «© ٢٠٢٦ وزارة السياحة. جميع الحقوق محفوظة.»

**سياسة البيانات المفتوحة (`/ar/opendata/usage-policy`):** تجيز الاطلاع على البيانات المفتوحة وتنزيلها وإعادة استخدامها على مسؤولية المستخدم، وتشترط «الإشارة إلى مصدر المعلومات التي يعيد استخدامها» و«عدم تحريف أو تعديل البيانات المفتوحة أو مصدرها» و«عدم استعمال البيانات بطريقة توحي بأنه جهة رسمية». لكنها تخص مكتبة البيانات المفتوحة/البيانات المفتوحة، وليست ترخيصًا عامًا لتعاميم قسم الأطر التنظيمية ولا لواجهة Strapi.

**arbiter:** لا توجد صفحة `/terms` (HTTP 404). `/about` و`/privacy` و`/disclaimer` و`/sources` و`/developers` و`/faq` كلها HTTP 200. `/disclaimer`: «هذه المنصّة ليست مصدرًا رسميًا للأنظمة واللوائح. النصّ المعتمد هو ما ينشره المصدر الرسمي ... ورابط المصدر مرفق في كل صفحة.» لا يوجد بند صريح يمنع حصد فهرس `/circulars` العام.

## Findings

1. **حظر تعاقدي صريح + إعادة نشر فعلي:** الأرشيف يحتوي 14 ملفًا محليًا لـ mt في Git: **7 ملفات PDF و3 صور (PNG/WebP) و4 لقطات HTML** (لصفحات arbiter)، ويشير إليها `_data/circulars.json` (10 عناصر mt) و`_data/manual_items.json` (6 عناصر mt) ويعرضها `index.html` علنًا عبر `/assets/pdf/...` و`/assets/img/...`. الأحجام المحلية تطابق `Content-Length` الرسمي على `cdn.mt.gov.sa` بايتاً ببايت (10,722,329؛ 6,672,965؛ 1,845,092؛ 516,897؛ 1,789,036؛ 821,337؛ 449,266؛ 662,024) أي نسخ كامل وليس اقتباسًا. هذا يخالف مباشرة بند «يحظر ... نسخ أو حفظ أي جزء منه ... في أي موقع آخر أو حفظها في أي نظام إلكتروني عام أو خاص لاستخلاص البيانات دون موافقة خطية مسبقة» وبند قصر النسخ/التحميل على الاستعمال الشخصي/الداخلي.
2. **استمرار مسار إعادة النشر آليًا:** `auto_ingest.py --source mt` (يُشغَّل في `cycle_runner.py` job `mt`) ينزّل الملفات من `cdn.mt.gov.sa` بـ `curl -A UA` إلى `assets/pdf|img` ويضيفها إلى `manual_items`؛ و`sync_originals.py` في مهمة arbiter ينزّل أيضًا ملفات `cdn.mt.gov.sa` ويكتب لقطات HTML لصفحات arbiter.
3. **الإسناد موجود لكنه غير كافٍ:** كل عنصر mt يحمل `source` إلى `https://mt.gov.sa/ar/guidelines-and-regulations#circulars` و`note` باسم الملف الأصلي، و`index.html` يعرض «المصدر الرسمي» و«الأصل»؛ لكن الإسناد لا يزيل الحظر الصريح على النسخ/الحفظ/النشر دون إذن كتابي.
4. **تمويه UA/ترويسات وتجاوز WAF:** `common.UA` هو Chrome/122 مزيف غير وصفي؛ `harvest_mt.py` يضيف `Accept` و`Accept-Language` و`Upgrade-Insecure-Requests` و`sec-ch-ua` و`sec-fetch-mode/site/user/dest` لتفادي HTTP 403 «MT :: Attention». لا يوجد CAPTCHA/login/paywall bypass، ولا `curl -k` مستخدم فعليًا (TLS متحقق عاديًا؛ `common.fetch_page` يملك fallback عام `insecure_fallback` غير مفعّل هنا).
5. **لا التزام برمجي بـ robots/Crawl-delay:** `common.py` وكل السكربتات لا تقرأ `robots.txt` ولا تطبق RFC 9309 longest-match ولا `Crawl-delay` (grep robots لا يجد إلا `verify_tos_profile.py`). لحسن الحظ مسارات mt.gov.sa المستخدمة مسموحة، لكن `cms.tourism.sa` و`cdn.mt.gov.sa` لا يقدمان robots قابلًا للتحليل.
6. **واجهة CMS غير موثقة:** `cms.tourism.sa/api/tourism-regulations` واجهة Strapi عامة اكتُشفت من `ng-state` في HTML؛ robots عليها 403 Cloudflare ولا شروط API منشورة، وتُستخدم لاستخلاص 129 تعميمًا.
7. **معدل الطلبات متحفظ:** كاش 900s، retries=1، مهلة 30–40s، طلب واحد لصفحة القائمة في `harvest_mt.py`، و12 خيطًا إجمالًا عبر الجهات في `inspect_websites.py` مع تتبع صفحتين. المشكلة ليست الحمل بل إعادة النشر وتمويه UA/الترويسات.
8. **arbiter/المجمّعات:** mt تظهر في لقطة arbiter (4 عناصر) فورد مكوّن arbiter؛ robots يسمح بالمسارات المستخدمة و`/api/` غير مستخدم، ولا صفحة شروط (/terms 404). لا يوجد انتهاك ToS مجمّع يُسجّل GLOBAL/SHARED. bawadir وrufof لا تغطيان mt.

## Verdict

**noncompliant** — يستند الحكم إلى بند شروط استخدام وزارة السياحة الصريح الذي يحظر نسخ أو حفظ أي جزء من الموقع أو محتوياته «في أي موقع آخر أو حفظها في أي نظام إلكتروني عام أو خاص لاستخلاص البيانات دون موافقة خطية مسبقة من الوزارة»، مع قيام t3meem فعليًا بإعادة نشر 7 ملفات PDF و3 صور رسمية كاملة (مطابقة بايتاً ببايت) و4 لقطات HTML علنًا في الأرشيف، واستمرار `auto_ingest.py`/`sync_originals.py` في تنزيل الملفات وحفظها محليًا. كما أن UA متصفح Chrome/122 مزيف وترويسات `harvest_mt.py` تحاكي المتصفح لتجاوز WAF، ولا يوجد التزام برمجي بـ robots/Crawl-delay. robots على mt.gov.sa يسمح بكل المسارات المستخدمة (الحظر فقط على `/sessions/`) ولا Crawl-delay؛ لكن وجود بند تعاقدي صريح وإعادة نشر فعلية يجعل الحكم noncompliant.

## Required changes / Mitigations

**مطلوب (required_changes):**
1. إزالة الأصول المعاد استضافتها لوزارة السياحة من الأرشيف العام (7 PDF + 3 صور من `assets/pdf` و`assets/img`، ولقطات HTML الأربع `assets/html/mt-circulars-*.html`) وتحويل عناصر mt في `_data/circulars.json` و`_data/manual_items.json` و`_data/arbiter_items.json` إلى link-only: رابط المصدر الرسمي ورابط الملف على `cdn.mt.gov.sa` دون نسخة محلية، ثم إعادة البناء.
2. تعديل `auto_ingest.py` (مسار `--source mt`) بحيث لا ينزّل المرفقات ولا يضيف `pdf/img` محليًا؛ يكتفي بالبيانات الوصفية والرابط الرسمي أو يتوقف لـ mt حتى الحصول على موافقة كتابية مسبقة. وتعديل `sync_originals.py` لعدم تنزيل ملفات mt أو تخزين لقطات HTML لتعاميمها.
3. إزالة ترويسات تمثيل المتصفح (`sec-ch-ua`/`sec-fetch-*`/`Accept` المزيف) من `harvest_mt.py` والبروفايل، واستبدال `common.UA` بـ User-Agent وصفي يتضمن اسم t3meem ووسيلة تواصل، والتعامل مع 403 كعدم إذن بدل تجاوزه.
4. إضافة فحص برمجي لـ robots.txt وفق RFC 9309 و`Crawl-delay` قبل كل طلب في `common.fetch_page`/`inspect_websites.py`/`verify_site_profile.py`/`auto_ingest.py`، ومعالجة robots 401/403 على `cms.tourism.sa` و`cdn.mt.gov.sa` بحذر وعدم اعتبارها إذنًا تلقائيًا للاستخلاص؛ الامتناع عن واجهة Strapi غير الموثقة أو طلب شروط API/إذن كتابي.
5. طلب موافقة خطية مسبقة من وزارة السياحة لأي أرشفة أو إعادة نشر مستقبلية، والإبقاء على الإسناد ورابط المصدر الرسمي وإضافة إخلاء مسؤولية بأن الأرشيف ليس المصدر الرسمي.

**تخفيفات (mitigations):**
- إلى حين الإزالة، الاكتفاء بعرض العنوان والتاريخ ورابط المصدر الرسمي ورابط الملف على `cdn.mt.gov.sa` (link-only) دون تقديم أي PDF/صورة/لقطة HTML محلية.
- الإبقاء على معدل طلبات منخفض (كاش 900s، retries=1، طلب واحد للقائمة، عدم الجلب التلقائي للمرفقات الثقيلة).
- مراجعة شروط الاستخدام دوريًا (آخر تعديل 2026-12-24) وتوثيق أي موافقة كتابية قبل إعادة النشر.

## Evidence quotes

- **robots mt.gov.sa (HTTP 200):** `User-agent: *` / `Disallow: /sessions/` / `Sitemap: https://mt.gov.sa/sitemap.xml` — بلا `Crawl-delay`.
- **robots cms.tourism.sa:** HTTP 403 `text/html` 1,730 bytes — `Attention Required! | Cloudflare` بلا قواعد قابلة للتحليل.
- **robots cdn.mt.gov.sa:** HTTP 401 `application/xml` 302 bytes — `<Code>NoAuthenticationInformation</Code>`.
- **صفحة القائمة mt.gov.sa:** HTTP 200 `text/html` مع ترويسات المتصفح، وHTTP 403 `MT :: Attention` بدونها.
- **واجهة CMS:** HTTP 200 `application/json` — 100 + 29 = 129 تعميمًا، `meta.pagination.total=129`.
- **مرفق PDF رسمي:** HTTP 200 `application/pdf`, `Content-Length: 10722329` — مطابق لـ `assets/pdf/mt-2026-12-14-tourism-programs-data.pdf` (10,722,329 bytes).
- **مرفق PNG رسمي:** HTTP 200 `image/png`, `Content-Length: 6672965` — مطابق لـ `assets/img/mt-2026-11-16-old-logo-removal.png` (6,672,965 bytes).
- **شروط الاستخدام (AR):** «يحظر على مستخدم هذا الموقع نسخ أو حفظ أي جزء منه، أو أي من محتوياته في أي موقع آخر أو حفظها في أي نظام إلكتروني عام أو خاص لاستخلاص البيانات دون موافقة خطية مسبقة من الوزارة، ما لم يتم النص على غير ذلك.»
- **شروط الاستخدام (EN):** «It's prohibited to copy or save any part of this site or its contents in any other site; or deploying it in any public or private portal to extract data without the prior written consent of the Ministry, unless otherwise stipulated.»
- **شروط الاستخدام (AR):** «لا يحق لمستخدم هذا الموقع القيام بنسخ أو طباعة أو تحميل أي من محتوياته إلا للاستعمال الشخصي أو للاستعمال داخل الشركة أو الجهة التي يعمل فيها المستخدم...»
- **سياسة البيانات المفتوحة:** «يلتزم مستخدم البيانات بالإشارة إلى مصدر المعلومات التي يعيد استخدامها... يلتزم المستخدم بعدم تحريف أو تعديل البيانات المفتوحة أو مصدرها.»
- **arbiter robots:** `User-agent: *` / `Allow: /` / `Disallow: /api/` — لا `Crawl-delay`؛ `/terms` يعيد HTTP 404 و`/disclaimer` تنص «هذه المنصّة ليست مصدرًا رسميًا للأنظمة واللوائح... ورابط المصدر مرفق في كل صفحة.»

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id mt
```
