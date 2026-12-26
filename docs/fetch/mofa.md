# وزارة الخارجية (mofa) — جلب اللوائح والإعلانات الرسمية عبر SharePoint REST JSON

## الطريقة الأفضل
الموقع الرسمي <https://www.mofa.gov.sa/> مبني على **SharePoint**، والوصول الأفضل ليس HTML ولا RSS بل **واجهات REST الرسمية** (JSON) في الموقع الفرعي العربي `/ar/ministry` مع ترويسة `Accept: application/json;odata=verbose` ومعامل `$format=json`. بدون هذه الترويسة يعيد `$format=json` خلاصة Atom XML بدل JSON.

الروابط الرسمية المعتمدة:
1. **الأنظمة واللوائح (ملفات PDF)** — واجهة مجلد `Regulations`:
   `https://www.mofa.gov.sa/ar/ministry/_api/web/getfolderbyserverrelativeurl('/ar/ministry/Regulations')/files?$select=Name,ServerRelativeUrl,Title,TimeLastModified&$format=json`
   تعيد 5 ملفات PDF مع العنوان العربي ورابط الملف وتاريخ آخر تعديل.
2. **أخبار الوزارة (إعلانات وأخبار مؤرخة)** — قائمة صفحات الموقع الفرعي `/ar/ministry/news` (GUID `a2f5fd56-e6c5-42c6-a256-ece069bc23b1`، 5048 عنصرًا):
   `https://www.mofa.gov.sa/ar/ministry/news/_api/web/lists(guid'a2f5fd56-e6c5-42c6-a256-ece069bc23b1')/items?$select=Id,Title,ArticleStartDate,FileRef,File/Name,File/ServerRelativeUrl&$expand=File&$orderby=Id%20desc&$top=100&$format=json`
3. **البيانات والتصريحات** — قائمة صفحات `/ar/ministry/statements` (GUID `3c130fae-3068-4b55-be5b-0af566381b7f`، 884 عنصرًا) بنفس الحقول والترتيب:
   `https://www.mofa.gov.sa/ar/ministry/statements/_api/web/lists(guid'3c130fae-3068-4b55-be5b-0af566381b7f')/items?$select=Id,Title,ArticleStartDate,FileRef,File/Name,File/ServerRelativeUrl&$expand=File&$orderby=Id%20desc&$top=100&$format=json`
4. **صفحة الأنظمة واللوائح HTML** — مرجع بشري/احتياطي:
   <https://www.mofa.gov.sa/ar/ministry/Pages/Regulations.aspx> (5 بطاقات بروابط PDF مباشرة).

### الحقول المستخرجة
- `Title` (عنوان اللائحة/الخبر/البيان)، `ArticleStartDate` (تاريخ النشر ISO)، `FileRef` و`File/ServerRelativeUrl` (رابط الصفحة الكامل بعد ضمّه إلى `https://www.mofa.gov.sa`)، و`TimeLastModified` لملفات اللوائح.
- لملفات اللوائح: `Name` و`ServerRelativeUrl` مثل `/ar/ministry/Regulations/P1.pdf` (تُخدم `application/pdf`، وحجم `P1.pdf` ~937KB).

## الأدلة والروابط المكتشفة
- **5 لوائح/ضوابط PDF** من واجهة مجلد `Regulations` (آخر تعديل 2025-05/2025-05-07):
  - <https://www.mofa.gov.sa/ar/ministry/Regulations/P1.pdf> — تنظيم اجراءات زيارة الوفود الرسمية الأجنبية
  - <https://www.mofa.gov.sa/ar/ministry/Regulations/P2.pdf> — تنظيم مشاركة الوفود الرسمية في الاجتماعات
  - <https://www.mofa.gov.sa/ar/ministry/Regulations/P3.pdf> — إجراءات عقد الاتفاقيات الدولية
  - <https://www.mofa.gov.sa/ar/ministry/Regulations/P4.pdf> — ضوابط إنشاء اللجان المشتركة وعقد الاجتماعات والمشاركة في اللجان المشتركة مع الدول الأخرى
  - <https://www.mofa.gov.sa/ar/ministry/Regulations/P5.pdf> — ضوابط مشاركة الجهات الحكومية في المعارض الخارجية والفعاليات المصاحبة لها
