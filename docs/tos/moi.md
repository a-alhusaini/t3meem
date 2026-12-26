# ToS & robots audit — moi (وزارة الداخلية)

- **id:** `moi`
- **authority:** وزارة الداخلية
- **listing:** https://www.moi.gov.sa/
- **audited:** 2026-12-26
- **verdict:** **conditional** — جميع مسارات robots المستخدمة مسموحة ولا يوجد منع صريح للحصد/الزحف/الروبوتات، والأرشيف الحالي لا يعيد نشر أي محتوى لـ moi؛ لكن شروط الاستخدام العربية/الإنجليزية تمنع صراحةً caching/hyperlinking/framing دون طلب وموافقة مسبقة وتقيّد النسخ/إعادة النشر/التوزيع/العرض العلني/الاستخدام التجاري، كما أن UA مزيف ولا يوجد فحص برمجي لـ robots/Crawl-delay و`insecure_fallback` عام قد يسقط إلى `curl -k`، وهناك خطر اشتقاق روابط نسبية تحت `/api/` المحظور.

## Approach

راجعنا `_data/fetch_profiles/moi.json`، و`docs/fetch/moi.md`، ومدخل `moi` في `_data/authorities.json` (method=manual، notes: «تعاميم الأحوال المدنية والمنافذ والأمن»)، و`_data/feeds.json` (لا توجد خلاصة RSS/Atom لـ moi)، و`_data/tos_profiles/_template.json`، و`docs/tos/README.md`، و`_data/sweep_log.json` (`authorities.moi`: checked 2026-12-21، found=[]، «لا تعاميم داخل النافذة»)، و`_data/inspection_state.json` (`moi`: status=ok، http=200، tls_insecure=false، 2026-12-22)، و`_data/authority_probe.json` (`moi`: ok=true، http=200، tls_insecure=false، capability=page-no-circ)، و`_data/coverage.json` (`auth:moi`: candidates=1، archived=0، excluded=1)، و`_data/circulars.json` و`_data/manual_items.json` و`_data/arbiter_items.json` (صفر عناصر moi؛ لا assets/PDF/HTML لـ moi)، و`_data/bawadir_window.json` (119 عنصرًا regulator=moi). وفحصنا السكربتات: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، `probe_authorities.py`، إضافةً إلى `bawadir_probe.py` و`watch_indexes.py` لتحديد ما إذا كان moi يظهر في أي مجمّع. لم يُعدَّل أي سكربت أو بروفايل.

**جرد المصادر الحية المستخدمة/الموثقة (المضيفان `www.moi.gov.sa` و`moi.gov.sa`؛ `www` يحوّل 301/200 إلى apex):**
- **القائمة الرسمية:** <https://www.moi.gov.sa/> (يحوّل إلى <https://moi.gov.sa/Pages/home?lang=ar&culture=ar-SA&ui-culture=ar-SA>، HTTP 200، 183,257 bytes).
- **البروفايل — `fetch_urls` (5 مصادر):**
  - `GET https://www.moi.gov.sa/api/MediaCenter/Documents?lang=ar` (HTTP 200، `application/json; charset=utf-8`، 5,421 bytes، `totalCount=11`، `pageSize=10`، `totalPageCount=2`، 10 عناصر).
  - `GET https://www.moi.gov.sa/api/MediaCenter/Documents?page=2&lang=ar` (HTTP 200، 614 bytes، عنصر واحد).
  - `GET https://www.moi.gov.sa/api/MediaCenter/News?page=1` (HTTP 200، `application/json`، 34,393 bytes، `totalCount=367`، `pageSize=10`، `totalPageCount=37`).
  - `GET https://www.moi.gov.sa/api/MediaCenter/News?page=2` (HTTP 200، 23,873 bytes، 10 عناصر).
  - `GET https://www.moi.gov.sa/sitemap.xml` (HTTP 200، `application/xml`، 238,616 bytes، 1,528 `<loc>`؛ للاكتشاف فقط ولا يُزحف كاملًا).
