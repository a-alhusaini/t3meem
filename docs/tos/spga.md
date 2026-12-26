# ToS & robots audit — spga (الهيئة العامة لعقارات الدولة)

- **id:** `spga`
- **authority:** الهيئة العامة لعقارات الدولة (State Properties General Authority)
- **listing:** https://spga.gov.sa/
- **audited:** 2026-12-26
- **verdict:** **conditional** — robots.txt يسمح بكل المسارات المستخدمة ولا Crawl-delay، لكن الجالب ينتحل User-Agent متصفح Chrome/122 ويضيف ترويسات محاكاة متصفح، ولا يفحص robots/Crawl-delay برمجيًا، وشروط الاستخدام وإخلاء المسؤولية معطلتان عبر API (HTTP 400 ItemNotExist)، وسياسة الخصوصية تمنع نسخ/نشر المواد دون إذن خطي وسياسة البيانات المفتوحة تشترط موافقة الهيئة لإعادة النشر. الأرشيف حاليًا بلا أي عنصر من spga فلا إعادة استضافة قائمة.

## Approach

راجعنا `_data/fetch_profiles/spga.json`، `docs/fetch/spga.md`، مدخل `spga` في `_data/authorities.json` (`method: manual`)، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، `_data/feeds.json`، `_data/authority_probe.json`، `_data/inspection_state.json`، `_data/sweep_log.json`، `_data/coverage.json`، `_data/coverage_summary.json`، `_data/circulars.json`، `_data/manual_items.json`، `_data/arbiter_items.json`، `_data/bawadir_window.json`، `_data/watch_state.json`. وفُحصت السكربتات المطلوبة: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، إضافة إلى `probe_authorities.py` و`verify_tos_profile.py` و`docs/fetch/spga.md`. جرى كل التحقق الحي عبر `curl` وPython دون `-k` (TLS متحقق `ssl_verify_result=0`). لم يُعدَّل أي سكربت أو بروفايل.

**جرد المسارات والـendpoints المستخدمة فعليًا:**

- **`_data/fetch_profiles/spga.json` → `fetch_urls` (5 مصادر، كلها على `www.spga.gov.sa`):**
  - `https://www.spga.gov.sa/sitemap.xml` (`kind=sitemap`, GET) — HTTP 200 `text/xml` 31,538 bytes، 72 رابطًا ثابتًا فقط.
  - `https://www.spga.gov.sa/regulations-and-policies` (`kind=section`, GET) — HTTP 200 `text/html` 5808 bytes (هيكل Vue SPA فقط).
  - `https://www.spga.gov.sa/ApiGateway/api/News/GetLatest` (`kind=api`, GET) — HTTP 200 `application/json` 9,386 bytes، `Total=5`.
  - `https://www.spga.gov.sa/ApiGateway/api/TenderAnnouncement/GetLatest` (`kind=api`, GET) — HTTP 200 `application/json` 19,429 bytes، `Total=5`.
  - `https://www.spga.gov.sa/ApiGateway/api/RegulationsPolicies/PublicGetAll` (`kind=api`, POST) — HTTP 200 `application/json` 7,955 bytes، `Total=15` مع روابط PDF؛ GET يعيد HTTP 405.
