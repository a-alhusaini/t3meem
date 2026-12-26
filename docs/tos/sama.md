# ToS & robots audit — sama (البنك المركزي السعودي)

- **id:** `sama`
- **authority:** البنك المركزي السعودي (Saudi Central Bank — SAMA)
- **listing:** https://rulebook.sama.gov.sa/ar/تعاميم-البنك-المركزي
- **audited:** 2026-12-26
- **verdict:** **noncompliant** (active use of robots-disallowed URLs on rulebook.sama.gov.sa; plus copyright re-publication risk and GLOBAL/SHARED aggregator ToS violations)

## Approach

راجعنا `_data/fetch_profiles/sama.json`، `docs/fetch/sama.md`، مدخل الجهة في `_data/authorities.json`، `_data/feeds.json` (لا يوجد مدخل لساما)، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، وجميع السكربتات التي تلمس الموقع أو مجمّعاته: `common.py`، `sources.py` (`SAMA_URL` + `parse_sama`)، `audit_gaps.py`، `coverage_audit.py`، `monitor.py`، `inspect_websites.py`، `verify_site_profile.py`، `harvest_feeds.py`، `watch_indexes.py`، `harvest_arbiter.py`، `sync_originals.py`، `bawadir_probe.py`، وفحص مرجعي لـ `expand.py` و`selftest.py`. جُلبت الصفحات الحية عبر `curl`/Python مع التحقق من الرؤوس والحجم والبصمات.

**جرد المسارات والمضيفات المستخدمة فعليًا:**

- **`rulebook.sama.gov.sa` (الموقع الرسمي المباشر):**
  - القائمة `/ar/تعاميم-البنك-المركزي` (المُرمَّزة في البروفايل `%D8%AA%D8%B9%D8%A7%D9%85%D9%8A%D9%85-...` وغير المُرمَّزة في `authorities.json`): HTTP 200 `text/html` بحجم 493,652 bytes.
  - صفحات التعاميم `/ar/node/<id>` (أمثلة حية: `11136` 200/76,555 bytes، `11112` 200/80,674 bytes؛ واكتشاف `inspect_websites` زار `5866` و`2875`).
  - ملفات PDF: `/sites/default/files/ar_net_file_store/SAMA_AR_<node>_VER1.pdf` (عيّنات حية: `11112` 200 `application/pdf` 263,279 bytes؛ `11111` 1,363,720 bytes؛ `11136` 767,030 bytes).
  - خلاصات `/ar/rss.xml` و`/en/rss.xml`: HTTP 200 `application/rss+xml` بحجم 317 bytes بلا `<item>` (فارغة وغير مستخدمة).
  - النسخة الإنجليزية `/en/sama-circulars`: HTTP 200 بحجم 433,478 bytes.
  - صفحة الشروط `/en/terms-and-conditions`: HTTP 200 بحجم 58,365 bytes.
  - `sitemap.xml` و`/ar/sitemap.xml` و`/en/sitemap.xml` و`/jsonapi` و`/ar/jsonapi`: كلها HTTP 404. لا SharePoint `_api` ولا Next `_next/data` ولا Strapi ولا JSON API ولا search proxy.
- **`www.sama.gov.sa` (مرجع يدوي للشروط/الخصوصية/المرشحات):** صفحات الخصوصية العربية والإنجليزية (200)، روابط الشروط في التذييل (404)، خريطة الموقع (200)، و8 مرشحات ما قبل الفحص (كلها 200 وهي صفحات تقارير/سياسة نقدية لا شروط). هذا المضيف ليس ضمن طلبات أي سكربت لساما.
- **`law.arbiter.sa`:** `harvest_arbiter.py` (كتالوج `/circulars?page=1..N` بـ `ThreadPoolExecutor(8)`) و`sync_originals.py` (صفحة `/circular/sama-circulars-11112` ثم رابط الملف الرسمي على rulebook). ساما تظهر بعنصرين مؤرشفين (`sama-circulars-11112` و`11111`).
- **`bawadir.io`:** `bawadir_probe.py` يسحب `/en/regulators` و`/en/regulators/sama?from=...&to=...&sort=newest` ضمن 78 جهة؛ `_data/bawadir_window.json` يضم 12 عنصرًا لساما (9 `SAMA · Entity licensing` و3 `SAMA · Press Release`)، ويقرأها `coverage_audit.py`.
- **`rufof.com`:** `watch_indexes.py` (يستدعيه `monitor.py`) يجلب فهرس `/التعاميم/الجهات/البنك المركزي السعودي`؛ `_data/watch_state.json` يحوي `rufof.sama` بعدد 682 و673 بصمة (checked 2026-12-22).

