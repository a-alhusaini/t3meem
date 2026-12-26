# تدقيق الشروط وrobots — gdcd (المديرية العامة للدفاع المدني)

- **id:** `gdcd`
- **authority:** المديرية العامة للدفاع المدني (GDCD)
- **listing:** https://998.gov.sa/
- **audited:** 2026-12-26
- **verdict:** **conditional** (robots.txt يسمح بكل المسارات المستخدمة بلا Crawl-delay، ولا يوجد منع صريح للحصد الآلي، والأرشيف لا يعيد نشر أي محتوى gdcd حاليًا؛ لكن الشروط تقصر الموقع على الاستخدام الشخصي وتمنع اعتراض التشغيل/الحمل غير المعقول وتمنع صراحةً النسخ/النشر/التوزيع/العرض العلني/التعديل/الأعمال المشتقة للجمهور أو تجاريًا دون موافقة خطية مسبقة، مع UA متصفح مزيف وغياب فحص robots/Crawl-delay برمجيًا وخطر TLS -k العام)

## Approach

راجعنا `_data/fetch_profiles/gdcd.json`، `docs/fetch/gdcd.md`، مدخل `gdcd` في `_data/authorities.json`، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، `_data/feeds.json`، `_data/authority_probe.json`، `_data/inspection_state.json`، `_data/coverage.json`، `_data/sweep_log.json`، `_data/circulars.json`، `_data/manual_items.json`، `_data/arbiter_items.json`، `_data/bawadir_window.json`، `_data/watch_state.json`، وسكربتات `common.py` و`inspect_websites.py` و`verify_site_profile.py` و`monitor.py` و`coverage_audit.py` و`probe_authorities.py` و`bawadir_probe.py` و`harvest_feeds.py`/`sources.py`. جرى الفحص الحي بـ`curl` وPython (بـ`common.UA` Chrome/122 وبـUA البروفايل Chrome/120) دون `-k`. لم يُعدَّل أي سكربت أو بروفايل.

**جرد الروابط والـendpoints الحية للموقع:**

- **`_data/fetch_profiles/gdcd.json` → `fetch_urls` (4 مصادر):**
  - `https://998.gov.sa/ar/Page/civil_defense_lists_data/web/CivilDefenseLists/` — `section`، HTTP 200 HTML 72,092 بايت (`verify_site_profile --live`؛ 21,212 بايت مضغوطًا)، 77 رابطًا و28 رابط PDF ومرشح واحد.
  - `https://998.gov.sa/ar/Page/News/` — `section`، HTTP 200 HTML 119,002 بايت، 87 رابطًا ومرشحان (أحدهما `/ar/Page/News/2807/`) ورابطا PDF على `www.998.gov.sa/_files/...`.
  - `https://998.gov.sa/ar/Page/Safety-instructions/web//Safety/` — `section`، HTTP 200 HTML 63,251 بايت، 62 رابطًا و13 رابط PDF تحت `/Ar/Documents/` و`/Ar/Safety/Documents/new_editions/`.
  - `https://998.gov.sa/sitemap.xml` — `sitemap`، HTTP 200 `text/xml` 18,574 بايت، 100 عنصر `<loc>`، معلن في robots.txt ولا يحوي `/HajReadiness/`.
- **`discovered.circular_urls` (6 روابط مكتشفة/موثقة لا يجلبها السكربت آليًا):**
  - `https://998.gov.sa/Ar/CivilDefenseLists/Documents/2027/1.pdf` — يحوّل 302 إلى `/_files/Ar/CivilDefenseLists/Documents/2027/1.pdf/` ثم HTTP 200 `application/pdf` 484,265 بايت يبدأ `%PDF-1.7`.
  - `https://998.gov.sa/Ar/CivilDefenseLists/Documents/2027/لائحة النظر في مخالفات نظام ولوائح الدفاع المدني.pdf` (مُرمّز) — يحوّل 302 إلى `/_files/.../` ثم HTTP 200 `application/pdf` 1,000 بايت لكن المحتوى صفحة SharePoint «File Not Found» (`SharePointError` وتحويل لـ`10.16.19.61:8080`) وليس PDF؛ رابط معطوب يحتاج تصحيحًا/إزالة ولا يستدعيه سكربت.
  - `https://998.gov.sa/Ar/Documents/متطلبات السلامة للمعارض المؤقتة.pdf` (مُرمّز) — HTTP 200 `application/pdf` 319,723 بايت يبدأ `%PDF-1.7`.
  - `https://998.gov.sa/ar/Page/News/2763/` (63,783 بايت)، `/ar/Page/News/2755/` (62,103 بايت)، `/ar/Page/News/2807/` (65,436 بايت) — كلها HTTP 200 HTML.
