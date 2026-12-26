# الهيئة العامة لعقارات الدولة (spga) — جلب الأنظمة واللوائح والإعلانات الرسمية

## الطريقة الأفضل
الموقع الرسمي <https://spga.gov.sa/> تطبيق Vue SPA؛ طلب أي صفحة HTML (مثل `/` أو `/regulations-and-policies` أو `/News`) يعيد هيكل التطبيق فقط (~5808 بايت) دون بيانات، وملف `/js/app.7bb17255.js` يكشف أن الواجهة الخلفية الرسمية هي:

```text
https://www.spga.gov.sa/ApiGateway/api/
```

أفضل طريقة للحصد الآلي هي استدعاء واجهات JSON الرسمية (نفس ما يستدعيه المتصفح):

1. **اللوائح والأنظمة والسياسات (المصدر الأساسي للمحتوى التنظيمي، 15 مستندًا)** — POST فقط:

```http
POST https://www.spga.gov.sa/ApiGateway/api/RegulationsPolicies/PublicGetAll
Content-Type: application/json
User-Agent: t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)

{"PageNumber":1,"PageSize":100,"Filter":[],"Order":{"FieldName":"Id","SortType":2}}
```

يعيد HTTP 200 (`application/json`) بالحقول `Total=15` و`Data[].{Id, TitleAr, TitleEn, PhotoAttachmentArFilePath, PhotoAttachmentEnFilePath, AttachmentArFilePath, AttachmentEnFilePath}`. روابط PDF مباشرة تحت `https://www.spga.gov.sa/ApiGateway/temp/` وتعمل بـ `200 application/pdf`.

2. **الأخبار/الإعلانات الرسمية** — القائمة الكاملة POST:

```http
POST https://www.spga.gov.sa/ApiGateway/api/News/PublicGetAll
Content-Type: application/json

{"PageNumber":1,"PageSize":100,"Filter":[],"Order":{"FieldName":"Id","SortType":2}}
```

يعيد `Total=69` بحقول `TitleAr/TitleEn/Slug/ShortDescriptionAr/NewsDate/NewsDateFormat`. ويوجد GET رسمي يعمل: `GET https://www.spga.gov.sa/ApiGateway/api/News/GetLatest` (أحدث 5 أخبار، منها خبر 2026-12-22 عن اللائحة التنفيذية لنظام نزع الملكية).

3. **إعلانات المنافسات** — `POST https://www.spga.gov.sa/ApiGateway/api/TenderAnnouncement/PublicGetAll` يعيد `Total=89` (حقول `TitleAr/Date/Slug` وملفات مرفقة)، ويوجد GET رسمي `GET .../TenderAnnouncement/GetLatest` (أحدث 5).

4. **خريطة الموقع** — <https://www.spga.gov.sa/sitemap.xml> (72 رابطًا ثابتًا، معلنة في `robots.txt`) وهي تعمل بـ GET وتُستخدم للإثبات الحي؛ لا تسرد المستندات أو ملفات PDF ولا يوجد فيها مسار «تعاميم». صفحات `/regulations-and-policies` و`/News` موجودة في الخريطة لكنها SPA فقط.

لا توجد خلاصة RSS/Atom: `rss.xml` و`feed` و`atom.xml` تعيد هيكل SPA نفسه (HTTP 200، 5808 بايت). ولا يوجد قسم/واجهة باسم «التعاميم».

