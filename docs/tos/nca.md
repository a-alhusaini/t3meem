# ToS & robots audit — nca (الهيئة الوطنية للأمن السيبراني)

- **id:** `nca`
- **authority:** الهيئة الوطنية للأمن السيبراني
- **listing:** https://nca.gov.sa/
- **audited:** 2026-12-26
- **verdict:** **conditional** (robots.txt يسمح بكل المسارات المستخدمة ولا يوجد منع صريح للحصد، لكن شروط الاستخدام (مبادئ الاستخدام) تمنع النسخ/الاستنساخ/التحميل/التوزيع/العرض العلني/التعديل للجمهور أو لأغراض تجارية دون موافقة خطية مسبقة وتقصر الاستخدام على الشخصي وغير الربحي مع الإسناد؛ كما أن UA متصفح مزيف وفحص robots/Crawl-delay غير منفذ برمجيًا)

## Approach

راجعنا `_data/fetch_profiles/nca.json`، `docs/fetch/nca.md`، مدخل `nca` في `_data/authorities.json`، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، `_data/feeds.json`، `_data/authority_probe.json`، `_data/inspection_state.json`، `_data/coverage.json`، `_data/circulars.json`، `_data/manual_items.json`، ولقطات المجمّعات (`_data/bawadir_window.json`، `_data/arbiter_items.json`، `_data/watch_state.json`). وفُحصت السكربتات: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، إضافة إلى `probe_authorities.py` و`bawadir_probe.py` و`ci.sh`. جرى كل الفحص الحي عبر `curl` وPython مع UA الخاص بـ `common.UA` (Chrome/122) وبدون `-k`. لم يُعدَّل أي سكربت أو بروفايل.

**جرد الروابط والـendpoints الحية للموقع:**

- **`_data/fetch_profiles/nca.json` → `fetch_urls` (5 JSON + HTML):**
  - `https://backend.nca.gov.sa/api/public/cms/content/controls-list?size=100&page=0` — HTTP 200 `application/json`، `totalElements=8` (مع `Accept-Language: ar`).
  - `https://backend.nca.gov.sa/api/public/cms/content/frameworks-and-standard-list?size=100&page=0` — HTTP 200، `totalElements=6`.
  - `https://backend.nca.gov.sa/api/public/cms/content/guidelines-list?size=100&page=0` — HTTP 200، `totalElements=5`.
  - `https://backend.nca.gov.sa/api/public/cms/content/news?size=50&page=0&sort=publishDate,desc` — HTTP 200، 50 من `totalElements=362`.
  - `https://backend.nca.gov.sa/api/public/cms/content/search?q=%D8%AA%D8%B9%D9%85%D9%8A%D9%85&size=100&page=0` — HTTP 200، `totalElements=43`.
  - `https://nca.gov.sa/ar/regulatory-documents/` — HTTP 200 `text/html`، العنوان «الوثائق التنظيمية | NCA».
