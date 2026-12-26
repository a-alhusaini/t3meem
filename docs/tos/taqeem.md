# taqeem — الهيئة السعودية للمقيمين المعتمدين (taqeem.gov.sa)

- **id:** `taqeem`
- **authority:** الهيئة السعودية للمقيمين المعتمدين
- **listing:** https://taqeem.gov.sa/
- **audited:** 2026-12-26
- **verdict:** **conditional**

## Approach

راجعنا `_data/fetch_profiles/taqeem.json` و`docs/fetch/taqeem.md`، ومدخل `taqeem` في `_data/authorities.json`، و`_data/tos_profiles/_template.json`، و`docs/tos/README.md`، و`_data/feeds.json`، وحالة `_data/inspection_state.json` و`_data/authority_probe.json` و`_data/sweep_log.json` و`_data/bawadir_window.json`. وفُحصت السكربتات المشتركة: `common.py` و`inspect_websites.py` و`verify_site_profile.py` و`monitor.py` و`coverage_audit.py` و`probe_authorities.py` و`bawadir_probe.py`. جرى التحقق الحي في 2026-12-26 عبر `curl` وPython دون `-k` (TLS متحقق: `ssl_verify_result=0`). لم يُعدَّل أي سكربت أو بروفايل.

**جرد المصادر والـendpoints الحية (المضيف المباشر الوحيد `taqeem.gov.sa`):**

- **`_data/fetch_profiles/taqeem.json` (استراتيجية `html-section`، `headers: []`):**
  - `https://taqeem.gov.sa/` — الإدراج الرسمي؛ HTTP 303 -> `/en/` -> 301 -> `/en` ثم 200 HTML.
  - `https://taqeem.gov.sa/rules/category/t-mym-8` — HTTP 303 -> `/en/rules/category/t-mym-8` -> 301 -> `/en/rules/category/generalization-8` ثم 200 HTML (~84KB) يعرض بطاقات التعاميم الأربعة.
  - `https://taqeem.gov.sa/en/rules/category/generalization-8` — HTTP 200 HTML، نفس البطاقات وروابط المرفقات الأربعة.
- **`discovered.circular_urls` (روابط PDF مسجلة في البروفايل، لا يجلبها الفحص الدوري):**
  - `https://taqeem.gov.sa/web/content/portal.rules/78/attachment_ar?download=false` — HTTP 206، `application/pdf`، 9,319,148 bytes، `Last-Modified: Sun, 20 Dec 2026 08:36:31 GMT`.
  - `.../79/attachment_ar?download=false` — 3,494,632 bytes، 01 Nov 2026 08:49:20 GMT.
  - `.../77/attachment_ar?download=false` — 4,048,504 bytes، 01 Nov 2026 08:44:54 GMT.
  - `.../75/attachment_ar?download=false` — 4,766,037 bytes، 01 Nov 2026 08:34:01 GMT.
