# وزارة الصحة (moh) — خلاصات RSS الرسمية + صفحة الإعلانات + خريطة الموقع

## الطريقة الأفضل
لا يوجد على بوابة وزارة الصحة <https://www.moh.gov.sa/> قسم مخصص للتعاميم الدورية للمنشآت الصحية (فُحصت مسارات مثل `/ministry/rules/pages/circulars.aspx` و`/Ministry/MediaCenter/Circulars/Pages/default.aspx` و`/Ministry/HealthFacilities/...` وكلها 404، ولا يوجد في `sitemap.xml` أي مسار يحتوي circular/memo/letter/directive). أفضل طريقة رسمية مباشرة متاحة هي:

1. **خلاصتا RSS الرسميتان** (RSS 2.0، 20 عنصرًا لكل خلاصة، مع `title` و`link` و`pubDate`) — للاكتشاف السريع للجديد:
   - إعلانات الوزارة: <https://www.moh.gov.sa/_layouts/15/moh/RssGenerator.aspx?WebSiteUrl=/Ministry/MediaCenter/Ads/&ListUrl=/Ministry/MediaCenter/Ads/Pages/&ViewName=RSSView&RssTitle=&RssDescription=&DescriptionField=BriefDesc>
   - أخبار الوزارة: <https://www.moh.gov.sa/_layouts/15/moh/RssGenerator.aspx?WebSiteUrl=/Ministry/MediaCenter/News/&ListUrl=/Ministry/MediaCenter/News/Pages/&ViewName=RSSView&RssTitle=&RssDescription=&DescriptionField=BriefDesc>
   - الرابطان مأخوذان من صفحة خدمة RSS الرسمية: <https://www.moh.gov.sa/ministry/mediacenter/rss/pages/default.aspx>.
2. **صفحة إعلانات الوزارة HTML** (ثابتة من الخادم، 9–10 إعلانات في الصفحة، ترقيم `?PageIndex=2..64`):
   <https://www.moh.gov.sa/ministry/mediacenter/ads/pages/default.aspx>
3. **خريطة الموقع الرسمية الشاملة** (15,428 رابطًا مع `lastmod`، ~3.57MB) — لأرشيف الأخبار/الإعلانات الكامل وتصفية مسارات `/ministry/mediacenter/(ads|news)/pages/`:
   <https://www.moh.gov.sa/SiteMap/sitemap.xml>
4. **الجانب التنظيمي للقطاع الصحي الخاص**: صفحة الأنظمة واللوائح <https://www.moh.gov.sa/ministry/rules/pages/default.aspx> وصفحة مرفقات اللائحة التنفيذية (64 ملف PDF مباشر) <https://www.moh.gov.sa/eservices/licences/pages/regulations-annexes.aspx>.

الموقع SharePoint/ASP.NET يعيد HTTP 200 بمحتوى عربي UTF-8 دون ترويسات خاصة (يعمل حتى بلا `User-Agent`، ونستخدم `User-Agent: Mozilla/5.0`). شهادة TLS سليمة (`ssl_verify_result=0`) دون حاجة إلى `-k`.

