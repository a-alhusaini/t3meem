# ToS & robots audit — sdaia (الهيئة السعودية للبيانات والذكاء الاصطناعي)

- **id:** `sdaia`
- **authority:** الهيئة السعودية للبيانات والذكاء الاصطناعي (سدايا)
- **listing:** https://sdaia.gov.sa/
- **audited:** 2026-12-26
- **verdict:** **conditional** (robots.txt يسمح بكل المسارات المستخدمة ولا Crawl-delay، وTLS متحقق دون `-k`؛ لكن البروفايل يتجاوز WAF بـ User-Agent متصفح Chrome/131 مزيف، ولا يوجد فحص robots برمجيًا، وشروط الاستخدام/حقوق الملكية الفكرية تمنع صراحةً نسخ/استنساخ/نشر/توزيع مواد الموقع للجمهور أو لأغراض تجارية دون موافقة خطية مسبقة — الأرشيف حاليًا link-only بلا عناصر sdaia مُعادة النشر)

## Approach

راجعنا `_data/fetch_profiles/sdaia.json`، `docs/fetch/sdaia.md`، مدخل `sdaia` في `_data/authorities.json`، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، و`_data/feeds.json` و`_data/feeds_window.json` و`_data/authority_probe.json` و`_data/inspection_state.json` و`_data/sweep_log.json` و`_data/coverage.json` و`_data/coverage_summary.json` و`_data/manual_items.json` و`_data/circulars.json` و`_data/bawadir_window.json` و`_data/arbiter_items.json` و`_data/watch_state.json`، إضافةً إلى السكربتات المشتركة: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، `probe_authorities.py`. لم يُعدَّل أي سكربت أو بروفايل أو مصدر؛ أُجريت الفحوص الحية بـ curl/python فقط.

**جرد المصادر الحية المستخدمة (المضيف الوحيد `sdaia.gov.sa`):**
- `https://sdaia.gov.sa/ar/SDAIA/about/Pages/RegulationsAndPolicies.aspx` — HTTP 200 HTML 91,941 بايت (بعد فك gzip)، ~35 مسار PDF فريدًا مستخرجًا من href (البروفايل يسجل 39 رابطًا فريدًا سابقًا)، بلا JavaScript أو cookies.
- `https://sdaia.gov.sa/en/SDAIA/about/Pages/RegulationsAndPolicies.aspx` — HTTP 200 HTML 89,939 بايت، ~37 مسار PDF فريدًا.
- `https://sdaia.gov.sa/ar/SDAIA/about/DataSources/ArchivesRegulationsAndPolicies.aspx` — HTTP 200 HTML/XML fragment 12,588 بايت، 5 عناصر `<site Title URL>` تستدعيها صفحة الأرشيف عبر AJAX؛ مسار DataSource عام وليس SharePoint `_api`.
- روابط PDF في `discovered.circular_urls` (12 رابطًا) وضمن الصفحتين: تحت `/ar/SDAIA/about/Documents/` و`/ar/SDAIA/about/Files/` و`/ar/SDAIA/about/ArchivesRegulationsAndPolicies/`. عينات حية: `PersonalDataProtectionLawAr.pdf` HTTP 200 `application/pdf` 772,297 بايت؛ `GenAIGuidelinesForGovernmentARCompressed.pdf` HTTP 200 4,243,386 بايت؛ `PersonalDataProtectionPolicy.pdf` HTTP 200 250,515 بايت.
- `_data/authorities.json` و`probe_authorities.py`: `https://sdaia.gov.sa/` → HTTP 200 بعد تحويل إلى `/ar/default.aspx` (11,983 بايت).
- `inspect_websites.py` + `monitor.py`: يفحص مصادر البروفايل الثلاثة ثم يتبع حتى صفحتين داخليتين؛ `inspection_state.sdaia` (2026-12-22) يسجل `/ar/default.aspx` و`/ar/MediaCenter/Pages/ai-year.aspx` (HTTP 200، 65,716 بايت، 1 رابط circular-like).
- `verify_site_profile.py --live`: يجلب مصادر البروفايل الثلاثة بـ `force=True` (3 طلبات).
- `coverage_audit.py`: لا يتصل مباشرةً بسدايا؛ يقرأ `sweep_log.sdaia` (checked 2026-12-21، `found=[]`، «لا تعاميم داخل النافذة») و`inspection_state.sdaia`.
- `https://sdaia.gov.sa/sitemap.xml` — HTTP 200 `text/xml` 27,884 بايت، 226 رابط `<loc>` يضم صفحات AboutPortal القانونية ولا يسرد PDFs؛ معلن في robots.txt وغير مستخدم لاستخراج الوثائق.
- `https://sdaia.gov.sa/sdaiaapi/api/home/getinternalpagenavdata` — HTTP 200 `application/json` (7,918 بايت منقولة/29,268 مفكوكة) لقائمة التنقل فقط؛ مذكور في notes البروفايل وغير مستخدم في أي سكربت.
- SharePoint `_api` (مثل `/ar/_api/web/lists`) يعيد WAF «Request Rejected» (200، 246 بايت) وغير مستخدم. `/sitemap_index.xml` يعيد WAF Rejected. `/ar/rss` و`/ar/rss.xml` و`/ar/feed.xml` و`/ar/atom.xml` تعيد 404؛ لا مدخل sdaia في `_data/feeds.json` ولا feeds في `authority_probe.sdaia`.
- `https://sdaia.gov.sa/ar/Research/Pages/DataProtection.aspx` — HTTP 200 19,043 بايت، صفحة مساندة مذكورة في docs/fetch فقط وغير مستخدمة في `fetch_urls`.
- لا يوجد حاليًا أي عنصر sdaia في `_data/circulars.json` أو `_data/manual_items.json` ولا مجلد `assets` أو ملفات sdaia محلية؛ لا SharePoint `_api` ولا `_next/data` ولا Strapi ولا search proxy مستخدم.
- المجمّعات: sdaia لا يظهر كمصدر/منظم في `_data/bawadir_window.json` (فقط خبر لمجلس المظالم يذكر SDAIA ومصدره `bog.gov.sa`)، ولا في `_data/arbiter_items.json`، ولا في `_data/watch_state.json`؛ لذلك لم تُدرج مكوّنات arbiter/bawadir/rufof.