- **`discovered.circular_urls` في البروفايل:** `/News` و5 روابط PDF مباشرة تحت `https://www.spga.gov.sa/ApiGateway/temp/` (أحدثها `2026/12/b9236c15-4e3c-48f1-af62-b324dece65db.pdf`؛ وأكبرها لائحة التصرف `2025/8/75970f5a-b4c8-4111-bd35-fafbc1cd6e41.pdf` بحجم 13,430,886 bytes).
- **ما توثقه `docs/fetch/spga.md` وتكشفه حزمة SPA `/js/app.7bb17255.js` (HTTP 200 `application/javascript` 289,470 bytes):** `VUE_APP_APIEndPoint=https://www.spga.gov.sa/ApiGateway/api/` ونحو 70 مسار API رسمي؛ الجالب يستخدم منها 3 واجهات فقط. الوثيقة تذكر أيضًا `News/PublicGetAll` (POST، HTTP 200 108,941 bytes، `Total=69`)، `TenderAnnouncement/PublicGetAll` (POST، HTTP 200 359,576 bytes، `Total=89`)، و`Rules/PublicGetAll` (GET HTTP 404). لا SharePoint `_api` ولا `_next/data` ولا Strapi ولا search proxy ولا API غير موثق.
- **قائمة السلطة (`_data/authorities.json`):** `https://spga.gov.sa/` (HTTP 200 `text/html` 5808 bytes، لا إعادة توجيه). تستخدمه `probe_authorities.py` و`inspection_state.json`/`authority_probe.json` (`http_status=200`, `size=5749` سابقًا). صفحات `/` و`/regulations-and-policies` و`/News` كلها أغلفة SPA بحجم 5808 bytes.
- **`_data/feeds.json`:** لا يحتوي أي خلاصة لـ spga. الاختبار الحي: `rss.xml` و`feed` و`atom.xml` و`feed.xml` تعيد HTTP 200 `text/html` 5808 bytes (هيكل SPA) لا RSS/Atom.
- **السكربتات المشتركة:** `inspect_websites.py` يجلب مصادر البروفايل الخمسة بـGET (لذا رابط POST يعيد 405) ثم حتى صفحتين داخليتين مكتشفتين؛ `verify_site_profile.py --live` يجلب حتى 6 مصادر بـGET؛ `monitor.py` يشغّل `inspect_websites.py` افتراضيًا؛ `probe_authorities.py` يجلب رابط السلطة؛ `coverage_audit.py` يعامل spga كفحص يدوي `auth:spga` بلا طلب شبكي. لا يوجد سكربت حاصد مخصص لـ spga في المستودع.
- **المجمّعات:** لا وجود لـ spga أو `spga.gov.sa` في `_data/bawadir_window.json` ولا `_data/arbiter_items.json` ولا `_data/watch_state.json` ولا `_data/feeds.json`؛ لذلك لا مكوّنات مجمّعات في هذا التدقيق.
- **الأرشيف:** صفر عناصر من spga في `_data/circulars.json` و`_data/manual_items.json` ولا أصول spga في المستودع.

## Robots.txt

`https://spga.gov.sa/robots.txt` و`https://www.spga.gov.sa/robots.txt` → **HTTP 200** `text/plain`، 97 bytes، `Last-Modified: Wed, 16 Dec 2026 10:20:44 GMT`، المحتوى متطابق:

```text
User-agent: *
Disallow: /error
Disallow: /en/error

Sitemap: https://www.spga.gov.sa/sitemap.xml
```

- **Crawl-delay:** لا يوجد (`null`).
- **تقييم RFC 9309 longest-match:** المجموعة الوحيدة `User-agent: *` تنطبق على `common.UA` (Chrome/122 المزيف) وعلى الـUA الوصفي `t3meem-archive/1.0 (+...)` وعلى أي وكيل. المسارات المحظورة `/error` و`/en/error` فقط، ولا يوجد أي مسار مستخدم يبدأ بها. جميع المسارات المستخدمة: `/`، `/sitemap.xml`، `/regulations-and-policies`، `/News`، `/ApiGateway/api/*`، `/ApiGateway/temp/*.pdf`، `/robots.txt` — **كلها مسموحة** (قاعدة السماح الضمنية `/` مع أطول مطابقة لـ`Disallow` لا تنطبق). **لا يوجد أي مسار Disallowed.**
- **WAF:** طلب أي مسار — بما فيه `robots.txt` و`sitemap.xml` — بوكيل curl الافتراضي `curl/8.5.0` يعيد **HTTP 500** صفحة خطأ SPGA (`text/html` 72,011 bytes). لكن **UA وصفي `t3meem-archive/1.0`** أعاد **HTTP 200** على `robots.txt` (97 bytes)، `/` (5808 bytes)، `sitemap.xml` (31,538 bytes)، و`PrivacyManagement/PublicGetone` (21,367 bytes). كما أن UA الفارغ و`common.UA` يعيدان 200. إذن الحجب موجّه لوكيل curl الافتراضي فقط، وانتحال متصفح Chrome/122 ليس ضروريًا.
- **TLS:** `spga.gov.sa` و`www.spga.gov.sa` يتحققان دون `-k` (`ssl_verify_result=0`).

