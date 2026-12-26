# وزارة الحج والعمرة (`muhu`) — الجلب عبر واجهات JSON الرسمية `/s-core/customApi`

## الطريقة الأفضل
الموقع الرسمي <https://haj.gov.sa/> مبني على Next.js/Sitecore، وقوائم الوثائق والأخبار تُحمَّل عبر JavaScript من واجهتين رسميتين JSON:

1. **مكتبة الوثائق (الأنظمة واللوائح والتعليمات والتعاميم):**
   ```bash
   curl -sS -L --compressed -A 'Mozilla/5.0' -H 'Accept: application/json' \
     'https://haj.gov.sa/s-core/customApi/Document-Library/GetAll?Language=ar&PageSize=100&PageNumber=1'
   ```
   المعاملات المدعومة (مكتشفة من حزمة JavaScript الأمامية `8081.cfd2be17b019df63.js`):
   `Language=ar`, `PageSize`, `PageNumber`, `Search`, `SortBy`, `Category`.
   لتصفية «تعليمات وتعاميم» فقط:
   ```bash
   curl -sS -L --compressed -A 'Mozilla/5.0' -H 'Accept: application/json' \
     'https://haj.gov.sa/s-core/customApi/Document-Library/GetAll?Language=ar&PageSize=100&PageNumber=1&Category=f7c3840f-b19a-4033-91cc-c1585ef4d483'
   ```
   حقول الاستجابة: `total`, `pageNumber`, `items[].title`, `items[].description.value`, `items[].documentStatus`, `items[].documentNumber`, `items[].documentFileUrl.url` (رابط PDF مباشر), `items[].categories[].categoryId/categoryName`, `items[].date`, `items[].itemId`, `items[].itemPath`.

2. **أخبار الوزارة وإعلاناتها:**
   ```bash
   curl -sS -L --compressed -A 'Mozilla/5.0' -H 'Accept: application/json' \
     'https://haj.gov.sa/s-core/customApi/News/GetAll?Language=ar&PageSize=100&PageNumber=1'
   ```
   الحقول: `total`, `pageNumber`, `items[].title`, `items[].description.value`, `items[].publishDate`, `items[].itemId`, `items[].itemPath`, `items[].imageItem`.

3. **صفحات الوثائق HTML (روابط الملفات المباشرة):** رغم أن قائمة مكتبة الوثائق تُرسم عبر JavaScript، فإن صفحة كل وثيقة HTML ثابتة وتحتوي العنوان ورابط PDF مباشر داخل `<a href>` (مثل `https://haj.gov.sa/s-core/-/media/Project/HAJJ/PDF-and-FILES/Document-Library/...pdf`). صفحات وثائق «تعليمات وتعاميم» الثلاث:
   - <https://haj.gov.sa/ar/About-the-ministry/Regulations-and-Rules/Procedures-of-the-Committee-for-Reviewing-Violations-of-Domestic-Hajj-Services>
   - <https://haj.gov.sa/ar/About-the-ministry/Regulations-and-Rules/Instruction-Manual-Regulating-Hajj-Affairs-for-the-Year-1443-AH>
   - <https://haj.gov.sa/ar/About-the-ministry/Regulations-and-Rules/Security-Clearance-for-Companies-and-Institutions-Operating-in-Services-Rajab-1437-AH>

4. **فهرس احتياطي:** خرائط الموقع الرسمية <https://haj.gov.sa/sitemap.xml> (HTTP 200، نحو 1.03MB، 4,830 رابطًا بجميع اللغات منها 686 عربيًا) وتسرد صفحات الأنظمة واللوائح وأخبار الوزارة مع `lastmod`.

