# ToS & robots audit — mof (وزارة المالية)

- **id:** `mof`
- **authority:** وزارة المالية
- **listing:** https://www.mof.gov.sa/ar/announcements-and-circulars
- **audited:** 2026-12-26
- **verdict:** **conditional** (robots يسمح بكل المسارات، والشروط لا تمنع الحصد الآلي صراحةً، لكن توجد قيود حقوق/ربط و«استخدام غير مصرح به» يجب إدارتها؛ إضافة إلى UA مزيف وغياب فحص robots/Crawl-delay وسقوط TLS `-k` المحتمل، وخرق GLOBAL/SHARED لشروط bawadir.io)

## Approach

راجعنا `_data/fetch_profiles/mof.json` و`docs/fetch/mof.md` ومدخل `mof` في `_data/authorities.json` (`method=manual`، `notes`: «التعاميم المالية والمشتريات الحكومية + ما ينشر في أم القرى»)، و`_data/tos_profiles/_template.json`، و`docs/tos/README.md`، و`_data/feeds.json` (لا توجد خلاصة RSS/Atom لـ mof)، إضافةً إلى `_data/inspection_state.json` و`_data/sweep_log.json` و`_data/bawadir_window.json` و`_data/circulars.json` و`_data/manual_items.json` و`_data/arbiter_items.json` و`_data/watch_state.json`. وفحصنا السكربتات ذات الصلة: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، و`bawadir_probe.py` (لأن `regulator=mof` يظهر فعليًا في لقطته)، و`watch_indexes.py` (لم يظهر mof في وكالاته ولا في `watch_state.json`). لم يُعدَّل أي سكربت أو بروفايل، وكل الأدلة أدناه من طلبات حية بتاريخ 2026-12-26.

**جرد المصادر والمسارات الحية المستخدمة فعليًا (المضيف الوحيد للكشط المباشر: `www.mof.gov.sa`):**

