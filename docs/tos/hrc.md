# ToS & robots audit — hrc (هيئة حقوق الإنسان)

- **id:** `hrc`
- **authority:** هيئة حقوق الإنسان
- **listing:** https://hrc.gov.sa/
- **audited:** 2026-12-26
- **verdict:** **conditional** (robots.txt allows all used paths, ToS has no express scraping ban but restricts reproduction/redistribution and forbids interfering with proper operation or unreasonable load; no HRC content is re-hosted currently; residual risks: stale browser-solved F5/TSPD session cookie used from curl, spoofed Chrome UA, no programmatic robots/Crawl-delay enforcement, WAF challenge not detected as blocked, insecure TLS fallback, global bawadir ToS violation)

## Approach

راجعنا `_data/fetch_profiles/hrc.json`، `docs/fetch/hrc.md`، مدخل `hrc` في `_data/authorities.json`، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، و`_data/feeds.json` (خلاصة `hrc_rss`)، إضافةً إلى السكربتات ذات الصلة: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، `harvest_feeds.py`، و`bawadir_probe.py` (المجمّع المشترك الذي يحتوي عناصر hrc). لم يُعدَّل أي سكربت أو بروفايل.

**جرد المصادر والمسارات الحية على hrc.gov.sa:**
- البروفايل الرسمي (`html-with-headers`): `https://hrc.gov.sa/website/news?lang=ar` (قائمة الأخبار؛ الترقيم الموصوف `?lang=ar&page=1..25`؛ الصفحة 200 text/html 220,593 bytes والصفحة 1 220,633 bytes والصفحة 25 202,584 bytes بجلسة متصفح صالحة).
- الخلاصة الرسمية: `https://hrc.gov.sa/website/ar/rss` و`https://hrc.gov.sa/website/en/rss` (HTTP 200 application/rss+xml 25,342 bytes لكلٍّ؛ RSS 2.0 بـ35 عنصرًا ثابتًا كلها بتاريخ `Wed, 22 May 2024 17:00:38/39 +0300` وهي صفحات تنقّل لا أخبار/تعاميم؛ بعض روابطها إلى `www.hrc.gov.sa` و`e-services.hrc.gov.sa` ولا يتبعها أي سكربت).
- صفحة الإستراتيجيات والسياسات والأنظمة: `https://hrc.gov.sa/website/Strategies-Policies` (HTTP 200 text/html 252,183 bytes؛ 9 روابط PDF مميزة تحت `/storage/Strategies/` و`/storage/RegionalInstruments/`؛ مثال PDF `https://hrc.gov.sa/storage/Strategies/TffEIW10GY370DMx2kXT6Xmpq5GCkxGW5ruynn8L.pdf` أعاد HTTP 206 application/pdf 201 bytes لطلب مدى ويبدأ بـ `%PDF-1.5`).
- مركز المعرفة: `https://hrc.gov.sa/website/knowledge-center/200` (HTTP 200 text/html 199,422 bytes).
- قائمة الجهة: `https://hrc.gov.sa/` (و`https://hrc.gov.sa/website`؛ خلف تحدي F5؛ 200 text/html 5,774 bytes للتحدي عبر curl العادي).
- خريطة الموقع: `https://hrc.gov.sa/website/site-map` (HTTP 200 230,364 bytes) و`https://hrc.gov.sa/sitemap.xml` (HTTP 200 text/xml 11,307 bytes، 49 `<loc>`)؛ غير مستخدمة في البروفايل أو السكربتات.
- صفحات السياسات/الشروط التي فُحصت حيًا: `/website/terms-of-use` (222,324 bytes)، `/website/privacy-policy` (217,378 bytes)، `/website/open-data` (307,878 bytes)، `/website/Info-Rights` (201,792 bytes)، `/website/service-agreement` (196,345 bytes)، `/website/information-security-strategy` (189,345 bytes)؛ كلها HTTP 200 text/html.
- لا SharePoint `_api` مستخدم، ولا Strapi، ولا `_next/data`، ولا search proxy، ولا API JSON.
- مضيفات البروفايل/السكربتات الفعلية: `hrc.gov.sa` (ويعادل `www.hrc.gov.sa` في robots). `e-services.hrc.gov.sa` يظهر فقط كرابط داخل RSS ولا يُجلب.
- مجمّع مشترك يخص hrc: `bawadir.io` فقط (23 عنصرًا بمعرّف `regulator=hrc` في `_data/bawadir_window.json`، كلها Press Release؛ 3 منها يظهر في `coverage.json` مستبعدة). لا يوجد hrc في `watch_state.json` (رفوف يغطي sama/ia/moj/momah/hrsd فقط) ولا في `arbiter_items.json`.

