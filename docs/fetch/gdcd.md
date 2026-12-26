# طرق حصد الجهة: gdcd — المديرية العامة للدفاع المدني (GDCD)

## الخلاصة
الموقع الرسمي `https://998.gov.sa/` لا يحتوي على قسم مخصّص باسم «التعاميم» ولا على خلاصة RSS/Atom ولا على واجهة JSON/API عامة. لذلك فإن الطريقة الأفضل هي `html-section`: حصد أقسام HTML الرسمية الثابتة التي تُقدَّم من الخادم مباشرة، وهي:

1. **لوائح الدفاع المدني** — <https://998.gov.sa/ar/Page/civil_defense_lists_data/web/CivilDefenseLists/>
   صفحة تجمع اللوائح والاشتراطات (~28 رابط PDF) تحت `/Ar/CivilDefenseLists/Documents/2027/`، وعنوانها «لوائح الدفاع المدني».
2. **الأخبار والإعلانات** — <https://998.gov.sa/ar/Page/News/>
   تعرض أحدث الأخبار والقرارات والإعلانات بروابط `/ar/Page/News/<id>/` (المعرّفات الظاهرة 2808..2725 في الصفحة الأولى)، وتظهر فيها منشورات تنظيمية مثل «طرح الدليل الاسترشادي لمسؤوليات مختصي السلامة» (`/ar/Page/News/2755/`) و«يشترط التأمين التعاوني لإصدار وتجديد التراخيص» (`/ar/Page/News/2763/`).
3. **التعليمات الخاصة بأعمال السلامة** — <https://998.gov.sa/ar/Page/Safety-instructions/web//Safety/>
   تجمع تعليمات السلامة وأدلة PDF (~13 ملفًا) تحت `/Ar/Documents/` و`/Ar/Safety/Documents/new_editions/`. الرابط القديم `/Ar/Safety/Pages/Safety-instructions.aspx` يعيد 301 إلى هذا العنوان.
4. **خريطة الموقع** — <https://998.gov.sa/sitemap.xml>
   100 رابط، تشير إليها `robots.txt`، وتفيد لاكتشاف صفحات الأخبار الجديدة والأقسام.

## الأدلة المكتشفة
- يعمل الموقع عبر HTTPS ويعيد HTML كاملًا (HTTP 200) مع `User-Agent` متصفح عادي و`Accept-Language: ar`، بل يعمل أيضًا مع User-Agent افتراضي؛ لا يوجد WAF ولا حاجة لمتصفح.
- **لا توجد خلاصة RSS/Atom**: المسارات `/rss.xml` و`/feed` و`/atom.xml` و`/ar/Page/News/rss` تعيد HTML للموقع (200) وليس XML.
- **لا توجد واجهة JSON/API عامة**: `/_api/web/lists` و`/ar/_api/web/lists` تعيد HTML (200/500) وليس JSON؛ وروابط `_api` الداخلية في الصفحة تشير إلى `http://10.16.19.60:8080/Ar/News/_api/...` وهي شبكة داخلية غير متاحة.
- المسارات المرشّحة `/ar/Page/Circulars/` و`/ar/Page/Announcements/` و`/ar/Page/Regulations/` تعيد قالبًا عامًا بلا محتوى (ليست أقسامًا حقيقية).
- أمثلة روابط مستخرجة:
  - `https://998.gov.sa/Ar/CivilDefenseLists/Documents/2027/1.pdf` (يعيد 302 إلى `/_files/Ar/CivilDefenseLists/Documents/2027/1.pdf/`)
  - `https://998.gov.sa/Ar/CivilDefenseLists/Documents/2027/لائحة النظر في مخالفات نظام ولوائح الدفاع المدني.pdf` (مُرمّز)
  - `https://998.gov.sa/Ar/Documents/متطلبات السلامة للمعارض المؤقتة.pdf`
  - `/ar/Page/News/2763/` و`/ar/Page/News/2755/` و`/ar/Page/News/2807/`
- نسخة إنجليزية موازية: `https://998.gov.sa/en/Page/News/` و`https://998.gov.sa/en/page/civil_defense_lists_data/web/civildefenselists/`.

## القيود
- لا يوجد قسم رسمي مخصّص للتعاميم ولا أرشيف منفصل لها؛ التعاميم التنظيمية تُنشر ضمن الأخبار أو كملفات لوائح/تعليمات PDF، لذا يلزم حصد الأقسام الثلاثة معًا.
- روابط ملفات PDF تحت `/Ar/CivilDefenseLists/Documents/2027/` تعيد 302 إلى `/_files/...` ويجب متابعة التحويل.
- قائمة اللوائح لا تحمل تواريخ نشر لكل ملف.
- صفحة الأخبار تعرض ~18 عنصرًا، ومعامل `?page=N` يُتجاهل (يعيد نفس المحتوى)؛ لذا يُستعمل `sitemap.xml` (100 رابط) لاكتشاف المعرفات الجديدة بدلًا من الترقيم.
- التفاوض TLS سليم؛ أداة `common.fetch_page` تدعم fallback غير آمن تلقائيًا إن لزم.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id gdcd --live
```