- `https://www.mof.gov.sa/ar/announcements-and-circulars` — المصدر الرئيسي في البروفايل و`authorities.json`، HTTP 200 HTML (~448,296 بايت بعد فك الضغط) ويعرض «عرض 1 - 16 من 429» و16 بطاقة.
- الترقيم الموثق في البروفايل/`docs/fetch/mof.md`: `https://www.mof.gov.sa/ar/announcements-and-circulars?page_number_d6352673-e973-9779-9b3a-aab003ab87d9=N` حيث `N=1..27`؛ الصفحة 27 حيًّا HTTP 200 وتعرض «عرض 417 - 429 من 429». البروفايل لا يتضمن حلقة ترقيم في `fetch_urls` (يجلب الصفحة 1 فقط).
- `https://www.mof.gov.sa/ar/rules-and-regulation` — صفحة مكتشفة يجلبها `inspect_websites.py` (HTTP 200 HTML ~359,070 بايت بعد فك الضغط، عنوان «الأنظمة واللوائح»، 80 رابطًا). موثقة أيضًا في البروفايل مع مجلدات مكتبة Liferay (قرارات/مراسيم/تعليمات/تشريعات/تقارير/قواعد وإجراءات/أنظمة/أدلة).
- `https://www.mof.gov.sa/ar/new-tenders-procurement-low/orders-decisions-circulars` — موثقة في البروفايل؛ HTTP 200 وتعرض رابط تحميل `/documents/d/group-328541/govtendandproclow-24-rar`. الملف الحي `https://www.mof.gov.sa/documents/d/group-328541/govtendandproclow-24-rar` أعاد HTTP 200 `application/x-rar-compressed` بحجم 8,532,450 بايت (غير مجلوب آليًا؛ `EXCLUDE_EXT` يستبعد `.rar/.pdf`).
- `https://www.mof.gov.sa/w/saudi-ministry-of-finance-extends-deadline-for-submitting-bids-to-lease-mini-market-location` — صفحة `/w/` مكتشفة في `inspection_state.json`؛ الطلب الحي يحوّل إلى `https://www.mof.gov.sa/ar/w/...` ثم HTTP 200 (~345,704 بايت). البروفايل يذكر أيضًا أمثلة `/w/` أخرى و«تعميم بشأن إجراءات التعامل مع الشيكات القديمة والشيكات المفقودة» (2015/12/27).
- `https://www.mof.gov.sa/sitemap.xml` — موثق في البروفايل وrobots؛ HTTP 200 `text/xml` 9,006 بايت، فهرس بـ321 خريطة فرعية، وجلب أول خريطة فرعية أعاد HTTP 200 `text/xml` بجسم **0 بايت**؛ غير مستخدم كفهرس.
- **غير موجود/غير مستخدم:** `rss.xml` و`ar/rss.xml` و`rss` و`ar/feed` تعيد 404؛ `/api/jsonws` يعيد 200 HTML (512,120 بايت، صفحة Liferay) لكن السكربتات لا تستدعيه؛ `/o/headless-delivery/v1.0/` يعيد 404 `application/json` (62 بايت)؛ `/ar/copyright` و`/ar/copyright-notice` يعيدان 404؛ لا SharePoint `_api` ولا `_next/data` ولا Strapi ولا search proxies. صفحة `/ar/announcements-and-circulars` نفسها تعرض بطاقات `h3.general-card-title` وتاريخ `p[data-lfr-editable-id="general-card-date"]` ورابط `/w/<slug>`.
- **المجمّعات التي تغطي mof فعليًا (GLOBAL/SHARED):** `bawadir_probe.py` يجلب `https://bawadir.io/en/regulators` ثم `https://bawadir.io/en/regulators/mof?from=2026-09-21&to=2026-12-22&sort=newest` (HTTP 200 HTML 32,696 بايت، 8 مقالات)، و`_data/bawadir_window.json` يضم **8 عناصر `regulator=mof`** كلها `MOF · Press Release` مع روابط مصدر وصفية إلى `mof.gov.sa/en/MediaCenter/news/...`. لا تغطية لـ mof في rufof/`watch_indexes.py` (الوكالات: sama/ia/moj/momah/hrsd) ولا في `arbiter_items.json` (0 عنصر).
- **الأرشيف وإعادة النشر:** `_data/circulars.json` و`_data/manual_items.json` و`_data/arbiter_items.json` لا تحتوي أي عنصر مصدره `mof.gov.sa` (0 عنصر). العنصر `uqn-4002647` المنشور باسم «وزارة المالية» مصدره `https://www.uqn.gov.sa/decisions-and-regulations/4002647` ويخضع لتدقيق `uqn`. لا توجد إعادة استضافة حالية لـ PDF/HTML/لقطات من mof.gov.sa.
- `coverage_audit.py` لا يجلب `www.mof.gov.sa` مباشرة؛ يقرأ `_data/inspection_state.json` و`_data/bawadir_window.json` و`_data/sweep_log.json` فقط.

## Robots.txt

`https://www.mof.gov.sa/robots.txt` → **HTTP 200** `text/plain;charset=UTF-8` (67 bytes):

```text
User-Agent: *
Disallow:
Sitemap: https://mof.gov.sa:443/sitemap.xml
```

- `Disallow:` فارغ تحت `User-Agent: *` = السماح بكل المسارات؛ **لا يوجد `Crawl-delay`** ولا قاعدة تحظر أي مسار.
- `https://mof.gov.sa/robots.txt` يعيد التوجيه إلى `www.mof.gov.sa` ويعيد نفس الملف (200، 67 بايت).
- وفق RFC 9309 longest-match، كل المسارات المستخدمة تحت `User-agent: *` (وكلٌّ من `common.UA` وأي وكيل) **مسموحة**: `/ar/announcements-and-circulars`، `?page_number_d6352673-e973-9779-9b3a-aab003ab87d9=27`، `/ar/rules-and-regulation`، `/ar/new-tenders-procurement-low/orders-decisions-circulars`، `/w/...`، `/documents/d/group-328541/govtendandproclow-24-rar`، `/sitemap.xml`.
- **لا يوجد أي مسار مستخدم محظور**، و`crawl_delay_seconds = null`.
- الطلبات الحية: القائمة HTTP 200؛ الصفحة 27 HTTP 200 («عرض 417 - 429 من 429»)؛ `/ar/rules-and-regulation` HTTP 200؛ صفحة `/ar/new-tenders...` HTTP 200؛ `/w/...` HTTP 200 بعد تحويل؛ `sitemap.xml` HTTP 200 لكن الخرائط الفرعية 0 بايت.

