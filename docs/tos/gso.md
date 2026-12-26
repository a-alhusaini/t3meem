# ToS & robots audit — gso (هيئة التقييس لدول مجلس التعاون لدول الخليج العربية / GSO)

- **id:** `gso`
- **authority:** هيئة التقييس لدول مجلس التعاون لدول الخليج العربية (GSO)
- **listing:** https://www.gso.org.sa/ar/
- **audited:** 2026-12-26
- **verdict:** **noncompliant** — robots.txt يسمح بكل المسارات المستخدمة وبلا Crawl-delay، لكن شروط الاستخدام الرسمية والاتفاق القانوني ووثيقة حقوق الملكية الفكرية تحظر صراحةً نسخ/حفظ أي جزء من الموقع أو محتوياته في أي موقع آخر أو في أي نظام إلكتروني لاستخراج البيانات العامة أو الخاصة دون موافقة خطية مسبقة من GSO؛ وبروفايل `json-api` النشط والسكربتات المشتركة تجلب وتحفظ محتوى GSO في كاش/حالة إلكترونية لاستخراج البيانات.

## Approach

راجعنا `_data/fetch_profiles/gso.json`، `docs/fetch/gso.md`، مدخل `gso` في `_data/authorities.json` (`method=manual`, `bawadir_id=gso`, listing `https://www.gso.org.sa/ar/`)، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، `_data/feeds.json` (لا يحوي أي خلاصة gso)، `_data/inspection_state.json`، `_data/authority_probe.json`، `_data/sweep_log.json`، `_data/coverage.json`، `_data/bawadir_window.json` (لا يحوي regulator=gso)، `_data/circulars.json` (50)، `_data/manual_items.json` (29)، `_data/arbiter_items.json` (21)، و`_data/watch_state.json`، إضافةً إلى السكربتات ذات الصلة: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، `probe_authorities.py`، `harvest_feeds.py`، `bawadir_probe.py`، و`auto_ingest.py`. لم يُعدَّل أي سكربت أو بروفايل أو ملف بيانات، وكل الأدلة أدناه من طلبات حية بتاريخ 2026-12-26.

**جرد المصادر والمسارات الحية المستخدمة فعليًا لـ gso:**

- المضيف الرسمي الأساسي `www.gso.org.sa` (WordPress، Apache/2.4.62، TLS متحقق `ssl_verify_result=0` بلا `-k`)؛ و`gso.org.sa` يحوّل HTTP 301 إلى `https://www.gso.org.sa:443/...` ثم 200.
- `_data/fetch_profiles/gso.json` (`strategy=json-api`) يحدد `fetch_urls`:
  - `https://www.gso.org.sa/wp-json/wp/v2/posts?categories=221&per_page=100&page=1&_fields=id,date,link,title,excerpt` مع `page=1..3` — HTTP 200 `application/json`، `X-WP-Total: 241`، `X-WP-TotalPages: 3`؛ `page=2` (24,861 بايت) و`page=3` (10,322 بايت) 200، و`page=4` يعيد HTTP 400 `rest_post_invalid_page_number`. الأمثلة تعيد `id,date,link,title,excerpt` لأخبار/إعلانات/قرارات الهيئة.
  - `https://www.gso.org.sa/wp-json/wp/v2/pages?slug=guides-and-policies&_fields=id,link,title,content` — HTTP 200 `application/json` (4,388 بايت)، `X-WP-Total: 2`: الصفحة العربية id=8054 والصفحة الإنجليزية id=8055، ويعيد `content.rendered` كاملًا مع روابط 4 ملفات PDF عربية و4 إنجليزية.
  - `https://www.gso.org.sa/ar/feed/` — HTTP 200 `application/rss+xml` (4,106 بايت، آخر تعديل 2026-12-24)، 3 عناصر فقط.
