# وزارة الداخلية (moi)

## الطريقة الأفضل
الموقع الرسمي <https://www.moi.gov.sa/> (يحوّل إلى <https://moi.gov.sa/Pages/home>) مبني على ASP.NET MVC مع تطبيق Portal (SPA) للمحتوى. صفحات مثل `/Pages/MediaCenter/documents` و`/Pages/MediaCenter/news` و`/Pages/AboutMoi/Rules_Regulations_and_guidelines` تعيد HTTP 200 لكنها **قشور HTML فارغة** لا تحوي القوائم، والمحتوى الفعلي يأتي من واجهات JSON رسمية معلنة في `robots.txt`. لذلك الطريقة الأفضل هي **واجهات JSON الرسمية**:

1. **الوثائق الرسمية (PDF):**
   - <https://www.moi.gov.sa/api/MediaCenter/Documents?lang=ar> — تعيد `HTTP 200` و`application/json` بحجم ~5.4KB: `totalCount=11`, `pageSize=10`, `totalPageCount=2`, و`items[]` بالحقول:
     `id`, `title`, `name` (اسم ملف PDF), `url` (نسبي: `ws=&lid=HomeDocs&iid=<uuid>`), `createdDate`, `modifiedDate`, `isEn`.
   - الصفحة الثانية: <https://www.moi.gov.sa/api/MediaCenter/Documents?page=2&lang=ar> (عنصر واحد: «الأسئلة الشائعة المادة 75.pdf»). معامل الترقيم هو `page` (وليس `pageNumber`).
   - رابط PDF الفعلي يُبنى بضم `url` إلى:
     `https://moi.gov.sa/SharePointMedia/api/Home/GetMediaByURL?<url>`
     مثال مجرَّب: <https://moi.gov.sa/SharePointMedia/api/Home/GetMediaByURL?ws=&lid=HomeDocs&iid=33c51b03-9da0-4ee9-906b-26e6eec23765> → `HTTP 200`, `application/pdf`, 6,969,500 بايت.
   - مع `lang=en` تعيد الواجهة 5 عناصر إنجليزية.

2. **الأخبار والإعلانات التنظيمية:**
   - <https://www.moi.gov.sa/api/MediaCenter/News?page=1> — `HTTP 200` و`application/json` بحجم ~34KB: `totalCount=367`, `pageSize=10`, `totalPageCount=37`. الحقول:
     `id`, `pageName` (slug), `itemId`, `title`, `details` (HTML), `url`, `imageUrl`, `createdDate`.
   - الترقيم عبر `?page=1..37`؛ الصفحة الثانية: <https://www.moi.gov.sa/api/MediaCenter/News?page=2>.
   - رابط الخبر: `https://www.moi.gov.sa/Pages/MediaCenter/newsDetails/{pageName}` (أو عرض SPA `/Portal/index.html#/media-center/newsDetails/{id}/{pageName}`).

3. **خريطة الموقع:**
   - <https://www.moi.gov.sa/sitemap.xml> — `HTTP 200`، `application/xml`، ~238KB، 1528 رابط `<loc>` لاكتشاف صفحات الأخبار `/Pages/MediaCenter/newsDetails/*` وصفحة الأنظمة والتعليمات `/Pages/AboutMoi/Rules_Regulations_and_guidelines`.

لا تحتاج الطريقة إلى ترويسات خاصة ولا User-Agent خاص ولا TLS غير آمن: الشهادة سليمة (`ssl_verify_result=0`)، و`robots.txt` يسمح بـ `/` ويعلن صراحة `Allow` لـ `/api/MediaCenter/Documents` و`/api/MediaCenter/News` و`Sitemap: https://moi.gov.sa/sitemap.xml`.

