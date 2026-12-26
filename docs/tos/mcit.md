# mcit — وزارة الاتصالات وتقنية المعلومات (MCIT) (mcit.gov.sa)

- **id:** `mcit`
- **authority:** وزارة الاتصالات وتقنية المعلومات (MCIT)
- **listing:** https://www.mcit.gov.sa/ar
- **audited:** 2026-12-26
- **verdict:** **conditional**

## Approach

راجعنا `_data/fetch_profiles/mcit.json` و`docs/fetch/mcit.md`، ومدخل `mcit` في `_data/authorities.json`، و`_data/tos_profiles/_template.json`، و`docs/tos/README.md`، و`_data/feeds.json`، وحالة `_data/inspection_state.json` و`_data/authority_probe.json` و`_data/sweep_log.json` و`_data/coverage.json` و`_data/bawadir_window.json`. وفُحصت السكربتات المشتركة: `common.py` و`inspect_websites.py` و`verify_site_profile.py` و`monitor.py` و`coverage_audit.py` و`probe_authorities.py` و`bawadir_probe.py`. جرى التحقق الحي في 2026-12-26 عبر `curl` وPython دون `-k` (TLS متحقق: `ssl_verify_result=0`). لم يُعدَّل أي سكربت أو بروفايل.

**جرد المصادر والـendpoints الحية (المضيف المباشر الوحيد `mcit.gov.sa`؛ `www.mcit.gov.sa` يحوّل إليه ثم يعيد تحدي WAF):**

- **`_data/fetch_profiles/mcit.json` (استراتيجية `html-section`، ترويسات UA Chrome/122 و`Accept-Language`):**
  - `https://mcit.gov.sa/ar` — الإدراج في البروفايل؛ HTTP 200 HTML 95,274 بايت.
  - `https://www.mcit.gov.sa/ar` — قيمة `listing` في `_data/authorities.json`؛ HTTP 301 إلى non-www ثم صفحة تحدي F5/BigIP بصيغة HTML وHTTP 200 (~44.5KB) بلا عنوان/روابط (`window['bobcmn']`، `TSPD_101`).
  - `https://mcit.gov.sa/ar/acts-and-regulations` — HTTP 200 HTML 90,385 بايت (الأنظمة والسياسات وروابط PDF).
  - `https://mcit.gov.sa/ar/news` — HTTP 200 HTML 101,438 بايت؛ 76 صفحة عبر `?combine=&page=0..75`.
  - `https://mcit.gov.sa/ar/documents` — HTTP 200 HTML 94,618 بايت؛ 4 صفحات.
  - `https://mcit.gov.sa/sitemap.xml` — HTTP 200 `application/xml` 22,286 بايت، 68 رابطًا.
- **`discovered.circular_urls` (مراجع لا يجلبها أي سكربت):** ستة ملفات PDF تحت `https://mcit.gov.sa/sites/default/files/...` (منها اللائحة التنفيذية الإنجليزية؛ اختُبرت live: HTTP 206 عند طلب 1024 بايت، `application/pdf`، `%PDF-1.7`) وخمس سياسات/أنظمة عربية، إضافة إلى رابطي خبر `/ar/news/<slug>`.
- **`_data/feeds.json`:** لا يوجد أي مدخل أو خلاصة RSS/Atom لـ `mcit`؛ البروفايل ينفي الخلاصات وJSON:API (`?_format=json` يعيد 406) وAPI (404/قطع اتصال). لا SharePoint `_api` ولا `_next/data` ولا Strapi ولا search proxy.
- **السكربتات:** لا يوجد سكربت حاصد مخصص لـ `mcit`. `inspect_websites.py` يقرأ البروفايل ويجلب عناوين `fetch_urls` الأربعة عبر `common.fetch_page` (GET، UA مزيف Chrome/122، `BROWSER_HEADERS`، كاش 900s، `retries=1`، `timeout=20`، `insecure_fallback=True`) ثم يتبع حتى صفحتين داخليتين (`follow=2`) ويستبعد PDF؛ `verify_site_profile.py --live` يجلب `fetch_urls` فقط ونجح (`[OK] http=200 bytes=90381 candidates=0 kw=0`)؛ `monitor.py` يستدعي `inspect_websites` بـ`threads=12`؛ `probe_authorities.py` يجلب `https://www.mcit.gov.sa/ar` فقط؛ `coverage_audit.py` يقرأ الحالة/اللقطة محليًا.
- **المجمّع:** `bawadir_probe.py` يجلب `https://bawadir.io/en/regulators` ثم `/en/regulators/mcit` (mcit ضمن 78 جهة)، والصفحة الحية تعرض 177 نتيجة/`data-pages="4"`، بينما `_data/bawadir_window.json` يحوي 0 عناصر `mcit` داخل النافذة.