**رويوت المجمّع bawadir.io (GLOBAL/SHARED):** `https://bawadir.io/robots.txt` → HTTP 200 `text/plain; charset=utf-8` (4099 bytes)، `User-agent: * / Allow: /` مع `Disallow` لـ `/api/`، `/en/signin`، `/ar/signin`، `/en/verify`، `/ar/verify`، `/en/settings`، `/ar/settings`، `/en/digest`، `/ar/digest`، `/en/confirm`، `/ar/confirm`، `/en/unsubscribe`، `/ar/unsubscribe`، `/en/browse?`، `/ar/browse?`، `/*?*partial=`، `/*?*count=`؛ مسار `/en/regulators/mof?from=...&to=...&sort=newest` مسموح وبلا Crawl-delay.

## Terms of Service

- **شروط الاستخدام** — `https://www.mof.gov.sa/ar/terms-of-use` (HTTP 200، 379,793 bytes) و`https://www.mof.gov.sa/en/terms-of-use` (HTTP 200، 370,851 bytes). الصفحة مرتبطة من الفوتر. **لا توجد فيها أي عبارة عن الحصد الآلي أو الزحف أو الروبوتات أو Data Mining أو API**. البنود ذات الصلة:

  > «إن محتويات صفحات الموقع الإلكتروني هي لمعلوماتك العامة واستخدامك العام فقط، وتخضع هذه المحتويات للتغيير بدون إشعار.»

  > «يحتوي الموقع الإلكتروني للوزارة على مواد مملوكة لنا أو لدينا ترخيص باستخدامها. وتشمل هذه المواد، دون حصر، التصميم والتخطيط والمظهر العام والرسومات. وتحظر إعادة إنتاج هذه المواد إلا بموجب شروط إشعار حقوق الملكية المحفوظة والذي يشكل جزءاً لا يتجزأ من هذه الشروط والأحكام.»

  > «إن أي استخدام غير مصرح به للموقع الإلكتروني قد يؤدي إلى نشوء مطالبة بدفع تعويضات عن أضرار أو يشكل مخالفة جنائية.»

  > «لا يمكنك إضافة رابط لهذا الموقع الإلكتروني من موقع إلكتروني آخر أو من مستند بدون موافقة خطية مسبقة من وزارة المالية.»

  النسخة الإنجليزية تؤكد: «Reproduction of these materials is prohibited except in accordance with the terms of the copyright notice» و«Unauthorized use of the website may result in a claim for damages or constitute a criminal offense» و«Prior written approval from the Ministry of Finance is required to create a link to this website from another website or document.» لا يوجد إشعار حقوق منفصل (`/ar/copyright` و`/ar/copyright-notice` يعيدان 404)؛ الفوتر يقول «جميع الحقوق محفوظة © 2026 - وزارة المالية - المملكة العربية السعودية».

