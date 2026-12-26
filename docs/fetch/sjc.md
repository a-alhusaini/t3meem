# المجلس الأعلى للقضاء (sjc) — جلب الأخبار والإعلانات من الموقع الرسمي

## الطريقة الأفضل
الموقع الرسمي <https://www.scj.gov.sa/> منصة ASP.NET (ExternalPortal) تعيد HTML ثابتًا مع HTTP 200 وTLS سليم دون `-k`، ولا تحتاج أي ترويسات خاصة (تعمل حتى بدون `User-Agent`). لا توجد فيه خلاصة RSS/Atom ولا واجهة JSON/API ولا خريطة موقع، ولا يوجد أرشيف تعاميم فعلي؛ لذلك الطريقة العملية هي **حصد HTML للأقسام الرسمية**:

1. الصفحة الرئيسية <https://www.scj.gov.sa/> (`GET`، ~107KB):
   - تبويبات الملفات: `cat-1-tab` «القواعد واللوائح»، `cat-2-tab` «التعاميم»، `cat-3-tab` «المبادئ القضائية»، `cat-4-tab` «المدونات القضائية»، `cat-5-tab` «المحاكم/تشكيل المحاكم»، وكلها عناصر تجريبية بروابط `/ArchivingFile/ViewFile/<id>` (انظر القيود).
   - تبويبات الأخبار (الأخبار، الأوامر الملكية، أخبار القضاة) التي تُملأ عبر AJAX.
2. أرشيف الأخبار/الإعلانات <https://www.scj.gov.sa/home/newsarchive> (`GET`، 200، ~50KB): بطاقات `/home/newsdetails/<guid>` مع التاريخ الهجري، وترقيم عبر
   <https://www.scj.gov.sa/Home/NewsArchiveShowMore?dateFrom=&dateTo=&currentPage=N> (`GET`، 200، HTML جزئي).
3. الأخبار الحديثة (لا تظهر في HTML الرئيسية) عبر
   `POST https://www.scj.gov.sa/Home/GetNewsList` بالحقل `categoryId=1|2|3`
   (1=أخبار المجلس، 2=الأوامر الملكية، 3=أخبار القضاة)؛ يعيد HTML فيه 6 بطاقات لكل تصنيف بروابط `/home/newsdetails/<guid>`.
   **تنبيه امتثال:** هذه واجهة AJAX داخلية غير معلنة — توثيق فقط، ولا يُنفَّذ POST آليًا دون إذن/مراجعة شروط (انظر قسم الامتثال أدناه)؛ البديل الامتثالي المتاح هو أرشيف `/home/newsarchive` العلني والروابط الوصفية إلى `/home/newsdetails/<guid>`.

## الأدلة والروابط المكتشفة
- **تبويب التعاميم (غير عامل):** العنصر الوحيد «تعميم1.1» ورابطه
  <https://www.scj.gov.sa/ArchivingFile/ViewFile/hGfow8MYEXTKqqwgvvK7Kw==> — يعيد **404** (جُرّب مع ملف كوكيز وReferer وتشفير URL وبصيغتي الحالة). بقية روابط التبويبات (`1gwfktNG00TgG54nEKvKUw==`، `6osXygHWC6kSd24WkQA2Lg==`، `yE1vV1dhOQ11crt5CVsBtQ==`، `hGfow8MYEXTKqqwgvvK7Kw==`، `trH-@-q5fM8AymUgY33jmQjQ==`، `EqaU15osw0as0Ueuw7IM3g==`، `-@-bC@@3Pi2NATwwwLth-@-sNMg==`، `wptdtXx3phjIlxX3FZFVzg==`، `qqafwlf0SFzDmc0eVuTcqA==`، `IXfbQ10e168ymWf78b0VqQ==`) كلها 404. الملف العامل الوحيد:
  <https://www.scj.gov.sa/Resources/65ce63ef-4602-4404-8de2-a6a7e55c52eb.pdf> (2.3MB، 8 صفحات، «تشكيل المحاكم»؛ يفتحه `/home/informationdesc` بتحويل 302).
- **الأخبار الحديثة (`POST /Home/GetNewsList`):** `categoryId=1` يعيد 6 عناصر منها:
  - «صدور الأمر الملكي لتشكيل المجلس الأعلى للقضاء» — 05/05/1447هـ — <https://www.scj.gov.sa/home/newsdetails/0927408b-10f8-4b62-ad25-75ddff292db1>
  - «إعلان منافسة» — 21/01/1447هـ — <https://www.scj.gov.sa/home/newsdetails/d423d3ac-87e8-4030-ad3e-f8ddddfc9cc7>
  - «المجلس الأعلى للقضاء: الموافقة على تعديل معيار الدعاوى الكبيرة في محاكم الدرجة الأولى» — 21/08/1446هـ — <https://www.scj.gov.sa/home/newsdetails/43ab355b-6142-4c18-9fb7-f670ecaccedc>
  - `categoryId=2` (6 عناصر): أوامر ملكية بترقية قضاة. `categoryId=3` (6 عناصر): تسميات رؤساء محاكم وتوجيه ملازمين واستمارات نقل وتكليف.
