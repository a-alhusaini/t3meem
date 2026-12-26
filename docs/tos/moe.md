# تدقيق شروط الاستخدام وrobots لجهة moe — وزارة التعليم

**الجهة:** وزارة التعليم (`moe`) — الموقع الرسمي <https://moe.gov.sa/> — تاريخ التدقيق: 2026-12-26  
**الحكم:** `conditional`

## Approach / المنهج
فُحص البروفايل `_data/fetch_profiles/moe.json`، وسجل `_data/authorities.json`، و`docs/fetch/moe.md`، و`_data/feeds.json`، وكل السكربتات التي تلمس الموقع: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، و`probe_authorities.py` (مع `_data/authority_probe.json` و`_data/inspection_state.json`). كما فُحصت بيانات التقارير/المجمّعات (`_data/arbiter_items.json`، `_data/bawadir_window.json`، و`watch_indexes.py`). نُفذت طلبات حية بـ `curl`/Python على `moe.gov.sa` و`www.moe.gov.sa` وعلى المرشحات المسبقة لصفحات الشروط، مع التحقق من DNS للمضيفين الآخرين.

**جرد المصادر المستخدمة فعليًا:**
- `https://moe.gov.sa/` (تحويل 302 إلى `/ar` ثم 200؛ يُستخدم في السجل/الفحص الصحي وfallback).
- `https://moe.gov.sa/ar/updates-and-media/updates` (قائمة الأخبار/الإعلانات في البروفايل، HTTP 200، 276,498 bytes، 219 رابطًا مستخرجًا).
- `https://moe.gov.sa/ar/updates-and-media/updates?q=%D8%AA%D8%B9%D9%85%D9%8A%D9%85` (بحث «تعميم»، HTTP 200، 250,394 bytes، 6 نتائج).
- `https://moe.gov.sa/sitemap.xml` (HTTP 200 application/xml، 1,365,567 bytes؛ 6,011 `<loc>` جميعها بمضيف `portal-new.moe.gov.sa`، منها 5,390 رابط تحديث فريدًا و5,048 `lastmod` و0 روابط PDF).
- صفحات العناصر `/ar/updates-and-media/updates/<slug>`، منها الست من البحث: `m-g-u`، `w-p-1443-1`، `s-a-1440-3`، `d1-sh`، `moe-books`، `medical-ansurance-` (كلها HTTP 200، 228–234 KB، ولا تحتوي PDF).
- صفحات الاكتشاف في `inspect_websites.py` (`follow=2`): الصفحة الرئيسية للبروفايل تنتج حيًا `/ar/ministry/about-ministry` وأحدث صفحة تحديث؛ وفي `inspection_state` السابق ظهرت أيضًا `/ar/business-and-investment/business-and-partners-portal`.
- لا توجد خلاصات RSS/Atom لـ moe في `_data/feeds.json`، ولا JSON/API، ولا SharePoint `_api`، ولا `_next/data`، ولا Strapi، ولا search proxy، ولا endpoint PDF مستخدم.
- المضيف `portal-new.moe.gov.sa` مذكور في `sitemap.xml` وفي `Sitemap` directive لكنه غير قابل للحل عبر DNS (`curl: (6) Could not resolve host`) ولا يُجلب؛ تُستخدم خريطة `moe.gov.sa` وتُعاد كتابة الأصل. المضيف `ienarch.t4edu.com` (نظام «عين الوثائق») مذكور في ملاحظات البروفايل فقط وغير قابل للحل DNS وغير مستخدم. `data.gov.sa`/`open.data.gov.sa`/`od.data.gov.sa` بوابات وطنية خارجية مرتبطة بصفحة البيانات المفتوحة وليست مصادر جلب.

## Robots.txt
`https://moe.gov.sa/robots.txt` أعاد **HTTP 200** بنوع `text/plain; charset=utf-8` وحجم **74 bytes**:

```
User-agent: *
Allow: /

Sitemap: http://portal-new.moe.gov.sa/sitemap.xml
```

