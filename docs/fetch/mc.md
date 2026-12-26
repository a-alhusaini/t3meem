# وزارة التجارة (mc) — جلب التعاميم والإعلانات والأنظمة عبر RSS الرسمي وواجهة البحث

## الطريقة الأفضل
موقع وزارة التجارة (<https://mc.gov.sa/>) مبني على SharePoint ولا يوجد فيه قسم منفصل مخصص للتعاميم/البرقيات؛ التعاميم والإعلانات واللوائح تُنشر ضمن الأخبار وصفحة الإعلانات وصفحة الأنظمة واللوائح. لذلك أفضل طريقة رسمية مباشرة هي:

1. **خلاصة RSS الرسمية لأخبار الوزارة** (المصدر الأساسي للاكتشاف الدوري):
   <https://mc.gov.sa/ar/Pages/RSSFeed.aspx>
   تعيد XML بصيغة RSS 2.0 يتضمن لكل عنصر `title` و`link` و`pubDate`، وتظهر فيه الإعلانات والتعاميم المنشورة كأخبار.
2. **صفحة الإعلانات الرسمية**:
   <https://mc.gov.sa/ar/mediacenter/Ads/pages/default.aspx>
   تربط الإعلانات الحالية مثل `Elan7.aspx` و`Elan5.aspx` و`mci34.aspx`.
3. **صفحة الأنظمة واللوائح الرسمية**:
   <https://mc.gov.sa/ar/Regulations/pages/default.aspx>
   تعرض الأنظمة مع روابط التفاصيل `details.aspx?lawId=...`.
4. **واجهة بحث SharePoint الرسمية (JSON)** للاستعلام بالكلمات المفتاحية:
   `https://mc.gov.sa/_layouts/15/MCSearch/mc-search-proxy.ashx?b64=1&lang=ar&start=0&rows=20&q=<base64url>`
   حيث `q` هو base64url للعبارة (مثال `تعميم` = `2KrYudmF2YrZhQ`، و`برقية` = `2KjYsdmC2YrYp9iq`). ترويسة `Accept: application/json` كافية. الاستجابة JSON بحقول `ok` و`total` و`rows[]`، وكل صف يحتوي `Title` و`Path` و`FileType` و`Write` و`HitHighlightedSummary`.

الخلاصة الرسمية مسجلة في خريطة الموقع وفي `robots.txt`، ويوجد أيضًا sitemap رسمي على <https://mc.gov.sa/sitemap.xml> يضم صفحات الأخبار والأنظمة.

## الأدلة والروابط المكتشفة
- خلاصة RSS أعادت **8 عناصر** أخبار حديثة، منها:
  - <https://mc.gov.sa/ar/mediacenter/News/Pages/22-12-26-02.aspx> — نشر مشروع تعديل المادة الخامسة والخمسين من اللائحة التنفيذية لنظام الغرف التجارية.
  - <https://mc.gov.sa/ar/mediacenter/News/Pages/22-12-26-05.aspx> — نموذج موحد لعقود الشركات.
- صفحة الإعلانات أعادت إعلانات رسمية:
  - <https://mc.gov.sa/ar/mediacenter/Ads/Pages/Elan7.aspx> — الدليل الاسترشادي للمتاجر الإلكترونية.
  - <https://mc.gov.sa/ar/mediacenter/Ads/Pages/Elan5.aspx> — إطلاق خدمة البحث الاسترشادي للدليل الوطني للأنشطة الاقتصادية ISIC4.
  - <https://mc.gov.sa/ar/mediacenter/Ads/Pages/mci34.aspx> — التستر التجاري.
- صفحة الأنظمة واللوائح أعادت **20 نظامًا** مع روابط مثل:
  - <https://mc.gov.sa/ar/Regulations/pages/details.aspx?lawId=25c56591-cbe9-4edd-9f55-b50d00fe26e7> (نظام حماية المستهلك ضمن القائمة).
- واجهة البحث الرسمية أعادت `ok=true` و`total=11` للاستعلام عن `تعميم` و`total=6` عن `برقية`، مع حقول `Title` و`Path` و`FileType` و`Write` و`HitHighlightedSummary` (مثال نتيجة: `https://mc.gov.sa/ar/mediacenter/News/Pages/17-04-26-01.aspx`).
- لا توجد خلاصة RSS/Atom أو API مخصص للتعاميم وحدها؛ الواجهة البحثية الرسمية هي أقرب واجهة JSON للاستعلام بالكلمات المفتاحية.

## القيود
- شهادة TLS للموقع لا تُتحقق عبر حزمة CA المحلية (`curl` يعيد exit 60)، والقراءة العامة تعمل عبر اتصال غير متحقق منه (`curl -k`)؛ أداة `common.fetch_page` تطبق `insecure_fallback` تلقائيًا.
- الموقع SharePoint، وصفحة الأخبار كبيرة (أكثر من 2MB)، لذا فإن RSS أخف وأفضل للاكتشاف الدوري.
- لا يوجد قسم منفصل للتعاميم/البرقيات؛ التعاميم تظهر ضمن الأخبار والإعلانات والأنظمة وغرف التجارة.
- واجهة `mc-search-proxy.ashx` تتطلب `q` مشفرًا بـ base64url، وتُرجع فقط عدد الصفوف المطلوب عبر `rows`، وبعض النتائج قد تكون تقارير PDF أو صفحات عامة وليست تعاميم.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id mc --live
```
