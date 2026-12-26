# تدقيق الامتثال لشروط الاستخدام وrobots.txt — هيئة الرقابة ومكافحة الفساد (`nazaha`)

**تاريخ التدقيق:** 2026-12-26  
**الجهة:** هيئة الرقابة ومكافحة الفساد (نزاهة) — `nazaha`  
**الموقع الرسمي:** <https://www.nazaha.gov.sa/>  
**الحكم:** `conditional` (مشروط)

## Approach / المنهجية

فُحصت الملفات التالية: `_data/fetch_profiles/nazaha.json`، `docs/fetch/nazaha.md`، مدخل `nazaha` في `_data/authorities.json`، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، و`_data/feeds.json` (لا يحتوي أي مدخل للجهة)، والسكربتات التي تتعامل مع الموقع: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، إضافة إلى `probe_authorities.py` و`harvest_feeds.py` و`harvest_arbiter.py`/`bawadir_probe.py`/`watch_indexes.py`. كما فُحصت لقطات المجمّعات (`_data/arbiter_items.json`، `_data/bawadir_window.json`، `_data/watch_state.json`، `_data/feeds_window.json`): **لا تظهر `nazaha` أو «نزاهة» فيها إطلاقًا**، ولا يوجد عنصر مؤرشف للجهة في `_data/circulars.json` أو `_data/manual_items.json` (0 تطابق).

الفحص الحي جرى في 2026-12-26 عبر `curl` وPython. TLS على `www.nazaha.gov.sa` و`nazaha.gov.sa` لا يتحقق بمخزن النظام (`curl: (60) SSL certificate problem: unable to get local issuer certificate`، `ssl_verify_result=20`)، فجرى الجلب بـ`curl -k` مع تسجيل ذلك كملاحظة امتثال. لم يُعدَّل أي سكربت أو بروفايل.

### جرد المصادر والـendpoints الحية

المضيف المباشر المستخدم هو `www.nazaha.gov.sa` فقط (و`nazaha.gov.sa` يشير لنفس الخادم IP `66.9.136.168` ويعيد نفس `robots.txt`). لا سكربت حاصد مخصص لـ`nazaha`.

- **`_data/authorities.json`:** `method: manual`، `listing: https://www.nazaha.gov.sa/` (HTTP 200، 82,856 bytes مع `curl -k`).
- **`_data/fetch_profiles/nazaha.json` (استراتيجية `html-listing`، `headers: ["User-Agent: Mozilla/5.0"]`):**
  - `https://www.nazaha.gov.sa/News` — HTTP 200، `text/html; charset=utf-8`، 82,744 bytes.
  - `https://www.nazaha.gov.sa/News?PageNumber=1` — HTTP 200، 82,761 bytes؛ `?PageNumber=29` — HTTP 200، 60,523 bytes (`?PageNumber=0` يعيد 200 أيضًا).
  - `https://www.nazaha.gov.sa/PageDetails/rules` — HTTP 200، 61,628 bytes.
  - `https://www.nazaha.gov.sa/PageDetails/financial-settlement-rules` — HTTP 200، 64,444 bytes.
  - `discovered.circular_urls` (روابط `/News/<slug>` مسجلة ولا يجلبها سكربت مخصص): `new-8636` (HTTP 200، 85,653 bytes)، `news-8626`، `president-of-the-oversight-and-anti-corruption-authority-2`، `saudi-arabia-kazakhstan-sign-mou-on-preventing-corruption`، `news-1008`، `news-1009`.
  - `inspect_websites.py` يجلب `fetch_urls` الثلاثة ثم قد يتبع حتى صفحتين داخليتين (`follow=2`) من روابط `/News/<slug>`؛ `verify_site_profile.py --live` يجلب `fetch_urls` فقط؛ `probe_authorities.py` يجلب الإدراج فقط.