**ملاحظة حية مهمة عن WAF/الكوكي:** الموقع خلف F5/TSPD يفرض تحدي JavaScript. الطلبات الحية بترويسات البروفايل المضمّنة (`Cookie: TSPD_101=...`) مع `common.UA` أعادت HTTP 200 text/html بحجم 5,774–5,791 bytes تحتوي `window.bobcmn` و`/TSPD/` ولا محتوى ولا روابط. نفس الطلب بكوكي متصفح صالحة من Chromium حديث مع UA Chrome 131 أعاد المحتوى، لكن نفس الكوكي مع `common.UA` (Chrome 122) أعادت 245 bytes «Request Rejected». TLS متحقق `ssl_verify_result=0` دون `-k`.

## Robots.txt

`https://hrc.gov.sa/robots.txt` و`https://www.hrc.gov.sa/robots.txt` → HTTP 200 `text/plain` (67 bytes) عند الجلب بجلسة متصفح صالحة (TLS متحقق):

```text
User-agent: *
Disallow:

Sitemap: https://hrc.gov.sa/sitemap.xml
```

- لا توجد أي قاعدة `Disallow` فعلية (القيمة فارغة) ولا `Crawl-delay`.
- وفق RFC 9309 (longest-match) فإن كل المسارات المستخدمة — `/website/news`, `/website/ar/rss`, `/website/en/rss`, `/website/Strategies-Policies`, `/website/knowledge-center/200`, `/storage/...pdf` — تطابق `User-agent: *` ومسموحة لكلٍّ من `common.UA` وأي UA في البروفايل. **لا يوجد أي مسار مستخدم محظور في robots.txt لـ hrc.**
- **قيد الوصول:** robots.txt نفسه خلف F5. طلب `curl` عادي دون جلسة متصفح يعيد HTTP 200 `text/html` (5,791 bytes) صفحة تحدّي (`window.bobcmn` + `/TSPD/`) وليس robots.txt؛ وبعض الترويسات/المسارات تعيد 245 bytes «Request Rejected». لذلك يستطيع زاحف عادي رؤية robots.txt فقط إذا تجاوز تحدي F5 (أو وصل عبر متصفح)، وهو ما لا يفعله أي سكربت في t3meem آليًا.
- `https://bawadir.io/robots.txt` → HTTP 200 `text/plain` (4,099 bytes): `User-agent: * / Allow: /` مع `Disallow: /api/` و`/en/signin` و`/en/browse?` و`/*?*partial=` و`/*?*count=` وغيرها، وكتل لزواحف AI. مسار `/en/regulators/hrc?...` مسموح في robots (لكنه ممنوع تعاقديًا في شروط bawadir).

## Terms of Service

**شروط الاستخدام وإخلاء المسؤولية** — `https://hrc.gov.sa/website/terms-of-use` (HTTP 200، 222,324 bytes؛ رابط في تذييل الموقع). الصفحة لا تمنع الحصد/الزحف الآلي بعبارة صريحة، لكنها تنص:

- «شروط الاستخدام»:
  > «إن الموقع الإلكتروني الخاص بهيئة حقوق الإنسان وما يتضمنه من خدمات ومواقع أخرى متشعبة منه متاح لاستخدامك الشخصي، ويخضع دخولك واستخدامك لبنود وشروط الاستخدام وفقاً للأنظمة المعمول بها في المملكة العربية السعودية، وكذلك يعد وصولك ودخولك إلى الموقع وخدماته موافقة دون قيد أو شرط على بنود وشروط الاستخدام، سواءً كنت مستخدماً مسجلاً أم لا»