- **سياسة الخصوصية** — `https://www.mof.gov.sa/ar/terms-privacy` (HTTP 200، 377,621 bytes): تعالج البيانات الشخصية وفق نظام حماية البيانات الشخصية (المسؤول DPO@mof.gov.sa)، ولا تمنع قراءة الصفحات العامة أو الحصد الآلي.
- **سياسة استخدام البيانات المفتوحة** — `https://www.mof.gov.sa/ar/open-data` (HTTP 200، 105,977 bytes، تبويب «سياسة الاستخدام»): تتيح الاستخدام المجاني وإعادة الاستخدام مع شروط:

  > «تتيح الوزارة لمستخدمي البوابة الاطلاع على البيانات المفتوحة، كما أن لهم الحق في استخدام هذه البيانات على مسؤوليتهم الشخصية ... شروط إعادة الاستخدام: يجب على المستخدم عدم تحريف هذه البيانات أو مصدرها. ... يجب ألا تستخدم هذه البيانات في أغراض سياسية أو لدعم نشاط غير مشروع ... يجب الإشارة إلى مصدر المعلومات التي تم إعادة استخدامها عن طريق وضع رابط البوابة الإلكترونية لوزارة المالية للمحافظة على الملكية الفكرية للبيانات ومصداقيتها وصحة مصدرها.»

  نطاقها «البيانات المفتوحة» التوعوية غير الربحية، ولا ترخص إعادة نشر نصوص التعاميم أو PDFs خارجها.
- **سياسة حق الحصول على المعلومة** — `https://www.mof.gov.sa/ar/right-to-information-policy` (HTTP 200): تنظم طلبات الاطلاع على المعلومات العامة ولا تمنع الحصد الآلي.
- **اتفاقية مستوى الخدمة للخدمات الإلكترونية** — `https://www.mof.gov.sa/ar/service-level-agreement-for-electronic-services` (HTTP 200): تخص الخدمات الإلكترونية ولا تضيف قيد حصد/نشر. **سهولة الوصول** `/ar/disabilities-assistance` (200) لا تضيف قيدًا. **أرشيف الميزانية** `/ar/budget-archives` (200، عنوان «أرشيف الميزانية») و**تفاصيل الخدمة** `/ar/w/vehicle-ownership-transfer-request-for-vips-in-the-country` (200) لا تتضمن شروط استخدام إضافية.
- **منصة البيانات المفتوحة الوطنية** — `https://open.data.gov.sa/ar/home` (HTTP 200 HTML 1,245 bytes، SPA)؛ فحوص `https://open.data.gov.sa/robots.txt` و`/ar/terms` و`/en/terms` و`/ar/privacy` أعادت HTTP 200 `text/html` بحجم 245 بايت «Request Rejected» (صفحة WAF)، لا robots/terms حقيقية. هذه المنصة ليست مضيف كشط لأي سكربت mof.
- **شروط المجمّع bawadir.io (GLOBAL/SHARED)** — `https://bawadir.io/en/terms` (HTTP 200 HTML 23,919 bytes)، البند 8 Acceptable use:

  > «You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.»

## Findings