## الأدلة والمكتشف حيًا
- **الترويسة الإلزامية:** جدار Cloudflare يعيد HTTP 403 وصفحة `Just a moment...` عند استخدام User-Agent متصفح Chrome كامل، بينما `User-Agent: Mozilla/5.0` (أو curl) يعيد HTTP 200. لذلك تُثبَّت ترويسة `User-Agent: Mozilla/5.0` مع `Accept: application/json` للواجهات.
- **واجهة مكتبة الوثائق:** أعادت HTTP 200 ونوع `application/json` و`total=21` كلها بحالة «ساري»: 15 «اللوائح و الأنظمة»، 3 «تعليمات وتعاميم»، 2 «شروط وضوابط»، 1 «مستندات إضافية». أحدث وثيقة «اللائحة التنفيذية لنظام مقدمي خدمة حجاج الخارج» (رقم 22، 2026-06-24).
- **تصنيف «تعليمات وتعاميم» (`Category=f7c3840f-b19a-4033-91cc-c1585ef4d483`):** 3 وثائق:
  - «إجراءات عمل لجنة النظر في مخالفات خدمة حجاج الداخل» (رقم 2، 2021-10-28) — <https://haj.gov.sa/ar/About-the-ministry/Regulations-and-Rules/Procedures-of-the-Committee-for-Reviewing-Violations-of-Domestic-Hajj-Services> — PDF: <https://haj.gov.sa/-/media/Project/HAJJ/PDF-and-FILES/Document-Library/Procedures-of-the-Committee-for-Reviewing-Violations-of-Domestic-Hajj-Services/AR-Procedures-of-the-Committee-for-Reviewing-Violations-of-Domestic-Hajj-Services.pdf>
  - «كتيب التعليمات المنظمة لشؤون الحج عام 1443هـ» (رقم 30، 2021-09-14) — <https://haj.gov.sa/ar/About-the-ministry/Regulations-and-Rules/Instruction-Manual-Regulating-Hajj-Affairs-for-the-Year-1443-AH> — PDF تحت نفس المسار `/AR-Instruction-Manual-Regulating-Hajj-Affairs-for-the-Year-1443-AH.pdf`.
  - «التصريح الأمني للشركات والمؤسسات العاملة في مجال خدمات معتمري الخارج رجب 1437هـ» (رقم 30، 2021-09-14) — <https://haj.gov.sa/ar/About-the-ministry/Regulations-and-Rules/Security-Clearance-for-Companies-and-Institutions-Operating-in-Services-Rajab-1437-AH>
- **واجهة الأخبار/الإعلانات:** أعادت HTTP 200 و`total=297` مرتبة تنازليًا بالتاريخ؛ أحدث العناصر: 2026-12-24 «وزارة الحج والعمرة تعلن بدء تسجيل بيانات الراغبين في الحج من داخل المملكة» (<https://haj.gov.sa/ar/Media-Center/Ministry-News/2026/The-Ministry-of-hajj-and-umrah-announces-the-start-of-registration-hajj-from-within-the-Kingdom>)، 2026-12-20 «تطبيق نسك يحصد 5 جوائز ضمن جائزة تجربة العميل السعودية»، 2026-12-13 «إطلاق الموسم الثاني من حملة جاي للعمرة»، 2026-12-10 «إتاحة حجز باقات العمرة عبر تطبيق نسك»، 2026-12-09 «إتاحة تقسيط الغرامات المالية».
- **فحوصات بديلة:** `/rss.xml` و`/feed` و`/ar/rss.xml` و`/sitemap_index.xml` و`/ar/sitemap.xml` و`/api` كلها تعيد HTTP 200 بنوع `text/html` (صفحة SPA وليست خلاصة RSS/Atom). `/api/sitemap` يعيد نفس `sitemap.xml`. صفحات `/ar` و`/ar/About-the-ministry/Regulations-and-Rules` و`/ar/Media-Center/Ministry-News` تعمل بـ `Mozilla/5.0` لكن قوائمها تُرسم عبر JavaScript ولا تظهر روابطها في HTML الثابت، بينما صفحات الوثائق الفردية المذكورة أعلاه تعيد HTTP 200 وتحتوي روابط PDF مباشرة قابلة للاستخراج.

## القيود
- لا توجد خلاصة RSS/Atom حقيقية ولا أرشيف تعاميم يومية منفصل؛ مكتبة الوثائق صغيرة (21 وثيقة فقط، 3 ضمن «تعليمات وتعاميم») والأخبار/الإعلانات الحديثة تظهر ضمن `News/GetAll` المختلط بالأخبار الصحفية.
- يجب إرسال `User-Agent: Mozilla/5.0`؛ محاكاة Chrome الكامل تُحجب بـ HTTP 403 من Cloudflare.
- `Category` في `Document-Library/GetAll` يتطلب GUID التصنيف (القيمة `3` تعيد HTTP 400 `Invalid Category ID`)، و`Sortby=DATE_DESCENDING` على `News/GetAll` يعيد HTTP 500 بينما الترتيب الافتراضي تنازلي بالتاريخ.
- الواجهتان تحت `/s-core/customApi` وقد يتغير مسارهما أو حقولهما عند تحديث الموقع؛ `robots.txt` يمنع `/api/` و`/sitecore/` فقط.
- روابط PDF النسبية في استجابة API تبدأ بـ `/-/media/...` ويجب إكمالها بـ `https://haj.gov.sa`، أما في صفحات HTML فتظهر بصيغة `https://haj.gov.sa/s-core/-/media/...`. TLS عادي يعمل دون `-k`.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id muhu --live
```
