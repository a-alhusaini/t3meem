# وزارة الموارد البشرية والتنمية الاجتماعية (hrsd) — حصد الامتثال: روابط رسمية فقط (link-only) عبر HTML/RSS

## سياسة الامتثال (أولًا وأهم من التقنية)
وفق تدقيق ToS/robots (انظر `docs/tos/hrsd.md` و`_data/tos_profiles/hrsd.json` — للقراءة فقط):

- **لا إعادة نشر علنية**: ممنوع تنزيل أو إعادة استضافة ملفات PDF أو لقطات HTML كاملة لأي محتوى hrsd دون موافقة خطية مسبقة من الوزارة. كل عنصر في الأرشيف **link-only** (pdf/html/img=null) مع رابط المصدر الرسمي.
- **الإسناد الصريح**: كل عنصر يجب أن يحمل حقل source الرسمي (وزارة الموارد البشرية والتنمية الاجتماعية) ورابط البوابة/الوثيقة، مع إشعار إسناد واضح.
- **الأسلوب الأساسي**: الصفحات HTML الرسمية + خلاصة RSS العامة `/rss.xml`؛ واجهة `/api/proxy` الداخلية غير الموثقة تُستخدم **ثانوية ومقيدة** (page=0..6 كحد أقصى، طلبات متسلسلة بتأخير مهذب ≥5 ثوانٍ، سقف صفحات ثابت لا يُزوَّد).
- **وتيرة مهذبة**: كاش 900 ثانية، retries=1، طلبات متسلسلة للجهة، User-Agent وصفي `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)`، احترام robots.txt (RFC 9309) مع Crawl-delay إن وُجد، TLS صارم (لا `curl -k`/insecure fallback إلا باستثناء موثق؛ TLS الحالي لـ hrsd يتحقق دون -k).
- **المجمّعات**: bawadir.io وrufof.com محجوبان عالميًا (`_data/compliance_blocklist.json`) — لا سحب آلي لعناصر mhrsd عبر bawadir_probe/watch_indexes.
- **مراجعة دورية**: /how-use وrobots.txt وأي تحديث للشروط يُسجَّل في `_data/sweep_log.json`.
- سياسة البيانات المفتوحة للوزارة تخص البيانات الإحصائية فقط ضمن حدودها (عدم التحريف، الإشارة لرابط البوابة، عدم الإيحاء بالصفة الرسمية) وليست ترخيصًا لإعادة نشر قرارات/تعاميم PDF.

## الطريقة التقنية (بعد الالتزام بالسياسة أعلاه)

## الطريقة الأفضل
الموقع الرسمي <https://www.hrsd.gov.sa> مبني على Next.js/Drupal، وقسم **القرارات العامة / قرارات الوزير** هو المصدر الرسمي للتعاميم والقرارات:

- صفحة HTML: <https://www.hrsd.gov.sa/knowledge-centre/decisions-and-regulations/ministerial-decisions>
- واجهة JSON التي يستدعيها زر الترقيم في الصفحة:
  `https://www.hrsd.gov.sa/api/proxy?path=/api/v1/stelios/view/decision/compiled&page=0&langcode=ar`

الصفحة HTML تعرض أول **12 قرارًا فقط**، بينما الترقيم يتم عبر JavaScript باستدعاء واجهة `/api/proxy`. لذلك الطريقة الأفضل هي جلب ثلاث صفحات JSON:

- `page=0` → 12 قرارًا
- `page=1` → 12 قرارًا
- `page=2` → 9 قرارات (المجموع **33 قرارًا**؛ `page=3` يعيد قائمة فارغة)

بنية الاستجابة JSON:
- `commands[0].data.rows[0].rows[]` قائمة البطاقات.
- `content.content.slots.title` و`link`: يحتويان `#markup` HTML مُهرَّبًا بداخله `<a href="/knowledge-centre/decisions-and-regulations/ministerial-decisions/...">العنوان</a>`.
- `date`: يحمل `start_hijri` و`start_gregorian` (مثل `02-ديسمبر-2026`).
- `body` و`tags`: ملخص المحتوى والقطاعات/الفئة المستهدفة.
- صفحة تفاصيل القرار تحتوي غالبًا رابط PDF مباشرًا تحت `/sites/default/files/YYYY-MM/<id>.pdf` (مثال: `/sites/default/files/2026-12/110550.pdf`).

