# تدقيق الامتثال (ToS/robots) — هيئة المساحة الجيولوجية السعودية (`sgs`)

- **المعرّف:** `sgs`
- **الجهة:** هيئة المساحة الجيولوجية السعودية (SGS)
- **تاريخ التدقيق:** 2026-12-26
- **الحكم:** `noncompliant` (مخالفة robots.txt في مسارات الترقيم الموصوفة كطريقة الجلب + مخاطر شروط/UA عالية؛ مع تسجيل مخالفة بوادر كـGLOBAL/SHARED)

## Approach

فُحصت جميع المصادر الرسمية والمكوّنات التي تلمس الموقع:

- `_data/fetch_profiles/sgs.json` و`docs/fetch/sgs.md` و`_data/authorities.json` (`method=manual`، `listing=https://sgs.gov.sa/`، `bawadir_id=sgs`).
- `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `ci.sh`، `coverage_audit.py`، و`probe_authorities.py` (يفحص صفحة الإدراج ويخزّن النتيجة في `authority_probe.json`).
- `_data/feeds.json` (لا مدخل sgs)، `_data/sweep_log.json` (فحص 2026-12-22 عبر لقطة بوادر، `found=[]`)، `_data/inspection_state.json` (`status=failed`, `error=blocked_waf`)، `_data/bawadir_window.json` (7 عناصر `regulator=sgs`).
- فحوص HTTP حية بـcurl في 2026-12-26 على المضيف الوحيد المستخدم مباشرة `sgs.gov.sa`، مع طلبات متباعدة وTLS متحقق (`ssl_verify_result=0`) دون `-k`.

المسارات المستخدمة/الموثقة: `https://sgs.gov.sa/`، `/الاخبار/`، `/الإعلانات/`، تفاصيل `/الاخبار/<slug>/`، `sitemap.xml`، `/en/news/`، وترقيم الخادم `?page=1..13` للأخبار و`?page=1..5` للإعلانات. لا يوجد RSS/Atom ولا JSON API ولا SharePoint `_api` ولا `_next/data` ولا Strapi ولا search proxy ولا PDF مستخدم؛ الموقع Umbraco HTML/Razor فقط.

## Robots.txt

`https://sgs.gov.sa/robots.txt` أعاد **HTTP 200** (`text/plain`، 430 بايت، بلا `Crawl-delay`):

```
User-agent: *
Allow: /
Disallow: /umbraco/
Disallow: /umbraco_client/
Disallow: /App_Data/
Disallow: /App_Plugins/
Disallow: /install/
Disallow: /*?*page=
Disallow: /*?*sort=
Disallow: /*?*filter=
Sitemap: https://sgs.gov.sa/sitemap.xml
```

وفق RFC 9309 longest-match ولـ`common.UA` وترويسة البروفايل `Mozilla/5.0` (كلاهما ضمن `*`):

| المسار | القاعدة الأطول | النتيجة |
|---|---|---|
| `/`، `/الاخبار/`، `/الإعلانات/` | `Allow: /` (طول 1) | مسموح |
| `/الاخبار/<slug>/`، `/en/news/` | `Allow: /` | مسموح |
| `/sitemap.xml` | `Allow: /` | مسموح |
| `/الاخبار/?page=1` … `?page=13` | `Disallow: /*?*page=` (طول 9 مع wildcard) | **محظور** |
| `/الإعلانات/?page=1` … `?page=5` | `Disallow: /*?*page=` | **محظور** |
| `/umbraco/` | `Disallow: /umbraco/` | محظور (غير مستخدم) |

البروفايل (summary/limits/notes) و`docs/fetch/sgs.md` يوثّقان الترقيم `?page=` كجزء أساسي من طريقة الجلب؛ لذا فالمكوّن `robots=partial` وتوجد مسارات محظورة موصوفة كطريقة جلب.

## Terms of Service

لا توجد صفحة مستقلة بعنوان Terms of Use في التذييل؛ الروابط الرسمية هي:

