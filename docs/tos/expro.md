# expro — هيئة كفاءة الإنفاق والمشروعات الحكومية (EXPRO)

- **id:** `expro`
- **authority:** هيئة كفاءة الإنفاق والمشروعات الحكومية (EXPRO)
- **listing:** https://expro.gov.sa/
- **audited:** 2026-12-26
- **verdict:** **conditional**

## Approach

راجعنا `_data/fetch_profiles/expro.json` و`docs/fetch/expro.md`، ومدخل `expro` في `_data/authorities.json` (الطريقة `manual`، `bawadir_id=expro`)، و`_data/tos_profiles/_template.json`، و`docs/tos/README.md`، والسكربتات المشتركة: `common.py` و`inspect_websites.py` و`verify_site_profile.py` و`monitor.py` و`coverage_audit.py`، إضافة إلى `_data/feeds.json` و`_data/inspection_state.json` و`_data/bawadir_window.json` و`_data/coverage.json`. جرى التحقق الحي عبر `curl` و`verify_site_profile.py --live` بلا `-k` (TLS متحقق: `tls_insecure=false`) ولم يُعدَّل أي سكربت أو بروفايل.

**جرد المصادر والـendpoints الحية (المضيف النشط الوحيد `expro.gov.sa`):**

- **`_data/fetch_profiles/expro.json` (استراتيجية `html-section`):** `fetch_urls` تضم 5 عناوين:
  - `https://expro.gov.sa/knowledge/sections/a-1` — HTTP 200 `text/html;charset=utf-8` 155,343 bytes (قسم الاتفاقيات الإطارية).
  - `https://expro.gov.sa/knowledge/sections/alsyasat-walnmadhj` — HTTP 200 106,836 bytes (الضوابط والسياسات والأدلة).
  - `https://expro.gov.sa/knowledge/sections/books/book-16/volume-1` — HTTP 200 94,048 bytes (مثال مجلد تعميم).
  - `https://expro.gov.sa/media-center/news` — HTTP 200 313,263 bytes (الأخبار).
  - `https://expro.gov.sa/__sitemap__/ar-SA.xml` — HTTP 200 `text/xml` 19,441 bytes؛ `sitemap_index.xml` (459 bytes) يحيل إلى `ar-SA.xml` و`en-US.xml` (48 رابطًا ثابتًا لكل منهما ولا يشمل صفحات الكتب/المجلدات).
  - `discovered.circular_urls` تضم صفحات مجلدات `book-17/24/31/49/51` و6 ملفات PDF على `/api/uploads/...` (مثال: `temym_alatfaqyt_alataryt_lltamyn_alshy_d4d2a0fb41.pdf` يعيد HTTP 206 `application/pdf`).
- **الإدراج الرسمي:** `https://expro.gov.sa/` — HTTP 200 312,701 bytes (يستخدمه `inspect_websites.py`/الحالة `inspection_state.json`).
- **`_data/feeds.json`:** لا يحتوي أي مدخل أو خلاصة لـ`expro`؛ لا RSS/Atom.
- **الشروط والسياسات:** `https://expro.gov.sa/terms-conditions` (HTTP 200 82,751 bytes)، `https://expro.gov.sa/privacy-policy` (HTTP 200 115,377 bytes)، `https://expro.gov.sa/request-data` (HTTP 200 85,144 bytes)، `https://expro.gov.sa/information-freedom` (HTTP 200 96,346 bytes)، `https://expro.gov.sa/open-api` (HTTP 200 75,168 bytes؛ وثائق JS)، و`https://expro.gov.sa/accessibility-policy` (HTTP 500 11,812 bytes).
- **السكربتات المشتركة:** `inspect_websites.py` يقرأ البروفايل ويجلب عناوينه ثم يتبع روابط ذات صلة (افتراضي `follow=2`، 12 خيطًا لكل الجهات) عبر `common.fetch_page` (UA متصفح Chrome/122، `BROWSER_HEADERS`، كاش 900s، `retries=1`، `timeout=20`، `insecure_fallback=True`). `verify_site_profile.py --live` يجلب أول 6 مصادر وينجح (`proven=true`). `monitor.py` يشغّل `inspect_websites.py` دوريًا. `coverage_audit.py` يقرأ `sweep_log`/`inspection_state` ولا يجلب الموقع.
- **المجمّعات:** لا وجود لـ`expro` في `_data/bawadir_window.json` أو `_data/arbiter_items.json` أو `_data/watch_state.json` أو `_data/feeds.json`؛ لا مكوّنات مجمّعات.
- **endpoints غير مستخدمة:** `knowledge-api-prd.expro.gov.sa` غير قابل للحل عبر DNS العام (`curl exit 6`) ولا يستخدمه البروفايل؛ لا `_next/data` ولا Strapi ولا SharePoint `_api` ولا search proxy. رابطة `lcgpa.gov.sa` في تذييل الموقع خارجية فقط ولا يجلبها أي سكربت.