- «القيود على الاستخدام»:
  > «استخدام أي وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لموقع الهيئة.
  > القيام بأي إجراء يفرض حملاً غير معقول أو كبير أو بصورة غير مناسبة على البنية التحتية لموقع الهيئة.»

- «حقوق الملكية»:
  > «ما لم ينص على خلاف ذلك، لا يجوز بيع خدمات الموقع ومواده أو ترخيصها أو تأجيرها أو تعديلها أو نسخها أو استنساخها أو إعادة طبعها أو تحميلها أو الإعلان عنها أو نقلها أو توزيعها أو عرضها بصورة علنية أو تحريرها أو إنشاء أعمال مشتقة منها للجمهور أو لأغراض تجارية، دون الحصول على الموافقة المسبقة من الإدارة العامة لتقنية المعلومات بالهيئة إلا للأغراض العلمية والبحثية ونشر الوعي فيجوز الاقتباس بشرط الإحالة إلى الموقع.
  > يمنع منعاً باتاً أي تعديل لأي من محتويات الموقع.»

- تذييل الموقع: «جميع الحقوق محفوظة لهيئة حقوق الانسان - المملكة العربية السعودية © 2026».

**سياسة الخصوصية** — `https://hrc.gov.sa/website/privacy-policy` (HTTP 200، 217,378 bytes، آخر تحديث 14/07/2026 — النسخة 2.0): تشرح جمع البيانات الشخصية والكوكيز ولا تمنع الحصد الآلي ولا تمنح رخصة إعادة نشر.

**سياسة حق الحصول على المعلومة** — `https://hrc.gov.sa/website/Info-Rights` (HTTP 200، 201,792 bytes): إطار لطلبات الوصول للمعلومات العامة مقابل رسوم ولا تتضمن منع حصد.

**سياسة البيانات المفتوحة** — `https://hrc.gov.sa/website/open-data` (HTTP 200، 307,878 bytes):

> «عدم تحريف البيانات المفتوحة أو تغيير محتواها أو مصدرها عند إعادة استخدامها.
> الإشارة بوضوح إلى مصدر البيانات (هيئة حقوق الإنسان) مع وضع رابط بوابتها الإلكترونية.
> عدم استخدام البيانات بطريقة تُوهم المستفيد بأن الهيئة تؤيد أو تعتمد أي نتائج أو تحليلات أو منتجات ناتجة عن إعادة استخدامها.»

وهي تخص البيانات المفتوحة/الإحصائية ولا ترخص إعادة نشر الأخبار أو الأنظمة أو التعاميم PDF.

**صفحات أخرى:** `https://hrc.gov.sa/website/service-agreement` (HTTP 200، 196,345 bytes) إتفاقية مستوى خدمة، و`https://hrc.gov.sa/website/information-security-strategy` (HTTP 200، 189,345 bytes) استراتيجية أمن معلومات؛ لا تمنع أي منهما الحصد الآلي.

**bawadir.io Terms** — `https://bawadir.io/en/terms` (HTTP 200، 23,827 bytes HTML مفكوك الضغط): البند 8 Acceptable use:

> "You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation."

## Findings