- **مسارات تفاصيل موثقة/مختبرة حيًا (غير مدرجة في `fetch_urls` لكن يذكرها البروفايل/توثيقه):** `https://backend.nca.gov.sa/api/public/cms/content/controls-list/175` و`.../controls-list/osmacc` و`.../news/2656` — كلها HTTP 200 `application/json`؛ النمط `/api/public/cms/content/{schemaSlug}/{idOrSlug}` يعمل. الواجهة `/api/public/cms/content` مكتشفة من ملفات JS الرسمية وعامة بلا مصادقة ولا WAF.
- **الإدراج/الفحص:** `https://nca.gov.sa/` (في `_data/authorities.json` و`_data/fetch_profiles/nca.json`، يحوّل إلى `/ar/`) يجلبها `probe_authorities.py`؛ `inspect_websites.py` يبني المصادر من `fetch_urls` ويجلبها كلها مع كاش 900 ثانية؛ `verify_site_profile.py --live` جلب المصادر الستة بنجاح (`tls_insecure=false`)؛ `monitor.py` يستدعي `inspect_websites.py`؛ `coverage_audit.py` يعامل `nca` كفحص يدوي `auth:nca` (2026-12-21) بلا طلب شبكي إلى nca.
- **صفحات HTML مكتشفة/مذكورة:** `https://nca.gov.sa/ar/regulatory-documents/` و`https://nca.gov.sa/ar/laws-and-regulations/` (من `inspection_state`)، وصفحات الوثائق/الأخبار: `.../controls-list/ecc/`، `/ncnicc/`، `/dcc/`، `/otcc/`، `/ccc/`، `/frameworks-and-standard-list/ncs/`، `/npmcoc/`، `/guidelines-list/igcc/`، `/news/registration/`، `/news/cybersecurity-violations/` — كلها HTTP 200 وتضم روابط PDF/مرفقات.
- **sitemap وrobots:** `https://nca.gov.sa/sitemap.xml` — HTTP 200 `application/xml`، 21,751 bytes، 1,956 رابطًا (يشمل السياسات وملفات CDN)؛ معلن في robots.txt وغير مستخدم في الجلب النشط. `robots.txt` على المضيفات الثلاثة كما في القسم التالي.
- **PDF/CDN:** نمطان على `cdn.nca.gov.sa`: `/api/public/cms/files/<guid>_<name>.pdf` (مثال NCS-2: `5cf65ef5-2be6-4d20-abf5-b1385eb6abb5_NCS-2-ar_13-12-2026-.pdf`، HTTP 200 `application/pdf`، 420,536 bytes) و`/api/files/public/upload/<guid>_<name>.pdf` (مثال NCNICC 872,356 bytes وDCC 1,442,054 bytes، HTTP 200 `application/pdf`). كما يضم `sitemap.xml` ملفات `cdn.nca.gov.sa/ar/*.pdf|docx`. السكربتات الحالية لا تنزّل PDF بل تحلل JSON/HTML وتعد الروابط.
- **الخلاصات:** `_data/feeds.json` لا يحوي أي مدخل nca؛ `https://nca.gov.sa/rss.xml` و`/feed` و`/atom.xml` تعيد HTTP 200 `text/html` (~100.7KB) بهيكل التطبيق وليست RSS/Atom.
- **غير مستخدم:** لا SharePoint `_api`، لا Next.js `_next/data`، لا Strapi، لا search proxy خارجي، لا واجهة تحتاج مصادقة. الطلب الخاص الوحيد هو JSON API العام على المضيف الفرعي الرسمي.
- **المجمّعات:** `_data/bawadir_window.json` يضم **200 عنصر `regulator=nca`** مصدرها `https://nca.gov.sa/en/cert/...` (189 `NCA · Press Release` و11 `NCA · Unclassified`)، لذا أُدرج مكوّن المجمّع bawadir كـ GLOBAL/SHARED فقط. لا توجد عناصر nca في `_data/arbiter_items.json` (21 عنصرًا) ولا في `_data/watch_state.json` (rufof).
- **الأرشيف:** لا يحوي أي عنصر/ملف مصدره `nca.gov.sa`؛ العنصر الوحيد `uqn-nca-2026-10-02` مصدره `https://portal.uqn.gov.sa/digital?date=2026-10-02` مع PDF محلي `/assets/pdf/uqn-issue-2026-10-02.pdf` (عدد أم القرى 5187، صفحة 36) وإسناد الهيئة.

## Robots.txt

- **`https://nca.gov.sa/robots.txt` → HTTP 200 `text/plain`، 100 bytes:**

```text
User-Agent: *
Allow: /
Disallow: /404
Disallow: /strategic

Sitemap: https://nca.gov.sa/sitemap.xml
```

`https://www.nca.gov.sa/robots.txt` يحوّل إلى `https://nca.gov.sa/robots.txt` بنفس المحتوى.