## Robots.txt

`https://expro.gov.sa/robots.txt` → **HTTP 200** (text/plain، 65 bytes، بلا `Crawl-delay`):

```text
User-agent: *
Allow: /
Sitemap: https://my.site/sitemap_index.xml
```

- **Crawl-delay:** لا يوجد (`null`).
- **RFC 9309 longest-match:** القاعدة الوحيدة `Allow: /` تنطبق على `common.UA` (Chrome/122) وعلى أي UA وصفي. كل المسارات المستخدمة مسموحة: `/` و`/knowledge/sections/*` و`/knowledge/sections/books/*` و`/media-center/news` و`/__sitemap__/ar-SA.xml` و`/sitemap_index.xml` و`/api/uploads/*`. **لا يوجد أي مسار Disallowed مستخدم.** (سطر `Sitemap` يشير إلى `https://my.site/sitemap_index.xml` كقيمة نائبة، لكنه لا يقيّد الزحف.)
- `https://www.expro.gov.sa/robots.txt` يعيد نفس المحتوى (HTTP 200).
- `https://knowledge-api-prd.expro.gov.sa/robots.txt` → `Could not resolve host` (غير مستخدم).
- **TLS:** `tls_insecure=false`؛ لا حاجة إلى `-k`.

## Terms of Service

**صفحة الشروط والأحكام الرسمية** `https://expro.gov.sa/terms-conditions` (HTTP 200، 82,751 bytes) تنص حرفيًا:

> «بالإمكان استخراج نسخة مطبوعة واحدة، كما أنه بالإمكان تحميل مقتطفات، من أي صفحة (صفحات) من مواقعنا لاستخدامكم الشخصي كما أن بإمكانكم لفت انتباه الأفراد الآخرين داخل مؤسستكم إلى المحتوى المنشور على مواقعنا. يجب عدم تعديل النسخ الورقية أو أي نسخ رقمية من المواد التي سبق لكم طباعتها أو تحميلها في أي شكل من الأشكال، ويجب عدم استخدام أي من النصوص الرسوم التوضيحية بشكل منفصل عن أي نص مرافق. يجب دائما الاعتراف بحقوقنا (وحقوق أي من المشاركين الذين يتم تحديدهم) في تأليف المحتوى المنشور على موقعنا. يجب عدم استخدام أي جزء من المحتوى المنشور على مواقعنا لأغراض تجارية دون الحصول على ترخيص بذلك منا أو من الجهات المُرَخِّصة لنا. في حال قيامكم بطباعة، أو نسخ أو تحميل أي جزء من موقعنا بطريقة مخالفة لشروط الاستخدام هذه، فإن حقكم في استخدام موقعنا سيتوقف فورًا»

ولا يرد في الصفحة أي نص صريح يمنع الزحف الآلي أو البوتات أو الحصد أو الوصول البرمجي.

- **سياسة الخصوصية** `https://expro.gov.sa/privacy-policy` (HTTP 200، 115,377 bytes): تنظم حماية البيانات الشخصية والكوكيز وفق نظام حماية البيانات الشخصية، ولا تتضمن منعًا للزحف/الحصد/البوتات.
- **البيانات المفتوحة** `https://expro.gov.sa/request-data` (HTTP 200): «البيانات المفتوحة هي البيانات التي تُتاح للجميع دون قيود تُذكر، بحيث يمكن لأي فرد أو جهة استخدامها، إعادة نشرها، أو مشاركتها بحرية، مع مراعاة متطلبات الترخيص أو النسبة للمصدر»، وتحيل إلى المنصة الوطنية للبيانات المفتوحة؛ لا تمنح ترخيصًا تلقائيًا لكل ملفات PDF على الموقع.
- **سياسة حرية المعلومات** `https://expro.gov.sa/information-freedom` (HTTP 200): تنظم طلبات الاطلاع على المعلومات ولا تمنع الحصد الآلي.
- **واجهة البرمجة المفتوحة** `https://expro.gov.sa/open-api` (HTTP 200): صفحة تحمّل وثائق API ديناميكيًا («Loading API documentation...») ولا يستخدمها البروفايل.
- **صفحة سياسة سهولة الوصول** `https://expro.gov.sa/accessibility-policy`: HTTP 500 حيًا (غير مستخدمة).
- **الخلاصة:** لا يوجد منع صريح للحصد الآلي، لكن الشروط تقيّد النسخ والتحميل بالاستخدام الشخصي/مقتطفات وتمنع الاستخدام التجاري دون ترخيص وتشترط الاعتراف بالحقوق؛ لذلك يلزم الحذر الشديد في إعادة النشر.