- **أمثلة أخبار/بيانات متعلقة بالتأشيرات والبعثات**:
  - `2026-10-06` بناءً على توجيهات خادم الحرمين الشريفين… وزارة الداخلية تعلن بدء تصحيح أوضاع… (خبر)
  - `2026-09-14` المملكة وجيبوتي توقعان اتفاقية الإعفاء المتبادل من تأشيرات الدخول لحاملي جوازات السفر الدبلوماسية والخاصة
  - `2025-11-30` المملكة وروسيا توقعان اتفاقية الإعفاء المتبادل من تأشيرات الدخول لمواطني البلدين
  - `2022-11-28` وزارة الخارجية تعلن آلية الحصول على تأشيرة «الزيارة الشخصية»
  - `2025-08-29` بيان اللجنة الوزارية العربية-الإسلامية بشأن قرار الخارجية الأمريكية بعدم منح تأشيرات (<https://www.mofa.gov.sa/ar/ministry/statements/Pages/N5642.aspx>)
- أحدث عناصر القائمتين بتاريخ `2026-12-22`؛ إجمالي 5048 صفحة أخبار و884 صفحة بيانات/تصريحات.
- **لا توجد خلاصات أو sitemap**: `/ar/ministry/news/Pages/rss.aspx` و`/sitemap.xml` و`/robots.txt` تعيد صفحة 404 الرسمية، و`/_layouts/15/RssFeed.aspx` يعيد صفحة خطأ SharePoint.
- معاملات OData `$filter=substringof('...',Title)` و`$orderby=ArticleStartDate%20desc` تعيد صفحة HTML 404؛ أما `$orderby=Id%20desc` و`$top` و`$expand=File` فتعمل. الترتيب الافتراضي للقائمة تصاعدي، لذا يجب `$orderby=Id%20desc` لجلب الأحدث. بدون `Accept: application/json;odata=verbose` تعيد `$format=json` خلاصة Atom (`application/atom+xml`) وليس JSON.
- قائمة «الأنظمة و اللائحة» (`/ar/ministry/_api/web/lists/getbytitle(...)`) تعيد 5 عناوين فقط دون حقل رابط الملف، لذلك واجهة مجلد `Regulations` هي الصحيحة لربط اللائحة بالـ PDF.
- لا يحمل أي عنوان منشور كلمة «تعميم» حرفيًا؛ المحتوى الرسمي المتاح هو اللوائح الخمس + الأخبار/البيانات المؤرخة، ومنها ما يتعلق بالبعثات والتأشيرات.

## القيود
- يجب إرسال `Accept: application/json;odata=verbose` وإلا فالمخرجات Atom XML رغم `$format=json`.
- يجب ترميز الفراغ في `$orderby=Id%20desc`؛ معاملات `$filter`/`$orderby` بالتاريخ غير مدعومة عبر هذه الواجهات (تعد 404 HTML) فيجب التصفية محليًا بعد الجلب.
- `$top=100` مع `$orderby=Id%20desc` يكفي للتحديث التدريجي؛ يمكن رفع `$top` حتى 5000 لكن الاستجابة ~5MB.
- روابط `FileRef` عربية وتحتاج `urllib.parse.quote` عند طلب الصفحة.
- صفحة الأخبار HTML تعتمد `news-pagination.js` ولا تعرض كل العناصر في طلب واحد؛ استخدم JSON API.
- TLS يعمل عادةً دون `-k` مع احتمال خطأ مصافحة متقطع؛ الجلب **صارم TLS دائمًا** — لا يُستخدم `-k`/fallback غير آمن إلا إذا فتح المشغل `T3MEEM_ALLOW_INSECURE_TLS=1` صراحةً، ولم يعد تلقائيًا.

## الامتثال (audited 2026-12-26 — verdict: conditional)
- **robots.txt غير صالح فعليًا**: `www.mofa.gov.sa/robots.txt` و`securitycouncil.mofa.gov.sa/robots.txt` يعيدان HTTP 200 بنوع `text/html` (soft-404 «الموقع المطلوب غير متاح») بلا أي قواعد، لذا جميع المسارات مسموحة وفق RFC 9309. يفحص `common.py` robots.txt قبل كل طلب ويطبّق قواعد RFC 9309 وCrawl-delay.
- **شروط الاستخدام غير منشورة حاليًا** (صفحتا «سياسة الإستخدام» و«سياسة الخصوصية» في التذييل تعيدان soft-404)؛ المتاح فقط سياسة المشاركة الإلكترونية وسياسة الوصول ولا تتضمنان منعًا للحصد. **إعادة التدقيق فورًا** عند نشر سياسة استخدام/خصوصية أو تغيير robots.txt، **مع إيقاف الجلب الآلي فور ظهور منع صريح**.
- **الأرشيف link-only فقط**: لا تُعاد استضافة أي PDF/HTML من mofa محليًا في المستودع العام (بما في ذلك اللقطات) — يُكتفى بالبيانات الوصفية (العنوان/التاريخ/الحالة) مع **الرابط الرسمي** وإسناد وزارة الخارجية. لا تُستخدم خطوط sync_originals/auto_ingest/uqn_issue لهذا الموقع. أي إعادة استضافة تتطلب إذنًا كتابيًا من الوزارة.
- **User-Agent وصفي وأمين**: `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)` — لا انتحال متصفح ولا ترويسات متصفح مزيفة في بروفايل mofa (`headers=[]`).
- **الجهة manual**: لا تُؤتمت حصد الأخبار/التصريحات؛ اللوائح الخمس تُستخدم يدويًا مع المصدر الرسمي. $top=100 بلا pagination ولا جولات كثيفة.
- واجهات `_api` (SharePoint REST) تُستخدم للقراءة الوصفية فقط، مع طلب توضيح رسمي من الوزارة بخصوص الاستخدام الآلي وواجهات `_api`.
- لا تعتمد على RSS/Atom أو sitemap (غير موجودة)، ولا على pages listing HTML للحصول على القائمة الكاملة.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id mofa --live
```