## Robots.txt

`https://sdaia.gov.sa/robots.txt` → HTTP 200 `text/plain`، 3,169 بايت بعد فك gzip (1,134 منقولة)، تعليق تحديث `2026-09-30`. يحتوي مجموعة واحدة `User-agent: *` بـ64 قاعدة Allow/Disallow، ولا يوجد `Crawl-delay`. التحقق الحي بـ UA Chrome/122 وUA Chrome/131 يعيد نفس المحتوى مع `ssl_verify_result=0` (TLS صالح دون `-k`).

```text
#
# robots.txt - https://sdaia.gov.sa
# Updated: 2026-09-30
#

User-agent: *

# Extensions
Disallow: /*.crt$
Disallow: /*.crl$
Disallow: /*.cer$
Disallow: /ar/MediaCenter/identificationSdaiaItems/0191.svg

# Directories & General Files
Disallow: /core/
Disallow: /profiles/
Disallow: /README.md
Disallow: /DataForum.pdf
Disallow: /*listform.aspx
Disallow: /underMaintenance.aspx
Disallow: /ndmo/Files/PoliciesAr.pdf

# SharePoint system directories
Disallow: /Lists/
Disallow: /*/Lists/
Disallow: /Document/
Disallow: /*/Document/
Disallow: /_layouts/
Disallow: /*/_layouts/

Sitemap: https://sdaia.gov.sa/sitemap.xml
```

