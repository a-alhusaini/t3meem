# هيئة الصحة العامة (وقاية) (`weqaya`) — حصد أقسام HTML الثابتة

## المنهج المختار

**الاستراتيجية:** `html-section`

الموقع الرسمي الجديد هو <https://www.pha.gov.sa/> (ويحوّل `https://pha.gov.sa/` إليه)، وهو موقع SharePoint عربي تحت المسار `/ar-sa`. لا يوجد في الموقع قسم تعاميم أو أنظمة دورية مخصص، ولا خلاصة RSS/Atom عاملة، ولا واجهة JSON/API متاحة. أفضل طريقة رسمية مباشرة هي حصد أقسام HTML الثابتة التي يعيدها الخادم كاملة (بدون JavaScript):

1. **الأخبار والإعلانات الرسمية:** <https://www.pha.gov.sa/ar-sa/Media/News/Pages/News.aspx>
   صفحة HTML ثابتة (~80KB) تعرض 18 خبرًا/إعلانًا مع روابط المقالات تحت `/ar-sa/Media/News/Pages/<slug>.aspx` (أحدثها مثل «معالي وزير الصحة يطلق وحدة الأمراض المعدية» و«هيئة الصحة العامة (وقاية) تسيّر وحدات الأمراض المعدية المتنقلة إلى المشاعر المقدسة»).
2. **الأدلة والإجراءات:** <https://www.pha.gov.sa/ar-sa/EvidenceAndProcedures/Pages/default.aspx>
   قسم رسمي يجمع الأدلة الإرشادية والإجراءات الوقائية وروابط صفحاتها، مثل
   <https://www.pha.gov.sa/ar-sa/EvidenceAndProcedures/Guidelines/Pages/Guidelines-for-healthy-and-safe-office-work-environments.aspx>
   و<https://www.pha.gov.sa/ar-sa/Diseases/Guidelines%20service/Pages/default.aspx>.
3. **فهرس الموقع الداخلي HTML:** <https://www.pha.gov.sa/ar-sa/Pages/sitemap.aspx>
   صفحة HTML (~98KB) تسرد الأخبار والأقسام والصفحات الثابتة لاكتشاف المسارات الجديدة (ليست `sitemap.xml`).

الصفحات تعمل بلا ترويسات إلزامية، لكن الحصد الملتزم يستخدم ترويسة أمينة وصفية `User-Agent: t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)` — بلا انتحال متصفح وبلا إرسال ترويسة `User-Agent` مكررة (يفرضها `common.py` مع حذف ترويسات متصفح من أي overrides). شهادة TLS سليمة (`*.pha.gov.sa`، TLS 1.3، `ssl_verify_result=0`) فلا يُستخدم سقوط TLS (`-k`/`insecure_fallback`) لهذا النطاق إطلاقاً.

## الأدلة والروابط المكتشفة

- `https://pha.gov.sa/` يعيد `301` إلى `https://www.pha.gov.sa/` ثم `302` إلى `/ar-sa/Pages/default.aspx` (HTTP 200، HTML ~104KB).
- صفحة الأخبار: HTTP 200 (~81KB) وتعرض 18 رابط مقال/إعلان ثابتًا في HTML، ولا تحتاج JavaScript. أمثلة:
  - <https://www.pha.gov.sa/ar-sa/Media/News/Pages/The-Minister-of-Health-launches-the-Infectious-Diseases-Unit.aspx>
  - <https://www.pha.gov.sa/ar-sa/Media/News/Pages/The-Minister-of-Health-inaugurates-the-National-Biobank-at-the-Public-Health-Authority.aspx>
  - <https://www.pha.gov.sa/ar-sa/Media/News/Pages/The-Public-Health-Authority-(Prevention)-directs-communicable-disease-units-to-the-holy-sites.aspx>
