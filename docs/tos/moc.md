# ToS & robots audit — moc (وزارة الثقافة)

- **id:** `moc`
- **authority:** وزارة الثقافة
- **listing:** https://www.moc.gov.sa/
- **audited:** 2026-12-26
- **verdict:** **noncompliant** (مسار نتائج البحث `/Modules/Pages/Search-Results` المستخدم فعليًا في `fetch_urls` هو مورد `/modules/pages/search-results` المحظور في robots.txt، والخادم يطابق الحالة دون حساسية؛ إضافة إلى UA متصفح مزيف وبند حقوق ملكية يقيّد النسخ/إعادة النشر دون إذن)

## Approach

راجعنا `_data/fetch_profiles/moc.json`، `docs/fetch/moc.md`، مدخل `moc` في `_data/authorities.json`، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، `_data/feeds.json`، و`_data/bawadir_window.json` و`_data/arbiter_items.json` و`_data/watch_state.json` و`_data/circulars.json` و`_data/manual_items.json` و`_data/inspection_state.json` و`_data/authority_probe.json` و`_data/sweep_log.json`، وكذلك السكربتات المشتركة: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، `probe_authorities.py`. لم يُعدَّل أي سكربت أو بروفايل أو مصدر؛ كل الفحوص حية عبر curl/python.

**جرد المصادر الحية (المضيف الوحيد `www.moc.gov.sa`؛ و`moc.gov.sa` يعيد نفس robots والصفحة):**
- الإدراج: `https://www.moc.gov.sa/` — HTTP 200 `text/html` 281,938 bytes، TLS متحقق `ssl_verify_result=0` دون `-k`.
- `fetch_urls`:
  1. `https://www.moc.gov.sa/Modules/Pages/Newslist` — 200 `text/html` 179,198 bytes.
  2. `https://www.moc.gov.sa/Modules/Pages/About-the-Ministry/LawsAndRegulations` — 200 `text/html` 178,748 bytes.
  3. `https://www.moc.gov.sa/Modules/Pages/Search-Results?search=%D8%AA%D8%B9%D9%85%D9%8A%D9%85` — 200 `text/html` 163,749 bytes (المسار المحظور، انظر أدناه).
  4. `https://www.moc.gov.sa/sitemap.xml` — 200 `application/xml` 1,424,181 bytes، 2058 `<loc>` كلها على `www.moc.gov.sa` ولا تسرد PDF.
- صفحات التفاصيل في `discovered.circular_urls` (5 روابط `Newslist/...` و`LawsAndRegulations/...`) — عينات حية 200 (`buying art` 180,488 bytes، `Regulations Handicrafts` 165,348 bytes). و`/Modules/Pages/Sitemap` — 200، 184,350 bytes (اكتشفه `probe_authorities.py`).
- واجهتا JSON الرسميتان المستدعاتان من الموقع (POST): `https://www.moc.gov.sa/s-core/api/Search/GetAll` (200 `application/json` 53,920 bytes، `TotalItemsCount=195`؛ GET يعيد 405؛ HEAD حجبته WAF F5 «Request Rejected» 246 bytes) و`https://www.moc.gov.sa/s-core/api/LawAndRegulation/GetAll` (200 JSON 12,694 bytes، `TotalItemsCount=30`). كلتاهما تعملان مع UA «curl/8.0» وUA Chrome/122.
- مستكشف وغير مستخدم في fetch_urls/السكربتات: `POST /api/graphql` (200 JSON `{"data":{"__typename":"Query"}}`) و`/s-core/api/AwardsMediaCenter/GetAll` (حجب WAF حسب `discovered.notes`) و`/_next/data/<buildId>/...` (غير متاحة 500/404 حسب البروفايل).
- لا RSS/Atom: `/rss.xml`، `/feed`، `/ar/rss.xml`، `/en/rss.xml` كلها 404، ولا مدخل moc في `_data/feeds.json`.
- لا SharePoint `_api` ولا Strapi ولا search proxy ولا `_next/data` مستخدم. المضيفات الأخرى في تذييل الصفحة (open.data.gov.sa، sdaia.gov.sa، vision2030.gov.sa) روابط خارجية فقط وليست مصادر جلب.
- المجمّعات: لا يوجد moc/moc.gov.sa في `_data/bawadir_window.json` (1478 عنصرًا) ولا `_data/arbiter_items.json` ولا `_data/watch_state.json`، و`authorities.moc` بلا `bawadir_id`؛ لذلك لا مكوّنات aggregator ولا مسألة GLOBAL/SHARED.

## Robots.txt

