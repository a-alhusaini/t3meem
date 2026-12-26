# تدقيق الشروط و robots لجهة الهيئة العامة للتجارة الخارجية (GAFT) — `gaft`

- **الحكم (verdict):** `conditional`
- **تاريخ التدقيق:** 2026-12-26
- **الجهة:** الهيئة العامة للتجارة الخارجية (GAFT) — `https://gaft.gov.sa/`
- **الموقع الرسمي:** `gaft.gov.sa` (المضيف الوحيد للموقع الرسمي المستخدم)

## Approach

فُحصت جهة `gaft` عبر المصادر الرسمية الحية والسكربتات الفعلية:

- `_data/fetch_profiles/gaft.json` و`docs/fetch/gaft.md` (استراتيجية `html-section`).
- مدخل `gaft` في `_data/authorities.json` (`method=manual`, `bawadir_id=gaft`, listing `https://gaft.gov.sa/`).
- `_data/feeds.json`: 6 خلاصات ولا يوجد أي مدخل لـ `gaft`؛ و`/rss.xml` و`/atom.xml` و`/ar/rss.xml` و`/en/rss.xml` تعيد HTTP 404 فارغة، و`/feed` يعيد 404 HTML.
- السكربتات: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، وكذلك `bawadir_probe.py` لأن `gaft` تظهر فعليًا في لقطة بوادر (`_data/bawadir_window.json` يحوي 16 عنصرًا بـ `regulator=gaft`) وفي سجل التغطية/الفحص اليدوي.
- الجرد الحي: `fetch_urls` = 3 صفحات HTML فقط:
  1. قسم الإعلانات والتعاميم لتحقيقات المعالجات التجارية — HTTP 200 `text/html; charset=utf-8` ‏297,547 bytes (23 رابط PDF).
  2. صفحة الأنظمة و اللوائح — HTTP 200 ‏119,213 bytes (6 ملفات PDF).
  3. النسخة الإنجليزية Notices and Circulars for Trade Remedies Investigations — HTTP 200 ‏227,208 bytes (23 رابط PDF).
- الرئيسية `https://gaft.gov.sa/` — HTTP 200 ‏175,877 bytes. و`discovered.circular_urls` في البروفايل تضم 8 روابط PDF تحت `/media/.../*.pdf`؛ فُحصت الثمانية حيًا وكلها HTTP 200 `application/pdf` (479,871–11,675,509 bytes). لا تنزيل PDF تلقائي في `inspect_websites.py` (`EXCLUDE_EXT`).
- لا توجد RSS/Atom ولا JSON API ولا SharePoint `_api` ولا `_next/data` ولا Strapi ولا search proxy مستخدمة. يوجد في HTML نموذج تقييم يشير إلى `/api/Survey/SubmitPageRating` لكن لا سكربت يستدعيه. `https://gaft.gov.sa/sitemap.xml` يعيد HTTP 200 (710 bytes) ويشير إلى `/ar/sitemap.xml` (547 رابطًا) و`/en/sitemap.xml` (522 رابطًا) لكن لا سكربت يجلبه.
- المرشحات المسبقة لروابط «تحميل» (اتفاقية الدعم والإجراءات التعويضية، اتفاقية الوقاية، اتفاقية مكافحة الإغراق) هي PDFs لاتفاقيات تجارية (HTTP 200 `application/pdf`) وليست شروط استخدام؛ الشروط الفعلية في تذييل الرئيسية. صفحة «سياسة الاستخدام الآمن» غير موجودة (HTTP 404).

## Robots.txt

`https://gaft.gov.sa/robots.txt` يعيد HTTP 200 `text/plain` (70 bytes، `ssl_verify_result=0`) بمحتوى حرفي:

```text
User-agent: *
Disallow:

Sitemap: https://gaft.gov.sa/sitemap.xml
```

- `Disallow:` فارغ (طول 0) فلا توجد أي قاعدة منع. وفق RFC 9309 longest-match جميع المسارات المستخدمة على `gaft.gov.sa` مسموحة لكلٍّ من `common.UA` المزيف (Chrome/122) وأي وكيل آخر (المجموعة `User-agent: *`): الصفحات الثلاث، الرئيسية، وملفات `/media/...pdf`.
- لا يوجد `Crawl-delay` (`crawl_delay_seconds: null`).
- `www.gaft.gov.sa` لا يحل DNS (`curl rc=6`) ولا يستخدمه أي سكربت.
- إعلان `Sitemap` توجيه أرشيفي ولا يقيّد الوصول.
- **الخلاصة:** `robots = allowed` ولا يوجد أي مسار مستخدم محظور. لكن لا يوجد في `common.py`/`inspect_websites.py`/`monitor.py` أي فحص برمجي لـ robots.txt أو `Crawl-delay`؛ السماح الحالي ناتج عن إعداد robots المتسامح.