- **روابط/مسارات أخرى مفحوصة:** `https://998.gov.sa/` (HTTP 200 HTML 123,034 بايت)، `/ar/Page/SiteMap` (استخرجه `probe_authorities.py` كـfeed hint وليس RSS/Atom)، النسخة الإنجليزية `/en/Page/News/` (200، 68,270 بايت) و`/en/page/civil_defense_lists_data/web/civildefenselists/` (200، 45,673 بايت)، والمسار القديم `/News/Page/News/2808/` المذكور كمصدر في لقطة بوادر (200، 55,021 بايت). مضيف `www.998.gov.sa` يظهر في روابط PDF داخل HTML ويحوّل robots.txt إلى `998.gov.sa`، لكنه ليس مضيف جلب في `fetch_urls` ولا تجلب السكربتات PDFs (`EXCLUDE_EXT`).
- **`_data/authorities.json`:** `gdcd` بطريقة `manual`، `listing=https://998.gov.sa/`، `bawadir_id=gdcd`، ملاحظة الإضافة من مقارنة سجل بوادر. `probe_authorities.py` يجلب الرئيسية فقط؛ `inspect_websites.py` (يُشغّله `monitor.py` و`ci.sh`) يستعمل مصادر البروفايل الأربعة؛ `verify_site_profile.py` يجلب الأربعة؛ `coverage_audit.py` لا يجلب الموقع بل يقرأ الحالة المحلية ولقطة بوادر.
- **لا خلاصات/APIs:** لا RSS/Atom ولا JSON API ولا SharePoint `_api` ولا Next.js `_next/data` ولا Strapi ولا search proxy ولا PDF تنزّلها السكربتات؛ `_data/feeds.json` (6 خلاصات) لا يحوي gdcd؛ روابط `_api` الداخلية في HTML تشير إلى `http://10.16.19.60:8080` / `10.16.19.61:8080` (شبكة داخلية) ولا يستدعيها أي سكربت.
- **المجمّعات:** gdcd يظهر في `_data/bawadir_window.json` بـ31 عنصرًا `regulator=gdcd` (كلها `GDCD · Press Release`، 2026-09-22..2026-12-20، ومصادرها كلها `https://998.gov.sa/News/Page/News/<id>/`) وفي `docs/COVERAGE.md` كفحص يدوي `auth:gdcd` مستند إلى اللقطة؛ لذا يُدرج مكوّن GLOBAL/SHARED لبوادر. gdcd غير موجود في `_data/arbiter_items.json` (0) ولا `_data/watch_state.json` (rufof، 0).
- **الأرشيف:** `_data/circulars.json` (50) و`_data/manual_items.json` (29) و`_data/arbiter_items.json` (21) بها 0 ذكر لـ`gdcd` أو `998.gov.sa`، ولا يوجد مجلد `assets`؛ `_data/inspection_state.json` يخزن هاشات/عناوين/روابط/مرشحين فقط (2) دون HTML كامل؛ `_data/coverage.json` يسجل `auth:gdcd` مرشحًا مستبعدًا واحدًا «لا تعاميم داخل النافذة» و0 مؤرشف.

## Robots.txt

- **`https://998.gov.sa/robots.txt` → HTTP 200 `text/plain; charset=utf-8`، 259 بايت (مع UA Chrome/122 وChrome/120):**

```text
User-agent: *
 
Allow: /js/*.js
Allow: /css/*.css
Allow: /lib/*
Allow: /themes/*
Allow: /images/*.png
Allow: /images/*.jpg
Allow: /images/*.svg
Allow: /images/*.webp
  

Sitemap: https://998.gov.sa/sitemap.xml
 
Disallow: /HajReadiness/
```