`https://www.moc.gov.sa/robots.txt` → HTTP 200 `text/plain`، 111 bytes، `Last-Modified: Tue, 22 Sep 2026 05:52:52 GMT` (و`https://moc.gov.sa/robots.txt` يعيد نفس المحتوى):

```text
User-agent: *
Allow: /
Disallow: /modules/pages/search-results

Sitemap: https://www.moc.gov.sa/sitemap.xml
```

- **Crawl-delay:** لا يوجد (`null`). لا مجموعة UA خاصة؛ كلٌّ من `common.UA` (Chrome/122) و«curl/8.0» و`t3meem-archive/1.0` يطابق `User-agent: *`.
- **المسارات المسموحة وفق RFC 9309 longest-match:** `/`، `/Modules/Pages/Newslist`، `/Modules/Pages/About-the-Ministry/LawsAndRegulations`، `/sitemap.xml`، `/Modules/Pages/Sitemap`، صفحات التفاصيل الخمس، وواجهتا POST `/s-core/api/Search/GetAll` و`/s-core/api/LawAndRegulation/GetAll`، و`/api/graphql`. أطول قاعدة مطابقة لها `Allow: /` (طول 1) ولا تطابق `Disallow`.
- **المسار المحظور المستخدم فعليًا:** `https://www.moc.gov.sa/Modules/Pages/Search-Results?search=...` في `fetch_urls[2]`. robots يحظر `/modules/pages/search-results`. الجلب الحي أثبت أن الخادم غير حساس لحالة الأحرف: `/modules/pages/search-results` و`/Modules/Pages/Search-Results` و`/MODULES/PAGES/SEARCH-RESULTS` أعادت كلها HTTP 200 `text/html` بنفس الحجم 163,749 bytes ونفس العنوان `<title>الأعوام الثقافية</title>`؛ أي أن المورد واحد. ملاحظة RFC 9309 تنص على أن المطابقة SHOULD حساسة لحالة الأحرف، لكن التعامل المتحفظ مع مورد مطابق فعليًا على خادم غير حساس للحالة — والبروفايل نفسه يقر: «ملاحظة: robots.txt يحجب /modules/pages/search-results عن الزحف لكنها تعمل للقراءة البرمجية» — يوجب تصنيف الطلب Disallowed (Disallow أطول من Allow: /).
- `inspect_websites.py` يجلب كل `fetch_urls` (السطور 462–482 و534–545) بلا فحص robots، و`verify_site_profile.py --live` يجلب `sources[:6]` الأربعة (تحقق حي ناجح `[OK ] moc | http=200 ...` في 2026-12-26)؛ لذلك الطلب المحظور يتكرر آليًا عبر `monitor.py` و`ci.sh`.

## Terms of Service

الشروط الرسمية موجودة على `www.moc.gov.sa`:
- `https://www.moc.gov.sa/Modules/Pages/Terms-of-use` — HTTP 200، 209,299 bytes، «شروط الاستخدام / الشروط والأحكام» (الرابط الرسمي في التذييل).
- `https://www.moc.gov.sa/en/Modules/Pages/Terms-of-use` — HTTP 200، 194,461 bytes، «Terms of use».
- `https://www.moc.gov.sa/Modules/Pages/Privacy-Policy` — HTTP 200، 265,648 bytes، «سياسة الخصوصية» (يشير إليها تذييل «سياسة سهولة الوصول» أيضًا؛ تتضمن سياسة الوصول للمعلومات والخدمات).
- `https://www.moc.gov.sa/Modules/Pages/About-the-Ministry/OpenData` — HTTP 200، 195,361 bytes، «البيانات المفتوحة».
- مرشحات الفحص المسبق: صفحتا الابتعاث الثقافي (200، 210,763 و216,702 bytes) صفحتا خدمة وليستا شروطًا؛ `open.data.gov.sa/en/publishers/...` أعادت 244 bytes؛ صفحة استراتيجية `sdaia.gov.sa` فشلت TLS (curl 56) وهي خارج نطاق الموقع.