## Robots.txt

`https://mcit.gov.sa/robots.txt` -> **HTTP 200** `text/plain`، 1636 بايت (611 بايت مع وكيل وصفي؛ نفس القواعد)، TLS `ssl_verify_result=0`:

```text
User-agent: *
Allow: /core/*.css$ ... Allow: /profiles/*.svg
Disallow: /core/
Disallow: /profiles/
Disallow: /README.txt
Disallow: /web.config
Disallow: /admin/
Disallow: /comment/reply/
Disallow: /filter/tips
Disallow: /node/add/
Disallow: /search/
Disallow: /user/register/
Disallow: /user/password/
Disallow: /user/login/
Disallow: /user/logout/
Disallow: /index.php/admin/ ... /index.php/user/logout/
Sitemap: https://mcit.gov.sa/sitemap.xml
```

- **Crawl-delay:** لا يوجد (`null`).
- **تقييم RFC 9309 longest-match:** المجموعة الوحيدة `User-agent: *` تنطبق على `common.UA` (Chrome/122 المزيف) وعلى أي وكيل وصفي (`t3meem-audit/1.0`). لا قاعدة `Disallow` تطابق مسارات mcit المستخدمة: `/ar`، `/ar/acts-and-regulations`، `/ar/news` (بما فيها `?combine=&page=N`)، `/ar/documents`، `/sitemap.xml`، `/sites/default/files/*.pdf`، `/ar/news/<slug>` و`/ar/terms-use` — لذلك جميعها **مسموحة**. **لا يوجد مسار Disallowed.**
- **www:** `https://www.mcit.gov.sa/robots.txt` يحوّل إلى non-www ثم يعيد صفحة تحدي F5/BigIP بصيغة HTML وHTTP 200 (~46.9KB) وليست robots.txt صالحة؛ السكربتات لا تجلب robots ولا المحتوى عبر www إلا `probe_authorities.py` الذي يستخدم رابط الإدراج www.

## Terms of Service

- **صفحة شروط الاستخدام الرسمية موجودة:** `https://mcit.gov.sa/ar/terms-use` (HTTP 200، HTML 112,861 بايت) و`https://mcit.gov.sa/en/terms-use` (HTTP 200، 95,114 بايت). لا ترد فيها عبارة صريحة تحظر `scraping`/`crawling`/`bots` أو الحصد الآلي، لكنها تنص:
  > «استخدام أية وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لبوابة الوزارة»
  >
  > «القيام بأي إجراء يفرض حملاً غير معقول أو كبير أو بصورة غير مناسبة على البنية التحتية لبوابة الوزارة»
  >
  > «ما لم ينص على خلاف ذلك، لا يجوز بيع محتويات البوابة وموادها أو ترخيصها أو تأجيرها أو تعديلها أو نسخها أو استنساخها أو إعادة طبعها أو تحميلها أو الإعلان عنها أو نقلها أو توزيعها أو عرضها بصورة علنية أو تحريرها أو إنشاء أعمال مشتقة منها للجمهور أو لأغراض تجارية، دون الحصول على الموافقة الخطية المسبقة من إدارة بوابة الوزارة إلا للأغراض العلمية والبحثية ونشر الوعي المجانية فيجوز الاقتباس بشرط الإحالة إلى البوابة»
  >
  > «يمنع منعاً باتاً أي تعديل لأي من محتويات البوابة»
  >
  > «الرسومات والصور في هذه البوابة محمية بموجب حقوق النشر، ولا يجوز استنساخها أو استغلالها بأية طريقة كانت، دون موافقة خطية مسبقة من إدارة البوابة»

  والتذييل: «جميع الحقوق محفوظة لوزارة الاتصالات وتقنية المعلومات 2026 ©». النسخة الإنجليزية تطابق ذلك: «may not be sold, licensed, rented, modified, copied, reproduced, reprinted, uploaded, advertised, transmitted, distributed, publicly displayed, edited, and you may not create derivative works for the public or for commercial purposes without obtaining the prior written approval of the Ministry’s portal management, except for scientific and research purposes and spreading awareness free of charge, it is permissible to quote provided referral to the portal» و«Any modification of any of the portal's contents is strictly prohibited».