1. **Robots متسامح لكنه خلف WAF:** robots.txt يعيد 200 `text/plain` 67 bytes بـ`User-agent: *` و`Disallow:` فارغ و`Sitemap` فقط، بلا `Disallow` ولا `Crawl-delay`؛ كل المسارات المستخدمة مسموحة وفق RFC 9309. لكن الطلب العادي دون جلسة متصفح يعيد صفحة تحدي F5 (5,791 bytes HTML) لا robots.txt.
2. **الشروط لا تمنع الحصد الآلي صراحةً لكنها تقيد إعادة النشر:** `/website/terms-of-use` تحظر اعتراض التشغيل الصحيح وفرض حمل غير معقول، وتقصر الموقع على الاستخدام الشخصي، وتمنع النسخ/التحميل/إعادة النشر العلني/الأغراض التجارية دون موافقة مسبقة من الإدارة العامة لتقنية المعلومات، مع استثناء الاقتباس العلمي/البحثي/نشر الوعي بشرط الإحالة إلى الموقع، وتمنع أي تعديل. لذلك أي إعادة استضافة PDF/HTML كاملة علنًا قد تخالف الشروط؛ الحالة الحالية روابط/بيانات وصفية فقط.
3. **لا توجد إعادة استضافة حالية لـ hrc:** `_data/circulars.json` (50 عنصرًا) و`_data/manual_items.json` (29 عنصرًا) و`_data/feeds_window.json` (50 عنصرًا كلها `hrsd_news`) لا تحتوي أي ذكر لـ hrc.gov.sa أو هيئة حقوق الإنسان؛ ولا توجد أصول PDF/HTML لـ hrc. هذا يمنع تصنيف الحكم `noncompliant` الآن.
4. **البروفايل معطّل حاليًا وكوكي F5 منتهية:** الطلبات الحية بترويسات البروفايل مع `common.UA` تعيد 200 `text/html` بحجم 5,774–5,791 bytes (تحدّي `window.bobcmn`/`TSPD`) لكل المصادر بدل المحتوى. `verify_site_profile.py --live` أعطى `proven=true` زائفًا رغم أن كل المصادر أعادت صفحة التحدي، لأن `common.is_blocked_page` لا يكشف F5/TSPD ولا «Request Rejected»، ولأن فحص RSS احتسب `feeds=1` من صفحة التحدي.
5. **تجاوز تحدي WAF والاعتماد على جلسة متصفح:** البروفايل يلصق كوكي `TSPD_101` مستخرجة بعد حل تحدي JavaScript في Chromium/Playwright ثم يرسلها عبر curl. هذا تجاوز لتحدّي bot/WAF وليس جلبًا آليًا معتادًا، والكوكي مرتبطة بالجلسة/الـUA (نفس الكوكي عملت مع UA Chrome 131 وأعطت 245-byte «Request Rejected» مع `common.UA` Chrome 122)، ويتطلب تحديثًا يدويًا عند كل انتهاء. لا يوجد CAPTCHA/login/paywall bypass ولا بيانات مسجلة.
6. **RSS رسمي لكنه ثابت وغير قابل للجلب من harvest_feeds:** `/website/ar/rss` و`/website/en/rss` يعيدان 200 `application/rss+xml` 25,342 bytes، 35 عنصرًا ثابتًا كلها بتاريخ 2024-05-22 (صفحات تنقّل لا أخبار/تعاميم). `harvest_feeds.py` يستدعي `common.fetch` دون ترويسات/كوكي البروفايل فيتلقى 5,791-byte challenge ويستخرج 0 عناصر.
7. **سلوك مهذب نسبيًا لكن بلا التزام برمجي:** 4 مصادر في البروفايل، فحص يتبع حتى صفحتين (بترويسات البروفايل للمصادر ودونها للصفحات المكتشفة)، كاش TTL=900 ثانية، retries=1، timeout 20-35 ثانية، طلبات hrc متسلسلة داخل جهة واحدة (`threads=12` على مستوى الجهات)؛ لا SharePoint `_api` ولا Strapi ولا `_next/data` ولا search proxy ولا تنزيل تلقائي لـ PDF (`EXCLUDE_EXT`). لا يوجد فحص robots/Crawl-delay برمجيًا، و`common.insecure_fallback=True` يتيح `curl -k` صامتًا عند خطأ شهادة (TLS الحالي متحقق).
8. **GLOBAL/SHARED:** `bawadir_probe.py` يسحب bawadir.io رغم البند 8(b) الذي يمنع scrape/crawl/automated means والبند 8(a) الذي يمنع copy/republish/redistribute خارج الاستخدام الداخلي؛ `_data/bawadir_window.json` يضم 23 عنصر `regulator=hrc` (Press Release)، و`coverage.json` يعرض 3 منها مستبعدة. لا يوجد hrc في rufof أو arbiter items. تُسجَّل كمسألة مشتركة ولا تحدد حكم hrc لوجود بروفايل رسمي مباشر.

## Verdict

