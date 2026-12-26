# ToS & robots audit — gae (الهيئة العامة للترفيه)

- **id:** `gae`
- **authority:** الهيئة العامة للترفيه (General Entertainment Authority — GEA)
- **listing:** https://gea.gov.sa/
- **audited:** 2026-12-26
- **verdict:** **conditional** — robots.txt يسمح بكل المسارات المستخدمة بلا Crawl-delay وTLS سليم دون `-k`، لكن الموقع خلف Cloudflare WAF يرد 403 لـ Chrome/curl والبروفايل يتجاوزه بترويسة **Googlebot منتحلة** لكل طلب (بما فيها PDF)، ولا يوجد فحص robots برمجيًا؛ وشروط الاستخدام (القسم 9) تقصر الاستفادة على الشخصي غير الربحي وتمنع صراحةً النسخ/التحميل/النشر/التوزيع/العرض العام/الأعمال المشتقة للجمهور أو تجاريًا دون موافقة خطية مسبقة. الأرشيف حاليًا لا يحوي أي عنصر أو أصل gae (link-only/بيانات وصفية)، فلا توجد إعادة استضافة علنية قائمة الآن.

## Approach

راجعنا `_data/fetch_profiles/gae.json`، `docs/fetch/gae.md`، مدخل `gae` في `_data/authorities.json`، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، و`_data/feeds.json` و`_data/feeds_window.json` و`_data/authority_probe.json` و`_data/inspection_state.json` و`_data/sweep_log.json` و`_data/coverage.json` و`_data/coverage_summary.json` و`_data/circulars.json` و`_data/manual_items.json` و`_data/bawadir_window.json` و`_data/arbiter_items.json` و`_data/watch_state.json`، إضافة إلى السكربتات المشتركة: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، و`probe_authorities.py`. لم يُعدَّل أي سكربت أو بروفايل أو مصدر؛ أُجريت الفحوص الحية بـ curl/python فقط.

**جرد المصادر الحية المستخدمة (المضيفان `gea.gov.sa` → `www.gea.gov.sa` و`www.gea.gov.sa` فقط):**
- `https://www.gea.gov.sa/ar/regulations/` — HTTP 200 HTML (113,098 بايت مفكوكة)، 6 روابط PDF فريدة تحت `/media/<id>/<slug>.pdf`. النسخة الإنجليزية `https://www.gea.gov.sa/en/regulations/` — HTTP 200 HTML (98,910 بايت) بنفس الملفات الستة.
- `https://www.gea.gov.sa/ar/media-center/news/` — HTTP 200 HTML (149,040 بايت)، بطاقات أخبار/إعلانات.
- `https://www.gea.gov.sa/sitemap-ar-sa.xml` — HTTP 200 `application/xml` (247,866 بايت)، 1,750 `<loc>` منها 1,556 أخبار و6 `announc`؛ لا يسرد `/ar/regulations/` ولا ملفات PDF. `https://www.gea.gov.sa/sitemap.xml` — HTTP 200 فهرس يضم `sitemap-ar-sa.xml` و`sitemap-en-us.xml` (معلن في robots).
- `https://www.gea.gov.sa/llms.txt` — HTTP 200 `text/plain` (6,672 بايت)، دليل أقسام رسمي.
- `POST https://www.gea.gov.sa/api/News/GetNews` — واجهة JSON رسمية لنفس الموقع (مذكورة في `discovered.notes` فقط، غير موجودة في `fetch_urls` ولا يستدعيها أي سكربت). POST بجسم `{"Keyword":"","NewsType":null,"DateFilterBy":null,"StartDate":null,"EndDate":null,"SortBy":0,"CurrentPage":1}` أعاد HTTP 200 `application/json` (12,641 بايت منقولة/46,856 مفكوكة) بالمفاتيح `items` (9 عناصر)، `pagesCount=186`، `pageNumber=1`، `pageSize=9`، `totalCount=1673`.
- روابط PDF الستة في `discovered.circular_urls`: `https://www.gea.gov.sa/media/{xp4ha35n/authority-regulations,dfqnzbzu/licensing-and-supervision-regulations,zufbdxgx/entertainment-and-supporting-activities-requirements,kisfso23/recreational-and-supportive-activities-regulations,srrjms2s/violations-and-sanctions,f1yhtxp1/musical-concerts-and-festivals-requirements}.pdf`؛ عيّنة range أعادت HTTP 206 `application/pdf` لكل من `authority-regulations.pdf` و`violations-and-sanctions.pdf`. لا تنزلها السكربتات آليًا (`EXCLUDE_EXT` يتضمن `.pdf`) ولا توجد أصول gae محلية في المستودع.
- الإدراج `https://gea.gov.sa/` → يحوّل إلى `https://www.gea.gov.sa/ar/` (HTTP 200 مع Googlebot UA؛ 403 مع Chrome/curl).
- لا RSS/Atom ولا قسم تعاميم: `/ar/rss.xml` و`/ar/feed` و`/ar/circulars` تعيد 404؛ لا مدخل gae في `_data/feeds.json` (6 خلاصات لجهات أخرى فقط). لا SharePoint `_api` ولا `_next/data` ولا Strapi ولا search proxy مستخدم.
- المجمّعات: gae غير موجود في `_data/bawadir_window.json` ولا `_data/arbiter_items.json` ولا `_data/watch_state.json` (0 ذكر لـ gae/gea.gov.sa/الترفيه)، ولا يحمل مدخل authorities.json `bawadir_id` أو `coverage_sources`؛ لذلك لا مكوّنات arbiter/bawadir/rufof ضمن هذا التدقيق.