- **`_data/feeds.json`:** لا مدخل ولا خلاصة RSS/Atom لـ`nazaha`. لا JSON API عام ولا SharePoint `_api` ولا `_next/data` ولا Strapi ولا search proxy مستخدم. `/api/news` و`/api/PageDetails/rules` و`/Circulars` كلها HTTP 404.
- **`sitemap.xml`:** `https://www.nazaha.gov.sa/sitemap.xml` — HTTP 200، `text/xml`، 148,792 bytes، 283 عنصر `<loc>` لصفحات `/PageDetails/...` و`/News/...` فقط ولا يسرد أي PDF أو تعاميم. `/Sitemap` (HTTP 200 HTML، 241,333 bytes) خريطة موقع ظهرت في `authority_probe` فقط ولا يستخدمها البروفايل.
- **المجمّعات:** `nazaha` غير موجود في أي من `arbiter_items.json` و`bawadir_window.json` و`watch_state.json` و`feeds_window.json`، فلا توجد مكوّنات مجمّعات ولا مسألة GLOBAL/SHARED مرتبطة به.
- **سكربتات مشتركة:** `inspect_websites.py` و`monitor.py` يشغلان `ThreadPoolExecutor(12)` على مستوى جميع الجهات، مع `follow=2`، كاش 900s، `retries=1`، `timeout=20–25s`. `coverage_audit.py` يقرأ `inspection_state` محليًا ولا يجلب `nazaha`. `common.fetch_page` يستخدم GET عام مع كاش و`insecure_fallback=True`.

## Robots.txt

تم الفحص الحي في 2026-12-26:

- `https://www.nazaha.gov.sa/robots.txt` → **HTTP 200** `text/plain`، 88 bytes، IP `66.9.136.168`، `Last-Modified: Mon, 05 Oct 2026 11:46:58 GMT`.
- `https://nazaha.gov.sa/robots.txt` → **HTTP 200** `text/plain`، 88 bytes، نفس المحتوى.

```text
User-agent: *
Allow: /

Disallow: /api/


Sitemap: https://www.nazaha.gov.sa/sitemap.xml
```

- **Crawl-delay:** غير موجود (`null`).
- **تقييم RFC 9309 longest-match:** المجموعة الوحيدة `User-agent: *` تنطبق على `common.UA` (Chrome/122 المزيف) وعلى ترويسة البروفايل `User-Agent: Mozilla/5.0` وعلى أي UA وصفي. المسارات المستخدمة — `/`، `/News`، `/News?PageNumber=N`، `/News/<slug>`، `/PageDetails/rules`، `/PageDetails/financial-settlement-rules`، وكذلك صفحات الشروط `/Terms` و`/Privacy` و`/PageDetails/open-data` و`/PageDetails/service-level-agreement` — تطابق `Allow: /` ولا تطابق `Disallow: /api/`، فهي **مسموحة**. المسار `/api/` وحده محظور ولا يستخدمه أي سكربت؛ `/api/news` و`/api/PageDetails/rules` يعيدان HTTP 404. **لا يوجد أي مسار مستخدم Disallowed.**
- **TLS:** الجلب المتحقق يفشل `exit 60` (`unable to get local issuer certificate`، `ssl_verify_result=20`) على كلا المضيفين؛ الجلب بـ`-k` يعيد HTTP 200. `_data/inspection_state.json` يسجل `nazaha.tls_insecure=true` بتاريخ 2026-12-22.

## Terms of Service / شروط الاستخدام

وُجدت الشروط الرسمية على الموقع العامل:

- **شروط الاستخدام الآمن:** `https://www.nazaha.gov.sa/Terms` — HTTP 200، 62,381 bytes. تنطبق على `www.nazaha.gov.sa` وجميع النطاقات الفرعية.
- **اتفاقية مستوى الخدمة (شروط الاستخدام + القيود على الاستخدام + الروابط):** `https://www.nazaha.gov.sa/PageDetails/service-level-agreement` — HTTP 200، 60,453 bytes، آخر تحديث 2024/09/09 14:40:43.
- **سياسة الخصوصية:** `https://www.nazaha.gov.sa/Privacy` — HTTP 200، 67,333 bytes.
- **البيانات المفتوحة:** `https://www.nazaha.gov.sa/PageDetails/open-data` — HTTP 200، 70,119 bytes؛ تعرض روابط ملفات إحصاءات دون نص ترخيص إعادة استخدام ظاهر.
- **منصة البيانات المفتوحة (رابط خارجي في التذييل):** `https://open.data.gov.sa/ar/publishers/8f3ec40a-dde7-412b-a0ac-bdb2e16db81a` و`https://open.data.gov.sa/robots.txt` كلاهما يعيد HTTP 200 بحجم 244 bytes لكنه صفحة WAF: `Request Rejected ... The requested URL was rejected ... Your support ID is: ...`؛ لا يمكن قراءة شروط المنصة آليًا، والسكربت لا يستخدم هذا المضيف.