لا يوجد في `_data/feeds.json` مدخل لساما؛ `harvest_feeds.py` لا يلمس الموقع. `selftest.py` يستخدم HTML ثابتًا فقط، و`expand.py` يذكر الرابط في التوثيق دون جلبه.

## Robots.txt

**`https://rulebook.sama.gov.sa/robots.txt` (HTTP 200 `text/plain; charset=UTF-8`، 116 bytes، Last-Modified 2026-12-21):**

```text
User-agent: GoogleBot
User-agent: Googlebot-Image
User-agent: AdsBot-Google
Allow: /
 
 
 
User-agent: *
Disallow: /
```

- لا يوجد `Crawl-delay`.
- وفق RFC 9309 (longest-match) فإن `common.UA` (`Mozilla/5.0 ... Chrome/122.0 Safari/537.36`) وأي وكيل t3meem لا يطابقان `GoogleBot`/`Googlebot-Image`/`AdsBot-Google`، بل يطابقان المجموعة `*`، ولذلك **`Disallow: /` يحظر كل مسارات rulebook.sama.gov.sa المستخدمة فعليًا**: القائمة، `/ar/node/<id>`، `/sites/default/files/...pdf`، `/ar/rss.xml`، وصفحة الشروط نفسها. إعادة HTTP 200 للصفحات لا تعني الإذن.
- البروفايل و`docs/fetch/sama.md` يقرّان أصلًا بأن robots.txt «يمنع غير GoogleBot» وأنه «يجب مراعاته عند الجدولة»، لكن لا `common.py` ولا `inspect_websites.py` ولا أي سكربت يقرأ robots.txt أو يطبقه؛ الجلب اليومي مستمر.

**`https://www.sama.gov.sa/robots.txt`:** أعاد HTTP 200 لكن بترويسة `text/html; charset=utf-8` وحجم 32,400 bytes ومحتوى صفحة خطأ HTML بعنوان «البنك المركزي السعودي | Saudi Central Bank» — وليس ملف robots.txt صالحًا (حالة غير متاحة/غير صالحة). المضيف غير مستهدف بالجلب الآلي حاليًا.

**المجمّعات:**

- `https://bawadir.io/robots.txt`: HTTP 200 `text/plain` (283 bytes)، `User-agent: *` فيها `Allow: /` و`Disallow` لـ `/api/` و`/en/browse?` و`/*?*partial=` و`/*?*count=` وغيرها؛ مسار `/en/regulators/sama?from=...` مسموح في robots (فحص حي 200/7,732 bytes). لا `Crawl-delay`. الحظر في شروط الخدمة.
- `https://rufof.com/robots.txt`: HTTP 200 `text/plain` (501 bytes)، `User-agent: *` فيها `Allow: /` و`Disallow` لـ `/admin` و`/account` و`/api/` و`/search` و`/documents` و`/create` و`/shelves` وغيرها؛ فهرس ساما مسموح (فحص حي 200/94,598 bytes). مجموعة بوتات الذكاء الاصطناعي فيها `Disallow: /` بينما وكيلنا الحالي (Chrome مزيف) يطابق `*`. لا `Crawl-delay`. الحظر في شروط الاستخدام.
- `https://law.arbiter.sa/robots.txt`: HTTP 200 `text/plain` (125 bytes)، `Allow: /` و`Disallow` لـ `/admin` و`/account` و`/api/`؛ `/circulars` و`/circular/<slug>` مسموحان. لكن تنزيل PDF الرسمي من rulebook عبر `sync_originals.py` يخضع لحظر rulebook.

## Terms of Service

**`rulebook.sama.gov.sa` — الصفحة الإنجليزية للشروط** (`https://rulebook.sama.gov.sa/en/terms-and-conditions`، HTTP 200، 58,365 bytes، «Terms and conditions | SAMA Rulebook»):

