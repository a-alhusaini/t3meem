# الهيئة الملكية لمدينة الرياض (rcrc) — WordPress REST للإعلانات + قسم الإصدارات للأنظمة

## الطريقة الأفضل
الموقع الرسمي `https://www.rcrc.gov.sa/` مبني على **WordPress**، ولا يوجد فيه قسم تعاميم مخصص ولا تظهر كلمة «تعميم/تعاميم» في الصفحة الرئيسية أو `/news-ar/` أو `/publications/` أو في 1533 رابطًا مستخرجًا من خرائط الموقع. لذلك تُجمع المخرجات الرسمية من مصدرين:

1. **أخبار وإعلانات الهيئة — واجهة WordPress REST الرسمية (الطريقة الأساسية، `json-api`)**
   - `https://www.rcrc.gov.sa/wp-json/wp/v2/posts?categories=70&per_page=100&page=1&_fields=id,date,link,title,excerpt`
   - تعيد `HTTP 200 application/json` مع الترويسات `X-WP-Total: 572` و`X-WP-TotalPages: 6`.
   - التصنيف `70` = «الأخبار» (`slug=news-ar`، 572 منشورًا عربيًا)، بينما التصنيف `1` = «News» الإنجليزي (419 منشورًا).
   - الصفحات عبر `page=1..6` (الصفحة السادسة فيها 72 عنصرًا)، والحقول المتاحة: `id`, `date` (ISO 8601), `link`, `title.rendered`, `excerpt.rendered`.
   - ملاحظة: جذر `/wp-json/` يعيد `403 {"code":"rest_forbidden","message":"REST blocked"}`، لكن مسارات `/wp-json/wp/v2/posts` و`/categories` و`/pages` و`/media` و`/search` تعمل وتعيد `200`.
   - الإعلانات التنظيمية (مثل برنامج التوازن العقاري ونتائج القرعة الإلكترونية) تظهر ضمن هذه الأخبار، مع ضرورة تصفية الأخبار الصحفية والمشاريع.
   - مسار مساعد: `https://www.rcrc.gov.sa/wp-json/wp/v2/search?per_page=100&page=1&subtype=post` يعيد حقولًا مسطّحة `id/title/url/type/subtype` لجميع المقالات (991، 10 صفحات) مفيد للاستخراج السريع لكن بلا تاريخ أو تصنيف.

2. **الأنظمة والأدلة والكود العمراني — قسم «إصدارات الهيئة» `/publications/`**
   - `https://www.rcrc.gov.sa/publications/` يعيد `HTTP 200 text/html` (~241KB) ويعرض نحو 12 بطاقة في الصفحة موزعة على **17 صفحة** (`/publications/page/2..17`)، بإجمالي **196 إصدارًا عربيًا** حسب `publications-sitemap.xml` (المجموع مع الإنجليزي 391).
   - كل بطاقة تقود إلى صفحة تفاصيل `/publications/<slug>/` تحتوي على `meta property="article:published_time"` (مثال `2026-11-09T16:20:39+00:00`) ورابط PDF تحت `/static/app/uploads/YYYY/MM/`.
   - أمثلة PDFs: `https://www.rcrc.gov.sa/static/app/uploads/2026/11/Land_Subdivision_Manual.pdf` (دليل ضوابط وموجهات إعداد مخططات تقسيمات الأراضي)، `https://www.rcrc.gov.sa/static/app/uploads/2026/06/Artery_Manual_Volume1_20260619.pdf` (الموجهات التصميمية والمعمارية – المجلد الأول)، `https://www.rcrc.gov.sa/static/app/uploads/2025/04/T-5.2-Drive-Thru-1.pdf` (الكود العمراني لوادي حنيفة T5.2).
   - نوع المحتوى `publications` **غير مكشوف في REST** (`/wp-json/wp/v2/publications` يعيد `404 rest_no_route`)، لذا يلزم جلب HTML للقائمة وصفحات التفاصيل.

3. **خلاصات RSS الرسمية (بديل/تحقق سريع)**
   - `https://www.rcrc.gov.sa/category/news-ar/feed/` — أخبار عربية، RSS 2.0، 10 عناصر/صفحة، تدعم `?paged=1..58` (المجموع 572، الصفحة 58 فيها عنصران).
   - `https://www.rcrc.gov.sa/publications/feed/` — إصدارات عربية، RSS 2.0، 10 عناصر/صفحة، تدعم `?paged=1..20` (المجموع 196، الصفحة 20 فيها 6 عناصر). النسخة الإنجليزية `/en/publications/feed/` (195 إصدارًا).
   - `https://www.rcrc.gov.sa/feed/` أحدث 10 عناصر فقط. تنبيه: `https://www.rcrc.gov.sa/news-ar/feed/` هي خلاصة تعليقات (~945 بايت) وليست أخبارًا.

4. **اكتشاف الروابط — خرائط الموقع**
   - `https://www.rcrc.gov.sa/sitemap.xml` (فهرس): `post-sitemap` 991 (572 عربي + 419 إنجليزي)، `page-sitemap` 138، `publications-sitemap` 391 (196 عربي + 195 إنجليزي)، `projects-sitemap` 90، `post-archive-sitemap` 11، `category-sitemap` 2.
   - `robots.txt` يمنع `/wp-admin/` فقط ويعلن `sitemap.xml` و`sitemap.rss` (أحدث 50 رابطًا).

