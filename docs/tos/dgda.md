# ToS & robots audit — dgda (هيئة تطوير بوابة الدرعية — DGDA)

- **id:** `dgda`
- **authority:** هيئة تطوير بوابة الدرعية (DGDA)
- **listing:** https://www.dgda.gov.sa/ar/
- **audited:** 2026-12-26
- **verdict:** **noncompliant** — robots.txt يسمح بكل المسارات المستخدمة، لكن «الشروط والأحكام» الرسمية تمنع صراحةً الدخول إلى الموقع أو استخدامه «عن طريق أي برنامج آلي أو نظام خبير أو وكيل إلكتروني أو "روبوت"» (وبالإنجليزية: «access or use the Website by means of any automated program, expert system, electronic agent or “bot”»)، والبروفايل/السكربتات المشتركة تجلب الموقع آليًا بشكل مجدول.

## Approach

راجعنا `_data/fetch_profiles/dgda.json`، `docs/fetch/dgda.md`، مدخل `dgda` في `_data/authorities.json`، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، `_data/feeds.json`، `_data/authority_probe.json`، `_data/inspection_state.json`، `_data/coverage.json`، `_data/coverage_summary.json`، `_data/sweep_log.json`، `_data/circulars.json`، `_data/manual_items.json`، `_data/bawadir_window.json`، `_data/arbiter_items.json`، و`_data/watch_state.json`. وفُحصت السكربتات: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، `probe_authorities.py`، `bawadir_probe.py`، و`sources.py`. جرى فحص حي عبر `curl`/Python بـ `common.UA` (Chrome/122) وبدون `-k`، ولم يُعدَّل أي سكربت أو بروفايل.

**جرد الروابط والـendpoints الحية:**

- **`_data/fetch_profiles/dgda.json` → `fetch_urls` (3 مصادر، `strategy: json-api`):**
  - `https://www.dgda.gov.sa/api/news-articles?locale=ar&limit=50` — `json-api`، HTTP 200 `application/json` 10,879 بايت (50 مقالًا، `total=159`، `hasNext=true`، `endCursor` موجود)؛ الصفحة التالية مع cursor أعادت HTTP 200 11,531 بايت؛ `locale=en&limit=50` أعادت HTTP 200 10,271 بايت. البروفايل يوثق ترقيم `&cursor={endCursor}` وحد `limit` الأقصى 50 (4 صفحات). الواجهة اكتُشفت من chunk الرسمي `5519.86c8d3f02e2ab9ff.js` ويستخدمها زر «تحميل المزيد» في الموقع، وهي API JSON عامة لا تتطلب مصادقة.
  - `https://www.dgda.gov.sa/ar/media-room` — `section`، HTTP 200 `text/html` 40,210 بايت، العنوان «غرفة الوسائط | Diriyah Gate Development Authority».
  - `https://www.dgda.gov.sa/ar` — `listing`، HTTP 200 `text/html` 46,050 بايت؛ `https://www.dgda.gov.sa/` يعيد 200 إلى `/ar`، و`https://www.dgda.gov.sa/ar/` يعيد 200. التذييل يربط `/ar/privacy-policy`، `/ar/cookie-policy`، `/ar/open-data`، `/ar/contact-us/data-request`، `/ar/contact-us/exercise-your-rights`، `/ar/terms-and-conditions`.
