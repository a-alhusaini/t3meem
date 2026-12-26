# الهيئة العامة للمعارض والمؤتمرات — `scega` (https://www.scega.gov.sa/)

## الحالة: محجوب آليًا (ToS) — link-only

**لا يُجلب هذا الموقع آليًا.** شروط الاستخدام الرسمية على
`https://www.scega.gov.sa/terms-condition` (بالإضافة إلى بند حقوق النشر 11/3
وسياسة الاستخدام الآمن 5.3.1) تحظر النسخ أو الحفظ الآلي أو استخلاص بيانات
محتويات الموقع دون **موافقة خطية مسبقة** من الهيئة العامة للمعارض والمؤتمرات
(info@scega.gov.sa). حتى الحصول على هذا الإذن يجب إيقاف أي حصد/نسخ/حفظ آلي.

- `_data/fetch_profiles/scega.json`: `strategy=blocked`، `fetch_urls=[]`،
  `automated_disabled=true`، `compliance_blocked=true`.
- المضيفان `scega.gov.sa` و`www.scega.gov.sa` مدرجان في
  `_data/compliance_blocklist.json`؛ والجهة في `_data/authorities.json` بـ
  `method=manual` و`automated=false`.
- لا خلاصات feeds لـ scega في `_data/feeds.json`؛ وأي سجلات أرشيف تبقى
  link-only (لا حقول pdf/html/img).

## ملاحظة robots.txt

فُحص حيًا بتاريخ 2026-12-26: `https://www.scega.gov.sa/robots.txt` يعيد
HTTP 200 `text/html` (~30,743 بايت، قوقعة Angular SPA) لكل الوكلاء ولا يحتوي
أي قواعد Allow/Disallow أو Crawl-delay، و`/api/robots.txt` يعيد 404. وفق
RFC 9309 لا يوجد因而 مسار محظور في robots.txt — **المنع هنا تعاقدي من شروط
الاستخدام وليس من robots**. `common.fetch_page` يقرأ robots.txt ويخزنه
مؤقتًا ويطبق longest-match (RFC 9309) وCrawl-delay والوكيل الصادق
`t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)` قبل أي طلب،
ويتخطى أي مسار Disallow مستقبلي؛ وأي تحديث لـ robots.txt يُسجل في
`_data/sweep_log.json` قبل أي توسيع.

## الطريقة المتوافقة الوحيدة (يدوية، link-only)

1. **البيانات الوصفية القصيرة فقط** (عنوان/تاريخ/ملخص قصير) مع رابط المصدر
   الرسمي (مثل `https://www.scega.gov.sa/h-news-details/{id}` أو
   `/instructions-for-services`) والإسناد الصريح
   «الهيئة العامة للمعارض والمؤتمرات».
2. **ممنوع** إعادة نشر أو استضافة ملفات PDF (بما فيها التقرير السنوي
   ~49.9MB والنماذج) أو لقطات HTML كاملة أو نصوص `/assets/i18n/ar.json` أو
   حِزم JS مستنسخة، أو أي أعمال مشتقة علنًا/تجاريًا دون إذن خطي مسبق.
3. **ممنوع** استخدام الشعارات/العلامات أو تعديل المحتوى، ولا إيحاء برعاية
   رسمية؛ سياسة البيانات المفتوحة (`/data-usage-policy`) لا تُعتبر ترخيصًا
   للأخبار/القواعد/PDF.
4. واجهات `/api/*` (News وNews/GetWithPaging وfile-configuration و
   fileupload/Download وغيرها) واجهات تطبيق Angular **داخلية غير موثقة** بلا
   شروط API عامة: لا توسيع للحمولات/الوتيرة، ولا محاولة تجاوز الحماية، ولا
   POST GetWithPaging ولا تنزيل PDF غير الضروري، ويجب طلب قناة/إذن رسمي قبل
   أي حصد موسّع (بعد الحصول على الموافقة الخطية).

## حدود تشغيلية (إن سُمح بالوصول مستقبلًا)

- وتيرة منخفضة: كاش 900 ثانية، retries=1، timeout 20–35s، معالجة متسلسلة.
- TLS صارم فقط: `www.scega.gov.sa` يتحقق دون `-k` (`tls_insecure=false`)؛
  النطاق القديم `scega.gov.sa` (بدون www) تفشل شهادته — لا يُستخدم ولا
  يُفعّل له `insecure_fallback`/`-k`.
- `eservices.scega.gov.sa` نطاق منفصل يتطلب تسجيل دخول — خارج النطاق.

## مراجعة دورية

تُراجع `/terms-condition` و`/secure-usage-policy` و`/data-usage-policy`
وجانبًا `/api/terms-and-conditions/GetActiveTermsAndCondition` دوريًا،
ويُسجل الفحص في `_data/sweep_log.json` قبل أي توسيع في الوصول.

## ملاحظة توثيقية

صفحات القواعد المرتبطة صفحة واحدة موحدة: `/instructions-for-services` تعرض
قائمة القواعد والإجراءات (معارض، مؤتمرات، محاضرات/اجتماعات، ورش عمل،
مراكز المعارض وشروط الترخيص، نماذج) عبر مسارات SPA
(`/instruction-details*`) — لا تُدرج كل واحدة كهدف حصد منفصل، والموقع محجوب
آليًا أصلًا.

## إثبات (يدوي فقط، دون جلب آلية)

لا يوجد أمر جلب آلية متوافق حاليًا. التحقق من حالة الحجب:

```sh
python3 -c "import json; d=json.load(open('_data/fetch_profiles/scega.json')); print(d['strategy'], d['fetch_urls'], d['automated_disabled'])"
```

أمر إثبات verify_site_profile.py (بنية فقط — البروفايل `automated_disabled`
فلا تُجرى أي طلبات حية، ويُتحقق من بنية البروفايل والحجب دون جلب):

```sh
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id scega
```