## Terms of Service

- **`https://www.spga.gov.sa/terms-of-use`** و`/en/terms-of-use` — HTTP 200 `text/html` 5808 bytes (هيكل SPA)، والواجهة الخلفية **`https://www.spga.gov.sa/ApiGateway/api/UseTerms/PublicGetone`** تعيد **HTTP 400** `application/json` 134 bytes:
  ```json
  {"exCode":"...","message":"{\"MemberNames\":[],\"ErrorMessage\":\"ItemNotExist\"}","type":"Business"}
  ```
  بالعربية والإنجليزية (ومع/بدون شرطة نهائية). **لا يوجد نص شروط استخدام قابل للقراءة حاليًا.**
- **`https://www.spga.gov.sa/disclaimer`** و`/en/disclaimer` — HTTP 200 هيكل SPA 5808 bytes، و**`Disclaimer/PublicGetone`** يعيد **HTTP 400** بنفس `ItemNotExist`. **لا يوجد نص إخلاء مسؤولية.**
- **`https://www.spga.gov.sa/privacy`** و`/en/privacy` — المحتوى من **`PrivacyManagement/PublicGetone`** (HTTP 200 `application/json` 21,367 bytes): «سياسة الاستخدام الآمن والخصوصية» (آخر تحديث 2024/11/12). البنود ذات الصلة:
  - البند 4 (عربي) / 6 (إنجليزي) «الاستخدام الآمن»: «يمنع استخدام أي وسيلة، أو برنامج، أو إجراء لاعتراض التشغيل الصحيح للموقع» / «It is not allowed to use any means, program, or procedure to intercept the proper operation of the site» — **لا يمنع الزحف/الحصد صراحة** بل يعترض التشغيل.
  - البند 5 (عربي) / 7 (إنجليزي) «حقوق الملكية»: «حقوق الطبع والنشر والبيانات والمواد وكافة حقوق الملكية الفكرية ... ويُمنَع منعاً باتاً نسخها، أو نشرها، أو استخدامها بطريقة تخالف ما نشرت لأجله، أو أن تستغل لأهداف ومصالح شخصية دون إذن خطي مسبق من الهيئة» / «It is strictly forbidden to copy, publish or use them in a way that violates what was published for or exploited for personal interests and gains without prior written permission from the Authority».
- **`https://www.spga.gov.sa/open-data-policy`** — المحتوى عبر POST `OpenData/PublicGetAll/` بفلتر `code=OpenDataPolicy` (HTTP 200 `application/json` 6,687 bytes):
  - «يجب استخدام البيانات في النطاق والسياق والمدة الزمنية التي تم نشرها فيها وعدم تحريفها أو تغيير سماتها أو تاريخها».
  - «يجب الإشارة إلى مصدر البيانات المذكورة أو إلى اسم الهيئة في حال تم استخدامها».
  - «يجب أخذ موافقة الهيئة في حال إعادة نشرها أو نشر البيانات التي تم استخراجها بالاعتماد عليها» / «Permission from the authority must be obtained for republication or publication of data extracted based on it».
  - «إن الهيئة العامة لعقارات الدولة غير مسؤولة عن أي عمليات أو تحليلات ناتجة عن استخدام البيانات المفتوحة...».
- **`https://www.spga.gov.sa/service-level-agreement`** — عبر `ServiceLevelAgreement/PublicGetone` (HTTP 200 `application/json` 23,793 bytes): اتفاقية مستوى خدمة ولا ترخّص الحصد.
- **الخلاصة:** لا يوجد منع صريح للوصول الآلي/الزحف في النصوص المتاحة، لكن صفحات الشروط وإخلاء المسؤولية الرسميتان معطلتان (`400 ItemNotExist`)؛ وسياسة الخصوصية تمنع النسخ/النشر/الاستخدام على نحو يخالف غرض النشر أو لمصلحة شخصية دون إذن خطي؛ وسياسة البيانات المفتوحة تشترط موافقة الهيئة لإعادة نشر البيانات المستخرجة مع الإسناد وعدم التحريف.

