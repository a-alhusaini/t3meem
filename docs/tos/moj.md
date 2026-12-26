# وزارة العدل (moj) — تدقيق الشروط وrobots وحقوق النشر

**النتيجة: `noncompliant`** — شروط الاستخدام الرسمية لوزارة العدل تمنع صراحةً نسخ/تحميل/إعادة نشر/توزيع/عرض محتوى البوابة علنًا دون موافقة خطية مسبقة، والأرشيف العام لمستودع t3meem يعيد نشر PDF كامل لوزارة العدل ولقطة HTML علنًا. التدقيق بتاريخ 2026-12-26.

## Approach

فُحصت الجهة `moj` (وزارة العدل — MOJ) ومكوّناتها الرسمية المباشرة والمكوّنات المشتركة التي تظهر فيها:

- `_data/authorities.json`: `id=moj`, `method=manual`, `listing=https://www.moj.gov.sa/ar/`, `bawadir_id=moj`.
- `_data/fetch_profiles/moj.json` و`docs/fetch/moj.md`: استراتيجية `html-listing` على بوابة التعاميم `https://www.moj.gov.sa:444/` (339 تعميمًا) بترويسة `User-Agent: Mozilla/5.0`، وروابط العرض `https://www.moj.gov.sa:444/TameemList.aspx?id=<ID>`.
- `_data/feeds.json`: لا يوجد أي مدخل لـ moj (6 خلاصات لجهات أخرى فقط). لا RSS/Atom ولا JSON API ولا SharePoint `_api` ولا `_next/data` ولا Strapi ولا search proxy للتعاميم. `sitemap.xml` → `sitemap0.xml` و`sitemap_mobile0.xml` (412 عنوانًا لكل منهما) يسردان `TameemPortal` فقط ولا يسردان أي تعميم.
- السكربتات: `common.py`, `inspect_websites.py`, `verify_site_profile.py`, `monitor.py`, `coverage_audit.py`, `probe_authorities.py`, `sync_originals.py`, `harvest_arbiter.py`, `watch_indexes.py`, `bawadir_probe.py`.
- لا يوجد `harvest_moj.py` مخصص؛ الجلب المباشر يمر عبر البروفايل و`common.fetch_page`، بينما `sync_originals.py` يجلب PDF رسميًا من `laws-gateway.moj.gov.sa` ويعيد نشره في `assets/`.
- المكوّنات المشتركة التي تخص moj: `arbiter` (5 تعاميم `moj-monthly-report-v91-001..006` في `_data/arbiter_items.json` و`_data/coverage.json`) و`rufof` (`_data/watch_state.json` → `rufof.moj.count=339`، `keys=338`). لقطة بوادر (`_data/bawadir_window.json`) لا تحوي أي عنصر `regulator=moj`، وتغطية `auth:moj` يدوية، لذلك لم يُدرج مكوّن bawadir (تدقيقه المستقل `bawadir` يغطي المجمّع).

التحقق الحي جرى بـ `curl` و`python3` في 2026-12-26، وتحقّق `verify_site_profile.py --id moj --live` من البروفايل (HTTP 200، 1,029,568 بايت، `tls_insecure=false`).

## Robots.txt

|Host|robots.txt|النتيجة وفق RFC 9309|
|---|---|---|
|`www.moj.gov.sa`|HTTP 200 `text/plain` 62 بايت: `User-agent: *` + `Sitemap: https://www.moj.gov.sa/sitemap.xml`|لا Allow/Disallow ولا Crawl-delay؛ جميع المسارات المستخدمة مسموحة ضمنيًا (`/ar/`, `/ar/Pages/default.aspx`, `/TameemPortal/Pages/default.aspx`, `/ar/MediaCenter/Announcements/Pages/default.aspx`, `sitemap*.xml`).|
|`www.moj.gov.sa:444`|HTTP 200 `text/html; charset=utf-8` 28,015 بايت — صفحة خطأ SharePoint: «نعتذر لهذا الخطأ … رقم الدعم 15491353309528591044»|لا توجيهات `User-agent/Allow/Disallow/Crawl-delay`؛ لا قاعدة مطابقة تمنع `/` أو `TameemList.aspx?id=...`، لذلك المسارات غير محظورة، لكن robots على الأصل :444 غير مهيأ ويعيد HTML.|
|`laws-gateway.moj.gov.sa`|HTTP 404 `application/json` 692 بايت — Apigee: «The Requested MOJ Service resource is not available»، `Service URL: /lawsreg/robots.txt`، `Virtual Host Alias: api.moj.gov.sa`، `ProxyName: LawsReg`|استجابة 4xx تعني لا robots.txt/لا قيود وفق RFC 9309؛ `api.moj.gov.sa/robots.txt` يعيد 404 JSON أيضًا؛ لا Crawl-delay.|