## Robots.txt

`https://www.gea.gov.sa/robots.txt` عبر ترويسة Googlebot (نفس UA البروفايل) → HTTP 200 `text/plain`، 1,279 بايت منقولة gzip / 2,776 بايت مفكوكة، `Last-Modified: Wed, 24 Jun 2026 15:05:54 GMT`. `https://gea.gov.sa/robots.txt` يحوّل 301 إلى هذا العنوان ويعيد 200 بنفس المحتوى. القواعد النشطة فقط:

```text
User-agent: *
Allow: /
Sitemap: https://www.gea.gov.sa/sitemap.xml
```

جميع أسطر `Disallow` معلّقة بـ `#` (مثل `# Disallow: /search` و`# Disallow: /*?*q=`)، ولا يوجد `Crawl-delay`. وفق **RFC 9309 longest-match** أطول (ووحيد) قاعدة مطابقة هي `Allow: /`، لذلك **جميع المسارات المستخدمة Allowed** لكل UA مطابق لـ `*` — بما فيها `common.UA` (Chrome/122) وUA البروفايل: `/ar/regulations/`، `/en/regulations/`، `/ar/media-center/news/`، `/sitemap-ar-sa.xml`، `/sitemap.xml`، `/llms.txt`، `/api/News/GetNews`، `/media/<id>/<slug>.pdf`، والإدراج `/` و`gea.gov.sa/`. لا يوجد مسار مستخدم Disallowed.

ملاحظتان حيويتان:
1. **robots.txt نفسه محجوب بالـ WAF لـ UA العادي:** مع Chrome/122 أو `curl/8.0` يعيد HTTP 403 `text/html` (580 بايت منقولة/1,410 مفكوكة) بصفحة «تعذر الوصول إلى الصفحة | Access Unavailable»؛ فقط Googlebot UA يعيد 200. لذلك `common.UA` لا يستطيع حتى قراءة robots.txt.
2. robots.txt نفسه يحذر: «This file controls crawl DIRECTIVES only. It does NOT override Cloudflare/WAF bot rules. If a crawler is challenged or blocked at the edge, the "Allow" rules below have no effect». وسياسة الملف تقول إن المحتوى العام مفتوح لعناكب البحث ووكلاء الذكاء الاصطناعي «reputable search-engine and AI crawlers» — وليس مبررًا لانتحال Googlebot.

## Terms of Service

عُثر على صفحات الشروط من تذييل الرئيسية و`llms.txt` و`sitemap`:
- `https://www.gea.gov.sa/ar/terms-of-services/` (HTTP 200 HTML 97,324 بايت، آخر تعديل 10/09/2026 9:18 ص) و`https://www.gea.gov.sa/en/terms-of-services/` (HTTP 200 HTML 76,518 بايت) — **شروط الاستخدام**.
- `https://www.gea.gov.sa/ar/privacy-policy/` و`/en/privacy-policy/` (HTTP 200، آخر تحديث 16/1/2025) — **سياسة الخصوصية** (بيانات شخصية فقط، لا تمنع الحصد).
- `https://www.gea.gov.sa/ar/open-data/` و`/en/open-data/` (HTTP 200) و`https://www.gea.gov.sa/media/deyblkqb/open-data-policy.pdf` (HTTP 200 `application/pdf` 417,943 بايت) — **البيانات المفتوحة** لمجموعات البيانات فقط، وليست ترخيصًا للوائح/الأخبار/PDF.