1. **Robots مسموح بالكامل:** `www.mof.gov.sa/robots.txt` يعيد 200 (67 بايت) بـ `User-Agent: *` و`Disallow:` فارغ وبلا `Crawl-delay`؛ كل المسارات المستخدمة مسموحة بـ RFC 9309. لا يوجد مسار محظور.
2. **الشروط لا تمنع الحصد الآلي صراحةً لكنها ليست مفتوحة تمامًا:** `/ar/terms-of-use` و`/en/terms-of-use` لا تذكر scraping/crawling/bots/API، لكنها تحظر إعادة إنتاج «المواد المملوكة أو المرخصة (التصميم والتخطيط والمظهر العام والرسومات)» إلا وفق إشعار حقوق الملكية، وتصف «أي استخدام غير مصرح به للموقع» بأنه قد يؤدي لتعويض أو مخالفة جنائية، وتشترط «موافقة خطية مسبقة» لإضافة رابط للموقع من موقع آخر أو مستند. أي نشر لروابط mof.gov.sa أو إعادة استضافة لمحتواه يحتاج حذرًا/إذنًا.
3. **البيانات المفتوحة:** سياسة `/ar/open-data` تسمح بإعادة الاستخدام المجاني مع عدم التحريف والإشارة إلى رابط البوابة وعدم الاستخدام السياسي/غير المشروع؛ لا تمنع الحصد ولا تغطي نصوص التعاميم/PDFs.
4. **الجرد والسلوك المباشر:** HTML عام فقط عبر البروفايل (القائمة) و`inspect_websites.py` (القائمة + `/ar/rules-and-regulation` + صفحة `/w/`)، و`verify_site_profile.py` يجلب القائمة فقط. لا RSS/Atom ولا sitemap مفيد (321 خريطة فرعية بجسم 0 بايت) ولا JSON API مستخدم ولا SharePoint `_api`/`_next/data`/Strapi/search proxies. لا تجاوز WAF/CAPTCHA/login/paywall. `EXCLUDE_EXT` يمنع تنزيل PDF/RAR تلقائيًا.
5. **UA مزيف:** `common.UA` هو `Mozilla/5.0 (Windows NT 10.0; Win64; x64) ... Chrome/122.0 Safari/537.36` غير وصفي ولا يذكر t3meem أو جهة اتصال، والبروفايل لا يضبط UA خاصًا.
6. **لا فحص برمجي لـ robots/Crawl-delay:** `common.fetch_page` و`inspect_websites.py` و`verify_site_profile.py` لا تقرأ `robots.txt`؛ السماح الحالي متحقق لأن robots يسمح بكل شيء وبلا Crawl-delay.
7. **TLS:** `www.mof.gov.sa` يتحقق بنجاح حاليًا (`ssl_verify_result=0`، بلا `-k`)، لكن `common.fetch_page` يحتفظ بـ `insecure_fallback=True` الذي يسقط تلقائيًا إلى `curl -k` عند أي خطأ شهادة دون تسجيل بارز.
8. **الوتيرة مهذبة:** نحو 3-4 طلبات HTML لكل دورة فحص لـ mof (القائمة + صفحتان مكتشفتان)، 12 خيطًا إجماليًا على مستوى الجهات مع طلب متسلسل داخل الجهة، كاش 900 ثانية، `retries=1`، timeout 20-30 ثانية، و`verify_site_profile.py` يثبت حيًّا: `[OK ] mof (وزارة المالية) | http=200 bytes=448296 candidates=2 kw=21` و`EXIT=0`.
9. **لا إعادة استضافة حالية:** الأرشيف العام لا يحتوي أي عنصر مصدره `mof.gov.sa` (0 في `circulars.json`/`manual_items.json`/`arbiter_items.json`). العنصر `uqn-4002647` مصدره `uqn.gov.sa` ويتبع تدقيق `uqn`. لا إعادة نشر حالية لـ PDF/HTML/لقطات من mof.gov.sa.
10. **GLOBAL/SHARED — bawadir.io:** `bawadir_probe.py` يسحب bawadir.io آليًا لكل الجهات ومنها `regulator=mof`؛ `_data/bawadir_window.json` يضم 8 عناصر `mof` (كلها Press Release) والصفحة الحية 200 HTML 32,696 بايت بـ8 مقالات. البند 8(b) من شروط بوادر يمنع scrape/crawl/automated means والبند 8(a) يمنع النسخ/إعادة التوزيع خارج الاستخدام الداخلي؛ robots يسمح بالمسار. تُسجَّل كمخالفة مشتركة ولا تحدد حكم mof لوجود مكشطة رسمية مباشرة. العناصر الثمانية روابط مصدرها وصفية إلى `mof.gov.sa/en/MediaCenter/news/...` ولا يجلب `bawadir_probe.py` موقع mof.
11. **`coverage_audit.py`:** لا يجلب `www.mof.gov.sa`؛ يعتمد على الحالة واللقطات المحفوظة فقط، لذا لا يضيف طلبات HTTP على mof.
12. **لا تغطية rufof/arbiter لـ mof:** `watch_indexes.py` لا يشمل mof و`watch_state.json` بلا mof؛ `arbiter_items.json` بلا عناصر mof.

## Verdict