- **Crawl-delay:** لا يوجد (`null`).
- **تقييم RFC 9309 longest-match:** `Allow: /` (طول 1) يسمح بكل المسارات، وتُستثنى فقط المسارات المبدوءة بـ `/404` (طول 4) و`/strategic` (طول 10). لا يبدأ أي مسار مستخدم بـ `/404` أو `/strategic`؛ لذلك **جميع المسارات المستخدمة مسموحة** لـ `common.UA` (Chrome/122) ولأي UA آخر: `/`, `/ar/`, `/ar/regulatory-documents/`, `/ar/laws-and-regulations/`, `/ar/news/`, `/sitemap.xml`، وصفحات التفاصيل `/ar/regulatory-documents/...` و`/ar/news/...`، وملفات cdn. لا يوجد أي مسار Disallowed.
- **`https://backend.nca.gov.sa/robots.txt` → HTTP 404 `text/html`، 95 bytes** بمحتوى `nca-website / Forbidden`. وفق RFC 9309 استجابة 4xx تعني robots غير متاح (unreachable) ولا قواعد `Allow/Disallow` مطبقة؛ الافتراضي السماح. لا Crawl-delay. جميع مسارات `/api/public/cms/content/...` أعادت HTTP 200.
- **`https://cdn.nca.gov.sa/robots.txt` → HTTP 404 `text/html`، 77 bytes** بمحتوى `CDN / Not Found`. كذلك robots غير متاح وبلا قواعد (الافتراضي السماح وفق RFC 9309) ولا Crawl-delay.
- **TLS:** جميع مضيفات nca تتحقق بشهادة صالحة دون `-k`؛ `verify_site_profile.py --live` يسجل `tls_insecure=false` لكل المصادر الستة. `common.fetch_page` لديه `insecure_fallback=True` عام لكنه لم يُستخدم هنا.

## Terms of Service

الصفحة الفعلية للشروط هي **«مبادئ الاستخدام»** في تذييل الموقع:

- **`https://nca.gov.sa/ar/principles-of-use/`** — HTTP 200، `text/html`، 453,899 bytes، آخر تعديل 01/05/2025. تتضمن «إخلاء المسؤولية»، «حدود المسؤولية»، و«حقوق الملكية الفكرية».
- **`https://nca.gov.sa/en/principles-of-use/`** — HTTP 200، 453,192 bytes، آخر تحديث 14/02/2023؛ النسخة الإنجليزية تقتصر على Disclaimer وLimitations of Liability **ولا تتضمن بند حقوق الملكية الفكرية**.
- **`https://nca.gov.sa/ar/privacy-statement/`** (و`/en/privacy-statement/`) — HTTP 200، 465,979 bytes، آخر تعديل 30/04/2026؛ سياسة خصوصية للبيانات الشخصية، وتنص: «اللغة العربية هي المعتمدة في تطبيق الأحكام والشروط وهي ما تسود في حال الاختلاف بين النصوص».
- **`https://nca.gov.sa/ar/electronic-participation/`** — HTTP 200، 466,348 bytes؛ تمنع الإساءة للموقع أو الاستخدام الترويجي التجاري وتعطيل أداء الأنظمة.
- **`https://nca.gov.sa/ar/service-level-agreement/`** — HTTP 200، 500,602 bytes؛ اتفاقية مستوى خدمة لبوابة حصين ولا تتضمن بند حصد.
- **`https://nca.gov.sa/ar/identity-usage-guidelines/`** — HTTP 200، 465,233 bytes؛ دليل هوية بصرية وليس شروط استخدام (رغم وروده في hints).
- **`https://nca.gov.sa/ar/terms-of-use/`** و`/ar/privacy-policy/` — HTTP 200 لكنهما هيكل تطبيق (SPA fallback) بلا نص (1,425 حرفًا من التنقل فقط)؛ لا توجد صفحة `terms-of-use` منفصلة. الوثائق التنظيمية في hints (`ncnicc`، `dcc`، `otcc`، `ccc`، `npmcoc`) هي وثائق ضوابط رسمية وليست شروط استخدام. لم يُعثر في خريطة الموقع/التذييل على شروط بيانات مفتوحة أو شروط API منشورة.

**النتائج النصية:**