**البنود الحرفية المهمة (القسم 9 «حقوق الملكية»):**
> «جميع المواد المتوفرة على هذا الموقع ... محمية بموجب حقوق النشر والعلامات التجارية ... يمكن فقط للأستخدام الشخصي وغير الربحي الاستفادة من المحتويات وأي معلومات منشورة على الموقع ... ولذلك يُحظر تمامًا بيع، أو ترخيص، أو تأجير، أو تعديل، أو نسخ، أو طباعة، أو تحميل، أو الإعلان، أو التوزيع، أو العرض العام، أو إعداد أي أعمال مشتقة من أي مواد أو محتويات من هذا الموقع للجمهور أو استخدامها للأغراض التجارية دون الحصول على موافقة خطية مسبقة من الهيئة العامة للترفيه في المملكة العربية السعودية، كما يحظر تمامًا تعديل أي من محتويات الموقع».

English: «While one of the main purposes of the Website is to raise awareness and enrich the culture of users and visitors, the content and any published information may only be used for personal, non-profit purposes. ... Therefore, it is strictly prohibited to sell, license, lease, modify, copy, print, download, publish, distribute, publicly display, or prepare derivative works from any materials or content from this Website for public or commercial purposes without prior written consent from General Entertainment Authority in the Kingdom of Saudi Arabia. Modifying any part of the Website content is also strictly prohibited.»

**القسم 2 «قيود الاستخدام»:**
> «استخدام أية وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لبوابة الهيئة العامة للترفيه.» — «Use any means, software, or procedure to interfere with or attempt to interfere with the proper functioning of the Website.»

لا يرد ذكر صريح لـ scraping/crawling/bots/data mining ولا توجد صفحة API terms مستقلة. صفحة البيانات المفتوحة تقول «المبدأ السابع: ترخيص البيانات المفتوحة — تخضع البيانات المفتوحة لترخيص يحدد الأساس النظامي والشروط والقيود المفروضة على الاستخدام» وتحيل إلى ملف السياسة PDF؛ لا ترخص اللوائح أو الأخبار أو ملفات PDF. `llms.txt` دليل أقسام وليس ترخيص إعادة نشر.

## Findings