## Terms of Service

صفحات السياسات الرسمية من تذييل الرئيسية (عربي وإنجليزي) كلها HTTP 200:

- **شروط الاستخدام** (`https://gaft.gov.sa/pages/شروط-الاستخدام/` و`/en/pages/terms-and-conditions/`، آخر تعديل 10 يوليو 2025):
  - «القيود على الاستخدام عند استخدامك للموقع تقر بالامتناع عما يلي: … استخدام أي وسيلة، أو برنامج، أو إجراء لاعتراض، أو محاولة اعتراض التشغيل الصحيح للمنصة. القيام بأي إجراء يفرض حملاً كبيراً على البنية التحتية للمنصة.»
  - الإنجليزية: «Using any means, software, or procedure to interfere with or attempt to interfere with the proper operation of the platform.»
  - لا تمنع الحصد/الزحف/الروبوتات/تعدين البيانات صراحةً.
- **سياسة الخصوصية** (`/pages/سياسة-الخصوصية/` و`/en/pages/privacy-policy/`، آخر تعديل 7 أكتوبر 2026): للبيانات الشخصية والكوكيز ولا تمنع الوصول الآلي.
- **سياسة الوصول للمعلومات** (`/pages/سياسة-الوصول-للمعلومات/` و`/en/pages/access-to-information-policy/`، 5 أبريل 2026): تنظم طلبات الأفراد للوصول إلى المعلومات العامة ولا تمنح ترخيص إعادة نشر أو API.
- **البيانات المفتوحة** (`/pages/المشاركة-الإلكترونية/البيانات-المفتوحة/` و`/en/pages/e-participation/open-data/`، HTTP 200): «ترقبونا .. قريبًا» / «Coming Soon» — لا يوجد ترخيص بيانات مفتوحة ولا شروط API منفصلة.
- **سياسة حقوق الملكية الفكرية** (`/pages/سياسة-حقوق-الملكية-الفكرية/` و`/en/pages/intellectual-property-policy/`، آخر تعديل 13 أكتوبر 2026) تنص صراحةً:
  - «تعد جميع المحتويات المتاحة على موقع الهيئة العامة للتجارة الخارجية، بما في ذلك النصوص، الصور، الرسومات، التصاميم، والشعارات، ملكًا للهيئة ومحميّة بموجب قوانين حقوق الملكية الفكرية المحلية والدولية. **يُحظر إعادة إنتاج، توزيع، أو تعديل أي من هذه المحتويات دون إذن كتابي مسبق من الهيئة.** أي استخدام غير مصرح به قد يؤدي إلى اتخاذ إجراءات قانونية ضد المخالفين.»
  - الإنجليزية: «The reproduction, distribution, or modification of any of these contents without prior written consent from the Authority is prohibited.»
  - تذييل الرئيسية: «جميع الحقوق محفوظة - الهيئة العامة للتجارة الخارجية © 2026».

## Findings