- **روابط الوثائق/الأخبار المكتشفة في البروفايل:** نمط `GET https://moi.gov.sa/SharePointMedia/api/Home/GetMediaByURL?<url>` حيث `<url>` نسبي مثل `ws=&lid=HomeDocs&iid=<uuid>`؛ أمثلة حية: `iid=c69da79f-...`، `c5d2bf50-...`، `33c51b03-...` (HTTP 200 `application/pdf`، 6,969,500 bytes، يبدأ `%PDF-1.6`)، `70492a93-...`؛ وروابط أخبار:
  - `https://www.moi.gov.sa/Pages/MediaCenter/newsDetails/interior-ministry-publishes-guide-safety`
  - `https://www.moi.gov.sa/Pages/MediaCenter/newsDetails/interior-ministry-announces-punishments-violators`
- **واجهات مذكورة/مجرّبة في البروفايل/الدليل:** `GET https://www.moi.gov.sa/api/Events/GetAnnouncements` (HTTP 200، 706 bytes، `totalCount=1` والبند الوحيد `title="test"` فلا يُعتمد عليه)، و`GET https://www.moi.gov.sa/api/RegulationsAndInstructions/GetRegulationsAndInstructionsDocs` (HTTP 404)، و`/swagger/` (404، **محظور في robots** وغير مستخدم). كما جرّبنا للتحقق `GET https://www.moi.gov.sa/api/DataStatistics/OpenData` (HTTP 200، 4,168 bytes، `totalCount=16`؛ غير مستخدم في البروفايل/السكربتات؛ مسموح في robots).
- **صفحات السياسات في التذييل (مُستخرجة من `https://moi.gov.sa/Home/FooterContent?...`):** `Terms and Conditions` (عربي/إنجليزي)، `User Agreement` (عربي/إنجليزي)، `Privacy Policy`، `Disclaimer`، `EParticipation Policy`، `Data Access Policy` (كلها HTTP 200). لا توجد صفحة شروط API منفصلة؛ رابط البيانات المفتوحة في التذييل هو منصة وطنية خارجية `https://open.data.gov.sa`.
- **لا توجد** خلاصة RSS/Atom في `_data/feeds.json` أو الصفحة/robots، ولا SharePoint `_api` ولا `_next/data` ولا Strapi ولا search proxy ولا PDF من hosts خارجية؛ `SharePointMedia` هو مسار وسائط/PDF رسمي على نفس المضيف.

## Robots.txt

`https://www.moi.gov.sa/robots.txt` → **HTTP 301** إلى `https://moi.gov.sa/robots.txt` → **HTTP 200** `text/plain; charset=utf-8`، 4,106 bytes. لا يوجد `Crawl-delay` (`null`). النص يشمل:

```text
User-agent: *
Allow: /
Disallow: /api/
Disallow: /App_Data/
Disallow: /Logs/
Disallow: /swagger/
Disallow: /NewPortal/health/
Allow: /api/MediaCenter/News$
Allow: /api/MediaCenter/News?
Allow: /api/MediaCenter/News/*$
Allow: /api/MediaCenter/News/*?
Allow: /api/MediaCenter/Documents$
Allow: /api/MediaCenter/Documents?
Allow: /api/Events/GetAnnouncements$
Allow: /api/Events/GetAnnouncements?
Allow: /api/RegulationsAndInstructions/GetRegulationsAndInstructionsDocs$
Allow: /api/RegulationsAndInstructions/GetRegulationsAndInstructionsDocs?
Allow: /api/DataStatistics/OpenData$
Allow: /api/DataStatistics/OpenData?
Sitemap: https://moi.gov.sa/sitemap.xml
```

(القواعد أعلاه مقتطف حرفي مع حذف بعض أسطر Allow الأخرى مثل `/api/Navigation$`، `/api/Layouts/*`، `/api/SectorsEmirates*`.)

