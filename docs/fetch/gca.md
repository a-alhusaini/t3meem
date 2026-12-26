# الديوان العام للمحاسبة (gca) — جلب من الموقع الرسمي

## الطريقة الأفضل

الموقع الرسمي <https://gca.gov.sa/> يعمل على **SharePoint Server**، وصفحاته العامة (`Pages/homePage.aspx` و`Pages/NewsListing.aspx` و`Pages/Issuances.aspx`) قوالب HTML تُملأ عبر JavaScript. أفضل طريقة رسمية مباشرة هي **SharePoint REST API** عبر `GET` مع الترويسة:

```http
Accept: application/json; odata=verbose
```

تُستدعى قوائم الموقع نفسها التي تستخدمها واجهة الموقع (`News` و`Issuances` و`Announcement` و`StandardsAndPronouncements`)، فتسرد العناصر بحقولها وتواريخها ومرفقاتها بصيغة JSON دون مصادقة أو ترويسات إضافية. المصدر الأساسي للمراقبة هو قائمة **News** (آخر 20 عنصرًا مرتّبة بتاريخ النشر)، وتُستخدم **Issuances** و**Announcement** و**StandardsAndPronouncements** للتحقق من الإصدارات والإعلانات والمعايير الرسمية.

### عناوين الجلب المعتمدة

- أخبار/إعلانات (JSON، أحدث 20، ~260KB):
  `<https://gca.gov.sa/_api/web/lists/getbytitle('News')/items?$select=Id,NameAR,NameEN,DescriptionAR,DescriptionEN,publishingDateEN,ThumbnailImageURL,IsActive&$filter=IsActive%20eq%201&$orderby=publishingDateEN%20desc&$top=20>`
  - الحقول: `Id`, `NameAR`, `NameEN`, `DescriptionAR`, `DescriptionEN`, `publishingDateEN` (ISO)، `ThumbnailImageURL`, `IsActive`.
  - رابط التفصيل يُبنى هكذا: `https://gca.gov.sa/Pages/ViewNewsDetails.aspx?newsId=<Id>` (مأخوذ من `HomePage.js` الرسمي).
- إصدارات الديوان (نشرات/مجلة/كتيبات، 11 عنصرًا):
  `<https://gca.gov.sa/_api/web/lists/getbytitle('Issuances')/items?$select=Id,Title,TitleAR,IssuanceDate,IsActive,Category/Title,Category/TitleAR,Category/CategoryNumber,AttachmentFiles&$filter=IsActive%20eq%201%20or%20IsActive%20eq%20null&$expand=Category,AttachmentFiles&$orderby=Id%20desc&$top=50>`
  - روابط PDF في `AttachmentFiles.results[].ServerRelativeUrl` مثل `/Lists/Issuances/Attachments/15/Nashra46.pdf` (تُحوّل إلى رابط مطلق على `https://gca.gov.sa`).
- إعلانات المنقولات (4 عناصر قديمة، 2024–2025):
  `<https://gca.gov.sa/_api/web/lists/getbytitle('Announcement')/items?$select=Id,Title,TitleAR,AnnouncementDate,DescriptionAR,DescriptionEN&$orderby=AnnouncementDate%20desc&$top=20>`
- المعايير والإصدارات (عنصران مع مرفقات PDF):
  `<https://gca.gov.sa/_api/web/lists/getbytitle('StandardsAndPronouncements')/items?$select=Id,Title,TitleAR,ItemOrder,AttachmentFiles&$expand=AttachmentFiles&$top=20>`

## الأدلة والاكتشاف الحي (2026-12-26)

- `https://gca.gov.sa/` يعيد `302` إلى `https://gca.gov.sa/Pages/homePage.aspx` ثم `200` (~49KB)؛ HTML قشرة SharePoint تُحمّل المحتوى عبر JavaScript ولا يحوي روابط تعاميم.
- تعداد قوائم الموقع عبر `/_api/web/lists` أعاد 68 قائمة، **لا توجد فيها قائمة Circulars/تعاميم**. القوائم ذات الصلة:
  - `News`: **968** خبرًا/إعلانًا (أحدثها `Id=1143` بتاريخ `2026-12-20`: «الديوان العام للمحاسبة ووزارة المالية يعقدان النسخة الثانية من "ملتقى الرقابة المالية"»، ثم `Id=1142` بتاريخ `2026-12-19`، و`Id=1141` بتاريخ `2026-12-10`).
  - `Issuances`: **11** عنصرًا (أحدثها العدد 46 بتاريخ `2026-05-18` وملفه `/Lists/Issuances/Attachments/15/Nashra46.pdf`، والعدد 45 بتاريخ `2025-08-12`).
  - `Announcement`: **4** إعلانات منقولات/مزادات (أحدثها `2025-01-14`).
  - `StandardsAndPronouncements`: **2** (معايير المراجعة، وميثاق السلوك وآداب المهنة) مع مرفقات PDF.