- **`discovered.circular_urls` (8 روابط مقالات `/ar/media-room/{path}`):** `ro-renames-dgda-to-dda-2026` (تحقق حي: HTTP 200 39,818 بايت)، `an-important-announcement-regarding-the-postponement-of-the-expropriation`، `compensation-begins-for-landowners-of-certain-areas-within-the-districts-of-alkhuzama-alnakheel-irqa`، `announcement-on-the-start-of-expropriation-of-areas-within-the-districts-of-khozama-nakheel-irqah`، `announcement-on-the-start-of-expropriation-within-alfaisaliyah-districts-in-diriyah-area`، `road-closure`، `public-notice-road-closures-near-diriyah-flagpole-roundabout`، `important-announcement`.
- **المضيف الوحيد للجلب المباشر هو `www.dgda.gov.sa`.** `_data/authorities.json` يحوي `id=dgda`، `method=manual`، `listing=https://www.dgda.gov.sa/ar/`، `bawadir_id=dgda`؛ `probe_authorities.py` يجلب رابط الإدراج `/ar/`. `inspect_websites.py` يحمّل البروفايل لكل جهة (حتى manual) ويجلب مصادره الثلاثة، و`monitor.py`/`ci.sh` يشغّلانه دوريًا؛ `verify_site_profile.py --live` يجلب المصادر الثلاثة (تحقق حي: `[OK ] dgda ... | http=200 bytes=86746 candidates=0 kw=0`، `PROFILES: total=1 passed=1 failed=0 live=True`، TLS متحقق). `coverage_audit.py` يعامل `auth:dgda` كفحص يدوي بلا طلب لموقع الهيئة.
- **غير مستخدم:** لا SharePoint `_api`، ولا Next.js `_next/data`، ولا Strapi، ولا search proxy، ولا PDF في الجلب الفعلي. `_data/feeds.json` لا يحوي أي خلاصة dgda؛ `/api/graphql` يعيد HTTP 405 («Method Not Allowed»)، و`sitemap.xml` (HTTP 200 `text/xml` 975 بايت، ~60 رابطًا للصفحات الثابتة فقط ولا يضم مقالات المركز الإعلامي) غير مستخدم؛ `robots.txt` يعلنه بشكل معطوب: `Sitemap: undefined/sitemap.xml`. `dgda.gov.sa` بدون `www` يعيد HTTP 525 ولا يُستخدم.
- **المجمّعات:** `dgda` يظهر في `_data/bawadir_window.json` (6 عناصر `regulator=dgda`: أمر ملكي 2026-11-29 وخمسة أخبار صحفية) وضمن `docs/COVERAGE.md` (`auth:dgda` فحص يدوي عبر لقطة بوادر)؛ ولا يظهر في `_data/arbiter_items.json` ولا `_data/watch_state.json`. لذلك أُدرج مكوّن بوادر المشترك مع تسجيل مخالفته كـ GLOBAL/SHARED.

## Robots.txt

- **`https://www.dgda.gov.sa/robots.txt` → HTTP 200 `text/plain`، 71 بايت، `ssl_verify_result=0`:**

```text
User-agent: *
Allow: /

Sitemap: undefined/sitemap.xml
```

- **`https://dgda.gov.sa/robots.txt` (بدون www) → HTTP 525** من Cloudflare («SSL handshake failed»)، والمضيف غير مستخدم في البروفايل/السكربتات.
- **تقييم RFC 9309 longest-match:** مجموعة `User-agent: *` تنطبق على `common.UA` (Chrome/122) ولأي وكيل آخر. لا توجد أي قاعدة `Disallow` ولا `Crawl-delay`؛ `Allow: /` (طول 1) يطابق جميع المسارات المستخدمة: `/api/news-articles?locale=ar&limit=50[&cursor=…]`، `/ar/media-room`، `/ar`، `/ar/`، وكل `/ar/media-room/<slug>` (معاملات الاستعلام لا تحول دون المطابقة). **لا يوجد أي مسار Disallowed قيد الاستخدام.** لا 403/404/unreachable لـ robots.txt على مضيف الجلب `www`.

## Terms of Service

الشروط الرسمية مرتبطة من تذييل الرئيسية وتعمل بـ HTTP 200:

- **`https://www.dgda.gov.sa/ar/terms-and-conditions`** — «الشروط والأحكام | Diriyah Gate Development Authority»، HTTP 200 `text/html` 45,632 بايت، `lastModifiedAt=2024-09-26T00:49:02.000Z` في `__NEXT_DATA__`.
- **`https://www.dgda.gov.sa/en/terms-and-conditions`** — HTTP 200 `text/html` 43,252 بايت، Terms and Conditions (تستخدم تسمية DDA/الدرعية بعد تعديل المسمى).
- **`https://www.dgda.gov.sa/ar/privacy-policy`** (HTTP 200، 51,121 بايت، تحديث يناير 2025) و`/en/privacy-policy` (200، 46,825 بايت).
- **`https://www.dgda.gov.sa/ar/cookie-policy`** (HTTP 200، 38,539 بايت، تحديث سبتمبر 2024).
- **`https://www.dgda.gov.sa/ar/open-data`** (HTTP 200، 33,555 بايت) وصفحاتها الفرعية `open-data-principles` / `how-to-use-open-data` / `the-purpose-of-open-data` / `open-data-library` / `data-request` (كلها 200)، إضافة إلى `/ar/contact-us/data-request` (200، عنوانه «البيانات المفتوحة»)، `/ar/contact-us/exercise-your-rights` (200)، `/ar/freedom-of-information` (200)؛ هذه صفحات بيانات/حقوق وليست شروط استخدام.

