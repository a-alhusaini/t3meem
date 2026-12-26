# هيئة المحتوى المحلي والمشتريات الحكومية (lcgpa) — منهج متوافق: sitemap.xml المسموح فقط + سجلات link-only

## الحالة القانونية والسياسة
الحكم التدقيقي: **conditional** (انظر `docs/tos/lcgpa.md` — ملف تدقيق للقراءة فقط). الموقع خلف F5 WAF وتطبيق Mendix SPA مع تحدي TSPD، ونصوص الشروط الحالية (Terms_of_Use/Usage_Policy/Privacy_Policy/Open_Data) غير قابلة للقراءة آليًا، بينما النسخة المؤرشفة من سياسة الاستخدام القديمة تحظر «Reproduction of this material» وتشتراط موافقة كتابية للربط المباشر. لذلك:

- **مسموح:** طلب GET واحد لكل دورة لـ`https://lcgpa.gov.sa/sitemap.xml` (~10.9KB) — معلن في robots.txt ومسموح وفق RFC 9309 longest-match، ولا يوجد Crawl-delay.
- **ممنوع:** استخدام `/xas/` الداخلي أو `/api/` أو `/mxapi/` أو `/filetransfer/` أو `/mxclientsystem/`؛ جلسات/تحديات TSPD أو متصفح آلي لحصد المحتوى؛ تنزيل أو إعادة استضافة أي PDF أو لقطة HTML كاملة من lcgpa.gov.sa دون إذن كتابي؛ انتحال متصفح أو ترويسات محاكاة؛ `curl -k`/insecure fallback.
- **سجلات الأرشيف:** link-only metadata (`pdf/html/img = null`, `link_only=true`) مع رابط المصدر الرسمي وإسناد واضح «هيئة المحتوى المحلي والمشتريات الحكومية — lcgpa.gov.sa»، دون إيحاء برعاية أو استخدام تجاري، مع مراعاة قيود الربط المباشر في سياسة الاستخدام المؤرشفة.

## الطريقة الجالبة المتوافقة
يُجلب `sitemap.xml` عبر `common.fetch_page` الذي:
1. يفحص `robots.txt` برمجيًا وفق RFC 9309 (مطابقة User-agent + longest-match) ويحجب أي مسار محظور قبل الطلب.
2. يحترم Crawl-delay والوتيرة المهذبة لكل مضيف (لا يوجد Crawl-delay معلن لـlcgpa؛ تُطبق أدنى مهلة عامة).
3. يستخدم وكيلًا وصفيًا `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)` — أثبت حيًا أنه يعيد HTTP 200 `application/xml` بينما يرفض WAF-agent الذي يحوي `curl/` فقط (صفحة Request Rejected بحجم 244 بايت). لا حاجة ولا يجوز انتحال Chrome/122.
4. يتحقق من TLS تحققًا صارمًا (`ssl_verify_result=0`) — لا `curl -k` ولا سقوط صامت إلى اتصال غير متحقق.
5. كاش 900 ثانية، `retries=1`، `timeout=20s`.

## ما يجلب فعليًا وما لا يُجلب
- **يُجلب:** `https://lcgpa.gov.sa/sitemap.xml` فقط (طلب واحد لكل دورة عبر `inspect_websites.py`/`verify_site_profile.py`).
- **لا يُجلب ولا يُتبع:** مسارات sitemap الـ114، ولا صفحات `/Link/...` أو `/p/...` (SPA/TSPD بلا محتوى ثابت)، ولا أي PDF.
- **روابط رسمية للتوثيق فقط (لا تجلب):** أقسام الأنظمة والتعليمات والتشريعات والسياسات والوثائق والنماذج والدليل الإرشادي والقائمة الإلزامية تحت `https://lcgpa.gov.sa/Link/ar_SA/...` ونسخها الإنجليزية.

## قيود تقنية موثقة (لا تبرر تجاوزًا)
1. صفحات الشروط الحية تعيد 301→301 إلى SPA/TSPD بلا نص، و`POST /xas/` يرد Request Rejected؛ لذلك مطلوب **متابعة يدوية** للحصول على نسخة شروط حالية موثقة قبل أي توسع.
2. مستخرج sitemap الحالي لا يعالج العناصر namespaced (`<ns1:url><ns1:loc>`) فيعيد 0 روابط؛ إن أراد التشغيل مستقبلًا حصدًا فعليًا يجب إصلاح الاستخراج مع بقاء الطلب الواحد لكل دورة والالتزام بالوتيرة.
3. المنصة `https://lcgpa.futurex.sa/...` (Moodle) غير مستخدمة ولا تُجلب ولا تُحمَّل منها ملفات.
4. `robots.txt` يمنع `/api/` و`/mxapi/` و`/login` و`/admin` و`/private` و`/*?session=` و`/*?token=` — كلها غير مستخدمة وسيبقى أي طلب لها محجوبًا برمجيًا.

## المراجعة الدورية
مراجعة `robots.txt` وصفحات الشروط الحالية (Terms_of_Use/Usage_Policy/Privacy_Policy/Open_Data) دوريًا وتحديث البروفايل عند توفر نصها أو صدور سياسة وصول آلي/API رسمية.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id lcgpa --live
```