- `discovered.feeds` يضم `https://www.gso.org.sa/en/feed/` — HTTP 200 `application/rss+xml` (3,632 بايت)، لكنه غير موجود في `fetch_urls` ولا في `_data/feeds.json` فلا يجلبه `harvest_feeds.py`.
- `discovered.circular_urls`: `https://www.gso.org.sa/ar/about-gso/guides-and-policies/` (HTTP 200 HTML 32,869 بايت)، وأربع صفحات `/ar/media/...` (كلها HTTP 200)، وPDF سياسة الجودة `https://www.gso.org.sa/wp-content/uploads/2026/11/سياسة-الجودة-الإصدار-3.pdf` (HTTP 200 `application/pdf` 249,242 بايت). الصفحة تعرض كذلك PDF إدارة المعرفة (`.../2024/08/سياسة-إدارة-المعرفة-1.pdf`، 195,891 بايت)، وثيقة حقوق الملكية الفكرية العربية (`.../2022/06/وثيقة-حقوق-الملكية-الفكرية-...pdf`، 378,932 بايت)، استمرارية الأعمال (`.../2025/07/سياسة-استمرارية-الأعمال-2.pdf`، 442,086 بايت)، ونسخة IPR الإنجليزية (`.../2023/08/Intellectual-Property-Rights-Document-...pdf`، 309,509 بايت) — كلها HTTP 200 `application/pdf` ولم تنزّلها السكربتات إلى المستودع.
- `https://www.gso.org.sa/sitemap_index.xml` (HTTP 200) يعلن `post-sitemap.xml` (503 رابط `<loc>`) و`page-sitemap.xml` (152 رابط `<loc>`)؛ `wp-sitemap.xml` يحوّل 301 إلى `sitemap_index.xml`؛ غير مستخدمة في `fetch_urls`.
- `listing` في `authorities.json`: `https://www.gso.org.sa/ar/` (HTTP 200 HTML 35,301 بايت منقولة) يُستخدمه `probe_authorities.py` ولقطة التفتيش السابقة (سجل `inspection_state.json` لـ gso يحوي أيضًا `/ar/contact-gso/legal-agreement/` و`/ar/media/`). `/ar/contact-gso/sitemap/` صفحة HTML 200 وليست feed؛ `/ar/contact-gso/tenders/` HTML 200؛ `/wp-json/` و`/wp-json/wp/v2/types` 200؛ `/ar/open-data/` و`/ar/contact-gso/open-data/` 404.
- لا SharePoint `_api` ولا Next.js `_next/data` ولا Strapi ولا search proxy ولا API مفاتيح؛ WordPress REST API عام ومعلن عبر ترويسة `Link: <https://www.gso.org.sa/wp-json/>` وصفحة `/wp-json/`.
- **مسار السكربتات:** `inspect_websites.py` يحمّل `fetch_profile` لكل جهة (بما فيها gso رغم `method=manual`) ويجلب مصادر `fetch_urls` الثلاثة ثم حتى صفحتين اكتشاف داخليتين؛ `verify_site_profile.py --live` يجلب المصادر الثلاثة (تحقق حي: `[OK ] gso ... http=200 bytes=251100 candidates=0`، `PROFILES: total=1 passed=1 failed=0 live=True`)؛ `probe_authorities.py` يجلب listing `/ar/`؛ `monitor.py` يشغّل `inspect_websites.py` دوريًا؛ `coverage_audit.py` لا يجلب gso ويقرأ الحالة/اللقطات المحلية ويعرض `auth:gso` في `docs/COVERAGE.md`؛ `harvest_feeds.py` لا يجلب gso لغيابه من `feeds.json`؛ `auto_ingest.py` يدعم mt/mawani/ia فقط.
- **المجمّعات (GLOBAL/SHARED):** gso مدرج في كتالوج `https://bawadir.io/en/regulators` (78 معرّفًا تشمل gso)، وصفحة `https://bawadir.io/en/regulators/gso?from=2026-09-21&to=2026-12-22&sort=newest` الحية HTTP 200 HTML 6,459 بايت تعرض «22 instruments tracked» و«0 results»؛ `_data/bawadir_window.json` لا يحوي أي عنصر `regulator=gso`، لكن `bawadir_probe.py` يمرّ على كل الـ78 فيجلب صفحة gso آليًا، و`docs/COVERAGE.md` يعرض `auth:gso` مستندًا إلى لقطة بوادر. `law.arbiter.sa` لا يحوي gso في `arbiter_items.json`، و`rufof` (`watch_state.json`) لا يحوي gso.
- **الأرشيف وإعادة النشر:** `_data/circulars.json` و`_data/manual_items.json` و`_data/arbiter_items.json` لا تحوي أي عنصر لـ gso/GSO ولا يوجد `assets/`؛ لا توجد حاليًا إعادة استضافة علنية لملفات PDF أو HTML أو نصوص كاملة من GSO. لكن `docs/fetch/gso.md` يعرض عناوين/روابط رسمية، والبروفايل النشط يخطط لحصد 241 منشورًا وصفحة السياسات وروابط PDF.

