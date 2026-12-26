# pp — النيابة العامة (pp.gov.sa)

- **id:** `pp`
- **authority:** النيابة العامة
- **listing:** https://www.pp.gov.sa/
- **audited:** 2026-12-26
- **verdict:** **conditional**

## Approach

راجعنا `_data/fetch_profiles/pp.json`، `docs/fetch/pp.md`، مدخل `pp` في `_data/authorities.json`، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، و`_data/feeds.json`، وحالات `_data/inspection_state.json` / `_data/authority_probe.json` / `_data/coverage.json` / `_data/sweep_log.json`، وفحص المجمّعات `_data/bawadir_window.json` / `_data/arbiter_items.json` / `_data/watch_state.json`. وفُحصت السكربتات: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، إضافة إلى `probe_authorities.py`، `bawadir_probe.py`، `harvest_arbiter.py`، `watch_indexes.py`، و`verify_tos_profile.py`. جرى التحقق الحي عبر `curl` وPython دون `-k` (TLS تحقق بنجاح: `ssl_verify_result=0`). لم يُعدَّل أي سكربت أو بروفايل.

**جرد المصادر والـendpoints الحية:**

- **`_data/fetch_profiles/pp.json` (استراتيجية `html-listing`) — `fetch_urls`:** عنوان حي واحد فقط `https://www.pp.gov.sa/` (`kind=listing`، `headers=[]`، لا ترويسات مخصصة). `discovered.circular_urls` و`discovered.feeds` فارغان.
- **`_data/authorities.json`:** `pp` بطريقة `manual` وإدراج `https://www.pp.gov.sa/` (نفس رابط البروفايل). النطاق المجرد `https://pp.gov.sa/` يعيد نفس الصفحة الثابتة (200، 50,218 bytes) لكن لا يستخدمه أي سكربت.
- **`_data/feeds.json`:** لا يوجد أي مدخل `pp`.
- **السكربتات المشتركة:** `inspect_websites.py` يقرأ `fetch_urls` (مسار واحد) ويجلب الصفحة الرئيسية ثم لا يتبع روابط داخلية لأن بطاقات الصفحة كلها `href="#"`؛ `verify_site_profile.py --live` يجلب نفس المسار؛ `probe_authorities.py` يجلب الإدراج؛ `monitor.py`/`ci.sh` يشغّلان `inspect_websites.py` دوريًا؛ `coverage_audit.py` يعامل `pp` كفحص يدوي `auth:pp` ولا يجلب الموقع؛ `common.py` هو طبقة HTTP (curl مع UA/ترويسات وكاش).
- **غير موجود/غير مستخدم:** لا خلاصات RSS/Atom (`rss.xml`، `/rss`، `/feed`، `/ar/rss.xml` كلها 404)، لا `sitemap.xml` ولا `sitemap_index.xml` (404)، لا JSON API (`/jsonapi`، `/api`، `/ar/rest`، `/ar/graphql` 404)، لا SharePoint `_api`، لا Next.js `_next/data`، لا Strapi، لا search proxy، ولا PDF يُجلب آليًا. كل مسارات الأقسام (/news، /pronews، /prosecution-education، /documents-library، /knowledge، /gallery، /faq، /events) ونسخ `/ar/...` تعيد 404 (743 bytes) و`/ar/` يعيد 403 (760 bytes)، و`/ar/news/4711` و`/sites/default/files/2019-12/employee_rules_1438.pdf` يعيدان 404.
- **المجمّعات:** `pp` غير موجود في `_data/arbiter_items.json` ولا `_data/watch_state.json` (rufof)، لكنه يظهر في `_data/bawadir_window.json` بـ**14 عنصرًا** `regulator=pp` (كلها `PP · Press Release`، تواريخ 2026-09-22..2026-10-21، مصادرها `https://pp.gov.sa/ar/news/4698`..`4711`)، لذا يشمله مكوّن مجمّع `bawadir_probe.py` كمسألة GLOBAL/SHARED فقط.
- **الأرشيف:** لا توجد أي عناصر `pp`/`pp.gov.sa` في `_data/circulars.json` أو `_data/manual_items.json` أو `_data/arbiter_items.json`، ولا مجلد `assets` ولا ملفات PDF/HTML محلية؛ لا إعادة استضافة حالية.