**الخلاصة:** لا توجد عبارة صريحة تمنع scraping/crawling/bots أو الحصد الآلي. لكن الشروط:

1. تمنع «محاولة التدخل في عملية تشغيل الموقع أو الوظائف الخاصة به، بما في ذلك استخدام أي برامج أو إجراءات أو أجهزة بهدف التدخل في الموقع».
2. تمنع «اتخاذ أي إجراء ينجم عنه تحميل مفرط أو غير معقول على البنية التحتية الأساسية للموقع» (وتكرره سياسة الخصوصية واتفاقية مستوى الخدمة).
3. تمنع «الوصول إلى البيانات التي لا يُقصد تقديمها للمستخدم أو الزائر، أو الدخول على خادم أو حساب لا يُصرّح للمستخدم بالدخول عليه» و«الوصول غير المسموح به للموقع سواء من خلال استخدام كلمة مرور زائفة، أو تحريف هويتك».
4. تؤكد في «حقوق الملكية الفكرية» أن تصميم الموقع وصوره وشعاراته وقواعد بياناته ملك لنزاهة و«لا يحق لأي جهة أو أي فرد استخدامها بأي شكل من الأشكال»، وأن نزاهة «هي المالك الوحيد لحقوق الطبع والنشر فيما يخص جميع المحتوى المعروض على هذا الموقع»، وأن «جميع المعلومات والمواد الواردة في صفحات هذا الموقع» تخضع لقوانين الملكية الفكرية. التذييل: «© هيئة الرقابة ومكافحة الفساد — جميع الحقوق محفوظة».
5. تمنع اتفاقية مستوى الخدمة «استخدام أية وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لموقع الهيئة» و«القيام بأي إجراء يفرض حملاً غير معقول أو كبير أو بصورة غير مناسبة على البنية التحتية»، وتمنع إنشاء روابط خاصة بالموقع أو عرضه في إطار إلا لروابط خدمات في مواقع غير متعارضة الأهداف.

## Findings / النتائج

