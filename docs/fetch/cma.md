# هيئة السوق المالية (cma) — جلب التعاميم من صفحات HTML الرسمية

## الطريقة الأفضل
الصفحة الرسمية للتعاميم:
<https://cma.gov.sa/RulesRegulations/circulars/Pages/default.aspx>

الموقع مبني على SharePoint، لكن صفحة التعاميم تُعيد HTML ثابتًا (HTTP 200) يحتوي جميع البطاقات الـ**128** في طلب واحد دون الحاجة إلى JavaScript أو ترويسات خاصة (يكفي الوكيل الوصفي `User-Agent: t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)` — لا يُنتحل وكيل متصفح إطلاقًا). كل بطاقة تتضمن:
- العنوان العربي في `<h3 ... title="…">`
- رابط ملف PDF مباشر تحت `/RulesRegulations/circulars/Documents/` — مثل `Circular152.pdf` (أو `circular23.pdf` للملفات القديمة)
- تصنيفات الفئات (`data-categoryName`) وترقيم الصفحات يتم تجميعها وعرضها في المتصفح عبر `circuls-grouping.js`، لذا معاملات مثل `?page=2` لا تغيّر المحتوى.

لأن بعض التعاميم تُنشر كبيانات صحفية أو أخبار، يجب أيضًا حصد الصفحتين الرسميتين المؤرختين:
- البيانات الصحفية PR: <https://cma.gov.sa/MediaCenter/PR/Pages/default.aspx> (60 بطاقة؛ استخراج `<h3 title>` + رابط `/MediaCenter/PR/Pages/*.aspx` + التاريخ الميلادي)
- الأخبار NEWS: <https://cma.gov.sa/MediaCenter/NEWS/Pages/default.aspx> (30 بطاقة؛ استخراج `<span class="date">` + `<h3>` + رابط `/MediaCenter/NEWS/Pages/*.aspx`)

## الأدلة والروابط المكتشفة
- صفحة التعاميم أعادت HTTP 200 بحجم ~681,917 بايت و**128 بطاقة/رابط PDF فريدًا**:
  - 52 ملفًا بالبادئة الكبيرة: `Circular57.pdf` … `Circular152.pdf` (الأحدث `Circular152.pdf`).
  - 76 ملفًا قديمًا بالبادئة الصغيرة: `circular01.pdf` … `circular254.pdf` و`circular5079.pdf`.
- أمثلة على أحدث الملفات المكتشفة:
  - <https://cma.gov.sa/RulesRegulations/circulars/Documents/Circular152.pdf> — تعميم استخدام وسائل مناسبة لمعالجة التعاملات المشتبه بها
  - <https://cma.gov.sa/RulesRegulations/circulars/Documents/Circular151.pdf> — تعميم إلى مؤسسات السوق المالية — الأحكام التنظيمية المرتبطة بمشروع تحسين
  - <https://cma.gov.sa/RulesRegulations/circulars/Documents/Circular150.pdf> — تعميم الهيئة رقم 2613524 بشأن ممارسة نشاط التعامل
  - <https://cma.gov.sa/RulesRegulations/circulars/Documents/Circular149.pdf> — تعميم الهيئة رقم 2613523 بشأن التداولات
  - <https://cma.gov.sa/RulesRegulations/circulars/Documents/circular254.pdf> — مثال على الملفات القديمة ذات البادئة الصغيرة
- ملفات PDF تُخدم مباشرة بصيغة `application/pdf` (`Circular152.pdf` أعاد 200 بحجم 745,028 بايت).
- صفحة PR أعادت 200 (60 بطاقة مؤرخة، أحدثها 2026-12-03)، وصفحة NEWS أعادت 200 (30 بطاقة مؤرخة، أحدثها 2026-12-23 ومنها تعميم «تعتمد الأحكام التنظيمية المرتبطة برفع مستوى الإفصاح…»).
- `robots.txt` يشير إلى `https://cma.gov.sa/sitemap.xml` (110 روابط صفحات فقط ولا يسرد ملفات التعاميم). لا توجد خلاصة RSS/Atom للمحتوى (`/RulesRegulations/circulars/Pages/rss.aspx` و`/_layouts/15/RssFeed.aspx` ترجعان صفحة خطأ وصول).
- واجهات SharePoint مثل `/_api/web` و`/RulesRegulations/circulars/_vti_bin/owssvr.dll?...XMLDATA=1...` (المذكورة داخل HTML) و`listfeed.aspx` كلها محجوبة بـ WAF وتعيد صفحة `Access Error` بحجم 1220 بايت مع حالة HTTP 200، حتى مع ملفات تعريف الارتباط وReferer.
- صفحة `/Market/Circulars/Pages/default.aspx` منفصلة (60 بطاقة) وهي لتعاميم المساهمين ومستندات العروض الخاصة بشركة معينة، ومستبعدة من نطاق التعاميم العامة.

## القيود
- الصفحة كبيرة (~682KB) وتحتوي كل التعاميم دفعة واحدة؛ استخدم طلبًا واحدًا وذاكرة تخزين مؤقت.
- أسماء الملفات غير موحدة الحالة (`CircularNNN.pdf` و`circularNN.pdf`)؛ يجب استخراج الروابط دون حساسية لحالة الأحرف لتشمل الـ128 كلها (المنطق الحالي `Circular\d+\.pdf` يلتقط 52 فقط).
- بطاقات التعاميم لا تحمل تاريخ نشر؛ التاريخ يُستخرج من PDF أو من صفحات PR/NEWS (وتواريخهما بصيغة `DD-شهر-YYYY` عربية).
- WAF يحجب مسارات SharePoint API/OWSSVR برغم إرجاع HTTP 200؛ لا تعتمد عليها ولا على RSS/sitemap للمحتوى.
- TLS يعمل دون `-k` (انضباط TLS صارم؛ لا `insecure_fallback`) ولا توجد ترويسات إلزامية غير الوكيل الوصفي.

## الامتثال (link-only)
- الأرشيف **ربط فقط** (link-only): السجلات تُخزَّن كبيانات وصفية مع رابط المصدر الرسمي والإسناد، مع `pdf/html/img = null` و`link_only=true`. **لا تُعاد استضافة أي PDF/HTML محليًا** على GitHub Pages (منعًا لنسخ/تحميل محتوى الموقع خارج الاستعمال الشخصي/الداخلي وفق شروط الاستخدام؛ يلزم إذن كتابي مسبق من الهيئة لإعادة الاستضافة).
- لا تُنزَّل ملفات PDF آليًا أثناء الفحص؛ تُستخدم صفحات HTML الرسمية الثلاث فقط، وتُحترم واجهات SharePoint المحجوبة (`/_api/`, `owssvr`) ولا تُستدعى.
- يُطبَّق `robots.txt` برمجيًا (RFC 9309، longest-match للوكيل الوصفي) مع مهلة لكل مضيف وكاش 900 ثانية ووتيرة طلبات منخفضة عبر `common.fetch_page`.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id cma --live
```
