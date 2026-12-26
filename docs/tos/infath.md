# تدقيق الامتثال لـ ToS/robots — مركز الإسناد والتصفية (إنفاذ) (`infath`)

- **المعرّف:** `infath`
- **الجهة:** مركز الإسناد والتصفية (إنفاذ) (INFATH)
- **الإدراج:** `https://infath.gov.sa/ar/`
- **تاريخ التدقيق:** 2026-12-26
- **الحكم:** `conditional`

## Approach

فُحص البروفايل الرسمي `_data/fetch_profiles/infath.json` وشرحه `docs/fetch/infath.md`، ومدخل الجهة في `_data/authorities.json` (`method=manual`، `bawadir_id=infath`)، و`_data/feeds.json` (لا خلاصة لـ infath)، وكل السكربتات التي تجلب الموقع أو تعالج بياناته: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، و`probe_authorities.py`، ومكوّنات المجمّع `bawadir_probe.py` و`_data/bawadir_window.json`. جرى التحقق الحي في 2026-12-26 بـ`curl` وPython دون `-k` (TLS متحقق: `ssl_verify_result=0`، `tls_insecure=false`). لم يُعدَّل أي سكربت أو بروفايل.

**جرد نقاط النهاية الحية المستخدمة (المضيف الرسمي الوحيد `infath.gov.sa`):**

- **البروفايل (`_data/fetch_profiles/infath.json`، strategy=`html-section`):**
  - `https://infath.gov.sa/ar/media-center/news/` — HTTP 200 HTML 209,037 بايت، 6 بطاقات أخبار (`11072`, `11071`, `221133`, `6754`, `1014`, `5423`) وترقيم `?searchAbout=&sort=&pageNo=0..7` (`pageNo=7` → HTTP 200 HTML 191,944 بايت).
  - `https://infath.gov.sa/ar/about/rules-and-regulations/` — HTTP 200 HTML 211,425 بايت، 8 ملفات PDF فريدة تحت `/media/<token>/<اسم>.pdf` وترقيم `?pageNo=0..2` (`pageNo=2` → HTTP 200 HTML 209,973 بايت).
  - `https://infath.gov.sa/sitemap.xml` — HTTP 200 `application/xml` 84,294 بايت، 353 عنصر `<loc>` كلها بصيغة `http://infath.gov.sa` وبلا أي مضيف آخر.
  - الروابط المكتشفة: 6 صفحات أخبار `/ar/media-center/news/<id>/` (كلها 200 HTML ~184-189KB؛ عينة `11072` = 184,509 بايت)، صفحة اللوائح المشفّرة `/ar/about/rules-and-regulations/%D8%AA%D9%86%D8%B8%D9%8A%D9%85-%D9%85%D8%B1%D9%83%D8%B2-%D8%A7%D9%84%D8%A7%D8%B3%D9%86%D8%A7%D8%AF-%D9%88%D8%A7%D9%84%D8%AA%D8%B5%D9%81%D9%8A%D8%A9/` (200 HTML 192,690 بايت)، و8 PDFs (منها `/media/4yoiuika/وثيقة-ضوابط-الإسناد-لوكلاء-البيع-العقاري.pdf` و`/media/l42cugbb/قواعد-أعمال-المركز.pdf` و`/media/tsupziam/دليل-أعمال-وكيل-البيع-العقاري_تحديث-الإصدار-الثالث_30122025-1.pdf`؛ اختبار `HEAD` لثلاثتها أعاد HTTP 200 `application/pdf`).
- **الجلب المشترك (`common.py` عبر `inspect_websites.py`/`monitor.py`/`verify_site_profile.py`/`probe_authorities.py`):**
  - `https://infath.gov.sa/ar/` (الإدراج/التحقق، HTTP 200 HTML 242,581 بايت، 99 رابطًا) و`/ar/media-center/` (الحالة المحفوظة 2026-12-22: HTTP 200 HTML 173,051 بايت) و`/ar/about/rules-and-regulations/` ومصادر البروفايل، ثم يتبع `inspect_websites.py` حتى رابطين داخليين مكتشفين (`follow=2`).
  - لا يوجد harvester مخصص لـ infath. `verify_site_profile.py --live` يجلب مصادر البروفايل فقط للتحقق.