- «Your access to and use of SAMA's Regulatory Rulebook and its content is considered an acceptance and approval of your commitment, without limitation or condition, to the following:»
- المنصة «still in its development and the soft launch stage»، وساما «is not liable for its content» ولا تضمن خلو المعلومات من الأخطاء، ولا تقبل مسؤولية أي خسارة أو ضرر من الاستخدام («SAMA accepts no liability for any loss, claim, or damage resulting from the use of the platform...»).
- «Without prejudice to the terms of use of SAMA's website , you hereby acknowledge that any illegal or unauthorized use and/or any breach of these provisions may result in legal action against you.»
- تذييل الصفحة: «© 2026 Saudi Central Bank (SAMA). All rights reserved.»
- **لا يوجد بند صريح يمنع scrape/crawl/robot بعبارة مباشرة**، لكن الشروط تشترط قبول الزائر وتقرر مسؤولية قانونية عن الاستخدام غير المصرح به، وتعلن «All rights reserved» بدون ترخيص إعادة نشر. الحظر الآلي القائم مصدره robots.txt.

**الشروط العربية والخصوصية:**

- `https://rulebook.sama.gov.sa/ar/terms-and-conditions`: **HTTP 404** (60,608 bytes).
- رابط «الشروط والأحكام» العربي في التذييل `https://www.sama.gov.sa/ar-sa/pages/privacypolicy.aspx`: **HTTP 404** «File Not Found» (2,126 bytes).
- رابط «Terms & Conditions» الإنجليزي `https://www.sama.gov.sa/en-US/pages/privacypolicy.aspx`: **HTTP 404** (2,125 bytes). كذلك `/ar-sa/pages/TermsAndConditions.aspx` و`/en-US/pages/TermsAndConditions.aspx` و`/ar-sa/pages/terms_of_use.aspx` كلها 404.
- **سياسة الخصوصية** (`https://www.sama.gov.sa/ar-sa/pages/privacy_policy.aspx` و`https://www.sama.gov.sa/en-US/pages/privacy_policy.aspx`، HTTP 200، 19,465 و18,010 bytes): تخص البيانات الشخصية والكوكيز وتقول إن «استخدام الموقع الإلكتروني ... موافقة تامة على تطبيق ما جاء في سياسة الخصوصية»؛ لا تتضمن منع حصد/زحف أو ترخيص إعادة نشر. التذييل «© 2025 Saudi Central Bank (SAMA). All rights reserved.»
- **مرشحات ما قبل الفحص الثمانية** على `www.sama.gov.sa` (OtherReports, MonetaryPolicy, RepoRate, ReverseRepoRate, DemandDeposits, SavingDeposits, OpenMarketOperations, AverageWeeklyRepoRate) أعادت جميعها HTTP 200 (21–24KB) وهي صفحات محتوى تقارير/سياسة نقدية وليست شروط استخدام.

**المجمّعات:**

- **بوادر** (`https://bawadir.io/en/terms`، HTTP 200، Effective 29 August 2026): البند 8 «Acceptable use» ينص صراحةً على منع النسخ/إعادة النشر/إعادة التوزيع خارج الاستخدام الداخلي (a)، ومنع «scrape, crawl, or use any robot or automated means to access the Service» (b)، ومنع التدريب على المحتوى (c) وتجاوز القيود (d).
- **رفوف** (`https://rufof.com/الشروط-والأحكام`، HTTP 200، آخر تحديث 1 أكتوبر 2026): البند 6 «ما لا يجوز» ينص: «يلتزم المستخدم بعدم: سحب المحتوى آليًا (Scraping) أو نسخه بالجملة بأي وسيلة، أو إعادة نشره أو بيعه، أو بناء خدمة منافسة عليه، أو استعماله في تدريب نماذج الذكاء الاصطناعي. محاولة تجاوز حدود الاستعمال أو قيود الوصول، أو تعطيل الخدمة، أو اختبار ثغراتها دون إذن مكتوب.»
- **آربيتر**: `https://law.arbiter.sa/terms` أعاد **HTTP 404**؛ `/privacy` (200) و`/disclaimer` (200) متاحان. إخلاء المسؤولية يوضح أن المنصة «ليست مصدرًا رسميًّا للأنظمة واللوائح» وأن «رابط المصدر مرفق في كل صفحة» والنصوص «تُستخرج آليًّا من صفحات المصادر وملفاتها»، ولا يتضمن بندًا صريحًا يمنع الحصد؛ غياب صفحة الشروط غموض تعاقدي.