- **سياسة المحتوى** (عربي): `https://sgs.gov.sa/سياسة-المحتوى/` — HTTP 200، 155,895 بايت، وتتضمن قسم **«سياسة الاستخدام الأمن»**.
- **اتفاقية مستوى الخدمات الإلكترونية** (عربي): `https://sgs.gov.sa/اتفاقية-مستوى-الخدمات-الإلكترونية/` — HTTP 200، 131,006 بايت إنجليزي `/en/eservice-policy/` (يرتبط بها التذييل الإنجليزي بعنوان «SGS Terms & Conditions»).
- **سياسة الخصوصية**: `https://sgs.gov.sa/سياسة-الخصوصية/` — HTTP 200، 163,630 بايت، ولا تحظر الزحف.
- `/en/terms/` غير موجودة/محجوبة: أعادت لاحقًا HTTP 200 بحجم 1,021 بايت بعنوان «Validation request» (تحدي Barracuda/CAPTCHA، error code 426).

نصوص حرفية من سياسة المحتوى:

> «يجب ألا يتعرض الموقع الالكتروني لهيئة المساحة الجيولوجية السعودية لأي خرق أو اتلاف أو زيادة الحمل على الموقع...»

> «يوافق المستخدمين على عدم نشر أي أدوات يتم انشاؤها من خلال موقع هيئة المساحة الجيولوجية السعودية الالكتروني أو من خلال استخراج، أو تنقيب، أو تجميع أو تحليل للبيانات حيث انه لم يصمم أو يقصد الكشف عنها.»

> «جميع المواد المنشورة في بوابة هيئة المساحة الجيولوجية السعودية تخضع لحقوق الملكية الفكرية وهي ملك لهيئة المساحة الجيولوجية السعودية...»

وتذييل الصفحة: «جميع الحقوق محفوظة لهيئة المساحة الجيولوجية السعودية © 2026».

اتفاقية مستوى الخدمات الإلكترونية تنص: «يعدُّ مجرد الحصول على أي خدمة من الخدمات المشمولة بهذه الاتفاقية، موافقة ضمنية على الالتزام بأحكامها.» لا يوجد منع صريح للزحف إلى الصفحات العامة، لكن بند منع زيادة الحمل/الخرق وبند استخراج/تنقيب/تجميع/تحليل البيانات غير المقصود الكشف عنها + حقوق الملكية الفكرية يجعلان الحصد الآلي وإعادة النشر محفوفين بالخطر ويحتاجان إذنًا.

## Findings

