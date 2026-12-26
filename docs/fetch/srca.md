# هيئة الهلال الأحمر السعودي (srca) — واجهات WordPress REST الرسمية + خلاصات RSS

## الطريقة الأفضل
النطاق القديم `www.srca.org.sa` لم يعد يعمل: `www.srca.org.sa` غير قابل للحل (NXDOMAIN) و`srca.org.sa` (149.3.172.101) ينتهي بالمهلة على المنفذين 80 و443. النطاق الرسمي العامل حاليًا هو **<https://www.srca.gov.sa/>** (وأيضًا <https://srca.gov.sa/>) وهو موقع WordPress يعيد HTTP 200 (~434KB) بدون حاجة إلى TLS غير آمن أو مصادقة.

لا يوجد على الموقع قسم تعاميم مخصص (البحث في REST عن «تعميم» يعيد `[]`، ولا يوجد مسار `circulars` في `page-sitemap.xml`). أفضل طريقة رسمية مباشرة هي حصد المصادر الرسمية التالية معًا ثم تصفية المحتوى:

1. **واجهات WordPress REST العامة** (`wp-json/wp/v2`، JSON بلا مصادقة):
   - الإعلانات: <https://www.srca.gov.sa/wp-json/wp/v2/announcements?per_page=100&_fields=id,date,modified,link,title,excerpt,content> (`X-WP-Total: 2`).
   - الأخبار: <https://www.srca.gov.sa/wp-json/wp/v2/news?per_page=100&page=1&_fields=id,date,modified,link,title,excerpt> (`X-WP-Total: 160`، `X-WP-TotalPages: 2`؛ الصفحة الثانية `?page=2` تعيد 60 خبرًا).
   - الوثائق التنظيمية المفتوحة: <https://www.srca.gov.sa/wp-json/wp/v2/open-source?per_page=100&_fields=id,date,modified,link,title,excerpt> (`X-WP-Total: 13`).
   - الحقول المتاحة: `id`, `date`, `modified`, `link`, `title.rendered`, `excerpt.rendered`, و`content.rendered` (عند طلبها) مع روابط HTML داخل المحتوى.
2. **خلاصتا RSS 2.0 الرسميتان** للفحص الدوري السريع:
   - الإعلانات: <https://www.srca.gov.sa/announcements/feed/> (عنصران، ~3.1KB).
   - الأخبار: <https://www.srca.gov.sa/news/feed/> (آخر 6 عناصر، ~7.9KB).
   - ملاحظة: خلاصة الجذر <https://www.srca.gov.sa/feed/> فارغة (0 عنصر)، و<https://www.srca.gov.sa/open-source/feed/> يعيد HTML وليس RSS.