- **`sitemap.xml`:** `https://taqeem.gov.sa/sitemap.xml` — HTTP 200 `application/xml`، 9,972 bytes، 112 عنصر `<loc>` (منها `/terms-service` و`/privacy-policy` و`/rules/category/t-mym-8`)، ولا يسرد المرفقات.
- **`_data/feeds.json`:** لا يوجد أي مدخل أو خلاصة RSS/Atom لـ `taqeem`؛ والبروفايل يذكر أن `/rss.xml` و`/feed` و`/atom.xml` و`/sitemap_index.xml` كلها 404، ولا يوجد `<link rel="alternate">` للخلاصات. لا JSON API ولا SharePoint `_api` ولا `_next/data` ولا Strapi ولا search proxy؛ `/rules/detail` يعيد 400 ولا يُستخدم. المسار `/web/content/portal.rules/<id>/attachment_ar` هو مسار مرفقات Odoo العام الظاهر في HTML وليس API داخليًا.
- **السكربتات:** `inspect_websites.py` يقرأ البروفايل ويجلب صفحتي `fetch_urls` عبر `common.fetch_page` (GET، UA مزيف Chrome/122، `BROWSER_HEADERS`، كاش 900s، `retries=1`، `timeout=20`، `insecure_fallback=True`)، ثم يتبع حتى صفحتين داخليتين ذات صلة (`follow=2`) ويستبعد PDF من التنزيل؛ `verify_site_profile.py --live` يجلب صفحتي `fetch_urls` فقط ويجتاز الإثبات الحي؛ `monitor.py` يستدعي `inspect_websites` بـ`threads=12`؛ `probe_authorities.py` يجلب الإدراج فقط؛ `coverage_audit.py` يقرأ الحالة المحفوظة/لقطة بوادر ولا يجلب `taqeem`. لا يوجد سكربت حاصد مخصص لـ `taqeem` ولا ذكر له في `scripts/`.
- **المجمّعات:** `taqeem` يظهر فعليًا في لقطة `_data/bawadir_window.json` (8 عناصر `regulator=taqeem` ضمن نافذة 2026-09-21..2026-12-22، مصادرها `taqeem.gov.sa/news/details/*`)، والصفحة الحية `https://bawadir.io/en/regulators/taqeem` تعرض 18 معرّف `taqeem-*`. لا وجود له في `arbiter_items.json` أو `watch_state.json` أو `feeds.json`.

## Robots.txt

`https://taqeem.gov.sa/robots.txt` -> **HTTP 303** إلى `/en/robots.txt` -> **HTTP 200** `text/plain`، 107 bytes:

```text
User-agent: *
Sitemap: http://taqeem.gov.sa/sitemap.xml

##############
#   custom   #
##############
```

- **Crawl-delay:** لا يوجد (`null`).
- **تقييم RFC 9309 longest-match:** المجموعة الوحيدة `User-agent: *` تنطبق على `common.UA` (Chrome/122 المزيف) وعلى أي UA وصفي/افتراضي (اختُبر `t3meem-audit/1.0` وcurl الافتراضي وcommon.UA، وكلها حصلت على 200). لا توجد أي قاعدة `Allow` أو `Disallow`؛ لذلك كل المسارات المستخدمة — `/`، `/rules/category/t-mym-8` (الذي يحول إلى `/en/rules/category/generalization-8`)، `/en/rules/category/generalization-8`، `/web/content/portal.rules/{78,79,77,75}/attachment_ar?download=false`، `/sitemap.xml` — **مسموحة**. **لا يوجد أي مسار Disallowed.**
- **TLS/WAF:** `https://taqeem.gov.sa/` يتحقق دون `-k` (`ssl_verify_result=0`)، وCloudflare لا يحجب الطلبات العادية؛ `inspection_state.taqeem.tls_insecure=false`.

## Terms of Service

- **صفحة شروط الاستخدام الرسمية موجودة:** `https://taqeem.gov.sa/en/terms-service` و`https://taqeem.gov.sa/terms-service` (والنسخة العربية التي جُلبت من `/ar/terms-service`)، HTTP 200، آخر تعديل **23/12/2026 11:18** بتوقيت السعودية. لا تحتوي عبارات صريحة مثل "scraping" أو "crawling" أو "bots" أو الحصد الآلي، لكنها تنص:
  > «وبإمكان مستخدمي البوابة استخدام المحتوى لأغراضهم الشخصية غير التجارية حصراً.»
  >
  > «يمنع “تعديل، ونشر، ونقل، وبيع، وإعادة إنتاج، واشتقاق، وتوزيع، وعرض، وأي شكل من أشكال استغلال أي محتوى، كلياً كان أم جزئياً”، ما عدا المسموح به صراحةً في هذه الاتفاقية.»
  >
  > «يمنع تخزين أي جزء من أجزاء المحتوى الكترونياً. ما عدا المسموح به صراحةً من قبل قوانين حقوق النشر، فإنه من غير المسموح “نسخ، أو تخزين، أو نشر، أو توزيع” أي محتوى بدون إذن صريح من الهيئة.»
  >
  > «يمنع منعاَ باتاَ إجراء أي محاولة غير قانونية “للخرق أو التحايل على شروط الحماية أو استخدام البوابة لغير الأغراض المحددة لها أو حجب أي من خدمات البوابة عن المستخدمين المصرح لهم, أو أي استخدام, أو حفظ, أو تغيير, أو أذى, أو إتلاف للمعلومات, أو أي تدخل في البوابة أو تشغيلها”...»

  والترجمة الإنجليزية تطابق ذلك: «Users of the portal can use the content exclusively for their personal, non-commercial purposes» و«It is prohibited "to modify, publish, transfer, sell, reproduce, derive, distribute, display and any form of exploitation of any content, in whole or in part"» و«No part of content is stored electronically ... not permitted to "copy, store, publish or distribute" any content without the express permission of the Authority».