- **لا توجد** خلاصات RSS/Atom في `_data/feeds.json` ولا `/ar/rss` (HTTP 404)، ولا JSON API، ولا SharePoint `_api`، ولا Next.js `_next/data`، ولا Strapi، ولا search proxy، ولا تنزيل PDF آلي. رابط تسجيل الدخول `https://apirp.infath.gov.sa/IAM/_iam/IAMLogin.aspx` موجود في الترويسة لكنه غير مستخدم ولا يُجلب. `https://www.infath.gov.sa/...` يعيد HTTP 400 «Invalid Host header.» ولا يُستخدم.
- **المجمّع (GLOBAL/SHARED):** `bawadir_probe.py` يجلب `https://bawadir.io/en/regulators` ثم `/en/regulators/infath?from=2026-09-21&to=2026-12-22&sort=newest` (HTTP 200 HTML 32,409 بايت، 16 رابط `infath-*`، `data-pages="1"`)، وتظهر infath في `_data/bawadir_window.json` بـ8 عناصر (كلها Press Release و`source` رسمي إلى `infath.gov.sa/ar/media-center/news/<id>/`). لا تظهر infath في `arbiter_items.json` أو `watch_state.json` أو `feeds.json` (0 ذكر).

## Robots.txt

- **https://infath.gov.sa/robots.txt** → HTTP **200** `text/plain` (2026-12-26، `ssl_verify_result=0`)، المحتوى الدقيق:
  ```
  User-agent: *
  Allow: /
  Sitemap: https://infath.gov.sa/sitemap.xml
  ```
- **لا توجد أي قاعدة `Disallow` ولا `Crawl-delay`** (`null`).
- مجموعة `User-agent: *` تسري على `common.UA` (Chrome/122 المزيف) وترويسة البروفايل `User-Agent: Mozilla/5.0` وعلى أي وكيل وصفي. وفق **RFC 9309 longest-match**، كل المسارات المستخدمة — `/ar/`، `/ar/media-center/news/`، `/ar/media-center/news/<id>/`، `/ar/about/rules-and-regulations/`، `/ar/about/rules-and-regulations/<slug>/`، `/ar/media-center/`، `/sitemap.xml`، `/media/<token>/*.pdf` — تطابق `Allow: /` (طول 1) ولا تطابق أي `Disallow`، لذا **كلها Allowed ولا يوجد أي مسار Disallowed**.
- **https://www.infath.gov.sa/robots.txt** → HTTP **400** «Invalid Host header.» (وكذلك الصفحة الرئيسية على www)، والنطاق المستخدم فعليًا هو `infath.gov.sa` فقط.
- لا يحتوي `common.py` ولا أي من السكربتات المفحوصة على قراءة برمجية لـ robots.txt أو تطبيق لـ Crawl-delay (بحث نصي: لا ذكر لـ robots/Crawl-delay عدا مدقق المخرجات `verify_tos_profile.py`).

## Terms of Service

الصفحات الرسمية الموصولة من تذييل الموقع:

- **https://infath.gov.sa/ar/terms-of-use/** → HTTP 200 HTML 205,814 بايت، و**https://infath.gov.sa/en/terms-of-use/** → HTTP 200 HTML 188,843 بايت، «شروط الاستخدام الآمن والمقبول للموقع الإلكتروني» / Terms of Safe and Acceptable Use of the Website، آخر تعديل **21/06/2026 02:44 PM**.
- **لا يوجد منع صريح لـ scraping/crawling/robots/bot/data mining** (البحث الإنجليزي: `scrape=0`, `crawl=0`, `robot=0`, `automated=0`؛ «mining» ورد فقط في `password mining`). لكن الشروط تقيد صراحةً:
  1. **حقوق الملكية الفكرية:** «You may print one copy or download excerpts of any page from the website for personal use and may share information about the website with others. You must not modify the paper or digital copies of any materials you have printed or downloaded in any way... It must always be acknowledged that Infath (or any other relevant party) is the owner of the intellectual property rights. No part of the website’s content may be used for commercial purposes without obtaining a license from Infath. If you print, copy, or download any part of the website in violation of these Terms of Use, your right to use the website will be immediately revoked, and you must return or destroy any copies of the materials obtained.»
  2. **الاستخدام المحظور:** «Not to reproduce, duplicate, copy, or resell any part of the website in violation of the Terms of Use.» و«you agree not to use the website in any manner intended to damage, disable, overburden, or impair any server or network connected to the website’s server» و«You must not attempt to obtain any materials or information stored on the website, its servers, or connected computers through any means not intentionally made available through the website.» و«You also agree not to delete or download large quantities of content from the website — including, but not limited to, user directories, e-books, user posts, or user information — and to refrain from misrepresenting or attempting to misrepresent your identity while using the website.»
  3. **الربط بالموقع:** «You are allowed to create a hyperlink to the website’s homepage, provided it is done legally, properly, and in a manner that does not harm Infath’s reputation or exploit the website... Framing the website on another website is prohibited, and no part of the website other than the homepage may be linked... For using any website content not mentioned above, please contact [info@infath.gov.sa].»
- **اتفاقية مستوى الخدمة** `https://infath.gov.sa/ar/sla/` و`/en/sla/` (HTTP 200، آخر تعديل 22/10/2026 10:49 AM): «Beneficiaries must not copy or use website content for commercial or personal purposes without permission» / «على المستفيدين الالتزام بعدم نسخ أو استخدام محتوى الموقع لأغراض تجارية أو شخصية دون إذن».
- **سياسة الخصوصية** `/ar/privacy-and-policy/` و`/en/privacy-and-policy/` (HTTP 200، آخر تعديل 09/09/2026 12:34 PM) للبيانات الشخصية والكوكيز ولا تمنح ترخيص حصد/إعادة نشر.
- **سياسة الوصول إلى المعلومات** `/ar/سياسة-الوصول-إلى-المعلومات-والخدمات-الرقمية/` و`/en/information-access-and-digital-services-policy/` (HTTP 200، آخر تعديل 09/09/2026 11:19 AM) تنظم طلبات الوصول والنشر الاستباقي ولا تمنح ترخيص زحف/إعادة نشر.
- لا توجد صفحة بيانات مفتوحة أو شروط API منفصلة في التذييل أو خريطة الموقع.

## Findings