- **لا يوجد منع صريح** لـ scraping/crawling/bots/data mining في مبادئ الاستخدام أو سياسة الخصوصية أو اتفاقية مستوى الخدمة أو المشاركة الإلكترونية (البحث عن `scrap|crawl|robot|bot|automated|زحف|حصد|روبوت|تلقائي|آلي|data mining` لم يجد سوى «نظام الحاسب الآلي» في إخلاء المسؤولية).
- **بند حقوق الملكية الفكرية (عربي، وهو المعتمد):** «يعد هذا الموقع تابعاً للهيئة الوطنية للأمن السيبراني وجميع محتويات الموقع من برامج ومعلومات تعد محمية بالكامل وفقاً للأنظمة في المملكة العربية السعودية لحقوق النشر والعلامات التجارية وحقوق الملكية الفكرية وغيرها ولا يجوز بيع خدمات الموقع أو موادها أو ترخيصها أو تأجيرها أو تعديلها أو نسخها أو استنساخها أو إعادة طبعها أو تحميلها أو الإعلان عنها أو نقلها أو توزيعها أو عرضها بصورة علنية أو تحريرها أو إنشاء أعمال مشتقة منها للجمهور أو لأغراض تجارية، دون الحصول على الموافقة الخطية المسبقة من الهيئة، كما يمنع منعاً باتاً أي تعديل لأي من محتويات الموقع، كما أن الرسومات والصور في هذا الموقع محمية بموجب الأنظمة المعمول بها في المملكة، ولا يجوز استنساخها أو استغلالها بأية طريقة كانت، دون موافقة خطية مسبقة من الهيئة. يسمح فقط للمستخدم الشخصي وللاستخدام غير الربحي بالاستفادة من محتوى الموقع وأية معلومات منشورة عليه مع ضرورة الإشارة إلى أن هذا الموقع هو مصدر ذلك المحتوى وتلك المعلومات.»
- **الإلكترونية:** «عدم استخدام صفحات موقع الهيئة الإلكتروني أو منصاتها الاجتماعية بأي طريقة كانت لأي عمل ترويجي تجاري أو غير مرغوب فيه أو أي إساءة استخدام للموقع الإلكتروني أو المنصة الاجتماعية. عدم إساءة استخدام أنظمة الهيئة للمشاركة الإلكترونية بما يؤثر على أدائها، أو مستوى أمانها وموثوقيتها، أو سرعتها، أو استمراريتها أو بيئة عملها المفترضة، أو حرمان الآخرين من الاستفادة منها.»

## Findings

1. **Robots متسامح:** `robots.txt` على `nca.gov.sa` يسمح بكل المسارات المستخدمة (يمنع فقط `/404` و`/strategic`) وبلا Crawl-delay؛ `backend.nca.gov.sa` و`cdn.nca.gov.sa` يعيدان 404 لـ`robots.txt` وبلا قواعد (الافتراضي السماح وفق RFC 9309). لا يوجد أي مسار Disallowed.
2. **شروط صريحة لحقوق النشر:** «مبادئ الاستخدام» تمنع النسخ/الاستنساخ/إعادة الطبع/التحميل/النشر/التوزيع/العرض العلني/التعديل/إنشاء أعمال مشتقة للجمهور أو لأغراض تجارية دون موافقة خطية مسبقة، وتقصر الاستفادة على المستخدم الشخصي وغير الربحي مع الإسناد. لا يوجد منع صريح للحصد الآلي، لكن إعادة نشر PDF/HTML الخاص بالهيئة علنًا أو تجاريًا أو تعديله قد تخالف البند مباشرة.
3. **السلوك:** `common.UA` متصفح Chrome/122 مزيف وغير وصفي ولا يعرّف t3meem؛ لا يوجد UA مخصص في البروفايل. `common.fetch_page` لا يفحص `robots.txt`/`Crawl-delay` برمجيًا رغم أن النتيجة الحالية مسموحة. `insecure_fallback=True` يسقط تلقائيًا إلى `curl -k` عند أخطاء شهادة (لم يُستخدم مع nca؛ TLS متحقق). لا يوجد تجاوز WAF/CAPTCHA/تسجيل دخول/paywall ولا ترويسات خفية؛ الترويسات `Accept: application/json` و`Accept-Language: ar` فقط. الوتيرة منخفضة: 6 مصادر لكل فحص، كاش 900s، `retries=1`، timeout 20–35s، 12 خيطًا على مستوى الجهات مع معالجة متسلسلة لكل جهة، ولا تنزيل آلي لـPDF.
4. **الواجهة العامة:** `backend.nca.gov.sa/api/public/cms/content` واجهة CMS عامة مكتشفة من JS الرسمي، بلا مصادقة ولا WAF ولا شروط API منشورة؛ استخدامها الحالي 5 مسارات GET للفهرسة والبحث منخفض المخاطر، مع ضرورة عدم إساءة الاستخدام أو الإكثار.
5. **لا إعادة استضافة حالية لمحتوى الهيئة:** الأرشيف لا يحوي أي عنصر/ملف مصدره `nca.gov.sa`. العنصر الوحيد `uqn-nca-2026-10-02` مصدره `portal.uqn.gov.sa` (عدد أم القرى 5187، صفحة 36) مع PDF محلي من عدد أم القرى، وإسناد «الهيئة الوطنية للأمن السيبراني» موجود لكن دون رابط لصفحة الهيئة الرسمية المطابقة `https://nca.gov.sa/ar/news/registration/`.
6. **المجمّع bawadir (GLOBAL/SHARED، ليس أساس حكم nca):** `bawadir_probe.py` يحصد `bawadir.io` مستخدمًا `common.UA` المزيف؛ شروط bawadir المادة 8(أ) و8(ب) تمنع صراحة نسخ/إعادة نشر/توزيع المحتوى لغير الاستخدام الداخلي و«scrape, crawl, or use any robot or automated means to access the Service» / «تستخرج البيانات آلياً أو تستخدم أي روبوت أو وسيلة آلية للوصول إلى الخدمة». robots.txt على bawadir يسمح بالمسارات المستخدمة (`/en/regulators`، `/en/regulators/nca?...`)، لكن الشروط تمنع الحصد صراحة. `_data/bawadir_window.json` يضم 200 عنصر nca، لذا تُسجّل المخالفة كمشكلة مشتركة لمعرّف `bawadir` ولا تُستخدم لتحديد حكم `nca` لأن للهيئة بروفايلًا رسميًا مباشرًا.
7. **لا خلاصات ولا مجمّعات أخرى:** `_data/feeds.json` بلا nca؛ `rss.xml`/`feed`/`atom.xml` تعيد HTML؛ لا عناصر nca في arbiter أو rufof. `coverage_audit.py` يعامل nca كفحص يدوي `auth:nca`.

