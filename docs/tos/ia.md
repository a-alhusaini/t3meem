# ToS & robots audit — ia (هيئة التأمين)

- **id:** `ia`
- **authority:** هيئة التأمين (Insurance Authority)
- **listing:** https://www.ia.gov.sa/Regulations
- **audited:** 2026-12-26
- **verdict:** **noncompliant** (official Terms expressly prohibit web scraping / text or data mining; direct scraper and inspection actively scrape ia.gov.sa)

## Approach

راجعنا `_data/fetch_profiles/ia.json`، `docs/fetch/ia.md`، مدخل `ia` في `_data/authorities.json`، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، `_data/feeds.json` (لا مدخل لـ ia)، وجميع السكربتات ذات الصلة: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، `harvest_ia.py`، `auto_ingest.py`، `probe_authorities.py`، ومكوّنات المجمّعات (`watch_indexes.py`، `bawadir_probe.py`) مع فحص `_data/bawadir_window.json` و`_data/watch_state.json` و`_data/inspection_state.json` و`_data/circulars.json`/`_data/manual_items.json`. أُجري الفحص الحي عبر `curl` وPython على robots.txt والشروط والخصوصية وصفحة اللوائح وملف PDF عيّنة وsitemap والـ HTML المؤرشف.

**جرد المصادر المستخدمة فعليًا:**
- `www.ia.gov.sa` — البروفايل الرسمي (html-section): `https://www.ia.gov.sa/Regulations` (يتحول إلى `/ar/Regulations`)، والمسار البديل `https://www.ia.gov.sa/ar/regulations-and-licenses/regulations`، وصفحة اللوائح `https://www.ia.gov.sa/ar/Regulations` (GET ثم POST postback لتبويب «التعاميم» categoryid=3). كلها تعيد HTTP 200 (`/ar/Regulations` 167,121 bytes؛ البديل 167,330 bytes).
- `www.ia.gov.sa` — روابط PDF تحت `https://www.ia.gov.sa/Regulations/<العنوان>.pdf` (عيّنة HTTP 200 `application/pdf` 102,858 bytes؛ 18 رابط PDF في صفحة اللوائح). لا ينزّل أي سكربت PDFs تلقائيًا (`EXCLUDE_EXT`)، و`harvest_ia.py` يحفظ العنوان/التاريخ/الرابط فقط.
- `rds.ia.gov.sa` — مضيف فرعي يُكتشف ويُجلب آليًا في `inspect_websites.py` (صفحة discovered `https://rds.ia.gov.sa/ar`، HTTP 200، 461 bytes، SPA بلا روابط/تعاميم).
- لا خلاصة RSS/Atom: لا مدخل لـ ia في `_data/feeds.json`، و`discovered.feeds=[]`، و`harvest_feeds.py` لا يمسّ ia. `sitemap.xml` يعيد 200 (48,510 bytes، 118 رابطًا ثابتًا) ويتضمن صفحات الشروط والخصوصية فقط ولا يتضمن التعاميم.
- `www.saudiexchange.sa` — مصدر (source) للعنصر المؤرشف يدويًا `ia-reinsurance-cession` فقط؛ لا سكربت يزحف إليه. `robots.txt` يعيد HTTP 403 (Akamai Access Denied، 388 bytes).
- `rufof.com` (مجمّع مشترك، GLOBAL/SHARED) — `watch_indexes.py` يسحب فهرس جهة ia (`/التعاميم/الجهات/هيئة التأمين`، HTTP 200، 441,975 bytes؛ خط أساس 450 عنصرًا في `watch_state.json`).
- `bawadir.io` (مجمّع مشترك، GLOBAL/SHARED) — `bawadir_probe.py` يسحب `/en/regulators` و`/en/regulators/ia?...` (HTTP 200، 31,318 bytes)؛ `_data/bawadir_window.json` يضم 8 عناصر `regulator=ia` يقرأها `coverage_audit.py`.
- `arbiter.sa` غير مستخدم لـ ia (لا عنصر لـ ia في `_data/arbiter_items.json`).
- مرشحات pre-scan: `https://www.ia.gov.sa/ar/privacy-policy` و`/ar/Privacy-Policy` يعيدان HTTP 200 («سياسة الخصوصية»)، و`/ar/terms` و`/en/terms` هما صفحتا الشروط الرسميتان. `https://open.data.gov.sa/ar/home` يعيد 200 لكنه هيكل SPA عام (1,245 bytes) وليس شروط هيئة التأمين ولا يستخدمه أي سكربت.

