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

## القيود والالتزام
- التحقق من TLS مفعّل دائمًا في `common.fetch_page` ولا يوجد سقوط صامت إلى `curl -k`. إن فشلت سلسلة الشهادة محليًا (`curl` exit 60) يُسجَّل الفشل ولا يُتجاوز إلا بموافقة خطية من المجلس (portal@cchi.gov.sa / info@chi.gov.sa) ثم استثناء موثق مفعّل صراحةً عبر `T3MEEM_ALLOW_INSECURE_TLS=1`.
- User-Agent وصفي `[t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)](https://github.com/a-alhusaini/t3meem)` — لا انتحال لهوية متصفح.
- robots.txt يُقرأ ويُقيَّم برمجيًا وفق RFC 9309 (أطول تطابق) قبل أي طلب، مع احترام Crawl-delay وحد أدنى مهذب لكل مضيف؛ المسارات المستخدمة حاليًا مسموحة كلها ولا يوجد Crawl-delay.
- الأرشيف **روابط فقط** (link-only): لا تنزيل ولا إعادة استضافة لملفات PDF/HTML؛ تُحفظ البيانات الوصفية (العنوان، التاريخ، الرابط الرسمي) مع الإسناد «مجلس الضمان الصحي». أي إعادة نشر علني تتطلب موافقة خطية مسبقة من المجلس أو تكتفى بالمقتطفات القصيرة والروابط الرسمية دون تعديل ودون إيحاء برعاية رسمية أو استخدام تجاري.
- الاعتماد على واجهة SharePoint `_api` **غير الموثقة علنيًا**؛ مقيد بأقل عدد من الطلبات (مصدران + حتى صفحتان لكل دورة، كاش 900s، retries=1، بلا تنزيل PDF تلقائي)، مع طلب توضيح من الجهة وعدم التوسع دون تأكيد. إن أمكن استخراج الروابط من صفحة HTML تُكتفى بها.
- بعض الملفات بامتداد بأحرف كبيرة مثل `doc47.PDF`، ويجب التعامل مع الامتداد بدون حساسية لحالة الأحرف.
- عناوين القرارات وتواريخها موجودة داخل `ListItemAllFields` وليست في الحقول العلوية للملف.
- مراقبة robots.txt وشروط الاستخدام دوريًا (آخر تحديث للشروط 04/05/2026) قبل أي تغيير في المسارات أو إضافة مضيف.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id chi --live
```