## Findings

1. **robots.txt متسامح:** HTTP 200 على المضيفين (97 bytes)، `User-agent: *` مع `Disallow: /error` و`Disallow: /en/error` فقط، بلا Crawl-delay. جميع المسارات المستخدمة مسموحة وفق RFC 9309 longest-match لـ`common.UA` والـUA الوصفي. المساران المحظوران غير مستخدمين.
2. **WAF وانتحال UA:** `common.UA` هو `Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36` (متصفح مزيف غير وصفي)، والبروفايل يضيف `Referer` و`Origin` و`Accept-Language: ar,en;q=0.9` و`lang: ar` و`Accept` لمحاكاة المتصفح. البروفايل يذكر صراحة أن «User-Agent متصفح عادي» يكفي «لتجاوز WAF». الاختبار الحي يثبت أن `curl/8.5.0` فقط يعيد 500 بينما UA وصفي `t3meem-archive/1.0` يعيد 200 لكل الموارد، أي أن انتحال المتصفح غير ضروري ويمكن إزالته.
3. **غياب فحص robots/Crawl-delay برمجيًا:** `common.fetch_page` ينفّذ `curl -sS -L --compressed -A <common.UA>` مع cache 900s و`retries=1` و`timeout` 20–35s، ولا يقرأ `robots.txt` ولا يفرض `Crawl-delay`. `insecure_fallback=True` يسقط صامتًا إلى `curl -k` عند أخطاء الشهادة، لكنه لم يُفعّل مع spga لأن TLS متحقق (`ssl_verify_result=0`).
4. **الوتيرة والحجم:** منخفضان/مهذبان: `inspect_websites.py` يعالج مصادر البروفايل الخمسة متسلسلة لكل جهة داخل `ThreadPoolExecutor(12)` ثم حتى صفحتين مكتشفتين؛ `verify_site_profile.py --live` حتى 6 مصادر؛ `monitor.py` يشغّل inspect افتراضيًا؛ `coverage_audit.py` لا يجلب الشبكة. لا تجاوز CAPTCHA/تسجيل دخول/paywall ولا ترويسات خفية. لكن رابط POST في البروفايل يُطلب بـGET عبر السكربتات المشتركة فيعيد 405.
5. **API رسمي لا داخلي:** `ApiGateway/api/*` هو نفس الباكند الذي يستدعيه تطبيق Vue SPA؛ `RegulationsPolicies/PublicGetAll` و`News/PublicGetAll` و`TenderAnnouncement/PublicGetAll` POST فقط (GET→405)؛ `Rules/PublicGetAll` يعيد 404. لا SharePoint `_api` ولا `_next/data` ولا Strapi ولا search proxy. ملفات PDF تُخدم مباشرة `application/pdf` (HTTP 206 عند طلب أول 1024 bytes، `%PDF-1.7`، 786,887 bytes و13,430,886 bytes) وبـTLS متحقق.
6. **حقوق النشر وإعادة النشر:** الأرشيف الحالي بلا أي عنصر من spga (صفر في `circulars.json` و`manual_items.json`) فلا إعادة استضافة PDF/HTML قائمة. لكن أي حصد مستقبلي كامل لملفات PDF (~13MB) أو لقطات HTML أو بيانات مستخرجة ونشرها علنًا قد يخالف بند حقوق الملكية (إذن خطي مسبق) وسياسة البيانات المفتوحة (موافقة لإعادة النشر + إسناد + عدم تحريف). `docs/fetch/spga.md` يوجّه إلى تخزين PDF محليًا عند الحصد.
7. **الشروط الرسمية غامضة/معطلة:** `/terms-of-use` و`/disclaimer` يعيدان 200 كهيكل SPA فقط، وواجهتا `UseTerms/PublicGetone` و`Disclaimer/PublicGetone` تعيدان HTTP 400 `ItemNotExist`؛ لا يمكن التحقق من وجود منع للزحف في الشروط غير المتاحة. `PrivacyManagement` و`OpenData` متاحان ويحملان القيود المذكورة.
8. **الخلاصات والمجمّعات:** `feeds.json` بلا spga؛ لا RSS/Atom (كل المحاولات تعيد هيكل SPA 5808 bytes)؛ `sitemap.xml` 72 رابطًا ثابتًا يشمل صفحات الشروط/الخصوصية/إخلاء المسؤولية/البيانات المفتوحة. لا أثر لـ spga في `bawadir_window.json` أو `arbiter_items.json` أو `watch_state.json`، فلا مكوّنات مجمّعات ولا مخالفة GLOBAL/SHARED.