**conditional** — لا يوجد مسار محظور في robots.txt ولا بند شروط يمنع الحصد الآلي صراحةً، والأرشيف الحالي لا يعيد نشر أي محتوى لـ hrc. لكن المخاطر قائمة: كوكي `TSPD_101` منتهية ومبنية على حل تحدّي F5 في متصفح ثم إعادة استخدامها عبر curl (تجاوز WAF محتمل يتعارض مع بند اعتراض التشغيل الصحيح)، User-Agent مزيف وغير وصفي، عدم كشف صفحات التحدي/الرفض كحجب، غياب فحص robots/Crawl-delay برمجيًا، إمكانية TLS `-k` عبر `insecure_fallback`، وقيد الشروط على النسخ/التحميل/إعادة النشر العلني دون موافقة مسبقة. يجب إبقاء أي إضافة مستقبلية روابط وإسنادًا فقط ضمن استثناء الاقتباس العلمي/البحثي بشرط الإحالة، ومعالجة مخالفة bawadir المشتركة.

## Required changes / Mitigations

**مطلوب:**
- الإبقاء على الأرشيف خاليًا من إعادة نشر PDF/HTML الكامل لـ hrc، والاكتفاء بالروابط الرسمية والإسناد وحفظ حقل `source` لكل عنصر مستقبلي؛ أي إعادة نشر علنية تتطلب موافقة مسبقة من الإدارة العامة لتقنية المعلومات بالهيئة أو تندرج ضمن استثناء الاقتباس العلمي/البحثي/نشر الوعي بشرط الإحالة.
- التوقف عن الاعتماد على كوكي TSPD_101 منتهٍ/مُلصق يدويًا وعن حل تحدّي F5/TSPD في متصفح ثم إعادة إرساله عبر curl؛ طلب وصول/سماح رسمي من الهيئة أو استخدام مصدر عام رسمي دون تجاوز WAF، وعدم تحديث الكوكي يدويًا كحل دائم.
- استبدال User-Agent المزيف (Chrome 122) في `common.py` والبروفايل بوكيل وصفي مثل `t3meem-archive/1.0 (+contact)` وتجنب انتحال متصفح/بصمة.
- إضافة فحص برمجي لـ robots.txt واحترام Crawl-delay/تأخير مهذب قبل الطلبات، وتوسيع `common.is_blocked_page` ليشمل F5/TSPD (`bobcmn`) و«Request Rejected» حتى لا تُعد صفحات التحدي نجاحًا.
- تقييد `insecure_fallback` بحيث لا يُسمح بـ `curl -k` تلقائيًا إلا باستثناء موثق ومُسجّل.
- تمرير ترويسات البروفايل إلى الصفحات المكتشفة في `inspect_websites.py`، وتمريرها في `harvest_feeds.py` عند وجود البروفايل أو تعطيل `hrc_rss` حتى لا يُفسَّر تحدي F5 كخلاصة فارغة.
- إيقاف/تعديل سحب bawadir.io الآلي في `bawadir_probe.py` التزامًا بالبند 8(b) (GLOBAL/SHARED)، أو الحصول على إذن مناسب.

**تحسينات وقائية:**
- الإبقاء على الأرشيف الحالي خاليًا من أي إعادة استضافة لـ hrc، والاكتفاء بالروابط والبيانات الوصفية والعناوين المختصرة.
- حفظ رابط المصدر الرسمي وإشعار إسناد لهيئة حقوق الإنسان في كل صفحة/عنصر مستقبلي التزامًا بشرط الإحالة.
- الاستفادة من سياسة البيانات المفتوحة للبيانات الإحصائية فقط ضمن حدودها (الإسناد، رابط البوابة، عدم التحريف، عدم الإيحاء بتأييد الهيئة) وعدم اعتبارها ترخيصًا لإعادة نشر الأخبار/الأنظمة PDF.
- إبقاء الوتيرة منخفضة (كاش 900 ثانية، retries=1، طلبات متسلسلة للجهة)، وعدم توسيع الترقيم إلى 25 صفحة دون تأخير وسقف، وعدم تنزيل PDFs آليًا أثناء الفحص.
- مراجعة دورية لـ `/website/terms-of-use` و`/website/open-data` وrobots.txt (عبر متصفح/جلسة رسمية) وتسجيل النتيجة في `_data/sweep_log.json`.

