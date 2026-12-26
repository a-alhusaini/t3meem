# الهيئة السعودية للفضاء (ssa) — محظور آليًا: رابط فقط بانتظار إذن خطي

## الحالة (2026-12-26)
**الجلب الآلي معطّل تمامًا** لهذه الجهة: `strategy="blocked"`، `fetch_urls=[]`،
`automated_disabled=true`، `compliance_blocked=true` في `_data/fetch_profiles/ssa.json`،
والمضيف `ssa.gov.sa` مدرج في `_data/compliance_blocklist.json`، والمدخل في
`_data/authorities.json` مضبوط على `"automated": false`، فلا تجلبه أي من أدوات
`inspect_websites.py` / `verify_site_profile.py --live` / `probe_authorities.py` /
`monitor.py`، و`common.fetch_page` يرفض أي طلب إليه (حظر صارم على مستوى الطبقة المشتركة).

## السبب (شروط الاستخدام، HTTP 200)
شروط الاستخدام الرسمية (العربية والإنجليزية على
<https://ssa.gov.sa/ar/contentTemplate/?path=/terms-of-use/> و
<https://ssa.gov.sa/en/contentTemplate/?path=/terms-of-use/>) تنص صراحةً على حظر:

> «يحظر على مستخدم الموقع نسخ أو حفظ أو إعادة استخدام أي جزء من هذا الموقع أو
> محتوياته أو خدماته أو مواده في أي موقع آخر أو في أي نظام إلكتروني عام أو خاص
> لاستخلاص البيانات أو إعادة نشرها، دون موافقة خطية مسبقة من الوكالة»

> «The user is prohibited from copying, storing, or reusing any part of this website,
> its content, services, or materials on any other website or within any public or
> private electronic system for data extraction or republication purposes without
> prior written consent from the Agency»

robots.txt للموقع يسمح فنيًا بمسارات `/APIGW/` وغيرها (لا Disallow applies)،
لكن الحظر التعاقدي في الشروط هو الأساس: لا يجوز استخلاص أو حفظ أي محتوى آليًا
دون موافقة خطية مسبقة. الأدلة الكاملة في `_data/tos_profiles/ssa.json`
(ملف تدقيق للقراءة فقط).

## الطريقة الممتثلة الوحيدة
- **رابط فقط**: كل إحالة إلى الجهة تكون رابطًا للمصدر الرسمي
  <https://ssa.gov.sa/> مع الإسناد «الهيئة السعودية للفضاء/وكالة الفضاء السعودية»،
  ودون تنزيل أو إعادة نشر PDF كامل (مثل
  `ssa-training-programs-guide-ar.pdf`) أو لقطات HTML أو نصوص أخبار كاملة، ودون
  إيحاء برعاية أو استخدام تجاري.
- **لا عناصر أرشيف**: لا يُضاف أي عنصر ssa إلى `_data/circulars.json` أو
  `assets/` أو `manual_items.json` ما لم توجد موافقة كتابية؛ التغطية تُراجع يدويًا
  فقط (سجل `_data/sweep_log.json`).
- **لا الاعتماد على سياسة البيانات المفتوحة**: صفحة «سياسة البيانات المفتوحة» لا
  تُعد ترخيصًا لأخبار/إعلانات/تعاميم/PDF الموقع؛ إن استُخدمت مجموعات بيانات مفتوحة
  مستقبلًا (CSV/XLS/JSON/XML) فيلزم فحص شروطها المنشورة أولًا.
- **ملاحظة TLS التاريخية**: سلسلة شهادة الموقع (DigiCert G5) كانت تظهر ناقصة في بيئة
  الفحص؛ هذا لم يعد مبررًا لأي جلب — القرار الآن حظر كامل، وأي جلب مستقبلي بعد إذن
  يلتزم بـ TLS صارم (أو استثناء موثق صريح)، ووكيل وصفي `t3meem-archive/1.0`
  (مقبول حيًا بـ 200) بدل انتحال متصفح.

## قبل أي إعادة تفعيل
1. الحصول على موافقة خطية مسبقة من الهيئة السعودية للفضاء (أو رأي قانوني معتمد
   يسمح بالاستخلاص/الأرشفة).
2. إعادة فحص robots.txt والشروط وسياسة البيانات المفتوحة (الشروط قابلة للتعديل
   دون إشعار حسب نصها) وتسجيل النتيجة في `sweep_log`.
3. عندها فقط يُعاد ضبط البروفايل إلى link-only/بيانات وصفية منخفضة الوتيرة
   (بلا POST بلا إذن، وبلا تنزيل ملفات)، مع بقاء الأرشيف رابطًا فقط ما لم يُسمح
   بالعكس كتابيًا.

## لا توجد أمر إثبات حية
`verify_site_profile.py --id ssa --live` **لا يُنفذ** ( البروفايل محظور؛ الأداة
تتجاوزه). المراجعة يدوية عبر الرابط الرسمي فقط.