**النتائج:** لا يوجد نص صريح يمنع scraping/crawling/bots/data mining ولا شروط API منشورة. لكن:
- **الاستخدام الشخصي:** «هذا الموقع الإلكتروني ... متاح لاستخدامك الشخصي».
- **القيود:** تمنع «استخدام أية وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لبوابة الوزارة» و«القيام بأي إجراء يفرض حملاً غير معقول أو كبير أو بصورة غير مناسبة على البنية التحتية لبوابة الوزارة».
- **حقوق الملكية:** «فيسمح فقط للمستخدم الشخصي وغير الربحي بالاستفادة من محتوى الموقع ... مع ضرورة الإشارة إلى أن موقع وزارة الثقافة هو مصدر ذلك المحتوى» و«فلا يجوز بأي شكل من الأشكال بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو استنساخ أو إعادة طبع أو تحميل أو إعلان أو نقل أو توزيع أو العرض بصورة علنية أو تحرير أو إنشاء أعمال مشتقة من أي مواد أو محتويات من هذا الموقع للجمهور أو لأغراض تجارية دون الحصول على الموافقة الخطية المسبقة من موقع وزارة الثقافة» و«يمنع منعاً باتاً أي تعديل لأي من محتويات الموقع».
- **الخصوصية/سهولة الوصول:** «الامتناع عن أي فعل يؤثر على أداء القنوات الرقمية أو أمنها أو استمراريتها» و«احترام حقوق الملكية الفكرية للمحتوى المنشور وعدم استخدامه لأغراض تجارية دون تصريح».
- **البيانات المفتوحة:** إتاحة البيانات المفتوحة القابلة للقراءة الآلي (CSV، XLS، JSON، XML) وإعادة نشرها «مع مراعاة متطلبات الترخيص أو النسبة للمصدر»؛ هذه لا ترخص أخبار الوزارة أو تعاميمها.

## Findings

1. **مخالفة robots قائمة (أساس الحكم):** `fetch_urls[2]` هو `https://www.moc.gov.sa/Modules/Pages/Search-Results?search=...` وrobots.txt يحظر `/modules/pages/search-results`؛ الخادم يطابق الحالة دون حساسية والصفحة نفسها 163,749 bytes. البروفايل يقر بالحظر لكنه يجلبه «للقراءة البرمجية»، و`inspect_websites.py`/`verify_site_profile.py --live` يجلبانه آليًا بلا فحص robots.
2. **بقية المسارات مسموحة:** Newslist وLawsAndRegulations وsitemap.xml و`/Modules/Pages/Sitemap` وصفحات التفاصيل وواجهتا POST وGraphQL (غير المستخدم) تحت `Allow: /` ولا تطابق Disallow؛ لا Crawl-delay. sitemap.xml فيه 2058 رابطًا على المضيف نفسه ولا يسرد PDF.
3. **واجهات داخلية غير موثقة:** `/s-core/api/Search/GetAll` و`/s-core/api/LawAndRegulation/GetAll` مستدعيتان من JS الموقع وتعملان 200 بـ POST، لكنهما بلا شروط API منشورة؛ GET يعيد 405 وHEAD يحجب WAF. مسموحتان في robots لكن يلزم عدم توسيعهما أو تجاوز WAF. `/api/graphql` و`/s-core/api/AwardsMediaCenter/GetAll` مستكشفان فقط وغير مستخدمين.
4. **User-Agent مزيف:** `common.UA` = Chrome/122 والبروفايل `headers=[]` و`docs/fetch` يوصي بـ«User-Agent متصفح عادي». الفحص الحي أثبت أن UA الصريح `curl/8.0` و`t3meem-archive/1.0` و`Mozilla/5.0` تعمل 200 على الصفحات وواجهتي POST؛ فلا حاجة لانتحال متصفح.
5. **TLS:** التحقق الحي `http=200 ssl_verify_result=0` دون `-k`، لكن `inspection_state.moc` (2026-12-22) و`authority_probe` سجلا `tls_insecure=true` و`common.fetch_page` يحتفظ بـ `insecure_fallback=True` (سقوط صامت إلى `curl -k` عند أخطاء TLS).
6. **الوتيرة والسلوك:** منخفضة ومهذبة — مصادر قليلة + حتى صفحتين، كاش 900s، `retries=1`، timeout 20–35s، معالجة متسلسلة لكل جهة داخل thread pool 12 على مستوى الجهات، `EXCLUDE_EXT` يمنع PDF آليًا. لا تجاوز CAPTCHA/login/paywall/WAF ولا ترويسات خفية.
7. **إعادة النشر:** لا توجد حاليًا أي عناصر/أصول moc.gov.sa في `_data/circulars.json` أو `_data/manual_items.json` أو `assets` (0 نتائج)؛ الأرشيف link-only فعليًا. أي أرشفة كاملة لاحقة لـ PDF/HTML علنًا أو تجاريًا تخالف بند حقوق الملكية دون موافقة خطية مسبقة.
8. **لا مجمّعات:** لا ظهور لـ moc في bawadir/arbiter/rufof؛ لا مسألة GLOBAL/SHARED.

## Verdict

