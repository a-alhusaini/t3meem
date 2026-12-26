# ToS & robots audit — edaa (مركز إيداع الأوراق المالية وتداول السعودية)

- **id:** `edaa`
- **authority:** مركز إيداع الأوراق المالية وتداول السعودية (Saudi Exchange / Tadawul / Edaa)
- **listing:** https://www.saudiexchange.sa/
- **audited:** 2026-12-26
- **verdict:** **conditional** (الموقع وrobots والشروط محجوبة بـ Akamai WAF 403 من بيئة الفحص؛ لا جلب آلي ناجح ولا مخالفة robots مثبتة، لكن شروط «الإخطار القانوني» تمنع صراحةً نسخ/حفظ المحتوى في موقع آخر أو نظام استرجاع إلكتروني أو استخلاص البيانات دون موافقة كتابية مسبقة؛ يلزم توثيق/تحقق يدوي من شبكة غير محجوبة وعدم تجاوز الحجب أو إعادة النشر)

## Approach

راجعنا `_data/fetch_profiles/edaa.json`، `docs/fetch/edaa.md`، مدخل `edaa` في `_data/authorities.json`، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، `_data/feeds.json`، `_data/feeds_window.json`، `_data/authority_probe.json`، `_data/inspection_state.json`، `_data/sweep_log.json`، `_data/coverage.json`، `_data/circulars.json`، `_data/manual_items.json`، ومكوّنات المجمّعات (`_data/bawadir_window.json`، `_data/arbiter_items.json`، `_data/watch_state.json`). كما راجعنا السكربتات: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، `probe_authorities.py`. أُجري الفحص الحي عبر `curl` وPython لـ robots.txt والصفحة الرئيسية وصفحة إعلانات المصدرين وتفاصيل الإعلان وsitemap ومسارات الشروط والمضيفات البديلة، إضافةً إلى أرشيف Wayback للتحقق من نص الإخطار القانوني وسياسة الاستخدام المقبول. لم يُعدَّل أي سكربت أو بروفايل أو مصدر.

**جرد المصادر المستخدمة فعليًا:**

- **الإدراج الرسمي:** `https://www.saudiexchange.sa/` — HTTP 403 `text/html` 374 bytes (Akamai Access Denied).
- **`_data/fetch_profiles/edaa.json` (strategy=`blocked`، fetch_urls الأربعة، كلها على `www.saudiexchange.sa`):**
  - `https://www.saudiexchange.sa/wps/portal/saudiexchange/newsandreports/issuer-news/issuer-announcements?locale=ar` — HTTP 403، 479 bytes.
  - `https://www.saudiexchange.sa/wps/portal/saudiexchange/newsandreports/issuer-news/issuer-announcements/issuer-announcements-details/?anId=99310&anCat=1&cs=8200&locale=ar` — HTTP 403، 525 bytes.
  - `https://www.saudiexchange.sa/robots.txt` — HTTP 403، 388 bytes.
  - `https://www.saudiexchange.sa/wps/portal/saudiexchange/hidden/sitemap?locale=en` — HTTP 403، 434 bytes.
  - إضافةً إلى `https://www.saudiexchange.sa/sitemap.xml` — HTTP 403، 389 bytes.
- **المضيفات البديلة المذكورة في ملاحظات البروفايل (فحص يدوي فقط، لا سكربت يستخدمها):**
  - `https://www.tadawul.com.sa/robots.txt` → 301/302 إلى `https://www.saudiexchange.sa/wps/portal/tadawul/home/` ثم HTTP 403 (414 bytes).
  - `https://www.edaa.sa/robots.txt` — HTTP 403، 379 bytes.
  - `https://www.edaa.com.sa/robots.txt` → 302 إلى `https://www.edaa.sa/robots.txt` ثم HTTP 403، 379 bytes.
  - `https://fi.saudiexchange.sa/robots.txt` — HTTP 403، 387 bytes.
  - `https://www.tadawulgroup.sa/robots.txt` — HTTP 403، 387 bytes.
  - `saudiexchange.sa` (بدون www) و`api.saudiexchange.sa` لا يُحلان في DNS.
