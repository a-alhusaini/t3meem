# الهيئة العامة للطيران المدني (gaca) — جلب التعاميم من صفحة الأنظمة واللوائح الرسمية

## الطريقة الأفضل
صفحة قسم **التعاميم** الرسمية:

```
GET https://gaca.gov.sa/rules-and-regulations-category?searchKey=&Category=Circulars
```

تعيد الصفحة استجابة HTML كاملة (HTTP 200، نحو 850KB) دون JavaScript أو ترويسات خاصة، وتحتوي **جميع التعاميم الـ281** (280 مسار PDF فريدًا) في طلب واحد. لا حاجة إلى ترقيم أو طلب AJAX منفصل. تعرض الصفحة بطاقات HTML لكل تعميم (العنوان + رابط PDF + رابط صفحة التفاصيل)، كما تتضمن النسخة المنظمة نفسها داخل كائن JavaScript رسمي:

```js
window.lawsData.SelectedCategory.SubCategories[].Files[]
// حقول كل عنصر: ItemId, ItemName, Title, ItemUrl, FileUrl, FileType, Index
```

يمكن استخراج JSON المضمّن بمطابقة `SelectedCategory:` ثم `json.JSONDecoder().raw_decode(...)`، أو حصد روابط PDF والعناوين مباشرة من HTML. روابط الملفات تكون بالشكل `/-/media/Files/PDF/LawsAndRegulation/...pdf?as=0&hash=...`، وروابط التفاصيل بالشكل `/rules-and-regulations-category/circulars/<subcategory>/<slug>`.

تُضاف صفحة **الإعلانات الهامة** الرسمية:

```
GET https://gaca.gov.sa/ar/announcements
```

لأنها تنشر تعليمات موسمية/إعلانات مهمة (مثل تعليمات الحج والعمرة 1447/1448) قد لا تكون كلها ضمن قائمة التعاميم. لا ترويسات متصفح ولا انتحال هوية: يكفي الوكيل الوصفي الأمين `User-Agent: t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)` الذي ترسله `common.fetch_page` (يبقى `headers: []` في البروفايل).

## الأدلة والأقسام المكتشفة
الأقسام الفرعية داخل `Category=Circulars` وعدد عناصرها:

| القسم الفرعي | المعرّف | العدد |
|---|---|---:|
| تعاميم السلامة والاستدامة البيئية | `safety and environment Circulars` | 13 |
| تعاميم النقل الجوي | `Air Transport Facilitations Circulars` | 241 |
| تعاميم تجربة وحقوق المستفيد | `Customer Rights Circulars` | 4 |
| التعاميم الاقتصادية | `Economics Circulars` | 15 |
| تعاميم الطيران العام | `General Aviation Circulars` | 2 |
| التعليمات والأطر الزمنية لنقل الحجاج والمعتمرين جوا | `guide-hajj-umrah-flight-instructions-timelines` | 6 |
| **الإجمالي** | | **281** |