- **سياسة الخصوصية:** `https://taqeem.gov.sa/en/privacy-policy` (HTTP 200، آخر تعديل 08/01/2025) للبيانات الشخصية ولا تحظر الزحف/الحصد/البوتات؛ تذكر أن الموقع والخدمات «available for your personal use».
- **سياسة التدريب:** `https://taqeem.gov.sa/training-prg?tab=policy` (HTTP 200، آخر تعديل 14/09/2025) تنظم الدورات والاختبارات وتمنع نشر مناهج التدريب/أسئلتها، وليست شروط استخدام الموقع.
- **لا توجد صفحة بيانات مفتوحة أو شروط API:** `/open-data` و`/terms` و`/terms-of-use` و`/conditions` و`/disclaimer` و`/copyright` و`/usage-policy` و`/acceptable-use` و`/privacy-statement` كلها **HTTP 404**.
- **إشعار الحقوق في التذييل:** «جميع الحقوق محفوظة الهيئة السعودية للمقيميْن المعتمدين © 2026».
- **الخلاصة:** لا يوجد منع صريح للوصول الآلي/الزحف، لكن قيود الحقوق صريحة وقوية: الاستخدام الشخصي غير التجاري فقط، ومنع النسخ/النشر/التوزيع/الاشتقاق/العرض/الاستغلال والتخزين الإلكتروني دون إذن صريح من الهيئة. الأرشيف الحالي link-only ولا يعيد نشر أي محتوى من taqeem، لذا لا يوجد فعل مخالف قائم؛ أي إعادة استضافة مستقبلية لملفات PDF/HTML أو نص مستخرج علنًا ستكون مخالفة صريحة.

## Findings