- **robots.txt:** كل المسارات المستخدمة مسموحة (`Allow: /`) ولا Crawl-delay؛ لا توجد أي مخالفة robots. `www` يعيد 400 وغير مستخدم.
- **الشروط:** لا منع صريح للزحف الآلي، لكن قيود النسخ/إعادة الإنتاج/إعادة البيع والاستخدام التجاري والإسناد وتحميل كميات كبيرة والربط بغير الصفحة الرئيسية وشرط اتفاقية مستوى الخدمة بعدم النسخ/الاستخدام دون إذن تجعل إعادة النشر الكاملة أو الروابط العميقة أو أي استخدام تجاري بحاجة إلى مراجعة/إذن (`info@infath.gov.sa`).
- **سلوك السكربتات:** لا حاصد مخصص؛ الفحص عبر `inspect_websites.py` (يوميًا عبر `monitor.py`/`ci.sh`) و`probe_authorities.py` و`verify_site_profile.py --live` يجلب صفحات HTML عامة وsitemap.xml فقط عبر `common.fetch_page` (GET، كاش 900s، `retries=1`، timeout 20-35s، `ThreadPoolExecutor(12)` مشترك بين كل الجهات). لا CAPTCHA/login/paywall/WAF bypass ولا ترويسات سرية أو API داخلي.
- **UA وTLS وrobots:** `common.UA` متصفح Chrome/122 مزيف و`BROWSER_HEADERS` تحاكي المتصفح، والبروفايل يضيف `User-Agent: Mozilla/5.0` فيستبدل الوكيل. `common.fetch_page` لا يفحص robots/Crawl-delay برمجيًا، ويحتفظ بـ`insecure_fallback=True` (`curl -k`) عند أخطاء TLS؛ لم يُستخدم حيًا لأن TLS متحقق (`ssl_verify_result=0`، `tls_insecure=false`). الموقع يستجيب 200 لوكيل التدقيق الوصفي `t3meem-tos-audit/1.0`.
- **حقوق النشر/إعادة الاستضافة:** الأرشيف الحالي لا يحتوي أي عنصر أو ملف infath (`0` في `_data/circulars.json` و`_data/manual_items.json` و`assets/data/circulars.json` و`assets/pdf` و`assets/html`). الموجود فقط مراجع وصفية/فحص في `_data/inspection_state.json` و`_data/sweep_log.json` و`_data/coverage.json`/`docs/COVERAGE.md` (auth:infath: candidates=1 excluded=1 gaps=0) و`docs/fetch/infath.md` (يوثق روابط عميقة وملفات PDF). لا توجد إعادة توزيع فعلية الآن، لكن أي أرشفة مستقبلية لـ PDF/HTML كامل أو مقتطفات واسعة تحتاج مراجعة/إذنًا وإسنادًا وعدم استخدام تجاري.
- **المجمّعات (GLOBAL/SHARED):** infath تظهر في `_data/bawadir_window.json` بـ8 عناصر (regulator=infath، Press Release، `source` رسمي إلى `infath.gov.sa`) وفي `docs/COVERAGE.md`. شروط بوادر `https://bawadir.io/en/terms` البند 8(b) تحظر «scrape, crawl, or use any robot or automated means to access the Service» و8(a) تمنع النسخ/إعادة النشر/التوزيع خارج الاستخدام الداخلي؛ هذه مخالفة **GLOBAL/SHARED** مسجلة في تدقيق `bawadir` (noncompliant) ولا تحدد حكم infath لوجود بروفايل رسمي مباشر. robots بوادر يسمح بالمسارات المستخدمة وبلا Crawl-delay.

## Verdict

**`conditional`** — robots.txt يسمح بكل المسارات المستخدمة ولا Crawl-delay، ولا يوجد منع صريح للزحف الآلي في شروط الاستخدام، ولا توجد إعادة استضافة حالية لمحتوى infath. لكن المخاطر قائمة وقابلة للإدارة: UA متصفح مزيف (Chrome/122 وترويسة `Mozilla/5.0`)، غياب فرض robots/Crawl-delay برمجيًا، `insecure_fallback` (-k) الخطر، وقيود الشروط الصريحة على النسخ/إعادة الإنتاج/إعادة البيع/الاستخدام التجاري/تحميل كميات كبيرة والربط بغير الصفحة الرئيسية، وشرط اتفاقية مستوى الخدمة بعدم نسخ أو استخدام المحتوى تجاريًا أو شخصيًا دون إذن. لا يُرقّى الحكم إلى compliant بسبب هذه المخاطر، ولا إلى noncompliant لعدم وجود مخالفة robots أو منع صريح للزحف أو إعادة نشر فعلية.

## Required changes / Mitigations

**مطلوب:**
1. استبدال `common.UA` المزيف و`BROWSER_HEADERS` وإزالة `User-Agent: Mozilla/5.0` من `_data/fetch_profiles/infath.json` بوكيل وصفي مثل `t3meem-archive/1.0 (+URL/contact)`.
2. تعطيل `insecure_fallback` (`curl -k`) افتراضيًا أو جعله صريحًا اختياريًا بعد تسجيل الخطأ؛ TLS سليم لـ infath.
3. إضافة فحص `robots.txt` وفق RFC 9309 (مطابقة UA + longest-match) واحترام Crawl-delay برمجيًا قبل الجلب في `common.fetch_page` وكل المستدعين.
4. عدم إعادة استضافة PDF/HTML كاملة أو نشر كميات كبيرة/مقتطفات واسعة من infath.gov.sa دون ترخيص/إذن؛ الاكتفاء بالبيانات الوصفية والرابط الرسمي مع إسناد واضح، ومراعاة قيود الربط/النسخ والتواصل مع `info@infath.gov.sa` لأي استخدام للمحتوى غير الربط بالصفحة الرئيسية.