## Verdict

**conditional** — لا تعارض مع `robots.txt` (كل المسارات المستخدمة مسموحة، بلا Crawl-delay) ولا منع صريح للحصد/الزحف/الروبوتات في مبادئ الاستخدام، والوتيرة منخفضة، ولا توجد حاليًا إعادة استضافة لملفات/صفحات `nca.gov.sa`. لكن المخاطر متوسطة وقابلة للإدارة: بند حقوق الملكية الفكرية يمنع النسخ/التحميل/النشر/التوزيع/العرض العلني/التعديل للجمهور أو لأغراض تجارية دون موافقة خطية مسبقة ويقصر الاستخدام على الشخصي وغير الربحي مع الإسناد؛ وUA متصفح مزيف؛ وغياب فحص robots/Crawl-delay برمجيًا؛ وسقوط TLS عام إلى `curl -k` (غير مستخدم هنا)؛ والعنصر المؤرشف الوحيد يشير لأم القرى دون رابط صفحة الهيئة الرسمية. لا يوجد سبب لـ`noncompliant` لأن لا مسار Disallowed ولا منع صريح للحصد ولا إعادة نشر حالية لمحتوى الهيئة الرسمي.

## Required changes / Mitigations

**تغييرات مطلوبة/موصى بها:**

- استبدال `common.UA` (Chrome/122) بوكيل وصفي مثل `t3meem-archive/1.0 (+contact/URL)` وعدم انتحال متصفح.
- إضافة فحص `robots.txt` وفق RFC 9309 (مطابقة UA + longest-match، ومعالجة 4xx كافتراضي سماح موثق) واحترام `Crawl-delay` قبل الطلبات في `common.fetch_page`، واستخدامه في `inspect_websites.py` و`verify_site_profile.py` و`probe_authorities.py`.
- جعل `insecure_fallback` صريحًا ومسجلًا لكل مضيف أو تعطيله افتراضيًا بدل `curl -k` الصامت؛ مضيفات nca تعمل بشهادة صالحة.
- عدم إعادة نشر PDF/HTML الكامل من `nca.gov.sa` أو `cdn.nca.gov.sa` علنًا دون موافقة خطية مسبقة من الهيئة؛ الاكتفاء بالبيانات الوصفية/الرابط الرسمي مع إسناد «الهيئة الوطنية للأمن السيبراني» وحفظ إشعارات حقوق النشر، وعدم التعديل أو الاستخدام التجاري، والرجوع للنص العربي المعتمد.
- إضافة رابط صفحة الهيئة الرسمية المطابقة (`https://nca.gov.sa/ar/news/registration/`) للعنصر `uqn-nca-2026-10-02` مع توضيح أن PDF المحلي من عدد أم القرى 5187 وليس ملفًا من موقع الهيئة.
- **GLOBAL/SHARED (bawadir منفصل):** إيقاف `bawadir_probe.py` أو طلب إذن كتابي/واجهة رسمية من `bawadir.io` قبل أي حصد، بسبب المادة 8(أ) و8(ب) من شروطها.