**النتائج النصية الحرفية:**

1. **منع صريح للوصول الآلي/البوت (إجراءات محظورة — البند أ):**
   - عربي: «أنت توافق بموجبه على عدم: (أ) الدخول إلى موقعنا الإلكتروني أو استخدامه عن طريق أي برنامج آلي أو نظام خبير أو وكيل إلكتروني أو "روبوت" ، ولا تمنح أي شخص أو كيان حق الدخول إلى الموقع بهذه الوسائل؛»
   - إنجليزي: «PROHIBITED ACTIONS You agree not to: (a) access or use the Website by means of any automated program, expert system, electronic agent or “bot,” nor give any person or entity access to the Website by such means;»
2. **منع الكشط/النسخ/إعادة النشر التجاري (البند ح):**
   - عربي: «(ح) كشط أو نسخ أو إعادة نشر أو ترخيص أو بيع البيانات أو المعلومات الموجودة على الموقع إذا قمت بذلك لأغراض تجارية؛»
   - إنجليزي: «(h) scrape, copy, republish, license, or sell the data or information on the Website if you do so for commercial purposes;»
3. **قيود حقوق الملكية الفكرية/المحتوى:** «إعادة نشر المواد من هذا الموقع (بما في ذلك إعادة النشر على موقع إلكتروني آخر)، أو بيع أو تأجير أو ترخيص المواد من الموقع؛ عرض أي مادة من الموقع في الأماكن العامة دون الحصول على إذن صريح؛ إعادة إنتاج أو تكرار أو نسخ أو استخدام المواد على هذا الموقع لأغراض تجارية؛ ... إعادة توزيع المواد من هذا الموقع ...» كما ينص بند المحتوى: «لا يجوز إعادة نشر أي جزء من المحتوى، وعرضه علنًا، ونسخه، ونشره، وتحميله، ونقله، وترجمته، وتشفيره، وتوزيعه، وتخزينه، واعتماده بأي شكل من الأشكال ... دون الحصول على موافقة خطية صريحة ومسبقة من هيئة تطوير الدرعية» (والإنجليزية: «You must not republish material from this Website (including republication on another website) ... Redistribute material from this Website, except for content specifically and expressly made available for redistribution»).
4. **الاستخدام المحلي/الخاص:** «نقدًم موقعنا الإلكتروني هذا للاستخدام المحلي والخاص فقط. أنت توافق بموجبه على عدم استخدام الموقع لأي أغراض تجارية أو ربحية.»
5. **البيانات المفتوحة:** «البيانات المفتوحة هي معلومات قابلة للقراءة آليًا يمكن لأي شخص استخدامها وإعادة استخدامها ونشرها بحرية - سواء كانوا أفرادًا أو شركات أو جهات عامة - مع الالتزام بمتطلبات التراخيص القانونية التي يتم توفيرها من خلالها عبر البوابة الوطنية للبيانات المفتوحة.» هذه تخص منصة البيانات المفتوحة المنشورة عبر البوابة الوطنية (CSV/XLS/JSON/XML) ولا تمنح ترخيصًا لأخبار/صفحات الموقع ولا تستثني منع الوصول الآلي في الشروط.

## Findings