- **`https://www.998.gov.sa/robots.txt` → HTTP 200 `final=https://998.gov.sa/robots.txt` بنفس المحتوى.**
- **لا `Crawl-delay`.**
- **تقييم RFC 9309 longest-match:** مجموعة `User-agent: *` تنطبق على `common.UA` (Chrome/122) وUA البروفايل (Chrome/120) وأي وكيل آخر. قواعد `Allow` تخص `/js/` و`/css/` و`/lib/` و`/themes/` و`/images/` فقط؛ `Disallow` الوحيد `/HajReadiness/`. جميع المسارات المستخدمة فعليًا: `/`، `/ar/Page/civil_defense_lists_data/web/CivilDefenseLists/`، `/ar/Page/News/`، `/ar/Page/Safety-instructions/web//Safety/`، `/sitemap.xml`، `/ar/Page/News/<id>/`، `/ar/Page/SiteMap`، مسارات PDF تحت `/Ar/CivilDefenseLists/Documents/2027/` و`/Ar/Documents/` و`/Ar/Safety/Documents/new_editions/` وما بعد التحويل `/_files/...` — لا شيء منها يبدأ بـ`/HajReadiness/` ولا يطابق أي Disallow، لذا **كلها مسموحة**. `/HajReadiness/` غير مستخدم في أي بروفايل أو سكربت.
- **TLS:** جميع طلبات `998.gov.sa` الحية في `verify_site_profile --live` تحققت بشهادة صالحة (`tls_insecure=false`) دون `-k`؛ `common.fetch_page` يملك `insecure_fallback=True` عامًا لكنه لم يُستخدم هنا.

## Terms of Service

صفحات الشروط/السياسات الرسمية مرتبطة من تذييل الرئيسية، وكلها HTTP 200:

- **`https://998.gov.sa/ar/SitePages/Policy/`** — العنوان «Policy»، رابط التذييل «شروط الاستخدام»، HTTP 200 `text/html` (21,665 بايت Content-Length / 65,053 بايت مفكوك)، آخر تحديث 2025-04-07 07:17. **هذه هي شروط الاستخدام الفعلية.**
- **`https://998.gov.sa/ar/SitePages/Terms/`** — العنوان «Terms»، رابط التذييل «سياسة الاستخدام»، HTTP 200 (18,559 بايت Content-Length / 57,719 بايت مفكوك)، آخر تحديث 2025-04-07 07:18؛ المحتوى إشعار خصوصية/بيانات شخصية وليس شروط استخدام.
- **`https://998.gov.sa/ar/SitePages/SLA/`** — HTTP 200 (18,607 بايت curl)، آخر تحديث 2025-05-29 22:18؛ اتفاقية مستوى الخدمة.
- **`https://998.gov.sa/Ar/Page/Electronic-Participation-Policy`** — HTTP 200 (18,977 بايت curl / 59,449 بايت مفكوك)، آخر تحديث 2026-01-01 10:20؛ سياسة المشاركة الإلكترونية.
- **`https://998.gov.sa/Ar/Page/Accessibility-Policy`** — HTTP 200، سياسة سهولة الوصول.
- **الصفحات المرشحة الأخرى:** `https://998.gov.sa/ar/Survey/` → HTTP 200 «تفاصيل الاستبيان» (استبيان رضا، ليس شروطًا). النسختان `/en/SitePages/Terms/` و`/en/SitePages/Policy/` تعيدان HTTP 200 (15,280/15,276 بايت) بعنوان فارغ وبلا محتوى شروط. لا صفحة شروط API أو بيانات مفتوحة منفصلة.
- **لا يوجد نص صريح يمنع scraping/crawling/robot/bot/data mining** في نصوص الشروط/الخصوصية/المشاركة/الوصول (بحث عربي/إنجليزي عن `scrap|crawl|robot|bot|automated|data mining|زحف|حصد|روبوت|آلي|تلقائي|استخراج البيانات` لم يجد بندًا مانعًا؛ «آلي» لم ترد في هذه الصفحات).
- **قيود الاستخدام (المادة 2):** «استخدام أي وسيلة أو برنامج لاعتراض أو محاولة اعتراض التشغيل الصحيح للموقع.» و«القيام بأي إجراء يفرض حملاً غير معقول أو كبير بصورة غير مناسبة على البنية التحتية للموقع.»
- **الاستخدام الشخصي (المادة 1):** «هذا الموقع الإلكتروني للمديرية العامة للدفاع المدني بالمملكة العربية السعودية ... متاح لاستخدامك الشخصي، ويخضع دخولك واستخدامك لهذا الموقع لبنود وشروط الاستخدام هذه، ولأنظمة المملكة العربية السعودية، وكذلك يعد وصولك ودخولك إلى الموقع موافقة دون قيد أو شرط على بنود وشروط الاستخدام».
- **حقوق الملكية (المادة 8):** «المواد المتوفرة في هذا الموقع محمية بموجب حقوق النشر والعلامات التجارية، وأشكال حقوق الملكية الأخرى. لا يجوز لك بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو استنساخ أو إعادة طبع أو تحميل أو إعلان أو نقل أو توزيع أو العرض بصورة علنية أو تحرير أو إنشاء أعمال مشتقة من أي مواد أو محتويات من هذا الموقع للجمهور أو لأغراض تجارية، دون الحصول على الموافقة الخطية المسبقة من المديرية العامة للدفاع المدني بالمملكة العربية السعودية. يمنع منعاً باتاً أي تعديل لأي من محتويات الموقع، كما أن الرسومات والصور في هذا الموقع محمية بموجب حقوق النشر، ولا يجوز استنساخها أو استغلالها بأية طريقة كانت، دون موافقة خطية مسبقة من المديرية العامة للدفاع المدني بالمملكة العربية السعودية.» والتذييل: «جميع الحقوق محفوظة للمديرية العامة للدفاع المدني © 2026».
- **سياسة المشاركة الإلكترونية:** «الامتناع عن إساءة استخدام أنظمة المديرية بما يؤثر سلباً على أدائها، أو سرعة استجابتها، أو استمراريتها».
- **سياسة الاستخدام/الخصوصية (`/ar/SitePages/Terms/`):** تتحدث عن البيانات الشخصية المشاركة عبر الموقع/البريد وعدم مشاركتها مع جهات غير حكومية إلا للمصرح لها، وآخر تحديث 2025-04-07 07:18؛ لا تمنع قراءة الصفحات العامة.