**تقييم RFC 9309 longest-match لـ `common.UA` (Chrome/122 لأن `headers` و`fetch_urls[].headers` فارغة) ولأي UA آخر تحت `User-agent: *`:**
- `/api/MediaCenter/Documents?lang=ar` و`?page=2&lang=ar` → تطابق `Allow: /api/MediaCenter/Documents?` (طول أطول من `Disallow: /api/`) → **مسموح**.
- `/api/MediaCenter/News?page=1` و`?page=2` → تطابق `Allow: /api/MediaCenter/News?` → **مسموح**.
- `/api/Events/GetAnnouncements` و`/api/RegulationsAndInstructions/GetRegulationsAndInstructionsDocs` و`/api/DataStatistics/OpenData` → تطابق `Allow: ...$`/`?` → **مسموح** (رغم 404/عنصر اختبار).
- `/SharePointMedia/api/Home/GetMediaByURL?...` → لا يبدأ بـ `/api/` فيطابق `Allow: /` → **مسموح**.
- `/sitemap.xml` و`/Pages/MediaCenter/newsDetails/*` و`/Home/FooterContent?...` و`/` → تطابق `Allow: /` → **مسموح**.
- **لا يوجد أي مسار مستخدم/موثق في البروفايل أو البروفايل/السكربتات محظور.** `/swagger/` و`/App_Data/` و`/Logs/` محظورة لكنها غير مستخدمة. يبقى خطر فني: `extract_json_links` يشتق حقل `url` النسبي (`ws=...`) من `/api/MediaCenter/...` إلى `/api/MediaCenter/ws=...` وهو تحت `Disallow: /api/` (مسار افتراضي غير مستخدم في الوضع الطبيعي لأن `Documents` أول مصدر ينجح، لكنه قد يُتبع إن فشل أول مصدر وصار `News` هو main).
- **TLS:** curl بدون `-k` أعاد `ssl_verify_result=0` لـ robots وصفحات السياسات، و`verify_site_profile.py --live` أعاد `tls_insecure=false` لكل المصادر؛ لا حاجة لـ `-k` مع moi.

## Terms of Service

**الشروط والأحكام (عربي):** <https://moi.gov.sa/Home/FooterContent?type=Terms%20and%20Conditions> (HTTP 200، 189,224 bytes) وEnglish: <https://moi.gov.sa/Home/FooterContent?type=Terms%20and%20Conditions&lang=en&culture=en-US&ui-culture=en-US> (HTTP 200، 174,419 bytes). **لا يرد أي ذكر صريح للحصد أو الزحف أو الروبوتات أو Data Mining/Bots**، لكن البنود الصريحة التالية تنطبق:

- **القيود على الاستخدام / Restriction on Use:**
  > «استخدام أي وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لبوابة وزارة الداخلية. القيام بأي إجراء يفرض حملاً غير معقول أو كبير بصورة غير مناسبة على البنية التحتية لبوابة وزارة الداخلية.»
  > «Use any device, software or routine to interfere or to attempt to interfere with the proper working of the MOI Portal; or Take any action which imposes an unreasonable or disproportionately large load on the MOI portal infrastructure.»
- **الروابط والتخزين المؤقت (Hyperlinking):**
  > «باستثناء ما هو وارد أدناه، يمتنع عليك نقل أو نسخ أو إنشاء روابط إلكترونية ببوابة وزارة الداخلية أو أي من محتوياتها، أو عرض أي منها في إطار. يجب عليك تقديم طلب محدد، والحصول على موافقة وزارة الداخلية قبل إنشاء روابط إلكترونية لهذه البوابة، أو عرض أي من محتوياتها في إطار، أو الاشتراك في أية نشاطات مماثلة.»
  > «Except as set forth below, caching and links to, and the framing of this Portal or any of its contents are prohibited. You must make a specific request for, and secure permission from the Ministry of Interior (MOI) prior to hyperlinking to, or framing, this Portal or any of its contents, or engaging in similar activities.»