## الأدلة والروابط المكتشفة
- **الوثائق الرسمية (11 مستندًا، أحدثها 2026-11-05):**
  - «تعليمات وارشادات حج عام 1447» — <https://moi.gov.sa/SharePointMedia/api/Home/GetMediaByURL?ws=&lid=HomeDocs&iid=c69da79f-8620-4c4e-9b3a-f109521166ca>
  - «وثيقة الشروط - كاميرات المراقبة الأمنية» — <https://moi.gov.sa/SharePointMedia/api/Home/GetMediaByURL?ws=&lid=HomeDocs&iid=c5d2bf50-959e-4690-bce0-1a28da1b42fe>
  - «منع تصوير أو نشر أو تداول معلومات ذات الصلة بالتصدي للصواريخ والطائرات المسيرة ومواقع سقوطها» — <https://moi.gov.sa/SharePointMedia/api/Home/GetMediaByURL?ws=&lid=HomeDocs&iid=33c51b03-9da0-4ee9-906b-26e6eec23765>
  - «الأسئلة الشائعة المادة 75» — <https://moi.gov.sa/SharePointMedia/api/Home/GetMediaByURL?ws=&lid=HomeDocs&iid=70492a93-903c-4f69-a11a-215deaf386eb>
  - «إرشادات المحافظة على أمن وسلامة المعتمرين» — <https://moi.gov.sa/SharePointMedia/api/Home/GetMediaByURL?ws=&lid=HomeDocs&iid=00616415-8372-4b2b-a499-dcf25ed151fc>
- **إعلانات/تعليمات في واجهة الأخبار** (فحص الصفحات 1..37 أعاد 21 عنوانًا بكلمات تعميم/تعليمات/ضوابط/لائحة/قرار/إجراءات):
  - «وزارة الداخلية تصدر دليلًا بالتعليمات والإرشادات التي تسهم في المحافظة على أمن وسلامة ضيوف الرحمن خلال موسم الحج» — <https://www.moi.gov.sa/Pages/MediaCenter/newsDetails/interior-ministry-publishes-guide-safety>
  - «وزارة الداخلية تعلن العقوبات التي ستطبق بحق مخالفي التعليمات التي تقضي بالحصول على تصريح لأداء الحج...» — <https://www.moi.gov.sa/Pages/MediaCenter/newsDetails/interior-ministry-announces-punishments-violators>
  - «وزارة الداخلية تعلن إتاحة استقدام أسر الوافدين...» — <https://www.moi.gov.sa/Pages/MediaCenter/newsDetails/Saudi -Arabia -Allows -Skilled -Workers>
- **خلاصات RSS/Atom:** لا توجد خلاصة معلنة في الصفحات أو `robots.txt`.
- **واجهات أخرى:** `/api/Events/GetAnnouncements` تعيد 200 لكنها تحوي عنصر اختبار واحد فقط (`title: "test"`)، و`/api/RegulationsAndInstructions/GetRegulationsAndInstructionsDocs` مذكورة في `robots.txt` لكنها تعيد 404 حالياً، وصفحة `/Pages/AboutMoi/Rules_Regulations_and_guidelines` تعيد 200 بلا عناصر (العنوان فقط). `/swagger/` يعيد 404.

## الاستخراج المقترح (المتوافق مع الشروط)
> **تنبيه امتثال:** شروط الاستخدام الرسمية تحظر التخزين المؤقت (caching) وإنشاء روابط إلكترونية دون موافقة كتابية مسبقة من وزارة الداخلية («الحصول على موافقة وزارة الداخلية قبل إنشاء روابط إلكترونية» وبند حقوق الملكية). لذلك:
> - **ممنوع** تنزيل PDF/HTML كامل وتخزينه/إعادة استضافته تحت `assets/` أو نشره علنًا دون إذن خطي مسبق من الوزارة أو مراجعة قانونية.
> - يُكتفى بالفحص الوصفي والبيانات الوصفية (العنوان، التاريخ، رابط المصدر الرسمي)، وأي عنصر مؤرشف مستقبلي بعد الحصول على الموافقة يكون **رابطًا فقط (link-only)** مع مقتطف مختصر وإسناد «وزارة الداخلية» دون تعديل أو إيحاء برعاية.
> - الاعتماد فقط على المسارات المعلنة في `robots.txt`: `/api/MediaCenter/Documents` و`/api/MediaCenter/News` و`/sitemap.xml` و`/SharePointMedia/api/Home/GetMediaByURL`؛ وتجنّب `/swagger/` و`/App_Data/` و`/Logs/` وباقي `/api/` الداخلية، مع عدم زحف كل روابط sitemap (1528) وعدم تنزيل PDFs تلقائيًا أثناء الفحص.

