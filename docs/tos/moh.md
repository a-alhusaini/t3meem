# تدقيق شروط الاستخدام و robots.txt — وزارة الصحة (`moh`)

**الحكم (Verdict): `noncompliant`** — البروفايل والشهادات الحية تستخدم مسارات محظورة صراحةً في robots.txt (`RssGenerator.aspx` و`?PageIndex=`).

## Approach

فُحصت جميع مكوّنات `moh`:
- `_data/fetch_profiles/moh.json` و`docs/fetch/moh.md` ومدخل `moh` في `_data/authorities.json` (method=manual، listing=https://www.moh.gov.sa/).
- السكربتات المشتركة التي تلمس الموقع: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، إضافة إلى `bawadir_probe.py` (لأن `moh` يظهر فعلياً في لقطة بوادر).
- `_data/feeds.json` لا يحتوي أي خلاصة `moh`؛ `_data/inspection_state.json` فيه حالة 2026-12-22 (3 صفحات قديمة)؛ `_data/sweep_log.json` فيه فحص يدوي 2026-12-21؛ لا عناصر `moh` في `_data/circulars.json` أو `_data/manual_items.json` أو `assets/`؛ لا عناصر `moh` في `_data/arbiter_items.json`.
- فُحصت حياً بـ curl/python: robots.txt، كل روابط `fetch_urls`، صفحات العناصر، PDFs، sitemap، صفحات الشروط/الخصوصية/البيانات المفتوحة/المرشحات، ونقاط `_api` المذكورة في الملاحظات. TLS على `www.moh.gov.sa` سليم (`ssl_verify_result=0`) ولم نحتج `-k`.

المضيفات المستخدمة: `www.moh.gov.sa` (و`moh.gov.sa` يحوّل 301 إليه) و`bawadir.io` (مكوّن مجمّع مشترك فقط). لا `arbiter`/`rufof` لهذا الموقع.

## Robots.txt

`https://www.moh.gov.sa/robots.txt` يعيد **HTTP 200 text/plain 815 bytes** (`last-modified: Mon, 05 Oct 2026 08:19:31 GMT`)، بمجموعة `User-agent: *` فقط وبلا `Crawl-delay`:

```
User-agent: *
Disallow: /_layouts/
Disallow: /*/_layouts/
Disallow: /*?PageIndex=
Disallow: /*?pageindex=
Disallow: /*&PageIndex=
Disallow: /*&pageindex=
Disallow: /_layouts/15/moh/RssGenerator.aspx
Disallow: /_layouts/15/MOH/RssGenerator.aspx
Disallow: /*/_layouts/15/moh/RssGenerator.aspx
Allow: /_layouts/15/*
Sitemap: https://www.moh.gov.sa/SiteMap/sitemap.xml
```

وفق RFC 9309 longest-match ولمستخدمينا (`common.UA` = Chrome 122 وترويسة البروفايل `Mozilla/5.0`، وكلاهما ضمن `*`):

- **محظور**: `/_layouts/15/moh/RssGenerator.aspx?...` لأن قاعدة `Disallow` بطول 40 أطول وأخص من `Allow: /_layouts/15/*` بطول 14. الرابطان يعيدان فعلياً HTTP 200 text/xml (~2,943 و~4,012 bytes، 20 عنصراً لكل خلاصة) لكن ذلك لا يبيحهما.
- **محظور**: أي `...?PageIndex=N` مثل `https://www.moh.gov.sa/ministry/mediacenter/ads/pages/default.aspx?PageIndex=64` (HTTP 200 33,983 bytes)؛ والبروفايل و`docs/fetch/moh.md` يوثّقان `?PageIndex=2..64` كطريقة أرشيف الإعلانات.
- **مسموح**: `/`، صفحة الإعلانات الأساسية، `/ministry/rules/pages/default.aspx`، `/eservices/licences/pages/regulations-annexes.aspx`، `/SiteMap/sitemap.xml` (يحوّل إلى `/sitemap/sitemap.xml`، HTTP 200 text/xml 225,150 bytes، 15,428 رابطاً: 622 إعلاناً و12,328 خبراً)، صفحات العناصر، وملفات PDF.
- `/en/robots.txt` يعيد 200 بمحتوى مختلف (219 bytes) لكن المعيار المعتمد هو `/robots.txt` على الأصل.
- `robots.txt` يعلن `sitemap.xml` صراحةً، ما يدعم استخدامه كبديل اكتشاف.

## Terms of Service

- **شروط الاستخدام وإخلاء المسؤولية** — عربي: <https://www.moh.gov.sa/portal/pages/terms.aspx> (HTTP 200، 39,050 bytes) وإنجليزي: <https://www.moh.gov.sa/en/portal/pages/terms.aspx> (HTTP 200، 34,770 bytes).
  - «القيود على الاستخدام»: «باستخدامك لبوابة وزارة الصحة، تقر بالامتناع عما يلي: ... استخدام أية وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لبوابة وزارة الصحة. القيام بأي إجراء يفرض حملاً غير معقول أو كبير أو بصورة غير مناسبة على البنية التحتية لبوابة وزارة الصحة.»
  - لا يوجد نص صريح يمنع الزحف/الحصد المعتدل للصفحات العامة، لكن الاعتراض والتحميل غير المعقول ممنوعان.
  - «حقوق الملكية»: «فيسمح فقط للمستخدم الشخصي وللاستخدام غير الربحي بالاستفادة من محتوى البوابة وأية معلومات منشورة عليها مع ضرورة الإشارة إلى أن بوابة وزارة الصحة هي مصدر ذلك المحتوى وتلك المعلومات. وعلى الجانب الآخر فلا يجوز بأي شكل من الأشكال بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو استنساخ أو إعادة طبع أو تحميل أو إعلان أو نقل أو توزيع أو العرض بصورة علنية أو تحرير أو إنشاء أعمال مشتقة ... للجمهور أو لأغراض تجارية دون الحصول على الموافقة الخطية المسبقة ... ويمنع منعا باتا أي تعديل لأي من محتويات البوابة.»
  - الإنجليزي يؤكد: «you may not sell, license, rent, modify, copy, reproduce, republish, upload, post, transmit, distribute, publicly display, edit or create derivative works from any material or content from this Portal for public or commercial purposes without the prior written permission of the Ministry of Health.»
- **سياسة الخصوصية وسرية المعلومات**: <https://www.moh.gov.sa/portal/pages/privacy.aspx> (HTTP 200، 39,743 bytes) — تخص البيانات الشخصية ولا تتضمن حظر حصد/زحف.
- **البيانات المفتوحة**: <https://www.moh.gov.sa/ministry/opendata/pages/default.aspx> (HTTP 200) و**سياسة الاستخدام**: <https://www.moh.gov.sa/Ministry/OpenData/Pages/OpenDataUsagePolicy.aspx> (HTTP 200، 40,266 bytes): «شروط إعادة الاستخدام: يجب على المستخدم عدم تحريف هذه البيانات أو مصدرها... يجب عند استخدام هذه البيانات الإشارة إلى أن مصدرها (البوابة الإلكترونية لوزارة الصحة). يجب الإشارة إلى مصدر المعلومات ... عن طريق وضع رابط البوابة الإلكترونية لوزارة الصحة». تُخص البيانات المفتوحة، ولا تبيح تلقائياً إعادة نشر كل PDF/إعلان/خبر.
- **صفحات مرشحة أخرى**: سياسة مكافحة التمييز (HTTP 200، 40,469 bytes) وحقوق المرضى (HTTP 200، 34,137 bytes) والمحتوى التثقيفي (HTTP 200، 34,187 bytes) وكيفية استخدام الموقع/إمكانية الوصول (HTTP 200، 35,498 bytes) — محتوى موضوعي/وصول بشري وليست شروط حصد. `_data/fetch/moh.md` و`strategy-policies-sla` صفحات سياسات عامة لا تضيف قيود حصد.

## Findings

1. **مخالفة robots مباشرة وقائمة**: البروفايل يضع خلاصتي `/_layouts/15/moh/RssGenerator.aspx` (إعلانات/أخبار) في `fetch_urls` كأول مصدرين، وهو نفسه يقر في `note` أن robots يمنع المسار. `inspect_websites._profile_sources` يجلب مصادر البروفايل كلها (6 مصادر) في كل دورة، و`verify_site_profile.py --live` يجلب `sources[:6]` كلها. لا `common.py` ولا `inspect_websites.py` ولا `verify_site_profile.py` يقرأ robots.txt أو يفرض Crawl-delay.
2. **ترقيم محظور موثق**: `docs/fetch/moh.md` والبروفايل يصفان 64 صفحة عبر `?PageIndex=2..64` المحظور. لا توجد حلقة PageIndex في السكربتات الحالية، لكن أي تنفيذ حرفي للبروفايل سيخالف robots؛ البديل `SiteMap/sitemap.xml` المسموح يضم 622 رابط إعلان.
3. **الطلبات الأخرى مسموحة**: الصفحة الرئيسية والأقسام وصفحة الإعلانات الأساسية والأنظمة والملاحق وsitemap وصفحات العناصر وPDF. `_api` SharePoint المذكورة في الملاحظات غير مستخدمة وتعطي HTTP 200 مع `final_url=/pages/default.aspx` (تحويل للجذر)، فلا توجد واجهة JSON/API/Next/Strapi/search proxy قابلة للحصد أو مستخدمة، ولا تجاوز WAF/CAPTCHA/تسجيل دخول.
4. **سلوك السكربت**:
   - UA: البروفايل يرسل `User-Agent: Mozilla/5.0` (يغلب `common.UA` = Chrome 122) وهي متصفحات مزيفة غير وصفية بلا هوية `t3meem` أو تواصل.
   - TLS: `common.fetch_page` لديه `insecure_fallback=True` يعيد بـ `curl -k` عند خطأ TLS؛ لم يُستخدم مع MOH لأن `ssl_verify_result=0`، لكنه خطر مشترك.
   - الحجم: 6 مصادر/دورة + حتى صفحتين داخليتين، كاش TTL=900s، retries=1، طلب متسلسل لكل جهة، و`EXCLUDE_EXT` يمنع تنزيل PDF تلقائياً في inspect/verify. الحجم الحالي مهذب ولا يلامس بند التحميل غير المعقول.
5. **حقوق النشر/إعادة النشر**: لا توجد حالياً أي عناصر `moh` في الأرشيف (`circulars.json`/`manual_items.json`/`assets/`)، فلا إعادة استضافة قائمة. لكن أي نشر عام لـ PDF كامل أو لقطة HTML سيخالف بند حقوق الملكية (النسخ/التحميل/إعادة النشر والتوزيع للجمهور دون موافقة خطية مسبقة)؛ يجب الاكتفاء بالرابط الرسمي والإسناد وعدم التعديل.
6. **GLOBAL/SHARED — بوادر**: `_data/bawadir_window.json` (نافذة 2026-09-21..2026-12-22) يضم **43 عنصر `regulator=moh`**، و`coverage_audit.py` يعرض بندين `moh` من لقطة بوادر. شروط خدمة بوادر (<https://bawadir.io/en/terms>، Effective 29 August 2026) البند 8 تنص: «You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service...». `bawadir_probe.py` (fetch + 8 خيوط) يخالف 8(b) صراحةً، وحفظ اللقطة يلامس 8(a). هذا لا يحدد حكم `moh` لأنه له حاصد رسمي مباشر، لكنه مخالفة مشتركة يجب إيقافها. أربيتر/رفوف غير مستخدمين لـ `moh`.

## Verdict

**`noncompliant`** — يوجد استخدام فعلي لمسارين محظورين صراحةً في `robots.txt` (`RssGenerator.aspx` للإعلانات والأخبار) عبر البروفايل و`inspect_websites.py` و`verify_site_profile.py`، إضافة إلى توثيق ترقيم `?PageIndex=` المحظور. هذا يكفي لحكم noncompliant بغض النظر عن باقي المخاطر. الحكم لا يعتمد على مخالفة بوادر المشتركة.

## Required changes / Mitigations

**مطلوب (required_changes):**
1. إزالة/إيقاف رابطي `/_layouts/15/moh/RssGenerator.aspx` من البروفايل وأي جلب آلي؛ البديل المسموح `SiteMap/sitemap.xml` + صفحات الإعلانات/العناصر المسموحة، أو إذن كتابي مسبق من الوزارة.
2. إزالة `?PageIndex=2..64` من البروفايل والتوثيق وعدم تنفيذ زحف ترقيم له؛ الاعتماد على sitemap (622 رابط إعلان).
3. إضافة فحص robots.txt وفق RFC 9309 (longest-match للـ UA الفعلي) وفرض Crawl-delay قبل الطلب في `common.py`/`inspect_websites.py`/`verify_site_profile.py`، وتخطي المصادر المحظورة.
4. استبدال UA المزيف (`Mozilla/5.0` / Chrome 122) بمعرّف وصفي صادق مثل `t3meem-archive/1.0 (+contact)`.
5. تقصير/تعطيل `insecure_fallback` الصامت إلى `curl -k`؛ MOH لا يحتاجه (`ssl_verify_result=0`).
6. عدم إعادة استضافة PDF/HTML كاملة لـ MOH علناً دون موافقة خطية؛ الاكتفاء برابط المصدر والإسناد وعدم التعديل.
7. **GLOBAL/SHARED**: إيقاف `bawadir_probe.py` وعدم السحب الآلي من `bawadir.io` حتى إذن كتابي من hello@bawadir.io، وإزالة اعتماد `coverage_audit.py` على `_data/bawadir_window.json` لمصلحة المصدر الرسمي.

**تخفيفات قائمة (mitigations):**
- الحجم الحالي منخفض (6 مصادر/دورة بعد إزالة المحظورين 4 مصادر، كاش 900s، retries=1، بلا تنزيل PDF تلقائي)؛ عدم توسيع تتبع 15,428 رابط sitemap إلى زحف كامل.
- الإبقاء على رابط المصدر الرسمي وإسناد وزارة الصحة في كل بطاقة، وعدم الاستخدام التجاري أو إعادة النشر للجمهور دون إذن.
- عدم استخدام `_api/_vti_bin/owssvr` أو أي واجهات داخلية؛ والالتزام بسياسة الاستخدام للبيانات المفتوحة عند إعادة استخدامها (عدم التحريف + الإشارة للبوابة ورابطها).
- تسجيل الفحص اليدوي في `_data/sweep_log.json`.

## Evidence quotes

- **robots.txt** (<https://www.moh.gov.sa/robots.txt>، HTTP 200 text/plain 815 bytes، بلا Crawl-delay):
  - `User-agent: *` ... `Disallow: /_layouts/15/moh/RssGenerator.aspx` ... `Allow: /_layouts/15/*` ... `Disallow: /*?PageIndex=` ... `Sitemap: https://www.moh.gov.sa/SiteMap/sitemap.xml`
- **خلاصة إعلانات RSS** (HTTP 200 text/xml 2,943 bytes، 20 عنصراً) و**أخبار RSS** (HTTP 200 text/xml 4,012 bytes، 20 عنصراً): تعملان لكن كلتيهما تحت `Disallow: /_layouts/15/moh/RssGenerator.aspx`؛ البروفايل نفسه يقول في `note`: «ملاحظة: robots.txt يمنع مسار RssGenerator صراحةً.»
- **ترقيم ?PageIndex=64**: HTTP 200 text/html 33,983 bytes رغم `Disallow: /*?PageIndex=` و`Disallow: /*?pageindex=`.
- **الشروط** (<https://www.moh.gov.sa/portal/pages/terms.aspx>): «استخدام أية وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لبوابة وزارة الصحة.» / «القيام بأي إجراء يفرض حملاً غير معقول أو كبير أو بصورة غير مناسبة على البنية التحتية» / «فلا يجوز بأي شكل من الأشكال بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو استنساخ أو إعادة طبع أو تحميل أو إعلان أو نقل أو توزيع أو العرض بصورة علنية ... للجمهور أو لأغراض تجارية دون الحصول على الموافقة الخطية المسبقة» / «ويمنع منعا باتا أي تعديل لأي من محتويات البوابة.»
- **الشروط الإنجليزية** (<https://www.moh.gov.sa/en/portal/pages/terms.aspx>): «you may not sell, license, rent, modify, copy, reproduce, republish, upload, post, transmit, distribute, publicly display, edit or create derivative works from any material or content from this Portal for public or commercial purposes without the prior written permission of the Ministry of Health.»
- **سياسة استخدام البيانات المفتوحة** (<https://www.moh.gov.sa/Ministry/OpenData/Pages/OpenDataUsagePolicy.aspx>): «يجب على المستخدم عدم تحريف هذه البيانات أو مصدرها... يجب عند استخدام هذه البيانات الإشارة إلى أن مصدرها (البوابة الإلكترونية لوزارة الصحة). ... عن طريق وضع رابط البوابة الإلكترونية لوزارة الصحة».
- **بوادر** (<https://bawadir.io/en/terms>، Effective 29 August 2026): «8. Acceptable use You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; ...»؛ صفحة regulator=moh أعادت HTTP 200 وفيها 43 رابط أداة، واللقطة تضم 43 عنصر moh.

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id moh
```

يجب أن يطبع `OK   moh` ويخرج بالرمز 0.
