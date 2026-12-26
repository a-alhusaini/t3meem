# gastat — الهيئة العامة للإحصاء (stats.gov.sa)

- **id:** `gastat`
- **authority:** الهيئة العامة للإحصاء
- **listing:** https://www.stats.gov.sa/
- **audited:** 2026-12-26
- **verdict:** **conditional**

## Approach

راجعنا `_data/fetch_profiles/gastat.json`، `docs/fetch/gastat.md`، مدخل `gastat` في `_data/authorities.json`، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، و`_data/feeds.json`، وحالات `_data/inspection_state.json` / `_data/authority_probe.json` / `_data/coverage.json` / `_data/sweep_log.json`، وفحص المجمّعات `_data/bawadir_window.json` / `_data/arbiter_items.json` / `_data/watch_state.json`. وفُحصت السكربتات: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، إضافة إلى `probe_authorities.py`، `harvest_feeds.py`، `bawadir_probe.py`، و`verify_tos_profile.py`. جرى التحقق الحي عبر `curl` وPython دون `-k` (TLS تحقق بنجاح: `ssl_verify_result=0`). لم يُعدَّل أي سكربت أو بروفايل.

**جرد المصادر والـendpoints الحية (كلها على `www.stats.gov.sa` ما عدا host الـAPI التوثيقي ومجمّع بوادر):**

- **`_data/fetch_profiles/gastat.json — fetch_urls` (ستة مصادر، استراتيجية `html-with-headers`، ترويسة `User-Agent: curl/8.0` لكل مصدر):**
  - `https://www.stats.gov.sa/ar/laws-and-regulations` (قسم، HTML؛ صفحة الأنظمة واللوائح العربية).
  - `https://www.stats.gov.sa/en/laws-and-regulations` (قسم، HTML؛ النسخة الإنجليزية).
  - `https://www.stats.gov.sa/ar/news?delta=60&start=1` (قسم، HTML؛ أحدث 60 خبرًا/إعلانًا).
  - `https://www.stats.gov.sa/ar/news?delta=60&start=2` (قسم، HTML؛ 40 عنصرًا تالية).
  - `https://www.stats.gov.sa/ar/portable-platform` (قسم، HTML؛ منصة المنقولات).
  - `https://www.stats.gov.sa/sitemap.xml` (sitemap؛ فهرس 178 خريطة فرعية و2726 رابطًا حسب التوثيق السابق).
- **`discovered.circular_urls` (10 روابط موثقة؛ لا يجلبها أي سكربت):** أربعة PDFs رسمية تحت `/documents/20117/2435245/` (اللائحة التنفيذية عربي/إنجليزي، قواعد وإجراءات لجنة المخالفات، ميثاق أخلاقيات العمل الإحصائي)، و`/ar/laws-and-regulations`، وخمس صفحات أخبار `/ar/w/news/249`–`/ar/w/news/253`. `inspect_websites.py` يستبعد `.pdf` عبر `EXCLUDE_EXT` فلا ينزّل PDFs.
- **خلاصات RSS معلنة (غير موجودة):** `/ar/rss/news`، `/en/rss/news`، `/ar/rss/stats`، `/en/rss/stats` تعيد 404 حسب توثيق البروفايل، ولا يوجد أي مدخل `gastat` في `_data/feeds.json`.
- **الإدراج الرسمي:** `https://www.stats.gov.sa/` — يستخدمه `probe_authorities.py` والفحص اليدوي `auth:gastat` في `coverage_audit.py` (لا جلب شبكي في coverage).
- **`api.stats.gov.sa` (مضيف منفصل، غير مستخدم في الجالب):** `GET https://api.stats.gov.sa/v1/stats/DPV_CLI_CHANGE_MONTH` يعيد حيًا HTTP 200 `application/json;charset=utf-8` بحجم 291,175 bytes، و`https://api.stats.gov.sa/robots.txt` يعيد HTTP 404 (0 bytes). مذكور في ملاحظات البروفايل فقط ولا يجلب الأخبار/التعاميم.
- **السكربتات المشتركة:** `inspect_websites.py` يقرأ البروفايل ويجلب `fetch_urls` الستة (مع `common.UA` Chrome/122 ثم ترويسة `User-Agent: curl/8.0` من البروفايل) ويتابع حتى رابطي discovery؛ `verify_site_profile.py --live` يجلب المصادر الخمسة الأولى بالكاش المؤقت؛ `probe_authorities.py` يجلب الإدراج؛ `monitor.py`/`ci.sh` يشغّلان `inspect_websites.py` دوريًا؛ `coverage_audit.py` يعامل `auth:gastat` كفحص يدوي. لا SharePoint `_api` ولا `_next/data` ولا Strapi ولا search proxy ولا endpoint داخلي.
- **المجمّعات:** `gastat` غير موجود في `_data/arbiter_items.json` ولا `_data/watch_state.json` (rufof)، لكنه يظهر في `_data/bawadir_window.json` بـ**33 عنصرًا** `regulator=gastat` (كلها Press Release، تواريخ 2026-09-24..2026-12-16، ومصادرها `stats.gov.sa/en/w/news/...`)؛ لذلك يشمله مكوّن مجمّع `bawadir_probe.py` كمسألة GLOBAL/SHARED فقط.
- **الأرشيف:** لا عناصر `gastat`/`stats.gov.sa` في `_data/circulars.json` أو `_data/manual_items.json` أو `_data/arbiter_items.json`، ولا مجلد `assets`؛ لا إعادة استضافة حالية.