**الاستنتاج:** لا يوجد أي مسار مستخدم `Disallowed` ولا `Crawl-delay` معلن. الوكلاء المستخدمة (`common.UA` متصفح Chrome/122، و`Mozilla/5.0` في البروفايل، وChrome/120 في `sync_originals`, و`t3meem-archive/1.0` في `harvest_arbiter`) لا تطابق مجموعة بوت محددة على www لأن المجموعة الوحيدة `*`؛ المسارات المستخدمة كلها غير محظورة. TLS متحقق (`ssl_verify_result=0`) على المضيفات الثلاثة دون `-k`. مع ذلك `common.py` و`inspect_websites.py` و`verify_site_profile.py` لا تقرأ robots.txt ولا تطبق Crawl-delay برمجيًا.

## Terms of Service

تم العثور على صفحة شروط الاستخدام الرسمية (وليست الخصوصية فقط):

- العربية: <https://www.moj.gov.sa/ar/Ministry/Pages/TermsOfUse.aspx> — HTTP 200، 174,823 بايت، «سياسة الاستخدام و إخلاء المسؤولية»، آخر تعديل 20 جمادى الثانية 1448.
- الإنجليزية: <https://www.moj.gov.sa/English/Ministry/Pages/TermsofUse.aspx> — HTTP 200، 173,131 بايت، «Terms of Use and Disclaimer»، `Last Modified : 30 Nov 2026`.
- الخصوصية: <https://www.moj.gov.sa/ar/Ministry/Pages/PrivacyPolicy.aspx> — HTTP 200، 183,444 بايت، وتقر أن سياسة الخصوصية «جزءاً من شروط وأحكام استخدام الموقع الإلكتروني للوزارة».
- سياسة البيانات المفتوحة: <https://www.moj.gov.sa/ar/OpenData/Pages/OpenDataPolicy.aspx> — HTTP 200، 167,426 بايت.

أهم البنود الحرفية:

1. **الاستخدام الشخصي**: «هذه البوابة الإلكترونية لوزارة العدل … متاحة لاستخدامك الشخصي» / `is available for your personal use`.
2. **المادة 4 — حقوق الملكية / Copyright**: «لا يجوز لك بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو استنساخ أو إعادة طبع أو تحميل أو إعلان أو نقل أو توزيع أو العرض بصورة علنية أو تحرير أو إنشاء أعمال مشتقة من أي مواد أو محتويات من هذه البوابة للجمهور أو لأغراض تجارية، دون الحصول على الموافقة الخطية المسبقة من وزارة العدل بالمملكة العربية السعودية. ويمنع منعاً باتاً أي تعديل لأي من محتويات البوابة».
   الإنجليزية: «you may not sell, license, lease, modify, copy, reprint, download, advertise, transfer, distribute, publicly display, edit, or create derivatives of any material or content of this Portal for the public or for commercial purposes, without obtaining prior written approval from the Saudi Ministry of Justice. It is strictly forbidden to modify any of the Portal’s content.»