## Robots.txt

`https://www.ia.gov.sa/robots.txt` يعيد **HTTP 200** (`text/plain`، 69 bytes):

```text
User-agent: *
Allow: /

Sitemap: https://www.ia.gov.sa/sitemap.xml
```

- **Crawl-delay:** لا يوجد (null).
- **تقييم RFC 9309:** `Allow: /` يسمح بكل المسارات المستخدمة على www.ia.gov.sa — `/Regulations` (redirect)، `/ar/Regulations` (GET/POST postback)، `/ar/regulations-and-licenses/regulations`، وملفات PDF تحت `/Regulations/`. لا توجد أي قاعدة `Disallow`. ينطبق ذلك على UA المزيف Chrome/122 في `common.py` و`harvest_ia.py` وترويسات البروفايل لأنه يطابق `User-agent: *`.
- `https://rds.ia.gov.sa/robots.txt` يعيد **HTTP 200** لكن `Content-Type: text/html` (921 bytes) ويعيد صفحة SPA («نظام الوثائق التنظيمية | Regulatory Documents») بلا أي توجيهات `User-agent`/`Disallow` — ليس robots.txt صالحًا وفق RFC 9309، فلا قواعد تمنع `/ar` ولا Crawl-delay. يُذكر كمضيف فرعي مكتشف في `inspect_websites.py`.
- `https://www.saudiexchange.sa/robots.txt` يعيد **HTTP 403** (Access Denied، 388 bytes) — غير متاح/محجوب. لا سكربت يجلبه؛ هو مجرد source للعنصر اليدوي، والملاحظة تقر أن الرابط الرسمي يحجب الوصول الآلي.

**النتيجة:** لا يوجد أي مسار في الاستخدام محظور بـ robots.txt؛ لكن ذلك لا ينفي مخالفة الشروط.

## Terms of Service

الشروط الرسمية موجودة حية ومرتبطة من تذييل الموقع ومدرجة في sitemap.xml:

- **`https://www.ia.gov.sa/ar/terms`** — HTTP 200، 145,796 bytes، العنوان **«الشروط والأحكام»**، آخر تعديل 02/05/2025.
- **`https://www.ia.gov.sa/en/terms`** — HTTP 200، 138,368 bytes، العنوان **«Terms and Conditions»**، آخر تعديل 02/05/2025.
- **`https://www.ia.gov.sa/ar/privacy-policy`** و`/ar/Privacy-Policy` — HTTP 200 (162,953/162,952 bytes)، «سياسة الخصوصية»؛ تنص 1.3 على أن استخدام الموقع موافقة صريحة على السياسة. لا تمنع الحصد صراحةً.
- **`https://www.ia.gov.sa/en/privacy-policy`** — HTTP 200، 145,905 bytes.

**بند منع الحصد الصريح (شروط الاستخدام):**

> «أنّك لن تقوم بإجراء أو تسهل أو تسمح بأي تنقيب عن النصوص أو البيانات أو استخراج الويب فيما يتعلق بالموقع أو أي خدمات تقدم عبره.»

> "Not to conduct, facilitate, authorise or permit any text or data mining or web scraping in relation to our site or any services provided via, or in relation to, the website."

**بند حقوق النشر:** يقصر الاستخدام حصراً على الإشارة إلى الموقع، ترجمة ملخصات موجزة بشرط ذكر المصدر، ونسخ/تحميل/طباعة نسخ ورقية للاستخدام الشخصي أو في حدود منشأة المستخدم، مع منع الاستخدام التجاري بلا ترخيص ومنع التعديل والالتزام بالإقرار بمؤلفي المحتوى؛ وعند انتهاك الشروط «يترتب عليك - وعلى الفور - إتلاف أي مواد قمت بتحميلها أو طباعتها من الموقع».