## Robots.txt

**الفحص الحي (2026-12-26):** `https://www.pp.gov.sa/robots.txt` و`https://pp.gov.sa/robots.txt` يعيدان **HTTP 404** بنوع `text/html` وحجم **743 bytes** (صفحة 404 من Drupal: `<title>404 Not Found</title>`). جُرّب `common.UA` (Chrome/122) و`curl/8.5.0` و`t3meem-archive/1.0 (+https://github.com/t3meem)` — كلها 404/743. كذلك `sitemap.xml` و`sitemap_index.xml` يعيدان 404.

- **وفق RFC 9309:** استجابة 4xx تعني أن ملف robots غير متاح (`unavailable`) فلا توجد قواعد `Disallow` ولا `Allow` ولا `Crawl-delay`. المسار المستخدم الوحيد `https://www.pp.gov.sa/` (path `/`) غير محظور. **لا يوجد أي مسار Disallowed.**
- **Crawl-delay:** غير معلن (`null`)؛ لا يمكن قراءته من ملف غير موجود.
- **TLS:** `https://www.pp.gov.sa/` يتحقق دون `-k` (`ssl_verify_result=0`، `Server: Apache`، `content-length: 50218`). ملاحظة: طلب `HEAD` يعيد `HTTP/2 400` بينما `GET` يعيد `200`؛ السكربتات تستخدم GET.
- **حالة المكوّنات:** `robots = allowed` لكل مكوّنات `www.pp.gov.sa` (لأن 404 = بلا قيود والمسار المستخدم مسموح).

## Terms of Service

- **الشروط الحالية غير منشورة/مكسورة الرابط:** تذييل الصفحة الرئيسية الحية يحتوي `<li><a href="#">الشروط والأحكام</a></li>` (href=`#`) مع رابط سياسة الخصوصية العامل. كل مسارات الشروط الحية تعيد **404 (743 bytes)**: `/ar/terms-of-use`، `/terms-of-use`، `/terms`، `/ar/terms`، `/terms-and-conditions`، `/ar/terms-and-conditions`، `/usage-policy`، `/ar/usage-policy`، `/disclaimer`، `/copyright`، `/open-data`، `/ar/open-data`، `/ar/` (403).
- **سياسة الخصوصية الحية:** `https://www.pp.gov.sa/privacy-policy` تعيد HTTP 200 (`text/html`، 70,382 bytes) و`/ar/privacy-policy/` تعيد 200 (70,505 bytes). هي سياسة بيانات شخصية فقط؛ لا تذكر scraping/crawling/bots/data mining ولا حقوق نشر المحتوى أو إعادة النشر، وتقول: «إن استخدامك لخدمات النيابة العامة يعني اطلاعك وموافقتك على سياسة الخصوصية، على ما نص عليه، وما يتم عليه من تعديلات» (آخر تحديث 15/5/1445هـ).
- **النسخة الرسمية المؤرشفة للشروط:** `https://web.archive.org/web/20211028113146id_/http://pp.gov.sa/ar/terms-of-use` (Wayback 2021-10-28، HTTP 200، 12,897 bytes، صفحة «الشروط والأحكام»). النصوص الحرفية المهمة:
  - البند 2 (القيود على الاستخدام): «استخدام أية وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لبوابة النيابة العامة.» و«القيام بأي إجراء يفرض حملاً غير معقول أو كبير أو بصورة غير مناسبة على البنية التحتية لبوابة النيابة العامة.»
  - البند 3 (الروابط إلى بوابتنا): «باستثناء ما هو وارد أدناه، يمنع نقل أو نسخ أي من محتويات بوابة النيابة العامة أو إنشاء أية روابط إلكترونية خاصة بها أو عرض أي منها في إطار. يمكن وضع روابط خاصة ببوابة النيابة العامة في أية مواقع أخرى لا تتعارض في أهدافها وتوجهها العام مع أهداف وسياسات وأطر عمل البوابة الإلكترونية للنيابة العامة.»
  - البند 10 (حقوق الملكية): «وبما أن أحد الأهداف الرئيسية للبوابة يتمثل في زيادة الوعي وإثراء الثقافة لمستخدمي البوابة وزوارها، فيسمح فقط للمستخدم الشخصي وللاستخدام غير الربحي بالاستفادة من محتوى البوابة وأية معلومات منشورة عليها مع ضرورة الإشارة إلى أن بوابة النيابة العامة هي مصدر ذلك المحتوى وتلك المعلومات. وعلى الجانب الآخر فلا يجوز بأي شكل من الأشكال بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو استنساخ أو إعادة طبع أو تحميل أو إعلان أو نقل أو توزيع أو العرض بصورة علنية أو تحرير أو إنشاء أعمال مشتقة من أي مواد أو محتويات من هذه البوابة للجمهور أو لأغراض تجارية دون الحصول على الموافقة الخطية المسبقة من النيابة العامة بالمملكة العربية السعودية. ويمنع منعا باتا أي تعديل لأي من محتويات البوابة.»