## الأدلة والروابط المكتشفة
- **الخلاصات**: كل خلاصة أعادت `text/xml; charset=utf-8` بحجم ~12KB و**20 عنصرًا**. أحدث إعلان في الخلاصة: «الصحة تعلن نتائج استشارة أولويات تحسين واجهات المنصات الرقمية» (2026-12-15) — <https://www.moh.gov.sa/Ministry/MediaCenter/Ads/Pages/Ads-2026-12-15-001.aspx>. أحدث خبر: «الصحة تحث على التطعيم ضد الإنفلونزا للوقاية من المضاعفات الخطيرة» (2026-12-22) — <https://www.moh.gov.sa/Ministry/MediaCenter/News/Pages/news-2026-12-22-001.aspx>.
- **صفحة الإعلانات**: أعادت HTTP 200 بحجم ~108KB وفيها 9 إعلانات في الصفحة الأولى وروابط ترقيم حتى `?PageIndex=64` (الصفحة 64 تعرض 6 إعلانات قديمة حتى 1428هـ). أمثلة: <https://www.moh.gov.sa/Ministry/MediaCenter/Ads/Pages/ads-2026-011-17-001.aspx>، <https://www.moh.gov.sa/Ministry/MediaCenter/Ads/Pages/Ads-2026-11-11-001.aspx>. خريطة الموقع تسرد **622** رابطًا تحت `/ministry/mediacenter/ads/`.
- **صفحة الأخبار**: أعادت HTML بحجم ~107KB لكن **بلا قائمة أخبار ثابتة** لأن JavaScript يجلبها من SharePoint REST عبر `https://www.moh.gov.sa/Ministry/MediaCenter/News/_api/web/lists/getbytitle('الصفحات')/items`. خريطة الموقع تسرد **12,328** رابط خبر؛ لذلك الأرشيف الكامل يُستخرج من `SiteMap/sitemap.xml` لا من صفحة الأخبار.
- **خريطة الموقع**: `https://www.moh.gov.sa/SiteMap/sitemap.xml` أعادت HTTP 200 (`text/xml`، 3,572,637 بايت، 15,428 رابطًا، مولّدة 2026-12-26T03:21:03). لا تحتوي أي مسار circular/memo/letter/directive.
- **الأنظمة واللوائح**: الصفحة (~118KB) تعرض «آخر التحديثات: تم نشر الدليل الإرشادي للتعامل مع الحالات المستقرة العاجلة وغير العاجلة بتاريخ 20-02-2026» ورابط بوابة هيئة الخبراء، أما مكتبة «المستندات» فتُجلب عبر `https://www.moh.gov.sa/Ministry/Rules/_api/web/lists/getbytitle('المستندات')/items` وهي محجوبة. من أمثلة ملفات PDF الرسمية: <https://www.moh.gov.sa/Ministry/Rules/Documents/Private-Health-Institutions-Law.pdf>.
- **مرفقات اللائحة التنفيذية**: صفحة `regulations-annexes.aspx` (~145KB) تسرد 64 رابط PDF مباشرًا تحت `/eServices/Licences/Documents/` (مثل <https://www.moh.gov.sa/eServices/Licences/Documents/1.pdf> للرسوم الفنية والهندسية، و<https://www.moh.gov.sa/eServices/Licences/Documents/4.pdf> لنظام التخلص الآمن من النفايات الطبية). هذه أنظمة/متطلبات وليست تعاميم دورية.
- **مسارات API/SharePoint**: `/_api/web` و`/_api/search/query` و`/Ministry/Rules/_api/...` و`/_vti_bin/lists.asmx` و`client.svc` تعيد تحويل 302 إلى الجذر؛ `/_vti_bin/owssvr.dll` يعيد HTTP 200 بصفحة WAF «Request Rejected»؛ `listfeed.aspx` يعيد 404؛ `osssearchresults.aspx` يعيد هيكلًا بلا نتائج. لا توجد واجهة JSON/API عامة.

## القيود
- لا توجد قائمة تعاميم دورية منشورة على البوابة؛ التعاميم إن نُشرت تظهر ضمن الإعلانات/الأخبار فقط، لذا يلزم تصفية المحتوى وفق ملاحظات الجهة (تعاميم الوزارة للمنشآت الصحية).
- خلاصة RSS تعيد آخر 20 عنصرًا فقط ولا تدعم الترقيم؛ صفحة الإعلانات 64 صفحة (?PageIndex=1..64) بواقع 10 عناصر/صفحة.
- صفحة الأخبار وقائمة مستندات الأنظمة تعتمدان على SharePoint REST المحجوب، لذا أرشيف الأخبار الكامل يأتي من `SiteMap/sitemap.xml` (3.57MB)، ومكتبة «المستندات» لا يمكن حصدها آليًا إلا إذا ظهرت روابط PDF مباشرة في صفحات أخرى.
- `robots.txt` يمنع صراحةً `RssGenerator.aspx` ومعامل `?PageIndex=` ويشير إلى `SiteMap/sitemap.xml`؛ يجب مراعاة ذلك عند الجدولة.
- تواريخ بطاقات HTML هجرية عادةً بينما `pubDate` في RSS ميلادي؛ الروابط تحت `/Ministry/MediaCenter/Ads|News/Pages/` بحالة أحرف مختلطة ويلزم التعامل دون حساسية لحالة الأحرف.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id moh --live
```

نتيجة الإثبات الحي: `[OK ] moh (وزارة الصحة) | http=200 bytes=12310 candidates=0 kw=0` ثم `PROFILES: total=1 passed=1 failed=0 live=True` مع خروج بالرمز 0.
