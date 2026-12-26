# وزارة الموارد البشرية والتنمية الاجتماعية (hrsd) — حصد القرارات والتعاميم عبر واجهة Stelios JSON الرسمية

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

لا يلزم User-Agent خاص ولا ترويسات إضافية؛ يكفي `Accept: application/json`، وTLS يعمل مباشرة دون fallback. لا يوجد حجب WAF في الفحص الحي.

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