1. **Robots متسامح:** `robots.txt` على `www.dgda.gov.sa` HTTP 200، `User-agent: * / Allow: /` بلا Disallow وبلا Crawl-delay؛ كل المسارات المستخدمة مسموحة وفق RFC 9309 longest-match. `Sitemap` معطوب (`undefined/sitemap.xml`) لكن `sitemap.xml` الصحيح 200 وغير مستخدم. مضيف apex يعيد 525 وغير مستخدم.
2. **مخالفة شروط صريحة:** البند «إجراءات محظورة» (أ) في `/ar/terms-and-conditions` و`/en/terms-and-conditions` يحظر صراحةً الوصول/الاستخدام «عن طريق أي برنامج آلي أو نظام خبير أو وكيل إلكتروني أو "روبوت"» / «by means of any automated program, expert system, electronic agent or “bot”». الجلب الآلي النشط عبر البروفايل (API + media-room + /ar) و`inspect_websites.py`/`monitor.py`/`verify_site_profile.py`/`probe_authorities.py` ينطبق عليه البند مباشرة.
3. **سلوك الجالب:** `common.UA` متصفح Chrome/122 مزيف وغير وصفي ولا يعرّف t3meem؛ البروفايل يوصي صراحةً بـ«User-Agent متصفح كامل» و`Referer` لتفادي Cloudflare. `common.fetch_page` لا يقرأ robots.txt ولا يطبق Crawl-delay برمجيًا، ويستخدم `insecure_fallback=True` يسقط إلى `curl -k` عند أخطاء TLS (لم يحدث مع dgda؛ TLS سليم). الترويسات عادية (`Accept-Language`، `Upgrade-Insecure-Requests`، `Accept`/`Referer` للـAPI) ولا CAPTCHA/login/paywall/WAF bypass، لكن الوصول الآلي نفسه ممنوع بالشروط. الوتيرة منخفضة (3 مصادر، كاش 900s، retries=1، معالجة متسلسلة لكل جهة) لكنها مجدولة ومتكررة.
4. **واجهة غير موثقة بشروط API:** `/api/news-articles` هو JSON عام يستخدمه زر «تحميل المزيد» في الموقع، وليس SharePoint `_api` ولا `_next/data` ولا Strapi ولا GraphQL؛ لا توجد شروط API/بيانات مفتوحة منفصلة تسمح بالحصد الآلي، والبروفايل يخطط لسحب 159 مقالًا آليًا وتصفيتها.
5. **لا إعادة استضافة حالية:** `_data/circulars.json` و`_data/manual_items.json` لا يحويان أي عنصر مصدره `dgda.gov.sa` أو «الدرعية»، ولا يوجد `assets/`. لكن أي نشر/تخزين/توزيع/عرض علني مستقبلي للمحتوى سيتعارض مع قيود النسخ/النشر/التوزيع/الاستخدام التجاري في الشروط.
6. **المجمّعات (GLOBAL/SHARED):** `dgda` يظهر في `_data/bawadir_window.json` (6 عناصر) و`docs/COVERAGE.md`. شروط بوادر `https://bawadir.io/en/terms` (Effective 29 August 2026) البند 8(b) تحظر «scrape, crawl, or use any robot or automated means to access the Service» و8(a) تحظر «copy, republish, redistribute, sell, or sub-license the content other than for your own internal use». هذا خطر مشترك مسجل تحت تدقيق `bawadir`، ولا يُستخدم منفردًا لتحديد حكم `dgda` لأن لها بروفايل جلب رسمي مباشر؛ robots بوادر (HTTP 200، 283 بايت) يسمح بالمسارات المخزنة.

## Verdict

**noncompliant** — يوجد تعارض صريح مع شروط الاستخدام الرسمية: البند «إجراءات محظورة» (أ) في `https://www.dgda.gov.sa/ar/terms-and-conditions` (و`/en/terms-and-conditions`) يمنع الدخول إلى الموقع أو استخدامه عن طريق أي برنامج آلي أو نظام خبير أو وكيل إلكتروني أو «روبوت»، بينما البروفايل والسكربتات المشتركة تجلب `www.dgda.gov.sa` آليًا بشكل مجدول ومتكرر. لا يوجد مسار robots-disallowed، ولا توجد حاليًا إعادة استضافة للمحتوى، لكن منع الوصول الآلي الصريح وحده كافٍ لتصنيف المكوّن الرسمي **noncompliant**. مكوّن بوادر المشترك مخالف أيضًا لشروط بوادر لكنه GLOBAL/SHARED ومغطى بتدقيق `bawadir`.

## Required changes / Mitigations

**تغييرات مطلوبة:**