## Findings

1. **مخالفة robots قائمة (السبب المباشر للحكم):** robots.txt على `rulebook.sama.gov.sa` يعيد `User-agent: * / Disallow: /` بلا `Crawl-delay`، بينما كل مسارات ساما الرسمية المستخدمة (القائمة، `/ar/node/<id>`، PDF، RSS) محظورة لوكيل `common.UA` (Chrome/122 المزيف) ولأي وكيل t3meem غير GoogleBot. `sources.py`/`coverage_audit.py`/`monitor.py`/`audit_gaps.py`/`inspect_websites.py`/`verify_site_profile.py` تواصل جلب المسار يوميًا، والبروفايل و`docs/fetch/sama.md` يعترفان بالمنع لكنهما لا يطبقانه. **هذا استخدام فعلي لمسار محظور في robots.txt ⇒ الحكم `noncompliant`.**
2. **لا API/نقاط داخلية:** `sitemap.xml` و`jsonapi` كلها 404 والخلاصات فارغة (317 bytes بلا عناصر)؛ لا SharePoint `_api` ولا Next `_next/data` ولا Strapi ولا search proxy. `audit_gaps.py`/`monitor.py` يوجهان إلى ملف PDF رسمي على `/sites/default/files/ar_net_file_store/SAMA_AR_<node>_VER1.pdf` (نفس المضيف المحظور؛ عيّنة 11136 أعادت 200 `application/pdf` 767,030 bytes).
3. **User-Agent مزيف وTLS غير متحقق:** `common.UA` متصفح Chrome 122 غير وصفي، والبروفايل بلا ترويسات. `common.py` يضبط `insecure_fallback=True` ويسقط إلى `curl -k` عند أي خطأ شهادة رغم أن `rulebook.sama.gov.sa` يعمل بشهادة سليمة (curl عادي بدون `-k` أعاد 200 للـrobots والصفحات والـPDF). لا WAF/CAPTCHA/login/paywall bypass ولا ترويسات خداع إضافية.
4. **حجم الطلبات معتدل لكنه لا يعالج الحظر:** كاش 900s، `retries=1`، طلب متسلسل لكل جهة، `follow=2`، `threads=12` على مستوى الجهات في `inspect_websites`، وطلب واحد في `verify_site_profile --live`؛ لا فحص robots أو `Crawl-delay` برمجيًا في أي موضع.
5. **إعادة استضافة PDF رسمي كامل:** المشروع يحتفظ في git بملفين PDF رسميين كاملين لساما: `assets/pdf/sama-circulars-11112.pdf` (263,279 bytes) و`assets/pdf/sama-circulars-11111.pdf` (1,363,720 bytes)، وهما مطابقان بايت-ببايت (SHA-256 متطابق) للملفين الحيين على rulebook. `_data/circulars.json` و`_data/arbiter_items.json` ينشران `/assets/pdf/...` و`/assets/html/...` مع حقل `source` إلى `https://rulebook.sama.gov.sa/ar/node/<id>`. الإسناد موجود، لكن إعادة نشر المستند الكامل علنًا مع «All rights reserved» وغياب ترخيص إعادة نشر مخاطرة حقوق نشر تتطلب إذنًا أو الاكتفاء بالرابط.
6. **غموض الشروط الرسمية:** الشروط الإنجليزية لـ rulebook متاحة (200) ولا تمنع الحصد صراحةً، لكن الشروط العربية وروابط «الشروط والأحكام / Terms & Conditions» في التذييل كلها 404. لا توجد شروط API/بيانات مفتوحة منشورة ضمن المسارات المفحوصة، وسياسة الخصوصية لا تمنح ترخيص نسخ/نشر.
7. **مخالفات مجمّعات GLOBAL/SHARED (منفصلة عن حكم الموقع):** `bawadir_probe.py` يخالف شروط بوادر 8(b) صراحةً ويستخدم لقطة تضم 12 عنصر ساما (تُقرأ في `coverage_audit.py`، وتلامس 8(a))؛ `watch_indexes.py` يخالف شروط رفوف بند 6 صراحةً (سحب آلي/نسخ بالجملة) ويخزن خط أساس 682 عنوانًا لساما في `_data/watch_state.json`؛ `sync_originals.py` ينزّل PDF رسميًا من rulebook المحظور ويعيد استضافته، وآربيتر بلا صفحة شروط (`/terms` 404). هذه لا تُستخدم وحدها لتحديد حكم ساما لوجود حاصد رسمي مباشر، لكنها مسجلة للمعالجة.
8. **لا إعادة استضافة HTML رسمي لساما:** اللقطات المحفوظة في `assets/html/sama-circulars-*.html` هي صفحات عنصر من `law.arbiter.sa` (وليست نسخًا من HTML ساما الرسمي)، بينما الـPDF الرسمي الكامل مُعاد استضافته فعلًا.