## Verdict

**conditional** — لا يوجد مسار محظور في robots.txt ولا منع صريح للزحف/الحصد الآلي في النصوص المتاحة، والوتيرة منخفضة والأرشيف لا يعيد استضافة أي مادة من spga حاليًا. لكن المخاطر قائمة وقابلة للإدارة: (أ) انتحال User-Agent متصفح Chrome/122 مع ترويسات محاكاة متصفح لتجاوز WAF رغم أن UA وصفي يعمل 200؛ (ب) عدم فحص robots/Crawl-delay برمجيًا ووجود `insecure_fallback=True` عام؛ (ج) بند حقوق الملكية في سياسة الاستخدام الآمن والخصوصية يمنع نسخ/نشر المواد أو استغلالها لمصالح شخصية دون إذن خطي مسبق، وسياسة البيانات المفتوحة تشترط موافقة الهيئة لإعادة نشر البيانات المستخرجة والإسناد وعدم التحريف؛ (د) شروط الاستخدام وإخلاء المسؤولية معطلتان (HTTP 400 ItemNotExist) فتتطلب متابعة يدوية. لذلك لا يصح `compliant`، ولا يوجد فعل مخالف صريح قائم يستوجب `noncompliant` (لا إعادة استضافة حالية ولا منع صريح للحصد الآلي).

## Required changes / Mitigations

**تغييرات مطلوبة:**

- استبدال `common.UA` (Chrome/122 المزيف) والبروفايل بوكيل وصفي مثل `t3meem-archive/1.0 (+contact/URL)`، وإزالة ترويسات محاكاة المتصفح (`Referer`/`Origin`/`Accept-Language`/`lang`) قدر الإمكان، لأن UA الوصفي يحصل على HTTP 200 فعليًا.
- إضافة فحص `robots.txt` وفق RFC 9309 (مطابقة UA + longest-match) واحترام `Crawl-delay` برمجيًا في `common.fetch_page` واستخدامه في `inspect_websites.py` و`verify_site_profile.py` و`probe_authorities.py`، مع التعامل الحذر مع 403/404/5xx.
- تعطيل `insecure_fallback` صراحةً لمضيفي `spga.gov.sa`/`www.spga.gov.sa` (TLS سليم) ومنع السقوط الصامت إلى `curl -k`.
- الإبقاء على أرشفة spga كبيانات وصفية ورابط رسمي فقط، وعدم إعادة نشر ملفات PDF كاملة أو لقطات HTML أو بيانات مستخرجة علنًا دون موافقة كتابية مسبقة من الهيئة؛ عند الإذن يلزم الإسناد لـ«الهيئة العامة لعقارات الدولة» وعدم التحريف أو التغيير.
- متابعة الهيئة كتابيًا (`cs@spga.gov.sa` أو `OD@spga.gov.sa` أو `it.support@spga.gov.sa`) لطلب نسخة/توضيح شروط الاستخدام وإخلاء المسؤولية (HTTP 400 ItemNotExist) وطلب إذن/ترخيص للوصول الآلي والأرشفة غير التجارية، وحفظ الرد في سجل التدقيق.