1. **جرد كامل:** كل الطلبات المباشرة على `www.nazaha.gov.sa` فقط؛ لا خلاصة RSS/Atom في `feeds.json` ولا مدخل في `_data/feeds.json`، ولا API عام ولا SharePoint/Next/Strapi/search proxy. البروفايل يسجل ثلاثة `fetch_urls` وفهرس ترقيم `?PageNumber=0..29` وستة روابط `/News/<slug>` في `discovered`، و`sitemap.xml` (283 عنوانًا) لا يسرد PDF/تعاميم.
2. **robots.txt متسامح:** HTTP 200 (88 bytes) على المضيفين، `Allow: /` و`Disallow: /api/` بلا `Crawl-delay`. كل المسارات المستخدمة مسموحة وفق RFC 9309 longest-match، و`/api/` وحده محظور وغير مستخدم (404).
3. **الشروط لا تحظر الحصد صراحةً لكنها مقيدة:** لا نص يذكر scraping/crawling/robots، لكن منع التدخل/الحمل غير المعقول/الوصول غير المقصود/تحريف الهوية وادعاء ملكية حقوق الطبع لكل المحتوى يعني أن أي إعادة استضافة علنية للـHTML/PDF أو نص مستخرج دون إذن كتابي محفوفة بالمخالفة. صفحة البيانات المفتوحة بلا ترخيص مرئي، ومنصة `open.data.gov.sa` محجوبة بـWAF.
4. **UA غير وصفي/منتحل:** `common.UA` متصفح Chrome/122 مزيف، وترويسة البروفايل `User-Agent: Mozilla/5.0` تتجاوزها فعليًا (تحقق محلي: الترويسة المرسلة `User-Agent: Mozilla/5.0` فقط). لا تعريف بـ`t3meem` أو جهة اتصال.
5. **تجاوز تحقق TLS فعلي:** `curl` بدون `-k` يفشل بـ`exit 60` لسلسلة شهادة ناقصة، و`common.fetch_page` يسقط تلقائيًا إلى `curl -k` عبر `insecure_fallback=True`؛ `inspection_state.nazaha.tls_insecure=true`. هذا ليس خيارًا نظريًا بل سلوك جارٍ.
6. **لا فرض برمجي لـ robots/Crawl-delay:** `common.py`/`inspect_websites.py`/`verify_site_profile.py` لا تقرأ `robots.txt` ولا تطبق `Disallow` أو `Crawl-delay`؛ الاعتماد على تسامح robots الحالي هشّ.
7. **سلوك polite نسبيًا:** 3 صفحات بروفايل + حتى صفحتين داخليتين لكل فحص دوري، كاش 900s، `retries=1`، `timeout=20–25s`، `follow=2`، بلا تنزيل PDF أو حفظ HTML كامل، وبلا تجاوز CAPTCHA/login/paywall/WAF أو نقاط داخلية. `threads=12` على مستوى جميع الجهات وليس خاصًا بـ`nazaha`. إذا أُضيف جلب `?PageNumber=0..29` آليًا (30 صفحة) فيلزم فاصل زمني وتخزين مؤقت أطول.
8. **لا إعادة استضافة حالية:** الأرشيف لا يحتوي أي عنصر أو ملف `nazaha` (0 تطابق في `circulars.json` و`manual_items.json` وarbiter/bawadir/watch/feeds)، ولا ملفات/snapshots باسم nazaha في `assets/` (81 ملفًا متتبعًا). البروفايل link-only ويسجل الروابط الرسمية؛ أي نشر مستقبلي للـHTML/PDF يتطلب إذنًا أو الاكتفاء بالبيانات الوصفية والرابط الرسمي والإسناد.
9. **المجمّعات:** `nazaha` لا يظهر في أي لقطة مجمّع، فلا مسألة GLOBAL/SHARED ولا مكوّن مجمّع لهذه الجهة.

## Verdict / الحكم

**`conditional`** — لا يوجد تعارض مع `robots.txt` (كل المسارات المستخدمة مسموحة، `/api/` المحظور غير مستخدم، ولا `Crawl-delay`)، ولا يوجد منع صريح للحصد/الزحف/البوتات في الشروط، والأرشيف الحالي link-only ولا يعيد نشر أي محتوى من `nazaha.gov.sa`. لكن المخاطر قائمة وقابلة للإدارة: (أ) UA غير وصفي/منتحل (Chrome/122 و`User-Agent: Mozilla/5.0`)؛ (ب) تجاوز تحقق TLS فعلي عبر `curl -k` بسبب سلسلة شهادة ناقصة (`tls_insecure=true`)؛ (ج) غياب فحص `robots.txt`/`Crawl-delay` برمجيًا؛ (د) شروط الاستخدام تؤكد ملكية نزاهة الحصرية لحقوق الطبع لجميع المحتوى وتمنع التدخل/الحمل غير المعقول/الوصول غير المقصود/تحريف الهوية، مع عدم وجود ترخيص بيانات مفتوحة ظاهر وتعذر قراءة شروط `open.data.gov.sa` بسبب WAF. لا يوجد فعل مخالف صريح قائم يستوجب `noncompliant` الآن، ولا يصح `compliant` مع السلوك غير المهيأ للامتثال البرمجي وقيود الحقوق الواسعة.

## Required changes / Mitigations

**تغييرات مطلوبة:**