**شروط المجمّعات (GLOBAL/SHARED):**
- `https://rufof.com/الشروط-والأحكام` (HTTP 200، 97,877 bytes، آخر تحديث 1 أكتوبر 2026): البند 6 يمنع «سحب المحتوى آليًا (Scraping) أو نسخه بالجملة بأي وسيلة، أو إعادة نشره أو بيعه...» ويحظر تجاوز حدود الاستعمال؛ البند 7 يحمي ترتيب المحتوى وفهرسته؛ البند 10 يجيز الإيقاف الفوري عند السحب الآلي.
- `https://bawadir.io/en/terms` (HTTP 200، 23,919 bytes، Effective 29 August 2026): البند 8 «Acceptable use» يمنع `scrape, crawl, or use any robot or automated means to access the Service` (8b) والنسخ/إعادة النشر/التوزيع خارج الاستخدام الداخلي (8a).

## Findings

1. **مخالفة صريحة ونشطة للشروط:** `harvest_ia.py` يجلب صفحة اللوائح ثم يعيد إرسال حقول ASP.NET المخفية ويرسل POST postback لتبويب «التعاميم» ويترقى 33 صفحة (293 تعميمًا حسب `docs/fetch/ia.md`)؛ و`common.py`/`inspect_websites.py`/`probe_authorities.py`/`verify_site_profile.py` تجلب الصفحات آليًا. كل ذلك يقع مباشرةً تحت منع «أي تنقيب عن النصوص أو البيانات أو استخراج الويب» / «any text or data mining or web scraping».
2. **التشغيل الآلي المتكرر:** `monitor.py` (الخطوة 7) يشغّل `harvest_ia.py --pages 1` كل دورة، و`auto_ingest.py --source ia` يستدعيه أيضًا، و`ci.sh` يشغّل `monitor.py`؛ لذلك الطلبات تتكرر آليًا دون أي مراجعة أو فحص للشروط.
3. **robots.txt مسموح لكن بلا تطبيق برمجي:** `www.ia.gov.sa/robots.txt` فيه `Allow: /` فقط بلا Crawl-delay؛ لا `common.py` ولا `harvest_ia.py` يقرأ robots.txt أو يطبق أي تأخير. `rds.ia.gov.sa/robots.txt` يعيد صفحة SPA HTML 200 بلا توجيهات.
4. **User-Agent مزيف:** `common.UA` و`harvest_ia.py` وترويسات البروفايل تستخدم Chrome/122 (`Mozilla/5.0 ... Chrome/122.0 Safari/537.36`) وهو غير وصفي ولا يذكر t3meem.
5. **TLS/حجب:** `common.fetch_page` فيه fallback إلى `curl -k` عند أخطاء الشهادات، لكنه لم يُستخدم لـ ia (`tls_insecure=false` في `inspection_state.json`؛ TLS العادي ناجح). لا بوابات CAPTCHA/login/paywall/WAF bypass ولا ترويسات خفية. `harvest_ia.py` يستخدم curl عاديًا بلا `-k`.
6. **إعادة النشر/الإسناد:** الأرشيف لا يعيد استضافة PDFs لهيئة التأمين؛ يحفظ العنوان/التاريخ/رابط PDF مع source رسمي وentity «هيئة التأمين». لكن العنصر اليدوي `ia-reinsurance-cession` يعرض علنًا `assets/html/ia-reinsurance-cession.html` بحجم **548,100 bytes** — نسخة HTML كاملة من موقع «أرقام» (تغطية صحفية) بينما source المعلن هو رابط تداول السعودية (saudiexchange.sa) الذي يعيد robots 403. إعادة نشر HTML كامل لطرف ثالث بلا إذن واضح + عدم تطابق الإسناد مخاطرة حقوق نشر/إسناد. لا سكربت حاول تجاوز حجب تداول.
7. **لا خلاصة RSS:** `_data/feeds.json` بلا مدخل ia؛ `harvest_feeds.py` لا يمسّ الموقع. `sitemap.xml` ثابت (118 رابطًا) بلا تعاميم.
8. **مخالفات مشتركة (GLOBAL/SHARED) لا تحدد الحكم:** `watch_indexes.py` يزحف آليًا إلى `rufof.com` بما فيه فهرس ia (450 عنصرًا في `watch_state.json`) مخالفًا البند 6/7/10 من شروط رفوف؛ و`bawadir_probe.py` يزحف آليًا إلى `bawadir.io` بما فيه `regulator=ia` (8 عناصر في `bawadir_window.json`) مخالفًا البند 8(b) من شروط بوادر. لا يوجد عنصر ia في `arbiter_items.json`.
9. **المعدل/الحجم:** `inspect_websites.py` يستخدم thread pool على مستوى الجهات مع معالجة متسلسلة للمصادر، كاش 900s، retries=1، ويمنع تنزيل PDFs؛ `harvest_ia.py` يحصد تسلسليًا لكن حتى 33 POST متتالية بلا فاصل زمني. الحجم منخفض نسبيًا لكنه ليس مبررًا لمخالفة الشروط الصريحة.