1. **جرد كامل:** كل الطلبات المباشرة على `taqeem.gov.sa` فقط (و`www` يحوّل لنفس الموقع)؛ لا عناوين API/JSON/RSS/SharePoint/Next/Strapi/search proxy، ولا مدخل في `feeds.json`. المسارات: الإدراج، صفحتا القسم العربي والإنجليزي، أربعة روابط مرفقات PDF مسجلة فقط، و`sitemap.xml` (112 رابطًا). لا سكربت مخصص للجهة؛ التنفيذ عبر البروفايل وطبقة common.
2. **robots.txt متسامح:** 303 إلى `/en/robots.txt` ثم 200 text/plain 107 bytes، `User-agent: *` + `Sitemap` فقط، بلا `Disallow` وبلا `Crawl-delay`. كل المسارات المستخدمة مسموحة وفق RFC 9309 longest-match؛ لا مسار محظور.
3. **الشروط تقيد إعادة النشر لا الحصد:** صفحة شروط الاستخدام (آخر تعديل 23/12/2026) لا تمنع scraping/crawling/bots صراحةً، لكنها تقصر المحتوى على الاستخدام الشخصي غير التجاري وتمنع صراحةً تعديل/نشر/نقل/بيع/إعادة إنتاج/اشتقاق/توزيع/عرض/استغلال أي محتوى كليًا أو جزئيًا، وتمنع تخزينه إلكترونيًا ونسخه/نشره/توزيعه دون إذن صريح من الهيئة، مع «جميع الحقوق محفوظة». سياسة الخصوصية لا تمنع الحصد؛ لا صفحة بيانات مفتوحة/API (404).
4. **سلوك الجالب:** `common.UA` متصفح Chrome/122 مزيف مع `BROWSER_HEADERS`، ولا فحص برمجي لـ`robots.txt` أو `Crawl-delay`، و`insecure_fallback=True` يسقط صامتًا إلى `curl -k` عند أخطاء TLS. لكن TLS هنا سليم (`ssl_verify_result=0`) ولم يُستخدم `-k`، والموقع يستجيب 200 لوكيل وصفي/curl عادي؛ لا CAPTCHA/login/paywall/TLS bypass ولا ترويسات خفية ولا نقاط داخلية.
5. **الوتيرة مهذوبة:** صفحتا HTML فقط لكل فحص دوري (مع حتى صفحتين داخليتين)، كاش 900s، `retries=1`، `timeout=20–25s`، وعدم تنزيل ملفات PDF (~21.6MB) في `inspect_websites.py` أو `verify_site_profile.py`. `verify_site_profile.py --id taqeem --live` نجح: `[OK] http=200 bytes=85988 candidates=0 kw=5`.
6. **حقوق النشر/إعادة النشر:** الأرشيف الحالي لا يحتوي أي عنصر أو ملف taqeem: 0 في `_data/circulars.json` و`_data/manual_items.json`، لا مدخل في `feeds.json`، ولا مجلد `assets/`. البروفايل يسجل الروابط فقط. أي تنزيل/نشر مستقبلي كامل لملفات PDF أو لقطات HTML أو محتوى مستخرج علنًا سيتعارض مع منع النسخ/النشر/التخزين الإلكتروني دون إذن صريح؛ يلزم الاكتفاء بالبيانات الوصفية والرابط الرسمي والإسناد أو الحصول على إذن.
7. **GLOBAL/SHARED — bawadir.io:** `bawadir_probe.py` يسحب `bawadir.io` آليًا (بما فيه `/en/regulators/taqeem`) و`_data/bawadir_window.json` يضم 8 عناصر `regulator=taqeem` (18 معرّفًا في الصفحة الحية). شروط bawadir.io البند 8(b) تحظر «scrape, crawl, or use any robot or automated means to access the Service» والبند 8(a) يحظر copy/republish/redistribute خارج الاستخدام الداخلي والبند 8(c) يحظر تدريب نماذج AI. robots الخاص بـ bawadir.io يسمح بالمسار المستخدم وبلا Crawl-delay، لكن الشروط تمنع الوصول الآلي. تُسجَّل كمخالفة مشتركة GLOBAL/SHARED في تدقيق المجمّع، ولا تحدد حكم `taqeem` لأن له بروفايل رسمي مباشر ولا يحمل id المجمّع.
8. **حالة محفوظة متسقة:** `_data/inspection_state.json` (taqeem: 2026-12-22، status=ok، tls_insecure=false، 3 صفحات: `/`، `/rules`، `/vendor-announcement`) و`_data/authority_probe.json` (HTTP 200، 148,048 bytes) و`_data/sweep_log.json` (لا تعاميم داخل النافذة) لا تعرض تعارضًا.

## Verdict