- **حقوق الملكية / Proprietary Rights:**
  > «هذه البوابة يشرف عليها مركز المعلومات الوطني فنياً، بالمملكة العربية السعودية. المواد المتوفرة في هذه البوابة بما في ذلك الرسوم التصويرية للمعلومات والبرمجيات (المحتويات) محمية بموجب حقوق النشر والعلامات التجارية، وأشكال حقوق الملكية الأخرى. وباستثناء ما يبين خلاف ذلك، لا يجوز لك بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو استنساخ أو إعادة طبع أو تحميل أو إعلان أو نقل أو توزيع أو العرض بصورة علنية أو تحرير أو إنشاء أعمال مشتقة من أي مواد أو محتويات من هذه البوابة للجمهور أو لأغراض تجارية، دون الحصول على الموافقة الخطية المسبقة من وزارة الداخلية بالمملكة العربية السعودية. ويمنع منعاً باتاً أي تعديل لأي من محتويات البوابة.»
  > «Except as otherwise provided, you may not sell, license, rent, modify, copy, reproduce, republish, upload, post, transmit, distribute, publicly display, edit or create derivative works from any material or content from this Portal for public or commercial purposes without the prior written permission of the Ministry of Interior. Modification of any of the Portal contents is strictly prohibited.»

**اتفاقية الاستخدام / Terms of Use:** <https://moi.gov.sa/Home/FooterContent?type=User%20Agreement> (HTTP 200، 180,595 bytes؛ English HTTP 200، 167,784 bytes):

> «ه - الامتناع عن الوصول أو محاولة الوصول إلى أي بيانات أو معلومات على نحو غير مشروع. و - عدم استخدام أية وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح للمنصة. ز - عدم القيام بأي إجراء يفرض حملاً غير معقول أو كبير أو بصورة غير مناسبة على البنية التحتية للمنصة.»
> «إساءة الاستخدام: ... ٧. محاولة تعطيل الموقع، أو التأثير على آلية عمله، أو تجاوز ضوابط الحماية، أو الوصول غير المصرح به إلى الأنظمة أو البيانات. ٨. تنفيذ أي أنشطة أو استخدام أدوات تؤدي إلى تحميل البنية التحتية للموقع بأعباء غير معتادة أو تؤثر على أداء الخدمات أو توافرها.»

**إخلاء المسؤولية:** <https://moi.gov.sa/Home/FooterContent?type=Disclaimer> (HTTP 200، 177,453 bytes) يعيد بند منع «نقل أو نسخ أو إنشاء روابط إلكترونية» دون موافقة. **الخصوصية:** <https://moi.gov.sa/Home/FooterContent?type=Privacy%20Policy> (HTTP 200، 181,927 bytes) لا تمنع الحصد الآلي لكن تحذر من محاولات الاختراق/الوصول غير المشروع/التغيير دون إذن. **سياسة المشاركة الإلكترونية:** <https://moi.gov.sa/Home/FooterContent?type=EParticipation%20Policy> (HTTP 200، 181,914 bytes) تمنع «استخدام أدوات أو قنوات المشاركة بطريقة تضر بأداء المنصات الإلكترونية». **سياسة الوصول إلى المعلومات والخدمات الرقمية:** <https://moi.gov.sa/Home/FooterContent?type=Data%20Access%20Policy> (HTTP 200، 185,520 bytes) تنظم الوصول ولا تمنح ترخيص إعادة نشر. **البيانات المفتوحة/API:** لا توجد صفحة ترخيص مفتوح أو شروط API لـ moi؛ robots.txt يعلن قائمة `Allow` صريحة لواجهات `/api/` العامة فقط، ورابط التذييل `open.data.gov.sa` منصة وطنية خارجية.

## Findings

