# تدقيق شروط الاستخدام و robots.txt — وزارة الحج والعمرة (`muhu`)

**الحكم (Verdict): `conditional`** — كل المسارات المستخدمة مسموحة في robots.txt ولا يوجد Crawl-delay ولا منع صريح للحصد الآلي في الشروط، لكن البروفايل يتجاوز حجب Cloudflare 403 عمدًا بترويسة `User-Agent: Mozilla/5.0` مختصرة/مزيفة، ولا تفحص الطبقة المشتركة robots.txt أو Crawl-delay، والواجهتان `/s-core/customApi/...` غير موثقتين كواجهة عامة. لا توجد إعادة استضافة حالية لمحتوى `muhu` لكن حقوق النشر محفوظة.

## Approach

فُحصت جميع مكوّنات `muhu` على المضيف الوحيد `haj.gov.sa`:
- `_data/fetch_profiles/muhu.json` و`docs/fetch/muhu.md` ومدخل `muhu` في `_data/authorities.json` (method=manual، listing=https://haj.gov.sa/، bawadir_id=mohu).
- السكربتات: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`. كما فُحص `_data/feeds.json` (لا يحتوي أي Feed لـ muhu) و`_data/sweep_log.json` (فحص يدوي 2026-12-21) و`_data/inspection_state.json` (فشل 2026-12-22 بسبب http_403).
- فُحص حيًا بـ curl/python: `robots.txt`، واجهتا JSON تحت `/s-core/customApi`، `sitemap.xml`، صفحات الوثائق الثلاث، ملفا PDF، الصفحة الرئيسية/الإدراج، صفحة السياسات والضوابط بالعربية والإنجليزية، صفحة البيانات المفتوحة، والروابط المخمّنة للشروط/الخصوصية. TLS على `haj.gov.sa` سليم (`ssl_verify_result=0`) ولم يُستخدم `-k`.
- الأرشيف: لا توجد أي عناصر `muhu`/`mohu` أو روابط `haj.gov.sa` في `_data/circulars.json` أو `_data/manual_items.json` أو `assets/` (المجلد غير موجود). لا تظهر الوزارة في `_data/bawadir_window.json` (1478 عنصرًا؛ `regulator=mohu` غير موجود؛ `momrah` يخص وزارة البلديات والإسكان) ولا في `_data/arbiter_items.json` (21 عنصرًا) ولا في `_data/watch_state.json` (rufof يغطي sama/ia/moj/momah/hrsd فقط)؛ لذلك لا توجد مكوّنات مجمّعات ولا مسائل GLOBAL/SHARED لهذا الموقع.

## Robots.txt

`https://haj.gov.sa/robots.txt` يعيد **HTTP 200 text/plain; charset=utf-8، 614 bytes** بثلاث مجموعات (`Googlebot` و`Bingbot` و`*`) متطابقة القواعد (47 قاعدة لكل مجموعة) وبلا `Crawl-delay`:

```
# Search engine crawling — public pages allowed; APIs and system paths excluded

User-agent: Googlebot / Bingbot / *
Allow: /
Disallow: /api/
Disallow: /sitecore/
Disallow: /healthz
Disallow: /layouts/
Disallow: /*/minister-activities
Disallow: /*/login
Disallow: /signup
... (قواعد النماذج والحسابات والـ 401/403/404)
Sitemap: https://haj.gov.sa/sitemap.xml
```

وفق RFC 9309 longest-match ولمستخدمينا (`common.UA` = Chrome/122 وترويسة البروفايل `Mozilla/5.0`، وكلاهما ضمن `*`):
- **مسموح**: `/` و`/ar` (يحوّل 308 من `/` إلى `/ar`)، `/s-core/customApi/Document-Library/GetAll?...`، `/s-core/customApi/Document-Library/GetAll?...&Category=...`، `/s-core/customApi/News/GetAll?...`، `/sitemap.xml`، صفحات `/ar/About-the-ministry/Regulations-and-Rules/...` الثلاث، ومسارات PDF تحت `/-/media/...` و`/s-core/-/media/...`. كلها تطابق `Allow: /` فقط؛ `/s-core/customApi` ليس `/sitecore/` وليس `/api/`، لذلك لا يطابق أي Disallow.
- **محظور** (غير مستخدم): `/api/` و`/sitecore/` و`/healthz` و`/layouts/` وغيرها؛ تم اختبارها للتأكيد.
- **Crawl-delay**: لا يوجد (null).
- `robots.txt` يعلن `Sitemap: https://haj.gov.sa/sitemap.xml`؛ وsitemap يعيد HTTP 200 application/xml (~90KB، 4,830 رابطًا).

## Terms of Service

الشروط الرسمية موجودة داخل صفحة واحدة متعددة التبويبات:
- **السياسات والضوابط (عربي)**: <https://haj.gov.sa/ar/policies-and-regulations> (HTTP 200 text/html 64,556 bytes؛ تبويب «سياسة الاستخدام» / «شروط استخدام البوابة»).
- **Policies and Regulations (إنجليزي)**: <https://haj.gov.sa/en/policies-and-regulations> (HTTP 200؛ تبويب «Portal Terms of Use»).

النصوص الحرفية ذات الصلة:
- عربي: «باستخدامك لبوابة وزارة الحج والعمرة، اقر بالتالي: عدم نشر أو الإعلان أو تعميم أي معلومات أو مواد تخالف الآداب العامة أو التعاليم الإسلامية أو تؤدي إلى انتهاك القوانين. **عدم استخدام أي وسيلة أو برنامج أو إجراء قد يؤدي إلى تعطيل بوابة وزارة الحج والعمرة.** الامتناع عن الوصول غير المصرح به إلى بوابة الوزارة باستخدام كلمات مرور أو أرقام تعريف شخصية مزيفة، أو الانتحال، أو القيام بأي إجراء نيابة عن شخص آخر. أي محاولة لاختراق بوابة الوزارة تُعد عملاً إجراميًا وتخضع لنظام مكافحة الجرائم المعلوماتية؛ ويشمل ذلك — على سبيل المثال لا الحصر — فحص الشبكات أو العناوين المنطقية (IP)، أو عمليات الاستطلاع على الشبكة، أو محاولة معرفة تفاصيل الأنظمة. ... **استخدام أية وسيلة أو برنامج أو إجراء لاعتراض، أو محاولة اعتراض، التشغيل السليم لبوابة الوزارة.**»
- إنجليزي: «By using the portal of the Ministry of Hajj and Umrah, you acknowledge that you will: ... **Not use any means or program, or take any action that may lead to disable the portal of the Ministry of Hajj and Umrah.** ... Refrain from unauthorized access to the Ministry's portal, such as using a false password or PIN, nor attempt to impersonate the identity or power to take any action on behalf of another person. ... **Not use any means, program or action to interrupt or attempt to interrupt the proper operation of the Ministry's portal.**»

الخلاصة: **لا يوجد نص صريح يمنع الزحف/الحصد الآلي أو تنقيب النصوص/البيانات**، لكن الشروط تمنع أي وسيلة تؤدي إلى تعطيل/اعتراض التشغيل والوصول غير المصرح به والانتحال. تذييل الموقع يعلن «جميع الحقوق محفوظة لوزارة الحج والعمرة © 2026» / «All rights reserved to the Ministry of Hajj and Umrah © 2026».

صفحات أخرى:
- **البيانات المفتوحة**: <https://haj.gov.sa/ar/Open-Data?OpenDataTab=policy-tab> (HTTP 200، 260,354 bytes) — «شروط إعادة الاستخدام»: «يجب على المستخدم عدم تحريف هذه البيانات أو مصدرها. ... يجب عند استخدام هذه البيانات الإشارة إلى مصدرها (البوابة الإلكترونية لوزارة الحج والعمرة). يجب الإشارة إلى مصدر المعلومات التي تم إعادة استخدامها عن طريق وضع رابط البوابة الإلكترونية للوزارة للمحافظة على الملكية الفكرية للبيانات ومصداقيتها وصحة مصدرها.» تخص البيانات المفتوحة ولا تبيح تلقائيًا إعادة نشر كل الوثائق/الأخبار/PDF.
- الروابط المخمّنة `/ar/Terms-and-Conditions` و`/ar/Privacy-Policy` و`/ar/Terms-of-Use` و`/ar/terms` و`/ar/privacy-policy` تعيد HTTP 200 لكن بعنوان «404 - وزارة الحج و العمرة» (404 ناعمة) وليست شروطًا.
- سياسة الخصوصية وسياسة المشاركة الإلكترونية وسياسة الوصول داخل الصفحة نفسها لا تضيف حظر حصد.

## Findings

1. **robots سليم للمسارات المستخدمة**: جميع مسارات البروفايل والواجهات والصفحات والـ PDF وsitemap مسموحة وفق longest-match، وبلا Crawl-delay. فلا يوجد سبب noncompliant من robots.
2. **الالتفاف على Cloudflare عبر UA**: اختبار حي يثبت أن `common.UA` (Chrome/122 كامل) يعيد **403** على `/` والواجهتين و`sitemap.xml`، وأن UA وصفي `t3meem-archive/1.0` يعيد **403** أيضًا، بينما `User-Agent: Mozilla/5.0` المختصر يعيد **200**. البروفايل نفسه يوثق ذلك («جدار Cloudflare يحجب المتصفحات كاملة الترويسة ... بينما User-Agent مختصر Mozilla/5.0 ... يُعتمد») ويستخدمه في كل مصادر البروفايل. هذه ترويسة متصفح مزيفة والتفاف على فلتر WAF (header trick) ولا تتوافق مع روح شروط منع الاعتراض/الوصول غير المصرح/الانتحال؛ يجب التوقف عنه أو الحصول على إذن رسمي.
3. **واجهات غير موثقة**: `Document-Library/GetAll` و`News/GetAll` تحت `/s-core/customApi` اكتُشفتا من حزمة JavaScript (8081.cfd2be17b019df63.js) وليستا موثقتين في بوابة API عامة؛ robots يسمح بهما حرفيًا لكن التعليق يقول «APIs and system paths excluded». استخدامهما يحمل مخاطر اعتماد على واجهة داخلية/غير معلنة وسياسة استخدام غير منشورة.
4. **لا فحص robots/Crawl-delay برمجيًا**: `common.py` و`inspect_websites.py` و`verify_site_profile.py` لا تقرأ robots.txt ولا تفرض تأخيرًا. `inspect_websites._profile_sources` يجلب المصادر السبعة، و`verify_site_profile --live` يجلب `sources[:6]` بـ force=True (6 طلبات). `follow=2` في inspect قد يجلب روابط إضافية بـ `common.UA` المحجوب 403 حاليًا. الحجم الحالي مهذب: طلب متسلسل لكل جهة، كاش 900s، retries=1، و`monitor.py` يستخدم threads=12 على مستوى الجهات لا لكل جهة، ولا تنزيل تلقائي للـ PDF (`EXCLUDE_EXT`). لا يوجد تجاوز CAPTCHA/تسجيل دخول/paywall.
5. **TLS و-k**: شهادة `haj.gov.sa` صالحة (`ssl_verify_result=0`) ولا يُستخدم `-k`؛ لكن `common.fetch_page` فيه `insecure_fallback=True` يسقط تلقائيًا إلى `curl -k` عند أي خطأ TLS، وهو خطر مشترك غير مفعّل هنا.
6. **الوثائق/الواجهات الحية**: `Document-Library/GetAll` يعيد 200 JSON (total=21)، تصنيف «تعليمات وتعاميم» يعيد 3 وثائق، `News/GetAll` يعيد 200 JSON (total=297)، `sitemap.xml` يعيد 200 XML (4,830 رابطًا)، وصفحات الوثائق الثلاث تعيد 200 HTML. ملفا PDF للإجراءات والتصريح الأمني يعيدان 200 application/pdf (~456KB و~397KB). لكن رابط PDF لكتيب التعليمات 1443هـ المذكور في `docs/fetch/muhu.md`/`discovered` يعيد حاليًا HTML 200 (صفحة 404 ناعمة) وليس PDF — مشكلة موثوقية.
7. **حقوق النشر/إعادة النشر**: الأرشيف الحالي لا يحتوي أي عنصر `muhu`/`mohu` (142 ألف بايت مسحوبة في `circulars.json` و`manual_items.json` بلا أي ذكر)، فلا توجد إعادة استضافة حالية. أي نشر علني كامل لـ PDF/لقطات HTML لاحقًا قد يلامس «جميع الحقوق محفوظة» ويتطلب موافقة خطية؛ الحل الآمن هو الروابط الوصفية والإسناد الرسمي وعدم التعديل، والالتزام بشروط إعادة استخدام البيانات المفتوحة عند الاقتضاء.
8. **المجمّعات غير منطبقة**: `bawadir_id=mohu` في `authorities.json` لكن `_data/bawadir_window.json` لا يحتوي أي `regulator=mohu` (الـ 56 عنصرًا `momrah` تخص وزارة البلديات والإسكان)، و`arbiter_items.json` لا يحتوي muhu، و`watch_state` يغطي جهات أخرى. لا أجندة GLOBAL/SHARED لهذا الموقع.

## Verdict

**`conditional`** — لا تعارض مع robots.txt (كل المسارات مسموحة، بلا Crawl-delay) والشروط لا تمنع الحصد الآلي بعبارة صريحة، والأرشيف لا يعيد نشر محتوى محميًا. لكن المخاطر قائمة وقابلة للإدارة: تجاوز Cloudflare 403 بترويسة UA مختصرة/مزيفة، الاعتماد على واجهتين غير موثقتين `/s-core/customApi`، غياب فحص robots/Crawl-delay البرمجي، وحقوق النشر المحفوظة. لا يوجد شرط noncompliant الصريح (لا مسار محظور ولا بند شروط يمنع الحصد صراحةً ولا إعادة نشر حالية ولا مخالفة مجمّع).

## Required changes / Mitigations

**مطلوب (required_changes):**
1. إيقاف تجاوز حجب Cloudflare 403 بترويسة `User-Agent: Mozilla/5.0` المختصرة (أو أي انتحال متصفح): إما الحصول على إذن/قناة رسمية/مفتاح من الوزارة، أو استخدام UA وصفي صادق مع جهة اتصال وقبول نتيجة 403 والامتناع عن الجلب الآلي عند الحجب والاكتفاء بالفحص اليدوي.
2. إضافة فحص robots.txt وفق RFC 9309 (longest-match للـ UA الفعلي) وفرض Crawl-delay في `common.fetch_page`/قبل الجلب في inspect/verify، مع تخطي المسارات المحظورة وتسجيلها ومراقبة تغيّر robots (تعليقه يستثني APIs).
3. التحقق من أن `/s-core/customApi/Document-Library/GetAll` و`/s-core/customApi/News/GetAll` واجهتان عامتان مسموح استخدامهما آليًا؛ وإلا فالتوقف عنهما والاكتفاء بصفحات الوثائق الرسمية و`sitemap.xml` مع تقليل الطلبات وإضافة تأخير مهذب.
4. الاكتفاء بالربط إلى المصدر الرسمي `haj.gov.sa` والإسناد الصريح للوزارة ورقم/تاريخ الوثيقة وعدم التعديل؛ عدم إعادة نشر PDF/HTML كاملة علنًا (GitHub Pages) دون موافقة خطية مسبقة، والالتزام بعدم التحريف والإشارة إلى البوابة ورابطها عند إعادة استخدام بيانات مفتوحة.
5. تقصير/تعطيل `insecure_fallback` الصامت إلى `curl -k` في `common.py`؛ `haj.gov.sa` لا يحتاجه.
6. تصحيح/إزالة روابط PDF المعطوبة (soft-404) من `docs/fetch/muhu.md` و`discovered`، وتحديث `sweep_log`/الفحص اليدوي بدل حالة 403 القديمة.

**تخفيفات قائمة (mitigations):**
- الأرشيف خالٍ من أي عناصر/ملفات مُعاد استضافتها لـ `muhu`؛ الإبقاء على ذلك يلغي مخاطر إعادة النشر الحالية.
- جميع المسارات مسموحة robots وبلا Crawl-delay؛ الحجم الحالي منخفض (7 مصادر/دورة، طلب متسلسل لكل جهة، كاش 900s، retries=1، إثبات حي 6 طلبات، بلا تنزيل PDF تلقائي، وبلا تتبع شامل لـ 4,830 رابط sitemap).
- TLS سليم بلا `-k`، ولا تجاوز CAPTCHA/تسجيل دخول/paywall، ولا كوكيز/بيانات اعتماد، ولا مجمّعات.
- الإبقاء على رابط المصدر والإسناد الرسمي وعدم التعديل، ومتابعة robots.txt ونتيجة 403 قبل أي تشغيل آلي جديد.

## Evidence quotes

- **robots.txt** (<https://haj.gov.sa/robots.txt>، HTTP 200 text/plain 614 bytes، بلا Crawl-delay):
  - `# Search engine crawling — public pages allowed; APIs and system paths excluded` ... `User-agent: *` / `Allow: /` / `Disallow: /api/` / `Disallow: /sitecore/` / `Disallow: /healthz` / `Disallow: /layouts/` ... `Sitemap: https://haj.gov.sa/sitemap.xml`
- **واجهة مكتبة الوثائق** (<https://haj.gov.sa/s-core/customApi/Document-Library/GetAll?Language=ar&PageSize=100&PageNumber=1>): `HTTP 200|application/json; charset=utf-8|3421 bytes; total=21`؛ وواجهة تصنيف «تعليمات وتعاميم»: `HTTP 200|application/json|891 bytes; total=3`.
- **واجهة الأخبار** (<https://haj.gov.sa/s-core/customApi/News/GetAll?Language=ar&PageSize=100&PageNumber=1>): `HTTP 200|application/json; charset=utf-8|89340 bytes; total=297`.
- **sitemap.xml** (<https://haj.gov.sa/sitemap.xml>): `HTTP 200|application/xml; charset=utf-8|90318 bytes; 4830 <loc>`.
- **اختبار UA/Cloudflare** (على واجهة Document-Library):
  - `UA=Mozilla/5.0` → `HTTP 200 application/json 3421 bytes`
  - `UA=... Chrome/122.0 Safari/537.36` (common.UA) → `HTTP 403 text/html ~3007 bytes`
  - `UA=t3meem-archive/1.0 (+https://example.invalid)` → `HTTP 403 text/html ~2982 bytes`
- **شروط استخدام البوابة** (<https://haj.gov.sa/ar/policies-and-regulations>، HTTP 200 64,556 bytes):
  - «عدم استخدام أي وسيلة أو برنامج أو إجراء قد يؤدي إلى تعطيل بوابة وزارة الحج والعمرة.»
  - «الامتناع عن الوصول غير المصرح به إلى بوابة الوزارة باستخدام كلمات مرور أو أرقام تعريف شخصية مزيفة، أو الانتحال، أو القيام بأي إجراء نيابة عن شخص آخر.»
  - «استخدام أية وسيلة أو برنامج أو إجراء لاعتراض، أو محاولة اعتراض، التشغيل السليم لبوابة الوزارة.»
- **الشروط الإنجليزية** (<https://haj.gov.sa/en/policies-and-regulations>، HTTP 200):
  - «Not use any means or program, or take any action that may lead to disable the portal of the Ministry of Hajj and Umrah.»
  - «Not use any means, program or action to interrupt or attempt to interrupt the proper operation of the Ministry's portal.»
- **التذييل/copyright** (<https://haj.gov.sa/>): «جميع الحقوق محفوظة لوزارة الحج والعمرة © 2026» / «All rights reserved to the Ministry of Hajj and Umrah © 2026».
- **سياسة البيانات المفتوحة** (<https://haj.gov.sa/ar/Open-Data?OpenDataTab=policy-tab>، HTTP 200 260,354 bytes):
  - «يجب على المستخدم عدم تحريف هذه البيانات أو مصدرها. ... يجب عند استخدام هذه البيانات الإشارة إلى مصدرها (البوابة الإلكترونية لوزارة الحج والعمرة). يجب الإشارة إلى مصدر المعلومات التي تم إعادة استخدامها عن طريق وضع رابط البوابة الإلكترونية للوزارة للمحافظة على الملكية الفكرية للبيانات ومصداقيتها وصحة مصدرها.»
- **روابط شروط مخمّنة** (<https://haj.gov.sa/ar/Terms-and-Conditions>): `HTTP 200 ... <title>404 - وزارة الحج و العمرة</title>` — صفحة 404 ناعمة وليست شروطًا.
- **PDF** (<https://haj.gov.sa/s-core/-/media/Project/HAJJ/PDF-and-FILES/Document-Library/Procedures-of-the-Committee-for-Reviewing-Violations-of-Domestic-Hajj-Services/AR-Procedures-of-the-Committee-for-Reviewing-Violations-of-Domestic-Hajj-Services.pdf>): `HTTP 200|application/pdf|456589 bytes|ssl_verify_result=0` وبدايته `%PDF-1.7`.

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id muhu
```

يجب أن يطبع `OK   muhu` ويخرج بالرمز 0.
