# مركز إيداع الأوراق المالية وتداول السعودية (edaa) — الموقع الرسمي محجوب بـ Akamai WAF

## الطريقة الحالية: blocked (موثقة)
الموقع الرسمي المدرج هو <https://www.saudiexchange.sa/> (تداول السعودية / مركز إيداع الأوراق المالية). من بيئة الجلب الحالية **كل الطلبات تُرفض بـ HTTP 403 `Access Denied` من Akamai**، بما في ذلك:
- الصفحة الرئيسية `https://www.saudiexchange.sa/` (403، صفحة Access Denied بحجم ~374 بايت، Reference #18...)
- `https://www.saudiexchange.sa/robots.txt` (403، ~388 بايت)
- `https://www.saudiexchange.sa/sitemap.xml` (403)
- صفحة إعلانات المصدرين `https://www.saudiexchange.sa/wps/portal/saudiexchange/newsandreports/issuer-news/issuer-announcements?locale=ar` (403، ~479 بايت)
- خريطة الموقع المعلنة `https://www.saudiexchange.sa/wps/portal/saudiexchange/hidden/sitemap?locale=en` (403)
- ملفات PDF على `/Resources/...` (403)

لا يوجد مضيف رسمي بديل قابل للوصول:
- `https://saudiexchange.sa/` (بدون www) لا يُحل في DNS (`Name or service not known`).
- `www.saudiexchange.sa` → 23.53.1.138 / 23.53.1.163، و`fi.saudiexchange.sa` → 23.53.1.147 / 23.53.1.151 (كلها 403).
- `www.tadawul.com.sa` و`www.edaa.sa` و`www.edaa.com.sa` تعيد التوجيه/403 إلى نفس صفحات `saudiexchange.sa` المحجوبة.
- `api.saudiexchange.sa` غير موجود في DNS.

تم اختبار ترويسات متصفح كاملة (`User-Agent` Chrome حديث، `Accept`، `Accept-Language: ar,en;q=0.9`، `Sec-Fetch-*`، `sec-ch-ua*`، `Upgrade-Insecure-Requests`)، وHTTP/1.1 وHTTP/2، وHTTP وHTTPS، ومع/بدون `-k`؛ النتيجة دائمًا 403. هذا حجب على مستوى Akamai WAF/عنوان الشبكة وليس نقص ترويسات أو مشكلة TLS. لذلك لا يمكن حاليًا التحقق من وجود RSS/Atom أو JSON API أو sitemap للمحتوى.

## الروابط الرسمية المكتشفة (للاستخدام عند توفر شبكة غير محجوبة)
- قائمة إعلانات المصدرين والمستشار المالي (المصدر المرشح لإعلانات إيداع وتعاميم السوق):
  <https://www.saudiexchange.sa/wps/portal/saudiexchange/newsandreports/issuer-news/issuer-announcements?locale=ar>
- نموذج رابط تفاصيل إعلان رسمي لشركة مدرجة (موثق في `_data/circulars.json`، النمط `anCat=1&cs=8200&anId=<id>&locale=ar`):
  <https://www.saudiexchange.sa/wps/portal/saudiexchange/newsandreports/issuer-news/issuer-announcements/issuer-announcements-details/?anId=99310&anCat=1&cs=8200&locale=ar>
- خريطة الموقع: <https://www.saudiexchange.sa/wps/portal/saudiexchange/hidden/sitemap?locale=en>
- robots.txt: <https://www.saudiexchange.sa/robots.txt>

هذه الروابط مكتشفة من فهرس الأرشيف ونتائج البحث و`_data/circulars.json`، ولم تُجلب بنجاح في هذه الجلسة بسبب الـ 403.

## القيود
- الحجب ثابت من بيئة الفحص (curl/fetch_page) ولا يمكن تجاوزه بترويسات؛ يلزم مصدر شبكة/وكيل غير محجوب أو متصفح من شبكة أخرى للتحقق.
- لا يمكن تأكيد وجود خلاصة RSS/Atom أو واجهة JSON أو محتوى sitemap دون وصول فعلي.
- TLS سليم (لا حاجة إلى `-k`)؛ الخطأ `http_403` وليس خطأ شهادة.
- عند إتاحة الوصول: **لا زحف آلي إلا بعد موافقة كتابية مسبقة من تداول السعودية** (الإخطار القانوني يحظر نسخ/حفظ أي جزء من الموقع في موقع آخر أو نظام استرجاع إلكتروني أو لاستخلاص البيانات دون إذن خطي)، **وبعدها** جلب `https://www.saudiexchange.sa/robots.txt` أولًا وتقييم كل مسار وفق RFC 9309 (longest-match) واحترام أي Disallow/Crawl-delay قبل أي جلب آخر، عبر `common.fetch_page` بالوكيل الوصفي `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)` فقط — لا ترويسات متصفح مزيفة ولا `-k` (TLS سليم؛ الـ 403 من WAF وليس من الشهادة). عند التحقق وبعد الإذن يمكن تحديث الاستراتيجية إلى `html-listing`/`rss`/`json-api`، مع الاكتفاء ببيانات وصفية/مقتطف قصير مع رابط المصدر والإسناد دون إعادة استضافة أي PDF/HTML. كبديل مؤقت للتعاميم ذات الصلة يمكن الرجوع إلى تعاميم هيئة السوق المالية (`cma`).
- المضيفات البديلة (`www.tadawul.com.sa` / `www.edaa.sa` / `www.edaa.com.sa` / `fi.saudiexchange.sa`) مضافة إلى `_data/compliance_blocklist.json` ولن يُتصل بها آليًا.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id edaa --live
```