- **السكربتات:** لا يوجد سكربت مخصص لـ edaa. `common.py` هو طبقة curl/cache (UA مزيف Chrome/122، كاش 900s، retries=1، insecure_fallback إلى `-k`)؛ `inspect_websites.py` و`verify_site_profile.py --live` و`probe_authorities.py` تجلب الإدراج فقط لأن البروفايل `blocked`؛ `monitor.py`/`ci.sh` يشغّلان الفحص الدوري؛ `coverage_audit.py` يقرأ `auth:edaa` من البيانات المحفوظة ولا يجلب الموقع.
- **`_data/feeds.json`:** لا مدخل لـ edaa؛ `discovered.feeds=[]` في البروفايل؛ لا يمكن تأكيد وجود RSS/Atom/API بسبب 403.
- **العنصر اليدوي:** `ia-reinsurance-cession` في `_data/circulars.json` و`_data/manual_items.json` يشير إلى `https://www.saudiexchange.sa/wps/portal/saudiexchange/newsandreports/issuer-news/issuer-announcements/issuer-announcements-details/?anId=99310&anCat=1&cs=8200&locale=ar` كمصدر، وملاحظته تنص أن اللقطة من تغطية أرقام لأن الرابط الرسمي يحجب الوصول الآلي.
- **المجمّعات:** لا عناصر لـ edaa في `bawadir_window.json` أو `arbiter_items.json` أو `watch_state.json`؛ الإشارة `nca-edaaeb400ac0` في `bawadir_window.json` تخص جهة NCA (`regulator=nca`) وليست تداول/إيداع. لا مكوّن مجمّع لهذه الجهة.

## Robots.txt

جميع نداءات robots.txt تعيد **HTTP 403** من Akamai (`Access Denied`، `akamai-cache-status: Error from child`) ولا تعيد ملف robots:

- `https://www.saudiexchange.sa/robots.txt` — HTTP 403، `text/html`، 388 bytes.
- `https://www.tadawul.com.sa/robots.txt` — 301/302 إلى `https://www.saudiexchange.sa/wps/portal/tadawul/home/` ثم 403، 414 bytes.
- `https://www.edaa.sa/robots.txt` — 403، 379 bytes؛ و`www.edaa.com.sa/robots.txt` → 302 إلى `edaa.sa` ثم 403.
- `https://fi.saudiexchange.sa/robots.txt` — 403، 387 bytes.
- `https://www.tadawulgroup.sa/robots.txt` — 403، 387 bytes.

**النتيجة:** حالة robots لكل المكوّنات = `unreachable`، ولا يمكن تطبيق RFC 9309 longest-match ولا قراءة أي `Allow`/`Disallow`/`Crawl-delay`؛ `crawl_delay_seconds=null`. لقطة Wayback `20261002071127` من `robots.txt` (HTTP 200، 718 bytes) هي أيضًا صفحة WAF «Request Rejected» وليست ملف robots. لا توجد قاعدة robots محظورة مثبتة، لكن غياب robots.txt لا يعني السماح الضمني؛ يوجد خطر عدم إمكانية التحقق. `common.UA` وترويسات البروفايل (Chrome/122) لا تعطي أي قاعدة خاصة.

## Terms of Service

صفحات الشروط الرسمية تعيد **HTTP 403** مباشرة من بيئة الفحص (مثل `legal_notice` و`acceptable-use-policy`)، لكن نص الشروط الرسمي مؤكد عبر:
- لقطة Wayback `20230601012549` لصفحة `https://www.saudiexchange.sa/wps/portal/saudiexchange/hidden/legal_notice` — HTTP 200، 397,290 bytes.
- فهرس البحث لصفحات الموقع الرسمية الحية (العربية والإنجليزية) لـ «الإخطار القانوني»، «سياسة الاستخدام المقبول»، «إخلاء المسؤولية»، «استثمر بوعي»، وإخطار معلومات السوق.

**أبرز البنود:**