- `https://www.moe.gov.sa/robots.txt` أعاد نفس المحتوى (200، 74 bytes).
- `https://portal-new.moe.gov.sa/robots.txt` غير قابل للوصول: `curl: (6) Could not resolve host: portal-new.moe.gov.sa`.
- **تقييم RFC 9309 longest-match:** لا توجد أي قاعدة `Disallow` ولا `Crawl-delay`. لكل من `common.UA` (`Mozilla/5.0 (Windows NT 10.0; Win64; x64) ... Chrome/122.0 Safari/537.36`) و`User-Agent: Mozilla/5.0` في البروفايل تطابق المجموعة `User-agent: *` والقاعدة الوحيدة `Allow: /` (طول 1)، لذا جميع المسارات المستخدمة على `moe.gov.sa` — `/`، `/ar/updates-and-media/updates`، `?q=تعميم`، `/sitemap.xml`، صفحات `/ar/updates-and-media/updates/<slug>`، وصفحات الاكتشاف — **مسموحة** ولا يوجد أي مسار مستخدم محظور. `Sitemap` directive ليس قاعدة منع، لكنه يشير لمضيف داخلي غير متاح.

## Terms of Service / شروط الاستخدام
صفحة الشروط الرسمية موجودة في تذييل الرئيسية: **<https://moe.gov.sa/ar/terms-and-conditions>** (HTTP 200، 278,452 bytes) ونسختها الإنجليزية **<https://moe.gov.sa/en/terms-and-conditions>** (200، 258,682 bytes). كما فُحصت **<https://moe.gov.sa/ar/privacy-policy>** (200، 249,566 bytes)، **<https://moe.gov.sa/en/privacy-policy>** (200)، **<https://moe.gov.sa/ar/cookie-policy>** (200، 234,734 bytes)، **<https://moe.gov.sa/ar/services/data-and-statistics-center/opendata>** (200، 280,768 bytes)، و**<https://moe.gov.sa/ar/contact-and-participation/e-participation/termsandconditions>** (200، 223,625 bytes).

**مقتطفات حرفية مهمة:**
- «ما تقدمه البوابة الإلكترونية لوزارة التعليم من خدمات ومعلومات ومواد ووظائف، يتم توفيرها لاستخدامكم الشخصي "كما هي" و "كما هي متاحة" دون أي إقرار أو وعود أو ضمانات من أي نوع.»
- «إن كل المواد والمعلومات والخدمات المتوفرة على البوابة الإلكترونية إرشادية تتعلق بالمجال العلمي وغير هادفة للربح.»
- General Terms: «… the following: Using the e-Portal to commit a crime … Using the e-Portal to upload/download any infectious and malicious material … Modifying, destroying, or removing any content on the e-Portal. Disabling/disconnecting the regular communication lines in any way and by whatever means. … Publishing any material conflicting with or infringing on others' intellectual property rights. Collecting or storing any personal information of other individuals.»
- «جميع الحقوق محفوظة لوزارة التعليم © 2026» (تذييل الصفحة الرئيسية).
- Open Data: «وقد تم اعتماد البيانات المفتوحة القابلة للاستخدام، كما يمكن للزوار إعادة استخدامها، وهي متوفرة على شكل ملفات (XML, XLS)» — وهي متعلقة بمجموعات البيانات الإحصائية على البوابة الوطنية `open.data.gov.sa` ولا ترخص محتوى الأخبار/الإعلانات/التعاميم.
- Privacy: «إن زيارتك لموقع وزارة التعليم واستخدامك للمنصات التابعة لها يعني اطلاعك وموافقتك على ما ورد في اشعار الخصوصية هذا…»؛ Cookie: «الصفحات العامة في هذه البوابة لا تنشئ ملفات ارتباط (Cookies).»

**الخلاصة البندية:** لا يوجد في الشروط أو الخصوصية أو الكوكيز أي بند صريح يمنع الحصد الآلي أو الزحف أو العناكب أو البوتات أو تعدين البيانات أو استخدام واجهات API (لم ترد كلمات scrap/crawl/spider/bot/data mining/automated ولا زحف/حصد/روبوت/بوت). توجد قيود عامة على الأفعال غير القانونية والفيروسات وتغيير/إتلاف/شطب المحتوى وتعطيل خطوط الاتصال وانتحال الشخصية ونشر الإعلانات وانتهاك الملكية الفكرية وجمع بيانات الآخرين. لا يوجد ترخيص صريح بإعادة نشر المحتوى، مع إشعار جميع الحقوق محفوظة ووصف المواد بأنها للاستخدام الشخصي وغير هادفة للربح.