## Robots.txt

**الفحص الحي (2026-12-26):** `https://www.stats.gov.sa/robots.txt` (وكذلك `https://stats.gov.sa/robots.txt` و`/en/robots.txt` و`/ar/robots.txt`) يعيد **HTTP 200** لكن بنوع `text/html` وحجم **244 bytes** ونص صفحة F5 ASM: «Request Rejected ... The requested URL was rejected». جُرّب curl الافتراضي، `curl/8.0`، `curl/8.5.0`، `Mozilla/5.0`، و`t3meem-archive/1.0 (+https://t3meem.example/contact)` — كلها حجبت. مع `common.UA` (Chrome/122) يعيد الموقع تحدي F5 TSPD بحجم 6605 bytes (`window["bobcmn"] ... TSPD_101`). لذلك **`robots.txt` الحي غير قابل للوصول (unreachable)** ولا يمكن قراءة قواعد حالية أو `Crawl-delay` منه، ولن يُعتبر HTML الـWAF ملف robots صالحًا.

**أحدث لقطة مؤرشفة متاحة (Wayback 20261012162320، HTTP 200 `text/plain`، 108 bytes):**

```text
User-Agent: *
Disallow: /api/
Disallow: /c/portal/
Disallow: /o/
Sitemap: http://stats.gov.sa:80/sitemap.xml
```

- **Crawl-delay:** غير معلن (`null`) في اللقطة المؤرشفة ولا يمكن التحقق منه حيًا.
- **تقييم RFC 9309 longest-match (على القواعد المؤرشفة):** المجموعة الوحيدة `User-Agent: *` تنطبق على `common.UA` (Chrome/122) وعلى `User-Agent: curl/8.0` وعلى أي وكيل وصفي. المسارات المستخدمة فعليًا: `/`، `/ar/laws-and-regulations`، `/en/laws-and-regulations`، `/ar/news?delta=60&start=1`، `/ar/news?delta=60&start=2`، `/ar/portable-platform`، `/sitemap.xml`، `/documents/20117/2435245/*.pdf`، `/ar/w/news/249..253`، `/ar/rss/*` — **لا يبدأ أي منها بـ `/api/` أو `/c/portal/` أو `/o/`، لذا لا يوجد مسار مستخدم Disallowed وفق القواعد المؤرشفة.** القواعد المحظورة الثلاث تخص مسارات غير مستخدمة على `www` (`api.stats.gov.sa` مضيف منفصل وrobots فيه 404).
- **TLS:** `https://www.stats.gov.sa/` يتحقق دون `-k` (`ssl_verify_result=0`، IP 66.9.137.52) لكنه يعيد صفحة الحجب. `common.fetch_page` لا يقرأ robots.txt ولا يفرض Crawl-delay، و`insecure_fallback=True` متاح لكنه لم يُستخدم لأن TLS سليم.
- **خلاصة:** `robots` لكل مكوّنات `www.stats.gov.sa` = `unreachable`؛ يلزم تحقق يدوي من `https://www.stats.gov.sa/robots.txt` من شبكة غير محجوبة قبل أي استئناف، مع عدم استخدام `/api/` أو `/c/portal/` أو `/o/` على `www`.