1. **Robots متوافق:** جميع المسارات المستخدمة/الموثقة لـ moi مسموحة وفق RFC 9309 longest-match (`Allow /api/MediaCenter/Documents?` و`Allow /api/MediaCenter/News?` و`Allow /`)، ولا `Crawl-delay`. `/swagger/` محظور لكنه غير مستخدم. لا مسار محظور في أي مكوّن مباشر.
2. **لا بند صريح يمنع الحصد/الزحف/الروبوتات/Data Mining** في أي من الشروط الست، لكن بندي اعتراض التشغيل و«الحمل غير المعقول/غير المناسب» وبند الوصول غير المصرح به/تجاوز الحماية تنطبق على السلوك غير المهذب أو المتجاوز. السلوك الحالي منخفض الوتيرة ولا يتجاوز CAPTCHA/تسجيل دخول/WAF/TLS.
3. **قيود صريحة على الروابط والنسخ وإعادة النشر:** بند caching/links/framing يشترط «طلب محدد والحصول على موافقة وزارة الداخلية قبل إنشاء روابط إلكترونية لهذه البوابة»؛ وبند حقوق الملكية يمنع النسخ/الاستنساخ/إعادة الطبع/التحميل/الإعلان/النقل/التوزيع/العرض العلني/إنشاء أعمال مشتقة للجمهور أو لأغراض تجارية دون موافقة خطية مسبقة ويمنع التعديل منعًا باتًا. هذا أخطر ما في التدقيق ويستوجب إذنًا/مراجعة قبل أي نشر علني لروابط أو مقتطفات أو أرشفة PDF/HTML.
4. **لا إعادة استضافة حالية:** لا يوجد أي عنصر moi في `_data/circulars.json` أو `_data/manual_items.json` أو `_data/arbiter_items.json` (0/0/0)، ولا ملف PDF/HTML محفوظ لـ moi تحت `assets/`؛ `_data/coverage.json` يسجل `auth:moi` فحصًا يدويًا 2026-12-21 «لا تعاميم داخل النافذة» (archived=0). لكن البروفايل/الدليل يقترحان تنزيل PDF تحت `assets/` مستقبلًا — يجب عدم تنفيذه دون إذن ومراجعة لبند حقوق الملكية.
5. **السلوك الفعلي والوتيرة:** `inspect_websites.py` يجلب 5 مصادر بروفايل متسلسلة (~5 طلبات/دورة)، `verify_site_profile.py` يجلب 5 مصادر فقط بـ force لكاش مؤقت، `monitor.py` يشغّل الفحص، `probe_authorities.py` يجلب listing فقط. `threads=12` على مستوى الجهات، كاش TTL=900s، `retries=1`، `EXCLUDE_EXT` يمنع تنزيل PDF تلقائيًا، ولا زحف كامل لـ1,528 رابط sitemap. لا توجد ترويسات مصادقة/كوكيز ولا تجاوز حماية.
6. **UA/robots/TLS:** `common.UA` هو Chrome/122 مزيف غير وصفي مع `BROWSER_HEADERS` شبيهة بالمتصفح؛ `common.fetch_page` لا يقرأ robots ولا يطبق Crawl-delay؛ `insecure_fallback=True` يسقط تلقائيًا إلى `curl -k` عند أي خطأ TLS رغم أن moi يتحقق دون `-k` (`ssl_verify_result=0`، `tls_insecure=false`).
7. **خطر مسار تقني محظور:** `extract_json_links` يدمج حقل `url` النسبي (`ws=&lid=...`) مع base URL لـ JSON فينتج `https://moi.gov.sa/api/MediaCenter/ws=...` (تحت `Disallow: /api/`)؛ في التشغيل الطبيعي `Documents` أول مصدر ينجح ولا تُجلب discovered links، لكن عند فشله وصيرورة `News` مصدرًا رئيسيًا قد يتبع `select_discovery_links` رابطين كهذين. يلزم تصحيح الاشتقاق/منع تتبع `/api/` غير المسموح.
8. **API endpoints:** `/api/MediaCenter/Documents` و`/api/MediaCenter/News` معلنتان صراحةً في robots ويعيدان JSON رسمي؛ `/SharePointMedia/api/Home/GetMediaByURL` يعيد PDF رسمي ومسموح عبر `Allow: /`؛ `/api/Events/GetAnnouncements` شبه فارغ (عنصر `test`) و`/api/RegulationsAndInstructions/GetRegulationsAndInstructionsDocs` 404. لا SharePoint `_api` ولا Next.js `_next/data` ولا Strapi ولا search proxy.
9. **المجمّعات:** moi غير موجود في `_data/arbiter_items.json` (0) ولا يغطيه `watch_indexes.py` (AGENCIES: sama/ia/moj/momah/hrsd) ولا في `feeds.json`؛ لكنه يظهر في `_data/bawadir_window.json` بـ119 عنصرًا (`regulator=moi`، 113 Press Release، 4 Violation، 1 Unclassified، 1 Law، مصادرها moi.gov.sa). لذلك يُدرج مكوّن bawadir فقط.
10. **GLOBAL/SHARED — مخالفة bawadir.io:** `https://bawadir.io/en/terms` (HTTP 200، Effective 29 August 2026) البند 8 ينص: «You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.» و`bawadir_probe.py` يسحب bawadir.io آليًا (threads=8)، و`robots.txt` يسمح بمسار `/en/regulators/moi?...` لكن ذلك لا ينفي منع الشروط. تُسجَّل كمسألة مشتركة تُدقّق ضمن `bawadir` ولا تُستخدم وحدها لتحديد حكم `moi` لوجود بروفايل/مكشطة رسمية مباشرة.