3. **الروابط**: «يمتنع عليك نقل أو نسخ أو إنشاء روابط إلكترونية ببوابة وزارة العدل أو أي من محتوياتها، أو عرض أي منها في إطار. يجب عليك تقديم طلب محدد، والحصول على موافقة وزارة العدل قبل إنشاء روابط إلكترونية لهذه البوابة» / «you may not transfer, copy, link or frame to the MoJ Portal or any of its contents. You must submit a specific request and obtain the MoJ's approval before linking or framing to this Portal».
4. **الإضرار/الحمل**: «استخدام أي وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لبوابة وزارة العدل. القيام بأي إجراء يفرض حملاً غير معقول أو كبير بصورة غير مناسبة على البنية التحتية لبوابة وزارة العدل».
5. **لا بند scraping صريح بالاسم**: الشروط لا تذكر robots/bots/data mining بعبارة صريحة، لكنها تقيد النسخ والتحميل والتوزيع العلني والربط وتفرض عدم الإضرار/الحمل غير المعقول.
6. **البيانات المفتوحة لا تشمل التعاميم**: السياسة تخص بيانات مفتوحة محددة (تقارير تفاعلية، كتاب إحصائي، مجلة عدلية، أحكام/سوابق) بصيغ `CSV, XLS, JSON, XML` وتشترط الإشارة للوزارة وعدم التعديل؛ لا تذكر التعاميم أو التقرير الشهري ولا تمنح ترخيصًا لها. صفحة حق الحصول على المعلومة تتطلب نموذج طلب رسمي ولا تصلح إذنًا للزحف.

## Findings