1. **مخالفة robots مؤكدة في الترقيم:** `?page=` مطابق لـ`Disallow: /*?*page=`، والبروفايل/الدليل يعتمدان `?page=1..13` و`?page=1..5`. فحوص حية: `/الاخبار/` → 200 184,838 بايت (روابط `?page=1..10` ظاهرة)؛ `/الاخبار/?page=2` → 200 194,475 بايت؛ `/الإعلانات/` → 200 191,946 بايت (9 بطاقات + `?page=1..5`)؛ صفحة الخبر التنظيمي 11/November/2026 → 200 163,922 بايت؛ `/sitemap.xml` → 200 6,662 بايت و48 رابطًا ثابتًا لا تسرد الأخبار/الإعلانات.
2. **WAF وسلوك غير مهذب:** Barracuda/BNIS يرد بعد طلبات متقاربة بصفحة `Validation request` (HTTP 200، 1,021 بايت، «error code : 426»، CAPTCHA). طلب `robots.txt` بترويسة `Mozilla/5.0` أعاد 404 HTML 721 بايت، بينما أعاد 200 بوكيل وصفي `t3meem-archive/1.0` وبـ`common.UA` `Chrome/122`؛ السلوك غير ثابت.
3. **User-Agent منتحل وغياب فرض robots:** البروفايل يستخدم `User-Agent: Mozilla/5.0`، و`common.py` يستخدم UA متصفح Chrome/122. لا يوجد فحص robots/Crawl-delay برمجيًا في `common.py` أو `inspect_websites.py` أو `verify_site_profile.py` أو `probe_authorities.py`. `common.fetch_page` يسقط صامتًا إلى `curl -k` عبر `insecure_fallback=True` (لم يُفعّل هنا لأن TLS سليم).
4. **سلوك السكربتات الحالي:** `inspect_websites.py` (عبر `monitor.py`/`ci.sh`) يجلب listing فقط لأن الاستراتيجية `blocked`، ويكتشف الحجب عبر `cm.is_blocked_page`؛ `verify_site_profile.py` و`probe_authorities.py` طلب واحد لكل منهما؛ الكاش 900s و`retries=1`؛ لا تجاوز CAPTCHA/تسجيل دخول/paywall ولا واجهات داخلية. الحجم الحالي مهذب لكن لا يستطيع تجاوز الحجب ولا يحترم robots برمجيًا.
5. **حقوق النشر:** الأرشيف الحالي (`_data/circulars.json` = 50، `_data/manual_items.json` = 29، ولا `assets/`) لا يحتوي أي عنصر أو PDF/HTML مُعاد استضافته لـsgs. الموجود فقط 7 عناصر في `_data/bawadir_window.json` بعنوان/رابط بوادر/رابط مصدر `sgs.gov.sa`، وسجل تغطية `auth:sgs`. يجب الإبقاء على الروابط والإسناد وعدم نشر المحتوى الكامل مستقبلًا دون إذن.
6. **GLOBAL/SHARED — بوادر:** `sgs` يظهر بـ7 عناصر في لقطة `bawadir_window.json`، ويشغّل `bawadir_probe.py` جلبًا آليًا لـ`https://bawadir.io/en/regulators/sgs?...`. شروط بوادر `https://bawadir.io/en/terms` (Effective 29 August 2026) البند 8 «Acceptable use» تمنع صراحةً: «(b) scrape, crawl, or use any robot or automated means to access the Service» و«(a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use». robots بوادر يسمح بالمسار وبلا Crawl-delay. هذه مخالفة مشتركة مسجلة ولا تُستخدم وحدها لتعيين حكم sgs (يوجد بروفايل وفحص رسمي مباشر لـsgs).
7. **مجمّعات أخرى:** لا يظهر sgs في `arbiter_items.json` ولا `watch_state.json` ولا `feeds.json`، فلا مكوّنات arbiter/rufof.

## Verdict

**`noncompliant`** — لأن البروفايل الرسمي و`docs/fetch/sgs.md` يوثّقان ويعتمدان جلب مسارات الترقيم `?page=1..13` و`?page=1..5` المحظورة صراحةً بـ`Disallow: /*?*page=` في robots.txt، مع وجود مخاطر شروط واستخدام UA منتحل وغياب فرض robots برمجيًا. كون الجلب محجوبًا حاليًا بـWAF (`blocked_waf`) لا يصحّح وصف/تعليمات المسارات المحظورة. أي مكوّن robots-disallowed لا يمكن أن يكون `compliant`، وهنا الحكم `noncompliant` مع تغييرات إلزامية.

## Required changes / Mitigations

**تغييرات مطلوبة:**

1. إزالة/منع جلب كل مسار يطابق `Disallow: /*?*page=` (`/الاخبار/?page=…` و`/الإعلانات/?page=…`)، وتصحيح `_data/fetch_profiles/sgs.json` و`docs/fetch/sgs.md` لعدم تقديم الترقيم كطريقة جلب مسموحة، ووسم روابط `?page=` كـrobots-disallowed؛ الاكتفاء بالصفحة الأولى المسموحة أو طلب إذن كتابي من الهيئة.
2. تطبيق RFC 9309 و`Crawl-delay` برمجيًا قبل الطلب في `common.fetch_page` و`inspect_websites.py` و`verify_site_profile.py` و`probe_authorities.py`، ورفض/تسجيل أي مسار Disallowed وعدم تجاوز WAF/CAPTCHA.
3. استبدال `Mozilla/5.0` وChrome/122 بـUser-Agent وصفي صادق يذكر `t3meem` والغرض وجهة اتصال/رابط المشروع، وقبول الحجب بدل تعليمات الترويسة المبسطة.
4. الالتزام بسياسة الاستخدام الآمن/المحتوى: عدم إثقال الموقع، عدم استخراج/تنقيب/تجميع/نشر بيانات أو أدوات لم يُقصد الكشف عنها، وعدم إعادة نشر PDF/HTML كامل دون إذن كتابي؛ الاكتفاء بالمقتطف القصير ورابط المصدر الرسمي والإسناد وعدم التعديل.
5. تقصير/تعطيل السقوط الصامت إلى `curl -k` (`insecure_fallback=True`)؛ TLS على `sgs.gov.sa` سليم ولا يحتاجه.
6. **GLOBAL/SHARED:** إيقاف `bawadir_probe.py` أو الحصول على إذن كتابي من `bawadir.io` وفق البند 8(b)، وحصر/إزالة اللقطة والمخرجات المشتقة من المستودع العام وفق 8(a)، وفرض robots/Crawl-delay وUA وصفي.

**تخفيفات قائمة:**

- الاستراتيجية الحالية `blocked` والجلب محجوب فعليًا بـWAF، فلا يوجد الآن زحف فعلي لمسارات `?page=`؛ يجب إبقاء ذلك ومنع أي تنفيذ مستقبلي.
- المسارات التي تلمسها السكربتات حاليًا هي `/` و`robots.txt` فقط، وكلاهما مسموح في robots بلا Crawl-delay.
- الحجم منخفض (طلب واحد للصفحة الرئيسية لكل دورة، كاش 900s، `retries=1`، بلا PDF/واجهات داخلية/CAPTCHA/تسجيل دخول، TLS متحقق).
- الأرشيف لا يعيد استضافة أي أصل من sgs؛ الإبقاء على الروابط/البيانات الوصفية والإسناد يزيل مخاطر النشر الحالية.
- تحديث `sweep_log` و`docs/fetch/sgs.md` بتحذير robots `?page=` وسلوك WAF والاعتماد على الفحص اليدوي حتى وجود إذن رسمي.

## Evidence quotes

- **robots.txt** (`https://sgs.gov.sa/robots.txt`، HTTP 200، 430 بايت):
  > `User-agent: *` / `Allow: /` / `Disallow: /*?*page=` / `Disallow: /*?*sort=` / `Disallow: /*?*filter=` / `Sitemap: https://sgs.gov.sa/sitemap.xml`
- **سياسة المحتوى** (`https://sgs.gov.sa/سياسة-المحتوى/`، HTTP 200، 155,895 بايت):
  > «يجب ألا يتعرض الموقع الالكتروني لهيئة المساحة الجيولوجية السعودية لأي خرق أو اتلاف أو زيادة الحمل على الموقع...»
  > «يوافق المستخدمين على عدم نشر أي أدوات يتم انشاؤها من خلال موقع هيئة المساحة الجيولوجية السعودية الالكتروني أو من خلال استخراج، أو تنقيب، أو تجميع أو تحليل للبيانات حيث انه لم يصمم أو يقصد الكشف عنها.»
  > «جميع المواد المنشورة في بوابة هيئة المساحة الجيولوجية السعودية تخضع لحقوق الملكية الفكرية وهي ملك لهيئة المساحة الجيولوجية السعودية»
- **اتفاقية مستوى الخدمات الإلكترونية** (`https://sgs.gov.sa/اتفاقية-مستوى-الخدمات-الإلكترونية/`، HTTP 200، 157,581 بايت):
  > «يعدُّ مجرد الحصول على أي خدمة من الخدمات المشمولة بهذه الاتفاقية، موافقة ضمنية على الالتزام بأحكامها.»
- **تحدي WAF** (`https://sgs.gov.sa/en/terms/`، HTTP 200، 1,021 بايت):
  > «Validation request ... Validation needed due to the detection of invalid input from this client IP address, error code : 426»
- **بوادر** (`https://bawadir.io/en/terms`، HTTP 200، 7,741 بايت):
  > «8. Acceptable use ... You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service»

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id sgs
```
