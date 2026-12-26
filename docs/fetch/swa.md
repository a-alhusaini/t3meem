# طريقة الحصد — الهيئة السعودية للمياه (`swa`)

## المنهج المختار

**الاستراتيجية:** `html-section` — صفحات HTML خادمية رسمية على `https://www.swa.gov.sa/` (تطبيق Angular مع Server-Side Rendering) تعيد المحتوى كاملًا عبر HTTP بلا JavaScript وبلا WAF، مع ترويسة `User-Agent: Mozilla/5.0`.

1. **الأنظمة واللوائح والقرارات:** `https://www.swa.gov.sa/ar/regulations-rules`
   - جدول HTML خادمي يعرض أول 10 مستندات من أصل 35، بأعمدة: العنوان، التصنيف (الأنظمة واللوائح / القرارات / الأدلة والقواعد والأطر التنظيمية / الأكواد والمعايير)، الإجراء («تنزيل»).
   - كل صف يحمل رابط PDF مباشر إما على `https://swa-cdn.swa.gov.sa/Reports/...` / `.../ServiceGuides/...` أو نسبيًا مثل `../../assets/regulationsRules/Regulations_Governing_the_Licensee’s_Compliance_in_Providing_Water_Services.pdf` (يُحسم إلى `https://www.swa.gov.sa/assets/regulationsRules/...`).
   - الترقيم يتم في المتصفح (client-side) ولا يتغير المحتوى مع `?page=2`؛ لكن **كتالوج المستندات الـ35 كاملًا** (العناوين العربية والإنجليزية والتصنيف ومسار PDF لكل لغة) مضمّن في حزمة JavaScript الرسمية `https://www.swa.gov.sa/ar/chunk-LBWOH2WW.js` (38 عنصر `TitleAr` منها 35 مستندًا)، فيمكن استخراجه برمجيًا عند الحاجة.
   - النسخة الإنجليزية `https://www.swa.gov.sa/en/regulations-rules` تعيد 200 وتعرض 10 صفوف إنجليزية بروابط PDF مختلفة (نسخ إنجليزية/عربية).

2. **أخبار وإعلانات الهيئة:** `https://www.swa.gov.sa/ar/news`
   - HTML خادمي (~138KB) فيه 9 بطاقات لكل صفحة من إجمالي 224 («إظهار 1 إلى 9 من 224»)، كل بطاقة بعنوان وتاريخ (مثل `Dec 23, 2026`) ورابط تفصيلي `/ar/news/<slug>`.
   - صفحة الخبر التفصيلية (مثل `https://www.swa.gov.sa/ar/news/Launches`) تعيد 200 وتحتوي التاريخ والنص الكامل.
   - الترقيم client-side ولا يعمل معه `?page=`؛ ولتعداد كل الأخبار (224) نستخدم `sitemap.xml`.

3. **خريطة الموقع:** `https://www.swa.gov.sa/sitemap.xml`
   - معلنة في `robots.txt` (`Disallow:` فارغ، `Sitemap: https://www.swa.gov.sa/sitemap.xml`).
   - تعيد 200 `application/xml` (~84KB) و**696 رابط `<loc>`** تشمل 224 رابط `/ar/news/<slug>` عربيًا والصفحات الثابتة، لكنها **لا تسرد** ملفات PDF للمستندات التنظيمية.

## الأدلة المكتشفة