1. **Robots مسموح بالكامل:** `Disallow:` فارغ وبلا `Crawl-delay`؛ كل المسارات المستخدمة (3 صفحات أقسام + الرئيسية + 8 روابط PDF مكتشفة) مسموحة وفق RFC 9309 ولا يوجد أي عنصر `disallowed`.
2. **TLS سليم:** كل الطلبات الحية أعادت `ssl_verify_result=0`؛ لا حاجة إلى `curl -k` ولا يُستخدم فعليًا. `common.fetch_page` يحتفظ بـ `insecure_fallback=True` كخطر سلوكي عام لكنه غير مفعّل هنا.
3. **لا تجاوز حماية:** لا WAF/CAPTCHA/تسجيل دخول/paywall bypass ولا نقاط API داخلية مستخدمة.
4. **User-Agent غير صادق:** البروفايل `headers=[]` فيُستخدم `common.UA` = `Mozilla/5.0 (Windows NT 10.0; Win64; x64) … Chrome/122.0 Safari/537.36` مع `BROWSER_HEADERS`؛ وكيل متصفح مزيف غير وصفي ولا يذكر t3meem أو جهة اتصال.
5. **وتيرة مهذبة:** `inspect_websites.py`/`monitor.py` يجلبان حتى 3 مصادر بروفايل + حتى 2 صفحة داخلية مكتشفة لكل جهة لكل دورة، كاش 900s، retries=1، timeout 20-35، بلا تنزيل PDF تلقائي؛ `monitor.py` يستدعي `iw.run(threads=12, follow=2)` على ~96 جهة لكن الطلبات لكل جهة متسلسلة. `verify_site_profile.py --live` يجلب 3 صفحات فقط. لا حد معدل صريح لكل مضيف عدا الكاش.
6. **حقوق النشر:** سياسة الملكية الفكرية تحظر صراحةً إعادة الإنتاج/التوزيع/التعديل دون إذن كتابي مسبق. الأرشيف الحالي لا يحوي أي عنصر `gaft` في `_data/circulars.json` أو `_data/manual_items.json` أو `_data/arbiter_items.json` ولا مجلد `assets/`؛ أي لا توجد إعادة استضافة حالية لملفات PDF أو HTML/Nصوص من الموقع. يجب الإبقاء على ذلك والاكتفاء بالرابط الرسمي والبيانات الوصفية والإسناد أو طلب إذن كتابي قبل أي أرشفة كاملة.
7. **السجل اليدوي والتغطية:** `sweep_log.authorities.gaft` و`_data/coverage.json` (`auth:gaft`) ملاحظتهما «فُحص عبر لقطة بوادر (النافذة): 16 إصدارًا — other×15، regulation×1؛ لا تعاميم/Circular» وهذا يعتمد على لقطة بوادر بدل الفحص المباشر.
8. **GLOBAL/SHARED — مجمّع بوادر:** `gaft` مدرجة في `bawadir.io` (الصفحة الحية `/en/regulators/gaft` تعرض «42 instruments tracked» و«16 results» في النافذة، و`_data/bawadir_window.json` يحوي 16 عنصرًا لـ `gaft`). شروط بوادر `https://bawadir.io/en/terms` (و`/ar/terms`) البند 8(b) تمنع صراحةً «scrape, crawl, or use any robot or automated means to access the Service» والبند 8(a) يمنع النسخ/إعادة النشر/التوزيع خارج الاستخدام الداخلي. `bawadir_probe.py` يجلب آليًا 78 صفحة جهة منها `gaft` عبر `ThreadPoolExecutor(8)` و`common.fetch`؛ وهذا مخالفة مشتركة مسجلة هنا ولا تحدد حكم `gaft` لأن لها بروفايلًا رسميًا مباشرًا (تدقيق `id=bawadir` منفصل). لا وجود لـ `gaft` في arbiter/rufof.

## Verdict

**`conditional`** — لا يوجد مسار محظور في robots.txt ولا حظر صريح للحصد الآلي في شروط الاستخدام، والسلوك الحالي خفيف ولا يعيد نشر محتوى `gaft`. لكن المخاطر قائمة وقابلة للإدارة: (1) سياسة حقوق الملكية الفكرية تمنع صراحةً إعادة الإنتاج/التوزيع/التعديل دون إذن كتابي مسبق، وأي أرشفة مستقبلية لملفات PDF/HTML كاملة علنًا ستلامس هذا الحظر؛ (2) استخدام User-Agent متصفح مزيف غير وصفي؛ (3) غياب فحص robots/Crawl-delay برمجيًا؛ (4) خطر `curl -k` الكامن في `common.py` (غير مفعّل لأن TLS سليم)؛ (5) مخالفة بوادر 8(b) في السكربت المشترك (GLOBAL/SHARED لا يغيّر حكم `gaft`). لا يوجد أساس كافٍ لـ `noncompliant` لأن `gaft` لا تُعيد نشر محتوى الموقع حاليًا ولا يوجد مسار محظور أو حظر صريح للزحف.

## Required changes / Mitigations

**تغييرات مطلوبة:**