1. **Robots متسامح:** 0 مسار مستخدم محظور وفق RFC 9309، ولا Crawl-delay، وrobots يجلب 200 عبر UA البروفايل (403 مع UA عادي بسبب WAF). لا يوجد سبب لعدم الأهلية من جهة robots.
2. **انتحال Googlebot UA لتجاوز Cloudflare WAF:** البروفايل يضع `User-Agent: Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)` على جميع `fetch_urls` ويوصي به لملفات PDF؛ `common.UA` = Chrome/122 مزيف. الموقع يرد 403 لكل من Chrome/122 وcurl (حتى على `/robots.txt` و`/ar/terms-of-services/`)، و200 فقط مع Googlebot UA. هذا تمويه غير وصفي ولا يذكر t3meem/جهة اتصال، ويخالف شفافية robots.txt التي تستهدف «reputable search-engine and AI crawlers»، ويلامس بند «عدم اعتراض التشغيل الصحيح». TLS سليم دون `-k` (`ssl_verify_result=0`؛ `tls_insecure=false`) فلا حاجة لتجاوز TLS.
3. **بند حقوق الملكية صريح:** يمنع نسخ/طباعة/تحميل/نشر/توزيع/عرض عام/أعمال مشتقة من مواد الموقع للجمهور أو للأغراض التجارية دون موافقة خطية مسبقة، ويقصر الاستفادة على الاستخدام الشخصي غير الربحي. الأرشيف الحالي **لا يعيد استضافة** أي محتوى gae: `_data/circulars.json` (50 عنصرًا) و`_data/manual_items.json` (29 عنصرًا) بلا أي عنصر gae/www.gea.gov.sa، ولا توجد ملفات/أصول gae في المستودع. لذلك لا توجد مخالفة فعلية الآن تغيّر الحكم إلى `noncompliant`، لكن أي تنزيل ونشر علني لاحق لملفات PDF أو لقطات HTML/نصوص كاملة سيخالف القسم 9 ما لم يوجد إذن كتابي مسبق.
4. **لا فحص برمجي لـ robots/Crawl-delay:** `common.py` و`inspect_websites.py` و`verify_site_profile.py` و`monitor.py` و`probe_authorities.py` لا تقرأ robots.txt؛ السماح ناتج عن شكل المسارات وقاعدة `Allow: /` فقط. `inspect_websites.py` يتبع أيضًا حتى صفحتين داخليتين مكتشفتين بـ `common.UA` بدون ترويسات البروفايل فتفشلان 403 أمام WAF.
5. **واجهة الأخبار الرسمية:** `POST /api/News/GetNews` مسموحة في robots (لا Disallow نشط لـ `/api/`)، وتعمل حيًا بـ 200 JSON (186 صفحة × 9 عناصر = 1,673). لا توجد شروط API مستقلة وهي نفس المضيف/مستدعاة من صفحة الأخبار الرسمية؛ ليست مستخدمة في `fetch_urls` ولا أي سكربت حاليًا، لكن أي استخدام مستقبلي يجب أن يظل مهذبًا (كاش/حد معدل) وبلا إعادة نشر كاملة.
6. **الوتيرة والسلوك:** لا CAPTCHA/تسجيل دخول/paywall. الحمل منخفض: 3 مصادر بروفايل + حتى صفحتين، كاش `TTL=900s`، `retries=1`، timeout 20–35s، معالجة مصادر الجهة تسلسليًا، `EXCLUDE_EXT` يمنع تنزيل PDF تلقائيًا. `monitor.py` يستخدم `threads=12` على مستوى جميع الجهات وبلا حد معدل صريح لكل مضيف. `insecure_fallback=True` متاح عالميًا لكنه غير مفعّل لـ gae (TLS صالح).
7. **فحص الإدراج/السجل:** `authority_probe.json` يسجل `gae`: `ok=false`, `http_status=200`, `error=blocked_waf`, `tls_insecure=false`؛ `inspection_state.gae` (2026-12-22) `status=failed`, `http_status=403`, `error=http_403`؛ `sweep_log.gae` (2026-12-21) `found=[]` و«لا تعاميم داخل النافذة». `coverage_audit.py` يعامل gae كسجل يدوي `auth:gae` بلا طلب شبكي. هذه السجلات تعكس الحجب بـ `common.UA`/الإدراج ولم تعد تعكس أن البروفايل الحالي يمرر Googlebot UA.
8. **No GLOBAL/SHARED issue:** gae لا يظهر في لقطات aggregator (bawadir/arbiter/rufof) كمصدر أو منظم، فلا توجد مخالفة مجمّعات مرتبطة بهذه الجهة.

## Verdict

**conditional** — الفحوص الحية تؤكد: robots.txt على www.gea.gov.sa (وgea.gov.sa عبر 301) يعيد HTTP 200 ويسمح بكل المسارات المستخدمة وفق RFC 9309 (`User-agent: * / Allow: /`) بلا Crawl-delay، ولا مسار Disallowed؛ TLS صالح دون `-k`؛ ولا توجد إعادة استضافة حالية لمحتوى gae في الأرشيف. لكن الحكم ليس `compliant` بسبب: (أ) انتحال User-Agent الخاص بـ Googlebot في البروفايل و`common.UA` المزيف لتجاوز Cloudflare WAF بدل وكيل صادق وصفة رسمية، (ب) غياب فحص robots/Crawl-delay برمجيًا، (ج) بند حقوق الملكية الصريح في القسم 9 الذي يمنع النسخ/التحميل/النشر/التوزيع/العرض العام/الأعمال المشتقة للجمهور أو تجاريًا دون موافقة خطية مسبقة (مع بند عدم الاعتراض في القسم 2)، ما يجعل أي إعادة نشر علنية لاحقة لملفات PDF/HTML/نصوص مخالفة مباشرة. لا يوجد أساس لـ `noncompliant` الآن لأن الحاصد الحالي رابط/بيانات وصفية فقط ولا يستخدم مسارًا محظورًا ولا يعيد نشر المحتوى.

## Required changes / Mitigations