- **الإخطار القانوني (Legal Notice):**
  - «يحظر على مستخدم الموقع نسخ أو حفظ أي جزء من هذا الموقع أو محتوياته في أي موقع آخر أو حفظه في أي نظام إلكتروني عام أو خاص لاستخلاص البيانات بدون موافقة خطية مسبقة من تداول.»
  - "You do not have any right to copy, print or download any content from this website other than for personal use. ... You must not reproduce or store any part of this website or its content in any other website or include it in any public or private electronic retrieval system or service without the prior written consent of Tadawul."
  - «ويمكن تعليق الوصول إلى هذا الموقع بشكل مؤقت أو دائم بدون سابق إنذار»، والمحتوى «كما هو» بدون ضمانات.
- **سياسة الاستخدام المقبول (Acceptable Use Policy):** لا تمنع scraping/crawling بعبارة صريحة، لكنها تنص: «no unauthorized activity will be performing such but not limited to vulnerability scan or penetration test to gain unauthorized resources» وتحمّل المستخدم مسؤولية التصفح وتنزيل المواد.
- **إخطار معلومات السوق (main-market-watch):** «يُسمح للأفراد بالوصول إلى المعلومات ... واستخدامها لأغراض شخصية وغير تجارية فقط. يتطلب أي استخدام تجاري الحصول على الترخيص ... ويحظر على الشركات أو المؤسسات إعادة توزيع أو إعادة نشر أو استخدام المعلومات بأي شكل من الأشكال دون الحصول على الترخيص اللازم، ويشمل ذلك ... التحليل، وإنشاء بيانات مشتقة، وإعادة البيع، أو دمج المعلومات في أي منتجات أو خدمات تجارية.»
- **استثمر بوعي:** «لا يحق لمستخدم الموقع نسخ أو طباعة أو تحميل أي من محتوياته، ولا يحق له نسخ أو حفظ أي جزء من هذا الموقع أو محتوياته في أي موقع آخر أو حفظه في أي نظام إلكتروني عام أو خاص لاستخلاص البيانات بدون موافقة خطية مسبقة من تداول السعودية.»
- **الخصوصية/إخلاء المسؤولية:** إشعار الخصوصية يعالج البيانات الشخصية ولا يرخّص الزحف؛ إخلاء المسؤولية يذكر أن الدخول للموقع موافقة على الشروط.

**الخلاصة:** لا يوجد بند يذكر «scraping/crawling/robot» بالاسم في السياسات التي اطّلعنا عليها، لكن الإخطار القانوني يمنع صراحةً النسخ/الحفظ/إعادة النشر/الإدراج في نظام استرجاع إلكتروني أو خدمة أو استخلاص البيانات دون موافقة كتابية مسبقة، وهو قيد قوي على أي أرشفة أو إعادة استضافة.

## Findings

1. **لا جلب آلي ناجح ولا مخالفة robots مثبتة:** كل المسارات المذكورة في البروفايل والإدراج تعيد HTTP 403 من Akamai؛ لا يوجد مسار محظور مثبت لأن robots.txt نفسه غير متاح (403) ولا يمكن تقييم قواعده.
2. **البروفايل يستخدم استراتيجية `blocked`:** `inspect_websites.py` و`verify_site_profile.py` و`probe_authorities.py` تجلب الإدراج فقط وتفشل بـ `http_403`؛ `inspection_state.json` يسجل `status=failed` و`http_403` بتاريخ 2026-12-22، و`probe_authorities.py` يصنف `fetch-failed`. لا يوجد أي سكربت مخصص لـ edaa في المشروع.
3. **شروط حقوق نشر صريحة:** الإخطار القانوني يحظر نسخ/حفظ/إعادة نشر محتوى الموقع في أي موقع آخر أو نظام استرجاع إلكتروني أو خدمة أو لاستخلاص البيانات دون موافقة كتابية مسبقة من تداول. الأرشيف الحالي لا يعيد استضافة أي PDF أو HTML من `www.saudiexchange.sa`، لذا لا توجد مخالفة نشر فعلية حاليًا، لكن أي تشغيل مستقبلي أو أرشفة كاملة تتطلب إذنًا.
4. **سلوك الجالب:** `common.UA` وترويسات البروفايل تستخدمان Chrome/122 مزيفًا وغير وصفي؛ لا يوجد فحص robots/Crawl-delay برمجيًا؛ `common.fetch_page` فيه `insecure_fallback=True` إلى `curl -k` لكنه لم يُستخدم لأن TLS سليم (الفشل 403 من WAF وليس شهادة). لا توجد محاولة تجاوز CAPTCHA/login/paywall/WAF ولا ترويسات خفية. الوتيرة منخفضة: كاش 900s، `retries=1`، مصدر واحد متسلسل، بلا تنزيل PDF آلي (`EXCLUDE_EXT`).
5. **إعادة النشر/الإسناد:** لا توجد ملفات لـ edaa في الأرشيف. العنصر اليدوي `ia-reinsurance-cession` يستشهد برابط تداول كمصدر لكن ملاحظته توضح أن اللقطة الكاملة (`assets/html/ia-reinsurance-cession.html`، 548,100 bytes) من تغطية أرقام؛ يجب الحفاظ على هذا التوضيح وعدم استبداله بمحتوى منسوخ من تداول.
6. **لا خلاصات ولا مجمّعات:** `_data/feeds.json` بلا edaa، والمجمّعات بلا عناصر edaa؛ الإشارة `nca-edaaeb400ac0` تخص NCA.