**noncompliant** — يوجد مسار مستخدم فعليًا ومحظور في robots.txt: `https://www.moc.gov.sa/Modules/Pages/Search-Results?search=...` هو نفس مورد `/modules/pages/search-results` المحظور الذي يحظره الموقع (الخادم غير حساس لحالة الأحرف، والبروفايل نفسه يقر بالحظر)، ويُجلب آليًا عبر `inspect_websites.py` و`verify_site_profile.py --live` بلا فحص robots. وفق قاعدة التصنيف، وجود مسار robots محظور مستخدم فعليًا يوجب `noncompliant`. إضافةً إلى ذلك: UA متصفح مزيف غير ضروري، غياب تطبيق robots/Crawl-delay برمجيًا، واجهتان داخليتان غير موثقتين، وبند حقوق ملكية يمنع النسخ/النشر العلني أو التجاري دون موافقة خطية مسبقة (الأرشيف حاليًا بلا إعادة نشر، لذا هذه مخاطر مشروطة وليست مخالفة إعادة توزيع قائمة).

## Required changes / Mitigations

**تغييرات مطلوبة:**
- إزالة `https://www.moc.gov.sa/Modules/Pages/Search-Results?search=...` من `fetch_urls` في `_data/fetch_profiles/moc.json` وتحديث `docs/fetch/moc.md`؛ عدم طلب `/modules/pages/search-results` بأي حالة أحرف والاكتفاء بـ Newslist وLawsAndRegulations وsitemap.xml وواجهتي POST.
- إضافة قراءة `robots.txt` وتخزينه مؤقتًا وتطبيق RFC 9309 longest-match (مع تعامل متحفظ مع حالة الأحرف/توحيد المسارات للمضيف غير الحساس للحالة) و`Crawl-delay` قبل الطلبات في `common.fetch_page` واستخدامه في `inspect_websites.py` و`verify_site_profile.py` و`probe_authorities.py`.
- استبدال `common.UA` المزيف (Chrome/122) بوكيل وصفي صادق مثل `t3meem-archive/1.0 (+contact)` وإزالة توصية «User-Agent متصفح عادي».
- جعل `insecure_fallback`/`curl -k` قرارًا صريحًا اختياريًا مسجلًا بدل السقوط الصامت، مع الإبقاء على التحقق الصارم (TLS الحالي ناجح دون `-k`).
- إبقاء الأرشيف link-only لوزارة الثقافة: لا إعادة نشر علنية/تجارية لملفات PDF أو لقطات HTML كاملة أو نصوص مستنسخة أو أعمال مشتقة دون موافقة خطية مسبقة؛ الاكتفاء بالبيانات الوصفية/المقتطف القصير ورابط المصدر الرسمي والإسناد الصريح لوزارة الثقافة، وعدم التعديل أو استخدام الشعارات/الصور، وعدم اعتبار ترخيص البيانات المفتوحة غطاءً للأخبار/التعاميم.
- اعتبار `/s-core/api/...` واجهات تطبيق داخلية غير موثقة بلا شروط API عامة: عدم توسيع الحمولات/الوتيرة أو تجاوز WAF، وتفضيل الصفحات الرسمية وsitemap.xml، وطلب إذن/قناة رسمية قبل حصد موسّع، وعدم استخدام GraphQL/AwardsMediaCenter غير النشطين.

**مخففات:**
- الحفاظ على الوتيرة المنخفضة (كاش 900s، `retries=1`، timeout 20–35s، معالجة متسلسلة، منع PDF آليًا).
- الإبقاء على TLS المتحقق دون `-k` ومراقبة `tls_insecure`.
- الإسناد الصريح لـ«وزارة الثقافة» ورابط المصدر الرسمي وعدم الإيحاء برعاية أو استخدام تجاري.
- مراجعة robots.txt (تحديث 2026-09-22) والشروط/الخصوصية/البيانات المفتوحة دوريًا وتسجيل الفحص في `_data/sweep_log.json` قبل أي توسيع.

## Evidence quotes

```text
# https://www.moc.gov.sa/robots.txt (HTTP 200, text/plain, 111 bytes; Last-Modified Tue, 22 Sep 2026 05:52:52 GMT)
User-agent: *
Allow: /
Disallow: /modules/pages/search-results

Sitemap: https://www.moc.gov.sa/sitemap.xml
# لا Crawl-delay؛ كل UA يطابق User-agent: *
```

```text
# https://www.moc.gov.sa/Modules/Pages/Search-Results?search=تعميم (HTTP 200 text/html 163,749 bytes)
# نفس الحجم والعنوان <title>الأعوام الثقافية</title> للمسارات:
#   /modules/pages/search-results?search=تعميم
#   /Modules/Pages/Search-Results?search=تعميم
#   /MODULES/PAGES/SEARCH-RESULTS?search=تعميم
# note البروفايل: «ملاحظة: robots.txt يحجب /modules/pages/search-results عن الزحف لكنها تعمل للقراءة البرمجية.»
```