## الأدلة والروابط المكتشفة
- **15 مستندًا تنظيميًا** من `RegulationsPolicies/PublicGetAll` (فحص حي 2026-12-26):
  - «سياسة تعارض المصالح في تطبيق أحكام نظام المنافسات والمشتريات الحكومية ولائحته التنفيذية» — أحدث ملف: <https://www.spga.gov.sa/ApiGateway/temp/2026/12/b9236c15-4e3c-48f1-af62-b324dece65db.pdf> (786,887 بايت).
  - «لائحة التصرف في عقارات الدولة لعام 1445هـ الإصدار الثالث» — <https://www.spga.gov.sa/ApiGateway/temp/2025/8/75970f5a-b4c8-4111-bd35-fafbc1cd6e41.pdf> (13,430,886 بايت).
  - «تعليمات بشأن تطبيق لائحة التصرف في عقارات الدولة» — <https://www.spga.gov.sa/ApiGateway/temp/2022/11/948592cb-e95b-4195-919e-96b08a077ef0.pdf>.
  - «قواعد مراقبة عقارات الدولة وإزالة التعديات» — <https://www.spga.gov.sa/ApiGateway/temp/2022/11/d22f30a1-2d85-4648-825b-1735ae553688.pdf>.
  - «ضوابط استئجار الجهات الحكومية للعقارات خارج المملكة» — <https://www.spga.gov.sa/ApiGateway/temp/2025/8/15426114-874e-4ca8-8da7-2b5791ca0267.pdf>.
  - ومنها أيضًا: «تنظيم الهيئة العامة لعقارات الدولة»، «قواعد وآلية عمل لجان النظر في طلبات تملك العقارات»، «نظام استئجار الدولة للعقار»، «اللائحة التنفيذية لنظام استئجار الدولة للعقار»، «ضوابط تملك الدولة للعقار»، «ضوابط تخصيص عقارات الدولة لمصلحة القطاع غير الربحي»، «ضوابط تخصيص عقارات الدولة واستردادها»، «الملامح العامة لنظام نزع الملكية ووضع اليد المؤقت على العقارات»، «نظام نزع ملكية العقارات للمصلحة العامة ووضع اليد المؤقت على العقارات»، «قواعد وإجراءات سجل عقارات الدولة».
- **أخبار ذات صلة تنظيمية** من `News/PublicGetAll` (69 عنصرًا): «اعتماد ضوابط تملك الدولة للعقار وضوابط الاستئجار الحكومي في الخارج» (2023-02-21)، «اعتماد ضوابط تخصيص عقارات الدولة للقطاع غير الربحي» (2024-08-30)، «اعتماد تحديثات جديدة على ضوابط تخصيص عقارات الدولة واستردادها» (2024-10-07)، «الجدعان اللائحة التنفيذية لنظام نزع الملكية الجديد...» (2026-12-22)، وصفحة الأخبار <https://www.spga.gov.sa/News>.
- **WAF/الترويسات (تحديث متوافق)**: أثبتت الفحوص أن الوكيل الوصفي `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)` يعيد HTTP 200، لذا يُستخدم وحده وتُزال ترويسات انتحال المتصفح (`Referer`/`Origin`/`lang`/`Accept-Language`) ولا يُرسل أي انتحال لتجاوز WAF. إذا حُجب الوكيل الوصفي فيُعتبر رفضًا للوصول الآلي: يتوقف الجلب وتُتابَع الجهة كتابيًا. TLS يتحقق عاديًا (`ssl_verify_result=0`)؛ `insecure_fallback=false` صراحةً ومنع السقوط إلى `curl -k`. احترام robots.txt (RFC 9309) وCrawl-delay ضمن `common.fetch_page`.
- `Rules/PublicGetAll` يعيد 404، و`RegulationsPolicies/PublicGetAll` مع GET يعيد 405 (POST فقط).

