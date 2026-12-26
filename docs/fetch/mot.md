# وزارة النقل والخدمات اللوجستية (mot)

## الطريقة الأفضل
الموقع الرسمي الحالي <https://mot.gov.sa/> مبني على Liferay (واجهة DGA الجديدة) ولا يوفّر قسمًا مستقلًا للتعاميم أو القرارات. بعد فحص الموقع الحي:
- المسارات المحتملة مثل `/ar/circulars` و`/en/circulars` و`/ar/announcements` و`/ar/web/guest/circulars` و`/ar/Pages/Circulars.aspx` كلها ترجع 404.
- البحث الداخلي `https://mot.gov.sa/ar/search?q=تعميم` و`?q=تعاميم` يعيد **0 نتائج**.
- لا توجد خلاصة RSS/Atom ولا واجهة JSON رسمية مفيدة.

لذلك أفضل طريقة رسمية متاحة للحصد هي صفحة **الأخبار/الإعلانات**:

<https://mot.gov.sa/ar/news>

وهي صفحة HTML ثابتة (HTTP 200) تعرض 123 خبرًا/إعلانًا (12 في الصفحة الأولى) مع العنوان والتصنيف القطاعي (البحري، الجوي، السككي، الطرق، اللوجستي، الوزارة) والتاريخ ورابط الخبر على `/ar/w/<slug>`. تُضاف إليها:
- صفحة اللوائح والأنظمة والأدلة: <https://mot.gov.sa/ar/regulations-rules-and-guides> (تعرض حاليًا مكتبة البيانات المفتوحة وبطاقة السياسة العامة لقطاع البريد `/ar/postregulations`).
- خريطة الموقع الرسمية: <https://mot.gov.sa/sitemap.xml> (224 رابطًا فريدًا، منها 142 رابط `news-details` للغتين).

الاستخراج من صفحة الأخبار يكون من روابط `<a href="https://mot.gov.sa/ar/w/...">` مع العنوان `<h3>` والتاريخ والتسمية القطاعية، دون الحاجة إلى ترويسات خاصة أو JavaScript.

## الأدلة والروابط المكتشفة
- `/ar/news` أعادت HTTP 200 بحجم ~297–322KB عبر أداة المشروع (الإثبات الحي الأخير: 322157 بايت) و112 رابطًا مستخرجًا و**123 خبرًا** («مجموع الأخبار: 123»). أحدث الأمثلة:
  - <https://mot.gov.sa/ar/w/transport-minister-inspects-hail-international-airport> — وزير النقل والخدمات اللوجستية يتفقد مطار حائل الدولي (2/12/2026، الجوي)
  - <https://mot.gov.sa/ar/w/transport-minister-inspects-hail-passenger-train-station> — يتفقد محطة قطار الركاب في حائل (2/12/2026، السككي)
  - <https://mot.gov.sa/ar/w/transport-minister-transport-and-logistics-sector-investments-to-reach-sar45-billion-in-2026> — استثمارات القطاع تصل إلى 45 مليار ريال
  - <https://mot.gov.sa/ar/w/transport-minister-visits-early-warning-center-at-general-food-security-authority> — زيارة مركز الإنذار المبكر
  - <https://mot.gov.sa/ar/w/transport-ministry-university-of-jeddah-launch-the-container-incubator-to-develop-innovative-transport-solutions> — إطلاق حاضنة «كونتينر»
  - <https://mot.gov.sa/ar/w/transport-ministry-showcases-efforts-to-serve-pilgrims-at-hajj-conference> — مشاركة في مؤتمر ومعرض الحج
- `/ar/regulations-rules-and-guides` أعادت HTTP 200 (~263KB) و81 رابطًا: **17 ملف xlsx** للبيانات المفتوحة تحت `/documents/7507107/7507109/` وبطاقة السياسة العامة لقطاع البريد:
  - <https://mot.gov.sa/ar/postregulations>
  - لا توجد روابط PDF ولا كلمة «تعميم» في الصفحة.