- الإجمالي 281 عنصرًا و**280 مسار PDF فريدًا**؛ يوجد تكرار واحد لملف `Importance--Commitment-GACA-Regulations.pdf` في قسم السلامة بحالتين/hashين، لذا يُفضّل إزالة التكرار حسب مسار URL دون query.
- أمثلة على روابط تعاميم مكتشفة:
  - «(11599/5) اعتماد المسمى الجديد لمطاري الأحساء الدولي وحائل الدولي» — <https://gaca.gov.sa/-/media/Files/PDF/LawsAndRegulation/Circulars/Air-Transport-Facilitation-Circulars/al-ahsa-hail-airports-renaming-circular.pdf?as=0&hash=223C17F95B1A498C887D695782B00686>
  - «(10236) تعليمات إصدار تصاريح الرحلات التجارية المنتظمة» — <https://gaca.gov.sa/-/media/Files/PDF/LawsAndRegulation/Facilitation/10236-permits-scheduled-commercial-flights.pdf?as=0&hash=A47CCC311C20FBA99EEE7CED1AB5A632>
  - «(66294/4) إرسال بيانات المسافرين (APP/PNR/DCS/APIS) لجميع الرحلات إلى نظام تسجيل المسافرين في المركز الوطني لأمن المسافرين» — <https://gaca.gov.sa/-/media/Files/PDF/LawsAndRegulation/Circulars/Air-Transport-Facilitation-Circulars/283.pdf?as=0&hash=535762BD31F53BE88BAC597FF58224B0> (صفحة التفاصيل: <https://gaca.gov.sa/rules-and-regulations-category/circulars/air-transport-facilitations-circulars/283>)
  - «الالتزام باللائحة التنفيذية لسلامة الطيران الجزء 109 للنقل الآمن للمواد الخطرة…» — <https://gaca.gov.sa/-/media/Files/PDF/LawsAndRegulation/Aviation-Safety-and-Environmental-Sustainability/regulatory-circulars/Comply-with-the-General-Authority-of-Civil-Aviation-Regulation-Part-109-for-the-Safe-Transport-of-Da.pdf?as=0&hash=D585B5123EA6C110F09FFEC233CBBA12>
  - «تعميم للناقلات الجوية للالتزام بلائحة حماية حقوق المسافرين الجديدة» — <https://gaca.gov.sa/-/media/Files/PDF/LawsAndRegulation/Circulars/Circular-for-Airlines-to-view-the-new-passenger-rights.pdf?as=0&hash=D7B65F541BD90713495F3C935C618991>
  - «تعميم بشأن آلية تسوية اجر خدمات الهيئة العامة للطيران المدني» — <https://gaca.gov.sa/-/media/Files/PDF/LawsAndRegulation/Circulars/The-Settlement-Procedures-of-GACA-Service-Charges.pdf?as=0&hash=058F594D12FCE982F8B6666935178427>
  - «السماح للشركات الأجنبية المشغّلة للطائرات الخاصة (بالطلب) بنقل الركاب داخل المملكة» — <https://gaca.gov.sa/-/media/Files/PDF/LawsAndRegulation/Circulars/Other-Circulars/Cbotage-Circular.pdf?as=0&hash=82956EA7D2334CF639EDCAC99AE7927B>
  - «تعليمات نقل الحجاج عبر الجو 1448هـ / 2027 م» — <https://gaca.gov.sa/-/media/Files/PDF/LawsAndRegulation/Circulars/hajj-nd-umrah/hajj-air-transport-instructions-2027.pdf?as=0&hash=E51DD79CD3C330FBB3491A661482EFAF>
  - «الإطار الزمني لتشغيل رحلات الحج خلال موسم 1448هـ / 2027م» — <https://gaca.gov.sa/-/media/Files/PDF/LawsAndRegulation/Circulars/hajj-nd-umrah/hajj-flight-operations-time-frame-2027-1448-ar.pdf?as=0&hash=A43A6862C1E17A0AFD4D08BC13EC2830>
- ملفات PDF تعيد `Content-Type: application/pdf` وحالة 200 (مثال `283.pdf` بحجم 1,512,307 بايت و4 صفحات، وملف تعليمات الحج 2027 بحجم 9,386,842 بايت).
- صفحة `/ar/announcements` تعيد HTTP 200 (~94KB) وفيها 8 بطاقات إعلانات و5 ملفات PDF فريدة، منها تعليمات الحج 1448هـ/2027م، والإطار الزمني لرحلات الحج 1448هـ/2027م، وتعليمات نقل المعتمرين 1447هـ/2026م.
- لا توجد خلاصة RSS/Atom: `/rss` و`/ar/rss` و`/feed` تعيد صفحة 404 بصيغة HTML مع حالة HTTP 200 (soft 404)، و`/rss.xml` و`/atom.xml` تعيدان 404.
- `robots.txt` يشير إلى `https://gaca.gov.sa/sitemap.xml`، لكن الخريطة تضم 45 عنوان صفحة فقط ولا تسرد صفحة التعاميم أو ملفات PDF.
- واجهات رسمية مكتشفة: `GET /LawsAndRegulations/GetSubCategories?category=Circulars` يعيد JSON (المصفوفة تحتوي `Text` و`Value`) لأسماء الأقسام الستة فقط؛ و`POST /LawsAndRegulations/GetCategoryItems` بالحقول `searchCriteria.Category` و`searchCriteria.SubCategory` و`searchCriteria.SearchKey` يعيد HTML fragment (~593KB) وليس JSON. لا توجد واجهة JSON عامة لقائمة التعاميم؛ الحل الأبسط هو صفحة `Category=Circulars` التي تتضمن القائمة كاملة و`window.lawsData` المنظم.