- `robots.txt` (200): يسمح بالزحف ويعلن خريطة الموقع.
- `https://www.swa.gov.sa/ar/` (200، ~179KB): HTML خادمي كامل.
- `sitemap.xml` (200، ~84KB): 696 رابطًا؛ 224 رابط أخبار عربية منها `/ar/news/Launches` و`/ar/news/SWaIssues`.
- `/ar/regulations-rules` (200، ~151KB): 10 صفوف ظاهرة من 35 مستندًا. روابط PDF مكتشفة:
  - `https://swa-cdn.swa.gov.sa/Reports/Rules_and_conditions_for_a_non-network_water_services_management_license.pdf`
  - `https://swa-cdn.swa.gov.sa/Reports/tariff-261123-ar.pdf`
  - `https://swa-cdn.swa.gov.sa/Reports/Arabic_version_11_4%20original_2.pdf`
  - `https://swa-cdn.swa.gov.sa/Reports/WWSPG-1.5.1.pdf`
  - `https://swa-cdn.swa.gov.sa/Reports/Water_Meter_Inspection_Guide_2025.pdf`
  - `https://swa-cdn.swa.gov.sa/Reports/GIWSP-ar.pdf`
  - `https://swa-cdn.swa.gov.sa/ServiceGuides/ar/RPWWstSADDP.pdf`
  - `https://swa-cdn.swa.gov.sa/Reports/WSTG_V8.pdf`
  - `https://swa-cdn.swa.gov.sa/Reports/Water_Sector_Regulatory_Documents_2026_1447H.pdf`
  - `https://www.swa.gov.sa/assets/regulationsRules/Regulations_Governing_the_Licensee’s_Compliance_in_Providing_Water_Services.pdf` (رابط نسبي في الصفحة)
- `/ar/media-library` (200): 24 عنصر وسائط.
- **واجهة JSON للبحث:** `https://www.swa.gov.sa/ar/api/search?term=<query>` (و`/api/search` يحوّل 301 إلى `/ar/api/search`) تعيد 200 `application/json` كمصفوفة عناصر بحقول `route`، `title`، `description`، `snippet`، `score`؛ مفيدة لاكتشاف روابط الأخبار/الصفحات لكنها ليست قائمة شاملة ولا تفهرس ملفات المستندات التنظيمية (`term=التعاميم` يعيد `[]`).
- **لا توجد خلاصات RSS/Atom:** `/ar/rss.xml` و`/rss.xml` و`/ar/feed` و`/feed` و`/sitemap_index.xml` كلها 404.
- TLS متحقق (HTTP/2 عبر Cloudflare، `ssl_verify_result=0`)، ولا ترويسات إلزامية ولا ملفات تعريف ارتباط مطلوبة.

### حقول الصفحات المهمة

- جدول اللوائح: العنوان + التصنيف + رابط `<a href="...pdf">` («تنزيل»).
- بطاقات الأخبار: العنوان + التاريخ النصي + رابط `/ar/news/<slug>`.
- `sitemap.xml`: عناصر `<loc>` فقط (دون `<lastmod>`).

## الحدود والقيود

- لا توجد صفحة تعاميم منفصلة ولا خلاصة RSS/Atom ولا واجهة JSON لقائمة المستندات أو الأخبار.
- `/ar/regulations-rules` تعرض خادميًا 10 من 35 مستندًا فقط والترقيم client-side (`?page=` مُتجاهَل)؛ الكتالوج الكامل (35) مضمّن في `chunk-LBWOH2WW.js` الرسمي أو يُقرأ عبر متصفح.
- `/ar/news` تعرض 9 من 224 خبرًا خادميًا والترقيم client-side؛ يُستكمل التعداد عبر `sitemap.xml` ثم جلب صفحات الأخبار التفصيلية.
- `sitemap.xml` لا يسرد ملفات PDF للمستندات التنظيمية.
- بعض روابط PDF نسبية أو تحتوي مسافات/أقواس/نصوصًا عربية مشفّرة URL-encoding؛ يلزم حسم الروابط النسبية والحفاظ على النسبة المئوية عند الطلب.
- التصنيف يعتمد الكلمات المفتاحية (تعميم/قرار/لائحة/قواعد/ضوابط/دليل) لتمييز التعاميم عن الأدلة التشغيلية.
- لا حاجة لسقوط TLS غير المتحقق ولا لترويسات خاصة؛ يكفي `User-Agent` متصفح.

## أمر الإثبات

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id swa --live
```
