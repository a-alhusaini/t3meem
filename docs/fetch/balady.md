# منصة بلدي (balady) — جلب الأنظمة واللوائح والإعلانات من صفحات HTML الرسمية

## الطريقة الأفضل
الموقع مبني على Drupal ويعيد HTML ثابتًا (HTTP 200) بسرعة (~3 ثوانٍ) دون JavaScript أو WAF. أفضل طريقة هي حصد قسمين رسميين:

1. **الأنظمة واللوائح**: <https://balady.gov.sa/ar/about-balady/rules>
   - جدول HTML من **10 مستندات لكل صفحة**؛ الأعمدة: الرقم، العنوان العربي، النوع (الأدلة / الاشتراطات / القواعد / اللوائح / الأنظمة / أخرى)، ورابط «عرض» لملف PDF مباشر تحت `/sites/default/files/YYYY-MM/`.
   - الترقيم عبر `?page=0` … `?page=17` (**18 صفحة**، نحو 176 مستندًا)، والترتيب الافتراضي بالأحدث تاريخ نشر.
   - أمثلة روابط PDF مكتشفة:
     - <https://balady.gov.sa/sites/default/files/2026-10/__dlyl%20lwhat%20amant%20tbwk_.pdf> — دليل اللوحات التجارية لأمانة منطقة تبوك
     - <https://balady.gov.sa/sites/default/files/2026-10/aldlyl%20altnzymy%20llwhat%20altjaryt%20lmdynt%20alryad_0.pdf> — الدليل التنظيمي للوحات التجارية لمدينة الرياض
     - <https://balady.gov.sa/sites/default/files/2026-07/alqrar%20alwzary%20ldlyl%20alrqabt%20%60ly%20altqsym%20almkhalf%20llwhdat%20alsknyt.pdf> — دليل الرقابة على التقسيم المخالف للوحدات السكنية
     - <https://balady.gov.sa/sites/default/files/2026-05/qrar%20a%60tmad%20mwaq%60%20alba%60t%20aljaylyn%20%28altajr%20almtnql%29%20%28002%29_0.pdf> — اشتراطات مواقع الباعة الجائلين
     - <https://balady.gov.sa/sites/default/files/2025-11/alashtratat%20albldyt%20ll%60rbat%20almtnqlt%20%283%29.pdf> — الاشتراطات البلدية للعربات المتنقلة

2. **الأخبار والإعلانات**: <https://balady.gov.sa/ar/about-balady/news>
   - **12 بطاقة لكل صفحة** مع تاريخ عربي نصي (مثل «الثلاثاء 22 ديسمبر 2026») وملخص ورابط تفصيلي `/ar/about-balady/news/<slug>`.
   - الترقيم عبر `?page=0` … `?page=11` (**12 صفحة**).
   - أحدث الروابط المكتشفة:
     - <https://balady.gov.sa/ar/about-balady/news/%D8%A7%D9%84%D8%AD%D9%82%D9%8A%D9%84-%D9%8A%D8%B1%D9%81%D8%B9-%D8%A7%D9%84%D8%B4%D9%83%D8%B1-%D9%84%D9%84%D9%82%D9%8A%D8%A7%D8%AF%D8%A9-%D8%A8%D9%85%D9%86%D8%A7%D8%B3%D8%A8%D8%A9-%D8%AA%D9%85%D8%AF%D9%8A%D8%AF-%D9%85%D9%83%D8%A7%D9%81%D8%A2%D8%AA-%C2%AB%D8%A7%D9%84%D8%B1%D8%A7%D8%B5%D8%AF-%D8%A7%D9%84%D9%85%D8%B9%D8%AA%D9%85%D8%AF%C2%BB-%D9%84%D9%85%D8%AF%D8%A9-12-%D8%B4%D9%87%D8%B1%D9%8B%D8%A7> — تمديد مكافآت «الراصد المعتمد» 12 شهرًا
     - <https://balady.gov.sa/ar/about-balady/news/%D8%A7%D9%84%D8%A8%D9%84%D8%AF%D9%8A%D8%A7%D8%AA-%D9%88%D8%A7%D9%84%D8%A5%D8%B3%D9%83%D8%A7%D9%86-%D8%AA%D8%AF%D8%B9%D9%88-%D8%A7%D9%84%D9%85%D8%B3%D8%AA%D9%81%D9%8A%D8%AF%D9%8A%D9%86-%D8%A5%D9%84%D9%89-%D8%AA%D9%82%D8%AF%D9%8A%D9%85-%D8%A7%D8%B9%D8%AA%D8%B1%D8%A7%D8%B6%D8%A7%D8%AA%D9%87%D9%85-%D8%B9%D9%84%D9%89-%D8%A7%D9%84%D9%85%D8%AE%D8%A7%D9%84%D9%81%D8%A7%D8%AA-%D8%A7%D9%84%D8%A8%D9%84%D8%AF%D9%8A%D8%A9-%D9%82%D8%A8%D9%84> — اعتراضات المخالفات البلدية قبل 18 يناير 2027