- وفق RFC 9309 (longest-match؛ `*` و`$` فقط محارف خاصة، والمطابقة حساسة لحالة الأحرف): **جميع المسارات المستخدمة مسموحة** ولا يطابق أيّها أي `Disallow`. تحديدًا `/ar/SDAIA/about/Documents/...` لا يطابق `/Document/` المفردة ولا `/*/Document/` لأن الاسم `Documents`، و`/Lists/` و`/_layouts/` و`/*listform.aspx` و`/*/Search` غير مستخدمة. قواعد الصفحات المخفية تستهدف صفحات أخرى (مثل `LegalDocuments.aspx` و`SdaiaProjects.aspx` و`FindYourWay.aspx`)، ولا تمنع `RegulationsAndPolicies.aspx` ولا `ArchivesRegulationsAndPolicies.aspx` ولا صفحات `AboutPortal` القانونية ولا ملفات PDF.
- المجموعة المنطبقة على `common.UA` (Chrome/122) وعلى UA البروفايل (Chrome/131) هي `User-agent: *` (لا توجد مجموعة خاصة باسم وكيلنا). لا Crawl-delay ولا 403/404 لـ robots.txt.

## Terms of Service

توجد صفحات شروط رسمية على `sdaia.gov.sa` (مكتشفة عبر `sitemap.xml` المعلن في robots.txt، وكلها HTTP 200 ومسموحة):
- `https://sdaia.gov.sa/ar/SDAIA/AboutPortal/Pages/TermsAndConditions.aspx` (52,486 بايت) و`/en/SDAIA/AboutPortal/Pages/TermsAndConditions.aspx` (55,219 بايت) — **الشروط والأحكام والسياسات**.
- `https://sdaia.gov.sa/ar/SDAIA/AboutPortal/Pages/CopyrightPolicy.aspx` (38,842 بايت) و`/en/.../CopyrightPolicy.aspx` (44,354 بايت) — **سياسة حقوق الملكية الفكرية**.
- `https://sdaia.gov.sa/ar/SDAIA/AboutPortal/Pages/UseAndDisclaimer.aspx` (38,628 بايت) و`/en/.../UseAndDisclaimer.aspx` (44,081 بايت) — **استخدام الموقع وإخلاء المسؤولية**.
- `https://sdaia.gov.sa/ar/SDAIA/AboutPortal/Pages/PrivacyPolicy.aspx` (55,001 بايت، آخر تحديث 1444/6/5هـ) و`/en/.../PrivacyPolicy.aspx` (57,152 بايت).

**أهم البنود الحرفية:**
1. **حقوق الملكية الفكرية (TermsAndConditions + CopyrightPolicy):**
   «يلتزم مستخدم موقع الهيئة بالحفاظ على حقوق الملكية الفكرية لموقع الهيئة ... جميع محتويات الموقع من خدمات ومعلومات تعد محمية بالكامل طبقاً لأنظمة المملكة العربية السعودية، ولا يجوز للمستخدم بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو استنساخ أو تحميل أو إعلان أو نقل أو توزيع أو تحرير أو إنشاء أعمال مشتقة من أي مواد أو محتويات من موقع الهيئة للجمهور أو لأغراض تجارية، دون الحصول على الموافقة الخطية المسبقة من الجهة المشرفة. ويمنع إجراء أي تعديل في محتويات موقع الهيئة...»
   والنسخة الإنجليزية: «The user may not sell, license, rent, modify, copy, reproduce, upload, advertise, transfer, distribute, edit, or create works derived from any materials or contents from the Authority’s Website for public or commercial purposes without obtaining prior written approval of the supervising authority.»
2. **قيود الاستخدام (باستخدامك لموقع الهيئة تقر بالامتناع عن):**
   «استخدام أي وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لموقع الهيئة.»
   «القيام بأي إجراء يفرض تحميلاً غير معقول أو يكون حجم التحميل كبيراً أو يستخدم بصورة غير مناسبة على البنية التحتية لموقع الهيئة.»
   «إنشاء أي روابط إلكترونية خاصة بموقع الهيئة أو عرضها أو وضعها في أي موقع، ما عدا وضع الروابط الخاصة بالخدمات في مواقع لا تتعارض في أهدافها وتوجهها العام مع أهداف وسياسات وأطر عمل الخدمات الإلكترونية التابعة لسدايا.»