## Verdict

**conditional** — لا يوجد تعارض مع robots.txt (كل المسارات المستخدمة مسموحة وفق longest-match، بلا Crawl-delay ولا مسار محظور مستخدم)، ولا يوجد بند صريح يمنع الحصد/الزحف/الروبوتات، والأرشيف الحالي لا يعيد نشر محتوى moi ولا PDF/HTML؛ والسلوك منخفض الوتيرة ولا يتجاوز حماية. لكن المخاطر قابلة للمعالجة وتبرر conditional: (1) شروط moi تمنع صراحةً caching/links/framing وتشترط موافقة مسبقة للربط وتقيّد النسخ/إعادة النشر/التحميل/التوزيع/العرض العلني/الاستخدام التجاري والتعديل؛ (2) UA متصفح مزيف؛ (3) عدم وجود فحص برمجي لـ robots/Crawl-delay؛ (4) `insecure_fallback` عام قد يستخدم `-k` رغم أن TLS سليم؛ (5) احتمال توليد مسار `/api/MediaCenter/ws=...` المحظور عند فشل المصدر الأول؛ (6) مخالفة bawadir المشتركة لا تحدد حكم moi. لا يُرقّى الحكم إلى noncompliant لعدم وجود مسار robots محظور فعليًا ولا إعادة نشر حالية ولا بند صريح يمنع مجرد القراءة الآلية.

## Required changes / Mitigations

**تغييرات مطلوبة/موصى بها:**
- استبدال `common.UA` (Chrome/122 المزيف) بوكيل وصفي صادق مثل `t3meem-archive/1.0 (+contact/url)`، وإزالة ترويسات المتصفح غير الضرورية.
- إضافة قراءة وتطبيق `robots.txt` وفق RFC 9309 longest-match وفرض `Crawl-delay` إن وجد قبل الطلب في `common.fetch_page`، وتخطي/تسجيل أي مسار `Disallowed`؛ تصحيح دمج الروابط النسبية (`ws=...`) في `extract_json_links`/`inspect_websites.py` ومنع تتبع أي مسار تحت `/api/` غير المعلن في Allow.
- تقييد/تعطيل `insecure_fallback` الصامت إلى `curl -k` أو قصره على مضيفين موثقين بسلسلة ناقصة مع تسجيل الاستخدام؛ moi لا يحتاج `-k`.
- قبل نشر أي رابط أو مقتطف أو حفظ/نشر PDF/HTML لـ moi، طلب موافقة خطية مسبقة من وزارة الداخلية أو مراجعة قانونية التزامًا ببندي «caching and links ... prohibited» و«الحصول على موافقة وزارة الداخلية قبل إنشاء روابط إلكترونية» وبند حقوق الملكية؛ تجنّب إعادة الاستضافة الكاملة دون إذن.
- معالجة مخالفة bawadir.io على مستوى المشروع (إيقاف السحب الآلي أو الحصول على إذن/اتفاق API) ضمن تدقيق `bawadir`؛ لا تؤثر وحدها في حكم `moi`.