## Terms of Service

صفحات الشروط الرسمية الحية محجوبة حاليًا بـF5 ASM (244-byte Request Rejected)، لكن نصها الرسمي تم التحقق منه عبر أحدث لقطة Wayback متاحة (2026-11-08) وفهرس البحث لصفحات `stats.gov.sa` الرسمية:

- **سياسة الاستخدام (AR):** `https://www.stats.gov.sa/ar/use-policy` (Wayback 20261108022058، HTTP 200، 199,603 bytes).
- **Use Policy (EN):** `https://www.stats.gov.sa/en/use-policy` (Wayback 20261108022056، HTTP 200، 200,930 bytes).
- **إشعار الخصوصية:** `https://www.stats.gov.sa/ar/privacy-notice` (سياسة بيانات شخصية فقط).
- **اتفاقية مستوى الخدمة:** `https://www.stats.gov.sa/ar/sla`.
- **البيانات المفتوحة/الدقيقة:** `https://www.stats.gov.sa/ar/microdata` (مبادئ البيانات المفتوحة).
- **بوابة المطورين للـAPI:** `https://dp.stats.gov.sa/` و`/opendata` و`/batch-data` (بعض الخدمات تتطلب حسابًا/مفتاح API؛ ليست شروطًا لموقع www).

**النتائج الحرفية:**

- **لا يوجد أي ذكر لـ scraping/crawling/bots/data mining ولا منع صريح للوصول الآلي** في سياسة الاستخدام الكاملة (عربي/إنجليزي).
- **إجازة صريحة واسعة للنسخ وإعادة النشر وإعادة الاستخدام** في البند 1.2.2:

  > «تتيح الهيئة العامة للإحصاء لمستخدمي موقعها الإلكتروني الاستفادة من المواد والبيانات المنشورة عبر الموقع، باستثناء العلامات التجارية، والشعارات، وأي مواد مملوكة لأطراف خارجية تم التنويه عنها بوضوح، وذلك من خلال تمكينهم من نسخها، وإعادة إنتاجها، ونشرها، وتوزيعها، ونقلها، وتكييفها، وتعديلها، وترجمتها، و إعادة استخدامها، أو تطوير محتوى مستَنِد إليها لأي غرض، بما في ذلك الأغراض التجارية، وفق مبدأ الاستخدام المفتوح للبيانات، ويشترط عند استخدام تلك المواد أو البيانات الإشارة إلى الهيئة العامة للإحصاء بوصفها المصدر الرسمي، مع توضيح أي تعديلات أو تحديثات أُجريت عليها بصورة واضحة، بما يضمن حفظ الحقوق وتعزيز موثوقية المحتوى ودقته.»

  والإنجليزية: «Except for trademarks, logos, and any clearly identified third-party material, GASTAT permits users to copy, reproduce, publish, distribute, transmit, adapt, modify, translate, build upon, and otherwise reuse the materials and data made available on this website for any purpose, including commercial use in accordance with the Open Data principle, provided that GASTAT is acknowledged as the official source and any modifications are clearly indicated...»