3. **إخلاء المسؤولية:** المعلومات «عامة وإرشادية فقط ... ولا يجوز استخدامها لغرض آخر بأي شكل من الأشكال ويستثنى مما سبق ما تضمنه الموقع من أنظمة أو لوائح وما في حكمها»؛ لا يمنع الوصول الآلي ولا يمنح رخصة إعادة نشر.
4. **الخصوصية:** للبيانات الشخصية وحقوق صاحب البيانات فقط، بلا بنود حصد أو إعادة نشر.
5. **لا يوجد ذكر صريح** لـ scraping/crawling/bots/data mining ولا صفحة API terms مستقلة. وثيقة سياسة البيانات المفتوحة `OpenDataPolicyAr.pdf` منشورة كملف ضمن صفحة الأنظمة وليست رخصة عامة لبقية الموقع أو الوثائق الأخرى.

## Findings

1. **Robots متسامح:** 0 مسار مستخدم محظور، ولا Crawl-delay. المضيف الوحيد `sdaia.gov.sa` وrobots يجلب بنجاح 200. لا يوجد سبب لعدم الأهلية من جهة robots.
2. **ليست `compliant`:** البروفايل و`common.py` يستخدمان User-Agent متصفح مزيفًا (Chrome/131 في البروفايل وChrome/122 في common.UA) لتجاوز WAF يرفض UA curl الافتراضي (unexpected eof) وUA المختصر «Mozilla/5.0» (صفحة WAF «Request Rejected» 244 بايت). هذا تمويه غير وصفي ولا يذكر t3meem أو جهة اتصال، ويلامس بند «أي وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح»، ويتطلب تغييرًا.
3. **بند حقوق الملكية صريح:** يمنع نسخ/استنساخ/تحميل/نشر/توزيع مواد الموقع أو إنشاء أعمال مشتقة منها للجمهور أو لأغراض تجارية دون موافقة خطية مسبقة، ويمنع تعديل المحتوى. الأرشيف حاليًا **لا يعيد استضافة** أي محتوى sdaia (لا عناصر في `circulars.json`/`manual_items.json` ولا ملفات في `assets`)، والبروفايل يحفظ روابط وبيانات وصفية فقط؛ لذلك لا توجد مخالفة فعلية الآن تغيّر الحكم إلى `noncompliant`، لكن أي تنزيل ونشر علني لاحق لملفات PDF أو لقطات HTML/نصوص كاملة سيخالف البند ما لم يوجد إذن كتابي مسبق.
4. **بند الروابط:** يقيّد إنشاء/عرض روابط الموقع خارج المواقع غير المتعارضة الأهداف؛ الاكتفاء بالربط الرسمي والإسناد وعدم الإيحاء برعاية سدايا هو المسار الآمن.
5. **لا فحص برمجي لـ robots/Crawl-delay:** `common.py` و`inspect_websites.py` و`verify_site_profile.py` و`probe_authorities.py` لا تقرأ robots.txt؛ السماح ناتج عن شكل المسارات فقط.
6. **TLS سليم دون `-k`:** التحقق الصارم يعيد `ssl_verify_result=0`، و`inspection_state.sdaia.tls_insecure=false` و`authority_probe.sdaia.tls_insecure=false`. `insecure_fallback=True` ما زال متاحًا عالميًا لكنه لم يُفعّل لسدايا.
7. **حمل منخفض وبلا مهلة لكل مضيف:** 3 مصادر بروفايل + حتى صفحتين مكتشفتين، كاش 900 ثانية، `retries=1`، `verify` 3 طلبات `force=True`، `probe` طلب واحد، `EXCLUDE_EXT` يمنع تنزيل PDF تلقائيًا؛ `monitor` يستدعي `threads=12` على جميع الجهات لكن طلبات sdaia قليلة.
8. **Endpoint داخلي محصور:** DataSource الأرشيف (`ArchivesRegulationsAndPolicies.aspx`) fragment AJAX عام تستدعيه صفحة الأرشيف الرسمية وليس SharePoint `_api`؛ `sdaiaapi` قائمة تنقل فقط وغير مستخدم؛ `_api` محجوب WAF وغير مستخدم؛ لا RSS/Atom.
9. **No GLOBAL/SHARED issue:** sdaia لا يظهر في لقطات bawadir/arbiter/rufof كمصدر، فلا تشمل التدقيق أي مخالفة مجمّعات.