**تخفيفات مستمرة:**
- الإبقاء على الأرشيف خاليًا من أي عنصر/PDF/HTML لـ moi حاليًا، والاكتفاء بالبيانات الوصفية والفحص؛ أي عنصر مستقبلي بعد الموافقة يكون رابطًا رسميًا ومقتطفًا مختصرًا مع إسناد «وزارة الداخلية» دون تعديل أو إيحاء برعاية.
- استخدام فقط مسارات robots المعلنة (`/api/MediaCenter/Documents`، `/api/MediaCenter/News`، `/sitemap.xml`، `/SharePointMedia/api/Home/GetMediaByURL`، `/Pages/...`) وتجنّب `/swagger/` و`/App_Data/` و`/Logs/` وأي `/api/` آخر.
- الإبقاء على الوتيرة المنخفضة (~5 مصادر/دورة، كاش 900s، `retries=1`، تسلسل داخل الجهة) وعدم زحف 1,528 رابط sitemap وعدم تنزيل PDFs تلقائيًا أثناء الفحص.
- تحديث `docs/fetch/moi.md` لتنبيه المشغلين إلى قيود الروابط/الملكية بدل اقتراح حفظ PDFs تحت `assets/` دون إذن؛ ومراقبة تغيّر robots/الشروط دوريًا.

## Evidence quotes

```text
# https://moi.gov.sa/robots.txt — HTTP 200 text/plain 4106 bytes (www → 301 → apex), no Crawl-delay
User-agent: *
Allow: /
Disallow: /api/
...
Allow: /api/MediaCenter/News$
Allow: /api/MediaCenter/News?
Allow: /api/MediaCenter/News/*$
Allow: /api/MediaCenter/News/*?
...
Allow: /api/MediaCenter/Documents$
Allow: /api/MediaCenter/Documents?
...
Allow: /api/Events/GetAnnouncements$
Allow: /api/Events/GetAnnouncements?
...
Allow: /api/RegulationsAndInstructions/GetRegulationsAndInstructionsDocs$
Allow: /api/RegulationsAndInstructions/GetRegulationsAndInstructionsDocs?
...
Allow: /api/DataStatistics/OpenData$
Allow: /api/DataStatistics/OpenData?
Sitemap: https://moi.gov.sa/sitemap.xml
```

```text
# https://moi.gov.sa/Home/FooterContent?type=Terms%20and%20Conditions — HTTP 200 text/html 189,224 bytes
باستثناء ما هو وارد أدناه، يمتنع عليك نقل أو نسخ أو إنشاء روابط إلكترونية ببوابة وزارة الداخلية أو أي من محتوياتها، أو عرض أي منها في إطار. يجب عليك تقديم طلب محدد، والحصول على موافقة وزارة الداخلية قبل إنشاء روابط إلكترونية لهذه البوابة، أو عرض أي من محتوياتها في إطار، أو الاشتراك في أية نشاطات مماثلة.

استخدام أي وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لبوابة وزارة الداخلية.
القيام بأي إجراء يفرض حملاً غير معقول أو كبير بصورة غير مناسبة على البنية التحتية لبوابة وزارة الداخلية.

حقوق الملكية: هذه البوابة يشرف عليها مركز المعلومات الوطني فنياً، بالمملكة العربية السعودية. المواد المتوفرة في هذه البوابة بما في ذلك الرسوم التصويرية للمعلومات والبرمجيات (المحتويات) محمية بموجب حقوق النشر والعلامات التجارية، وأشكال حقوق الملكية الأخرى. وباستثناء ما يبين خلاف ذلك، لا يجوز لك بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو استنساخ أو إعادة طبع أو تحميل أو إعلان أو نقل أو توزيع أو العرض بصورة علنية أو تحرير أو إنشاء أعمال مشتقة من أي مواد أو محتويات من هذه البوابة للجمهور أو لأغراض تجارية، دون الحصول على الموافقة الخطية المسبقة من وزارة الداخلية بالمملكة العربية السعودية. ويمنع منعاً باتاً أي تعديل لأي من محتويات البوابة.
```