## القيود
- الصفحة كبيرة (~850KB) وتحتوي كل التعاميم في طلب واحد؛ استخدم طلبًا واحدًا وتخزينًا مؤقتًا.
- لا تحمل البطاقات أو `window.lawsData` تاريخ نشر؛ بعض العناوين فقط تحمل رقم التعميم/السنة الهجرية. صفحة التفاصيل تعرض «تاريخ آخر تحديث لمحتوى الصفحة» وليس تاريخ الإصدار، لذا يلزم قراءة تاريخ PDF عند الحاجة.
- معامل `SubCategory` في طلب GET يُتجاهل ويعيد جميع الـ281 عنصرًا؛ الفلترة الفعلية تتم عبر POST `GetCategoryItems`، لكن لا حاجة إليها لأن الصفحة الكاملة متاحة في GET واحد.
- الموقع مبني على ASP.NET/Sitecore، وبعض المسارات غير الموجودة تعيد صفحة 404 مع HTTP 200 (soft 404)؛ يجب التحقق من العنوان/المحتوى لا من رمز الحالة وحده.
- شهادة TLS لا تكتمل سلسلتها في بيئة الفحص (`curl` الصارم يفشل بـ `unable to get local issuer certificate`). التحقق الصارم هو الافتراضي ولا يوجد سقوط صامت إلى `-k`؛ إن لزم التجاوز في هذه البيئة فذلك فقط بإقرار صريح من المشغّل عبر `T3MEEM_ALLOW_INSECURE_TLS=1` (مقصور على gaca.gov.sa ومُسجَّل في حالة الفحص). لا حاجة لترويسات خاصة أو cookies.

## الامتثال (تدقيق 2026-12-26)
- كل الطلبات تمر عبر `common.fetch_page` (COMPLIANCE_FETCH_V1): وكيل أمين وصفي، فحص `robots.txt` برمجيًا وفق RFC 9309 (longest-match + Crawl-delay) قبل كل جلب، مهلة مهذبة لكل مضيف، الكاش 900 ثانية و`retries=1`.
- جميع المسارات المستخدمة مسموحة في `robots.txt` (تحديث معلن 2026-11-12، `User-agent: *` / `Allow: /` بلا Crawl-delay). يُمنع جلب أي مسار لاحقًا يطابق Disallow (`?sort=`, `?filter=`, `?page=`, `?print=`, `?export=`, `/*search?`, `/thank-you`, `/confirmation`).
- الحجم منخفض عمدًا: مصدرا البروفايل + حتى صفحتان مكتشفتان لكل دورة؛ طلب GET واحد لصفحة `Category=Circulars` (~860KB) والاستعانة بـ `window.lawsData` المضمّن، دون استدعاء `GetCategoryItems`/`GetSubCategories` دون حاجة ودون زيادة خيوط.
- **الأرشيف link-only إلزامي**: أي سجل gaca يُحفظ كبيانات وصفية فقط (`link_only=true`، `pdf/html/img=null`) مع رابط صفحة التفاصيل الرسمية و`FileUrl` والإسناد الصريح «الهيئة العامة للطيران المدني». يُمنع تنزيل أو إعادة استضافة PDFs أو لقطات HTML كاملة علنًا دون إذن خطي مسبق من الهيئة (سياسة الاستخدام الآمن 4.6: يُحظر التعديل دون إذن خطي؛ «جميع الحقوق محفوظة للهيئة»). عند استخدام بيانات مفتوحة مستقبلًا تلتزم شروط `/open-data-policy`: عدم التحريف، وعدم الاستخدام السياسي/غير المشروع، والإسناد مع رابط الموقع.
- مراقبة دورية لـ `robots.txt` وسياسات الهيئة (الخصوصية آخر تحديث 14/7/1446هـ) وتسجيل نتيجة الفحص في `_data/sweep_log.json` قبل أي توسيع للمسارات أو إضافة مضيف.
- صفحة الأنظمة واللوائح تضم أيضًا أنظمة/لوائح ليست تعاميم (مثل `Category=Civil Aviation Law`) وهي خارج نطاق هذا الملف.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id gaca --live
```