**تغييرات مطلوبة:**
- إزالة ترويسة `User-Agent: Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)` من `fetch_urls` واستبدال `common.UA` (Chrome/122) بوكيل وصفي صادق مثل `t3meem-archive/1.0 (+contact/URL)`؛ عدم انتحال Googlebot/متصفح لتجاوز WAF. إن رفض WAF الوكيل الصادق فطلب إذن/قناة رسمية أو الاكتفاء بالروابط الرسمية.
- إضافة قراءة `robots.txt` وتطبيق RFC 9309 longest-match و`Crawl-delay` برمجيًا قبل كل طلب في `common.fetch_page` واستخدامه في `inspect_websites.py` و`verify_site_profile.py` و`probe_authorities.py`، وتسجيل حالة تعذّر قراءة robots بسبب WAF بدل تجاهلها.
- الإبقاء على gae link-only: عدم تنزيل أو إعادة نشر ملفات PDF أو لقطات HTML كاملة أو نصوص مستنسخة أو أعمال مشتقة علنًا دون موافقة خطية مسبقة من الهيئة وفق القسم 9؛ الاكتفاء ببيانات وصفية/مقتطف قصير مع رابط المصدر الرسمي وإسناد الهيئة وعدم تعديل المحتوى أو الإيحاء برعاية رسمية.
- عدم استخدام `POST /api/News/GetNews` أو روابط PDF آليًا بكثافة دون مراجعة؛ إن استُخدمت الواجهة مستقبلاً فيجب احترام robots (مسموحة حاليًا) والوتيرة المنخفضة والكاش وعدم إعادة نشر المحتوى كاملاً.
- جعل `insecure_fallback` صريحًا ومسجلًا لكل مضيف بدل السقوط الصامت إلى `curl -k` (غير مفعّل لـ gae حاليًا)، وإضافة حد معدل/مهلة مهذب لكل مضيف وعدم توسيع الزحف أو زيادة threads/طلبات gae.

**مخففات:**
- الإبقاء على الحجم المنخفض (3 مصادر + حتى صفحتين، كاش 900 ثانية، `retries=1`، timeout 20–35s، معالجة مصادر الجهة تسلسليًا، `EXCLUDE_EXT` يمنع تنزيل PDF تلقائيًا).
- الحفاظ على TLS الصارم دون `-k` (`ssl_verify_result=0`؛ `tls_insecure=false`) وعدم تفعيل `insecure_fallback` لـ gae.
- توثيق أن الأرشيف الحالي لا يحوي أي عنصر/أصل gae، ومراجعة بند حقوق الملكية قبل أي إضافة مستقبلية؛ أي أرشفة كاملة تتطلب موافقة كتابية مسبقة.
- إبراز إسناد «الهيئة العامة للترفيه (GEA)» ورابط المصدر الرسمي في أي عرض مستقبلي، وعدم الإيحاء برعاية رسمية أو استخدام تجاري.
- مراجعة robots.txt (آخر تعديل 24 يونيو 2026) وشروط الاستخدام (آخر تعديل 10 سبتمبر 2026) وسياسة البيانات المفتوحة دوريًا وتسجيل الفحص في `_data/sweep_log.json` قبل أي توسيع، مع عدم اعتبار سياسة البيانات المفتوحة ترخيصًا للوائح/الأخبار/PDF.

## Evidence quotes

```text
# https://www.gea.gov.sa/robots.txt (HTTP 200 text/plain عبر Googlebot UA، 1,279 bytes gzip / 2,776 bytes decompressed، Last-Modified Wed, 24 Jun 2026 15:05:54 GMT)
# Policy: public content is open to all reputable search-engine and AI
# crawlers. AI / LLM guidance file: https://www.gea.gov.sa/llms.txt
...
# IMPORTANT: This file controls crawl DIRECTIVES only. It does NOT override
# Cloudflare/WAF bot rules. If a crawler is challenged or blocked at the edge,
# the "Allow" rules below have no effect.
User-agent: *
Allow: /
# Disallow: /search
# Disallow: /*?*q=
...
Sitemap: https://www.gea.gov.sa/sitemap.xml
# لا Crawl-delay؛ كل Disallow معلّقة؛ جميع المسارات المستخدمة ALLOWED وفق RFC 9309
```

```text
# WAF live check (2026-12-26، TLS verify=0 دون -k)
Chrome/122 -> /ar/terms-of-services/ : HTTP 403 text/html 580 bytes (1,410 decompressed) «تعذر الوصول إلى الصفحة | Access Unavailable»
Chrome/122 -> /robots.txt            : HTTP 403 text/html 580 bytes
curl/8.0   -> /robots.txt            : HTTP 403 text/html 580 bytes
Chrome/122 -> https://gea.gov.sa/    : HTTP 403 text/html 580 bytes
Googlebot UA -> /robots.txt          : HTTP 200 text/plain 1,279 bytes (gzip)
Googlebot UA -> /ar/terms-of-services/: HTTP 200 text/html 21,433 bytes (decompressed 97,324)
Googlebot UA -> https://gea.gov.sa/  : HTTP 200 final https://www.gea.gov.sa/ar/ (transfer 21,693 bytes / decompressed 123,824)
```