**تخفيفات حالية:**

- إبقاء spga ضمن الفحص اليدوي/منخفض الوتيرة (`auth:spga` في `coverage_audit.py`) وعدم تشغيل حاصد آلي عالي الحجم؛ الكاش 900s، `retries=1`، timeout 20–35s، معالجة متسلسلة لكل جهة.
- الاكتفاء حاليًا بروابط المصدر الرسمية والبيانات الوصفية (العناوين والتواريخ وروابط PDF على `www.spga.gov.sa`) دون تنزيل/إعادة استضافة الملفات الكاملة في المستودع العلني.
- إسناد واضح «الهيئة العامة لعقارات الدولة — spga.gov.sa» وحفظ رابط المصدر وإشعار الحقوق في أي صفحة مستقبلية، وعدم الإيحاء برعاية رسمية أو استخدام تجاري.
- مراجعة `/terms-of-use` و`/disclaimer` و`/privacy` و`/open-data-policy` دوريًا لرصد إصلاح واجهات الشروط أو أي تحديث.
- عدم استغلال WAF أو إرسال ترويسات انتحال متصفح؛ إذا حجب الخادم UA الوصفي فيجب اعتباره رفضًا للوصول الآلي والتوقف ومتابعة الجهة.

## Evidence quotes

```text
# https://spga.gov.sa/robots.txt and https://www.spga.gov.sa/robots.txt
# HTTP 200 text/plain 97 bytes, Last-Modified: Wed, 16 Dec 2026 10:20:44 GMT (identical on both hosts)
User-agent: *
Disallow: /error
Disallow: /en/error

Sitemap: https://www.spga.gov.sa/sitemap.xml
```

```text
# https://www.spga.gov.sa/robots.txt — WAF / User-Agent test (live)
UA=t3meem-archive/1.0            -> HTTP 200 text/plain 97 bytes (also / 200, sitemap.xml 200, API 200)
UA=curl/8.5.0 (default curl)     -> HTTP 500 text/html 72,011 bytes (SPGA error page)
UA=common.UA Chrome/122 (spoofed)-> HTTP 200
UA empty (-H 'User-Agent:')      -> HTTP 200
```

```text
# https://www.spga.gov.sa/sitemap.xml
HTTP 200 text/xml 31,538 bytes; 72 <loc> entries, including:
https://www.spga.gov.sa/terms-of-use
https://www.spga.gov.sa/privacy
https://www.spga.gov.sa/disclaimer
https://www.spga.gov.sa/open-data-policy
https://www.spga.gov.sa/service-level-agreement
# no documents/PDFs listed; SPA pages only
```

```text
# https://www.spga.gov.sa/ApiGateway/api/UseTerms/PublicGetone (also /terms-of-use shell 5808 bytes)
HTTP 400 application/json; charset=utf-8 134 bytes (ar and en)
{"exCode":"3af1a2f8-06c5-458a-91ae-9ac7a9c701f6","message":"{\"MemberNames\":[],\"ErrorMessage\":\"ItemNotExist\"}","type":"Business"}
```

```text
# https://www.spga.gov.sa/ApiGateway/api/Disclaimer/PublicGetone (also /disclaimer shell 5808 bytes)
HTTP 400 application/json; charset=utf-8 134 bytes (ar and en)
{"exCode":"549f84ce-4ad0-44c7-bdcc-f01ac2b4ae37","message":"{\"MemberNames\":[],\"ErrorMessage\":\"ItemNotExist\"}","type":"Business"}
```