**تخفيفات حالية:**

- إبقاء الوتيرة منخفضة: 5 مسارات JSON + صفحة HTML، كاش 900s، `retries=1`، timeout 20–35s، معالجة متسلسلة لكل جهة، وعدم تنزيل PDF آليًا أثناء الفحص.
- عدم تجاوز CAPTCHA/تسجيل الدخول/WAF أو استخدام endpoints داخلية؛ الاكتفاء بمسارات GET العامة الخمسة والترويسات `Accept`/`Accept-Language`.
- مراجعة «مبادئ الاستخدام» (آخر تعديل 2025-05-01) وسياسة الخصوصية (2026-04-30) دوريًا لرصد أي تحديث يضيف قيدًا على الحصد الآلي.
- توثيق أن backend/cdn بلا robots.txt (404) وأن المسارات مسموحة افتراضيًا وفق RFC 9309؛ وتجنّب أي زحف كثيف.

## Evidence quotes

- **robots.txt (nca.gov.sa، HTTP 200، 100 bytes):**
  ```text
  User-Agent: *
  Allow: /
  Disallow: /404
  Disallow: /strategic

  Sitemap: https://nca.gov.sa/sitemap.xml
  ```
- **robots.txt (backend.nca.gov.sa، HTTP 404، 95 bytes):**
  ```html
  <html>
  <head>
      <title>nca-website</title>
  </head>
  <body>
  <h3>Forbidden</h3>
  ```
- **robots.txt (cdn.nca.gov.sa، HTTP 404، 77 bytes):**
  ```html
  <title>CDN</title>
  <p>Not Found</p>
  ```