## Robots.txt

`https://www.gso.org.sa/robots.txt` → HTTP 200 `text/plain; charset=utf-8` (125 بايت، `Server: Apache/2.4.62 (Amazon Linux)`، `X-Robots-Tag: noindex, follow`، TLS verify=0). النص الكامل:

```text
# START YOAST BLOCK
# ---------------------------
User-agent: *
Disallow:

Sitemap: https://www.gso.org.sa/sitemap_index.xml
# ---------------------------
# END YOAST BLOCK
```

- `https://gso.org.sa/robots.txt` → HTTP 301 إلى `https://www.gso.org.sa:443/robots.txt` ثم HTTP 200 بنفس النص؛ `http://gso.org.sa/robots.txt` → 301 إلى `https://www.gso.org.sa:443/robots.txt` ثم 200 بنفس النص.
- لا توجد `Crawl-delay`. `Disallow:` الفارغ لا يحظر أي مسار؛ وفق RFC 9309 longest-match تنطبق مجموعة `User-agent: *` على `common.UA` (Chrome/122) وعلى أي UA آخر غير مذكور.
- جميع المسارات المستخدمة في البروفايل والسكربتات — `/wp-json/wp/v2/posts`، `/wp-json/wp/v2/pages`، `/ar/feed/`، `/en/feed/`، `/ar/`، `/ar/about-gso/guides-and-policies/`، `/ar/media/...`، `/wp-content/uploads/**.pdf`، `/sitemap_index.xml`، `/post-sitemap.xml`، `/page-sitemap.xml` — **مسموحة ولا يوجد أي مسار Disallowed**. robots.txt متاح ولا يوجد 403/404/unreachable.
- لا مسار robots-disallowed؛ عدم الامتثال في هذا التدقيق مصدره شروط الاستخدام الصريحة لا robots.txt.

## Terms of Service

- **شروط الاستخدام** — `https://www.gso.org.sa/ar/contact-gso/terms-of-use/` (HTTP 200، آخر تعديل 2019-11-26) و`https://www.gso.org.sa/en/contact-gso/terms-of-use/` (HTTP 200، آخر تعديل 2018-04-29). **يوجد بند صريح يمنع النسخ/الحفظ لاستخراج البيانات دون موافقة خطية مسبقة:**

  > «يحظر على المستخدم نسخ أو حفظ أي جزء من هذا الموقع أو محتوياته في أي موقع آخر أو حفظه في أي نظام إلكتروني لاستخراج البيانات العامة أو الخاصة دون موافقة خطية مسبقة من GSO.»

  > English: «The user is prohibited from copying or saving any portion of this site or its contents in any other site or saving it in any electronic system for public or private data extraction without the prior written consent of GSO.»

  كما ترد عبارة حقوق النشر:

  > «لا يحق لمستخدم هذا الموقع نسخ أو طباعة أو تنزيل أي من محتويات هذا الموقع للاستخدام الشخصي أو للاستخدام داخل الشركة أو الكيان الذي يعمل فيه المستخدم، ويجب عليه الاحتفاظ بأي نسخ تم إنشاؤها لهذا الغرض مع جميع الإشارات والإشعارات الخاصة بحقوق الطبع والنشر وملكية GSO.»

  > English: «The user of this site is not entitled to copy, print, or download any of the contents of this site for personal use or for use within the company or entity in which the user is working, and must retain any copies made for this purpose with all the signs and notices of copyright and ownership of GSO.»

