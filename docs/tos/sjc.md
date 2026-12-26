# تدقيق شروط الاستخدام وروبوتات الموقع — sjc (المجلس الأعلى للقضاء)

**المعرّف:** `sjc` — **الجهة:** المجلس الأعلى للقضاء (SJC) — **تاريخ التدقيق:** 2026-12-26 — **الحكم:** `conditional`

## Approach

فُحصت الجهة `sjc` (method=manual، listing=https://www.scj.gov.sa/، bawadir_id=sjc) عبر فحص حي بـ curl/Python في 2026-12-26، وشمل:
`_data/fetch_profiles/sjc.json`، `docs/fetch/sjc.md`، مدخل `_data/authorities.json`، `_data/feeds.json`، `_data/inspection_state.json`، `_data/authority_probe.json`، `_data/bawadir_window.json`، `_data/sweep_log.json`، `_data/coverage.json`، وكل السكربتات التي تلمس الموقع: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، `probe_authorities.py`، و`bawadir_probe.py` (مكوّن مجمّع مشترك فقط). لا يوجد سكربت SJC مخصص ولا مدخل لـ sjc في `_data/feeds.json` ولا مجلد `assets/` في المستودع.

**جرد الـendpoints الحية المستخدمة** (المضيف الرسمي الوحيد للجلب `www.scj.gov.sa`؛ apex `scj.gov.sa` نفس IP 5.149.133.152 ويعيد نفس 404 لـ robots، وhttp يحوّل 302 إلى https):
- `fetch_urls` المستخدمة فعليًا في الجلب الآلي (4 طلبات GET عبر `common.fetch_page`): `https://www.scj.gov.sa/` (200، 105,351 بايت)، `https://www.scj.gov.sa/home/newsarchive` (200، 48,759)، `https://www.scj.gov.sa/Home/NewsArchiveShowMore?dateFrom=&dateTo=&currentPage=2` (200، 48,153)، `https://www.scj.gov.sa/home/faq` (200، 41,060).
- روابط موثقة في البروفايل/`discovered` (ليست ضمن `fetch_urls` ولا يجلبها أي سكربت تلقائيًا): `/home/newsdetails/<guid>` (عينة 200، 34,011 بايت)، `/home/informationdesc` (302 → `/Resources/65ce63ef-4602-4404-8de2-a6a7e55c52eb.pdf`؛ 200 `application/pdf` 2,342,295 بايت «تشكيل المحاكم»)، `/ArchivingFile/ViewFile/<id>` (عينة 404، 1,691 بايت)، `/eservices/transcripts` (200، 175,207 بايت)، `/home/correspondance` (نموذج مع CAPTCHA)، `/home/login`.
- نقطة AJAX موثقة في نص البروفايل و`docs/fetch/sjc.md` فقط: `POST https://www.scj.gov.sa/Home/GetNewsList` بالجسم `categoryId=1|2|3` (حيًا POST → 200، 10,814 بايت HTML؛ GET → 200، 247 بايت صفحة F5 «Request Rejected»). لا ينفذها أي سكربت في المستودع. الصفحة الرئيسية تشير أيضًا إلى `/Home/GetCourtsStats` (200 `application/json` 105 بايت) و`/Home/WelcomeMessage` لكنها غير مستخدمة.
- صفحات السياسات في تذييل الرئيسية: `/home/policypage?name=PrivacyPolicy` (200، 25,623)، `?name=ContentPolicy` (200، 22,712)، `?name=SafeUsePolicy` (200، 20,684)؛ أسماء `TermsOfUse`/`TermsAndConditions`/`Terms`/`UsePolicy`/`Disclaimer`/`Copyright`/`Policy` كلها HTTP 500 (System.InvalidOperationException على `PolicyPageModel`).
- غير موجود: `robots.txt` 404، `sitemap.xml` 404، `sitemap_index.xml` 404، `feed` 404، `rss.xml` 404، `api` 404. لا RSS/Atom ولا sitemap ولا JSON API ولا SharePoint `_api` ولا `_next/data` ولا Strapi ولا search proxy ولا PDF يستخدمه سكربت.

## Robots.txt

- **https://www.scj.gov.sa/robots.txt**: HTTP/1.1 **404 Not Found** بجسم فارغ 0 بايت (Server-Timing/Set-Cookie من F5، Strict-Transport-Security).
- **https://scj.gov.sa/robots.txt**: HTTP **404** 0 بايت. **http://www.scj.gov.sa/robots.txt**: HTTP **302** إلى https ثم 404.
- جُرّب بوكيل Chrome/122 (`common.UA`) وبوكيل `t3meem-audit/1.0`؛ النتيجة 404 في الحالتين.
- وفق RFC 9309 §2.3.1.3 فإن استجابة 4xx تعني تعذّر الوصول إلى robots.txt وغياب أي قواعد `Allow`/`Disallow`/`Crawl-delay`؛ لذلك **لا يوجد أي مسار Disallowed** بين المسارات المستخدمة (`/`، `/home/newsarchive`، `/Home/NewsArchiveShowMore?...`، `/home/faq`) أو الموثقة (`/home/policypage`، `/home/newsdetails`، `/home/informationdesc`، `/Resources/*.pdf`، `/eservices/transcripts`، `/ArchivingFile/ViewFile`). **لا يوجد Crawl-delay**.
- مع ذلك: `common.py` وأي سكربت آخر **لا يقرآن robots.txt برمجيًا** (بحث نصي شامل لا يجد `robots`/`Crawl-delay` خارج `verify_tos_profile.py`).

## Terms of Service

- **سياسة المحتوى** `https://www.scj.gov.sa/home/policypage?name=ContentPolicy` (HTTP 200، 22,712 بايت):
  - «إن جميع المواد المنشورة على الموقع الإلكتروني للمجلس الأعلى للقضاء تخضع لحقوق الملكية الفكرية للمجلس».
  - «يمنع منعا باتًا إجراء تعديل لأي من محتويات الموقع الإلكتروني للمجلس، كما أن المواد والمحتويات والصور في هذا الموقع محمية بموجب حقوق النشر، ولا يجوز للمستخدم استنساخها أو استغلالها أو إنشاء أعمال مشتقة منها بأي طريقة كانت لأغراض تجارية دون الحصول على الموافقة الخطية المسبقة من المجلس».
  - «إن كل المواد والمعلومات والمحتويات والصور المتوفرة على الموقع الإلكتروني للمجلس توعويّة وغير هادفة للربح، فيسمح فقط للمستخدم الشخصي بالاستفادة من محتوى الموقع وأية معلومات أو صور أو محتويات منشورة عليه، مع ضرورة الإشارة إلى أن موقع المجلس الأعلى للقضاء هو مصدر ذلك المحتوى وتلك المعلومات والصور والمواد».
- **سياسة الاستخدام الآمن** `https://www.scj.gov.sa/home/policypage?name=SafeUsePolicy` (HTTP 200، 20,684 بايت):
  - «جميع المعلومات المقدمة على هذا الموقع الإلكتروني مملوكة ومحدثة من قبل المجلس الأعلى للقضاء، ويخضع دخولك أو استخدامك لهذا الموقع لبنود وشروط الاستخدام وللأنظمة المتبعة في المملكة العربية السعودية، وكذلك يعد وصولك إلى هذا الموقع موافقة دون قيد أو شرط على بنود وشروط الاستخدام».
  - تحت «شروط الاستخدام»: «استخدام أي وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح»، «القيام بأي إجراء يفرض حملًا غير معقول أو كبير بصورة غير مناسبة على البنية التحتية للموقع الإلكتروني للمجلس الأعلى للقضاء»، «كل ما يعد مخالفة لنظام مكافحة الجرائم المعلوماتية أو أي نظام آخر ذي علاقة في المملكة».
- **سياسة الخصوصية** `https://www.scj.gov.sa/home/policypage?name=PrivacyPolicy` (HTTP 200، 25,623 بايت): بيانات شخصية (كوكيز/IP/سجلات زيارة)، «بمجرد دخول المستخدم للموقع الإلكتروني للمجلس الأعلى للقضاء، فإن هذا يعني قبولًا وموافقةً منه على ما ورد في هذه السياسة»؛ لا تمنع الحصد ولا تمنح ترخيص إعادة نشر.
- **لا يوجد منع صريح** لـ scraping/crawling/bots/automated access بالاسم، ولا صفحة شروط API أو بيانات مفتوحة على الموقع. التذييل: «جميع الحقوق محفوظة | المجلس الأعلى للقضاء | 2026».

## Findings

1. **robots.txt:** 404 بلا قواعد (RFC 9309 4xx = unavailable)؛ لا مسار Disallowed ولا Crawl-delay. لا يوجد كود برمجي لقراءة robots.
2. **سلوك السكربتات:** `common.UA` = `Mozilla/5.0 (Windows NT 10.0; Win64; x64) ... Chrome/122` (متصفح مزيف) مع `BROWSER_HEADERS` محاكية، والبروفايل `headers=[]`. `common.fetch_page` يستخدم كاش 900s وretries=1 وtimeout=35 و`insecure_fallback=True` (يسقط إلى `curl -k` عند أخطاء TLS `SSL_RCS`)؛ الاختبار الحي أعاد `tls_insecure=false` و`ssl_verify_result=0` لكل المصادر الأربعة فلم يُستخدم `-k`. لا CAPTCHA/login/paywall/WAF bypass ولا ترويسات سرية؛ `POST /Home/GetNewsList` غير منفّذ في أي سكربت. `inspect_websites.py` بـ `ThreadPoolExecutor(12)` على مستوى الجهات (طلبات SJC الأربعة متسلسلة)، و`probe_authorities.py` بـ8 خيوط لطلب واحد لـ SJC؛ لا حد معدل لكل مضيف لكن الحجم الحالي ضئيل.
3. **Endpoint داخلي غير موثّق:** `/Home/GetNewsList` (يتطلب POST ويرفض GET برسالة F5) و`/Home/NewsArchiveShowMore` موثقان كنقطة Ajax داخلية في البروفايل/docs فقط ولا ينفذهما أي سكربت؛ استخدامهما آليًا مستقبلًا يحتاج حذرًا ومراجعة.
4. **حقوق النشر/إعادة النشر:** لا يوجد حاليًا أي محتوى SJC معاد نشره أو محفوظ محليًا؛ لا مجلد `assets/`، ولا ذكر لـ sjc/scj.gov.sa في `_data/circulars.json` أو `_data/manual_items.json` أو `_data/feeds.json` أو `_data/arbiter_items.json`، و`_data/coverage.json` يسجل `auth:sjc` candidates=1 excluded=1 archived=0 gaps=0 («لا تعاميم داخل النافذة»). البروفايل و`docs/fetch/sjc.md` وinspection_state/authority_probe يعرضون روابط وصفية فقط. سياسة المحتوى تقصر الاستفادة على المستخدم الشخصي وتشترط الإشارة إلى المجلس كمصدر وتمنع الاستنساخ/الأعمال المشتقة للتجارة دون موافقة خطية؛ أي حفظ مستقبلي لـ PDF/HTML/صور في `assets/` أو نشر نص كامل سيرفع المخاطرة إلى غير ممتثل.
5. **بوادر (GLOBAL/SHARED):** SJC يظهر ضمن 78 جهة في نطاق مقارنة بوادر (`bawadir_id=sjc`، `bawadir_probe.py` يجلب `/en/regulators/sjc?...`)، لكن `_data/bawadir_window.json` بلا أي عنصر لـ sjc (0 من 1,478). `bawadir_probe.py` يخالف البند 8(b) من شروط بوادر (`scrape, crawl, or use any robot or automated means to access the Service`) والبند 8(a) باللقطة — مسألة **GLOBAL/SHARED** مسجلة في تدقيق `bawadir` ولا تُستخدم لتحديد حكم `sjc` لأن `sjc` ليس arbiter/bawadir/rufof وللجهة فاحص رسمي مباشر (البروفايل) وليس اعتمادًا حصريًا على المجمّع.
6. **الحالة المحفوظة:** `_data/inspection_state.json` (sjc، 2026-12-22، status=ok، HTTP 200، 105,812 بايت، صفحتا `/` و`/home/newsarchive`، tls_insecure=false، feeds=[]، new=[])، `_data/authority_probe.json` (ok=true، 200، 105,812، capability=direct-html، feeds=[])، `_data/sweep_log.json` («فُحص عبر لقطة بوادر (78 جهة): لا إصدارات لهذه الجهة داخل النافذة») متسقة مع الفحص الحي.

## Verdict

**`conditional`** — لا يوجد مسار مستخدم محظور في robots.txt (404، بلا قواعد)، ولا بند صريح في السياسات يمنع الزحف/الحصد الآلي بالاسم، ولا يوجد محتوى SJC معاد نشره علنًا في الأرشيف الحالي (0 عناصر في `circulars.json`/`manual_items.json`، لا `assets/`). لكن المخاطر قائمة وقابلة للمعالجة: `common.UA` متصفح مزيف، لا قراءة برمجية لـ robots.txt، `insecure_fallback` (`curl -k`) موجود في الطبقة المشتركة (لم يُستخدم حيًا لأن TLS متحقق)، توثيق نقطة POST داخلية غير موثقة `/Home/GetNewsList`، وسياسات الموقع تقصر الاستفادة على المستخدم الشخصي وتشترط الإسناد وتحظر الاستنساخ/الاستغلال التجاري/الأعمال المشتقة دون إذن خطي مسبق. لهذا لا يصح `compliant`، ولا يوجد سبب لـ `noncompliant` الآن ما دام لا إعادة نشر فعلية ولا مسار Disallowed ولا منع صريح للبوتات.

## Required changes / Mitigations

**Required changes:**
- إضافة قراءة `robots.txt` برمجيًا وتطبيق RFC 9309 (longest-match + Crawl-delay إن ظهر لاحقًا) في `common.fetch_page` أو مستدعيه (`inspect_websites.py`، `verify_site_profile.py`، `probe_authorities.py`).
- استبدال `common.UA` المزيف (Chrome/122) و`BROWSER_HEADERS` بوكيل وصفي مثل `t3meem-archive/1.0 (+repo URL/contact)`.
- تعطيل `insecure_fallback` (`curl -k`) لهذا الموقع أو افتراضيًا؛ TLS متحقق حيًا (`ssl_verify_result=0`).
- عدم حفظ أو نشر أي PDF/HTML/صور/نص كامل من SJC في `assets/` أو المستودع العام دون إذن خطي مسبق؛ الاكتفاء بالبيانات الوصفية والروابط إلى المصدر الرسمي مع الإشارة الصريحة إلى «المجلس الأعلى للقضاء» كمصدر وفق سياسة المحتوى، وطلب موافقة قبل أي استخدام تجاري أو عمل مشتق.
- الحد من أي استخدام مستقبلي لـ `POST /Home/GetNewsList` و`/Home/NewsArchiveShowMore`: توثيقها كنقطة داخلية غير معلنة، وتفضيل الصفحات العلنية، وعدم تنفيذ POST آلي دون مراجعة شروط/إذن وبلا تجاوز F5/WAF.
- عدم الاعتماد على لقطة بوادر لمقارنة SJC والاكتفاء بالبروفايل الرسمي المباشر.

**Mitigations:**
- كل المسارات المستخدمة مسموحة (robots 404 بلا قواعد)، والموقع يعيد 200 لكل مصادر البروفايل عبر TLS متحقق دون `-k`.
- الأرشيف الحالي لا يعيد استضافة محتوى SJC أصلًا؛ الإبقاء على ذلك يبقي خطر حقوق النشر محتملًا لا نشطًا.
- الحجم الآلي ضئيل (4 GET للجهة + طلب probe واحد) مع كاش 900s وretries=1 ولا يوجد تجاوز CAPTCHA/login/paywall/WAF.
- إعادة فحص `robots.txt` دوريًا (قد يتغير من 404) وتطبيق أي قواعد جديدة، وإبقاء إسناد الجهة الرسمية في أي بيانات مستقبلية.

## Evidence quotes

- **robots.txt** (https://www.scj.gov.sa/robots.txt، HTTP 404، 0 بايت): `HTTP/1.1 404 Not Found` بلا أي نص قواعد؛ `https://scj.gov.sa/robots.txt` 404؛ `http://www.scj.gov.sa/robots.txt` 302 → https → 404. لا Disallow ولا Crawl-delay وفق RFC 9309 (4xx = unavailable).
- **سياسة المحتوى** (https://www.scj.gov.sa/home/policypage?name=ContentPolicy، HTTP 200، 22,712 بايت):
  «إن جميع المواد المنشورة على الموقع الإلكتروني للمجلس الأعلى للقضاء تخضع لحقوق الملكية الفكرية للمجلس…»؛ «يمنع منعا باتًا إجراء تعديل لأي من محتويات الموقع الإلكتروني للمجلس، كما أن المواد والمحتويات والصور في هذا الموقع محمية بموجب حقوق النشر، ولا يجوز للمستخدم استنساخها أو استغلالها أو إنشاء أعمال مشتقة منها بأي طريقة كانت لأغراض تجارية دون الحصول على الموافقة الخطية المسبقة من المجلس»؛ «إن كل المواد والمعلومات والمحتويات والصور المتوفرة على الموقع الإلكتروني للمجلس توعويّة وغير هادفة للربح، فيسمح فقط للمستخدم الشخصي بالاستفادة من محتوى الموقع وأية معلومات أو صور أو محتويات منشورة عليه، مع ضرورة الإشارة إلى أن موقع المجلس الأعلى للقضاء هو مصدر ذلك المحتوى وتلك المعلومات والصور والمواد».
- **سياسة الاستخدام الآمن** (https://www.scj.gov.sa/home/policypage?name=SafeUsePolicy، HTTP 200، 20,684 بايت):
  «جميع المعلومات المقدمة على هذا الموقع الإلكتروني مملوكة ومحدثة من قبل المجلس الأعلى للقضاء، ويخضع دخولك أو استخدامك لهذا الموقع لبنود وشروط الاستخدام وللأنظمة المتبعة في المملكة العربية السعودية، وكذلك يعد وصولك إلى هذا الموقع موافقة دون قيد أو شرط على بنود وشروط الاستخدام»؛ «استخدام أي وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح»؛ «القيام بأي إجراء يفرض حملًا غير معقول أو كبير بصورة غير مناسبة على البنية التحتية للموقع الإلكتروني للمجلس الأعلى للقضاء»؛ «كل ما يعد مخالفة لنظام مكافحة الجرائم المعلوماتية أو أي نظام آخر ذي علاقة في المملكة».
- **سياسة الخصوصية** (https://www.scj.gov.sa/home/policypage?name=PrivacyPolicy، HTTP 200، 25,623 بايت): «بمجرد دخول المستخدم للموقع الإلكتروني للمجلس الأعلى للقضاء، فإن هذا يعني قبولًا وموافقةً منه على ما ورد في هذه السياسة»؛ صفحة شروط مستقلة `?name=TermsOfUse` → HTTP 500 (`System.InvalidOperationException ... requires a model item of type 'SCJ.ExternalPortal.Web.Models.PolicyPageModel'`).
- **الصفحة الرئيسية والأرشيف** (https://www.scj.gov.sa/، HTTP 200، 107,438 بايت): تبويب التعاميم عنصر تجريبي واحد ورابط `/ArchivingFile/ViewFile/hGfow8MYEXTKqqwgvvK7Kw==` (HTTP 404، 1,691 بايت)؛ PDF واحد `/Resources/65ce63ef-4602-4404-8de2-a6a7e55c52eb.pdf` (HTTP 200 `application/pdf`، 2,342,295 بايت) يفتحه `/home/informationdesc` (302)؛ `/home/newsarchive` 200 (50,061)؛ `/Home/NewsArchiveShowMore?...currentPage=2` 200 (50,038)؛ `/home/faq` 200 (41,258)؛ `/eservices/transcripts` 200 (175,207).
- **GetNewsList** (https://www.scj.gov.sa/Home/GetNewsList): POST `categoryId=1` → HTTP 200 10,814 بايت بـ6 بطاقات newsdetails؛ GET → HTTP 200 247 بايت `<title>Request Rejected</title> The requested URL was rejected.` — نقطة AJAX داخلية غير موثقة لا يستدعيها أي سكربت.
- **بوادر** (https://bawadir.io/en/terms، HTTP 200): «8. Acceptable use — You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service» — مخالفة GLOBAL/SHARED لا تحدد حكم sjc.

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id sjc
```
