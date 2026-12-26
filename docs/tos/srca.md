# تدقيق الامتثال لشروط الاستخدام وrobots.txt — هيئة الهلال الأحمر السعودي (`srca`)

**تاريخ التدقيق:** 2026-12-26  
**الجهة:** هيئة الهلال الأحمر السعودي (`srca`)  
**الحكم:** `conditional` (مشروط)

## Approach / المنهجية

فُحصت الملفات التالية: `_data/fetch_profiles/srca.json`، `docs/fetch/srca.md`، مدخل الجهة في `_data/authorities.json`، `_data/feeds.json` (لا يحتوي مدخلات لـ srca)، وقالب `_data/tos_profiles/_template.json` و`docs/tos/README.md`، إضافة إلى السكربتات التي تتعامل مع الموقع: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، و`harvest_feeds.py`/`sources.py` (لا توجد حاصدات مباشرة مخصصة لـ srca). كما فُحصت لقطات المجمّعات (`arbiter_items.json`، `bawadir_window.json`، `watch_state.json`، `feeds_window.json`): **لا تظهر `srca` فيها إطلاقًا**، ولا يوجد عنصر مؤرشف للجهة في `_data/circulars.json` أو `_data/manual_items.json` (0 نتائج).

البروفايل يعتمد الموقع الرسمي العامل **`https://www.srca.gov.sa/`** (WordPress) بستة مصادر في `fetch_urls`: ثلاث واجهات WP REST عامة (`announcements`، `news?page=1`، `open-source`) وخلاصتا RSS (`/announcements/feed/`، `/news/feed/`) وصفحة HTML (`/open-sources/rules-and-regulations-of-the-authority-ar/`). الوثيقة تذكر أيضًا `news?page=2` و`/wp-json/wp/v2/search?search=تعميم` في الملاحظات، وتضم `discovered.circular_urls` وروابط PDF وخلاصات إضافية لا يجلبها أي سكربت حاليًا. إدراج `_data/authorities.json` ما زال يشير إلى النطاق القديم `https://www.srca.org.sa/`.

## Robots.txt

تم الفحص الحي في 2026-12-26:

- `https://www.srca.gov.sa/robots.txt` → **HTTP 404** (nginx، 996 bytes، text/html).
- `https://srca.gov.sa/robots.txt` → **HTTP 404** (nginx، 995 bytes، text/html).
- `https://www.srca.org.sa/robots.txt` → **DNS فشل**: `curl: (6) Could not resolve host` (HTTP 000).
- `https://srca.org.sa/robots.txt` → **مهلة اتصال**: `curl: (28) Connection timed out after 15002 milliseconds` (HTTP 000، IP 149.3.172.101).
- `https://uatportal.srca.org.sa/robots.txt` → **DNS فشل**: `curl: (6) Could not resolve host` (HTTP 000).

لا توجد أي قواعد `Disallow`/`Allow` ولا `Crawl-delay` معلنة على النطاقين العاملين. وفق RFC 9309 فإن 4xx تعني تعذّر الوصول إلى robots.txt ويُسمح بالزحف لكل المسارات. لذلك **كل مسارات `fetch_urls` الستة مسموحة** لكلٍّ من `common.UA` (Chrome 122) وترويسة البروفايل `User-Agent: Mozilla/5.0`، ولا يوجد مسار مستخدم محظور. النطاقان القديم و`uatportal.srca.org.sa` غير قابلين للوصول ولا يستخدمهما أي سكربت فعليًا. TLS سليم على `www.srca.gov.sa` و`srca.gov.sa` (`ssl_verify_result=0`، IP `212.138.134.102`).

## Terms of Service / شروط الاستخدام

وُجدت وصفحات الشروط الرسمية على الموقع العامل:

- **شروط الاستخدام (عربي):** `https://www.srca.gov.sa/terms-of-use/` — HTTP 200 (327,499 bytes)، آخر تعديل معلن 16/09/2026.
- **شروط الاستخدام (إنجليزي):** `https://www.srca.gov.sa/en/terms-of-use/` — HTTP 200 (313,652 bytes).
- **إشعار الخصوصية:** `https://www.srca.gov.sa/privacy-policy/` — HTTP 200 (345,574 bytes)؛ للبيانات الشخصية ولا يحظر الحصد.
- **سياسة المشاركة الإلكترونية:** `https://www.srca.gov.sa/electronic-participation-policy/` — HTTP 200 (315,360 bytes)؛ تنظم التعليقات ولا تحظر الزحف.
- **اتفاقية مستوى الخدمة:** `https://www.srca.gov.sa/%d8%a7%d8%aa%d9%81%d8%a7%d9%82%d9%8a%d8%a9-%d9%85%d8%b3%d8%aa%d9%88%d9%89-%d8%a7%d9%84%d8%ae%d8%af%d9%85%d8%a9-%d9%84%d9%84%d8%ae%d8%af%d9%85%d8%a7%d8%aa-%d8%a7%d9%84%d8%a5%d9%84%d9%83%d8%aa%d8%b1/` — HTTP 200 (346,118 bytes).
- **البيانات المفتوحة:** `https://www.srca.gov.sa/open-data/` — HTTP 200 (333,232 bytes)، ولا يُظهر ترخيص بيانات مفتوحًا صريحًا؛ دليل استخدام البيانات المفتوحة يعيد صفحة «لا نستطيع العثور على ما تبحث عنه».