**conditional** — لا يوجد تعارض مع robots.txt (كل المسارات مسموحة، بلا Crawl-delay)، ولا يوجد منع صريح للحصد/الزحف الآلي في شروط الاستخدام، والأرشيف الحالي link-only ولا يعيد استضافة أي PDF/HTML من taqeem.gov.sa، والوتيرة منخفضة. لكن المخاطر قائمة وقابلة للإدارة: (أ) شروط الاستخدام (23/12/2026) تقصر المحتوى على الأغراض الشخصية غير التجارية وتمنع صراحةً النسخ والنشر والتوزيع والاشتقاق والاستغلال والتخزين الإلكتروني دون إذن صريح من الهيئة، مع «جميع الحقوق محفوظة»، فأي إعادة نشر مستقبلية لملفات PDF (~21.6MB) أو لقطات HTML/نص مستخرج ستكون مخالفة؛ (ب) عبارات «استخدام البوابة لغير الأغراض المحددة» و«حفظ/تخزين المعلومات إلكترونيًا» واسعة وقد تشمل الأرشفة الآلية، فيلزم توضيح/إذن؛ (ج) UA متصفح Chrome/122 مزيف وغياب فحص robots/Crawl-delay برمجيًا ووجود `insecure_fallback` عام رغم سلامة TLS. لا يوجد فعل مخالف صريح قائم يستوجب `noncompliant` الآن، ولا يصح `compliant` مع قيود الحقوق الصريحة والسلوك غير المهيأ للامتثال البرمجي. كما تُسجَّل مخالفة شروط bawadir.io للحصد الآلي كمسألة GLOBAL/SHARED لا تحدد هذا الحكم.

## Required changes / Mitigations

**تغييرات مطلوبة:**

- إبقاء `taqeem` link-only: عدم إعادة استضافة ملفات PDF الكاملة (4 ملفات ~21.6MB) أو لقطات HTML أو نص مستخرج منشور علنًا دون إذن كتابي صريح من الهيئة السعودية للمقيمين المعتمدين؛ عند إضافة أي سند مستقبلي اقتصر على البيانات الوصفية (العنوان/التاريخ/النوع) ورابط المصدر الرسمي `taqeem.gov.sa` مع إسناد واضح وعدم الإيحاء برعاية أو استخدام تجاري.
- استبدال `common.UA` (Chrome/122 المزيف) و`BROWSER_HEADERS` بوكيل وصفي مثل `t3meem-archive/1.0 (+contact/URL)`؛ الموقع يعيد 200 لوكيل وصفي/curl عادي.
- إضافة فحص `robots.txt` وفق RFC 9309 (مطابقة UA + longest-match) واحترام `Crawl-delay` برمجيًا في `common.fetch_page` وتعيممه على `inspect_websites.py` و`verify_site_profile.py` و`probe_authorities.py`.
- تعطيل/تقييد `insecure_fallback` (`curl -k`) لمضيف `taqeem.gov.sa` لأن TLS سليم (`ssl_verify_result=0`)، ومنع السقوط الصامت إلى `-k`.
- إبقاء الوتيرة منخفضة وإضافة مهلة/حد معدل مهذب لكل مضيف (صفحتا القسم فقط وعدم تنزيل PDF في الفحص الدوري، مع الإبقاء على كاش 900s و`retries=1` و`timeout=20–25s` و`follow≤2`).
- مراجعة صفحة شروط الاستخدام وسياسة الخصوصية دوريًا وتوثيق أي طلب إذن/توضيح من الهيئة بخصوص الأرشفة الآلية والنشر؛ وتجنب `/rules/detail` أو أي واجهة غير عامة، وعدم استخدام المحتوى لتدريب النماذج.
- GLOBAL/SHARED: إيقاف `bawadir_probe.py` أو الحصول على إذن كتابي من bawadir.io، وعدم نسخ/إعادة توزيع محتوى bawadir خارج الاستخدام الداخلي وعدم استخدامه لتدريب نماذج AI؛ يُعالج في تدقيق `bawadir` المستقل ولا يغيّر حكم `taqeem`.

**تخفيفات حالية:**