- قسم الأدلة والإجراءات: HTTP 200 (~90KB) ويحتوي 4 مرشحات أدلة/إجراءات.
- `sitemap.aspx`: HTTP 200 (~98KB) ويسرد الأخبار والأقسام.
- **لا يوجد `sitemap.xml`**: `https://www.pha.gov.sa/sitemap.xml` و`/ar-sa/sitemap.xml` يعيدان 404.
- **`robots.txt`** يمنع فقط `/_layouts/` و`/_vti_bin/` و`/_catalogs/`.
- **مسارات التعاميم/الأنظمة غير موجودة:** `/ar-sa/Circulars` و`/ar-sa/Regulations/Pages/default.aspx` و`/ar-sa/Laws/Pages/default.aspx` و`/ar-sa/Media/Announcements/Pages/default.aspx` تعيد 404.
- **واجهات API/REST غير متاحة:** `/ar-sa/_api/web` و`/ar-sa/_api/search/query` و`/ar-sa/_vti_bin/client.svc` و`/ar-sa/_vti_bin/ListData.svc` تعيد 404 أو 401.
- **الخلاصات (محظورة/معطلة):** `/ar-sa/_layouts/15/RssGenerator.aspx` يعيد صفحة خطأ HTML («حدث خطأ غير متوقع»)، وخلاصة SharePoint
  `https://www.pha.gov.sa/ar-sa/Media/News/_layouts/15/listfeed.aspx?List=%7B68d37fc6-f059-4589-acff-1422f2e125b2%7D`
  **محظورة بـ `Disallow: /_layouts/`** وأصلًا تعيد RSS 2.0 فارغًا بقناة فقط بلا عناصر؛ أُزيلت من `discovered.feeds`
  (أصبح فارغًا) ولا يجوز جلبها ولا إعادة إدراجها في أي قائمة نشطة — كأي مسار يبدأ بـ `/_layouts/` أو `/_vti_bin/` أو `/_catalogs/`.
- **بيانات سياق الصفحة:** صفحة الأخبار تحمل في `_spPageContextInfo` القيم `listId="{68d37fc6-f059-4589-acff-1422f2e125b2}"` و`webServerRelativeUrl="/ar-sa/Media/News"` و`listId` لقسم الأدلة `{e4e658c3-f8aa-4080-b014-f46f97b7ff2f}`.
- **أدلة PDF رسمية:** توجد ملفات PDF إرشادية (خصوصًا أدلة الحج) تحت `/ar-sa/Healthportal/Documents/` و`/ar-sa/EvidenceAndProcedures/Documents/`، لكنها أدلة إرشادية وليست تعاميم دورية.
- **النطاق القديم `weqaya.gov.sa`** لم يعد يُحلّ (فشل DNS)، لذا الاعتماد على `www.pha.gov.sa` فقط.

## الامتثال والقيود

- **الامتثال:** يُفرض `robots.txt` برمجيًا في `common.fetch_page` (RFC 9309 بمطابقة أطول، وسياسة غير متاحة = منع)، ويُحترم `Crawl-delay`/المعدل المهذب لكل مضيف، والنطاق غير مدرج في `_data/compliance_blocklist.json` (المسارات المستخدمة مسموحة والحصد يبقى نشطًا). الوصول مقتصر على الصفحات العامة الثلاث أعلاه بمعدل منخفض (cache 900s، retry واحد) دون زحف شامل لـ sitemap. عند أرشفة أي خبر/دليل لاحقًا: **رابط فقط (link-only)** — الرابط الرسمي والإسناد إلى هيئة الصحة العامة (وقاية)، دون إعادة استضافة HTML/PDF/صور كاملة ودون حقول `pdf/html/img`.
- لا ينشر الموقع قائمة تعاميم/لوائح دورية مخصصة؛ المحتوى الرسمي المتاح هو الأخبار/الإعلانات والأدلة الإرشادية والإجراءات، لذا يلزم تصفية المحتوى نصيًا لاستخراج ما يخص التعاميم والتعليمات.
- صفحة الأخبار تعرض 18 عنصرًا فقط بلا ترقيم ظاهر، وتعتمد على مكتبة SharePoint «الصفحات».
- لا توجد خلاصة RSS/Atom عاملة ولا واجهة JSON/API عامة، و`sitemap.xml` غير موجود؛ `sitemap.aspx` فهرس HTML فقط.
- `robots.txt` يمنع `/_layouts/` و`/_vti_bin/` و`/_catalogs/` (يشمل مسارات `listfeed.aspx`)، لذا يلزم احترامه عند الجدولة.
- TLS سليم ولا يحتاج `-k`، لكن النطاق القديم `weqaya.gov.sa` لم يعد يعمل.

## أمر الإثبات

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id weqaya --live
```