## Verdict

**conditional** — بيانات sdaia الحية: robots.txt يسمح بكل المسارات المستخدمة (RFC 9309) ولا Crawl-delay، ولا يوجد منع صريح للحصد/الزحف/الروبوتات، ولا توجد إعادة نشر حالية لمحتوى sdaia في الأرشيف. لكن الحكم ليس `compliant` بسبب: (أ) User-Agent متصفح مزيف لتجاوز WAF بدل وكيل صادق، (ب) غياب فحص robots/Crawl-delay برمجيًا، (ج) بند حقوق ملكية فكرية صريح يمنع النسخ/الاستنساخ/النشر/التوزيع العام أو التجاري والأعمال المشتقة دون موافقة خطية مسبقة، مع تقييد الروابط، ما يجعل أي إعادة استضافة علنية لملفات PDF/HTML/نصوص لاحقًا مخالفة مباشرة. لا يوجد أساس لـ `noncompliant` الآن لأن الحاصد الرسمي المباشر الحالي link-only ولا يستخدم مسارًا محظورًا ولا يعيد نشر المحتوى.

## Required changes / Mitigations

**تغييرات مطلوبة:**
- استبدال UA المزيف (Chrome/122 في `common.UA` وترويسة Chrome/131 في البروفايل) بوكيل وصفي صادق مثل `t3meem-archive/1.0 (+contact)` وعدم الاعتماد على محاكاة متصفح لتجاوز WAF؛ إن رفض WAF الوكيل الصادق فطلب إذن/قناة رسمية أو الاكتفاء بالروابط الرسمية.
- إضافة قراءة `robots.txt` وتطبيق RFC 9309 longest-match و`Crawl-delay` برمجيًا قبل كل طلب في `common.fetch_page`.
- الإبقاء على sdaia link-only: لا إعادة نشر علنية لملفات PDF أو لقطات HTML كاملة أو نصوص مستنسخة أو أعمال مشتقة دون موافقة خطية مسبقة من سدايا، وعدم تعديل المحتوى، وربط المصدر الرسمي وإسناد الهيئة.
- عدم استخدام واجهات غير موثقة (`sdaiaapi`/SharePoint `_api`) والاكتفاء بالصفحة العامة وDataSource الأرشيف الرسمي، ومراعاة بند الروابط بعدم الإيحاء بالرعاية أو الاستخدام التجاري.
- إضافة حد معدل/مهلة مهذبة لكل مضيف، والاحتفاظ بالكاش 900 ثانية و`retries=1`، وتقييد `insecure_fallback/curl -k` بإقرار صريح.

**مخففات:**
- الإبقاء على الحجم الحالي المنخفض (3 مصادر + حتى صفحتين، `verify` 3 طلبات، `probe` طلب واحد، بلا تنزيل PDF تلقائيًا) وعدم توسيع الزحف.
- الحفاظ على التحقق الصارم من TLS (لا `-k`؛ `verify=0`) ومراقبة `tls_insecure=false`.
- إبراز إسناد «الهيئة السعودية للبيانات والذكاء الاصطناعي (سدايا)» ورابط الصفحة/PDF الرسمي في أي عرض، وعدم الإيحاء برعاية رسمية أو استخدام تجاري.
- مراجعة robots.txt (تحديث 2026-09-30) والشروط/حقوق الملكية الفكرية دوريًا وتسجيل الفحص في `_data/sweep_log.json` قبل أي توسيع.
- طلب موافقة كتابية مسبقة من سدايا قبل أي أرشفة/إعادة نشر علنية كاملة لأي PDF أو HTML.

## Evidence quotes