## Evidence quotes

```text
# https://hrc.gov.sa/robots.txt (HTTP 200, text/plain, 67 bytes، بجلسة متصفح صالحة)
User-agent: *
Disallow:

Sitemap: https://hrc.gov.sa/sitemap.xml
# بدون جلسة: HTTP 200, text/html, 5791 bytes، صفحة تحدّي F5 تحتوي window.bobcmn و/TSPD/
```

```text
# https://hrc.gov.sa/website/terms-of-use (HTTP 200, 222,324 bytes)
إن الموقع الإلكتروني الخاص بهيئة حقوق الإنسان وما يتضمنه من خدمات ومواقع أخرى متشعبة منه متاح لاستخدامك الشخصي، ويخضع دخولك واستخدامك لبنود وشروط الاستخدام وفقاً للأنظمة المعمول بها في المملكة العربية السعودية، وكذلك يعد وصولك ودخولك إلى الموقع وخدماته موافقة دون قيد أو شرط على بنود وشروط الاستخدام
```

```text
# https://hrc.gov.sa/website/terms-of-use (HTTP 200, 222,324 bytes)
استخدام أي وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لموقع الهيئة.
القيام بأي إجراء يفرض حملاً غير معقول أو كبير أو بصورة غير مناسبة على البنية التحتية لموقع الهيئة.
```

```text
# https://hrc.gov.sa/website/terms-of-use (HTTP 200, 222,324 bytes)
ما لم ينص على خلاف ذلك، لا يجوز بيع خدمات الموقع ومواده أو ترخيصها أو تأجيرها أو تعديلها أو نسخها أو استنساخها أو إعادة طبعها أو تحميلها أو الإعلان عنها أو نقلها أو توزيعها أو عرضها بصورة علنية أو تحريرها أو إنشاء أعمال مشتقة منها للجمهور أو لأغراض تجارية، دون الحصول على الموافقة المسبقة من الإدارة العامة لتقنية المعلومات بالهيئة إلا للأغراض العلمية والبحثية ونشر الوعي فيجوز الاقتباس بشرط الإحالة إلى الموقع.
يمنع منعاً باتاً أي تعديل لأي من محتويات الموقع.
```

```text
# https://hrc.gov.sa/website/open-data (HTTP 200, 307,878 bytes)
عدم تحريف البيانات المفتوحة أو تغيير محتواها أو مصدرها عند إعادة استخدامها.
الإشارة بوضوح إلى مصدر البيانات (هيئة حقوق الإنسان) مع وضع رابط بوابتها الإلكترونية.
عدم استخدام البيانات بطريقة تُوهم المستفيد بأن الهيئة تؤيد أو تعتمد أي نتائج أو تحليلات أو منتجات ناتجة عن إعادة استخدامها.
```

```text
# https://hrc.gov.sa/website/ar/rss (HTTP 200, application/rss+xml, 25,342 bytes)
<?xml version="1.0" encoding="UTF-8" ?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"
# 35 عنصرًا ثابتًا بتاريخ Wed, 22 May 2024 17:00:38/39 +0300؛ /website/en/rss بنفس الحجم
```

```text
# https://hrc.gov.sa/website/news?lang=ar (بجلسة متصفح UA Chrome 131: HTTP 200, text/html, 220,593 bytes)
# بترويسات البروفايل الحالية: HTTP 200, text/html, 5791 bytes — window["bobcmn"] ... /TSPD/3000
# CURL size مع --compressed: الرابط الحي للـ PDF (range 0-200) HTTP 206 application/pdf: %PDF-1.5
```

```text
# https://bawadir.io/en/terms (HTTP 200, 23,827 bytes HTML مفكوك الضغط)
8. Acceptable use You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.
```

```text
# https://bawadir.io/robots.txt (HTTP 200, text/plain, 4099 bytes نص مفكوك الضغط)
User-agent: *
Allow: /
Disallow: /api/
Disallow: /en/signin
# مسار /en/regulators/hrc?... مسموح في robots لكنه ممنوع تعاقديًا في شروط bawadir البند 8(b)
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id hrc
```