**الخلاصة:** لا يوجد حظر صريح للحصد/الزحف الآلي (bots/scraping/crawling) في الشروط. لكن الشروط:

1. تمنع في «القيود على الاستخدام» اعتراض التشغيل الصحيح أو فرض حمل غير معقول/كبير على البنية التحتية.
2. تمنع في «الربط التشعبي» نقل أو نسخ محتويات البوابة أو إنشاء روابط خاصة بها أو عرضها في إطار (مع السماح بوضع روابط للبوابة في مواقع لا تتعارض أهدافها).
3. تقصر الاستفادة من المحتوى على «المستخدم الشخصي وللاستخدام غير الربحي» بشرط الإشارة إلى البوابة كمصدر.
4. تمنع صراحةً بيع/ترخيص/نسخ/إعادة طبع/نشر/توزيع/عرض علني/إنشاء أعمال مشتقة من المحتوى للجمهور أو لأغراض تجارية دون موافقة خطية مسبقة، وتمنع التعديل منعًا باتًا.
5. اتفاقية مستوى الخدمة تمنع الدخول بغرض الإضرار بالمنصة أو إفساد محتوياتها.

## Findings / النتائج

- جميع نقاط `fetch_urls` الستة أعادت HTTP 200 وrobots.txt يعيد 404 فلا تعارض مع robots ولا Crawl-delay.
- لا يوجد عنصر `srca` مؤرشف حاليًا (0 في `circulars.json`، `manual_items.json`، arbiter/bawadir/watch_state)، ولا تُعاد استضافة PDF/HTML من الموقع؛ السكربتات تجلب JSON/XML/HTML مؤقتًا للتفتيش فقط وتخزّن في ذاكرة HTTP مؤقتة (`/tmp/t3meem-harvest/http`، TTL 900 ثانية).
- **UA غير وصفي/منتحل:** البروفايل يضيف `User-Agent: Mozilla/5.0` فوق `common.UA` (Chrome 122 مزيف)؛ الترويسة الفعلية المرسلة هي `Mozilla/5.0` العامة بلا تعريف بأداة الأرشفة أو جهة اتصال.
- **لا فرض برمجي لـ robots/Crawl-delay** في `common.py`/`inspect_websites.py`/`verify_site_profile.py`؛ الاعتماد على 404 الحالي هشّ لو أضافت الجهة قواعد مستقبلًا.
- `common.py` يتيح `curl -k` تلقائيًا عند فشل الشهادة؛ **لم يُستخدم هنا** لأن `ssl_verify_result=0`، لكنه يبقى متاحًا عالميًا.
- **الخصوصية/الحمل:** عدد الطلبات لكل فحص قليل ومتسلسل (6 مصادر + تتبّع صفحتين كحد أقصى)، محاولة إعادة واحدة عند الخطأ العابر، وذاكرة 900 ثانية — سلوك مهذّب.
- `news?page=2` (155,725 bytes) موثقة في الملاحظات لكنها ليست في `fetch_urls`، فلا يجلبها الفحص الآلي.
- النطاق القديم في `authorities.json` (`www.srca.org.sa`) غير قابل للحل، و`srca.org.sa` ينتهي بالمهلة، و`uatportal.srca.org.sa` (في رابط PDF داخل إعلان) غير قابل للحل.
- لا توجد مكوّنات مجمّعات ذات صلة لأن `srca` لا تظهر في أي لقطة مجمّع.

## Verdict / الحكم

**`conditional`** — لا يوجد تعارض حالي مع robots.txt (404 = بلا قيود) ولا حظر صريح للزحف الآلي، ولا يوجد محتوى SRCA مُعاد نشره حاليًا. لكن المخاطر قائمة وقابلة للإدارة: شروط الاستخدام تمنع النسخ/إعادة النشر العلني أو التجاري والتخزين/الإطار دون إذن كتابي مسبق وتشترط الإسناد للاستخدام غير الربحي، والبروفايل يستخدم UA عامًا/منتحلًا ولا يفرض robots/Crawl-delay برمجيًا، مع إدراج قديم للنطاق. لذلك لا يجوز رفع الحكم إلى `compliant` قبل معالجة هذه النقاط، وليس `noncompliant` لعدم وجود مخالفة فعلية قائمة (لا مسار محظور ولا إعادة نشر حالية).

## Required changes / Mitigations

**تغييرات مطلوبة:**