**تخفيفات مستمرة:**
- الإبقاء على الوتيرة المنخفضة الحالية (لا حاصد مخصص، 3 مصادر بروفايل + حتى رابطين مكتشفين، كاش 900s، `retries=1`، ThreadPool مشترك) وعدم تشغيل حاصد متزامن/ضخم أو تنزيل كميات كبيرة.
- توثيق أن الجلب يقتصر على HTML العام وsitemap.xml الرسمي ولا يستخدم `apirp.infath.gov.sa` أو CAPTCHA/paywall/WAF bypass أو نقاط API داخلية.
- متابعة إصلاح مخالفة شروط بوادر ضمن تدقيق `id=bawadir` (GLOBAL/SHARED)، وإعادة التدقيق عند أي تغيير في robots/الشروط أو إضافة عناصر infath للأرشيف.

## Evidence quotes

- **robots.txt** (`https://infath.gov.sa/robots.txt`, HTTP 200 `text/plain`):
  `User-agent: *` / `Allow: /` / `Sitemap: https://infath.gov.sa/sitemap.xml` — بلا Disallow وبلا Crawl-delay؛ كل المسارات المستخدمة Allowed وفق RFC 9309 longest-match.
- **www robots** (`https://www.infath.gov.sa/robots.txt`): HTTP 400 `Invalid Host header.` — النطاق www غير مستخدم.
- **شروط الاستخدام — حقوق الملكية الفكرية** (`https://infath.gov.sa/en/terms-of-use/`):
  «You may print one copy or download excerpts of any page from the website for personal use... You must not modify... It must always be acknowledged that Infath (or any other relevant party) is the owner of the intellectual property rights. No part of the website’s content may be used for commercial purposes without obtaining a license from Infath.»
- **شروط الاستخدام — الاستخدام المحظور** (`https://infath.gov.sa/en/terms-of-use/`):
  «Not to reproduce, duplicate, copy, or resell any part of the website in violation of the Terms of Use. ... you agree not to use the website in any manner intended to damage, disable, overburden, or impair any server or network... You must not attempt to obtain any materials or information stored on the website... through any means not intentionally made available through the website. You also agree not to delete or download large quantities of content from the website...»
- **شروط الاستخدام — الربط** (`https://infath.gov.sa/en/terms-of-use/`):
  «You are allowed to create a hyperlink to the website’s homepage... Framing the website on another website is prohibited, and no part of the website other than the homepage may be linked... For using any website content not mentioned above, please contact [info@infath.gov.sa].»
- **شروط الاستخدام — العربية** (`https://infath.gov.sa/ar/terms-of-use/`، آخر تعديل 21/06/2026 02:44 PM):
  «عدم إعادة إنتاج أو تكرار أو نسخ أو إعادة بيع أيّ جزء من الموقع بطريقة مخالفة لأحكام شروط الاستخدام... ويجب أن توضح أن إنفاذ (أو أي شخص آخر ذي علاقة) هو مالك الحقوق الفكرية لا يحق استخدام أي جزء من محتوى الموقع لأغراض تجارية دون الحصول على ترخيص بذلك من مركز الإسناد والتصفية «إنفاذ».»
- **اتفاقية مستوى الخدمة** (`https://infath.gov.sa/en/sla/` و`/ar/sla/`):
  «Beneficiaries must not copy or use website content for commercial or personal purposes without permission.» / «على المستفيدين الالتزام بعدم نسخ أو استخدام محتوى الموقع لأغراض تجارية أو شخصية دون إذن.»
- **سجل الأرشيف**: 0 عنصر/ملف infath في `circulars.json` و`manual_items.json` و`assets`؛ الموجود مراجع وصفية/فحص فقط.
- **شروط بوادر (GLOBAL/SHARED)** (`https://bawadir.io/en/terms`, HTTP 200):
  «You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; ...»

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id infath
```