**conditional** — لا يوجد خرق robots (كل المسارات مسموحة وبلا Crawl-delay) ولا منع صريح للحصد الآلي في شروط mof، والسلوك المباشر خفيف على HTML عام فقط، والأرشيف لا يعيد استضافة أي ملف من mof.gov.sa. لكن المخاطر قائمة وقابلة للإدارة: UA مزيف غير وصفي، غياب فحص robots/Crawl-delay برمجيًا، سقوط TLS `-k` الصامت المحتمل، غموض/تقييد الشروط لإعادة إنتاج المواد المملوكة والاستخدام غير المصرح به، وشرط الموافقة الخطية المسبقة لإضافة روابط إلى الموقع، إضافة إلى خرق GLOBAL/SHARED لشروط bawadir.io من `bawadir_probe.py` (لا يحدد حكم mof لوجود مكشطة رسمية مباشرة). لا توجد تغييرات إلزامية على المكشطة الرسمية المباشرة بموجب robots/الشروط الحالية، لكن التوصيات أدناه لازمة لإدارة المخاطر.

## Required changes / Mitigations

- استبدال `common.UA` (Chrome/122 المزيف) بوكيل وصفي مثل `t3meem-archive/1.0 (+contact)` وعدم انتحال متصفح.
- إضافة فحص برمجي لـ `robots.txt` في `common.fetch_page` يطبق RFC 9309 longest-match و`Crawl-delay` قبل الجلب، مع تسجيل/تخطي أي مسار محظور ومراقبة `robots.txt` دوريًا.
- تقييد `insecure_fallback` في `common.py` وتسجيل سبب أي استخدام لـ `curl -k` لكل مضيف بدل السقوط الصامت؛ والإبقاء على تحقق TLS مفعّلًا لـ `www.mof.gov.sa` (ناجح حاليًا).
- مراجعة شرط الروابط (موافقة خطية مسبقة لإضافة رابط إلى الموقع من موقع آخر أو مستند) قبل نشر روابط mof.gov.sa في صفحات الموقع أو المستندات العامة؛ الأفضل طلب إذن كتابي أو تجنب نشر روابط مباشرة.
- عند إضافة أي سند من mof.gov.sa مستقبلًا: حفظ `source` الرسمي ورابط الصفحة/الملف وإسناد «وزارة المالية» وعدم الإيحاء بالصفة الرسمية؛ الاكتفاء بالرابط/مقتطف قصير أو طلب إذن كتابي قبل إعادة استضافة أي PDF/HTML/لقطة كاملة.
- الالتزام بشروط البيانات المفتوحة عند استخدام ملفات `/ar/open-data`: عدم التحريف، الإشارة إلى رابط البوابة، وعدم الاستخدام السياسي/غير المشروع.
- الإبقاء على الحجم المنخفض والكاش (900s) و`retries=1` وعدم تنزيل PDFs/RAR آليًا أثناء الفحص، وعدم إضافة SharePoint `_api`/`_next/data`/Strapi/search proxies أو تجاوز WAF/CAPTCHA/login.
- عدم توسيع الفهرسة إلى زحف شامل لصفحات `/ar/rules-and-regulation` أو الترقيم الكامل 27 صفحة دون حاجة؛ أي ترقيم مستقبلي يمر عبر طبقة فحص robots/Crawl-delay وبوتيرة متسلسلة.
- **GLOBAL/SHARED:** إيقاف `bawadir_probe.py` أو الحصول على إذن خطي من bawadir.io، وعدم نسخ/إعادة توزيع محتوى بوادر خارج الاستخدام الداخلي التزامًا بالبند 8(a)-(c)، ومعالجة ذلك في تدقيق المجمّعات المستقل دون تعليق حكم mof عليه.

## Evidence quotes

```text
# https://www.mof.gov.sa/robots.txt (HTTP 200, text/plain;charset=UTF-8, 67 bytes)
User-Agent: *
Disallow:
Sitemap: https://mof.gov.sa:443/sitemap.xml
(Disallow فارغ = السماح بكل المسارات؛ لا Crawl-delay؛ https://mof.gov.sa/robots.txt → 200 نفس المحتوى)
```