- **الاتفاق القانوني** — `https://www.gso.org.sa/ar/contact-gso/legal-agreement/` (HTTP 200، تحديث أبريل 2018) و`https://www.gso.org.sa/en/contact-gso/legal-agreement/` (HTTP 200):

  > «أي إعادة توزيع أو إعادة إنتاج جزء أو كل المحتوى بأي شكل من الأشكال مسموح به للاستخدام الشخصي وغير التجاري فقط وبشكل عام لمصلحة الأشخاص، دون أي تأثير على هيئة التقييس لدول مجلس التعاون لدول الخليج العربية. ... لا يحق لك ، إلا بإذن كتابي صريح من قبلنا توزيع المحتوى أو استغلاله تجاريًا. ولا يحق لك نقله أو تخزينه في أي موقع إلكتروني آخر أو أي شكل آخر من نظام الاسترجاع الإلكتروني.»

  > English: «Any redistribution or reproduction of part or all of the content in any form is allowed for personal and non-commercial use only and in general for the benefit and betterment of people, without any bearing on GCC Standardization Organization. ... You may not, except with our express written permission, distribute or commercially exploit the content. Nor may you transmit it or store it in any other website or other form of electronic retrieval system.»

  ويحدد الإسناد: «Courtesy: GCC Standardization Organization / Back link to https://www.gso.org.sa».

- **وثيقة حقوق الملكية الفكرية** — `https://www.gso.org.sa/wp-content/uploads/2023/08/Intellectual-Property-Rights-Document-For-documents-publications-products-and-services-of-the-GSO.pdf` (HTTP 200 `application/pdf`، 309,509 بايت، 13 صفحة، الإصدار الثاني نوفمبر 2021/تاريخ 12 مايو 2022؛ استُخرج النص من تدفقات PDF) والبند 7.3:

  > «No individual or any other party has the right to reissue them or modify their composition or any part of their contents in any form and for any reason, and it is not permitted to copy, reproduce, publish, broadcast, or linguistically translate the material contained therein in any way, whatever the purpose of its use, without written permission from the Standardization Organization or the national standardization bodies in the Member States.»

  والبند 7.2 يقصر النسخ/التوزيع/الاستخدام المجاني على «standardization bodies and government agencies in the Member States only»، والبند 5.7 يمنع توزيع/إعارة/ترخيص الوثائق للآخرين بأي وسيلة: «Email them. ... place them on computer networks. ... Download them to a hard disk or CD-ROM. ... Make them shared in any other way»، والبند 5.6: «The beneficiary has no right to reproduce or copy the Gulf Standard/Technical Regulation document, whether electronic or paper».

- **صفحة لوائح وسياسات** — `https://www.gso.org.sa/ar/about-gso/guides-and-policies/` (HTTP 200، آخر تعديل 2026-12-13) تعرض «الحقوق الفكرية لهيئة التقييس» وسياسة الجودة وسياسة إدارة المعرفة واستمرارية الأعمال وروابط PDF؛ والنسخة الإنجليزية `/en/about-gso/guides-and-policies/` (HTTP 200) تتضمن «GSO Intellectual Rights End-User Licence Agreement».
- **سياسات أخرى مفحوصة:** `/ar/contact-gso/privacy-statement/` (HTTP 200، 2019-11-26) للبيانات الشخصية ولا تمنح ترخيص حصد؛ `/ar/contact-gso/cookies-policy/` و`/ar/contact-gso/website-accessibility/` (200)؛ `/ar/open-data/` و`/ar/contact-gso/open-data/` (404). لا ترخيص مشاع إبداعي/بيانات مفتوحة/API منشور.
- **شروط المجمّعات (GLOBAL/SHARED):** `https://bawadir.io/en/terms` (HTTP 200، HTML 23,827 بايت، Effective 29 August 2026) البند 8 Acceptable use:

  > «You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.»

  والبند 9 يقرر ملكية بوادر للخدمة والتصنيفات مع بقاء الوثائق الرسمية لمصادرها.

## Findings