- **سياسة الخصوصية:** `https://mcit.gov.sa/ar/privacy-policy` و`/en/privacy-policy` (HTTP 200) للبيانات الشخصية ولا تحظر الزحف/الحصد/البوتات.
- **البيانات المفتوحة:** `https://mcit.gov.sa/ar/mcitod` (HTTP 200، 76,813 بايت) تعرّف البيانات المفتوحة عمومًا بأنها «يمكن للأفراد استخدامها بحرية دون قيود تقنية أو مالية أو قانونية» لكنها لا تنص ترخيصًا مفتوحًا صريحًا لجميع محتوى الموقع.
- **سياسة الوصول للمعلومات:** `https://mcit.gov.sa/ar/Information-access-policy1` (HTTP 200) تخص طلبات الأفراد للمعلومات العامة؛ **سياسة المشاركة:** `https://mcit.gov.sa/ar/participation-policy` (HTTP 200) تخص التعليقات.
- **مسارات بديلة:** `/ar/terms` و`/ar/terms-of-use` و`/ar/conditions` و`/ar/disclaimer` و`/ar/copyright` و`/ar/open-data` و`/ar/usage-policy` و`/ar/acceptable-use` كلها **HTTP 404**.
- **الخلاصة:** لا منع صريح للحصد الآلي، لكن «الاعتراض على التشغيل» و«الحمل غير المعقول» محظوران، والنسخ/الاستنساخ/إعادة الطبع/التحميل/النشر/التوزيع/العرض العلني/التعديل محظورة دون موافقة خطية مسبقة، مع استثناء «الاقتباس» للأغراض العلمية والبحثية ونشر الوعي المجانية بشرط الإحالة إلى البوابة. البروفايل link-only والأرشيف لا يعيد نشر أي محتوى من mcit حاليًا.

## Findings