- **استثناء العلامات والشعارات:** البند 1.2.3 يحظر نسخ/استخدام/استغلال العلامات التجارية أو الشعارات إلا بموافقة خطية مسبقة.
- **شرط التعديل/عدم الإيحاء بالاعتماد:** البند 1.4.2 يشترط الإشارة بوضوح إلى أي تغييرات وعدم تقديم النسخ المعدلة بصفتها إحصاءات رسمية للهيئة أو الإيحاء باعتمادها.
- **بند غامض:** البند 1.4.3: «أي استخدام غير مصرح به للموقع الإلكتروني للهيئة يشكل مخالفة جنائية، ومطالبة المستخدم بالتعويض عن أي أضرار.» — لا يحدد «غير المصرح به» ولا يذكر الحصد الآلي، ويبقي المخاطرة القانونية قائمة.
- **حق تقييد الوصول:** البند 1.7 يجيز للهيئة إنهاء أو تقييد أو إيقاف حق الدخول والاستخدام دون إشعار لأي سبب بما فيه مخالفة بنود الاستخدام أو سلوك تراه غير قانوني/مضر.
- **إشعار الخصوصية** يخص البيانات الشخصية وأغراض المعالجة (ويذكر «رصد وكشف انتهاكات شروط الاستخدام») ولا يحظر الحصد.
- **الخلاصة:** الشروط ليست مانعة صراحةً للزحف الآلي، بل مشجعة لإعادة الاستخدام مع إسناد رسمي وتوضيح تعديلات واستثناء شعارات/علامات؛ الخطر الأساسي اليوم سلوكي/تقني (تجاوز WAF بترويسة UA غير وصفيّة + الحجب الحالي + خلل كشف الحجب + غياب فحص robots).

## Findings

