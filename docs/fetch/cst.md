# هيئة الاتصالات والفضاء والتقنية (cst) — جلب الوثائق التنظيمية والقرارات الرسمية

## الطريقة الأفضل
الموقع الرسمي <https://www.cst.gov.sa/regulations-and-licenses> مبني على Next.js + Sitecore، ولا يحتوي حاليًا على قسم منفصل للتعاميم باسم `circulars` (المسار `/regulations-and-licenses/regulations/circulars` يعيد صفحة fallback عامة بلا قائمة تعاميم). الإصدارات التنظيمية الرسمية المنشورة لمقدمي الخدمة موجودة في قسمين:

- **الوثائق التنظيمية**: <https://www.cst.gov.sa/regulations-and-licenses/regulations> (109 وثيقة: تنظيمات، إرشادات، أخرى).
- **القرارات**: <https://www.cst.gov.sa/regulations-and-licenses/decisions> (151 قرارًا، منها قرارات اعتماد/تحديث التنظيمات وقرارات تنظيمية وقرارات تصنيف فردية).

أفضل طريقة للحصد الآلي هي مسار بيانات Next.js بصيغة JSON عبر GET:

- <https://www.cst.gov.sa/_next/data/gIhWtOnZJB1TTZOrZdJH3/regulations-and-licenses/regulations.json>
- <https://www.cst.gov.sa/_next/data/gIhWtOnZJB1TTZOrZdJH3/regulations-and-licenses/decisions.json>

وهو يعيد `application/json` (~122–130KB) بنفس بيانات `__NEXT_DATA__` في الصفحة، مع أول 12 سجلًا وحقولًا كاملة (`TotalRecords`، `Records[].Id`، `Name`، `Type`، `Number`، `DecisionNumber`، `DecisionDate`، `Date`، `Subject`، `File[{fileName,fileId}]`، `Description`، `Url`، `OldUrl`، وروابط `/regulations-and-licenses/...`). عند إعادة نشر الموقع يتغيّر `buildId` (`gIhWtOnZJB1TTZOrZdJH3` حاليًا)؛ يُستخرج من `__NEXT_DATA__` أو من `/_next/static/<buildId>/_buildManifest.js`. الصفحتان HTML الرسميتان أعلاه بديل ثابت لا يعتمد على `buildId` رغم أن البطاقات لا تُرسم كروابط `<a>` في HTML وأن أول 12 سجلًا فقط تكون داخل `<script id="__NEXT_DATA__">`.

للحصول على القائمة الكاملة في طلب واحد تستخدم الواجهات الرسمية نفسها التي يستدعيها المتصفح، لكنها **POST فقط**:

```http
POST https://www.cst.gov.sa/api/feature/DocumentsNewResult
Content-Type: application/json

{"lang":"ar","sortAscending":false,"pageNumber":1,"pageSize":200,
 "path":"/regulations-and-licenses/regulations","recordType":"Documents",
 "keyword":"","statusIds":null,"documentSubjectIds":null,
 "documentTypeIds":null,"startDate":"","endDate":""}
```

وتعيد `TotalRecords=109` و`Records[]` بالحقول `Id, Name, Type, Date, Subject, File[].{FileName,FileId}, Number, DecisionNumber, DecisionDate, Description, Url, OldUrl`. وبالمثل:

```http
POST https://www.cst.gov.sa/api/feature/DecisionsNewResult
```

بنفس البنية (مع `path` للقرارات و`recordType: "Decisions"`) وتعيد `TotalRecords=151`. و`PublicConsultationsNewResult` يعيد 46 مرئيات عموم (لا تُعد تعاميم). هذه الواجهات لا تقبل GET وتعيد `{"error":"HTTP method is not allowed."}`.

للحصول على **رابط** ملف PDF الرسمي (للاستشهاد فقط — بلا تنزيل أو إعادة استضافة) من `File[].fileId`:

```text
GET https://www.cst.gov.sa/api/feature/GetPdfUrl?documentId=<Id>&fileId=<FileId>&lang=ar
→ {"Success":true,"FileUrl":"-/media/<hash>.pdf"}
```

مثال: `documentId=1631&fileId=32c3dcd7-339c-40fa-9877-ec070deb7e2e&lang=ar` يعيد `https://www.cst.gov.sa/-/media/59A8B09C51B1433485DA604C0CEB2284.pdf` (HTTP 200، `application/pdf`، ~1.36MB).

## الأدلة والروابط المكتشفة
- الوثائق التنظيمية (109): أحدث وثيقة «تنظيمات تعرفة خدمات الاتصالات بالتجزئة» (Id 1631، `Number=RM05`، `DecisionNumber=3-202-2026`، `DecisionDate=04-11-2026`):
  <https://www.cst.gov.sa/regulations-and-licenses/regulations/retail-telecom-services-tariff-regulations-1631>
  وتحتوي على ملفين: «تنظيمات تعرفة خدمات الاتصالات بالتجزئة.pdf» و«سجل التغييرات ...pdf».
- القرارات (151): أحدث قرار «اعتماد تحديث تنظيمات تعرفة خدمات الاتصالات بالتجزئة» (Id 1574، `DecisionNumber=3-202-2026`، `DecisionDate=04-11-2026`، `EffectiveDate=20-01-2027`):
  <https://www.cst.gov.sa/regulations-and-licenses/decisions/approval-of-update-retail-telecom-services-tariff-1574>
- أمثلة تنظيمية أخرى من القائمة: «إلغاء تكلفة التوصيل الانتهائي لخدمات أرقام المشاركة في التكلفة (9200) بين مقدمي الخدمة» <https://www.cst.gov.sa/regulations-and-licenses/decisions/removing-cost-of-terminal-connection-for-cost-sharing-444>، و«تنظيمات وعاء صافي إيرادات الاتصالات لمقدمي الخدمة المرخص لهم» <https://www.cst.gov.sa/regulations-and-licenses/regulations/Document-442>، و«الإطار التنظيمي للأمن السيبراني لمقدمي الخدمة في قطاع الاتصالات وتقنية المعلومات» <https://www.cst.gov.sa/regulations-and-licenses/regulations/cybersecurity-regulatory-framework-crf-for-service-providers-413>.
- الروابط القديمة `.../Document-1631` و`.../Regulation-1574` تعيد HTTP 200 بعد تحويل 301 إلى مسار الـslug الحديث.
- لا توجد خلاصة RSS/Atom: `/rss.xml` و`/en/rss.xml` و`/rss` و`/atom.xml` و`/feeds` و`/media-center/rss.xml` و`/ar/rss.xml` كلها 404 (بعضها يعيد 301 ثم 404)، ولا يوجد `<link rel="alternate">` للخلاصات.
- `robots.txt` يسمح بـ `/` ويعلن `Sitemap: https://www.cst.gov.sa/sitemap.xml`. خريطة الموقع فهرس من 13 صفحة بإجمالي 12,784 رابطًا، وتشمل 151 صفحة قرارات و144 صفحة وثائق تنظيمية و4,364 صفحة «public-announcements» (قرارات لجنة النظر في المخالفات، وليست تعاميم تنظيمية)، ولا تفصل التعاميم.
- صفحة `/about/public-announcements` هي «قرارات لجنة النظر في المخالفات» فقط، والبحث الداخلي `POST /api/feature/Search/SearchResult` بكلمة «تعميم» يعيد 0 نتائج.
- TLS يتحقق عاديًا دون `tls_insecure`، ولا توجد ترويسات مطلوبة أو WAF؛ يُستخدم عبر `common.fetch_page` الوكيل الوصف الصادق `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)` — لا يُنتحل متصفح ولا تُضاف ترويسات تخفي الهوية.

