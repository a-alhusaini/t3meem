# وزارة التعليم (moe) — جلب الأخبار/الإعلانات من المركز الإعلامي الرسمي

## الطريقة الأفضل
الموقع الرسمي <https://moe.gov.sa/> يعيد توجيه `/` إلى `/ar`، وهو موقع HTML مُقدَّم من الخادم (لا يحتاج JavaScript) بدون ترويسات خاصة ولا WAF. لا يوجد قسم مخصص للتعاميم ولا خلاصة RSS/Atom ولا API JSON، لذلك أفضل مصدر رسمي قابل للجلب هو قائمة المركز الإعلامي (الأخبار وإعلانات الوزارة):

- القائمة الأساسية: <https://moe.gov.sa/ar/updates-and-media/updates>
- بحث عناوين التعاميم: <https://moe.gov.sa/ar/updates-and-media/updates?q=%D8%AA%D8%B9%D9%85%D9%8A%D9%85> (كلمة «تعميم»)
- خريطة الموقع: <https://moe.gov.sa/sitemap.xml>

الصفحة تعرض **5,390 نتيجة** على **225 صفحة** (24 عنصرًا لكل صفحة). الترقيم عبر `?page=2..225`، وتصفية السنة عبر `?year=YYYY`، والترتيب الأقدم عبر `?sort=oldest`، والبحث في العناوين عبر `?q=<كلمة>`. كل عنصر رابط بصيغة:

```
/ar/updates-and-media/updates/<slug>
```

مع تاريخ هجري/ميلادي وعنوان، وتوجد نسخة إنجليزية على `/en/updates-and-media/updates`.

`robots.txt` يعلن `Allow: /` ولا يقيّد الزحف، ويشير إلى `Sitemap: http://portal-new.moe.gov.sa/sitemap.xml`. ملف `sitemap.xml` على `moe.gov.sa` يعمل ويعيد HTTP 200 (~1.37MB، `application/xml`) وفيه **6,011 رابطًا** منها **5,390 رابط تحديث فريدًا** تحت `/ar/updates-and-media/updates/` (مطابقة لعدد نتائج القائمة) مع `<lastmod>` لمعظمها (5,048). مهم: روابط sitemap تستخدم المضيف الداخلي `http://portal-new.moe.gov.sa` الذي لا يُحل عبر DNS من خارج الشبكة، لذا يجب إعادة كتابة الأصل إلى `https://moe.gov.sa`.

## الأدلة والروابط المكتشفة
- `/ar/updates-and-media/updates` أعاد HTTP 200 بحجم ~276KB وفيه 24 رابط خبر/إعلان وعدّاد «5٬390 نتيجة» وروابط ترقيم حتى `?page=225`.
- البحث `?q=تعميم` أعاد 6 نتائج تعاميم قديمة (النتائج الحالية):
  - <https://moe.gov.sa/ar/updates-and-media/updates/m-g-u> — «في تعميم عاجل للجامعات ..وزير التعليم يوجه بعدم منع الطالبات من استخدام الهواتف الذكية داخل الحرم الجامعي» (2017)
  - <https://moe.gov.sa/ar/updates-and-media/updates/w-p-1443-1> — وزير التعليم يصدر تعميم «البروتوكولات الوقائية» لعودة التعليم حضورياً (2021)
  - <https://moe.gov.sa/ar/updates-and-media/updates/s-a-1440-3> — إيقاف العمل بتعميم السلامة المرورية ومراجعته (2019)
  - <https://moe.gov.sa/ar/updates-and-media/updates/d1-sh> — اعتماد العمل بالدليل الإشرافي والاشتراطات الصحية (2017)
  - <https://moe.gov.sa/ar/updates-and-media/updates/moe-books> — تعميم الحفاظ على الكتاب المدرسي (2017)
  - <https://moe.gov.sa/ar/updates-and-media/updates/medical-ansurance-> — تعميم التأمين الصحي الاختياري (2017)
- أحدث العناصر في القائمة (ديسمبر 2026): «مجلس شؤون التعليم العام يعقد اجتماعه الثاني» (22 ديسمبر 2026م)، «مجلس شؤون التعليم العام يقرّ اللائحة المنظمة للمؤسسات التعليمية الخاصة» (30 أكتوبر 2026م).
- صفحة المركز الإعلامي `/ar/updates-and-media` تعرض بطاقتي «الأخبار» و«إعلانات الوزارة» وكلتاهما تشير إلى `/ar/updates-and-media/updates`.
- لا يوجد قسم تعاميم/لوائح مستقل: `/ar/circulars` و`/ar/announcements` و`/ar/ministry/circulars` و`/ar/updates-and-media/announcements` كلها 404؛ وصفحات `lawhat` و`rules-list` و`decisionwork` مقالات/محتوى ثابت وليست قوائم.
- مكتبة الوثائق الموحدة (`/ar/reference-and-support/unified-document-library/documentcenter`) تصف نظام «عين الوثائق» الذي يبحث في أنواع (نظام – لائحة – تعميم – قرار – تعليمات)، لكن رابطها الخارجي `https://ienarch.t4edu.com/` لا يُحل عبر DNS حاليًا (غير متاح).
- لا توجد خلاصات أو API: `/rss.xml` و`/feed` و`/atom.xml` و`/ar/rss` و`/ar/updates-and-media/updates/rss` و`/ar/updates-and-media/updates/feed` و`/ar/updates-and-media/rss` و`/sitemap_index.xml` و`/api` و`/api/news` و`/api/updates` كلها 404، و`?format=rss` يعيد HTML نفسه.
- TLS عادي يعمل دون `-k`، ولا توجد ترويسات إلزامية؛ نستخدم `User-Agent: Mozilla/5.0` فقط.

## القيود
- لا يوجد في `moe.gov.sa` قسم مهيكل للتعاميم بأرقامها ونطاقها (جامعات/تعليم عام)؛ القائمة الرسمية أخبار وإعلانات مختلطة بأخبار الصحافة، والتعاميم القديمة قليلة ومتناثرة وظهورها في البحث مرتبط بوجود كلمة «تعميم» في العنوان (قد يفوت البحث تعاميم بلا هذه الكلمة).
- القائمة 225 صفحة (24/صفحة) و5,390 نتيجة؛ للاكتشاف الكامل استخدم `sitemap.xml` أو اجتياز `?page=`.
- روابط `sitemap.xml` تستخدم `http://portal-new.moe.gov.sa` (غير قابل للحل) فيجب استبدال الأصل بـ `https://moe.gov.sa`، وروابط الأخبار تحتوي عربية غير مُرمَّزة ومسافات فيلزم ترميز URL.
- نظام «عين الوثائق» الرسمي (`ienarch.t4edu.com`) غير متاح خارجيًا (فشل DNS) ولا يمكن الاعتماد عليه للحصد الآلي.
- صفحات المقالات قد تحمل ملفات PDF أو وسائط مرفقة تحتاج طلبًا إضافيًا.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id moe --live
```