## Verdict

**conditional** — الموقع الرسمي وrobots.txt وصفحات الشروط محجوبة بالكامل بـ HTTP 403 من Akamai من بيئة الفحص، والبروفايل استراتيجيته `blocked` ولا يوجد أي سكربت زحف ناجح أو مسار robots محظور مثبت، والأرشيف لا يعيد استضافة محتوى تداول. لكن الشروط الرسمية (الإخطار القانوني) تمنع صراحةً نسخ/حفظ/إعادة نشر المحتوى في موقع آخر أو نظام استرجاع إلكتروني أو استخلاص البيانات دون موافقة كتابية مسبقة، كما أن robots غير قابل للتحقق وUA مزيف وغياب فحص robots برمجيًا وfallback TLS `-k` مخاطر قائمة. لذلك الحكم `conditional` مع ضرورة التحقق اليدوي من شبكة غير محجوبة وعدم تجاوز الحجب أو إعادة النشر دون إذن.

## Required changes / Mitigations

**مطلوب لإدارة المخاطر:**
1. إبقاء `edaa` على استراتيجية `blocked` وعدم محاولة تجاوز حجب Akamai (لا تغيير شبكة/IP ولا ترويسات خفية ولا `curl -k`) للحصول على robots.txt أو الصفحات.
2. قبل أي تشغيل آلي مستقبلي: جلب `https://www.saudiexchange.sa/robots.txt` من شبكة غير محجوبة وتقييم كل مسار وفق RFC 9309 واحترام `Disallow`/`Crawl-delay`، ثم تحديث البروفايل والملف بعد التحقق.
3. الحصول على موافقة كتابية مسبقة من تداول السعودية قبل أي زحف آلي أو أرشفة/إعادة نشر لمحتوى الموقع، التزامًا بالإخطار القانوني الذي يحظر النسخ/الحفظ/الاستخلاص دون إذن.
4. استبدال User-Agent المزيف (Chrome/122) بوكيل وصفي مثل `t3meem-archive/1.0 (+contact/URL)`، وإضافة فحص robots برمجيًا في `common.fetch_page`، وتوثيق/تقييد أي سقوط TLS `-k`.
5. عدم إعادة استضافة PDF/HTML من `www.saudiexchange.sa` علنًا دون إذن، وتوضيح أن لقطة `ia-reinsurance-cession` مصدرها أرقام لا تداول.

**تخفيفات (لم تُعدّل أي ملفات في هذه المهمة):**
- الاكتفاء حاليًا بالروابط الرسمية والإسناد لـ «مركز إيداع الأوراق المالية وتداول السعودية» وعدم إعادة استضافة محتوى تداول.
- إبقاء الوتيرة منخفضة (كاش 900s، `retries=1`، طلب واحد للإدراج، بلا تنزيل PDFs).
- مراقبة توفر robots والشروط دوريًا من مصدر غير محجوب، وعدم إضافة أي مسار/API غير موثق عند أي تفعيل مستقبلي.
- عدم استخدام `-k` أو أي ترويسة/بروكسي لتجاوز الحجب.