## Findings

1. **Robots متسامح:** `robots.txt` HTTP 200 و259 بايت، `User-agent: *`، `Disallow: /HajReadiness/` فقط، بلا `Crawl-delay`؛ جميع المسارات المستخدمة مسموحة وفق RFC 9309 و`/HajReadiness/` غير مستخدم. `www.998.gov.sa/robots.txt` يحوّل لنفس الملف. لا يوجد أي مسار Disallowed قيد الاستخدام.
2. **المضيف والـendpoints:** المضيف الرسمي المجلوب هو `998.gov.sa` فقط؛ لا RSS/Atom ولا JSON API ولا `_api`/`_next/data`/Strapi/search proxy مستخدمة؛ `_data/feeds.json` بلا gdcd؛ sitemap.xml فيه 100 رابط بلا `/HajReadiness/`. البروفايل link-only/HTML ولا تنزّل السكربتات PDFs.
3. **شروط صريحة لحقوق النشر والاستخدام الشخصي:** المادة 8 تمنع النسخ/الاستنساخ/إعادة الطبع/التحميل/الإعلان/النقل/التوزيع/العرض العلني/التعديل/إنشاء أعمال مشتقة للجمهور أو لأغراض تجارية دون موافقة خطية مسبقة، وتمنع أي تعديل منعًا باتًا؛ والمادة 1 تقصر الموقع على الاستخدام الشخصي؛ والمادة 2 تمنع اعتراض التشغيل والحمل غير المعقول/الكبير. لا منع صريح للحصد الآلي، ولا شروط API/بيانات مفتوحة.
4. **لا إعادة استضافة حالية:** الأرشيف (circulars/manual/arbiter) بلا أي عنصر gdcd/998.gov.sa ولا مجلد assets؛ `coverage.json` مستبعد واحد و0 مؤرشف؛ `inspection_state.json` هاشات/عناوين/روابط فقط. لذلك لا يوجد نشاط حالي ينتهك بند إعادة النشر. أي إعادة استضافة مستقبلية كاملة لـPDF/HTML/الأخبار للجمهور أو تجاريًا أو تعديلها ستخالف المادة 8 ما لم يكن هناك إذن كتابي مسبق.
5. **السلوك:** البروفايل يرسل `User-Agent: Mozilla/5.0 (X11; Linux x86_64) ... Chrome/120` و`common.UA` هو `Chrome/122`؛ كلاهما متصفح مزيف غير وصفي، مع `BROWSER_HEADERS` (`Accept-Language` و`Upgrade-Insecure-Requests`). `common.fetch_page` لا يقرأ robots.txt ولا يطبق Crawl-delay برمجيًا. `insecure_fallback=True` قد يسقط تلقائيًا إلى `curl -k`، لكن TLS متحقق فعليًا (`tls_insecure=false`) ولم يُستخدم -k. لا تجاوز WAF/CAPTCHA/تسجيل دخول/paywall ولا ترويسات خفية.
6. **الوتيرة مهذبة:** `inspect_websites.py` يجلب 4 مصادر فقط لـgdcd (الرابط المكتشف `/ar/Page/News/` مكرر ومستبعد)، و`verify_site_profile.py` 4 مصادر، و`probe_authorities.py` الرئيسية فقط، و`coverage_audit.py` محلي؛ المعالجة متسلسلة لكل جهة رغم `ThreadPoolExecutor(12)` على مستوى الجهات؛ الكاش 900s، `retries=1`، timeouts 20-30s، ولا تنزيل PDF آلي.
7. **بيانات/روابط:** أحد روابط PDF العربي في `discovered.circular_urls` يعيد صفحة SharePoint «File Not Found» بحجم 1,000 بايت ونوع `application/pdf` رغم HTTP 200؛ رابط معطوب يحتاج تصحيحًا أو إزالة، ولا يستدعيه سكربت. كما أن صفحة «سياسة الاستخدام» في التذييل تشير إلى إشعار الخصوصية بينما «شروط الاستخدام» تشير إلى Policy؛ وُثّق ذلك لتجنب الالتباس.
8. **GLOBAL/SHARED — بوادر:** `bawadir_probe.py` يزحف `bawadir.io` آليًا ويشمل `regulator=gdcd`؛ شروط بوادر (`https://bawadir.io/en/terms`، Effective 29 August 2026) البند 8(b) تحظر «scrape, crawl, or use any robot or automated means to access the Service» والبند 8(a) تحظر «copy, republish, redistribute, sell, or sub-license the content other than for your own internal use». `_data/bawadir_window.json` يحوي 31 عنصر gdcd (Press Release) ومصادرها روابط 998.gov.sa، و`docs/COVERAGE.md` يلخص الفحص اليدوي عبر اللقطة. تُسجَّل كمخالفة مشتركة عالية الخطورة ولا تُستخدم وحدها لتحديد حكم gdcd لأن للجهة بروفايل رسمي مباشر. gdcd غائب عن arbiter وrufof.
9. **التحقق الحي:** `verify_site_profile.py --repo . --id gdcd --live` نجح `proven=true` والمصادر الأربعة HTTP 200 و`tls_insecure=false`؛ `authority_probe.json` يسجل gdcd `ok=true` و`http_status=200` و`tls_insecure=false` و`capability=page-no-circ`.