1. إزالة ترويسة البروفايل `User-Agent: Mozilla/5.0` واستبدال UA بـ ترويسة وصفية صريحة (مثل `t3meem-archive/1.0` مع رابط/بريد تواصل) بدل متصفح Chrome مزيف.
2. إضافة جلب وتقييم `robots.txt` واحترام RFC 9309 و`Crawl-delay` برمجيًا في `common.py`/`inspect_websites.py`/`verify_site_profile.py`.
3. عدم إعادة استضافة PDF كاملة أو لقطات HTML علنًا لمحتوى `srca.gov.sa` دون موافقة خطية مسبقة؛ الاكتفاء بالعنوان/المقتطف ورابط المصدر الرسمي والإسناد الصريح «المصدر: بوابة هيئة الهلال الأحمر السعودي».
4. تحديث إدراج `_data/authorities.json` من `https://www.srca.org.sa/` إلى `https://www.srca.gov.sa/` وتحديث `sweep_log`.
5. عدم جلب روابط `uatportal.srca.org.sa` (نطاق اختباري غير قابل للحل).
6. تقييد/إيقاف سقوط TLS `-k` لنطاق شهادته سليمة (`ssl_verify_result=0`).

**تدابير مخففة:**

- الإبقاء على معدل الطلبات المنخفض والتسلسلي والتخزين المؤقت المهذّب، وعدم تشغيل حصد متوازٍ مكثف.
- إضافة `page=2` إلى `fetch_urls` إن أريد تغطية الأخبار كاملة.
- مراجعة صفحة الشروط دوريًا (آخر تعديل 16/09/2026) وتقليل مدة التخزين المؤقت لمحتوى srca.
- التواصل عبر `info@srca.org.sa` للحصول على إذن كتابي قبل أي أرشفة علنية/تجارية.

## Evidence quotes / الأدلة المقتبسة

- `robots.txt`:
  - `https://www.srca.gov.sa/robots.txt` → `HTTP 404 Not Found — nginx (996 bytes)`.
  - `https://srca.gov.sa/robots.txt` → `HTTP 404 Not Found — nginx (995 bytes)`.
  - `https://srca.org.sa/robots.txt` → `curl: (28) Connection timed out after 15002 milliseconds`.
  - `https://www.srca.org.sa/robots.txt` → `curl: (6) Could not resolve host: www.srca.org.sa`.
- شروط الاستخدام (`https://www.srca.gov.sa/terms-of-use/`):
  > «فلا يجوز بأي شكل من الأشكال بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو استنساخ أو إعادة طبع أو تحميل أو إعلان أو نقل أو توزيع أو العرض بصورة علنية أو تحرير أو إنشاء أعمال مشتقة من أي مواد أو محتويات من هذه البوابة للجمهور أو لأغراض تجارية، دون الحصول على الموافقة الخطية المسبقة من هيئة الهلال الأحمر السعودي بالمملكة العربية السعودية.»
  > «فيُسمح فقط للمستخدم الشخصي وللاستخدام غير الربحي بالاستفادة من محتوى البوابة وأي معلومات منشورة عليها، مع ضرورة الإشارة إلى أن بوابة هيئة الهلال الأحمر السعودي هي مصدر ذلك المحتوى وتلك المعلومات.»
  > «– استخدام أي وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لبوابة هيئة الهلال الأحمر السعودي.»
  > «– القيام بأي إجراء يفرض حملًا غير معقول أو كبير أو بصورة غير مناسبة على البنية التحتية لبوابة هيئة الهلال الأحمر السعودي.»
  > «– باستثناء ما هو وارد أدناه، يُمنع نقل أو نسخ أي من محتويات بوابة هيئة الهلال الأحمر السعودي، أو إنشاء أي روابط إلكترونية خاصة بها، أو عرض أي منها في إطار.»
- النسخة الإنجليزية (`https://www.srca.gov.sa/en/terms-of-use/`):
  > “Except as otherwise provided, you may not sell, license, rent, modify, copy, reproduce, republish, upload, post, transmit, distribute, publicly display, edit or create derivative works from any material or content from this Portal for public or commercial purposes without the prior written permission of Saudi Red Crescent authority.”
  > “Except as set forth below, caching and links to, and the framing of Saudi Red Crescent authority Portal or any of its contents are prohibited.”
- اتفاقية مستوى الخدمة:
  > «يحظر على زائر منصة خدمات الهلال الأحمر السعودي الدخول إليها بغرض الإضرار بها، أو إفساد أي من محتوياتها.»
- نقاط WP REST (HTTP 200 application/json): `announcements` = 83,188 bytes (عنصران)، `news?page=1` = 259,090 bytes، `news?page=2` = 155,725 bytes، `open-source` = 5,522 bytes (13 عنصرًا)، `search=تعميم` = `[]`.
- الموقع الرئيسي `https://www.srca.gov.sa/` = HTTP 200 (434,917 bytes)، TLS `ssl_verify_result=0`.

## Proof command / أمر الإثبات

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id srca
```

يجب أن يخرج بالرمز 0 ويطبع `OK   srca`.