## الامتثال وسياسة الأرشيف (link-only)
- `robots.txt` المضيف يسمح بـ `Allow: /` (مع `Disallow` لـ`/admin/` و`/login/` فقط) وبلا Crawl-delay؛ يُطبّق برمجيًا وفق RFC 9309 (longest-match للوكيل الصادق) داخل `common.fetch_page` مع احترام أي Crawl-delay مستقبلي، وتُراقب التغيّرات دوريًا.
- شروط الاستخدام لا تمنع الزحف الآلي صراحةً لكنها تمنع الحمل غير المعقول ونسخ/استنساخ/إعادة نشر/توزيع/استخدام تجاري لمحتويات الموقع دون موافقة مسبقة (عدا الاقتباس العلمي/البحثي/التوعوي مع الإحالة). لذلك:
  - **الأرشيف link-only**: العنوان/التاريخ/الرابط الرسمي + إسناده إلى «هيئة الاتصالات والفضاء والتقنية»؛ لا تُحفظ ولا تُنشر PDF/HTML كاملة (بما فيها اللقطات) دون موافقة كتابية مسبقة؛ لا تُحقّل حقول `pdf`/`html`/`img`؛ لا تُشغَّل خطوط `sync_originals`/`auto_ingest`/`uqn_issue` لهذا المضيف.
  - لا تنزيل تلقائي لملفات `/-/media/*.pdf`؛ واجهة `GetPdfUrl` للاستشهاد بالرابط الرسمي فقط.
  - عند استخدام واجهات POST العامة: الحد الأدنى المطلوب فقط (مثل `pageSize=200` لمرة واحدة)، وبلا استدعاء أي endpoint غير عام، وبلا زحف كامل لـ`sitemap.xml` أثناء الفحص.
  - الوتيرة منخفضة مع كاش 900 ثانية و`retries=1` (ضبط `common.py` الافتراضي).
  - عند تغيّر `buildId` (404 من `/_next/data/...`) يُعتمد الصفحتان HTML الرسميتان دون توسيع نطاق الجلب.
  - روابط مباشرة لموقع الهيئة تُنشر بحذر وفق شروط الاستخدام (سياق متوافق الأهداف/إذن مسبق عند الحاجة) ودون إيحاء برعاية أو اعتماد رسمي؛ بيانات البوابة المفتوحة لا تُحرَّف ويُشار إلى رابط البوابة ولا تُستخدم سياسيًا أو مخالفًا للأنظمة.

## القيود
- **لا يوجد قسم «تعاميم تنظيمية» مستقل حاليًا**؛ يجب الجمع بين الوثائق التنظيمية والقرارات وتصفية المحتوى التنظيمي العام. يجب استبعاد القرارات الفردية (مثل تصنيف شركة معينة كمقدم خدمة مسيطر أو الموافقة على العرض المرجعي لشركة STC/center3) ومرئيات العموم.
- واجهات `DocumentsNewResult`/`DecisionsNewResult` هي POST ولا تقبل GET، لذا لا يمكن استخدامها كـ`fetch_url` مباشر لأداة `inspect_websites.py` المكتفية بـGET؛ استخدمها في هارفيستر مخصص أو استخدم مسار Next.js JSON للصفحة الأولى.
- مسار `/_next/data/<buildId>/...` يتغير `buildId` عند إعادة نشر الموقع؛ عند 404 حدّثه من الصفحة أو استخدم الصفحات HTML الثابتة.
- الصفحات HTML تعرض أول 12 سجلًا فقط داخل `__NEXT_DATA__` ولا ترسم البطاقات كروابط `<a>` في HTML الثابت؛ `?page=2` لا يغيّر النتيجة من الخادم والترقيم يتم عبر JavaScript.
- `sitemap.xml` ضخم (12,784 رابطًا) ولا يميز التعاميم؛ لا توجد خلاصة RSS/Atom ولا حاجة إلى TLS fallback.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id cst --live
```