3. **صفحة «أنظمة ولوائح الهيئة»** الرسمية: <https://www.srca.gov.sa/open-sources/rules-and-regulations-of-the-authority-ar/> (HTTP 200، ~329KB) وتعرض 4 روابط PDF مباشرة (نظام الشارة، تنظيم الهيئة، قانون ممارسة المهن الصحية، دليل الخدمات الرقمي).
4. **خرائط الموقع** (Yoast، عبر <https://www.srca.gov.sa/sitemap_index.xml>، 19 خريطة فرعية) لاكتشاف الأرشيف: `announcements-sitemap.xml` (7 `<loc>` مكررة ar/en)، `news-sitemap.xml` (324 `<loc>`)، `open-source-sitemap.xml` (25 `<loc>`)، `page-sitemap.xml` (44 `<loc>`).

## الأدلة والروابط المكتشفة
- **النطاق**: `srca.org.sa` يحل إلى `149.3.172.101` لكن الاتصال ينتهي بالمهلة (`curl (28)`)، و`www.srca.org.sa` يفشل في الحل (`curl (6)`). `www.srca.gov.sa` و`srca.gov.sa` يحلان إلى `212.138.134.102` ويعيدان HTTP 200 (WordPress، nginx، Yoast SEO). TLS يتحقق عاديًا (`ssl_verify_result=0`) دون `-k`، والطلب يعمل دون `User-Agent` (HTTP 200) ونستخدم `User-Agent: Mozilla/5.0`. `robots.txt` يعيد 404.
- **الإعلانات**: عنصران فقط — «اللجنة المحلية لأخلاقيات البحوث» (2025-08-24) <https://www.srca.gov.sa/announcements/%d8%a7%d9%84%d9%84%d8%ac%d9%86%d8%a9-%d8%a7%d9%84%d9%85%d8%ad%d9%84%d9%8a%d8%a9-%d9%84%d8%a3%d8%ae%d9%84%d8%a7%d9%82%d9%8a%d8%a7%d8%aa-%d8%a7%d9%84%d8%a8%d8%ad%d9%88%d8%ab/> و«منصة المنقولات» (2025-08-24، معدّل 2026-11-12) <https://www.srca.gov.sa/announcements/%d9%85%d9%86%d8%b5%d8%a9-%d8%a7%d9%84%d9%85%d9%86%d9%82%d9%88%d9%84%d8%a7%d8%aa/>. ملاحظة: رابط PDF داخل الإعلان الأول يشير إلى النطاق الاختباري `uatportal.srca.org.sa`.
- **الأخبار**: 160 خبرًا (أحدثها 2026-11-30 «الهلال الأحمر السعودي يفوز بعضوية مجلس إدارة الاتحاد الدولي لجمعيات الصليب الأحمر والهلال»، والأقدم 2025-05-13). خلاصة الأخبار تعيد 6 عناصر فقط.
- **الوثائق التنظيمية**: 13 عنصرًا عبر `open-source`، منها «تنظيم هيئة الهلال الأحمر السعودي»، «نظام استخدام وحماية شارة واسم الهلال الأحمر وما في حكمهما»، «قانون ممارسة المهن الصحية»، «نطاق العمل الوطني لممارسة الخدمات الإسعافية الطارئة»، «نظام الفرز في مرحلة ما قبل المستشفى»، «البروتوكول الطبي» (<https://www.srca.gov.sa/open-source/clinical-practice-guidelines-of-ems/>)، إضافة إلى التقارير السنوية. ومن ملفات PDF المباشرة: <https://www.srca.gov.sa/wp-content/uploads/2025/07/%d9%86%d8%b8%d8%a7%d9%85-%d9%87%d9%8a%d8%a6%d8%a9-%d8%a7%d9%84%d9%87%d9%84%d8%a7%d9%84-%d8%a7%d9%84%d8%a3%d8%ad%d9%85%d8%b1-%d8%a7%d9%84%d8%b3%d8%b9%d9%88%d8%af%d9%8a.pdf> و<https://www.srca.gov.sa/wp-content/uploads/2025/06/executive-regulations-health-profession.pdf>.
- **واجهات أخرى مفحوصة**: `/wp-json/` يعرض فضاءات أسماء عديدة (Elementor، JetEngine، Yoast، WPML، إلخ) لكن لا يوجد فيها مسار تعاميم/إعلانات إضافي مفيد؛ `/wp-json/wp/v2/types` يعرض أنواع `announcements` («الإعلانات») و`news` («أخبار الهيئة») و`open-source` («Open Data»). `wp/v2/open-sources` يعيد 4 تصنيفات صفحات (أنظمة ولوائح، تقارير سنوية، مدونة إسعافية، دليل استخدام البيانات المفتوحة).

## القيود
- لا ينشر الموقع قسمًا مخصصًا لتعاميم الإسعاف والسلامة؛ يجب جمع الإعلانات والأخبار والوثائق التنظيمية ثم تصفية العناوين/النصوص بكلمات مثل تعميم/تعليمات/ضوابط/آلية/سلامة.
- الإعلانات الرسمية عنصران فقط، ومعظم الأخبار إعلامية مؤسسية وليست تعاميم؛ الوثائق التنظيمية 13 عنصرًا تشمل أنظمة ولوائح وبروتوكولات وتقارير.
- حد WordPress REST هو 100 عنصر/صفحة؛ الأخبار على صفحتين (`?page=1` و`?page=2`). خلاصات RSS لا تدعم الترقيم (2 إعلانًا و6 أخبار فقط).
- النطاق القديم `srca.org.sa` / `www.srca.org.sa` غير قابل للاستخدام حاليًا؛ يجب الاعتماد على `srca.gov.sa`. خريطة الموقع لا تفصل التعاميم؛ `robots.txt` مفقود (404) ويلزم فاصل زحف مهذّب.
- روابط PDF داخل بعض الإعلانات قد تشير إلى `uatportal.srca.org.sa` بدل النطاق الرسمي، فيلزم استبدال النطاق أو التحقق منه عند تنزيل الأصل.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id srca --live
```

نتيجة الإثبات الحي: `[OK ] srca (هيئة الهلال الأحمر السعودي)` ثم `PROFILES: total=1 passed=1 failed=0 live=True` مع خروج بالرمز 0.