1. **جرد الـendpoints**: `https://www.moj.gov.sa:444/` (HTTP 200، 339 صفًا/رابط `TameemList.aspx?id=`, من 25921 إلى 38726، ~1,029,570 بايت مفكوك، عنوان «التعاميم»، حقوق محفوظة وزارة العدل ©2025)؛ `https://www.moj.gov.sa:444/TameemList.aspx?id=38726` وغيره يعيد نفس جدول القائمة الكامل 1,029,608 بايت؛ `www.moj.gov.sa/ar/` → `/ar/Pages/default.aspx`؛ `TameemPortal/Pages/default.aspx` يحوي `<iframe ... src="https://www.moj.gov.sa:444/">`؛ صفحة الإعلانات ليست مصدر تعاميم؛ `laws-gateway.moj.gov.sa/apis/legislations/v1/ExportDocument/pdf?Serial=ruEm3XmyZQySm6gWFMms8w` (PDF 731,095 بايت)؛ لا feeds/API JSON/SharePoint `_api`/Next.js/Strapi/search proxy.
2. **السلوك**: الجلب الرسمي مهذب نسبيًا: طلب واحد ~1MB يضم كل الـ339 تعميمًا، كاش 900s، `retries=1`، بلا CAPTCHA/login/paywall/WAF bypass، ومنفذ 444 عام ومضمن في iframe الرسمي. لكن `common.UA` متصفح مزيف Chrome/122 وترويسة البروفايل `Mozilla/5.0` غير وصفية، ولا يوجد فحص robots/Crawl-delay برمجيًا، و`insecure_fallback=True` في `common.fetch_page` قد يسقط إلى `curl -k` عند أخطاء TLS (لم يحدث حيًا؛ `tls_insecure=false`). `inspect_websites.py` يعمل بـ 12 خيطًا على كل الجهات و`probe_authorities.py` بـ 8، لكن الحمل على وزارة العدل منخفض.
3. **إعادة النشر العلني — مخالفة فعلية**: المستودع `https://github.com/a-alhusaini/t3meem` عام (`private=false`, `visibility=public`). `sync_originals.py` ينزّل PDF الرسمي من `laws-gateway` ويحفظه `assets/pdf/moj-monthly-report-91.pdf` (raw HTTP 200، 731,095 بايت) ويحفظ لقطة `assets/html/moj-monthly-report-91.html` (raw HTTP 200، 13,430 بايت). العناصر الخمسة `moj-monthly-report-v91-001..006` (13/ت/10038–10050) في `_data/circulars.json` تحمل `source` الرسمي وملاحظة التقرير الشهري رقم 91؛ الإسناد موجود، لكن شروط الوزارة تمنع النسخ/التحميل/التوزيع/العرض العلني دون موافقة خطية مسبقة وتشترط موافقة للربط، والإسناد لا يمنح ترخيصًا.
4. **endpoint غير موثّق**: `laws-gateway.moj.gov.sa` هو ProxyName=`LawsReg` على `api.moj.gov.sa` بلا صفحة شروط API/ترخيص منشورة؛ `sync_originals.py` يستخدم UA مزيف Chrome/120 ويستدعيه مباشرة.
5. **GLOBAL/SHARED — رفوف**: `watch_indexes.py` (يُشغّله `monitor.py` ضمن `ci.sh` يوميًا) يجلب فهرس وزارة العدل في رفوف آليًا ويخزن 339 عنوانًا/338 مفتاحًا في `_data/watch_state.json`. البند 6 من شروط رفوف (<https://rufof.com/الشروط-والأحكام>، آخر تحديث 2026/10/02) ينص: «يلتزم المستخدم بعدم: سحب المحتوى آليًا (Scraping) أو نسخه بالجملة بأي وسيلة، أو إعادة نشره أو بيعه، أو بناء خدمة منافسة عليه، أو استعماله في تدريب نماذج الذكاء الاصطناعي…». robots رفوف يسمح بمسار الجهة، لكن الشروط تمنع الحصاد الآلي. هذه مسألة مشتركة لا تُستخدم أساسًا لحكم `moj`.
6. **GLOBAL/SHARED — arbiter**: moj يظهر في `_data/arbiter_items.json` و`_data/coverage.json` (5 تعاميم). `law.arbiter.sa/robots.txt` يسمح `/circulars` و`/circular/{slug}` بلا Crawl-delay؛ `/terms` يعيد 404؛ `disclaimer/privacy/about` لا تمنع scraping صراحة. مخاطر arbiter المشتركة (8 خيوط/~195 صفحة، UA مزيف في `sync_originals`) تُسجل ضمن تدقيقه المستقل ولا تُستخدم أساسًا للحكم.

## Verdict

**`noncompliant`** — وفق معايير التصنيف: يوجد منع صريح في شروط الاستخدام الرسمية على نسخ/تحميل/إعادة نشر/توزيع/عرض محتوى وزارة العدل علنًا دون موافقة خطية مسبقة (المادة 4)، والأرشيف العام في t3meem يعيد نشر PDF كامل رسمي ولقطة HTML علنًا (HTTP 200 من GitHub public)، مع اشتراط موافقة مسبقة للربط. لا يوجد مسار محظور في robots.txt ولا Crawl-delay ولا بند scraping صريح، لكن ذلك لا يرفع الحكم إلى conditional لأن إعادة النشر العلنية الفعلية تخالف البند الصريح. المخالفة المشتركة في رفوف (GLOBAL/SHARED) لا تُستخدم أساسًا للحكم.

## Required changes / Mitigations

**مطلوب:**
1. إزالة `assets/pdf/moj-monthly-report-91.pdf` و`assets/html/moj-monthly-report-91.html` من المستودع العام/الموقع (ومن تاريخ git إن لزم) أو الحصول على موافقة خطية مسبقة صريحة من وزارة العدل تسمح بالنسخ/التحميل/التوزيع/العرض العلني وفق المادة 4. استبدل العناصر ببيانات وصفية مختصرة ورابط المصدر الرسمي بعد الموافقة.
2. الامتثال لقسم الروابط: لا تُدرج روابط/إطارات إلى البوابة أو محتوياتها إلا بعد «تقديم طلب محدد والحصول على موافقة وزارة العدل»؛ وثّق الموافقة الكتابية في المستودع أو أزل الروابط حتى الحصول عليها.
3. أوقف استخدام `laws-gateway.../ExportDocument/pdf` ما لم يكن موثقًا/مصرحًا به؛ لا توجد شروط API أو ترخيص بيانات مفتوحة له.
4. استبدل UA المزيف في `common.py`/البروفايل/`sync_originals.py` بوكيل وصفي مثل `t3meem-archive/1.0 (+URL/contact)`، وأضف فحص robots وفق RFC 9309 واحترام Crawl-delay برمجيًا، وعطّل `insecure_fallback` (`curl -k`) أو اجعله صريحًا بعد تسجيل الخطأ.
5. GLOBAL/SHARED (لا يغيّر أساس حكم moj): أوقف `watch_indexes.py` عن جلب رفوف في `monitor.py`/`ci.sh` أو احصل على إذن كتابي من رفوف؛ أزل/احصر خط الأساس والعناوين المشتقة من رفوف في المخرجات العامة.
6. GLOBAL/SHARED: راجع `harvest_arbiter.py`/`sync_originals.py` في تدقيق arbiter المستقل وقلّل التوازي/احترم robots/لا تُعد نشر ملفات الوزارة من خلاله.
7. أعد التدقيق عند أي تغيير في الشروط أو robots أو عند الحصول على إذن/ترخيص.

**تخفيفات قائمة:** المسارات المستخدمة مسموحة في robots ولا Crawl-delay؛ TLS متحقق بلا `-k`؛ الجلب المباشر طلب واحد مخزّن مؤقتًا؛ لا CAPTCHA/login/paywall/WAF bypass ولا endpoints داخلية مخفية؛ الإسناد ورابط المصدر موجودان في كل عنصر، لكنهما لا يعالجان منع إعادة النشر العلني.

## Evidence quotes

- **robots.txt (www):** `User-agent: *` ثم `Sitemap: https://www.moj.gov.sa/sitemap.xml` — HTTP 200 `text/plain` 62 بايت، بلا Disallow/Crawl-delay.
- **robots.txt (:444):** HTTP 200 `text/html; charset=utf-8` 28,015 بايت — «المملكة العربية السعودية - وزارة العدل … نعتذر لهذا الخطأ … رقم الدعم 15491353309528591044»؛ لا توجيهات robots.
- **robots.txt (laws-gateway):** HTTP 404 `application/json` 692 بايت — `{"Error":"The Requested MOJ Service resource is not available","Service URL":"/lawsreg/robots.txt","Virtual Host Alias":"api.moj.gov.sa","ProxyName":"LawsReg"}`.
- **شروط الاستخدام — المادة 4:** «لا يجوز لك بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو استنساخ أو إعادة طبع أو تحميل أو إعلان أو نقل أو توزيع أو العرض بصورة علنية أو تحرير أو إنشاء أعمال مشتقة من أي مواد أو محتويات من هذه البوابة للجمهور أو لأغراض تجارية، دون الحصول على الموافقة الخطية المسبقة من وزارة العدل بالمملكة العربية السعودية. ويمنع منعاً باتاً أي تعديل لأي من محتويات البوابة.»
- **شروط الاستخدام — الروابط:** «يمتنع عليك نقل أو نسخ أو إنشاء روابط إلكترونية ببوابة وزارة العدل أو أي من محتوياتها، أو عرض أي منها في إطار. يجب عليك تقديم طلب محدد، والحصول على موافقة وزارة العدل قبل إنشاء روابط إلكترونية لهذه البوابة».
- **Terms of Use (EN):** «you may not sell, license, lease, modify, copy, reprint, download, advertise, transfer, distribute, publicly display, edit, or create derivatives of any material or content of this Portal for the public or for commercial purposes, without obtaining prior written approval from the Saudi Ministry of Justice.»
- **سياسة الخصوصية:** «تعتبر سياسة الخصوصية الموضحة أدناه جزءاً من شروط وأحكام استخدام الموقع الإلكتروني للوزارة».
- **البيانات المفتوحة:** «يجب الإشارة لوزارة العدل عند استخدام بياناتها في قسم المراجع … عند استخدام بيانات وزارة العدل لابد من الحفاظ عليها بعدم تعديلها» (لا تشمل التعاميم/التقرير الشهري).
- **البوابة :444:** HTTP 200، عنوان «التعاميم»، 339 صف `Label_TameemID` (25921..38726)، حقوق «All Rights Reserved. Ministry of Justice ,Saudi Arabia ©2025»؛ `verify_site_profile.py --live`: `proven=true`, `bytes=1,029,568`, `tls_insecure=false`.
- **PDF الرسمي وإعادة النشر:** `laws-gateway...ExportDocument/pdf?...` أعاد HTTP 200 `application/pdf` 731,095 بايت؛ `raw.githubusercontent.com/.../assets/pdf/moj-monthly-report-91.pdf` HTTP 200 731,095 بايت؛ `.../assets/html/moj-monthly-report-91.html` HTTP 200 13,430 بايت؛ GitHub API `private=false, visibility=public`.
- **شروط رفوف (GLOBAL/SHARED):** «يلتزم المستخدم بعدم: سحب المحتوى آليًا (Scraping) أو نسخه بالجملة بأي وسيلة، أو إعادة نشره أو بيعه، أو بناء خدمة منافسة عليه، أو استعماله في تدريب نماذج الذكاء الاصطناعي…».

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id moj
```