1. إبقاء `nazaha` link-only: عدم إعادة استضافة ملفات PDF أو لقطات HTML كاملة أو نص مستخرج منشور علنًا دون إذن كتابي صريح من الهيئة؛ الاكتفاء بالبيانات الوصفية (العنوان/التاريخ/النوع) ورابط المصدر الرسمي `www.nazaha.gov.sa` مع إسناد واضح.
2. استبدال `common.UA` المزيف (Chrome/122) وترويسة البروفايل `User-Agent: Mozilla/5.0` بوكيل وصفي مثل `t3meem-archive/1.0 (+contact/URL)` وإزالة محاكاة المتصفح غير الضرورية (مع تجنب تكرار `User-Agent` لأن الخادم قد يرد 500).
3. إضافة فحص `robots.txt` وفق RFC 9309 (مطابقة UA + longest-match) واحترام `Disallow` و`Crawl-delay` برمجيًا في `common.fetch_page` وتعيممه على `inspect_websites.py` و`verify_site_profile.py` و`probe_authorities.py`؛ والالتزام بعدم طلب `/api/` أبدًا.
4. معالجة سلسلة شهادة `nazaha.gov.sa` الناقصة (تثبيت/تحديث CA أو تثبيت الشهادة) وتقييد/تعطيل `insecure_fallback` (`curl -k`) الصامت لهذا النطاق بدلًا من الاعتماد الدائم على تجاوز التحقق.
5. إن أُضيف جلب ترقيم `/News?PageNumber=0..29` آليًا فليكن تدريجيًا مع فاصل زمني مهذب وتخزين مؤقت أطول، وتجنب جلب 30 صفحة في كل دورة، مع عدم تنزيل PDF.
6. طلب توضيح/إذن من نزاهة بخصوص الأرشفة الآلية وإعادة النشر قبل أي تخزين علني؛ ومراجعة شروط منصة البيانات المفتوحة يدويًا (محجوبة بـWAF) قبل استخدام أي ملف منها.
7. مراجعة `/Terms` و`/Privacy` و`/PageDetails/service-level-agreement` دوريًا وتوثيق أي تحديث، والإبقاء على الإسناد «هيئة الرقابة ومكافحة الفساد (نزاهة) — nazaha.gov.sa».

**تخفيفات حالية:**

- البروفايل link-only والأرشيف لا يحتوي أي عنصر/ملف nazaha (0 في `circulars.json` و`manual_items.json`)، فلا إعادة استضافة قائمة.
- الطلبات محدودة بثلاث صفحات HTML (+ حتى صفحتين داخليتين) مع كاش 900s و`retries=1` و`timeout=20–25s` وعدم تنزيل PDF.
- لا نقاط API داخلية ولا تجاوز CAPTCHA/login/paywall/WAF ولا ترويسات خفية؛ GET عام فقط، و`/api/` المحظور غير مستخدم.
- الإسناد الواضح للجهة ورابط المصدر الرسمي، وعدم نشر أي PDF/HTML كامل أو نص مستخرج دون إذن.
- إعادة التدقيق عند تغيّر robots/الشروط أو عند إضافة أرشفة فعلية.

## Evidence quotes / الأدلة المقتبسة

```text
# https://www.nazaha.gov.sa/robots.txt  (HTTP 200 text/plain, 88 bytes; نفس المحتوى على https://nazaha.gov.sa/robots.txt)
User-agent: *
Allow: /

Disallow: /api/


Sitemap: https://www.nazaha.gov.sa/sitemap.xml

# لا يوجد Crawl-delay. curl بدون -k: exit 60 «unable to get local issuer certificate» (ssl_verify_result=20)
```

```text
# https://www.nazaha.gov.sa/Terms  (HTTP 200, 62,381 bytes)
محاولة التدخل في عملية تشغيل الموقع أو الوظائف الخاصة به، بما في ذلك استخدام أي برامج أو إجراءات أو أجهزة بهدف التدخل في الموقع.
اتخاذ أي إجراء ينجم عنه تحميل مفرط أو غير معقول على البنية التحتية الأساسية للموقع.
الوصول إلى البيانات التي لا يُقصد تقديمها للمستخدم أو الزائر، أو الدخول على خادم أو حساب لا يُصرّح للمستخدم بالدخول عليه.
الوصول غير المسموح به للموقع سواء من خلال استخدام كلمة مرور زائفة، أو تحريف هويتك، أو محاولة القيام بأي إجراء نيابة عن شخص آخر، أو غيره.

# حقوق الملكية الفكرية
إن تصميم الموقع وما يحتويه من صور وشعارات وقواعد بيانات هو ملك لهيئة الرقابة ومكافحة الفساد (نزاهة)، ولا يحق لأي جهة أو أي فرد استخدامها بأي شكل من الأشكال.
هيئة الرقابة ومكافحة الفساد (نزاهة) هي المالك الوحيد لحقوق الطبع والنشر فيما يخص جميع المحتوى المعروض على هذا الموقع، بما في ذلك تنظيم وتخطيط هذا الموقع وبرامج الترميز الأساسية ذات الصلة به.
تخضع جميع المعلومات والمواد الواردة في صفحات هذا الموقع لقوانين حقوق الملكية الفكرية، وتحتفظ هيئة الرقابة ومكافحة الفساد (نزاهة) بحقوقها القانونية تجاه أي مخالفة لذلك.
```