1. **Robots متسامح:** robots.txt حي (200، 125 بايت) يسمح بكل المسارات (`Disallow:` فارغ) بلا `Crawl-delay`، ومجموعة `User-agent: *` تنطبق على `common.UA` وعلى أي UA آخر؛ كل مسارات gso المستخدمة مسموحة وفق RFC 9309 longest-match ولا يوجد مسار مستخدم محظور.
2. **الشروط تحظر صراحةً النسخ/الحفظ للاستخراج:** بند شروط الاستخدام يمنع «نسخ أو حفظ أي جزء من هذا الموقع أو محتوياته في أي موقع آخر أو حفظه في أي نظام إلكتروني لاستخراج البيانات العامة أو الخاصة دون موافقة خطية مسبقة من GSO»، والاتفاق القانوني يمنع «نقله أو تخزينه في أي موقع إلكتروني آخر أو أي شكل آخر من نظام الاسترجاع الإلكتروني» دون إذن كتابي صريح، ووثيقة الملكية الفكرية تمنع نسخ/إعادة إنتاج/نشر المواد لأي غرض دون إذن كتابي وتقصر النسخ المجاني على هيئات التقييس والجهات الحكومية بالدول الأعضاء.
3. **البروفايل النشط ينسخ/يحفظ لاستخراج البيانات:** `_data/fetch_profiles/gso.json` يجلب 3 صفحات REST (241 منشورًا) و`content` الكامل لصفحة السياسات وRSS، و`common.py`/`inspect_websites.py`/`verify_site_profile.py`/`monitor.py`/`probe_authorities.py` تجلب هذه المصادر تلقائيًا وتخزن أجسام الاستجابات في `/tmp/t3meem-harvest/http` وعناوين/روابط/baselines في `_data/inspection_state.json`؛ هذا نسخ/حفظ إلكتروني لاستخراج البيانات دون موافقة GSO => يطابق المنع الصريح.
4. **سلوك الجالب:** `common.UA` متصفح مزيف «Mozilla/5.0 ... Chrome/122.0 Safari/537.36» غير وصفي، وترويسات `Accept-Language: ar,en;q=0.9` و`Upgrade-Insecure-Requests: 1`، كاش TTL=900s، retries=1، timeout 20–35s، و`insecure_fallback=True` يسقط صامتًا إلى `curl -k` عند أخطاء TLS (TLS الحالي متحقق `ssl_verify_result=0` ولا حاجة له). لا CAPTCHA/login/paywall/WAF bypass ولا ترويسات سرية/كوكيز. الوتيرة منخفضة (3 مصادر بروفايل + حتى صفحتين اكتشاف لكل دورة، 12 خيطًا على مستوى الجهات فقط، معالجة متسلسلة لموارد الجهة، ولا تنزيل تلقائي للـPDFs) لكن الوتيرة لا تعالج المنع الصريح.
5. **نقاط غير داخلية:** WordPress REST API عام ومعلن عبر `Link` و`/wp-json/` وليس endpoint غير موثق؛ لا SharePoint `_api` ولا `_next/data` ولا Strapi ولا search proxy.
6. **الأرشيف الحالي:** لا عناصر GSO في `circulars.json`/`manual_items.json`/`arbiter_items.json` ولا `assets/`؛ لا توجد إعادة استضافة علنية حالية PDF/HTML/نصوص، لكن `docs/fetch/gso.md` والبروفايل يعرضان عناوين/روابط/خطة حصد، وأي إضافة مستقبلية للـPDF/HTML/النصوص تتطلب إذنًا كتابيًا مسبقًا.
7. **GLOBAL/SHARED (بوادر):** gso مدرج في كتالوج بوادر (78 جهة) وصفحته الحية تعرض «22 instruments tracked» و«0 results» داخل النافذة، و`_data/bawadir_window.json` لا يحوي عنصر gso. `bawadir_probe.py` يجلب صفحة gso آليًا بما يخالف شروط بوادر §8(b)، و`docs/COVERAGE.md` يعرض `auth:gso` استنادًا إلى لقطة بوادر؛ تسجل كمخالفة GLOBAL/SHARED لتدقيق `id=bawadir` ولا تحدد حكم gso لوجود بروفايل رسمي مباشر. لا gso في `arbiter_items.json` أو `watch_state.json`.

## Verdict