## القيود
- لا يوجد قسم أو واجهة مخصصة لـ«التعاميم»؛ المحتوى الرسمي المتاح هو 15 مستندًا تنظيميًا + 69 خبرًا/إعلانًا + 89 إعلان منافسة، ويلزم تصفية العناوين/المحتوى لتمييز ما يصلح كتعميم عن الأخبار المؤسسية وإعلانات المنافسات.
- واجهات القوائم الكاملة (`RegulationsPolicies/PublicGetAll` و`News/PublicGetAll` و`TenderAnnouncement/PublicGetAll`) هي POST ولا تقبل GET، وأداة `verify_site_profile.py` تجرّب GET فقط؛ لذلك تُثبت الاستدعاءات عبر `sitemap.xml` و`News/GetLatest` و`TenderAnnouncement/GetLatest`، ويجب على الحاصد المخصص إرسال POST بالحمولة أعلاه (رابط POST مذكور في `fetch_urls` مع ملاحظة أنه GET→405).
- البيانات التنظيمية لا تحتوي حقل تاريخ نشر (فقط `Id` والعناوين ومسارات المرفقات)؛ يمكن استخراج السنة/الشهر من مسار `ApiGateway/temp/YYYY/M/` أو من محتوى PDF عند الحاجة.
- لا توجد خلاصة RSS/Atom ولا sitemap للمستندات؛ `sitemap.xml` يضم 72 مسارًا ثابتًا فقط. ملفات PDF قد تكون كبيرة (بعضها ~13MB)؛ يُمنع تنزيلها أو إعادة استضافتها في المستودع العلني — الأرشيف رابط-فقط (عنوان/تاريخ/رابط المصدر الرسمي مع الإسناد «الهيئة العامة لعقارات الدولة») ولا إعادة نشر دون موافقة كتابية مسبقة من الهيئة.
- `PageSize` كبير (100) يعيد كل العناصر الحالية في صفحة واحدة لكل واجهة، مع الحفاظ على `PageNumber`/`PageSize` في الاستجابة لأي ترقيم مستقبلي.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id spga --live
```

ولإثبات واجهة POST الأساسية مباشرة:

```bash
curl -sS -m 25 -X POST 'https://www.spga.gov.sa/ApiGateway/api/RegulationsPolicies/PublicGetAll' \
  -A 't3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)' \
  -H 'Content-Type: application/json' \
  --data '{"PageNumber":1,"PageSize":100,"Filter":[],"Order":{"FieldName":"Id","SortType":2}}' \
  | python3 -c 'import json,sys; d=json.load(sys.stdin); print(d["Total"], d["Data"][0]["TitleAr"])'
```

## الامتثال (تحديث 2026-12-26)
- **رابط-فقط**: تُحفظ بيانات وصفية (العنوان، التاريخ، رابط المصدر الرسمي على www.spga.gov.sa) فقط؛ لا تنزيل ولا إعادة استضافة PDF/HTML/لقطات دون إذن كتابي مسبق من الهيئة (بند حقوق الملكية + سياسة البيانات المفتوحة: موافقة + إسناد + عدم تحريف).
- **بدون انتحال متصفح**: وكيل وصفي واحد `t3meem-archive/1.0` وترويسات الحد الأدنى (`Content-Type`/`Accept` فقط)؛ لا Referer/Origin/lang/Accept-Language، ولا تجاوز WAF. الحجب = رفض وصول آلي → توقف ومتابعة كتابية.
- **TLS صارم**: `insecure_fallback=false` صراحةً (الشهادة سليمة ssl_verify_result=0)، لا `curl -k`.
- **وتيرة منخفضة**: ضمن الفحص اليدوي (coverage_audit auth:spga)، كاش 900s وretries=1 ومهلة 20-35s ومعالجة متسلسلة؛ لا حصد آلي عالي الحجم.
- **متابعة كتابية**: مراسلة cs@spga.gov.sa أو OD@spga.gov.sa أو it.support@spga.gov.sa لطلب نسخة/توضيح شروط الاستخدام وإخلاء المسؤولية (واجهتاهما تعيدان 400 ItemNotExist) وإذن أرشفة غير تجارية؛ يُحفظ الرد في سجل التدقيق.
- **مراجعة دورية**: /terms-of-use و/disclaimer و/privacy و/open-data-policy لرصد التحديثات أو إصلاح واجهة UseTerms/Disclaimer.
- **إسناد**: «الهيئة العامة لعقارات الدولة — spga.gov.sa» مع رابط المصدر وإشعار الحقوق، دون إيحاء برعاية رسمية أو استخدام تجاري.