```text
# https://sdaia.gov.sa/robots.txt (HTTP 200, text/plain, 3,169 bytes decompressed; Updated 2026-09-30)
User-agent: *
Disallow: /*.crt$
Disallow: /core/
Disallow: /*listform.aspx
Disallow: /Lists/
Disallow: /*/Lists/
Disallow: /Document/
Disallow: /*/Document/
Disallow: /_layouts/
Disallow: /*/_layouts/
Disallow: /ar/SDAIA/about/Pages/LegalDocuments.aspx
Sitemap: https://sdaia.gov.sa/sitemap.xml
# لا Crawl-delay؛ 64 قاعدة في مجموعة User-agent: *؛ كل مسارات sdaia المستخدمة ALLOWED وفق RFC 9309
```

```text
# https://sdaia.gov.sa/ar/SDAIA/AboutPortal/Pages/TermsAndConditions.aspx (HTTP 200 HTML 52,486 bytes)
يلتزم مستخدم موقع الهيئة بالحفاظ على حقوق الملكية الفكرية لموقع الهيئة ... جميع محتويات الموقع من خدمات ومعلومات تعد محمية بالكامل طبقاً لأنظمة المملكة العربية السعودية، ولا يجوز للمستخدم بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو استنساخ أو تحميل أو إعلان أو نقل أو توزيع أو تحرير أو إنشاء أعمال مشتقة من أي مواد أو محتويات من موقع الهيئة للجمهور أو لأغراض تجارية، دون الحصول على الموافقة الخطية المسبقة من الجهة المشرفة. ويمنع إجراء أي تعديل في محتويات موقع الهيئة...
باستخدامك لموقع الهيئة، تقر بالامتناع عن الآتي: ... استخدام أي وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لموقع الهيئة. القيام بأي إجراء يفرض تحميلاً غير معقول... إنشاء أي روابط إلكترونية خاصة بموقع الهيئة أو عرضها أو وضعها في أي موقع، ما عدا وضع الروابط الخاصة بالخدمات في مواقع لا تتعارض في أهدافها...
```

```text
# https://sdaia.gov.sa/en/SDAIA/AboutPortal/Pages/TermsAndConditions.aspx (HTTP 200 HTML 55,219 bytes)
The user may not sell, license, rent, modify, copy, reproduce, upload, advertise, transfer, distribute, edit, or create works derived from any materials or contents from the Authority’s Website for public or commercial purposes without obtaining prior written approval of the supervising authority. It is prohibited to make any modification to the contents of the Authority’s Website...
```

```text
# https://sdaia.gov.sa/ar/SDAIA/AboutPortal/Pages/CopyrightPolicy.aspx (HTTP 200 HTML 38,842 bytes)
...ولا يجوز للمستخدم بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو استنساخ أو تحميل أو إعلان أو نقل أو توزيع أو تحرير أو إنشاء أعمال مشتقة من أي مواد أو محتويات من موقع الهيئة للجمهور أو لأغراض تجارية، دون الحصول على الموافقة الخطية المسبقة من الجهة المشرفة...
```

```text
# WAF live check (https://sdaia.gov.sa/ar/SDAIA/about/Pages/RegulationsAndPolicies.aspx)
curl default UA -> curl: (56) OpenSSL ... unexpected eof
UA "Mozilla/5.0" -> HTTP 200, 244 bytes: <title>Request Rejected</title> ... The requested URL was rejected...
UA Chrome/131 full -> HTTP 200 text/html (profile uses this spoofed browser UA)
```

```text
# Live sources (2026-12-26, TLS verify=0, no -k)
ar RegulationsAndPolicies.aspx   200 text/html  91,941 bytes (decompressed)
en RegulationsAndPolicies.aspx   200 text/html  89,939 bytes
Archives DataSource.aspx         200 text/html  12,588 bytes, 5 <site> entries
PersonalDataProtectionLawAr.pdf  200 application/pdf 772,297 bytes
GenAIGuidelinesForGovernmentARCompressed.pdf 200 application/pdf 4,243,386 bytes
sitemap.xml                      200 text/xml   27,884 bytes, 226 <loc>
_/ar/rss /ar/rss.xml etc.        404; no sdaia in _data/feeds.json
/ar/_api/web/lists               200 text/html 246 bytes WAF Request Rejected (unused)
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id sdaia
```