كما يمكن حصد قسم الإعلانات بنفس الطريقة:
`https://www.hrsd.gov.sa/api/proxy?path=/api/v1/stelios/view/announcement/compiled&page=0&langcode=ar&view_args=all`
مع تكرار `page=0..6` (83 إعلانًا).

يُستخدم وكيل وصفي أميني `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)` بدل أي ترويسة تصنّع متصفح (ممنوع impersonation)؛ يكفي `Accept: application/json`، وTLS يعمل مباشرة دون fallback (لا `curl -k`). لا يوجد حجب WAF في الفحص الحي. الواجهة `/api/proxy` SECONDARY: حد page=0..6، طلبات متسلسلة بتأخير مهذب، والنتائج تُخزن كروابط/بيانات وصفية فقط.

## الأدلة والروابط المكتشفة
- الواجهة الحية تعيد HTTP 200 و`application/json` بحجم ~130–155KB لكل صفحة قرارات.
- أمثلة قرارات/تعاميم حقيقية:
  - `https://www.hrsd.gov.sa/knowledge-centre/decisions-and-regulations/ministerial-decisions/%D8%A5%D9%84%D8%BA%D8%A7%D8%A1-%D8%A7%D9%84%D9%82%D8%B1%D8%A7%D8%B1-%D8%A7%D9%84%D9%88%D8%B2%D8%A7%D8%B1%D9%8A-%D8%B1%D9%82%D9%85-134309` — «إلغاء القرار الوزاري رقم (134309)...» (2026-12-02) مع PDF `/sites/default/files/2026-12/110550.pdf`.
  - `/knowledge-centre/decisions-and-regulations/ministerial-decisions/405649` — «خطاب تعميم على الجهات الحكومية نسب التوطين في عقود التشغيل والصيانة 94175».
  - `/knowledge-centre/decisions-and-regulations/ministerial-decisions/355624` — «قرار وزاري توطين عقود التشغيل والصيانة 35490».
  - `/knowledge-centre/decisions-and-regulations/ministerial-decisions/145268` — «قرار تحديث بيانات ومواقع المنشآت 145268» مع PDF `/sites/default/files/2024-05/145268.pdf`.
  - `/knowledge-centre/decisions-and-regulations/ministerial-decisions/05012024` — «قرار اعتماد القواعد والإجراءات المنظمة للتسوية الودية في الخلافات العمالية».
- أقسام رسمية ذات صلة: `knowledge-centre/decisions-and-regulations/regulation-and-procedures` (الأنظمة/اللوائح/الأدلة/الإجراءات/المخالفات)، و`media-center/announcements` (83 إعلانًا عبر 7 صفحات؛ صفحة HTML الرسمية `https://www.hrsd.gov.sa/media-center/announcements` تعرض أول 12 إعلانًا وتصلح كبديل مباشر).
- خلاصة RSS: `https://www.hrsd.gov.sa/rss.xml` تعمل (RSS 2.0، 50 عنصرًا) لكن روابط العناصر تشير إلى `http://backend-prod.backend.svc.cluster.local` (رابط داخلي غير قابل للوصول) والعنوان يحمل رابط الموقع داخل HTML؛ وهي أخبار عامة وليست خلاصة تعاميم.
- خرائط الموقع: `https://www.hrsd.gov.sa/sitemap.xml` فهرس من صفحتين `urlset` عامتين (~915KB و873KB) ولا تتفوق على الواجهة المباشرة.
- المسارات المباشرة `/api/v2/mobile/decisions` و`/api/v1/stelios/view/decision/compiled` تعيد صفحة 404 HTML؛ الصحيح هو `/api/proxy?path=...`.

## القيود
- الواجهة `/api/proxy` غير موثقة رسميًا وقد تتغير بنية Stelios AJAX؛ يجب استخراج الروابط من `#markup` المُهرَّب داخل JSON.
- HTML وحده لا يكفي (أول 12 قرارًا فقط) لأن الترقيم يتم عبر JavaScript.
- وفق ملاحظات الجهة (قرارات وتعاميم التوطين والعمل) يجب تصفية النتائج بالكلمات المفتاحية (توطين/تعميم/عمل/عمالة/ضوابط) واستبعاد الأخبار والإعلانات الخدمية غير ذات الصلة عند إدخال العناصر للأرشيف.
- خلاصة RSS عامة وروابطها الداخلية معطوبة؛ لا توجد خلاصة أو واجهة JSON موثقة مخصصة للتعاميم.
- لا حاجة لإعادة المحاولة مع TLS غير آمن؛ الاتصال الموثق يعمل.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id hrsd --live
```