- **الخلاصة:** لا يوجد منع صريح بكلمات scraping/crawling/bots/data mining، لكن النسخة المؤرشفة تسمح فقط بالاستخدام الشخصي غير الربحي مع الإسناد، وتمنع النسخ/إعادة النشر/التوزيع العلني أو التجاري والتعديل دون موافقة خطية مسبقة، وتمنع الإجراءات التي تفرض حملًا غير معقول. سريان نسخة 2021 على الموقع الحالي (تذييل 2024) غير مؤكد لأن صفحة الشروط الحالية مفقودة/404. هذا يجعل الحكم `conditional` مع وجوب الحذر وعدم إعادة نشر المحتوى.

## Findings

1. **جرد كامل:** `www.pp.gov.sa` هو المضيف الوحيد المستخدم فعليًا بمسار واحد `https://www.pp.gov.sa/` (نفسه في البروفايل والإدراج)؛ `pp.gov.sa` اسم مستعار يعيد نفس الصفحة لكن غير مستخدم؛ `_data/feeds.json` بلا `pp`؛ لا RSS/Atom/sitemap/API/SharePoint/Next/Strapi/search proxy/PDF؛ جميع الأقسام التفصيلية 404.
2. **robots.txt = 404 بلا قواعد:** على `www.pp.gov.sa` و`pp.gov.sa` لجميع الوكلاء المجرّبة (HTTP 404 text/html 743 bytes)، لا Disallow ولا Crawl-delay؛ وفق RFC 9309 (4xx = unavailable) المسار المستخدم `/` مسموح ولا يوجد أي مسار Disallowed.
3. **الشروط الحالية مفقودة:** رابط «الشروط والأحكام» في التذييل `href="#"` وكل مسارات الشروط 404؛ سياسة الخصوصية الحية (200، 70,505 bytes) للبيانات الشخصية فقط ولا تمنع الحصد؛ النسخة الرسمية المؤرشفة (2021-10-28) تحصر الاستفادة في الاستخدام الشخصي غير الربحي مع الإسناد، وتمنع النسخ/إعادة النشر/التوزيع العلني أو التجاري والتعديل دون موافقة خطية مسبقة، وتمنع الحمل غير المعقول؛ لا تذكر scraping/crawling صراحةً.
4. **سلوك الجالب:** `common.py` يستخدم UA متصفح Chrome/122 مزيفًا مع `BROWSER_HEADERS`؛ لكن وكيلًا وصفيًا `t3meem-archive/1.0` يعيد 200 (50,218 bytes) للصفحة الرئيسية فلا حاجة للانتحال. لا CAPTCHA/login/paywall/WAF bypass ولا نقاط داخلية غير موثقة. TLS متحقق (`ssl_verify_result=0`) و`-k` غير مستخدم، لكن `insecure_fallback=True` (curl -k) افتراضي. لا يوجد فحص برمجي لـrobots.txt أو Crawl-delay في `common.py` أو `inspect_websites.py` أو `verify_site_profile.py` أو `probe_authorities.py`.
5. **الوتيرة:** منخفضة ومهذوبة — مصدر واحد (~50KB) بطلب GET واحد لكل دورة فحص، كاش 900s، `retries=1`، `timeout` 20–35s، بلا تنزيل PDF أو تتبع روابط أو طلبات API؛ `monitor.py` يوزّع 12 خيطًا على الجهات لا على طلبات pp؛ `coverage_audit.py` لا يجلب الموقع.
6. **حقوق النشر/الإسناد:** الأرشيف خالٍ تمامًا من عناصر pp (0 عناصر/أصول) والبروفايل link-only/بيانات وصفية؛ لا إعادة استضافة حالية. أي نشر مستقبلي لـPDF/HTML/نصوص كاملة يجب أن يلتزم بالشروط المؤرشفة (إذن كتابي مسبق، عدم التعديل، إسناد «النيابة العامة — pp.gov.sa»، استخدام غير ربحي/شخصي).
7. **المجمّعات (GLOBAL/SHARED):** `pp` يظهر في `_data/bawadir_window.json` بـ14 عنصر Press Release. شروط Bawadir `https://bawadir.io/en/terms` (HTTP 200، 23,919 bytes) §8 تمنع صراحةً: «(a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; ...». `bawadir_probe.py` يزحف آليًا بـ8 خيوط ويحفظ اللقطة في المستودع ⇒ خرق §8(b) و§8(a). هذا لا يحدد حكم `pp` لوجود جالب رسمي مباشر، ولا توجد عناصر pp في arbiter/rufof.
8. **التحقق الحي للبروفايل:** `verify_site_profile.py --repo . --id pp --live` أعاد `proven=true` (`http=200`، `bytes=50218`، `tls_insecure=false`، `candidates=0`، `feeds=0`)، و`inspection_state.json` (2026-12-22) يسجل `status=ok` بحجم 50,218 bytes و`circular_links=0`، و`authority_probe.json` يسجل `ok=true` و`pdf_links=0` — كلها متسقة مع عدم وجود محتوى تعاميم حاليًا.

## Verdict

**conditional** لـ **pp** — لا يوجد مسار مستخدم محظور في robots (robots.txt يعيد 404 بلا قواعد ولا Crawl-delay وفق RFC 9309، والمسار الوحيد `/` مسموح)، ولا يوجد منع تعاقدي صريح للحصد الآلي في الشروط المتاحة، والأرشيف الحالي link-only/خالٍ من أي عناصر pp ولا يعيد نشر PDF/HTML. لكن الحكم ليس `compliant` بسبب: (أ) صفحة الشروط الحالية غير منشورة (رابط التذييل `href="#"` و`/ar/terms-of-use` 404) والنسخة الرسمية المؤرشفة (2021) تمنع النسخ/إعادة النشر/التوزيع العلني أو التجاري والتعديل دون موافقة خطية مسبقة وتشترط الاستخدام الشخصي غير الربحي والإسناد؛ (ب) `common.UA` متصفح Chrome/122 مزيف رغم نجاح وكيل وصفي؛ (ج) غياب فحص robots/Crawl-delay برمجيًا وسقوط TLS اختياري إلى `-k` رغم تحقق TLS؛ (د) مخالفة GLOBAL/SHARED مستقلة في مجمّع بوادر. لا يوجد فعل مخالف قائم يوجب `noncompliant` (لا مسار Disallowed ولا منع صريح للحصد ولا إعادة نشر حالية).

## Required changes / Mitigations

**تغييرات مطلوبة:**

- **إبقاء الأرشيف link-only/بيانات وصفية:** عدم تنزيل/إعادة نشر PDF/HTML/نصوص كاملة للنيابة العامة علنًا أو تجاريًا دون موافقة خطية مسبقة؛ أي استخدام مستقبلي يلتزم بالاستخدام الشخصي غير الربحي، الإسناد الواضح «النيابة العامة — pp.gov.sa»، وعدم التعديل أو الإيحاء برعاية رسمية.
- **UA وصفي صادق:** استبدال `common.UA` المزيف Chrome/122 (أو أي ترويسات متصفح) بـ`t3meem-archive/1.0 (+contact/URL)`؛ الفحص الحي أثبت أن الوكيل الوصفي يعيد 200 (50,218 bytes) للصفحة الرئيسية.
- **فحص robots/Crawl-delay برمجيًا:** قراءة `robots.txt` وتطبيق RFC 9309 (مطابقة UA + longest-match) وCrawl-delay في `common.fetch_page` قبل كل طلب، ومعاملة 404 كـunavailable/بلا قواعد وتسجيلها، وتعميمها على `inspect_websites.py` و`verify_site_profile.py` و`probe_authorities.py`.
- **تقييد `insecure_fallback`:** جعل `curl -k` قرارًا صريحًا مسجلًا لكل مضيف بدل السقوط الصامت؛ TLS هنا متحقق (`ssl_verify_result=0`) فلا حاجة لـ`-k`.
- **متابعة الشروط الحالية يدويًا:** رابط «الشروط والأحكام» `href="#"` و`/ar/terms-of-use` 404؛ توثيق/طلب نسخة حالية أو إذن قبل أي توسيع للحصد خارج الصفحة الرئيسية.
- **GLOBAL/SHARED (مجمّع bawadir):** إيقاف `bawadir_probe.py` أو الحصول على إذن كتابي من Bawadir قبل أي زحف آلي، والامتناع عن نسخ/إعادة نشر اللقطة خارج الاستخدام الداخلي وفق §8(a)/(b)، وعدم استخدامها كمصدر رسمي لـpp.

**تخفيفات حالية:**

- الوتيرة منخفضة جدًا: مصدر واحد (~50KB) بطلب GET واحد لكل دورة، كاش 900s، `retries=1`، `timeout` 20–35s، بلا PDF/API/تتبع روابط.
- الأرشيف خالٍ من أي عناصر/أصول pp (link-only/metadata فقط)، ولا إعادة استضافة حالية.
- TLS متحقق دون `-k`، ولا CAPTCHA/login/paywall/WAF bypass ولا نقاط داخلية غير موثقة.
- UA وصفي `t3meem-archive/1.0` يعمل حيًا (200، 50,218 bytes) فيمكن إزالة الانتحال دون فقدان الوصول.
- robots.txt 404 بلا قواعد ولا Crawl-delay والمسار المستخدم `/` غير محظور.
- `coverage_audit.py` يعامل `pp` كفحص يدوي بلا جلب شبكي؛ `monitor.py` خفيف على pp.

## Evidence quotes

```text
# https://www.pp.gov.sa/robots.txt (live 2026-12-26)
HTTP/2 404
Content-Type: text/html
743 bytes
<html> <head> <base href="/error_path/"> <title>404 Not Found</title> </head> <body> <h1>Not Found</h1> ...
# وكذلك https://pp.gov.sa/robots.txt وhttps://www.pp.gov.sa/sitemap.xml وsitemap_index.xml
# مع common.UA (Chrome/122) وcurl/8.5.0 وt3meem-archive/1.0 — كلها 404/743.
# RFC 9309: 4xx = unavailable => لا قواعد Disallow ولا Crawl-delay؛ المسار المستخدم "/" مسموح.
```

```text
# https://www.pp.gov.sa/ (live 2026-12-26)
HTTP/2 200
content-type: text/html
content-length: 50218
server: Apache
ssl_verify_result=0
<meta content="pp" name="generator"/>
<meta content="index, follow" name="robots"/>
# footer:
<li><a href="https://www.pp.gov.sa/privacy-policy" target="_blank">سياسة الخصوصية</a></li>
<li><a href="#">الشروط والأحكام</a></li>
...
Copyright © 2024 Public Prosecution
# descriptive UA t3meem-archive/1.0 -> HTTP 200 50218 bytes text/html
# verify_site_profile.py --repo . --id pp --live -> proven=true http=200 bytes=50218 tls_insecure=false candidates=0 feeds=0
```

```text
# https://www.pp.gov.sa/ar/terms-of-use (live 2026-12-26)
HTTP 404 text/html 743 bytes — <title>404 Not Found</title>
# وكذلك /terms-of-use و/terms و/ar/terms و/terms-and-conditions و/usage-policy و/disclaimer و/copyright و/open-data كلها 404
# https://www.pp.gov.sa/privacy-policy -> HTTP 200 text/html 70,382 bytes (/ar/privacy-policy/ 200 70,505 bytes)
# سياسة خصوصية للبيانات الشخصية فقط، لا تذكر scraping/crawling/bots ولا حقوق النشر.
```

```text
# https://web.archive.org/web/20211028113146id_/http://pp.gov.sa/ar/terms-of-use
# Wayback 20211028113146 (آخر لقطة 2021-10-28) — HTTP 200، 12,897 bytes
2. القيود على الاستخدام ... استخدام أية وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح
لبوابة النيابة العامة. القيام بأي إجراء يفرض حملاً غير معقول أو كبير أو بصورة غير مناسبة على البنية التحتية
لبوابة النيابة العامة.

3. الروابط إلى بوابتنا ... باستثناء ما هو وارد أدناه، يمنع نقل أو نسخ أي من محتويات بوابة النيابة العامة
أو إنشاء أية روابط إلكترونية خاصة بها أو عرض أي منها في إطار. يمكن وضع روابط خاصة ببوابة النيابة العامة
في أية مواقع أخرى لا تتعارض في أهدافها وتوجهها العام مع أهداف وسياسات وأطر عمل البوابة الإلكترونية للنيابة العامة.

10. حقوق الملكية ... فيسمح فقط للمستخدم الشخصي وللاستخدام غير الربحي بالاستفادة من محتوى البوابة وأية
معلومات منشورة عليها مع ضرورة الإشارة إلى أن بوابة النيابة العامة هي مصدر ذلك المحتوى وتلك المعلومات.
وعلى الجانب الآخر فلا يجوز بأي شكل من الأشكال بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو استنساخ أو إعادة
طبع أو تحميل أو إعلان أو نقل أو توزيع أو العرض بصورة علنية أو تحرير أو إنشاء أعمال مشتقة من أي مواد أو
محتويات من هذه البوابة للجمهور أو لأغراض تجارية دون الحصول على الموافقة الخطية المسبقة من النيابة العامة
بالمملكة العربية السعودية. ويمنع منعا باتا أي تعديل لأي من محتويات البوابة.
# لا يوجد ذكر scraping/crawling/bots/data mining صراحةً.
```

```text
# Scraper code / profile behaviour
_data/fetch_profiles/pp.json: fetch_urls = [{"url": "https://www.pp.gov.sa/", "kind": "listing", "headers": []}]
_data/authorities.json: {"id": "pp", "name": "النيابة العامة", "method": "manual", "listing": "https://www.pp.gov.sa/"}
_data/feeds.json: لا يوجد pp
common.py: UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36'
common.py: BROWSER_HEADERS = ['Accept-Language: ar,en;q=0.9', 'Upgrade-Insecure-Requests: 1']
common.py: fetch_page(... insecure_fallback: bool = True, retries: int = 1)  # لا robots/Crawl-delay
# لا CAPTCHA/login/paywall/WAF bypass ولا SharePoint/_api/Next/Strapi/search proxy.
# inspection_state.json 2026-12-22: status=ok http_status=200 bytes=50218 title="| النيابة العامة" circular_links=0
# authority_probe.json: ok=true size=50218 pdf_links=0 candidates=[]
# sweep_log.json 2026-12-21: found=[] notes="لا تعاميم داخل النافذة."
# الأرشيف: 0 عناصر pp في circulars.json / manual_items.json / arbiter_items.json ولا أصول PDF/HTML.
```

```text
# https://bawadir.io/en/terms (HTTP 200 text/html 23,919 bytes, live 2026-12-26)
8. Acceptable use You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content
other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the
Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any
access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.

# https://bawadir.io/robots.txt (HTTP 200 text/plain 4,099 bytes)
User-agent: *
Allow: /
Disallow: /api/
Disallow: /en/signin
...
Disallow: /en/browse?
Disallow: /*?*partial=
Disallow: /*?*count=
# /en/regulators/pp?from=2026-09-21&to=2026-12-22&sort=newest غير محظور في robots لكن شروط §8 تمنع الزحف الآلي.
# _data/bawadir_window.json: 14 items regulator=pp (PP · Press Release, 2026-09-22..2026-10-21,
# sources https://pp.gov.sa/ar/news/4698..4711). GLOBAL/SHARED لا يحدد حكم pp.
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id pp
```