## Verdict

**conditional** — لا تعارض مع `robots.txt` (كل المسارات المستخدمة مسموحة، لا `Crawl-delay`، و`/HajReadiness/` الممنوع غير مستخدم)، ولا منع صريح للحصد/الزحف/الروبوتات في شروط الاستخدام، والوتيرة منخفضة، ولا توجد حاليًا أي إعادة استضافة لمحتوى `998.gov.sa`. لكن المخاطر متوسطة وقابلة للإدارة: المادة 8 تمنع صراحةً النسخ/الاستنساخ/إعادة الطبع/التحميل/النشر/التوزيع/العرض العلني/التعديل/الأعمال المشتقة للجمهور أو لأغراض تجارية دون موافقة خطية مسبقة، والمادة 1 تقصر الموقع على الاستخدام الشخصي، والمادة 2 تمنع الحمل غير المعقول/الكبير واعتراض التشغيل؛ إضافةً إلى UA متصفح مزيف (Chrome/120 في البروفايل وChrome/122 في common.UA)، وغياب فحص robots/Crawl-delay برمجيًا، وسقوط TLS العام المحتمل إلى `curl -k` (لم يُستخدم هنا)، ورابط PDF مكتشف معطوب. لا يوجد سبب لـ`noncompliant` لأن لا مسار Disallowed قيد الاستخدام، ولا منع صريح للحصد الآلي، ولا إعادة نشر حالية لمحتوى الجهة. مخالفة شروط بوادر GLOBAL/SHARED لا تحدد حكم gdcd.