## Verdict

**noncompliant** — المسارات المستخدمة مسموحة في robots.txt، لكن شروط الاستخدام الرسمية لهيئة التأمين (`/ar/terms` و`/en/terms`) **تمنع صراحةً** أي `text or data mining or web scraping` / «أي تنقيب عن النصوص أو البيانات أو استخراج الويب»، والسكربت الرسمي `harvest_ia.py` وطبقة الفحص `common.py`/`inspect_websites.py` تمارسان الحصد الآلي الفعلي على `www.ia.gov.sa` (وتُشغَّل آليًا عبر `monitor.py`/`auto_ingest.py`). وجود منع صريح للزحف في الشروط وتنفيذه فعليًا يوجب `noncompliant` وفق قواعد التصنيف. وتُضاف مخالفات المجمّعات (رفوف/بوادر) كمسائل GLOBAL/SHARED منفصلة.

## Required changes / Mitigations

**مطلوب لإزالة عدم الامتثال:**
1. إيقاف الحصد الآلي لـ `ia.gov.sa` (`harvest_ia.py`، ونداءات `monitor.py` الخطوة 7 و`auto_ingest.py --source ia`) ما لم يُحصل على إذن كتابي صريح/ترخيص من هيئة التأمين يبيح ذلك، لأن الشروط تمنع web scraping/data mining؛ أو تعطيل مصدر ia في الدورة الآلية.
2. إضافة فحص `robots.txt` برمجيًا (RFC 9309) في `common.fetch_page` مع احترام `Disallow` و`Crawl-delay` قبل أي جلب.
3. استبدال User-Agent المزيف (Chrome/122) بمعرّف وصفي يذكر t3meem والغرض وجهة اتصال، وتقييد/تسجيل أي سقوط TLS `-k`.
4. عند أي إذن مستقبلي: تقليل الطلبات إلى أدنى حد مع فواصل زمنية واضحة، وعدم أتمتة POST postback/الترقيم الكامل إلا في حدود الإذن.
5. معالجة العنصر المؤرشف `ia-reinsurance-cession`: عدم إعادة نشر نسخة HTML الكاملة (~548KB) المأخوذة من «أرقام» دون إذن، وتصحيح الإسناد/المصدر أو تقليصها إلى مقتطف قصير ورابط رسمي؛ وعدم محاولة تجاوز حجب تداول (robots 403).
6. **GLOBAL/SHARED:** إيقاف `bawadir_probe.py` أو الحصول على إذن من bawadir.io وعدم النسخ/إعادة التوزيع خارج الاستخدام الداخلي؛ وإيقاف `watch_indexes.py` (سحب rufof.com) أو الحصول على إذن مكتوب من رفوف.

**تخفيفات (لم تُعدّل أي سكربتات في هذه المهمة):**
- الإبقاء على الإسناد الرسمي (`entity`+`source`) وعدم إعادة استضافة PDFs الأصلية للهيئة.
- إبقاء الكاش 900s وretries=1 وعدم تنزيل PDFs تلقائيًا، والاكتفاء بأقل طلبات ممكنة إن استمر أي فحص.
- مراقبة robots.txt والشروط دوريًا، وعدم إضافة مسارات/مضيفات جديدة دون تقييم RFC 9309.
- معالجة مخالفات رفوف/بوادر ضمن تدقيق المجمّعات المخصصة دون تعليق حكم ia عليها.

## Evidence quotes

```text
# https://www.ia.gov.sa/robots.txt (HTTP 200, text/plain, 69 bytes, no Crawl-delay)
User-agent: *
Allow: /

Sitemap: https://www.ia.gov.sa/sitemap.xml
```

```text
# https://rds.ia.gov.sa/robots.txt (HTTP 200, Content-Type: text/html, 921 bytes — SPA fallback, not valid robots)
<!doctype html><html lang="ar" dir="rtl"> ... <title>نظام الوثائق التنظيمية | Regulatory Documents</title>
```