- **مبادئ الاستخدام (https://nca.gov.sa/ar/principles-of-use/، HTTP 200، 453,899 bytes):**
  > «يعد هذا الموقع تابعاً للهيئة الوطنية للأمن السيبراني وجميع محتويات الموقع من برامج ومعلومات تعد محمية بالكامل وفقاً للأنظمة في المملكة العربية السعودية لحقوق النشر والعلامات التجارية وحقوق الملكية الفكرية وغيرها ولا يجوز بيع خدمات الموقع أو موادها أو ترخيصها أو تأجيرها أو تعديلها أو نسخها أو استنساخها أو إعادة طبعها أو تحميلها أو الإعلان عنها أو نقلها أو توزيعها أو عرضها بصورة علنية أو تحريرها أو إنشاء أعمال مشتقة منها للجمهور أو لأغراض تجارية، دون الحصول على الموافقة الخطية المسبقة من الهيئة، كما يمنع منعاً باتاً أي تعديل لأي من محتويات الموقع ... يسمح فقط للمستخدم الشخصي وللاستخدام غير الربحي بالاستفادة من محتوى الموقع وأية معلومات منشورة عليه مع ضرورة الإشارة إلى أن هذا الموقع هو مصدر ذلك المحتوى وتلك المعلومات.»
- **سياسة الخصوصية (https://nca.gov.sa/ar/privacy-statement/، HTTP 200، 465,979 bytes):**
  > «اللغة العربية هي المعتمدة في تطبيق الأحكام والشروط وهي ما تسود في حال الاختلاف بين النص العربي والإنجليزي.»
- **المشاركة الإلكترونية (https://nca.gov.sa/ar/electronic-participation/، HTTP 200، 466,348 bytes):**
  > «عدم استخدام صفحات موقع الهيئة الإلكتروني أو منصاتها الاجتماعية بأي طريقة كانت لأي عمل ترويجي تجاري أو غير مرغوب فيه أو أي إساءة استخدام للموقع الإلكتروني أو المنصة الاجتماعية. عدم إساءة استخدام أنظمة الهيئة للمشاركة الإلكترونية بما يؤثر على أدائها، أو مستوى أمانها وموثوقيتها، أو سرعتها، أو استمراريتها أو بيئة عملها المفترضة، أو حرمان الآخرين من الاستفادة منها.»
- **دليل استخدام الهوية (https://nca.gov.sa/ar/identity-usage-guidelines/، HTTP 200، 465,233 bytes):**
  > «دليل استخدام هوية الهيئة الوطنية للأمن السيبراني | NCA ... يُقدم الملف المرفق دليلاً إرشادياً حول استخدام الهوية البصرية المعتمدة للهيئة الوطنية للأمن السيبراني» — دليل هوية وليس شروط استخدام.
- **صفحة terms-of-use (https://nca.gov.sa/ar/terms-of-use/، HTTP 200، 419,968 bytes):** العنوان العام «الهيئة الوطنية للأمن السيبراني» ومحتوى نصي 1,425 حرفًا من التنقل فقط بلا نص شروط؛ `/ar/privacy-policy/` كذلك.
- **واجهة CMS (https://backend.nca.gov.sa/api/public/cms/content/controls-list?size=100&page=0، HTTP 200 application/json):** `totalElements=8`، أول عنوان «ضوابط الأمن السيبراني لحسابات التواصل الاجتماعي للجهات»؛ `news` 50 من 362؛ `search?q=تعميم` 43 نتيجة؛ مسارات التفاصيل `/controls-list/175` و`/controls-list/osmacc` و`/news/2656` 200.
- **صفحة regulatory-documents (https://nca.gov.sa/ar/regulatory-documents/، HTTP 200 text/html):** «الوثائق التنظيمية | NCA»؛ 47 رابطًا مستخرجًا و1 مرشح تعاميم في `verify_site_profile.py --live` (tls_insecure=false).
- **ملف CDN (https://cdn.nca.gov.sa/api/public/cms/files/5cf65ef5-2be6-4d20-abf5-b1385eb6abb5_NCS-2-ar_13-12-2026-.pdf):** `%PDF-1.6`، HTTP 200 `application/pdf`، 420,536 bytes؛ وملفا NCNICC (872,356 bytes) وDCC (1,442,054 bytes) `%PDF-1.7` 200.
- **sitemap (https://nca.gov.sa/sitemap.xml):** HTTP 200 `application/xml`، 21,751 bytes، 1,956 رابطًا؛ يتضمن `<loc>https://nca.gov.sa/ar/principles-of-use/</loc>` وملفات CDN؛ لا خلاصة RSS/Atom (`/rss.xml` يعيد HTML 100,711 bytes).
- **الأرشيف (https://portal.uqn.gov.sa/digital?date=2026-10-02):** «منشور في صفحة 36 من عدد أم القرى 5187 (2 أكتوبر 2026) — قسم الإعلانات.» — العنصر `uqn-nca-2026-10-02`، entity «الهيئة الوطنية للأمن السيبراني»، `pdf=/assets/pdf/uqn-issue-2026-10-02.pdf`؛ لا مصدر `nca.gov.sa`.
- **bawadir robots (https://bawadir.io/robots.txt، HTTP 200، 4,099 bytes):** `User-agent: * / Allow: / / Disallow: /api/ ... /en/browse? ... /*?*partial= ... /*?*count=` بلا Crawl-delay؛ مسارات `/en/regulators` مسموحة.
- **bawadir terms (https://bawadir.io/en/terms، HTTP 200، 23,827 bytes، Effective 29 August 2026):**
  > «You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure»
  والعربية `/ar/terms`: «(أ) تنسخ المحتوى أو تعيد نشره أو توزيعه أو بيعه أو ترخيصه لغير استخدامك الداخلي؛ (ب) تستخرج البيانات آلياً أو تستخدم أي روبوت أو وسيلة آلية للوصول إلى الخدمة...» — مخالفة GLOBAL/SHARED لمعرّف `bawadir` ولا تُستخدم لحكم `nca`.
- **bawadir nca (https://bawadir.io/en/regulators/nca?from=2026-09-26&to=2026-12-26&sort=newest، HTTP 200):** «336 instruments tracked ... 251 results ... 01 Adobe Alert NCA · Press Release»؛ `_data/bawadir_window.json` يضم 200 عنصر `regulator=nca` مصدرها `https://nca.gov.sa/en/cert/...`.

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id nca
```