## Required changes / Mitigations

**تغييرات مطلوبة/موصى بها:**

- استبدال `common.UA` (Chrome/122) وترويسة `User-Agent` في `_data/fetch_profiles/gdcd.json` (Chrome/120) بوكيل وصفي مثل `t3meem-archive/1.0 (+contact/URL)` وعدم انتحال متصفح.
- إضافة قراءة `robots.txt` وتطبيق RFC 9309 (مطابقة UA + longest-match + wildcards) واحترام `Crawl-delay` برمجيًا قبل الطلبات في `common.fetch_page` أو طبقة مشتركة تُستخدم في `inspect_websites.py` و`verify_site_profile.py` و`probe_authorities.py`؛ رفض/تسجيل أي مسار Disallowed مثل `/HajReadiness/`.
- جعل `insecure_fallback` صريحًا ومعطلًا افتراضيًا أو مسجلًا لكل مضيف بدل السقوط الصامت إلى `curl -k`؛ `998.gov.sa` يعمل بشهادة صالحة (`tls_insecure=false`).
- عدم إعادة نشر/استضافة PDF أو HTML الكامل أو الأخبار علنًا أو تعديلها أو بيعها/ترخيصها/توزيعها/عرضها للجمهور أو لأغراض تجارية دون موافقة خطية مسبقة وفق المادة 8؛ الاكتفاء بالبيانات الوصفية/مقتطف قصير مع رابط المصدر الرسمي وإسناد «المديرية العامة للدفاع المدني» وعدم الإطارات أو الإيحاء برعاية غير مصرح بها.
- الحفاظ على الوتيرة المنخفضة المتوافقة مع منع الحمل غير المعقول/الكبير: ~4 مصادر HTML/XML لكل فحص، كاش 900s، `retries=1`، معالجة متسلسلة لكل جهة، وعدم تنزيل PDFs آليًا أو زيادة التزامن/التكرار.
- تصحيح أو إزالة رابط PDF العربي المعطوب في `discovered.circular_urls` بعد التحقق الحي (يعيد صفحة SharePoint File Not Found بحجم 1,000 بايت ونوع `application/pdf`).
- مراجعة شروط الاستخدام (`/ar/SitePages/Policy/`) وسياسة الخصوصية (`/ar/SitePages/Terms/`) وسياسة المشاركة الإلكترونية دوريًا لرصد أي تحديث يضيف قيدًا على الحصد الآلي أو إعادة النشر.
- GLOBAL/SHARED: إيقاف `bawadir_probe.py` أو الحصول على إذن خطي من `bawadir.io`، وعدم نسخ/إعادة نشر/توزيع محتوى بوادر خارج الاستخدام الداخلي (البند 8(a)-(c)) ومعالجة اللقطة في تدقيق المجمّع المستقل.

**تخفيفات حالية:**

- الأرشيف خالٍ من محتوى gdcd (0 في circulars/manual/arbiter ولا assets)؛ الإبقاء على الروابط/البيانات الوصفية فقط وعدم إعادة استضافة PDF/HTML كامل، مع رابط المصدر والإسناد عند أي إضافة مستقبلية.
- الوتيرة منخفضة: 4 مصادر فقط في `inspect_websites`/`verify`، والرئيسية فقط في `probe_authorities`، و`coverage_audit` محلي؛ كاش 900s، `retries=1`، timeouts 20-30s، ومعالجة متسلسلة لكل جهة؛ لا تنزيل PDF آلي.
- عدم تجاوز CAPTCHA/تسجيل الدخول/WAF/paywall وعدم استخدام endpoints داخلية (`_api` الداخلي `10.16.19.x` غير مستخدم)؛ الاكتفاء بمسارات GET عامة والترويسات الافتراضية.
- TLS متحقق فعليًا لكل مصادر gdcd (`tls_insecure=false`) فلا يُسقط `common.py` إلى `curl -k`؛ إبقاء المراقبة لكي لا يُفعّل fallback غير الآمن مستقبلًا.
- توثيق أن صفحة الشروط الفعلية هي `/ar/SitePages/Policy/` وليس `/ar/SitePages/Terms/` (الأخيرة إشعار خصوصية)، ومراجعة النصوص العربية المعتمدة دوريًا.
- فصل مخالفة بوادر GLOBAL/SHARED عن حكم gdcd لوجود بروفايل رسمي مباشر، ومعالجتها في تدقيق المجمّع المستقل.