## Findings

1. **جرد كامل:** البروفايل يستخدم `expro.gov.sa` فقط (5 عناوين + صفحات مجلدات + PDFs على `/api/uploads/`)، بلا RSS/Atom ولا JSON API ولا SharePoint `_api` ولا `_next/data` ولا Strapi ولا search proxy؛ `feeds.json` لا يحتوي `expro`.
2. **robots.txt متسامح:** HTTP 200، `User-agent: *` / `Allow: /`، بلا Crawl-delay. جميع المسارات المستخدمة مسموحة وفق RFC 9309 longest-match ولا يوجد مسار Disallowed.
3. **الشروط لا تمنع الزحف صراحةً لكنها تقيّد إعادة النشر:** الاستخدام الشخصي/نسخة ورقية واحدة/مقتطفات، عدم التعديل، عدم الاستخدام التجاري دون ترخيص، والاعتراف بالحقوق وإيقاف حق الاستخدام عند المخالفة. سياسة الخصوصية للبيانات الشخصية فقط؛ صفحة البيانات المفتوحة تشجع إعادة الاستخدام مع الترخيص/النسبة.
4. **سلوك السكربتات:** `common.UA` متصفح Chrome/122 مزيف و`BROWSER_HEADERS` تحاكي متصفحًا؛ لا احترام برمجي لـ`robots.txt` أو `Crawl-delay`؛ `insecure_fallback=True` يسقط إلى `curl -k` عند أخطاء TLS (لم يُستخدم لأن TLS سليم). لا CAPTCHA/login/paywall bypass ولا endpoints داخلية غير موثقة.
5. **الوتيرة مهذوبة نسبيًا:** طلبات GET محدودة للصفحات مع كاش 900s و`retries=1` و`timeout=20–25s`، ولا تنزيل جماعي حالي؛ لكن لا حد صريح للوتيرة عند تتبع الكتب/المجلدات و`--threads` العام 12.
6. **حقوق النشر/إعادة النشر:** الأرشيف الحالي لا يحتوي أي عنصر من `expro.gov.sa` (`coverage.json`: «لا إصدارات لهذه الجهة داخل النافذة»)؛ لا إعادة استضافة حالية لملفات PDF أو لقطات HTML. أي إعادة نشر مستقبلية كاملة قد تتعارض مع شروط الاستخدام الشخصي ومنع التجارة دون ترخيص.
7. **المجمّعات:** لا ظهور لـ`expro` في snapshots المجمّعات بلا عناصر داخل النافذة؛ لا مخالفة GLOBAL/SHARED.
8. **التحقق الحي:** `verify_site_profile.py --id expro --live` نجح (`proven=true`)؛ TLS متحقق؛ PDF تجريبي HTTP 206.

## Verdict

**conditional** (لـ `expro`) — لا يوجد تعارض مع robots.txt ولا أي مسار Disallowed مستخدم، ولا منع صريح مثبت للحصد الآلي في الشروط الحية، والأرشيف الحالي لا يعيد استضافة أي ملف من `expro.gov.sa`، والوتيرة محدودة. لكن المخاطر قابلة للإدارة وليست معدومة: (أ) الشروط تقصر النسخ/التحميل على الاستخدام الشخصي ومقتطفات وتمنع الاستخدام التجاري دون ترخيص، فأي إعادة نشر PDFs/HTML كاملة علنًا قد تخالفها؛ (ب) `common.UA` متصفح مزيف بلا داعٍ؛ (ج) لا فحص robots/Crawl-delay برمجيًا ووجود `insecure_fallback` عام إلى `-k`؛ (د) لا حد صريح للوتيرة عند التوسع في صفحات الكتب/المجلدات. لا يوجد فعل مخالف صريح قائم يستوجب `noncompliant`.

## Required changes / Mitigations

**تغييرات مطلوبة:**