```text
# https://www.nazaha.gov.sa/PageDetails/service-level-agreement  (HTTP 200, 60,453 bytes, آخر تحديث 2024/09/09 14:40:43)
استخدام أية وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لموقع الهيئة.
القيام بأي إجراء يفرض حملاً غير معقول أو كبير أو بصورة غير مناسبة على البنية التحتية لموقع الهيئة.
يمنع إنشاء أية روابط الكترونية خاصة بالموقع أو عرض أي منها في إطار أو وضع روابطها في أي موقع ما عدا وضع روابط خاصة بالخدمات في مواقع لا تتعارض في أهدافها وتوجهها العام مع أهداف وسياسات وأطر عمل الخدمات الإلكترونية التابعة لهيئة الرقابة ومكافحة الفساد.

# https://www.nazaha.gov.sa/Privacy  (HTTP 200, 67,333 bytes)
... اتخاذ أي إجراء ينجم عنه تحميل مفرط أو غير معقول على البنية التحتية الأساسية للموقع ... الوصول غير المسموح به للموقع سواء من خلال استخدام كلمة مرور زائفة، أو تحريف هوية المستخدم ...
```

```text
# https://www.nazaha.gov.sa/PageDetails/open-data  (HTTP 200, 70,119 bytes)
البيانات المفتوحة للبلاغات ... البيانات المفتوحة للجولات الرقابية والموقوفين ... طلب بيانات مفتوحة ... احصائية البلاغات 2025م ... تحميل
# لا يظهر نص ترخيص/شروط إعادة استخدام للملفات.

# https://open.data.gov.sa/ar/publishers/8f3ec40a-dde7-412b-a0ac-bdb2e16db81a  و  https://open.data.gov.sa/robots.txt
HTTP 200 Content-Length: 244 — Request Rejected ... The requested URL was rejected. Please consult with your administrator. Your support ID is: ...
```

```text
# نتائج HTTP الحية (curl -k -A 'Mozilla/5.0')
GET https://www.nazaha.gov.sa/                         -> 200 82,856 bytes text/html
GET https://www.nazaha.gov.sa/News                     -> 200 82,744 bytes text/html
GET https://www.nazaha.gov.sa/News?PageNumber=1        -> 200 82,761 bytes text/html
GET https://www.nazaha.gov.sa/News?PageNumber=29       -> 200 60,523 bytes text/html
GET https://www.nazaha.gov.sa/News/new-8636            -> 200 85,653 bytes text/html
GET https://www.nazaha.gov.sa/PageDetails/rules        -> 200 61,628 bytes text/html
GET https://www.nazaha.gov.sa/PageDetails/financial-settlement-rules -> 200 64,444 bytes text/html
GET https://www.nazaha.gov.sa/sitemap.xml              -> 200 148,792 bytes text/xml (283 <loc>)
GET https://www.nazaha.gov.sa/api/news                 -> 404 3,195 bytes
GET https://www.nazaha.gov.sa/api/PageDetails/rules    -> 404 3,195 bytes
GET https://www.nazaha.gov.sa/Circulars                -> 404 3,195 bytes

# تحقق محلي من ترويسة الطلب مع common.UA + ترويسة البروفايل:
User-Agent: Mozilla/5.0   (ترويسة واحدة فقط؛ common.UA Chrome/122 مستبدلة)

# أرشيف وحفظ:
0 تطابق لـ nazaha/نزاهة في _data/circulars.json و _data/manual_items.json و _data/arbiter_items.json و _data/bawadir_window.json و _data/watch_state.json و _data/feeds_window.json؛ ولا مدخل في _data/feeds.json.
```

## Proof command / أمر الإثبات

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id nazaha
```