**noncompliant** — robots.txt يسمح بكل المسارات المستخدمة وبلا Crawl-delay، لكن شروط الاستخدام الرسمية لـ GSO تحظر صراحةً «نسخ أو حفظ أي جزء من هذا الموقع أو محتوياته في أي موقع آخر أو حفظه في أي نظام إلكتروني لاستخراج البيانات العامة أو الخاصة دون موافقة خطية مسبقة من GSO»، والاتفاق القانوني يحظر نقل/تخزين المحتوى في أي موقع أو نظام استرجاع إلكتروني دون إذن كتابي صريح، ووثيقة حقوق الملكية الفكرية تمنع النسخ/إعادة الإنتاج/النشر لأي غرض دون إذن كتابي. البروفايل النشط `_data/fetch_profiles/gso.json` والسكربتات المشتركة تجلب وتخزن محتوى GSO في كاش/حالة إلكترونية لاستخراج البيانات، وهو ما يطابق المنع الصريح => **noncompliant** مع required_changes. لا يوجد مسار robots-disallowed، والمخالفة المشتركة لشروط بوادر مسجلة كـ GLOBAL/SHARED ولا تُستخدم منفردة لحكم gso.

## Required changes / Mitigations

**Required changes:**

1. إيقاف/تعطيل الحصد الآلي لموقع GSO فورًا (تعطيل `fetch_urls` في `_data/fetch_profiles/gso.json` أو تحويل البروفايل إلى `blocked`/يدوي، ومنع `inspect_websites.py`/`monitor.py`/`verify_site_profile.py`/`probe_authorities.py` من جلب gso) إلى أن يُحصل على موافقة خطية مسبقة من GSO عبر `csc@gso.org.sa` تسمح صراحةً بالنسخ/الحفظ الإلكتروني للاستخراج.
2. عدم نسخ أو حفظ أي جزء من محتوى GSO في أي موقع أو نظام إلكتروني (بما في ذلك كاش `/tmp/t3meem-harvest/http` و`_data/inspection_state.json` والسجلات/اللقطات/العيّنات) دون موافقة كتابية مسبقة؛ إزالة أي محتوى GSO محفوظ آليًا والاكتفاء بروابط رسمية يدوية.
3. الامتناع عن تنزيل أو إعادة استضافة PDFs/HTML/نصوص GSO (سياسات الجودة/المعرفة/الملكية الفكرية/استمرارية الأعمال والمواصفات واللوائح الفنية) دون إذن كتابي؛ وثيقة حقوق الملكية الفكرية تمنع النسخ/إعادة الإنتاج/النشر لأي غرض وتقصر الاستخدام المجاني على هيئات التقييس والجهات الحكومية بالدول الأعضاء، والاتفاق القانوني يمنع النقل/التخزين في نظام استرجاع إلكتروني آخر.
4. إذا مُنح إذن كتابي لاحقًا: توثيق نص الإذن في البروفايل/التدقيق، وحصر الطلبات في النطاق المصرح به، واستخدام User-Agent وصفي صادق يحتوي اسم t3meem ووسيلة تواصل، وفحص robots.txt واحترام Crawl-delay برمجيًا وفق RFC 9309، وتعطيل `insecure_fallback`/`curl -k` لمضيف GSO، وإبقاء المعدل منخفضًا وإسناد GSO ورابط المصدر الرسمي في أي عرض مسموح.
5. **GLOBAL/SHARED (يُعالج في تدقيق `id=bawadir`):** إيقاف الحصد الآلي لـ bawadir.io (`bawadir_probe.py`) وإزالة/تقييد إعادة نشر بياناته بما يوافق شروط بوادر §8(a)-(b).

**Mitigations:**

- إبقاء gso يدويًا بالكامل (روابط رسمية فقط إلى `https://www.gso.org.sa/ar/` وصفحات الشروط/اللوائح) مع عدم تشغيل أي طلب آلي أو كاش محتوى إلى أن تُستلم موافقة كتابية من GSO.
- تسجيل طلب الإذن الكتابي/المراسلة مع `csc@gso.org.sa` وتخزين الرد في سجل التدقيق قبل أي استئناف برمجي.
- مراجعة سكربتات الفحص المشتركة لإضافة احترام robots.txt/Crawl-delay ووكيل UA وصفي وإيقاف السقوط الصامت إلى `curl -k` كتحسين عام لكل الجهات.
- عدم إضافة gso إلى `_data/circulars.json`/`manual_items.json` أو `assets/` كملفات/نصوص كاملة؛ عند السماح لاحقًا الاكتفاء ببيانات وصفية قصيرة مع إسناد ورابط رسمي وفق حدود الإذن.
- معالجة مخالفة بوادر المشتركة في تدقيق `id=bawadir` وعدم الاعتماد على لقطة بوادر لتحديد حكم gso.

