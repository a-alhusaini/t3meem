# مجلس الضمان الصحي (chi) — جلب القرارات والتعاميم عبر SharePoint REST API

## الطريقة الأفضل
صفحة القرارات والتعاميم الرسمية:
<https://www.chi.gov.sa/Rules/Pages/DecisionsCirculars.aspx>

هذه الصفحة مبنية على SharePoint Publishing ولا تحتوي روابط التعاميم في HTML الثابت؛ بل يحتوي السكربت بداخلها على استدعاء JavaScript لواجهة REST الرسمية لمجلد `DecisionsCirculars`:

```
https://www.chi.gov.sa/Rules/_api/web/getfolderbyserverrelativeurl('DecisionsCirculars')/files?$expand=ListItemAllFields&$select=ListItemAllFields/Title,ListItemAllFields/Modified,ServerRelativeUrl,Name,ListItemAllFields/DisplayTag
```

الطلب يتطلب ترويسة `Accept: application/json;odata=verbose`. الاستجابة JSON بصيغة `d.results` وتحتوي كل ملف على:
- `ListItemAllFields.Title` (عنوان القرار/التعميم بالعربية)
- `ListItemAllFields.Modified` (تاريخ التعديل)
- `Name` و`ServerRelativeUrl` (رابط ملف PDF مباشرة تحت `/Rules/DecisionsCirculars/`)

## الأدلة والروابط المكتشفة
- أعادت الواجهة الحية **56 ملفًا** في مجلد `DecisionsCirculars`.
- أمثلة على الملفات المكتشفة:
  - <https://www.chi.gov.sa/Rules/DecisionsCirculars/doc53.pdf> — متطلبات اعتماد وتجديد اعتماد مقدمي خدمات الرعاية الصحية للعمل تحت مظلة
  - <https://www.chi.gov.sa/Rules/DecisionsCirculars/doc5.pdf> — تعميم الحاقي لعزل الحالات المرضية المعدية
  - <https://www.chi.gov.sa/Rules/DecisionsCirculars/doc40.pdf> — تعميم نسبة التحمل
  - <https://www.chi.gov.sa/Rules/DecisionsCirculars/doc17.pdf> — الوصفة الطبية
  - <https://www.chi.gov.sa/Rules/DecisionsCirculars/doc9.pdf> — ICD10-AM_Applying_Mandatory
- الملفات نفسها تُخدم مباشرة بصيغة `application/pdf` (مثال `doc53.pdf` أعاد HTTP 200 بحجم 104441 بايت).
- لا توجد خلاصة RSS/Atom أو sitemap لمحتوى القرارات؛ الرابط `/Rules/_vti_bin/spsdisco.aspx` هو discovery الخاص بـ SharePoint وليس خلاصة محتوى.

## القيود
- شهادة TLS للموقع غير قابلة للتحقق بحزمة CA المحلية (`curl` يعيد exit 60)، والحل هو القراءة العامة عبر اتصال غير متحقق منه (`curl -k`)؛ أداة `common.fetch_page` تطبق `insecure_fallback` تلقائيًا.
- الصفحة HTML لا تسرد الملفات في المصدر، لذا يجب استخدام واجهة REST بدلًا من محاولة استخراج روابط من HTML فقط.
- بعض الملفات بامتداد بأحرف كبيرة مثل `doc47.PDF`، ويجب التعامل مع الامتداد بدون حساسية لحالة الأحرف.
- عناوين القرارات وتواريخها موجودة داخل `ListItemAllFields` وليست في الحقول العلوية للملف.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id chi --live
```