## Verdict

**noncompliant** — الشروط الإنجليزية لـ rulebook لا تحظر الحصد بعبارة صريحة، والحجم معتدل ومُسنَد، **لكن** robots.txt على `rulebook.sama.gov.sa` يعيد `User-agent: * / Disallow: /` (مسموح فقط لـ GoogleBot وGooglebot-Image وAdsBot-Google)، وجميع المسارات التي يستخدمها المشروع (القائمة، `/ar/node/<id>`، PDF، RSS) محظورة لوكيلنا وفق RFC 9309. المشروع يقرّ بالمنع في البروفايل والوثيقة لكنه يواصل الجلب اليومي دون فحص robots، وهذا استخدام فعلي لمسار محظور يستوجب `noncompliant` مع `required_changes`. تُضاف إليه مخاطر قائمة: UA مزيف، سقوط TLS `-k` غير المبرر، إعادة استضافة PDF رسمي كامل مع All rights reserved، وشروط عربية/روابط شروط 404، إضافة إلى مخالفات GLOBAL/SHARED لشروط بوادر ورفوف.

## Required changes / Mitigations

**مطلوب (لإزالة عدم الامتثال):**

1. **إيقاف جميع الطلبات الآلية إلى `rulebook.sama.gov.sa` فورًا** (البروفايل، `sources.py`/`audit_gaps.py`/`coverage_audit.py`/`monitor.py`، `inspect_websites.py`، `verify_site_profile.py`، و`sync_originals.py` لملفات PDF) لأن robots.txt يحظر كل المسارات لغير GoogleBot. لا يجوز تغيير الـUser-Agent إلى GoogleBot للتحايل؛ لا يُستأنف إلا بإذن/قناة رسمية من البنك المركزي السعودي.
2. تحويل `_data/fetch_profiles/sama.json` إلى `blocked`/يدوي أو تعطيله، وتعطيل `SAMA_URL`/`parse_sama` من مسارات CI اليومية، وتحديث `docs/fetch/sama.md` ليعكس أن robots.txt يمنع الجلب الآلي لا مجرد «مراعاته عند الجدولة».
3. إزالة نسختي PDF الرسمي الكاملتين من `assets/pdf` (`sama-circulars-11111.pdf` و`sama-circulars-11112.pdf`) أو الحصول على موافقة/ترخيص كتابي مسبق من ساما لإعادة النشر؛ إلى حين ذلك الاكتفاء بالبيانات الببليوغرافية والرابط الرسمي `/ar/node/<id>` والإسناد دون استضافة الملف الكامل.
4. معالجة مخالفات المجمّعات (GLOBAL/SHARED): إيقاف `bawadir_probe.py` (شروط بوادر 8(b)) وعدم الاعتماد على `_data/bawadir_window.json`، وإيقاف `watch_indexes.py` لرفوف (شروط رفوف بند 6) أو الحصول على إذن كتابي، وتوثيق حقوق أي إعادة استضافة عبر آربيتر (صفحة `/terms` غير موجودة).
5. إصلاح `common.py`: فحص robots.txt وتطبيق Disallow/Crawl-delay، واستبدال UA متصفح Chrome المزيف بوكيل وصفي (`t3meem-archive/...` مع جهة اتصال)، وتعطيل/تقييد `insecure_fallback` (`-k`) افتراضيًا لأن rulebook يعمل بشهادة سليمة.
6. توثيق/طلب الشروط العربية الرسمية لأن روابط الشروط والأحكام في التذييل تعيد 404، وعدم الاعتماد على صفحة 404 كأساس قانوني.

**تخفيفات إن مُنح إذن رسمي لاحقًا:**