## Evidence quotes

- **robots.txt** — `https://www.gso.org.sa/robots.txt` (HTTP 200، 125 بايت، بلا Crawl-delay):

  ```text
  User-agent: *
  Disallow:

  Sitemap: https://www.gso.org.sa/sitemap_index.xml
  ```

- **شروط الاستخدام (عربي)** — `https://www.gso.org.sa/ar/contact-gso/terms-of-use/` (HTTP 200، آخر تعديل 2019-11-26):

  > «يحظر على المستخدم نسخ أو حفظ أي جزء من هذا الموقع أو محتوياته في أي موقع آخر أو حفظه في أي نظام إلكتروني لاستخراج البيانات العامة أو الخاصة دون موافقة خطية مسبقة من GSO.»

- **Terms of Use (English)** — `https://www.gso.org.sa/en/contact-gso/terms-of-use/` (HTTP 200، آخر تعديل 2018-04-29):

  > «The user is prohibited from copying or saving any portion of this site or its contents in any other site or saving it in any electronic system for public or private data extraction without the prior written consent of GSO.»

- **الاتفاق القانوني (عربي)** — `https://www.gso.org.sa/ar/contact-gso/legal-agreement/` (HTTP 200، تحديث أبريل 2018):

  > «لا يحق لك ، إلا بإذن كتابي صريح من قبلنا توزيع المحتوى أو استغلاله تجاريًا. ولا يحق لك نقله أو تخزينه في أي موقع إلكتروني آخر أو أي شكل آخر من نظام الاسترجاع الإلكتروني.»

- **Legal Agreement (English)** — `https://www.gso.org.sa/en/contact-gso/legal-agreement/` (HTTP 200):

  > «You may not, except with our express written permission, distribute or commercially exploit the content. Nor may you transmit it or store it in any other website or other form of electronic retrieval system.»

- **وثيقة حقوق الملكية الفكرية (PDF)** — `https://www.gso.org.sa/wp-content/uploads/2023/08/Intellectual-Property-Rights-Document-For-documents-publications-products-and-services-of-the-GSO.pdf` (HTTP 200 `application/pdf`، 309,509 بايت، البند 7.3):

  > «No individual or any other party has the right to reissue them or modify their composition or any part of their contents in any form and for any reason, and it is not permitted to copy, reproduce, publish, broadcast, or linguistically translate the material contained therein in any way, whatever the purpose of its use, without written permission from the Standardization Organization or the national standardization bodies in the Member States.»

- **REST API المستخدم** — `https://www.gso.org.sa/wp-json/wp/v2/posts?categories=221&per_page=100&page=1&_fields=id,date,link,title,excerpt` (HTTP 200 `application/json`، `X-WP-Total: 241`، `X-WP-TotalPages: 3`)؛ و`https://www.gso.org.sa/wp-json/wp/v2/pages?slug=guides-and-policies&_fields=id,link,title,content` (HTTP 200، `X-WP-Total: 2`، يعيد `content` كاملًا وروابط PDF)؛ و`https://www.gso.org.sa/ar/feed/` (HTTP 200 `application/rss+xml`، 3 عناصر).

- **سياسة إضافية/بيانات مفتوحة:** `https://www.gso.org.sa/ar/open-data/` → HTTP 404؛ `https://www.gso.org.sa/ar/contact-gso/open-data/` → HTTP 404.
- **بوادر (GLOBAL/SHARED):** `https://bawadir.io/en/regulators/gso?from=2026-09-21&to=2026-12-22&sort=newest` → HTTP 200 «22 instruments tracked» و«0 results»؛ `https://bawadir.io/en/terms` (HTTP 200، Effective 29 August 2026) §8:

  > «You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.»

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id gso
```