- GLOBAL/SHARED (لا يغير حكم `gaft`): إيقاف `bawadir_probe.py` أو الحصول على إذن كتابي من `hello@bawadir.io` قبل أي وصول آلي إلى `bawadir.io` (البند 8(b))، وعدم نسخ/إعادة توزيع بيانات بوادر خارج الاستخدام الداخلي (البند 8(a))؛ يُعالج ضمن `id=bawadir`.
- استبدال `common.UA` (Chrome/122 المزيف) بوكيل وصفي صادق مثل `t3meem-archive/1.0 (+رابط/بريد تواصل)` وإلغاء الترويسات التي تحاكي المتصفح.
- إضافة احترام برمجي لـ robots.txt يطبق RFC 9309 longest-match لكل مضيف ويحترم أي `Crawl-delay` قبل الطلبات وتتبع الروابط المكتشفة.
- عدم إعادة إنتاج أو توزيع أو تعديل محتوى `gaft.gov.sa` علنًا (نصوص/صور/PDF/لقطات HTML كاملة) دون إذن كتابي مسبق من الهيئة؛ الاكتفاء بالرابط الرسمي والبيانات الوصفية والإسناد أو الحصول على إذن/مراجعة قانونية قبل أي أرشفة كاملة.
- تقييد `insecure_fallback` في `common.fetch_page` بحيث لا يسقط تلقائيًا إلى `curl -k` لكل خطأ TLS، مع توثيق أن `gaft.gov.sa` يتحقق دون `-k`.

**تخفيفات مستمرة:**

- الإبقاء على الوتيرة المنخفضة (حتى 3 مصادر HTML + 2 صفحة مكتشفة لكل دورة، كاش 900s، retries=1، بلا تنزيل PDF تلقائي) وعدم تشغيل طلبات متزامنة متعددة على `gaft`.
- إبقاء روابط PDF الرسمية والإسناد الصريح للهيئة العامة للتجارة الخارجية في أي بطاقة مستقبلية وعدم الإيحاء برعاية رسمية.
- تحديث ملاحظات `coverage`/`sweep` لتستند إلى الفحص المباشر بدل «فحص عبر لقطة بوادر»، والإبقاء على مقارنة بوادر داخليًا فقط.
- مراجعة دورية لـ robots والشروط/الخصوصية/الملكية الفكرية وتسجيل التغييرات في `_data/sweep_log.json`، وعدم إضافة نقاط API داخلية مثل `/api/Survey/SubmitPageRating` دون شروط API/إذن.

## Evidence quotes

- **Robots:** `https://gaft.gov.sa/robots.txt` → HTTP 200 `text/plain` 70 bytes:

  ```text
  User-agent: *
  Disallow:

  Sitemap: https://gaft.gov.sa/sitemap.xml
  ```

- **شروط الاستخدام (عربي):** «استخدام أي وسيلة، أو برنامج، أو إجراء لاعتراض، أو محاولة اعتراض التشغيل الصحيح للمنصة. القيام بأي إجراء يفرض حملاً كبيراً على البنية التحتية للمنصة.»
- **شروط الاستخدام (إنجليزي):** «Using any means, software, or procedure to interfere with or attempt to interfere with the proper operation of the platform.»
- **سياسة حقوق الملكية الفكرية (عربي):** «يُحظر إعادة إنتاج، توزيع، أو تعديل أي من هذه المحتويات دون إذن كتابي مسبق من الهيئة.»
- **Intellectual Property Policy (EN):** «The reproduction, distribution, or modification of any of these contents without prior written consent from the Authority is prohibited.»
- **البيانات المفتوحة:** «ترقبونا .. قريبًا» / «Open Data Coming Soon» (HTTP 200) — لا ترخيص بيانات مفتوحة/API.
- **الصفحات الحية:** 297,547 bytes (قسم الإعلانات والتعاميم) + 119,213 bytes (الأنظمة واللوائح) + 227,208 bytes (الإنجليزية)، وكلها `ssl_verify_result=0`؛ 8/8 روابط PDF مكتشفة HTTP 200 `application/pdf`.
- **إثبات البروفايل:** `[OK ] gaft (الهيئة العامة للتجارة الخارجية (GAFT)) | http=200 bytes=297643 candidates=1 kw=15` و`PROFILES: total=1 passed=1 failed=0 live=True`.
- **بوادر (GLOBAL/SHARED):** البند 8(b): «scrape, crawl, or use any robot or automated means to access the Service»؛ الصفحة الحية `/en/regulators/gaft` تعرض «42 instruments tracked» و«16 results»؛ robots بوادر لا يحظر المسار لكن الشروط تمنعه تعاقديًا.

## Proof command

```sh
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id gaft
```

النتيجة المتوقعة: `OK   gaft` وخروج بالرمز 0. (تحقق إضافي حي للبروفايل: `python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id gaft --live`.)
