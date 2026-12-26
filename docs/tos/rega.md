# تدقيق شروط الاستخدام وrobots لجهة rega — الهيئة العامة للعقار

**الجهة:** الهيئة العامة للعقار (`rega`) — الموقع الرسمي <https://rega.gov.sa/> — تاريخ التدقيق: 2026-12-26  
**الحكم:** `conditional`

## Approach / المنهج

فُحص البروفايل `_data/fetch_profiles/rega.json`، و`docs/fetch/rega.md`، ومدخل `rega` في `_data/authorities.json` (method=manual، listing=https://rega.gov.sa/)، و`_data/feeds.json` (لا يوجد فيه أي خلاصة لـ rega)، و`_data/inspection_state.json`، و`_data/coverage.json`، و`_data/circulars.json` و`_data/manual_items.json`، والسكربتات التي تلمس الموقع أو تتحكم بجلبه: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`. كما فُحصت لقطات المجمّعات (`_data/arbiter_items.json`، `_data/bawadir_window.json`، `_data/watch_state.json`) للتأكد من عدم ظهور rega فيها. لم يُعدَّل أي سكربت أو بروفايل.

**جرد المصادر والمسارات الحية المستخدمة (المضيف الوحيد: rega.gov.sa):**
- `https://rega.gov.sa/` (الصفحة الرئيسية / listing في `authorities.json`؛ HTTP 200، 337,440 bytes).
- `https://rega.gov.sa/media-center/%D8%A7%D9%84%D8%AA%D8%B9%D8%A7%D9%85%D9%8A%D9%85/` (صفحة التعاميم الرسمية في `fetch_urls[0]` بترويسة `User-Agent: Mozilla/5.0 ... Chrome/131.0.0.0 Safari/537.36`؛ HTTP 200، 238,277 bytes، 185 رابطًا، 6 بطاقات و5 روابط PDF فريدة).
- الروابط الخمسة المكتشفة تحت `/media/...pdf` (الملفات نفسها لم تُنزّل كاملة؛ اختبار `Range: bytes=0-1023` لكل منها أعاد HTTP 206 `application/pdf` و1,024 bytes وبترويسة `%PDF-1.7`).
- `https://rega.gov.sa/rss` (مكتشف في البروفايل؛ HTTP 200، 722,715 bytes، RSS 2.0، 497 عنصرًا، عنصر «التعاميم» يشير لصفحة القسم فقط بلا PDFs).
- `https://rega.gov.sa/sitemap` (معلن في robots.txt ومذكور في البروفايل؛ HTTP 200، 589,816 bytes، 964 رابط `<loc>`، يحوي صفحة التعاميم فقط بلا PDFs).
- صفحات الاكتشاف في `inspect_websites.py` (`follow=2`): محاكاة `select_discovery_links` على HTML الحية لصفحة التعاميم أعادت `https://rega.gov.sa/media-center/التعاميم/` و`https://rega.gov.sa/الأنظمة-والقرارات/` (الأخيرة HTTP 200، 220,972 bytes)؛ وسجل الفحص السابق يضم الرئيسية وصفحة التعاميم والأنظمة والقرارات.
- المرشح الإنجليزي `/en/media-center/circulars/` يُسجّل كرابط مرشح من رابط «English» لكن `select_discovery_links` يستثني نص English فلا يجلبه.
- لا يوجد في `_data/feeds.json` أي feed لـ rega، ولا SharePoint `_api`، ولا Strapi، ولا `_next/data`، ولا search proxy، ولا واجهة JSON مستخدمة. المضيف `www.rega.gov.sa` غير مستخدم (يحوّل 301 إلى `https://rega.gov.sa/`)، و`open.data.gov.sa` رابط خارجي في التذييل فقط.
- **المجمّعات:** `rega` غير موجودة في `arbiter_items.json`، ولا في `bawadir_window.json` (مفاتيح `regulator` لا تشمل rega)، ولا في `watch_state.json → rufof` (sama/ia/moj/momah/hrsd فقط)؛ لذلك لا تُضاف مكوّنات arbiter/bawadir/rufof لهذه الجهة.

## Robots.txt

`https://rega.gov.sa/robots.txt` بوكيل متصفح → **HTTP 200** `text/plain`، **104 bytes**، `Last-Modified: Thu, 24 Dec 2026 19:43:11 GMT`:

```text
Sitemap: https://rega.gov.sa/sitemap
User-agent: *
Disallow: /Data/
Disallow: /JsonFile/
Disallow: /csv/
```

- لا توجد أي قاعدة `Allow` ولا `Crawl-delay` (وبالتالي `crawl_delay_seconds=null`).
- **تقييم RFC 9309 longest-match:** المجموعة `User-agent: *` تنطبق على كلٍّ من `common.UA` (`Mozilla/5.0 ... Chrome/122.0 Safari/537.36`) وUA البروفايل (`Chrome/131.0.0.0`). قواعد `Disallow` هي بادئات `/Data/` و`/JsonFile/` و`/csv/` فقط. جميع المسارات المستخدمة — `/`، `/media-center/التعاميم/` (بصيغته المرمّزة وغير المرمّزة)، `/media/...pdf`، `/rss`، `/sitemap`، `/الأنظمة-والقرارات/` — **لا تطابق أي Disallow فهي مسموحة**، ولا يوجد أي مسار مستخدم محجوب.
- **WAF:** طلب `robots.txt` أو الصفحة الرئيسية أو صفحة التعاميم أو `/rss` أو `/sitemap` أو صفحة الخصوصية بـ `curl` الافتراضي (بلا UA متصفح) يعيد **HTTP 503** بحجم 246 bytes ونص «Request Rejected». بوكيل متصفح يعيد 200. `https://www.rega.gov.sa/robots.txt` يحوّل 301 إلى `https://rega.gov.sa/` (الصفحة الرئيسية) وليس إلى robots.txt، والمضيف المستخدم هو `rega.gov.sa` فقط.
- TLS لـ rega.gov.sa صالح ومتحقق عاديًا دون `-k` (`tls_insecure=false`).

## Terms of Service / شروط الاستخدام

صفحة الشروط الرسمية موجودة في تذييل الموقع: **<https://rega.gov.sa/الأحكام-والشروط/>** (HTTP 200، 231,298 bytes، آخر تعديل 2025/08/03) ونسختها الإنجليزية **<https://rega.gov.sa/en/terms-and-conditions/>** (200، 186,988 bytes). كما فُحصت: سياسة الاستخدام الآمن `/سياسة-الإستخدام-الآمن/` (200، 221,644 bytes)، سياسة الخصوصية `/privacy-policy/` (200، 238,804 bytes) و`/en/privacy-policy/` (200)، البيانات المفتوحة `/البيانات-المفتوحة/` (200، 246,163 bytes)، سياسة المشاركة الإلكترونية `/الهيئة/eparticipation/سياسة-المشاركة-الإلكترونية/` (200، 234,985 bytes)، اتفاقية مستوى الخدمة `/الهيئة/اتفاقية-مستوى-الخدمة/` (200)، سياسة إمكانية الوصول `/الهيئة/سياسة-إمكانية-الوصول/` (200)، النشرات البريدية `/media-center/النشرات-البريدية/` (200)، صفحة تملك غير السعوديين `/rega-services/platforms/non-saudi-real-estate-ownership-in-saudi-arabia/` (200)، ومنصة البيانات الوطنية `https://open.data.gov.sa/ar/home` (200، وrobots.txt لديها `Allow: /`).

**مقتطفات حرفية مهمة:**
- **المادة (8) حقوق الملكية الفكرية — الأحكام والشروط:** «فلا يجوز بيع، أو ترخيص، أو تأجير، أو تعديل، أو نسخ، أو استنساخ، أو إعادة طبع، أو تحميل، أو إعلان، أو نقل، أو توزيع، ، أو تحرير، أو عرض، أو إنشاء أعمال مشتقة من أي محتويات من هذه - سواء لأغراض تجارية أو غير ذلك من الأغراض- ويستثنى من ذلك من يحصل على موافقة الهيئة العامة للعقار الخطية.»
- **English Article 8:** «Therefore, you may not sell, license, lease, modify, copy, reproduce, reprint, download, advertise, transmit, distribute, edit, display, or create derivative works from any of this content—whether for commercial or other purposes—unless you have obtained written consent from REGA.»
- **المادة (2) قيود الاستخدام:** «حماية موقع الهيئة العامة للعقار: عدم إساءة استخدام الموقع والإضرار بمحتواها أو بنيتها التحتية. تجنب الاضرار: عدم القيام بأي إجراءات قد تؤدي الى إلحاق الضرر بموقع الهيئة العامة للعقار أو تعطيل وظائفها... عدم التعديل: عدم تغيير محتوى موقع الهيئة العامة للعقار أو تعطيله بأي شكل من الأشكال. حماية خطوط الاتصال: عدم تعطيل خطوط الاتصال الاعتيادية بأي وسيلة كانت.»
- **سياسة الاستخدام الآمن:** «استخدام أية وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لبوابة الهيئة. القيام بأي إجراء يفرض حملاً غير معقول أو كبير أو بصورة غير مناسبة على البنية التحتية لبوابة الهيئة.»
- **سياسة المشاركة الإلكترونية — حقوق النسخ:** «ولا يجوز بأي حال من الأحوال استخدام، أو إعادة إنتاج، أو الطباعة غير المصرح بها لأي من المعلومات، والمواد، وحقوق الملكية الخاصة الواردة دون اذن من الهيئة العامة للعقار، ويُسمح بالاستخدام الشخصي فقط ضمن الضوابط المحددة، مع الحفاظ على هوية ومصدر المحتوى.»
- **البيانات المفتوحة:** «منصة توفر سجلات ومؤشرات إحصائية دورية للقطاع العقاري قابلة للاطلاع والتحميل، مع إتاحة خدمة تقديم طلبات بيانات محددة لخدمة المستفيدين والباحثين» — لا يرد ترخيص إعادة استخدام صريح ولا ترخيص لملفات التعاميم/PDF.
- **التذييل:** «جميع الحقوق محفوظة للهيئة العامة للعقار © 2026».

**الخلاصة البندية:** لا يوجد بند صريح يذكر الحصد أو الزحف أو الروبوتات أو data mining، لكن المادة (8) تمنع صراحة النسخ/الاستنساخ/إعادة الطبع/التحميل/النقل/التوزيع/العرض/إنشاء أعمال مشتقة من أي محتوى **سواء لأغراض تجارية أو غيرها** دون موافقة خطية، وسياسة المشاركة الإلكترونية تقصر النسخ على الاستخدام الشخصي مع حفظ المصدر، وسياسة الاستخدام الآمن تمنع اعتراض التشغيل وفرض حمل غير معقول. سياسة الخصوصية واتفاقية مستوى الخدمة وإمكانية الوصول والنشرات البريدية لا تمنع الحصد.

## Findings / النتائج

1. **Robots متسامح:** كل المسارات المستخدمة مسموحة وفق RFC 9309، ولا يوجد Crawl-delay ولا مسار محجوب. `robots.txt` يعيد 503 لـ curl الافتراضي و200 بوكيل متصفح.
2. **UA مزيف وتجاوز WAF:** `common.UA` يستخدم Chrome/122 وهميًا، والبروفايل يرسل Chrome/131.0.0.0 وهميًا؛ لا هوية `t3meem` ولا جهة اتصال. إرسال UA متصفح هو ما يتجاوز رفض WAF (503 «Request Rejected»).
3. **قيود حقوق النشر الصريحة:** المادة (8) واسعة جدًا وتمنع حتى التحميل/النسخ/إعادة التوزيع لغير الأغراض التجارية دون موافقة خطية؛ وسياسة المشاركة الإلكترونية تقصر النسخ على الاستخدام الشخصي مع الإسناد. هذا يجعل أي إعادة استضافة مستقبلية لملفات PDF أو لقطات HTML مخالفة واضحة.
4. **لا إعادة استضافة حالية:** `_data/circulars.json` (50 عنصرًا) و`_data/manual_items.json` لا يذكران rega، ولا يوجد مجلد `assets` ولا ملفات PDF/HTML من rega في المستودع. `inspect_websites.py` يجلب صفحات HTML الرسمية فقط ويسجل الروابط/العناوين/البصمات، و`EXCLUDE_EXT` يمنع تنزيل PDF؛ لذلك لا يوجد خرق فعلي حالي للمادة (8).
5. **لا endpoints داخلية:** لا SharePoint `_api` ولا Strapi ولا `_next/data` ولا search proxy، ولا تجاوز CAPTCHA/تسجيل دخول/جدار دفع. المصدر صفحة HTML عامة و/rss و/sitemap.
6. **TLS:** التحقق عادي (`tls_insecure=false`) ولم يُستخدم `curl -k`، لكن `common.fetch_page` فيه `insecure_fallback=True` يسقط تلقائيًا إلى `-k` عند أي خطأ شهادة (خطر عام).
7. **الوتيرة:** كاش 900 ثانية، `retries=1` (محاولتان)، تايم أوت 20–35 ثانية، وعدد قليل من طلبات HTML لكل جهة في الدورة؛ `inspect_websites.py` يستخدم `ThreadPoolExecutor` بـ12 خيطًا على مستوى جميع الجهات. لا يوجد فحص برمجي لـ robots/Crawl-delay ولا تأخير صريح لكل مضيف.
8. **لا تغطية مجمّعة لـ rega:** لا عناصر rega في arbiter/bawadir/rufof. **GLOBAL/SHARED:** `bawadir_probe.py` و`watch_indexes.py` يسحبان bawadir.io وrufof.com آليًا رغم أن شروط bawadir.io البند 8(b) تمنع «scrape, crawl, or use any robot or automated means to access the Service» وشروط rufof.com البند 6 تمنع «سحب المحتوى آليًا (Scraping) أو نسخه بالجملة بأي وسيلة»؛ تُسجَّل كمسألة مشتركة منفصلة لا تحدد حكم rega.

## Verdict / الحكم

**`conditional`** — لا يوجد مسار محجوب في robots.txt (كل المسارات المستخدمة مسموحة بلا Crawl-delay)، ولا إعادة نشر فعلية لمحتوى rega في الأرشيف الحالي (0 عناصر و0 ملفات PDF/HTML معاد استضافتها)، ولا بند صريح يمنع الحصد الآلي بعبارة مباشرة. لكن المخاطر متوسطة وتحتاج معالجة/توثيقًا: المادة (8) تمنع صراحة النسخ/التحميل/إعادة التوزيع لأي غرض دون موافقة خطية، وUA مزيف لتجاوز WAF، وغياب فحص robots/Crawl-delay برمجيًا، واحتمال `curl -k` عبر `insecure_fallback` (لم يُستدعَ؛ TLS صالح). لذلك الحكم `conditional` لا `compliant`، ولا يُرقّى إلى `noncompliant` لعدم وجود إعادة نشر أو مسار محجوب أو منع صريح للحصد.

## Required changes / Mitigations

**مطلوب:**
- عدم تنزيل أو إعادة استضافة ملفات PDF أو لقطات HTML الكاملة لـ rega.gov.sa علنًا؛ الاكتفاء بالروابط الرسمية والإسناد وحفظ `source`، وطلب موافقة خطية من الهيئة العامة للعقار قبل أي أرشفة/إعادة نشر فعليّة وفق المادة (8).
- استبدال User-Agent المزيف (Chrome/131 في البروفايل وChrome/122 في `common.py`) بوكيل وصفي مثل `t3meem-archive/1.0 (+contact)`؛ إن استمر WAF في رفضه بـ503 فيجب التنسيق مع الهيئة/طلب إذن بدل الاعتماد الدائم على انتحال متصفح.
- إضافة فحص برمجي لـ `robots.txt` واحترام `Disallow` و`Crawl-delay`/تأخير مهذب قبل أي طلب لـ rega.gov.sa.
- تقييد أو تعطيل `insecure_fallback` (`curl -k`) لمضيف rega.gov.sa لأن شهادته صالحة.
- الإبقاء على وتيرة منخفضة وعدم إضافة تنزيل تلقائي لملفات PDF أثناء الفحص، ومراجعة الشروط وrobots دوريًا.
- إصلاح المخالفتين المشتركتين لـ `bawadir_probe.py`/`watch_indexes.py` بشكل منفصل (GLOBAL/SHARED).

**تخفيفات قائمة:**
- الأرشيف الحالي خالٍ من أي عنصر/ملف لـ rega؛ لا توجد إعادة نشر عامة.
- `inspect_websites.py` يجلب صفحات HTML فقط ويسجل الروابط/العناوين/البصمات دون تنزيل PDFs أو حفظ HTML كامل.
- كل المسارات المستخدمة مسموحة في robots.txt وبلا Crawl-delay.
- الكاش 900 ثانية و`retries=1` وتايم أوت 20–35 ثانية وطلبات قليلة لكل جهة، دون CAPTCHA/login/endpoint داخلي.
- TLS متحقق عاديًا دون `-k`؛ الحفاظ على رابط المصدر الرسمي وإسناد الهيئة في أي عنصر مستقبلي.

## Evidence quotes

```text
# https://rega.gov.sa/robots.txt (HTTP 200, text/plain, 104 bytes, Last-Modified: Thu, 24 Dec 2026 19:43:11 GMT)
Sitemap: https://rega.gov.sa/sitemap
User-agent: *
Disallow: /Data/
Disallow: /JsonFile/
Disallow: /csv/
```

```text
# https://rega.gov.sa/robots.txt بلا User-Agent متصفح (curl الافتراضي)
HTTP/1.1 503 Service Unavailable
Content-Type: text/html; charset=utf-8
Content-Length: 246
<html><head><title>Request Rejected</title></head><body>The requested URL was rejected. Please consult with your administrator...
```

```text
# https://rega.gov.sa/الأحكام-والشروط/ (HTTP 200, 231,298 bytes) — المادة (8)
فلا يجوز بيع، أو ترخيص، أو تأجير، أو تعديل، أو نسخ، أو استنساخ، أو إعادة طبع، أو تحميل، أو إعلان، أو نقل، أو توزيع، ، أو تحرير، أو عرض، أو إنشاء أعمال مشتقة من أي محتويات من هذه - سواء لأغراض تجارية أو غير ذلك من الأغراض- ويستثنى من ذلك من يحصل على موافقة الهيئة العامة للعقار الخطية.
```

```text
# https://rega.gov.sa/en/terms-and-conditions/ (HTTP 200, 186,988 bytes) — Article 8
Therefore, you may not sell, license, lease, modify, copy, reproduce, reprint, download, advertise, transmit, distribute, edit, display, or create derivative works from any of this content—whether for commercial or other purposes—unless you have obtained written consent from REGA.
```

```text
# https://rega.gov.sa/سياسة-الإستخدام-الآمن/ (HTTP 200, 221,644 bytes)
استخدام أية وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لبوابة الهيئة.
القيام بأي إجراء يفرض حملاً غير معقول أو كبير أو بصورة غير مناسبة على البنية التحتية لبوابة الهيئة.
```

```text
# https://rega.gov.sa/الهيئة/eparticipation/سياسة-المشاركة-الإلكترونية/ (HTTP 200, 234,985 bytes)
ولا يجوز بأي حال من الأحوال استخدام، أو إعادة إنتاج، أو الطباعة غير المصرح بها لأي من المعلومات، والمواد، وحقوق الملكية الخاصة الواردة دون اذن من الهيئة العامة للعقار، ويُسمح بالاستخدام الشخصي فقط ضمن الضوابط المحددة، مع الحفاظ على هوية ومصدر المحتوى.
```

```text
# https://rega.gov.sa/ (HTTP 200, 337,440 bytes) — التذييل
جميع الحقوق محفوظة للهيئة العامة للعقار © 2026
```

```text
# https://bawadir.io/en/terms (HTTP 200, 23,919 bytes) — GLOBAL/SHARED
8. Acceptable use You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.
```

```text
# https://rufof.com/الشروط-والأحكام (HTTP 200, 97,877 bytes) — GLOBAL/SHARED
6 . ما لا يجوز يلتزم المستخدم بعدم: سحب المحتوى آليًا (Scraping) أو نسخه بالجملة بأي وسيلة، أو إعادة نشره أو بيعه، أو بناء خدمة منافسة عليه، أو استعماله في تدريب نماذج الذكاء الاصطناعي.
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id rega
```