## المصادر البديلة التي فُحصت
- **RSS**: توجد خلاصة رسمية على <https://balady.gov.sa/en/rss.xml> (HTTP 200، `application/rss+xml`، عنوان «Balady Platform»، نحو 670KB) لكنها إنجليزية، ثقيلة وبطيعة (>90 ثانية للتنزيل الكامل ضمن مهلة 25 ثانية للتحقق)، ولا تغطي مستندات الأنظمة واللوائح. `/ar/rss.xml` انتهت مهلته، و`/ar/about-balady/rules/rss.xml` يعيد 404، و`/ar/about-balady/news/rss.xml` يعيد صفحة HTML وليس خلاصة.
- **JSON API**: `/ar/jsonapi` و`/jsonapi` يعيدان 404 (صفحة HTML).
- **sitemap**: <https://balady.gov.sa/sitemap.xml> (HTTP 200، نحو 888KB، 2393 عنوانًا) يسرد صفحات الأخبار فقط ولا يسرد ملفات PDF أو مستندات اللوائح. `/ar/sitemap` صفحة HTML بديلة.
- **robots.txt**: متاح (HTTP 200) ولا يمنع `/ar/about-balady/` أو `/sites/default/files/`.

## القيود
- اللوائح موزعة على 18 صفحة والأخبار على 12 صفحة؛ كرر الطلب على `?page=N` أو اقرأ من الأحدث حتى تاريخ التوقف.
- صفوف جدول اللوائح لا تحمل تاريخ نشر ظاهرًا (يُستفاد ضمنيًا من مجلد `/sites/default/files/YYYY-MM/` ومن الترتيب)، بينما بطاقات الأخبار تحمل تاريخًا عربيًا نصيًا.
- روابط PDF مشفرة بـ URL encoding وقد تحتوي مسافات وأقواس؛ افك الترميز للمقارنة واحتفظ بالنسبة المئوية عند الطلب.
- TLS يعمل دون `-k` (التحقق مفعّل دائمًا، ولا استخدام لـ insecure_fallback مع balady.gov.sa)، ولا حاجة لملفات تعريف الارتباط أو JavaScript. يجب استخدام المعرّف الوصفي الأمِين `User-Agent: t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)` — ممنوع انتحال متصفح (لا `Mozilla/5.0`).
- الامتثال: الجلب عبر fetch_page فقط (يطبّق robots.txt وفق RFC 9309 مع Crawl-delay)، والكاش 900 ثانية وretries=1. لا تنزيل آلي لملفات PDF أثناء الفحص. عند إضافة أي سند balady مستقبلاً: سجل link-only فقط (`pdf/html/img = null`, `link_only=true`) مع حقل source الرسمي ورابط المصدر الأصلي وإسناد «منصة بلدي (BALADY)/وزارة البلديات والإسكان»، دون إعادة استضافة كاملة (الشروط تذكر «الاستخدام الشخصي» و«جميع الحقوق محفوظة» وهي غامضة بشأن إعادة النشر)، ودون الإيحاء بأن t3meem جهة رسمية. لا توسيع الفهرسة إلى زحف شامل لـ rules (18 صفحة) أو news (12 صفحة) أو كل PDFs دون حاجة.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id balady --live
```