- استبدال `common.UA` (Chrome/122 المزيف) وترويسات محاكاة المتصفح بوكيل وصفي مثل `t3meem-archive/1.0 (+contact/URL)`؛ الموقع لا يتطلب انتحال متصفح.
- إضافة فحص `robots.txt` وفق RFC 9309 (مطابقة UA + longest-match) واحترام `Crawl-delay` برمجيًا في `common.fetch_page` و`inspect_websites.py` و`verify_site_profile.py`.
- تقييد/تعطيل `insecure_fallback` (`curl -k`) لمضيف `expro.gov.sa` لأن TLS يتحقق بنجاح ومنع السقوط الصامت.
- عدم إعادة استضافة ملفات PDF كاملة أو لقطات HTML من `expro.gov.sa` علنًا دون إذن كتابي؛ الاكتفاء بالبيانات الوصفية والروابط الرسمية مع إسناد صريح للهيئة ومراعاة شرط الاستخدام الشخصي ومنع الاستخدام التجاري.
- إضافة حد وتيرة/تأخير بين الطلبات عند تتبع صفحات الكتب/المجلدات وتنزيل المرفقات، وتجنب أي استدعاء لـ`knowledge-api-prd.expro.gov.sa` غير القابل للحل.

**تخفيفات حالية:**

- الإبقاء على الطلبات المحدودة الحالية (5 `fetch_urls`) مع كاش 900s و`retries=1` و`timeout=20–25s` وعدم تشغيل تنزيل جماعي للمرفقات.
- الإسناد الواضح «هيئة كفاءة الإنفاق والمشروعات الحكومية (EXPRO) — expro.gov.sa» وحفظ رابط المصدر الرسمي لأي عنصر مستقبلي، وعدم الإيحاء برعاية أو استخدام تجاري.
- مراجعة دورية لـ`terms-conditions` وسياسة الخصوصية والبيانات المفتوحة وتحديث البروفايل عند أي تغيير أو صدور سياسة وصول آلي.
- عدم استخدام endpoints داخلية أو أي مسار يتطلب تجاوز WAF/CAPTCHA/login.

## Evidence quotes

```text
# https://expro.gov.sa/robots.txt — HTTP 200 text/plain 65 bytes, no Crawl-delay
User-agent: *
Allow: /
Sitemap: https://my.site/sitemap_index.xml
# https://www.expro.gov.sa/robots.txt -> same content (HTTP 200)
```

```text
# https://expro.gov.sa/terms-conditions — HTTP 200 text/html 82,751 bytes
بالإمكان استخراج نسخة مطبوعة واحدة، كما أنه بالإمكان تحميل مقتطفات، من أي صفحة (صفحات) من مواقعنا لاستخدامكم الشخصي
يجب عدم تعديل النسخ الورقية أو أي نسخ رقمية من المواد التي سبق لكم طباعتها أو تحميلها في أي شكل من الأشكال
يجب دائما الاعتراف بحقوقنا (وحقوق أي من المشاركين الذين يتم تحديدهم) في تأليف المحتوى المنشور على موقعنا
يجب عدم استخدام أي جزء من المحتوى المنشور على مواقعنا لأغراض تجارية دون الحصول على ترخيص بذلك منا أو من الجهات المُرَخِّصة لنا
في حال قيامكم بطباعة، أو نسخ أو تحميل أي جزء من موقعنا بطريقة مخالفة لشروط الاستخدام هذه، فإن حقكم في استخدام موقعنا سيتوقف فورًا
# لا يرد نص صريح يمنع الزحف/البوتات/الحصد الآلي
```

```text
# https://expro.gov.sa/privacy-policy — HTTP 200 115,377 bytes
تحرص الهيئة على حماية خصوصية وسرية البيانات الشخصية لجميع مستخدمي الموقع الإلكتروني الخاص بها
# (سياسة بيانات شخصية/كوكيز؛ لا منع للزحف الآلي)

# https://expro.gov.sa/request-data — HTTP 200 85,144 bytes
البيانات المفتوحة هي البيانات التي تُتاح للجميع دون قيود تُذكر، بحيث يمكن لأي فرد أو جهة استخدامها، إعادة نشرها، أو مشاركتها بحرية، مع مراعاة متطلبات الترخيص أو النسبة للمصدر
```

```text
# https://expro.gov.sa/__sitemap__/ar-SA.xml — HTTP 200 text/xml 19,441 bytes (48 static URLs)
# https://expro.gov.sa/api/uploads/temym_alatfaqyt_alataryt_lltamyn_alshy_d4d2a0fb41.pdf
# Range bytes=0-1023 -> HTTP 206 application/pdf 1,024 bytes (TLS verified, tls_insecure=false)
# verify_site_profile.py --id expro --live -> proven=true
```

```text
# common.py (shared HTTP layer)
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36'
BROWSER_HEADERS = ['Accept-Language: ar,en;q=0.9', 'Upgrade-Insecure-Requests: 1']
fetch_page(... insecure_fallback=True, retries=1)  # no robots/Crawl-delay enforcement
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id expro
# (optional live fetch profile proof) python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id expro --live
```