**المرشحات المسبقة:** كل روابط moe.gov.sa المذكورة (القيادة والهيكل التنظيمي، مركز البيانات والإحصاء، مركز بحوث سياسات التعليم، عن الوزارة، حول الخدمات ومستوى الأداء، مكتبة الوثائق الموحدة/documentcenter) أعادت HTTP 200 لكنها صفحات تعريفية وليست شروط استخدام. `data.gov.sa` هو بنك البيانات الوطني الخارجي وليس شروط وزارة التعليم. المسارات `/terms` و`/privacy` و`/copyright` و`/disclaimer` و`/ar/terms` و`/ar/privacy` و`/ar/usage-policy` و`/ar/terms-of-use` و`/ar/copyright` و`/ar/disclaimer` أعادت 404. مسار سياسات البيانات المفتوحة الخارجي `od.data.gov.sa/ar/policies` أعاد صفحة WAF نصها «Request Rejected» بحجم 244 bytes.

## Findings / النتائج
1. **robots:** كل المسارات المستخدمة على `moe.gov.sa` مسموحة وفق RFC 9309 لكل من `common.UA` وUA البروفايل، ولا يوجد Crawl-delay ولا مسار Disallowed.
2. **UA:** البروفايل يرسل `User-Agent: Mozilla/5.0` وهو غير وصفي، و`common.py` يرسل UA متصفح Chrome 122 مزيّفًا؛ لا هوية `t3meem` ولا جهة اتصال.
3. **عدم فحص robots:** البروفايل و`inspect_websites.py` و`verify_site_profile.py` و`monitor.py` و`coverage_audit.py` لا تفحص `robots.txt` برمجيًا ولا تطبق `Crawl-delay`؛ السماح الحالي ناتج عن `Allow: /`.
4. **TLS/WAF:** `common.fetch_page` يتيح `insecure_fallback=True` (يعيد المحاولة بـ `curl -k` عند خطأ شهادة) لكنه لم يُستخدم مع moe؛ الطلب الحي تحقق TLS عاديًا (`ssl_verify_result=0`، `tls_insecure=false`)، ولا توجد ترويسات تجاوز WAF أو كسر CAPTCHA/تسجيل دخول. لا نقاط داخلية أو غير معلنة مستخدمة.
5. **المعدل والحجم:** 3 مصادر في البروفايل + حتى صفحتين مكتشفتين لكل دورة، كاش 900 ثانية، `retries=1` (محاولتان كحد أقصى)، تايم أوت 20–35 ثانية؛ `monitor.py` يستدعي `inspect_websites.py` بـ `threads=12` على مستوى جميع الجهات. لا يوجد اجتياز آلي للـ225 صفحة حاليًا، لكن أي اجتياز مستقبلي يحتاج تأخيرًا مهذبًا وحد معدل.
6. **حقوق النشر/إعادة النشر:** لا توجد أي سندات لـ moe في `_data/circulars.json` أو `_data/manual_items.json` أو `_data/arbiter_items.json`، ولا PDF/HTML معاد الاستضافة في المستودع. صفحات العناصر الست المفحوصة لا تحوي PDF. المخاطرة مستقبلية إذا أُعيد نشر نصوص/ملفات الوزارة كاملة رغم «جميع الحقوق محفوظة» و«للاستخدام الشخصي» و«غير هادفة للربح».
7. **روابط sitemap:** 6,011 رابطًا كلها بمضيف `portal-new.moe.gov.sa` غير القابل للحل؛ يجب تطبيعها إلى `https://moe.gov.sa` وترميز المسارات العربية، وتوجيه حقل `source` في أي سند مستقبلي إلى صفحة العنصر الرسمية لا إلى القائمة العامة.
8. **المجمّعات:** `arbiter_items.json` لا يذكر moe.gov.sa؛ `watch_indexes.py` (rufof) يغطي sama/ia/moj/momah/hrsd فقط؛ و`_data/bawadir_window.json` فيه 32 بندًا بمفتاح `regulator="moe"` لكن جميع مصادرها `moenergy.gov.sa` (وزارة الطاقة) وليست وزارة التعليم. لذلك لا تظهر وزارة التعليم في تغطية أي مجمّع ولا تُضاف مكوّنات arbiter/bawadir/rufof لهذه الجهة.