```text
# https://www.gea.gov.sa/ar/terms-of-services/ (HTTP 200 HTML، آخر تعديل 10/09/2026 9:18 ص)
جميع المواد المتوفرة على هذا الموقع ... محمية بموجب حقوق النشر والعلامات التجارية ... يمكن فقط للأستخدام الشخصي وغير الربحي الاستفادة من المحتويات وأي معلومات منشورة على الموقع ... ولذلك يُحظر تمامًا بيع، أو ترخيص، أو تأجير، أو تعديل، أو نسخ، أو طباعة، أو تحميل، أو الإعلان، أو التوزيع، أو العرض العام، أو إعداد أي أعمال مشتقة من أي مواد أو محتويات من هذا الموقع للجمهور أو استخدامها للأغراض التجارية دون الحصول على موافقة خطية مسبقة من الهيئة العامة للترفيه في المملكة العربية السعودية
...
استخدام أية وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لبوابة الهيئة العامة للترفيه.
```

```text
# https://www.gea.gov.sa/en/terms-of-services/ (HTTP 200 HTML 76,518 bytes)
the content and any published information may only be used for personal, non-profit purposes. ... Therefore, it is strictly prohibited to sell, license, lease, modify, copy, print, download, publish, distribute, publicly display, or prepare derivative works from any materials or content from this Website for public or commercial purposes without prior written consent from General Entertainment Authority in the Kingdom of Saudi Arabia.
...
Use any means, software, or procedure to interfere with or attempt to interfere with the proper functioning of the Website.
```

```text
# https://www.gea.gov.sa/ar/open-data/ (HTTP 200 HTML 83,173 bytes) + open-data-policy.pdf (200 application/pdf 417,943 bytes)
تتيح الهيئة العامة للترفيه من خلال هذه الصفحة بياناتها المفتوحة لجميع المستفيدين ...
المبدأ السابع: ترخيص البيانات المفتوحة — تخضع البيانات المفتوحة لترخيص يحدد الأساس النظامي والشروط والقيود المفروضة على الاستخدام.
# سياسة البيانات المفتوحة للمجموعات المفتوحة فقط؛ ليست ترخيصًا للوائح/الأخبار/PDF
```

```text
# Live sources (2026-12-26، Googlebot UA، TLS ssl_verify_result=0 بدون -k)
/ar/regulations/          200 text/html 111,660 chars (decompressed), 6 PDF links
/en/regulations/          200 text/html  97,569 chars, same 6 PDFs
/ar/media-center/news/    200 text/html 149,040 chars
/sitemap-ar-sa.xml        200 application/xml 247,866 chars; 1,750 <loc> (1,556 news, 6 announc)
sitemap.xml               200 sitemapindex -> ar-sa + en-us
llms.txt                  200 text/plain 6,672 bytes
/ar/rss.xml /ar/feed /ar/circulars -> 404; no gae entry in _data/feeds.json
/media/xp4ha35n/authority-regulations.pdf (range 0-1023) -> 206 application/pdf
/media/srrjms2s/violations-and-sanctions.pdf (range 0-1023) -> 206 application/pdf
POST /api/News/GetNews    200 application/json; items=9, pagesCount=186, pageSize=9, totalCount=1673
```

```text
# سلوك البروفايل والسكربتات
_data/fetch_profiles/gae.json fetch_urls[*].headers: "User-Agent: Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)"
common.UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36"
_no robots.txt fetch/Crawl-delay enforcement in common.py/inspect_websites.py/verify_site_profile.py/monitor.py/coverage_audit.py
verify_site_profile.py --live: [OK ] gae (الهيئة العامة للترفيه) | http=200 bytes=113098 candidates=0 kw=1
inspection_state.gae: status=failed http_status=403 error=http_403 (2026-12-22)
authority_probe.gae: ok=false http_status=200 error=blocked_waf tls_insecure=false
sweep_log.gae: checked=2026-12-21 found=[] «لا تعاميم داخل النافذة»
circulars.json (50) / manual_items.json (29): 0 عناصر gae/www.gea.gov.sa؛ لا assets محلية
bawadir_window/arbiter_items/watch_state: 0 ذكر لـ gae/gea.gov.sa/الترفيه
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id gae
```