1. **جرد كامل:** `www.stats.gov.sa` هو المضيف الوحيد المستخدم فعليًا (6 `fetch_urls` + 10 روابط discovered موثقة)؛ `api.stats.gov.sa` مضيف API إحصائي توثيقي غير مستخدم؛ `_data/feeds.json` بلا `gastat`؛ لا SharePoint/Next/Strapi/search proxy/تنزيل PDF آلي.
2. **robots.txt الحي غير قابل للوصول:** جميع طلبات `/robots.txt` تعيد HTTP 200 `text/html` بحجم 244 bytes «Request Rejected» (أو 6605 bytes TSPD مع `common.UA`)، بلا قواعد ولا Crawl-delay. لقطة Wayback 2026-10-12 كانت `User-Agent: *` مع `Disallow: /api/ /c/portal/ /o/` وبلا Crawl-delay؛ لا مسار مستخدم Disallowed وفقها. الحالة `unreachable` ويلزم تحقق يدوي.
3. **الشروط:** سياسة الاستخدام تجيز إعادة الاستخدام الواسع (حتى التجاري) بشرط الإسناد للهيئة كمصدر رسمي وتوضيح التعديلات (1.2.2/1.4.2)، وتستثني الشعارات والعلامات (1.2.3)، ولا تمنع scraping/crawling/bots صراحةً، مع بند غامض 1.4.3 عن «الاستخدام غير المصرح به» وحق تقييد الوصول 1.7. لا شروط API منشورة لموقع www.
4. **سلوك الجالب وتجاوز WAF:** البروفايل يفرض `User-Agent: curl/8.0` في كل `fetch_url` لأن ملاحظاته تقول إن F5 ASM يرفض وكلاء المتصفح ويقبل curl غير المتصفح؛ هذا **تلاعب متعمد بترويسة UA لعبور فلترة WAF** ووكيل غير وصفي/غير مطابق (curl الفعلي 8.14.1). `common.UA` نفسه متصفح Chrome/122 مزيف. الفحص الحي اليوم أثبت أن الصفحات كلها محجوبة الآن أيضًا مع `curl/8.0` و`t3meem-archive/1.0` (Request Rejected 244 bytes) ومع `common.UA` (TSPD 6605 bytes). لا CAPTCHA/login/paywall bypass ولا ترويسات خفية أخرى. TLS سليم دون `-k`، لكن `insecure_fallback=True` (curl -k) ما زال افتراضيًا كخطر.
5. **خلل كشف الحجب (مهم):** `common.is_blocked_page` / `BLOCK_PAGE_RE` لا يطابقان «Request Rejected» ولا «TSPD»/«bobcmn»/«TSPD_101»، فيعيد `False` لصفحتي WAF (244 و6605 bytes). أثر ذلك: `verify_site_profile.py --repo . --id gastat --live` أعاد **`[OK] proven=true`** رغم `bytes=244` و`title="Request Rejected"` و`positive=false` لمعظم المصادر (مصدر `sitemap` أعطى `feeds=1` فمرّ الفحص)، و`inspection_state.json` (2026-12-22) يسجل `gastat` بحالة `ok` و`6177 bytes` وبلا عنوان/روابط (`authority_probe.json` كذلك `ok=true size=6177 title=""`) — أي صفحات حجب سُجلت كنجاح.
6. **غياب فحص robots/Crawl-delay برمجيًا:** لا قراءة لـ`robots.txt` أو `Crawl-delay` في `common.py` أو `inspect_websites.py` أو `verify_site_profile.py` أو `probe_authorities.py` أو `harvest_feeds.py`؛ الاعتماد على أن المسارات الحالية غير محظورة في نسخة مؤرشفة.
7. **الوتيرة:** منخفضة ومقبولة شكليًا — 6 `fetch_urls` فقط + حتى رابطي discovery، كاش 900s، `retries=1`، `timeout` 20–35s، معالجة متسلسلة لكل جهة داخل `ThreadPoolExecutor(12)` على مستوى الجهات، تشغيل يومي عبر `monitor`/`ci`، ولا تنزيل PDF آلي. لكن أي استئناف يجب أن يحترم robots/Crawl-delay وأن يتعامل مع الحجب كرفض لا كدعوة لتغيير UA.
8. **حقوق النشر/الإسناد:** الأرشيف خالٍ من `gastat` (0 عناصر/أصول) والبروفايل link-only/metadata. سياسة الاستخدام تسمح بإعادة الاستخدام الواسع مع الإسناد الرسمي وتوضيح التعديلات (1.2.2/1.4.2) وتمنع استخدام الشعارات/العلامات دون إذن (1.2.3)؛ أي نشر مستقبلي لـPDF/HTML أو نصوص معدلة يجب أن يلتزم بذلك وألا يوحي باعتماد رسمي.
9. **المجمّعات (GLOBAL/SHARED):** `gastat` يظهر في `_data/bawadir_window.json` بـ33 عنصر Press Release. شروط Bawadir `https://bawadir.io/en/terms` (HTTP 200، 23,919 bytes) البند 8 تمنع صراحةً: «(a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; ...». `bawadir_probe.py` يزحف آليًا بـ8 خيوط ويحفظ اللقطة في المستودع ⇒ خرق §8(b) و§8(a). هذا لا يحدد حكم `gastat` لأن للهيئة جالبًا رسميًا مباشرًا، ولا توجد عناصر `gastat` في arbiter/rufof.

## Verdict

**conditional** لـ **gastat** — لا يوجد مسار مستخدم محظور مثبت في robots (الحي غير قابل للوصول؛ النسخة المؤرشفة تسمح بكل المسارات المستخدمة وبلا Crawl-delay)، ولا يوجد منع صريح للزحف/الحصد في سياسة الاستخدام بل إجازة إعادة استخدام مشروطة بالإسناد وتوضيح التعديلات، والأرشيف الحالي Link-only بلا إعادة استضافة PDF/HTML. لكن الوضع ليس `compliant` بسبب: (أ) تجاوز WAF المتعمد عبر `User-Agent: curl/8.0` في البروفايل و`common.UA` المزيف، والحجب الحالي الكامل لكل الطلبات (Request Rejected/TSPD) بما فيه robots؛ (ب) خلل `is_blocked_page` الذي يجعل `verify_site_profile --live` و`inspection_state` يسجلان صفحات WAF كنجاح؛ (ج) غياب فحص robots/Crawl-delay برمجيًا وسقوط TLS اختياري إلى `-k`؛ (د) بند 1.4.3 الغامض واستثناء الشعارات وشرط الإسناد/توضيح التعديلات؛ (هـ) مخالفة GLOBAL/SHARED مستقلة في مجمّع بوادر. ولا يوجد فعل مخالف صريح قائم يوجب `noncompliant` لهذا الموقع (لا مسار Disallowed مثبت ولا منع تعاقدي صريح للحصد ولا إعادة نشر حالية).

## Required changes / Mitigations

**تغييرات مطلوبة:**

- **إيقاف تجاوز WAF عبر الترويسات:** إزالة `User-Agent: curl/8.0` من `fetch_urls` وعدم استخدام وكيل متصفح/curl غير وصفي لعبور F5 ASM؛ استخدام وكيل وصفي مثل `t3meem-archive/1.0 (+contact/URL)`. عند استلام Request Rejected/TSPD يُعامل ذلك كرفض للوصول الآلي: إيقاف الجلب الآلي وتحويل `gastat` إلى `blocked`/فحص يدوي موثق حتى تتاح قناة رسمية أو شبكة غير محجوبة — دون تبديل UA للالتفاف على الحجب.
- **إصلاح كشف الحجب:** إضافة تواقيع F5 («Request Rejected»، «TSPD»، «TSPD_101»، «bobcmn»، Support ID) إلى `common.is_blocked_page`/`BLOCK_PAGE_RE`؛ منع `verify_site_profile.py --live` و`inspect_websites.py` و`probe_authorities.py` من قبول صفحات WAF 244/6605 bytes كنجاح أو كاش صحي، واشتراط إشارة محتوى حقيقية؛ تصحيح/عدم اعتماد حالة 2026-12-22 الزائفة.
- **إضافة فحص robots/Crawl-delay برمجيًا:** قراءة `robots.txt` وتطبيق RFC 9309 (مطابقة UA + longest-match) وCrawl-delay في `common.fetch_page` قبل كل طلب، ومعاملة robots الملفوف بصفحة WAF HTML 200 كـ`unreachable` لا قواعد؛ التحقق يدويًا من robots الحالي قبل الاستئناف وعدم استخدام `/api/` أو `/c/portal/` أو `/o/` على `www`.
- **تقييد `insecure_fallback`:** جعل `curl -k` قرارًا صريحًا مسجلًا لكل مضيف بدل السقوط الصامت؛ TLS هنا متحقق عاديًا (`ssl_verify_result=0`) فلا حاجة لـ`-k`.
- **الالتزام بسياسة الاستخدام في أي أرشفة مستقبلية:** الاكتفاء بالبيانات الوصفية/الروابط أو أي نشر يذكر «الهيئة العامة للإحصاء» كمصدر رسمي مع رابط رسمي وتوضيح أي تعديل/معالجة بوضوح (1.2.2/1.4.2)، وعدم تقديم المحتوى المعدل كإحصاءات رسمية أو الإيحاء باعتماد الهيئة، وعدم نسخ/استخدام الشعارات أو العلامات التجارية دون موافقة خطية مسبقة (1.2.3).
- **GLOBAL/SHARED (مجمّع bawadir):** إيقاف `bawadir_probe.py` أو الحصول على إذن كتابي من Bawadir قبل أي زحف آلي، والامتناع عن نسخ/إعادة نشر اللقطة خارج الاستخدام الداخلي وفق §8(a)/(b)؛ وعدم استخدام `bawadir_window.json` كمصدر رسمي لـgastat.

**تخفيفات حالية:**

- الوتيرة منخفضة (6 `fetch_urls` + حتى رابطي discovery، كاش 900s، `retries=1`، معالجة متسلسلة لكل جهة، بلا تنزيل PDF آلي عبر `EXCLUDE_EXT`).
- الأرشيف الحالي خالٍ من أي PDF/HTML/عنصر `gastat` (link-only/metadata)، والبروفايل يكتفي بروابط discovered.circular_urls الرسمية.
- عند أي نشر مستقبلي: إسناد واضح «الهيئة العامة للإحصاء — stats.gov.sa»، رابط المصدر، توضيح التعديلات، عدم استخدام الشعارات/العلامات، وعدم الإيحاء برعاية رسمية.
- التعامل مع الحجب الحالي كرفض: عدم تكرار الطلبات أو تبديل الوكلاء للالتفاف على F5 ASM، وإبقاء التحقق والتوثيق يدويًا حتى زوال الحجب أو الحصول على إذن.
- مراجعة دورية يدوية لـrobots وسياسة الاستخدام من شبكة غير محجوبة وتحديث البروفايل/الوثائق قبل أي تشغيل مستقبلي.

## Evidence quotes

```text
# https://www.stats.gov.sa/robots.txt (live 2026-12-26)
HTTP/1.1 200 OK
Content-Type: text/html
Content-Length: 244
<html><head><title>Request Rejected</title></head><body>The requested URL was rejected.
Please consult with your administrator.<br><br>Your support ID is: <4470429610446999069>...
# وكذلك https://stats.gov.sa/robots.txt و/en/robots.txt و/ar/robots.txt مع curl/8.0 وt3meem-archive/1.0 وMozilla/5.0
# ومع common.UA (Chrome/122): TSPD challenge 6605 bytes يبدأ <!DOCTYPE html> window["bobcmn"]="...TSPD/...TSPD_101_DID..."
```

```text
# https://web.archive.org/web/20261012162320id_/https://www.stats.gov.sa/robots.txt
# Wayback 20261012162320, HTTP 200 text/plain, 108 bytes, no Crawl-delay
User-Agent: *
Disallow: /api/
Disallow: /c/portal/
Disallow: /o/
Sitemap: http://stats.gov.sa:80/sitemap.xml
```

```text
# https://www.stats.gov.sa/ar/laws-and-regulations (live 2026-12-26)
HTTP 200 text/html 244 bytes "Request Rejected" with User-Agent: curl/8.0
HTTP 200 text/html 6605 bytes TSPD challenge with common.UA Chrome/122
# TLS: ssl_verify_result=0, remote_ip=66.9.137.52 (no -k needed)
# Profile/docs previously recorded (same day): AR 200 185,622 bytes; EN 200 181,725 bytes;
# sitemap.xml 200 text/xml 30,733 bytes (178 sub-sitemaps, 2726 links);
# news delta=60&start=1 200 866,665 bytes (60 items); start=2 200 653,495 bytes (40 items);
# PDF Implementing_Regulations... 200 application/pdf 559,864 bytes
```

```text
# https://web.archive.org/web/20261108022058id_/https://www.stats.gov.sa/ar/use-policy
# Use Policy AR (Wayback 2026-11-08; live page WAF-blocked)
1.2.2. تتيح الهيئة العامة للإحصاء لمستخدمي موقعها الإلكتروني الاستفادة من المواد والبيانات المنشورة عبر الموقع،
باستثناء العلامات التجارية، والشعارات، وأي مواد مملوكة لأطراف خارجية تم التنويه عنها بوضوح، وذلك من خلال
تمكينهم من نسخها، وإعادة إنتاجها، ونشرها، وتوزيعها، ونقلها، وتكييفها، وتعديلها، وترجمتها، و إعادة استخدامها،
أو تطوير محتوى مستَنِد إليها لأي غرض، بما في ذلك الأغراض التجارية، وفق مبدأ الاستخدام المفتوح للبيانات،
ويشترط عند استخدام تلك المواد أو البيانات الإشارة إلى الهيئة العامة للإحصاء بوصفها المصدر الرسمي،
مع توضيح أي تعديلات أو تحديثات أُجريت عليها بصورة واضحة...

1.2.3. يحظر على المستخدم نسخ، أو استخدام، أو استغلال العلامات التجارية، أو الشعارات المعروضة على الموقع
الإلكتروني (والتي تُعد ملكًا حصريًا للهيئة) بأي شكل من الأشكال، إلا بعد الحصول على موافقة خطية مسبقة منها.

1.4.2. يجب على المستخدم الإشارة بوضوح إلى أي تغييرات تطرأ على المواد المتوفرة في موقع الهيئة عند تعديلها
أو معالجتها أو دمجها بمحتوى آخر، على ألا تُقدم النسخ المعدلة بصفتها إحصاءات رسمية للهيئة،
وألا يوحي استخدامها باعتماد الهيئة لها.

1.4.3. أي استخدام غير مصرح به للموقع الإلكتروني للهيئة يشكل مخالفة جنائية، ومطالبة المستخدم بالتعويض عن أي أضرار.
1.4.4. يُحظر استخدام المواد المنشورة على الموقع الإلكتروني للهيئة العامة للإحصاء في أي نشاط غير قانوني.
1.7. يجوز للهيئة وحسب تقديرها المطلق إنهاء أو تقييد أو إيقاف حقك في الدخول إلى موقعها الإلكتروني واستخدامه
دون إشعار ولأي سبب، بما في ذلك مخالفة بنود الاستخدام...
# لا يوجد في النص الكامل أي ذكر لـ scraping/crawling/bots/data mining.
```

```text
# https://www.stats.gov.sa/en/use-policy (EN, Wayback 20261108022056)
1.2.2. Except for trademarks, logos, and any clearly identified third-party material, GASTAT permits users
to copy, reproduce, publish, distribute, transmit, adapt, modify, translate, build upon, and otherwise reuse
the materials and data made available on this website for any purpose, including commercial use in accordance
with the Open Data principle, provided that GASTAT is acknowledged as the official source and any modifications
are clearly indicated...
1.4.3. Any unauthorized use of GASTAT's website shall constitute a criminal violation and may render the user
liable for compensation for any damages arising therefrom.
```

```text
# https://api.stats.gov.sa (separate host; not used by scraper)
GET https://api.stats.gov.sa/robots.txt -> HTTP 404, 0 bytes
GET https://api.stats.gov.sa/v1/stats/DPV_CLI_CHANGE_MONTH -> HTTP 200 application/json;charset=utf-8 291,175 bytes
{"value":[{"BASE_YEAR_TIME":"2018",...,"ITEM_ARAB":" الرقم القياسي العام","OBSVALUE_OBSV":0,"YEAR_MONTH_TIME":"2015 ..."}
```

```text
# Scraper code / profile behaviour
_data/fetch_profiles/gastat.json fetch_urls[].headers = ["User-Agent: curl/8.0"] (all 6 URLs)
common.py: UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36'
common.py: BLOCK_PAGE_RE = (just a moment|validation request|access unavailable|...|access denied)  # no Request Rejected/TSPD
common.py: fetch_page(... insecure_fallback: bool = True, retries: int = 1)  # no robots.txt / Crawl-delay check
# Live verify output (2026-12-26):
# [OK ] gastat ... http=200 bytes=244 candidates=0 kw=0  (live JSON: proven=true, title="Request Rejected", bytes=244)
# inspection_state.json 2026-12-22: gastat status=ok http_status=200 bytes=6177 title="" total_links=0
```

```text
# https://bawadir.io/en/terms (HTTP 200 text/html 23,919 bytes, Effective 29 August 2026)
8. Acceptable use You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content
other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the
Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any
access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.

# https://bawadir.io/robots.txt (HTTP 200 text/plain 4,099 bytes)
User-agent: *
Allow: /
Disallow: /api/
Disallow: /en/signin ... Disallow: /en/browse?
Disallow: /*?*partial=
Disallow: /*?*count=
Sitemap: https://bawadir.io/sitemap.xml
# _data/bawadir_window.json: 33 items with regulator=gastat (Press Release, 2026-09-24..2026-12-16)
# sources: https://www.stats.gov.sa/en/w/news/...
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id gastat
```
