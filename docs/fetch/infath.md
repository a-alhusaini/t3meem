# مركز الإسناد والتصفية (إنفاذ) — infath

## الطريقة الأفضل
الموقع الرسمي <https://infath.gov.sa/ar/> مبني على ASP.NET MVC ويُعيد صفحات HTML ثابتة (HTTP 200) دون JavaScript أو ترويسات خاصة عدا `User-Agent: Mozilla/5.0`. لا يملك الموقع قسمًا بعنوان «تعاميم»، لذلك تُحصد المعلومة الرسمية من قسمين HTML:

1. **الأخبار والإعلانات الرسمية (مركز الأخبار):**
   <https://infath.gov.sa/ar/media-center/news/>
   - يعرض 6 بطاقات لكل صفحة بروابط `/ar/media-center/news/<id>/`.
   - الترقيم عبر `?searchAbout=&sort=&pageNo=0` حتى `pageNo=7` (8 صفحات).
   - أمثلة روابط مكتشفة: `/ar/media-center/news/11072/`، `/11071/`، `/221133/`، `/6754/`، `/1014/`، `/5423/`.

2. **الأنظمة واللوائح:**
   <https://infath.gov.sa/ar/about/rules-and-regulations/>
   - يعرض وثيقة «تنظيم مركز الاسناد والتصفية» مع ترقيم `?pageNo=0..2`.
   - رابط الوثيقة في HTML مُرمّز بـ HTML entities، وبعد فكّه وpercent-encoding يصبح:
     <https://infath.gov.sa/ar/about/rules-and-regulations/%D8%AA%D9%86%D8%B8%D9%8A%D9%85-%D9%85%D8%B1%D9%83%D8%B2-%D8%A7%D9%84%D8%A7%D8%B3%D9%86%D8%A7%D8%AF-%D9%88%D8%A7%D9%84%D8%AA%D8%B5%D9%81%D9%8A%D8%A9/>

3. **sitemap.xml (مساعد اكتشاف فقط):**
   <https://infath.gov.sa/sitemap.xml> — مُشار إليه من `robots.txt`، يعيد 200 و**353** رابط `<loc>` (بترميز utf-16) يشمل صفحات الأخبار والوثائق التنظيمية. لا يُعتمد كمصدر أساسي لأن بعض روابطه بصيغة `http` ومسارات عربية غير مُرمّزة.

## الأدلة والروابط المكتشفة
- الصفحة الرئيسية `/ar/` أعادت 200 (~242KB)، وقائمة الأخبار أعادت 200 (~209KB) مع 6 روابط أخبار وترقيم حتى `pageNo=7`.
- صفحة الأنظمة واللوائح أعادت 200 (~211KB) مع رابط وثيقة «تنظيم مركز الاسناد والتصفية» و**8 ملفات PDF تنظيمية فريدة** (16 رابط href) تحت `/media/<token>/…`، مثل:
  - <https://infath.gov.sa/media/4yoiuika/وثيقة-ضوابط-الإسناد-لوكلاء-البيع-العقاري.pdf> — ضوابط الإسناد لوكلاء البيع العقاري
  - <https://infath.gov.sa/media/l42cugbb/قواعد-أعمال-المركز.pdf> — قواعد أعمال المركز
  - <https://infath.gov.sa/media/tsupziam/دليل-أعمال-وكيل-البيع-العقاري_تحديث-الإصدار-الثالث_30122025-1.pdf> — دليل أعمال وكيل البيع العقاري (الإصدار الثالث)
- `robots.txt` يعيد `Allow: /` ويشير إلى `Sitemap: https://infath.gov.sa/sitemap.xml`.
- لا توجد خلاصة RSS/Atom (`/ar/rss` يعيد 404)، ولا توجد واجهة JSON/API عامة للتعاميم في HTML.

## القيود
- لا يوجد قسم مخصص للتعاميم؛ الإعلانات والتعاميم الرسمية تُنشر ضمن الأخبار والأنظمة واللوائح، فيلزم فلترة العنوان/النص.
- الترقيم بمعامل `?pageNo=N` ويبدأ من 0.
- روابط المسارات العربية في HTML مُرمّزة HTML entities وتحتاج فكّ الترميز ثم percent-encoding عند الطلب.
- `sitemap.xml` بترميز utf-16 وبعض روابطه `http`.
- TLS يعمل دون `-k` ولا توجد ترويسات إلزامية غير `User-Agent` متصفح.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id infath --live
```