- استخدام وكيل وصفي واحترام robots/Crawl-delay برمجيًا، والاكتفاء بطلب قائمة واحد مع كاش طويل (≥24 ساعة) وعدم تتبع `/ar/node` أو تنزيل PDFs تلقائيًا.
- الإبقاء على رابط المصدر الرسمي والإسناد في كل بطاقة، وعدم التعديل أو الإيحاء برعاية رسمية، والامتناع عن أي استخدام تجاري.
- نشر الروابط/البيانات الوصفية بدل الملفات الكاملة حيث أمكن، وإزالة أي أصل منشور فورًا عند طلب الجهة، وتوثيق أي موافقة كتابية وحدودها.
- مراجعة شروط كل مجمّع في تدقيقه المخصص وفصل نتائجه عن الحاصد الرسمي.

## Evidence quotes

```text
# https://rulebook.sama.gov.sa/robots.txt (HTTP 200 text/plain, 116 bytes, Last-Modified 2026-12-21)
User-agent: GoogleBot
User-agent: Googlebot-Image
User-agent: AdsBot-Google
Allow: /
 
 
 
User-agent: *
Disallow: /
```

```text
# https://rulebook.sama.gov.sa/en/terms-and-conditions (HTTP 200, 58,365 bytes)
Your access to and use of SAMA's Regulatory Rulebook and its content is considered an acceptance and approval of your commitment, without limitation or condition, to the following: ...
Without prejudice to the terms of use of SAMA's website , you hereby acknowledge that any illegal or unauthorized use and/or any breach of these provisions may result in legal action against you.
...
© 2026 Saudi Central Bank (SAMA). All rights reserved.
```

```text
# https://www.sama.gov.sa/ar-sa/pages/privacypolicy.aspx (HTTP 404)
File Not Found
# https://www.sama.gov.sa/ar-sa/pages/privacy_policy.aspx (HTTP 200, 19,465 bytes)
يُعد استخدام الموقع الإلكتروني والوسائل المختلفة الخاصة بالبنك المركزي السعودي، بالإضافة إلى تقديم صاحب البيانات الشخصية لبياناته ومعلوماته الشخصية بواسطة القنوات المختلفة للبنك المركزي السعودي؛ موافقة تامة على تطبيق ما جاء في سياسة الخصوصية للبنك المركزي السعودي.
```

```text
# https://rulebook.sama.gov.sa/sites/default/files/ar_net_file_store/SAMA_AR_11112_VER1.pdf (HTTP 200 application/pdf, 263,279 bytes)
%PDF-1.6 ...
SHA-256 live = 594d393ee492128500019bcce4a5c2461826bf87babe25a37b37393cd385f02c
SHA-256 git assets/pdf/sama-circulars-11112.pdf = 594d393ee492128500019bcce4a5c2461826bf87babe25a37b37393cd385f02c
# sama-circulars-11111.pdf: live and git both 1,363,720 bytes, SHA-256 8098a0e37365b69f882e983a13895582bfb4e7770e08ddbc6fff3761003e1f0d
```

```text
# https://bawadir.io/en/terms (HTTP 200, Effective 29 August 2026)
8. Acceptable use You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.
```

```text
# https://rufof.com/الشروط-والأحكام (HTTP 200, last updated 1 Oct 2026)
يلتزم المستخدم بعدم: سحب المحتوى آليًا (Scraping) أو نسخه بالجملة بأي وسيلة، أو إعادة نشره أو بيعه، أو بناء خدمة منافسة عليه، أو استعماله في تدريب نماذج الذكاء الاصطناعي. محاولة تجاوز حدود الاستعمال أو قيود الوصول، أو تعطيل الخدمة، أو اختبار ثغراتها دون إذن مكتوب.
```

```text
# https://rulebook.sama.gov.sa/ar/rss.xml (HTTP 200 application/rss+xml, 317 bytes, empty)
<?xml version="1.0" encoding="utf-8"?>
<rss ... version="2.0" xml:base="https://rulebook.sama.gov.sa/ar">
  <channel>
    <title>SAMA Rulebook</title>
    <link>https://rulebook.sama.gov.sa/ar</link>
    <description/>
    <language>ar</language>
  </channel>
</rss>
# https://rulebook.sama.gov.sa/sitemap.xml -> HTTP 404; /jsonapi -> HTTP 404
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id sama
```