## Evidence quotes

```text
# https://www.saudiexchange.sa/robots.txt (HTTP 403, text/html, 388 bytes)
<TITLE>Access Denied</TITLE>
You don't have permission to access "http://www.saudiexchange.sa/robots.txt" on this server.
Reference #18.63b71402.1798301145.59060547
akamai-cache-status: Error from child
```

```text
# https://www.saudiexchange.sa/ (HTTP 403, 374 bytes)
# .../issuer-announcements?locale=ar (HTTP 403, 479 bytes)
# .../issuer-announcements-details/?anId=99310&anCat=1&cs=8200&locale=ar (HTTP 403, 525 bytes)
# .../hidden/sitemap?locale=en (HTTP 403, 434 bytes)
# https://www.saudiexchange.sa/sitemap.xml (HTTP 403, 389 bytes)
Access Denied (Akamai) — لا جلب ناجح لأي مسار.
```

```text
# https://www.edaa.sa/robots.txt (HTTP 403, 379 bytes)
# https://www.edaa.com.sa/robots.txt -> 302 -> https://www.edaa.sa/robots.txt -> 403
# https://www.tadawul.com.sa/robots.txt -> 302 -> https://www.saudiexchange.sa/wps/portal/tadawul/home/ -> 403
# https://fi.saudiexchange.sa/robots.txt (HTTP 403, 387 bytes)
Access Denied (Akamai) على جميع المضيفات البديلة.
```

```text
# https://www.saudiexchange.sa/wps/portal/saudiexchange/hidden/legal_notice?locale=ar (الجلب المباشر 403؛ النص من فهرس البحث الرسمي)
يحظر على مستخدم الموقع نسخ أو حفظ أي جزء من هذا الموقع أو محتوياته في أي موقع آخر أو حفظه في أي نظام إلكتروني عام أو خاص لاستخلاص البيانات بدون موافقة خطية مسبقة من تداول.
```

```text
# لقطة Wayback 20230601012549 لـ .../hidden/legal_notice (HTTP 200, 397,290 bytes)
You do not have any right to copy, print or download any content from this website other than for personal use. Any copies made for this purpose must retain all copyright and other proprietary notices in the same form and manner as displayed on the original (i.e. © Tadawul).
You must not reproduce or store any part of this website or its content in any other website or include it in any public or private electronic retrieval system or service without the prior written consent of Tadawul.
```

```text
# https://www.saudiexchange.sa/wps/portal/saudiexchange/hidden/acceptable-use-policy?locale=en (الجلب المباشر 403؛ النص مؤكد عبر Wayback وفهرس البحث)
By continuing to use this website, the user agrees that all actions including browsing, downloading materials, and submitting information falls under that user’s responsibility and no unauthorized activity will be performing such but not limited to vulnerability scan or penetration test to gain unauthorized resources.
```

```text
# https://www.saudiexchange.sa/wps/portal/saudiexchange/ourmarkets/main-market-watch/theoritical-market-watch-today?locale=ar
يُسمح للأفراد بالوصول إلى المعلومات المتاحة على موقع تداول واستخدامها لأغراض شخصية وغير تجارية فقط. يتطلب أي استخدام تجاري الحصول على الترخيص ذي العلاقة، ويحظر على الشركات أو المؤسسات إعادة توزيع أو إعادة نشر أو استخدام المعلومات بأي شكل من الأشكال دون الحصول على الترخيص اللازم، ويشمل ذلك، على سبيل المثال لا الحصر، التحليل، وإنشاء بيانات مشتقة، وإعادة البيع، أو دمج المعلومات في أي منتجات أو خدمات تجارية
```

```text
# العنصر اليدوي ia-reinsurance-cession (لا يستخدمه أي سكربت)
source = https://www.saudiexchange.sa/.../issuer-announcements-details/?anId=99310&anCat=1&cs=8200&locale=ar
note = «النسخة المحفوظة من تغطية أرقام (الرابط الرسمي يحجب الوصول الآلي)»
assets/html/ia-reinsurance-cession.html = 548,100 bytes (لقطة كاملة من أرقام، ليست من تداول)
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id edaa
```