## Evidence quotes

- **robots.txt (`https://998.gov.sa/robots.txt`، HTTP 200، 259 بايت، مع UA Chrome/122 وChrome/120؛ `www.998.gov.sa/robots.txt` → 200 final=`https://998.gov.sa/robots.txt`):**
  ```text
  User-agent: *
  Allow: /js/*.js
  Allow: /css/*.css
  Allow: /lib/*
  Allow: /themes/*
  Allow: /images/*.png
  Allow: /images/*.jpg
  Allow: /images/*.svg
  Allow: /images/*.webp
  Sitemap: https://998.gov.sa/sitemap.xml
  Disallow: /HajReadiness/
  ```
  بلا `Crawl-delay`؛ `/HajReadiness/` الممنوع الوحيد غير مستخدم.
- **الصفحة الرئيسية (`https://998.gov.sa/`، HTTP 200، 123,034 بايت):** تذييل يربط «سياسة الاستخدام» `/ar/SitePages/Terms/` و«شروط الاستخدام» `/ar/SitePages/Policy/` و«اتفاقية مستوى الخدمة» `/ar/SitePages/SLA/` و«سياسة المشاركة الإلكترونية» `/Ar/Page/Electronic-Participation-Policy` و«سياسة سهولة الوصول» `/Ar/Page/Accessibility-Policy`، ونص «جميع الحقوق محفوظة للمديرية العامة للدفاع المدني © 2026».
- **شروط الاستخدام الفعلية (`https://998.gov.sa/ar/SitePages/Policy/`، HTTP 200، 21,665 بايت Content-Length / 65,053 بايت مفكوك، آخر تحديث 2025-04-07 07:17):**
  > «هذا الموقع الإلكتروني للمديرية العامة للدفاع المدني بالمملكة العربية السعودية ... متاح لاستخدامك الشخصي، ويخضع دخولك واستخدامك لهذا الموقع لبنود وشروط الاستخدام هذه، ولأنظمة المملكة العربية السعودية، وكذلك يعد وصولك ودخولك إلى الموقع موافقة دون قيد أو شرط على بنود وشروط الاستخدام»
  >
  > «استخدام أي وسيلة أو برنامج لاعتراض أو محاولة اعتراض التشغيل الصحيح للموقع. • القيام بأي إجراء يفرض حملاً غير معقول أو كبير بصورة غير مناسبة على البنية التحتية للموقع.»
  >
  > «المواد المتوفرة في هذا الموقع محمية بموجب حقوق النشر والعلامات التجارية، وأشكال حقوق الملكية الأخرى. لا يجوز لك بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو استنساخ أو إعادة طبع أو تحميل أو إعلان أو نقل أو توزيع أو العرض بصورة علنية أو تحرير أو إنشاء أعمال مشتقة من أي مواد أو محتويات من هذا الموقع للجمهور أو لأغراض تجارية، دون الحصول على الموافقة الخطية المسبقة من المديرية العامة للدفاع المدني بالمملكة العربية السعودية. يمنع منعاً باتاً أي تعديل لأي من محتويات الموقع»
- **إشعار الخصوصية/سياسة الاستخدام (`https://998.gov.sa/ar/SitePages/Terms/`، HTTP 200، 18,559 بايت Content-Length / 57,719 بايت مفكوك، آخر تحديث 2025-04-07 07:18):**
  > «إذا قمت باستخدام التطبيق المباشر أو أرسلت لنا بريداً إلكترونيًا عبر الموقع الإلكتروني للمديرية العامة للدفاع المدني تزودنا فيه ببيانات شخصية، فإننا قد نتقاسم البيانات الضرورية مع جهات أو إدارات أخرى ... ولن نتقاسم بياناتك الشخصية مع الجهات غير الحكومية إلا إذا كانت من الجهات المصرح لها من الجهات المختصة بالقيام بأداء خدمات حكومية محددة.»