```text
# https://www.spga.gov.sa/ApiGateway/api/PrivacyManagement/PublicGetone
HTTP 200 application/json 21,367 bytes; last updated 2024/11/12
4.الاستخدام الآمن للموقع والخدمات المقدمة
... يمنع استخدام أي وسيلة، أو برنامج، أو إجراء لاعتراض التشغيل الصحيح للموقع.
5.حقوق الملكية
حقوق الطبع والنشر والبيانات والمواد وكافة حقوق الملكية الفكرية المتوفرة والموجودة على موقعنا هي أصول تعود ملكيتها للهيئة أو جهات أخرى تابعة أو تتعامل مع الهيئة، ويُمنَع منعاً باتاً نسخها، أو نشرها، أو استخدامها بطريقة تخالف ما نشرت لأجله، أو أن تستغل لأهداف ومصالح شخصية دون إذن خطي مسبق من الهيئة.
# English counterpart §6/§7:
It is not allowed to use any means, program, or procedure to intercept the proper operation of the site.
It is strictly forbidden to copy, publish or use them in a way that violates what was published for or exploited for personal interests and gains without prior written permission from the Authority.
```

```text
# POST https://www.spga.gov.sa/ApiGateway/api/OpenData/PublicGetAll/ (Filter: code=OpenDataPolicy)
HTTP 200 application/json 6,687 bytes
شروط الاستخدام:
- يجب استخدام البيانات في النطاق والسياق والمدة الزمنية التي تم نشرها فيها وعدم تحريفها أو تغيير سماتها أو تاريخها.
- يجب الإشارة إلى مصدر البيانات المذكورة أو إلى اسم الهيئة في حال تم استخدامها.
- يجب أخذ موافقة الهيئة في حال إعادة نشرها أو نشر البيانات التي تم استخراجها بالاعتماد عليها.
# English:
- The data source mentioned or the name of the authority should be attributed if used.
- Permission from the authority must be obtained for republication or publication of data extracted based on it.
```

```text
# POST https://www.spga.gov.sa/ApiGateway/api/RegulationsPolicies/PublicGetAll
HTTP 200 application/json 7,955 bytes, Total=15 (GET -> HTTP 405)
Data[0]: سياسة تعارض المصالح في تطبيق أحكام نظام المنافسات والمشتريات الحكومية ولائحته التنفيذية
Data[0].AttachmentArFilePath: https://www.spga.gov.sa/ApiGateway/temp/2026/12/b9236c15-4e3c-48f1-af62-b324dece65db.pdf
```

```text
# https://www.spga.gov.sa/ApiGateway/temp/2026/12/b9236c15-4e3c-48f1-af62-b324dece65db.pdf
HTTP 206 Partial Content application/pdf, Content-Range: bytes 0-1023/786887, ssl_verify_result=0
%PDF-1.7
# 2025/8/75970f5a-b4c8-4111-bd35-fafbc1cd6e41.pdf -> Content-Range: bytes 0-1023/13430886
```

```text
# Other live endpoints
News/GetLatest: HTTP 200 application/json 9,386 bytes Total=5
News/PublicGetAll (POST): HTTP 200 108,941 bytes Total=69
TenderAnnouncement/GetLatest: HTTP 200 19,429 bytes Total=5
TenderAnnouncement/PublicGetAll (POST): HTTP 200 359,576 bytes Total=89
Rules/PublicGetAll: HTTP 404
ServiceLevelAgreement/PublicGetone: HTTP 200 23,793 bytes (no scraping license)
/ and /regulations-and-policies and /News: HTTP 200 text/html 5808 bytes (SPA shell)
rss.xml / feed / atom.xml / feed.xml: HTTP 200 text/html 5808 bytes (SPA shell, no RSS)
/js/app.7bb17255.js: HTTP 200 application/javascript 289,470 bytes (VUE_APP_APIEndPoint=https://www.spga.gov.sa/ApiGateway/api/)
```

```text
# Scraper code quotes
common.py: UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36'
common.py: fetch_page(..., insecure_fallback: bool = True) -> if res['rc'] in SSL_RCS and insecure_fallback: _curl_once(..., insecure=True)  # curl -k fallback, not triggered for spga
common.py: no robots.txt or Crawl-delay check anywhere in fetch_page
inspect_websites.py: ThreadPoolExecutor(max_workers=12), sequential profile sources per authority, up to follow=2 discovered links
verify_site_profile.py: live_proof fetches sources[:6] with GET only (POST URL gets 405)
coverage_audit.py: spga appears as manual auth:spga, no network request
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id spga
```