```text
# https://www.mof.gov.sa/ar/terms-of-use (HTTP 200, 379,793 bytes)
إن محتويات صفحات الموقع الإلكتروني هي لمعلوماتك العامة واستخدامك العام فقط، وتخضع هذه المحتويات للتغيير بدون إشعار.
يحتوي الموقع الإلكتروني للوزارة على مواد مملوكة لنا أو لدينا ترخيص باستخدامها. وتشمل هذه المواد، دون حصر، التصميم والتخطيط والمظهر العام والرسومات. وتحظر إعادة إنتاج هذه المواد إلا بموجب شروط إشعار حقوق الملكية المحفوظة والذي يشكل جزءاً لا يتجزأ من هذه الشروط والأحكام.
إن أي استخدام غير مصرح به للموقع الإلكتروني قد يؤدي إلى نشوء مطالبة بدفع تعويضات عن أضرار أو يشكل مخالفة جنائية.
لا يمكنك إضافة رابط لهذا الموقع الإلكتروني من موقع إلكتروني آخر أو من مستند بدون موافقة خطية مسبقة من وزارة المالية.
```

```text
# https://www.mof.gov.sa/en/terms-of-use (HTTP 200, 370,851 bytes)
Reproduction of these materials is prohibited except in accordance with the terms of the copyright notice, which forms an integral part of these terms and conditions.
Unauthorized use of the website may result in a claim for damages or constitute a criminal offense.
Prior written approval from the Ministry of Finance is required to create a link to this website from another website or document.
```

```text
# https://www.mof.gov.sa/ar/open-data (HTTP 200, 105,977 bytes)
تتيح الوزارة لمستخدمي البوابة الاطلاع على البيانات المفتوحة، كما أن لهم الحق في استخدام هذه البيانات على مسؤوليتهم الشخصية، وهذا الحق مكفول لكافة المستفيدين.
شروط إعادة الاستخدام: يجب على المستخدم عدم تحريف هذه البيانات أو مصدرها. ... يجب ألا تستخدم هذه البيانات في أغراض سياسية أو لدعم نشاط غير مشروع ...
يجب الإشارة إلى مصدر المعلومات التي تم إعادة استخدامها عن طريق وضع رابط البوابة الإلكترونية لوزارة المالية للمحافظة على الملكية الفكرية للبيانات ومصداقيتها وصحة مصدرها.
```

```text
# https://www.mof.gov.sa/ar/announcements-and-circulars (HTTP 200)
عرض 1 - 16 من 429
# ...?page_number_d6352673-e973-9779-9b3a-aab003ab87d9=27
عرض 417 - 429 من 429
# TLS: ssl_verify_result=0 http=200 tls=https
# verify_site_profile --live: [OK ] mof (وزارة المالية) | http=200 bytes=448296 candidates=2 kw=21 | EXIT=0
```

```text
# https://www.mof.gov.sa/sitemap.xml (HTTP 200 text/xml 9,006 bytes)
321 sitemap <loc> entries; first child:
GET https://www.mof.gov.sa/sitemap.xml?p_l_id=4460&layoutUuid=3cded7e5-ee2c-9bd4-be5a-122141dd9391&groupId=328541&privateLayout=false
→ HTTP 200 text/xml;charset=UTF-8, 0 bytes (b'')
# rss.xml / rss / feed → 404; /api/jsonws → 200 HTML; /o/headless-delivery/v1.0/ → 404 application/json
```

```text
# https://bawadir.io/en/terms (HTTP 200, 23,919 bytes)
8. Acceptable use You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.
# https://bawadir.io/en/regulators/mof?from=2026-09-21&to=2026-12-22&sort=newest
HTTP 200 HTML 32,696 bytes, 8 articles; _data/bawadir_window.json has 8 regulator=mof items (Press Releases)
```

```text
# https://open.data.gov.sa/robots.txt and /ar/terms (HTTP 200 text/html 245 bytes — WAF, not used by scraper)
<html><head><title>Request Rejected</title></head><body>The requested URL was rejected. Please consult with your administrator.<br><br>Your support ID is: ...</body></html>
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id mof
```