## Verdict / الحكم
**`conditional`** — لا يوجد خرق حالي لـ robots.txt (كل المسارات المستخدمة مسموحة) ولا بند تعاقدي صريح يمنع الحصد الآلي/الزحف، ولا إعادة نشر فعلية لمحتوى الوزارة في الأرشيف. لكن المخاطر قائمة وتحتاج معالجة/توثيقًا: UA مزيف/غير وصفي، غياب فحص robots/Crawl-delay برمجيًا، وجود `curl -k` احتياطي في `common.py`، واستخدام `portal-new.moe.gov.sa` غير القابل للحل في sitemap، إضافة إلى حذر حقوق النشر عند أي إعادة استضافة مستقبلية بسبب «جميع الحقوق محفوظة» ووصف المواد للاستخدام الشخصي وغير الهادف للربح.

## Required changes / Mitigations
**التغييرات المطلوبة:**
- استبدال `User-Agent: Mozilla/5.0` في البروفايل وChrome 122 المزيف في `common.py`/`probe_authorities.py` بوكيل وصفي مثل `t3meem-archive/1.0 (+contact)`.
- إضافة فحص برمجي لـ `robots.txt` يطبق RFC 9309 longest-match لكل مضيف ويحترم `Crawl-delay` ويمنع الطلبات المحظورة، مع كاش وتسجيل في `_data/sweep_log.json`.
- تقييد `insecure_fallback` في `common.py` بحيث لا يُسمح بـ `curl -k` إلا باستثناء موثق ومسجّل؛ `moe.gov.sa` لا يحتاجه.
- إضافة تأخير مهذب وحد معدل واضح عند أي اجتياز لصفحات `?page=` أو `sitemap.xml` أو صفحات العناصر، وتقليل `follow` أو جعله واعيًا بـ robots.
- عدم إعادة نشر نصوص/ملفات الوزارة كاملة علنًا دون إذن؛ الاكتفاء برابط المصدر الرسمي canonical والإسناد لوزارة التعليم، وإن لزم حفظ لقطة داخلية للتوثيق فتبقى غير منشورة أو بمقتطف مشروع مع إشعار الحقوق.
- تطبيع روابط sitemap والعناصر من `portal-new.moe.gov.sa` إلى `https://moe.gov.sa` وترميز المسارات العربية، وتوجيه `source` إلى صفحة العنصر الرسمية.

**مخففات مؤقتة:**
- الإبقاء على الحجم المنخفض الحالي (3 مصادر معلنة + صفحتان مكتشفتان كحد أقصى، كاش 900 ثانية، `retries=1`، تايم أوت 20–35 ثانية).
- حصر الجلب في HTML العلني وsitemap.xml فقط وعدم إضافة نقاط API داخلية أو تجاوز WAF/TLS/CAPTCHA/تسجيل دخول.
- مراجعة دورية لـ robots.txt وصفحات الشروط/الخصوصية/البيانات المفتوحة وتسجيل النتيجة في `sweep_log`.
- إبقاء الأرشيف الحالي بلا نسخ PDF/HTML معادة الاستضافة لـ moe.gov.sa مع إسناد المصدر الرسمي في أي بطاقة مستقبلية.