- إيقاف الجلب الآلي الافتراضي لـ `www.dgda.gov.sa` فورًا: استبعاد `dgda` من `inspect_websites.py`/`monitor.py` الدوري أو جعل البروفايل `blocked`/يدويًا مؤقتًا، وعدم تشغيل `verify_site_profile.py --live` أو `probe_authorities.py` أو أي طلب آلي ضده حتى الحصول على إذن كتابي صريح من الهيئة.
- مخاطبة الهيئة رسميًا لطلب إذن كتابي مسبق للوصول الآلي (API/news-articles والمركز الإعلامي) ولأي نشر/توزيع/عرض علني، وتوثيق الإذن أو الرفض في البروفايل.
- عند الإذن لاحقًا: استبدال `common.UA` المزيف بوكيل وصفي مثل `t3meem-archive/1.0 (+contact/URL)`، وإضافة فحص robots.txt وفق RFC 9309 واحترام Crawl-delay برمجيًا، وتعطيل السقوط الصامت إلى `curl -k` أو تسجيله صراحةً.
- عدم كشط/نسخ/إعادة نشر/توزيع/عرض علني/تخزين محتوى dgda دون موافقة خطية مسبقة؛ الاكتفاء بروابط المصدر الرسمية وإسناد «هيئة تطوير بوابة الدرعية (DGDA)» وبيانات وصفية/مقتطف قصير عند الإذن، ومنع التأطير أو التعديل أو الاستخدام التجاري/الربحي.
- عدم اعتبار `/ar/open-data` ترخيصًا لأخبار/صفحات الموقع؛ البيانات المفتوحة منصة منفصلة عبر البوابة الوطنية للبيانات المفتوحة.
- إصلاح مسار بوادر المشترك ضمن تدقيق `bawadir`: إيقاف `bawadir_probe.py` الآلي أو الحصول على إذن من `hello@bawadir.io` (§8(b))، وحصر/إزالة اللقطات والمخرجات المشتقة من المستودع العام (§8(a)) بما يشمل عناصر dgda الستة في `_data/bawadir_window.json` و`docs/COVERAGE.md`.

**تخفيفات مؤقتة:**

- إزالة `dgda` من الفحص الآلي والاعتماد على فحص يدوي مؤرخ في `_data/sweep_log.json` دون تنزيل أو أرشفة محتوى.
- عدم حفظ HTML/PDF/صور من الموقع في المستودع، والإبقاء على رابط المصدر وإسناد الهيئة فقط لأي إشارة مسموح بها.
- مراجعة الشروط والسياسات دوريًا لرصد أي تحديث، والتنسيق مع الهيئة للحصول على واجهة/إذن رسمي موثق بشروط API مكتوبة إن دعت الحاجة.

## Evidence quotes

- **`https://www.dgda.gov.sa/robots.txt`** (HTTP 200 `text/plain`، 71 بايت، TLS verify=0):
  `User-agent: *` / `Allow: /` / `Sitemap: undefined/sitemap.xml` — بلا Disallow وبلا Crawl-delay؛ كل المسارات المستخدمة مسموحة وفق RFC 9309 longest-match.
- **`https://dgda.gov.sa/robots.txt`** (HTTP 525): `SSL handshake failed — Error code 525` — مضيف apex غير مستخدم.
- **`https://www.dgda.gov.sa/ar/terms-and-conditions`** (HTTP 200، 45,632 بايت، `lastModifiedAt=2024-09-26`):
  «إجراءات محظورة: أنت توافق بموجبه على عدم: (أ) الدخول إلى موقعنا الإلكتروني أو استخدامه عن طريق أي برنامج آلي أو نظام خبير أو وكيل إلكتروني أو "روبوت" ، ولا تمنح أي شخص أو كيان حق الدخول إلى الموقع بهذه الوسائل؛ ... (ح) كشط أو نسخ أو إعادة نشر أو ترخيص أو بيع البيانات أو المعلومات الموجودة على الموقع إذا قمت بذلك لأغراض تجارية»
- **`https://www.dgda.gov.sa/en/terms-and-conditions`** (HTTP 200، 43,252 بايت):
  «PROHIBITED ACTIONS You agree not to: (a) access or use the Website by means of any automated program, expert system, electronic agent or “bot,” nor give any person or entity access to the Website by such means; ... (h) scrape, copy, republish, license, or sell the data or information on the Website if you do so for commercial purposes»