- **أرشيف الأخبار:** `/home/newsarchive` يعرض 20 عنصرًا (أحدثها 29/02/1444هـ)، و`/Home/NewsArchiveShowMore?dateFrom=&dateTo=&currentPage=2` و`currentPage=3` يعيدان 200 بمحتوى أقدم. المرفقات `/archivingfile/viewfile/<id>` (مثل `uZATTqURQh2PUsbhnr45Rw==` و`gWgsaTCbNi-@-hMOhP@@G4ODA==`) تعيد **404**.
- **صفحات أخرى:** `/eservices/transcripts` «قائمة المنقولات» (200، 175KB، أحدث إعلان 28/01/1448هـ)، `/home/faq` (200)، `/home/correspondance` (نموذج مراسلة مع CAPTCHA)، `/home/policypage?name=...` (200).
- **غير موجود:** `robots.txt` و`sitemap.xml` و`sitemap_index.xml` و`feed` و`rss.xml` و`ar/rss.xml` و`api` كلها 404؛ وكذلك `/home/circulars` و`/home/announcements` و`/home/regulations` و`/circulars` و`/announcements` و`/regulations` و`/rules` و`/en` كلها 404. لا توجد أي وسوم `<link rel="alternate" type="application/rss+xml">` في HTML.

## الامتثال (الإلزامي — يحكم كل جلب قادم)
- **link-only**: يُمنع حفظ/إعادة استضافة أي PDF (بما فيه «تشكيل المحاكم» تحت `/Resources/65ce63ef-...pdf`) أو HTML/صور أو نشر نص الأخبار كاملًا في `assets/` أو علنًا. الأرشيف بيانات وصفية + رابط إلى المصدر الرسمي مع إسناد صريح «المجلس الأعلى للقضاء / www.scj.gov.sa» وعدم الإيحاء بملكية المحتوى. أي استخدام تجاري أو استنساخ/عمل مشتق أو إعادة نشر واسعة يتطلب موافقة خطية مسبقة من المجلس (سياسة المحتوى).
- **الطلبات الفعلية**: 4 روابط GET علنية فقط من `fetch_urls` عبر `common.fetch_page` — بوكيل وصفي `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)` وبلا محاكاة متصفح، وTLS متحقق (بلا `-k`، و`insecure_fallback` معطّل)، وكاش 900s و`retries=1` بطلبات متسلسلة limited.
- **robots.txt**: يُقرأ ويُفرض برمجيًا وفق RFC 9309 (مطابقة UA + longest-match + احترام Crawl-delay إن ظهر). robots.txt الحالي يعيد 404 (لا قواعد) — **يُعاد فحصه دوريًا** ويُطبق أي قواعد جديدة فور ظهورها.
- **`POST /Home/GetNewsList`**: واجهة AJAX داخلية غير معلنة — موثقة هنا للمعرفة فقط، ولا يُنفَّذ أي POST آليًا دون مراجعة شروط/إذن؛ تُفضَّل الصفحات العلنية دائمًا، وأي استخدام مستقبلي محدود ومتسلسل بلا تجاوز لـ F5 أو أي WAF.
- لا اعتماد على لقطة مجمّع بوادر لمقارنة SJC؛ المصدر الرسمي المباشر (هذا البروفايل) هو الأساس. لا توجد خلاصات لـ sjc في `_data/feeds.json` ولا عناصر SJC في الأرشيف العام.

## القيود
- **لا يوجد أرشيف تعاميم عامل:** تبويب «التعاميم» في الرئيسية مجرد عنصر تجريبي واحد («تعميم1.1») ورابطه 404، ولا توجد روابط تعاميم أخرى في الموقع. المحتوى الفعلي أخبار/إعلانات/أوامر ملكية/قرارات إدارية، فالتصنيف كـ«تعميم» يحتاج مراجعة يدوية.
- **`GET /Home/GetNewsList` محجوب:** يعيد صفحة F5 بحمولة «Request Rejected» (رمز 200)؛ يجب استخدام `POST` مع `Content-Type: application/x-www-form-urlencoded` والجسم `categoryId=<1|2|3>`. صفحة الرئيسية لا تُظهر هذه الأخبار في HTML الثابت.
- أرشيف `/home/newsarchive` قديم (ينتهي 1444هـ) بينما الأخبار الحديثة (1446–1448هـ) في `GetNewsList` فقط.
- جميع مرفقات `ArchivingFile/ViewFile` المفحوصة تعيد 404، فلا يمكن تنزيل أصل PDF من الموقع حاليًا (باستثناء PDF «تشكيل المحاكم» تحت `/Resources/`).
- التواريخ هجرية بصيغة `DD/MM/YYYY` (أم القرى)؛ حقول تصفية الأرشيف `dateFrom`/`dateTo` هجرية أيضًا.
- TLS سليم ولا تحتاج ترويسات خاصة؛ HTTP يحوّل 302 إلى HTTPS.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id sjc --live
```