```text
# https://www.moc.gov.sa/Modules/Pages/Terms-of-use (HTTP 200 HTML 209,299 bytes)
هذا الموقع الإلكتروني لوزارة الثقافة ... متاح لاستخدامك الشخصي ...
القيود: ... استخدام أية وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لبوابة الوزارة.
القيام بأي إجراء يفرض حملاً غير معقول أو كبير أو بصورة غير مناسبة على البنية التحتية لبوابة الوزارة.
حقوق الملكية: ... فيسمح فقط للمستخدم الشخصي وغير الربحي بالاستفادة من محتوى الموقع ... مع ضرورة الإشارة إلى أن موقع وزارة الثقافة هو مصدر ذلك المحتوى ... فلا يجوز بأي شكل من الأشكال بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو استنساخ أو إعادة طبع أو تحميل أو إعلان أو نقل أو توزيع أو العرض بصورة علنية أو تحرير أو إنشاء أعمال مشتقة من أي مواد أو محتويات من هذا الموقع للجمهور أو لأغراض تجارية دون الحصول على الموافقة الخطية المسبقة من موقع وزارة الثقافة ... ويمنع منعاً باتاً أي تعديل لأي من محتويات الموقع.
```

```text
# https://www.moc.gov.sa/en/Modules/Pages/Terms-of-use (HTTP 200 HTML 194,461 bytes)
This website, Ministry of Culture ... is available for your personal use.
Use any means, software or procedure to intercept or attempt to intercept the proper operation of Ministry of Culture website.
Perform any procedure applying unreasonable or improper overload to the infrastructure of Ministry of Culture website.
... only the personal and nonprofit use can benefit from the contents ... it shall be completely prohibited to sell, license, lease, modify, copy, duplicate, print, upload, advertise, distribute, publicly view or prepare any works derived from any materials or contents from this website to the public or use the same for commercial purposes without obtaining the prior written consent from the Ministry of Culture in the KSA.
```

```text
# https://www.moc.gov.sa/Modules/Pages/Privacy-Policy (HTTP 200 HTML 265,648 bytes)
الامتناع عن أي فعل يؤثر على أداء القنوات الرقمية أو أمنها أو استمراريتها.
احترام حقوق الملكية الفكرية للمحتوى المنشور وعدم استخدامه لأغراض تجارية دون تصريح.
```

```text
# https://www.moc.gov.sa/Modules/Pages/About-the-Ministry/OpenData (HTTP 200 HTML 195,361 bytes)
البيانات المفتوحة هي البيانات التي تُتاح للجميع دون قيود تُذكر، بحيث يمكن لأي فرد أو جهة استخدامها، إعادة نشرها، أو مشاركتها بحرية، مع مراعاة متطلبات الترخيص أو النسبة للمصدر ...
الصيغة المفتوحة وإمكانية القراءة آلياً ... CSV، XLS، JSON، وXML
```

```text
# POST https://www.moc.gov.sa/s-core/api/Search/GetAll (HTTP 200 application/json 53,920 bytes; curl/8.0 and Chrome/122 both 200)
{"TotalItemsCount":195,"AwardsMediaCenter":[...]}
# GET -> HTTP 405 {"Message":"The requested resource does not support http method 'GET'."}
# HEAD -> HTTP 200 text/html 246 bytes <title>Request Rejected</title> (F5 WAF)
```

```text
# POST https://www.moc.gov.sa/s-core/api/LawAndRegulation/GetAll (HTTP 200 application/json 12,694 bytes)
{"TotalItemsCount":30,"GetLawAndRegulation":[...]}
# POST https://www.moc.gov.sa/api/graphql -> 200 {"data":{"__typename":"Query"}} (غير مستخدم)
```

```text
# Live checks (2026-12-26, no -k, ssl_verify_result=0)
https://www.moc.gov.sa/                               200 text/html 281,938 bytes
https://www.moc.gov.sa/Modules/Pages/Newslist         200 text/html 179,198 bytes
.../LawsAndRegulations                                200 text/html 178,748 bytes
https://www.moc.gov.sa/sitemap.xml                    200 application/xml 1,424,181 bytes, 2058 <loc>
https://www.moc.gov.sa/rss.xml (و/feed و/ar/rss.xml و/en/rss.xml) 404
# لا عناصر moc.gov.sa في circulars.json/manual_items.json/assets؛ لا moc في bawadir/arbiter/watch.
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id moc
```