- **`https://www.dgda.gov.sa/ar/terms-and-conditions` (حقوق الملكية/المحتوى/حدود المسؤولية):**
  «إعادة نشر المواد من هذا الموقع (بما في ذلك إعادة النشر على موقع إلكتروني آخر)، أو بيع أو تأجير أو ترخيص المواد من الموقع؛ عرض أي مادة من الموقع في الأماكن العامة دون الحصول على إذن صريح؛ إعادة إنتاج أو تكرار أو نسخ أو استخدام المواد على هذا الموقع لأغراض تجارية؛ ... إعادة توزيع المواد من هذا الموقع ...» و«لا يجوز إعادة نشر أي جزء من المحتوى، وعرضه علنًا، ونسخه، ونشره، وتحميله، ونقله، وترجمته، وتشفيره، وتوزيعه، وتخزينه، واعتماده بأي شكل من الأشكال ... دون الحصول على موافقة خطية صريحة ومسبقة من هيئة تطوير الدرعية» و«نقدًم موقعنا الإلكتروني هذا للاستخدام المحلي والخاص فقط. أنت توافق بموجبه على عدم استخدام الموقع لأي أغراض تجارية أو ربحية.»
- **`https://www.dgda.gov.sa/ar/open-data`** (HTTP 200، 33,555 بايت):
  «البيانات المفتوحة هي معلومات قابلة للقراءة آليًا يمكن لأي شخص استخدامها وإعادة استخدامها ونشرها بحرية - سواء كانوا أفرادًا أو شركات أو جهات عامة - مع الالتزام بمتطلبات التراخيص القانونية التي يتم توفيرها من خلالها عبر البوابة الوطنية للبيانات المفتوحة.»
- **`https://www.dgda.gov.sa/api/news-articles?locale=ar&limit=50`** (HTTP 200 `application/json`، 10,879 بايت، `total=159`، 50 مقالًا، الصفحة الثانية بـcursor 200 11,531 بايت):
  `{"articles":[{"__typename":"DgdaNewsArticle","path":"ro-renames-dgda-to-dda-2026","cardHeading":"أمر ملكي بتعديل مسمى «هيئة تطوير بوابة الدرعية» إلى «هيئة تطوير الدرعية»","date":"2026-11-29T21:00:00.000Z"}],"paginationInfo":{"endCursor":"...","hasNext":true},"total":159}`
- **`https://www.dgda.gov.sa/ar/media-room`** (HTTP 200، 40,210 بايت): «غرفة الوسائط | Diriyah Gate Development Authority».
- **`https://www.dgda.gov.sa/ar`** (HTTP 200، 46,050 بايت): «Diriyah Gate Development Authority | الصفحة الرئيسية» وتذييل «© 2026 هيئة تطوير الدرعية. ,كل الحقوق محفوظة.» مع روابط الشروط والخصوصية وملفات الارتباط والبيانات المفتوحة.
- **`https://www.dgda.gov.sa/sitemap.xml`** (HTTP 200 `text/xml`، 975 بايت): `<urlset ...><url><loc>https://www.dgda.gov.sa/ar` — ~60 صفحة ثابتة فقط بلا مقالات المركز الإعلامي؛ غير مستخدم.
- **`https://www.dgda.gov.sa/api/graphql`** (HTTP 405): `Method Not Allowed` — غير مستخدم.
- **`https://bawadir.io/en/terms`** (HTTP 200، Effective 29 August 2026): «8. Acceptable use — You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; ...»
- **`https://bawadir.io/robots.txt`** (HTTP 200، 283 بايت): `User-agent: * / Allow: /` مع Disallow لـ `/api/` وsignin/verify/settings/digest/confirm/unsubscribe و`/en/browse?` و`/*?*partial=` و`/*?*count=`، بلا Crawl-delay؛ مسارات `/en/regulators/dgda` و`/en/instruments/<slug>` مسموحة.

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id dgda
```

وللتحقق من البروفايل الحي (قبل إيقاف الجلب الآلي وفق التغييرات المطلوبة):

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id dgda --live
```