- فحص عناوين الأخبار الـ968 لم يُظهر أي عنوان يحتوي «تعميم/تعاميم»؛ وورد الجذر في 6 أوصاف فقط بصورة عرضية وليست تعاميم تنظيمية. لذلك الموقع **لا ينشر تعاميم في قائمة مستقلة**، وأي عنصر تعميمي محتمل يجب مراجعته بشريًا من الأخبار/الإعلانات أو من المصادر المساندة.
- لا توجد خلاصة RSS/Atom: لا يوجد `<link rel="alternate">` في الصفحات، و`https://gca.gov.sa/rss.xml` و`https://gca.gov.sa/feed` يعيدان `404`.
- `https://gca.gov.sa/sitemap.xml` يعيد `200` (355 بايت) كفهرس لـ `https://www.gca.gov.sa/sitemap0.xml` و`sitemap_mobile0.xml`، وكلاهما `urlset` فارغ (161 بايت).
- `https://gca.gov.sa/robots.txt` يسمح بمسارات الموقع و`/_api` (يحظر فقط `/_layouts/` و`/_vti_bin/` و`/_catalogs/`).
- TLS يتحقق عاديًا دون `-k`، ولا توجد ترويسات إضافية مطلوبة سوى `Accept: application/json; odata=verbose` (بدونها يعيد SharePoint `application/atom+xml` بدل JSON).
- أمثلة روابط رسمية مكتشفة:
  - `https://gca.gov.sa/Pages/ViewNewsDetails.aspx?newsId=1143`
  - `https://gca.gov.sa/Pages/ViewNewsDetails.aspx?newsId=1142`
  - `https://gca.gov.sa/Pages/ViewNewsDetails.aspx?newsId=1141`
  - `https://gca.gov.sa/Lists/Issuances/Attachments/15/Nashra46.pdf`
  - `https://gca.gov.sa/Lists/Issuances/Attachments/14/GCA_Majalah_45.pdf`
  - مرفقا `StandardsAndPronouncements` بصيغة PDF ضمن `AttachmentFiles`.

## الامتثال (ToS/robots)

- الحصد يقتصر على واجهات SharePoint REST الأربع المسموحة في `robots.txt` (لا طلبات إلى `/_layouts/` أو `/_vti_bin/` أو `/_catalogs/`)، عبر `common.fetch_page` بوكيل وصفي `t3meem-archive/1.0` وفحص robots وفق RFC 9309 وCrawl-delay وTLS صارم (بلا `-k`) وترويسة `Accept` الحد الأدنى فقط — بلا انتحال متصفح.
- **روابط PDF (أعداد مجلة الديوان، النشرات، المعايير) روابط مصدر فقط**: يُمنع تنزيلها أو إعادة استضافتها علنًا (بما فيها اللقطات) دون إذن رسمي مسبق من الديوان؛ السجل الأرشيفي link-only مع رابط المصدر الرسمي والإسناد «الديوان العام للمحاسبة (GCA)»، ويُكتفى ببيانات وصفية/مقتطف قصير.
- الوتيرة منخفضة: كاش 900 ثانية، `retries=1`، `$top` محدودة (20/50/20/20)، معالجة متسلسلة، بلا CAPTCHA/تسجيل دخول/تجاوز WAF.
- عدم الإيحاء برعاية رسمية أو استخدام تجاري، والرجوع إلى الديوان رسميًا قبل أي أرشفة كاملة أو نشر لأعمال المجلة.
- المجمّع المشترك bawadir.io معطّل سياسيًا (blocklist) ولا يُعتمد على لقطة بوادر كمصدر نشر لمحتوى الديوان؛ سلوك gca مستقل تمامًا عنه.

## القيود

- لا يوجد قسم تعاميم ولا خلاصة RSS/Atom ولا خريطة موقع فعلية؛ تُحصد الأخبار والإعلانات والإصدارات والمعايير الرسمية فقط، ولا تُعدّ الإصدارات (نشرات المحاسبة/المجلة) تعاميم تنظيمية تلقائيًا.
- القوائم تُبنى في المتصفح؛ لذلك HTML المجرد (`NewsListing.aspx` / `Issuances.aspx`) لا يحوي العناصر، بينما JSON REST هو المصدر الفعلي.
- الاستجابة مقسمة (`d.results`) وقائمة News تضم 968 عنصرًا؛ `$top=20` للفحص السريع، ويلزم اتباع `d.__next` أو الترقيم (`$top`/`$skip` أو `publishingDateEN` الأحدث) للأرشفة الكاملة.
- بعض الروابط داخل الحقول أو المرفقات نسبية (`ServerRelativeUrl`) وتحتاج دمجها مع أصل الموقع، ورابط الخبر يُبنى من `Id` وليس حقلاً جاهزًا.
- `https://gca.gov.sa/Lists/Issuances/AllItems.aspx` يعيد `401` للزوار، و`/_api/web/webs` يعيد `401`؛ لا تعتمد عليهما، واستخدم نقاط `/_api/web/lists/getbytitle(...)/items` المذكورة أعلاه.
- الصفحة الرئيسية وصفحات القوائم تعيد `HTTP 200` حتى لو كانت فارغة المحتوى، لذا لا يكفي فحص الحالة وحدها.

## أمر الإثبات

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id gca --live
```