## الأدلة والفحص الحي (2026-12-26)
- TLS: شهادة `www.rcrc.gov.sa` صالحة من DigiCert G5 حتى `2027-06-26`، مع HSTS؛ لا حاجة إلى `-k` أو سقوط TLS.
- لا حاجة لترويسات خاصة: يكفي `cm.fetch_page` الافتراضي بوكيل t3meem الوصفي الصادق `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)` (الموقع يقبله ويعيد 200). **يُمنع انتحال متصفح (Mozilla/Chrome) في أي طلب.**
- `GET https://www.rcrc.gov.sa/wp-json/wp/v2/posts?categories=70&per_page=100&page=1&_fields=id,date,link,title,excerpt` → `200`، `X-WP-Total: 572`، `X-WP-TotalPages: 6`، تواريخ من `2014-08-21` إلى `2026-12-26`.
- `GET /publications/` → `200`، 17 صفحة، 196 إصدارًا عربيًا؛ صفحة تفاصيل مثل `/publications/land-subdivision-manual/` تحوي `article:published_time` ورابط PDF مباشر.
- `GET /publications/feed/` → `200 application/rss+xml`، 10 عناصر، و`?paged=20` يعيد `200` بـ 6 عناصر.
- `GET /category/news-ar/feed/` → `200 application/rss+xml`، 10 عناصر، و`?paged=58` يعيد `200` بعنصرين، و`?paged=59` يعيد `404`.
- `GET /news-ar/` → `200` (~237KB، 48 صفحة HTML)، `GET /sitemap.xml` → `200` فهرس الخرائط، `GET /sitemap.rss` → `200` بـ 50 عنصرًا.
- مسارات غير موجودة: `/wp-json/wp/v2/publications` → `404`، `/wp-json/` → `403 REST blocked`، ولا يوجد `circulars` أو `regulations` في خرائط الموقع.

## القيود
- لا يوجد قسم تعاميم رسمي ولا كلمة «تعميم/تعاميم»؛ المحتوى التنظيمي هو إصدارات (أنظمة/كود عمراني/أدلة/ضوابط/تقارير) والإعلانات التنظيمية مختلطة بالأخبار.
- `publications` غير متاح عبر REST فيلزم استخراج HTML من `/publications/` و`/publications/page/2..17` ثم زيارة كل صفحة تفاصيل لاستخراج PDF والتاريخ.
- حد REST `per_page=100` (6 طلبات للأخبار العربية)؛ RSS يعيد 10 عناصر/صفحة (58+20 طلبًا عند الحصد الكامل).
- قائمة `/publications/` لا تعرض تواريخ النشر؛ التاريخ في `article:published_time` بصفحة التفاصيل أو مجلد `YYYY/MM` للملف.
- استبعاد التصنيف 1 (الإنجليزي) و`/en/` عند الحصد العربي، وتصفية الأخبار الصحفية والمشاريع والإنفوجرافيك.
- خلاصة `/news-ar/feed/` خلاصة تعليقات وليست أخبارًا؛ الصحيح `/category/news-ar/feed/`.

## الامتثال (link-only — إلزامي)
- شروط الاستخدام الرسمية (آخر تعديل 01/07/2026) تمنح الزيارة والاستخدام **غير التجاري/الخاص فقط** وتحظر «نسخ المحتوى أو تعديله أو إعادة إنتاجه أو توزيعه دون الحصول على موافقتنا الخطية المسبقة». لذلك:
  - **لا تنزيل ولا إعادة استضافة** لملفات `/static/app/uploads/**/*.pdf` أو HTML كامل أو صور أو نصوص أخبار؛ لا تُضف عناصر rcrc إلى `assets/pdf` أو `assets/html` إلا بعد إذن كتابي موثق من `info@rcrc.gov.sa`.
  - السجل رسمي **link-only**: بيانات وصفية (عنوان/تاريخ/رابط) + رابط المصدر الرسمي + إسناد ظاهر للهيئة، دون تحريف أو نسبة لمصدر آخر.
  - robots.txt يُفرض برمجيًا في `common.fetch_page` (RFC 9309، longest-match، Crawl-delay)؛ `/wp-admin/` هو الممنوع الوحيد وغير مستخدم. TLS متحقق دائمًا (بلا `-k`؛ لا حاجة له: شهادة DigiCert G5 صالحة حتى 2027-06-26).
  - وتيرة هادئة: تأخير ~1–2 ثانية و1 طلب متزامن لـ `www.rcrc.gov.sa`؛ احترام `per_page=100` في REST؛ عدم تشغيل حصد كامل (572 منشورًا/196 إصدارًا/58 صفحة RSS) دفعة واحدة أو بالتوازي مع `monitor`/`harvest_feeds`.
- لقطة بوادر (bawadir) لا تُعتمد وحدها لتغطية `auth:rcrc`؛ الأولوية للمصدر الرسمي. مخالفة شروط bawadir (البند 8(b)) مسألة GLOBAL/SHARED تُتابع في تدقيق `id=bawadir` (المضيف محظور في `_data/compliance_blocklist.json` و`bawadir_probe`/`cycle_runner` معطّلان) ولا تؤثر على حكم rcrc.
- إعادة التدقيق إلزامية عند تغيير robots.txt أو شروط الاستخدام/الخصوصية، أو إضافة أي عنصر rcrc للأرشيف العام، أو استخدام API/خلاصة جديدة، أو تغيير إعدادات UA/TLS.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id rcrc --live
```