- البروفايل link-only ويحفظ الروابط فقط؛ الأرشيف لا يحتوي أي عناصر/ملفات taqeem (0 في `circulars.json` و`manual_items.json`، لا `assets/`).
- الفحص الدوري يجلب صفحتي HTML فقط مع كاش 900s و`retries=1` و`timeout=20–25s` و`follow≤2` ولا ينزّل ملفات PDF.
- TLS متحقق عادي دون `-k`، ولا CAPTCHA/login/paywall/TLS bypass أو نقاط داخلية؛ يُبقى GET العام فقط.
- الإسناد الواضح «الهيئة السعودية للمقيمين المعتمدين — taqeem.gov.sa» وحفظ رابط المصدر الرسمي لأي عنصر مستقبلي.
- عدم نشر أي PDF/HTML كامل أو نص مستخرج من taqeem ما لم يوجد إذن صريح؛ وإعادة التدقيق عند تغيّر robots/الشروط أو إضافة تنزيل فعلي.
- الاحتفاظ بلقطة bawadir للاستخدام الداخلي فقط لحين معالجة التدقيق المخصص للمجمّع.

## Evidence quotes

```text
# https://taqeem.gov.sa/robots.txt  (303 -> /en/robots.txt, HTTP 200 text/plain, 107 bytes)
User-agent: *
Sitemap: http://taqeem.gov.sa/sitemap.xml

##############
#   custom   #
##############
```

```text
# https://taqeem.gov.sa/ar/terms-service  (HTTP 200, last modified 23/12/2026 11:18)
وبإمكان مستخدمي البوابة استخدام المحتوى لأغراضهم الشخصية غير التجارية حصراً.
يمنع “تعديل، ونشر، ونقل، وبيع، وإعادة إنتاج، واشتقاق، وتوزيع، وعرض، وأي شكل من أشكال استغلال أي محتوى، كلياً كان أم جزئياً”، ما عدا المسموح به صراحةً في هذه الاتفاقية.
يمنع تخزين أي جزء من أجزاء المحتوى الكترونياً. ما عدا المسموح به صراحةً من قبل قوانين حقوق النشر، فإنه من غير المسموح “نسخ، أو تخزين، أو نشر، أو توزيع” أي محتوى بدون إذن صريح من الهيئة.

# https://taqeem.gov.sa/en/terms-service
Users of the portal can use the content exclusively for their personal, non-commercial purposes.
It is prohibited "to modify, publish, transfer, sell, reproduce, derive, distribute, display and any form of exploitation of any content, in whole or in part", except as expressly permitted in this Convention.
No part of content is stored electronically. Except as expressly permitted by copyright laws, it is not permitted to "copy, store, publish or distribute" any content without the express permission of the Authority.
```

```text
# https://taqeem.gov.sa/rules/category/t-mym-8 -> /en/rules/category/generalization-8 (HTTP 200)
/web/content/portal.rules/78/attachment_ar?download=false  (HTTP 206 application/pdf, 9,319,148 bytes)
/web/content/portal.rules/79/attachment_ar?download=false  (HTTP 206 application/pdf, 3,494,632 bytes)
/web/content/portal.rules/77/attachment_ar?download=false  (HTTP 206 application/pdf, 4,048,504 bytes)
/web/content/portal.rules/75/attachment_ar?download=false  (HTTP 206 application/pdf, 4,766,037 bytes)
# https://taqeem.gov.sa/sitemap.xml: HTTP 200 application/xml, 9,972 bytes, 112 <loc>
```

```text
# https://taqeem.gov.sa/en/privacy-policy (HTTP 200, last modified 08/01/2025)
The site and services provided by the Authority are available for your personal use, and your access and use of these services are subject to the terms outlined in the privacy policy and the laws of the Kingdom of Saudi Arabia.
# https://taqeem.gov.sa/training-prg?tab=policy (HTTP 200, last modified 14/09/2025)
Do not publish or disclose training curricula, test questions, or discussions, whether directly or indirectly.
```

```text
# https://bawadir.io/en/terms (HTTP 200) — GLOBAL/SHARED, not basis for taqeem verdict
You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id taqeem
```

وللتحقق الحي من البروفايل (اختياري، نجح في 2026-12-26):

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id taqeem --live
```