- `sitemap.xml` أعاد HTTP 200 بحجم ~116KB ونوع `application/xml` وفيه **224 رابطًا فريدًا** (منها 71 `/ar/news-details` و71 `/en/news-details` و18 `e-services-details` وبقية الصفحات الثابتة). الصفحات التفصيلية `/ar/news-details?contentId=<id>` تعرض عنوانًا عامًا ولا تحوي العنوان في HTML الثابت، لذا تُفضَّل روابط `/ar/w/<slug>` المستخرجة من صفحة الأخبار.
- الخلاصات: `/rss` و`/ar/rss.xml` و`/en/rss.xml` و`/ar/news/rss` و`/atom.xml` و`/feed` و`/ar/feed` كلها 404، ولا تحتوي الصفحات على `<link rel="alternate">` لخلاصة.
- واجهات API: `/o/headless-delivery/v1.0/sites` و`/o/headless-admin-content/v1.0/sites` ترجع 404 JSON، و`/api/jsonws` ترجع صفحة «MOTLS Support» بصيغة HTML (ليست API).
- TLS يعمل بشكل طبيعي دون `-k` (`tls_insecure=false`)، ولا توجد ترويسات مطلوبة ولا WAF.
- `robots.txt` يسمح بـ `/`، ويحجب `/ar/news?` و`/en/news?` و`/web/guest/`، ويعلن `Sitemap: https://mot.gov.sa/sitemap.xml`.

## الامتثال (robots/ToS)
- يُحجب صراحةً في `robots.txt`: `/ar/news?` و`/en/news?` و`/web/guest/` و`/c/` و`/login|signin` — **لا تُجلب أي رابط استعلام ترقيم** مثل `/ar/news?delta=4`؛ اكتفاءً بالصفحة الأولى من `/ar/news` و`/ar/regulations-rules-and-guides` و`sitemap.xml`. يفرض `common.fetch_page` robots.txt وفق RFC 9309 قبل أي جلب، ولا تُختار روابط الاستعلام في `select_discovery_links` أصلًا.
- الهوية المستخدمة: `User-Agent: t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)` بلا انتحال متصفح، وفصل زمني مهذب بين الطلبات لكل مضيف، و`retries=1`، وعدم رفع threads.
- شهادة TLS تعمل بشكل طبيعي؛ **لا يُستخدم `-k`/insecure fallback** لهذا المضيف (يتطلب تفعيلًا صريحًا من المشغّل عدا ذلك).
- **الأرشيف رابط فقط (link-only):** تُحفظ روابط رسمية `/ar/w/<slug>` مع العنوان والتاريخ والإسناد إلى mot.gov.sa فقط؛ لا تُنسخ نصوص الأخبار ولا ملفات xlsx/PDF محليًا ولا يُعاد نشرها، احترامًا لشرط «جميع الحقوق محفوظة» وشروط إعادة استخدام البيانات المفتوحة (عدم التحريف + رابط البوابة). أي أرشفة مستقبلية للملفات تتطلب مراجعة تلك الشروط أولًا.

## القيود
- **لا يوجد قسم تعاميم/قرارات على موقع الوزارة حاليًا**؛ التعاميم القطاعية التشغيلية للنقل البري والبحري والسككي تصدر عن الهيئة العامة للنقل <https://tga.gov.sa/> وليست منشورة على `mot.gov.sa`.
- صفحة الأخبار تعرض 12 عنصرًا فقط افتراضيًا. الترقيم عبر `?delta=..&start=..` (المعامل `start` رقم صفحة يبدأ من 1؛ مثل `delta=60&start=2` يجلب العناصر 61–120) لكن `robots.txt` يحجب `/ar/news?`، لذا يُكتفى بالصفحة الأولى و`sitemap.xml` أو تُحترم سياسة robots عند الجدولة.
- صفحة اللوائح لا تعرض حاليًا سوى البيانات المفتوحة وسياسة البريد؛ لا ملفات PDF أو تعاميم.
- `/ar/news-details?contentId=` صفحات هيكلية JS بلا عنوان في المصدر؛ استخدم روابط `/ar/w/<slug>`.
- لا توجد خلاصة RSS/Atom ولا JSON API؛ TLS عادي ولا حاجة لترويسات أو fallback غير آمن.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id mot --live
```