## Evidence quotes / الأدلة
- `https://moe.gov.sa/robots.txt` — HTTP 200، 74 bytes: `User-agent: *\nAllow: /\n\nSitemap: http://portal-new.moe.gov.sa/sitemap.xml`.
- `https://moe.gov.sa/ar/terms-and-conditions` — HTTP 200، 278,452 bytes: «ما تقدمه البوابة الإلكترونية لوزارة التعليم من خدمات ومعلومات ومواد ووظائف، يتم توفيرها لاستخدامكم الشخصي "كما هي" و "كما هي متاحة" دون أي إقرار أو وعود أو ضمانات من أي نوع.»
- نفس الصفحة: «إن كل المواد والمعلومات والخدمات المتوفرة على البوابة الإلكترونية إرشادية تتعلق بالمجال العلمي وغير هادفة للربح.»
- `https://moe.gov.sa/en/terms-and-conditions` — HTTP 200، 258,682 bytes: "The services, information, materials, and functions supplied by the Ministry of Education portal are provided for your personal use \"as it is\" and \"as available\" without any endorsement, promises, or guarantees of any kind." و"…only dedicated to educational purposes. They are not for profit."
- `https://moe.gov.sa/` — HTTP 200 (بعد 302 إلى `/ar`)، 500,202 bytes: «جميع الحقوق محفوظة لوزارة التعليم © 2026».
- `https://moe.gov.sa/ar/privacy-policy` — HTTP 200، 249,566 bytes: «إن زيارتك لموقع وزارة التعليم واستخدامك للمنصات التابعة لها يعني اطلاعك وموافقتك على ما ورد في اشعار الخصوصية هذا…».
- `https://moe.gov.sa/ar/cookie-policy` — HTTP 200، 234,734 bytes: «الصفحات العامة في هذه البوابة لا تنشئ ملفات ارتباط (Cookies).»
- `https://moe.gov.sa/ar/services/data-and-statistics-center/opendata` — HTTP 200، 280,768 bytes: «وقد تم اعتماد البيانات المفتوحة القابلة للاستخدام، كما يمكن للزوار إعادة استخدامها، وهي متوفرة على شكل ملفات (XML, XLS)».
- `https://moe.gov.sa/ar/updates-and-media/updates` — HTTP 200، 276,498 bytes، العنوان «الأخبار | وزارة التعليم»، 219 رابطًا.
- `https://moe.gov.sa/ar/updates-and-media/updates?q=%D8%AA%D8%B9%D9%85%D9%8A%D9%85` — HTTP 200، 250,394 bytes، 6 نتائج تعاميم.
- `https://moe.gov.sa/sitemap.xml` — HTTP 200، 1,365,567 bytes: `<loc>http://portal-new.moe.gov.sa/ar/updates-and-media/updates/m-t-1441-yt</loc>` (6,011 رابطًا بمضيف portal-new، 5,390 تحديثًا فريدًا، 5,048 lastmod).
- `https://moe.gov.sa/ar/updates-and-media/updates/m-g-u` — HTTP 200، 230,081 bytes: `og:url content="http://portal-new.moe.gov.sa/ar/updates-and-media/updates/m-g-u"`، بلا PDF؛ وكذلك بقية الصفحات الست.
- `https://moe.gov.sa/ar/ministry/leadership-and-organization` — HTTP 200، 245,552 bytes: «القيادة والهيكل التنظيمي | وزارة التعليم» (مرشح pre-scan ليس شروطًا).
- `https://moe.gov.sa/ar/ministry/about-ministry` — HTTP 200، 240,629 bytes: «عن الوزارة | وزارة التعليم» (ليس شروطًا).
- `https://moe.gov.sa/ar/reference-and-support/unified-document-library` — HTTP 200، 232,653 bytes: «مكتبة الوثائق الموحدة | وزارة التعليم» (ليس شروطًا؛ documentcenter أيضًا 200).
- `https://data.gov.sa/` — HTTP 200، 211,134 bytes: «الرئيسية | بنك البيانات الوطني» (بوابة خارجية).
- `https://od.data.gov.sa/ar/policies` — استجابة WAF بحجم 244 bytes: «Request Rejected».
- `https://portal-new.moe.gov.sa/robots.txt` — `curl: (6) Could not resolve host: portal-new.moe.gov.sa`.
- `https://ienarch.t4edu.com/` — `curl: (6) Could not resolve host: ienarch.t4edu.com`.
- `https://moe.gov.sa/terms` — HTTP 404 (وكذلك مسارات شروط/خصوصية بديلة عديدة أعادت 404).

## Proof command
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id moe
```
ولإثبات حي لجودة البروفايل (اختياري، تم تشغيله بنجاح `proven=true`):
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id moe --live
```