```text
# https://www.ia.gov.sa/ar/terms (HTTP 200, 145,796 bytes, «الشروط والأحكام», آخر تعديل 02/05/2025)
أنّك لن تقوم بإجراء أو تسهل أو تسمح بأي تنقيب عن النصوص أو البيانات أو استخراج الويب فيما يتعلق بالموقع أو أي خدمات تقدم عبره.
```

```text
# https://www.ia.gov.sa/ar/terms — حقوق النشر
تعود ملكية حقوق النشر وحقوق الملكية الفكرية الأخرى فيما يتعلق بالموقع ومحتواه (بما في ذلك التصاميم والشعارات والرسوم) لنا... لذا لا يجوز لك استخدامها إلا للأغراض التالية حصراً:
- الإشارة إلى الموقع الإلكتروني الخاص بهيئة التأمين: www.ia.gov.sa
- عمل ترجمة ملخصات موجزة بشرط أن يذكر فيها المصدر.
- نسخ وتحميل وطباعة نسخ ورقية من المحتوى المنشور على الموقع وذلك للاستخدام الشخصي أو للاستخدام في حدود المنشأة التابع لها المستخدم، شريطة ألاَّ يكون استخدامك لأي جزء من المحتوى المنشور على موقعنا لأغراض تجارية دون الحصول على ترخيص منا للقيام بذلك. لا يكون لك الحق في تعديل النسخ الورقية أو الإلكترونية لأي مواد قمت بطباعتها أو تحميلها بأي طريقة كانت...
```

```text
# https://www.ia.gov.sa/en/terms (HTTP 200, 138,368 bytes, «Terms and Conditions», Last Modified 02/05/2025)
Not to conduct, facilitate, authorise or permit any text or data mining or web scraping in relation to our site or any services provided via, or in relation to, the website.
```

```text
# https://www.ia.gov.sa/en/terms — Copyrights
The copying, downloading and printing hard copy of the Website contents for personal use or for use within the user's organisation. Provided that you must not use any part of the content on our Website for commercial purposes without obtaining a licence to do so from us. You must not modify the paper or digital copies of any materials you have printed off or downloaded in any way.
```

```text
# https://www.ia.gov.sa/ar/privacy-policy (HTTP 200, 162,953 bytes)
ويُعد استخدام الموقع الإلكتروني والوسائل المختلفة الخاصة بهيئة التأمين ... موافقة صريحة على تطبيق ما جاء في سياسة الخصوصية لهيئة التأمين.
```

```text
# https://www.ia.gov.sa/ar/Regulations (HTTP 200, text/html 167,121 bytes)
18 رابط PDF، data-categoryid 1..4، «آخر تعديل: 07/12/2026»
# Sample PDF: https://www.ia.gov.sa/Regulations/...pdf (HTTP 200 application/pdf Content-Length: 102858)
```

```text
# https://www.ia.gov.sa/sitemap.xml (HTTP 200, text/xml, 48,510 bytes, 118 URLs)
<loc>https://www.ia.gov.sa/ar/terms</loc> ... <loc>https://www.ia.gov.sa/en/terms</loc>
```

```text
# https://www.saudiexchange.sa/robots.txt (HTTP 403, 388 bytes)
<H1>Access Denied</H1>
# assets/html/ia-reinsurance-cession.html (548,100 bytes full HTML snapshot from «أرقام», publicly republished; source in item = saudiexchange URL)
<title>الإعادة السعودية تعلن رفع الحد الأدنى لنسبة عرض أقساط إعادة التأمين في السوق المحلي وتتوقع زيادة الإيرادات</title>
```

```text
# https://rufof.com/الشروط-والأحكام (HTTP 200, 97,877 bytes, آخر تحديث 1 أكتوبر 2026) — GLOBAL/SHARED
6 . ما لا يجوز يلتزم المستخدم بعدم: سحب المحتوى آليًا (Scraping) أو نسخه بالجملة بأي وسيلة، أو إعادة نشره أو بيعه، أو بناء خدمة منافسة عليه، أو استعماله في تدريب نماذج الذكاء الاصطناعي.
# watch_indexes.py fetches ia agency index (HTTP 200, 441,975 bytes; 450 keys in _data/watch_state.json)
```

```text
# https://bawadir.io/en/terms (HTTP 200, 23,919 bytes, Effective 29 August 2026) — GLOBAL/SHARED
8. Acceptable use You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.
# _data/bawadir_window.json has 8 items regulator=ia; coverage_audit.py reads the snapshot
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id ia
```