```text
# https://moi.gov.sa/Home/FooterContent?type=Terms%20and%20Conditions&lang=en&culture=en-US&ui-culture=en-US — HTTP 200 174,419 bytes
Except as set forth below, caching and links to, and the framing of this Portal or any of its contents are prohibited. You must make a specific request for, and secure permission from the Ministry of Interior (MOI) prior to hyperlinking to, or framing, this Portal or any of its contents, or engaging in similar activities.

Except as otherwise provided, you may not sell, license, rent, modify, copy, reproduce, republish, upload, post, transmit, distribute, publicly display, edit or create derivative works from any material or content from this Portal for public or commercial purposes without the prior written permission of the Ministry of Interior. Modification of any of the Portal contents is strictly prohibited.

Use any device, software or routine to interfere or to attempt to interfere with the proper working of the MOI Portal; or Take any action which imposes an unreasonable or disproportionately large load on the MOI portal infrastructure.
```

```text
# https://moi.gov.sa/Home/FooterContent?type=User%20Agreement — HTTP 200 180,595 bytes
ه - الامتناع عن الوصول أو محاولة الوصول إلى أي بيانات أو معلومات على نحو غير مشروع.
و - عدم استخدام أية وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح للمنصة.
ز - عدم القيام بأي إجراء يفرض حملاً غير معقول أو كبير أو بصورة غير مناسبة على البنية التحتية للمنصة.

إساءة الاستخدام: ... ٧. محاولة تعطيل الموقع، أو التأثير على آلية عمله، أو تجاوز ضوابط الحماية، أو الوصول غير المصرح به إلى الأنظمة أو البيانات. ٨. تنفيذ أي أنشطة أو استخدام أدوات تؤدي إلى تحميل البنية التحتية للموقع بأعباء غير معتادة أو تؤثر على أداء الخدمات أو توافرها.
```

```text
# https://bawadir.io/en/terms (English) — HTTP 200 23,919 bytes, Effective 29 August 2026
8. Acceptable use You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.
9. Intellectual property ... The underlying official documents remain the property of their respective sources.
```

```text
# Live endpoint evidence (2026-12-26)
https://www.moi.gov.sa/api/MediaCenter/Documents?lang=ar
HTTP 200 application/json 5421 bytes totalCount=11 pageSize=10 totalPageCount=2
https://www.moi.gov.sa/api/MediaCenter/Documents?page=2&lang=ar
HTTP 200 application/json 614 bytes totalCount=11 items=1
https://www.moi.gov.sa/api/MediaCenter/News?page=1
HTTP 200 application/json 34393 bytes totalCount=367 pageSize=10 totalPageCount=37
https://www.moi.gov.sa/api/MediaCenter/News?page=2
HTTP 200 application/json 23873 bytes totalCount=367 items=10
https://www.moi.gov.sa/sitemap.xml
HTTP 200 application/xml 238616 bytes 1528 <loc>
https://moi.gov.sa/SharePointMedia/api/Home/GetMediaByURL?ws=&lid=HomeDocs&iid=33c51b03-9da0-4ee9-906b-26e6eec23765
HTTP 200 application/pdf 6969500 bytes starts %PDF-1.6
https://www.moi.gov.sa/api/Events/GetAnnouncements
HTTP 200 application/json 706 bytes totalCount=1 title=test
https://www.moi.gov.sa/api/RegulationsAndInstructions/GetRegulationsAndInstructionsDocs
HTTP 404 Not Found
https://www.moi.gov.sa/api/DataStatistics/OpenData
HTTP 200 application/json 4168 bytes totalCount=16 (not used)
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id moi
```

Live profile proof (also run during audit):

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id moi --live
```