1. اجلب `https://www.moi.gov.sa/api/MediaCenter/Documents?lang=ar` ثم `?page=2&lang=ar` (وتيرة منخفضة مع تأخير مهذب بين الطلبات)، واقرأ `items[]` للاستدلال الوصفي فقط (`title/name/createdDate`). حقل `url` نسبي (`ws=&lid=HomeDocs&iid=...`) ولا يُركَّب ولا يُتتبع تلقائيًا لأنه يقود إلى مسارات تحميل PDF؛ يُذكر فقط كرابط مصدر رسمي عند الموافقة.
2. **لا تُحمَّل** مستندات `GetMediaByURL` ولا تُحفظ PDFs؛ أي أرشفة مستقبلية تتطلب موافقة خطية مسبقة من وزارة الداخلية.
3. اجلب `https://www.moi.gov.sa/api/MediaCenter/News?page=1..37` (توقف عند `totalPageCount`)، وصنّف العناوين بالكلمات المفتاحية (`تعميم|تعاميم|تعليمات|ضوابط|آليات|لائحة|قرار|إجراءات|عقوبات|اشتراطات`) لالتقاط الإعلانات التنظيمية، وابنِ الروابط من `pageName` دون تخزين محتوى `details` (HTML) كاملاً.
4. استخدم `sitemap.xml` لاكتشاف الروابط الجديدة فقط (قائمة عناوين)، وتجنّب الاعتماد على HTML صفحات MediaCenter لأنها قشور فارغة.
5. راقب تغيّر `robots.txt` أو شروط الاستخدام دوريًا وأعد التدقيق؛ لا تستخدم أي كوكي/جلسة/تجاوز حماية (لا يوجد حاليًا).

## القيود
- لا يوجد قسم HTML خادمي أو أرشيف تعاميم مخصّص للأحوال المدنية والمنافذ والأمن؛ المتاح واجهات JSON فقط، والوثائق الرسمية 11 مستند PDF عامًا/تنظيميًا.
- حقل `url` في الوثائق نسبي ويجب تركيبه على نطاق `moi.gov.sa` (مسار `/SharePointMedia/api/Home/GetMediaByURL?`) وليس على `/api/...`.
- الترقيم 10 عناصر لكل صفحة ويستخدم `page` (وليس `pageNumber`)؛ الأخبار 37 صفحة والوثائق صفحتان.
- واجهة الإعلانات `GetAnnouncements` شبه فارغة (عنصر اختبار) وواجهة الأنظمة والتعليمات 404؛ الاعتماد الأساسي على `Documents` و`News`.
- بعض الإعلانات التنظيمية تُنشر ضمن الأخبار فقط فيلزم التصنيف بالكلمات المفتاحية.
- لا توجد خلاصة RSS/Atom ولا حاجة لترويسات خاصة أو TLS fallback.
- **قيود الشروط (ToS):** الحصد/الأرشفة العامة/re-hosting ممنوعان دون موافقة خطية مسبقة من وزارة الداخلية (بندا caching/hyperlinking وحقوق الملكية). الأرشيف يجب أن يبقى link-only (بدون pdf/html/img مخزّنة)، والحصول على أي عنصر مستقبلي يتطلب إذنًا كتابيًا.
- لا تُستخدم ترويسات تمويه متصفح؛ الوكيل الوصفي `t3meem-archive/1.0` يكفي، و`robots.txt` ينفَّذ برمجًا وفق RFC 9309 مع Crawl-delay وتأخير مهذب.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id moi --live
```