1. **جرد كامل:** الطلبات المباشرة على `mcit.gov.sa` فقط؛ `www.mcit.gov.sa` يحوّل إلى non-www ثم يقدّم صفحة تحدي F5/BigIP برمز 200. البروفايل يستخدم 4 عناوين (acts-and-regulations، news، documents، sitemap.xml) ويسجل 6 روابط PDF ورابطي خبر في `discovered` دون جلبها؛ لا مدخل في `feeds.json`، ولا JSON/API/SharePoint/Next/Strapi/search proxy، ولا سكربت مخصص لـ mcit.
2. **robots.txt متسامح:** HTTP 200 `text/plain` 1636 بايت، `User-agent: *` مع Disallow لمسارات Drupal/بحث/أصول/*user* وSitemap فقط، بلا `Crawl-delay`. كل المسارات المستخدمة مسموحة وفق RFC 9309 longest-match؛ لا مسار محظور. `www` robots يعيد صفحة تحدي HTML 200 وليس robots صالحة لكنه غير مستخدم.
3. **الشروط تقيد إعادة النشر والتعديل:** صفحة شروط الاستخدام (عربي/إنجليزي، HTTP 200) لا تحظر scraping/crawling/bots صراحةً، لكنها تمنع الاعتراض على التشغيل والأحمال غير المعقولة، وتحظر البيع/الترخيص/التأجير/التعديل/النسخ/الاستنساخ/إعادة الطبع/التحميل/الإعلان/النقل/التوزيع/العرض العلني/التحرير/الأعمال المشتقة للجمهور أو التجارة دون موافقة خطية مسبقة، إلا للأغراض العلمية والبحثية ونشر الوعي المجانية فيجوز الاقتباس بشرط الإحالة إلى البوابة؛ وتمنع أي تعديل منعًا باتًا، مع «جميع الحقوق محفوظة ... 2026 ©». صفحة البيانات المفتوحة تعريف عام بلا ترخيص شامل؛ لا صفحة open-data/API بديلة (404).
4. **سلوك الجالب:** `common.UA` متصفح Chrome/122 مزيف مع `BROWSER_HEADERS`، ولا فحص برمجي لـ`robots.txt` أو `Crawl-delay`، و`insecure_fallback=True` يسقط صامتًا إلى `curl -k` عند أخطاء TLS رغم سلامة TLS هنا (`ssl_verify_result=0`). لا CAPTCHA/login/paywall/TLS bypass ولا نقاط داخلية. `is_blocked_page` يفحص فقط الصفحات ≤6000 حرف فيمرر صفحة تحدي WAF الكبيرة (~45KB) في `probe_authorities.py` و`inspection_state.json` (46,683 بايت، بلا عنوان/روابط) كنجاح.
5. **الوتيرة مهذوبة:** 4 صفحات/فحص دوري (3 HTML + sitemap) مع كاش 900s و`retries=1` و`timeout=20–25s` و`follow≤2`، وعدم تنزيل PDF في `inspect_websites.py` أو `verify_site_profile.py`. `verify_site_profile.py --id mcit --live` نجح: `[OK] http=200 bytes=90381 candidates=0 kw=0`.
6. **حقوق النشر/إعادة النشر:** الأرشيف الحالي لا يحتوي أي عنصر أو ملف mcit (0 في `_data/circulars.json` و`_data/manual_items.json` و`_data/arbiter_items.json` و`_data/watch_state.json` و`_data/feeds.json`، ولا مجلد `assets/`). البروفايل link-only. أي تنزيل/نشر مستقبلي كامل لملفات PDF أو لقطات HTML أو نص مستخرج علنًا قد يتجاوز حد «الاقتباس بشرط الإحالة» المسموح بحثيًا/توعويًا مجانًا، ويلزم الاكتفاء بالبيانات الوصفية والرابط الرسمي والإحالة أو الحصول على موافقة خطية مسبقة.
7. **GLOBAL/SHARED — bawadir.io:** `bawadir_probe.py` يسحب `bawadir.io` آليًا (بما فيه `/en/regulators/mcit`؛ الصفحة الحية تعرض 177 نتيجة/`data-pages="4"`، واللقطة المحلية بها 0 عناصر mcit). شروط bawadir.io البند 8(b) تحظر «scrape, crawl, or use any robot or automated means to access the Service» والبند 8(a) يحظر copy/republish/redistribute خارج الاستخدام الداخلي والبند 8(c) يحظر تدريب نماذج AI. robots الخاص بـ bawadir.io يسمح بالمسار وبلا Crawl-delay، لكن الشروط تمنع الوصول الآلي. تُسجَّل كمخالفة مشتركة GLOBAL/SHARED في تدقيق المجمّع، ولا تحدد حكم `mcit` لأن له بروفايل رسمي مباشر ولا يحمل id المجمّع.
8. **حالة محفوظة:** `_data/sweep_log.json` (mcit، 2026-12-22، لا تعاميم داخل النافذة) و`_data/coverage.json` متسقان؛ لكن `_data/inspection_state.json` و`_data/authority_probe.json` حفظا صفحة تحدي WAF كنجاح، وينبغي تصحيح الإدراج إلى non-www وتشديد كشف WAF.

## Verdict

**conditional** — لا يوجد تعارض مع robots.txt (كل المسارات المستخدمة مسموحة، بلا Crawl-delay)، ولا يوجد منع صريح للحصد/الزحف الآلي في شروط الاستخدام، والأرشيف الحالي link-only ولا يعيد استضافة أي PDF/HTML من mcit.gov.sa، والوتيرة منخفضة. لكن المخاطر قائمة وقابلة للإدارة: (أ) شروط الاستخدام تقيد البيع/النسخ/الاستنساخ/إعادة الطبع/التحميل/النشر/التوزيع/العرض العلني/التعديل دون موافقة خطية مسبقة، ولا تسمح إلا بالاقتباس للأغراض العلمية والبحثية ونشر الوعي المجانية بشرط الإحالة إلى البوابة، مع منع مطلق للتعديل و«جميع الحقوق محفوظة ... 2026 ©»، فأي إعادة نشر كاملة مستقبلية لملفات PDF أو لقطات HTML/نص مستخرج أو تعديل قد تكون مخالفة؛ (ب) بندا منع الاعتراض على التشغيل والحمل غير المعقول ونظام مكافحة الجرائم المعلوماتية واسعان وقد يشملان الحصد الآلي المكثف، فيلزم توخي الوتيرة وربما توضيح/إذن؛ (ج) `common.UA` مزيف وغياب فحص robots/Crawl-delay برمجيًا ووجود `insecure_fallback` عام رغم سلامة TLS؛ (د) رابط الإدراج www يعيد تحدي WAF برمز 200 لا يكتشفه الفحص. لا يوجد فعل مخالف صريح قائم يستوجب `noncompliant` الآن، ولا يصح `compliant` مع قيود الحقوق والسلوك غير المهيأ للامتثال البرمجي. كما تُسجَّل مخالفة شروط bawadir.io للحصد الآلي كمسألة GLOBAL/SHARED لا تحدد هذا الحكم.

## Required changes / Mitigations

**تغييرات مطلوبة:**

- إبقاء `mcit` ضمن حدود الاقتباس: الاكتفاء بالبيانات الوصفية (العنوان/التاريخ/النوع) ورابط المصدر الرسمي `mcit.gov.sa` مع إحالة واضحة إلى البوابة، وعدم إعادة استضافة ملفات PDF الكاملة أو لقطات HTML أو نص مستخرج منشور علنًا أو تعديل المحتوى دون موافقة خطية مسبقة من إدارة بوابة الوزارة؛ أي استخدام تجاري أو إعادة توزيع يتطلب إذنًا كتابيًا مسبقًا.
- استبدال `common.UA` (Chrome/122 المزيف) و`BROWSER_HEADERS` بوكيل وصفي مثل `t3meem-archive/1.0 (+contact/URL)` وإزالة التمويه غير الضروري.
- إضافة فحص `robots.txt` وفق RFC 9309 (مطابقة UA + longest-match) واحترام `Crawl-delay` برمجيًا في `common.fetch_page` وتعيممه على `inspect_websites.py` و`verify_site_profile.py` و`probe_authorities.py`.
- تعطيل/تقييد `insecure_fallback` (`curl -k`) لمضيف `mcit.gov.sa` لأن TLS سليم (`ssl_verify_result=0`)، ومنع السقوط الصامت إلى `-k`.
- تصحيح رابط الإدراج/الفحص إلى `https://mcit.gov.sa/ar` (بدون `www`) بدل `https://www.mcit.gov.sa/ar`، وتشديد `is_blocked_page` ليكتشف صفحات تحدي F5/BigIP الكبيرة (`TSPD`/`bobcmn`/بلا عنوان) حتى لا تُسجَّل كنجاح في `probe_authorities.py` أو `inspection_state.json`.
- إبقاء الوتيرة منخفضة وإضافة مهلة/حد معدل مهذب لكل مضيف (الاكتفاء بصفحات HTML الرسمية الأربعة وعدم تنزيل PDF في الفحص الدوري، مع الإبقاء على كاش 900s و`retries=1` و`timeout=20–25s` و`follow≤2`).
- مراجعة شروط الاستخدام وسياسة البيانات المفتوحة دوريًا وتوثيق أي طلب إذن/توضيح من الوزارة بخصوص الأرشفة الآلية والنشر؛ وعدم استخدام المحتوى لتدريب النماذج أو الإيحاء برعاية الوزارة.
- GLOBAL/SHARED: إيقاف `bawadir_probe.py` أو الحصول على إذن كتابي من bawadir.io، وعدم نسخ/إعادة توزيع محتوى bawadir خارج الاستخدام الداخلي وعدم استخدامه لتدريب نماذج AI؛ يُعالج في تدقيق `bawadir` المستقل ولا يغيّر حكم `mcit`.

**تخفيفات حالية:**

- البروفايل link-only ويحفظ الروابط فقط؛ الأرشيف لا يحتوي أي عناصر/ملفات mcit (0 في `circulars.json` و`manual_items.json`، لا `assets/`).
- الفحص الدوري يجلب 4 عناوين فقط (3 HTML + sitemap) مع كاش 900s و`retries=1` و`timeout=20–25s` و`follow≤2` ولا ينزّل ملفات PDF.
- TLS متحقق عادي دون `-k` (`ssl_verify_result=0`)، ولا CAPTCHA/login/paywall/TLS bypass أو نقاط داخلية؛ يُبقى GET العام فقط.
- الإسناد الواضح «وزارة الاتصالات وتقنية المعلومات — mcit.gov.sa» وحفظ رابط المصدر الرسمي لأي عنصر مستقبلي، والالتزام بحد الاقتباس بشرط الإحالة.
- عدم نشر أي PDF/HTML كامل أو نص مستخرج من mcit ما لم يوجد إذن كتابي مسبق؛ وإعادة التدقيق عند تغيّر robots/الشروط أو إضافة تنزيل فعلي.
- الاحتفاظ بلقطة bawadir للاستخدام الداخلي فقط لحين معالجة التدقيق المخصص للمجمّع.

## Evidence quotes

```text
# https://mcit.gov.sa/robots.txt  (HTTP 200 text/plain, 1636 bytes, TLS ssl_verify_result=0)
User-agent: *
Allow: /core/*.css$ ...
Disallow: /core/
Disallow: /profiles/
Disallow: /README.txt
Disallow: /web.config
Disallow: /admin/
Disallow: /comment/reply/
Disallow: /filter/tips
Disallow: /node/add/
Disallow: /search/
Disallow: /user/register/
Disallow: /user/password/
Disallow: /user/login/
Disallow: /user/logout/
Sitemap: https://mcit.gov.sa/sitemap.xml

# https://www.mcit.gov.sa/robots.txt (HTTP 200, after redirect to non-www, text/html ~46.9KB WAF challenge)
<!DOCTYPE html><html><head><meta http-equiv="Pragma" content="no-cache"/> ... window["bobcmn"] = "...TSPD_101..."
```

```text
# https://mcit.gov.sa/ar/terms-use  (HTTP 200, HTML 112,861 bytes)
استخدام أية وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لبوابة الوزارة.
القيام بأي إجراء يفرض حملاً غير معقول أو كبير أو بصورة غير مناسبة على البنية التحتية لبوابة الوزارة.
ما لم ينص على خلاف ذلك، لا يجوز بيع محتويات البوابة وموادها أو ترخيصها أو تأجيرها أو تعديلها أو نسخها أو استنساخها أو إعادة طبعها أو تحميلها أو الإعلان عنها أو نقلها أو توزيعها أو عرضها بصورة علنية أو تحريرها أو إنشاء أعمال مشتقة منها للجمهور أو لأغراض تجارية، دون الحصول على الموافقة الخطية المسبقة من إدارة بوابة الوزارة إلا للأغراض العلمية والبحثية ونشر الوعي المجانية فيجوز الاقتباس بشرط الإحالة إلى البوابة.
يمنع منعاً باتاً أي تعديل لأي من محتويات البوابة.
جميع الحقوق محفوظة لوزارة الاتصالات وتقنية المعلومات 2026 ©

# https://mcit.gov.sa/en/terms-use  (HTTP 200)
Unless stated otherwise, the portal’s contents and materials may not be sold, licensed, rented, modified, copied, reproduced, reprinted, uploaded, advertised, transmitted, distributed, publicly displayed, edited, and you may not create derivative works for the public or for commercial purposes without obtaining the prior written approval of the Ministry’s portal management, except for scientific and research purposes and spreading awareness free of charge, it is permissible to quote provided referral to the portal. Any modification of any of the portal's contents is strictly prohibited.

# https://mcit.gov.sa/ar/mcitod (HTTP 200)
البيانات المفتوحة هي البيانات التي يمكن للأفراد استخدامها بحرية دون قيود تقنية أو مالية أو قانونية وتمكين الوصول إليها أو استخدامها ما لم تقتضِ طبيعتها عدم الإفصاح عنها أو حماية خصوصيتها وسريتها
```

```text
# https://bawadir.io/en/terms  (HTTP 200)
You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.

# https://bawadir.io/en/regulators/mcit (HTTP 200, HTML 11,044 bytes)
Ministry of Communications and Information Technology (MCIT) ... 177 instruments tracked ... data-pages="4"
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id mcit
```