- **سياسة المشاركة الإلكترونية (`https://998.gov.sa/Ar/Page/Electronic-Participation-Policy`، HTTP 200، 18,977 بايت curl / 59,449 بايت مفكوك، آخر تحديث 2026-01-01 10:20):**
  > «الامتناع عن إساءة استخدام أنظمة المديرية بما يؤثر سلباً على أدائها، أو سرعة استجابتها، أو استمراريتها»
- **صفحات أخرى:** `/ar/SitePages/SLA/` HTTP 200 (18,607 بايت curl، آخر تحديث 2025-05-29 22:18) اتفاقية مستوى خدمة؛ `/Ar/Page/Accessibility-Policy` HTTP 200؛ `/ar/Survey/` HTTP 200 (استبيان رضا)؛ `/en/SitePages/Terms/` و`/en/SitePages/Policy/` HTTP 200 (15,280/15,276 بايت) بعنوان فارغ وبلا شروط.
- **مصادر البروفايل الحية (تحقق `verify_site_profile --live`، `tls_insecure=false`):** CivilDefenseLists HTTP 200 72,092 بايت (28 PDF، 77 رابطًا، مرشح واحد)؛ News HTTP 200 119,002 بايت (مرشحان)؛ Safety-instructions HTTP 200 63,251 بايت (13 PDF)؛ sitemap.xml HTTP 200 18,574 بايت (100 `<loc>`، بلا `/HajReadiness/`). عيّنات أخبار 2763/2755/2807 HTTP 200؛ sample PDF `Ar/CivilDefenseLists/Documents/2027/1.pdf` → 302 إلى `/_files/...` ثم 200 `application/pdf` 484,265 بايت يبدأ `%PDF-1.7`.
- **رابط PDF معطوب مكتشف (`https://998.gov.sa/Ar/CivilDefenseLists/Documents/2027/لائحة النظر في مخالفات نظام ولوائح الدفاع المدني.pdf` المُرمّز):** 302 إلى `/_files/.../` ثم HTTP 200 `application/pdf` 1,000 بايت يحتوي:
  > `SharePointError ... File Not Found ... window.location.replace("http://10.16.19.61:8080/Pages/PageNotFoundError.aspx?requestUrl=...")`
- **الأرشيف الحالي (فحص محلي):** `_data/circulars.json` (50) و`_data/manual_items.json` (29) و`_data/arbiter_items.json` (21) بها 0 gdcd/0 998.gov.sa؛ لا مجلد `assets`؛ `_data/coverage.json` `auth:gdcd` مستبعد واحد «لا تعاميم داخل النافذة» و0 مؤرشف؛ `_data/inspection_state.json` صفحتان فقط (الرئيسية و`/ar/Page/News/`) بهاشات وعناوين/روابط دون HTML كامل؛ `_data/feeds.json` بلا gdcd.
- **`authority_probe.json`:** `id=gdcd`، `ok=true`، `http_status=200`، `size=121271`، `tls_insecure=false`، `feeds=["https://998.gov.sa/ar/Page/SiteMap"]` (ليس خلاصة)، `hints=["api-hint"]` (لا استدعاء API)، `capability=page-no-circ`.
- **بوادر GLOBAL/SHARED (`https://bawadir.io/robots.txt` HTTP 200 4,099 بايت، Disallow فقط `/api/` وتسجيل/إعدادات/... و`/*?*partial=`/`/*?*count=` بلا Crawl-delay؛ `https://bawadir.io/en/terms` HTTP 200 23,919 بايت، Effective 29 August 2026):**
  > «8. Acceptable use You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.»
  >
  > «9. Intellectual property The Service, its design, software, compilation, summaries, and classifications are owned by Bawadir or its licensors ... The underlying official documents remain the property of their respective sources.»
  `_data/bawadir_window.json` يحوي 31 عنصر `regulator=gdcd` (كلها `GDCD · Press Release`، 2026-09-22..2026-12-20، مصادرها `https://998.gov.sa/News/Page/News/<id>/`)؛ `bawadir.io/en/regulators/gdcd` HTTP 200 HTML 11,320 بايت (59 issuances on record). هذه مخالفة مشتركة لا تحدد حكم gdcd.

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id gdcd
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id gdcd --live
```
