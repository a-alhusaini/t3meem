# الهيئة الملكية لمحافظة العلا (rcu) — جلب الأدوات التنظيمية والقرارات من الموقع الرسمي

## الطريقة الأفضل
الموقع الرسمي <https://www.rcu.gov.sa/> مبني على Umbraco/ASP.NET ويعيد HTML ثابتًا (HTTP 200) دون JavaScript. القسم الرسمي للوثائق التنظيمية والقرارات هو **الأدوات التنظيمية**:

- <https://www.rcu.gov.sa/about-rcu/regulatory-pages> — الصفحة العربية: 7 ملفات PDF رسمية بروابط مباشرة تحت `/getmedia/<guid>/<file>.pdf`.
- <https://www.rcu.gov.sa/en/about-rcu/regulatory-pages> — النسخة الإنجليزية: 7 ملفات PDF إنجليزية حاليًا (المجموع الحي ~20 رابط PDF عبر الصفحات؛ تضم نظام الهيئة `rcu-statute-english.pdf` والنسخ الإنجليزية للقرارات والأدلة).
- <https://www.rcu.gov.sa/about-rcu/regulatory-pages/alula-masterplans-guidelines> — أدلة المخططات الرئيسية والتخطيط العمراني: 6 ملفات PDF.
- <https://www.rcu.gov.sa/media-resources/news-press> — الأخبار والبيانات الصحفية الرسمية (22 بيانًا في الصفحة الأولى، مع ترقيم `/media-resources/news-press/1..23`) لرصد الإعلانات والقرارات المنشورة كأخبار.

كل بطاقة في صفحة الأدوات التنظيمية تتضمن عنوانًا عربيًا/إنجليزيًا (`<h2>`) ورابط PDF مباشرًا (`href="/getmedia/...pdf"`).

## امتثال (إلزامي)
- **الوكيل**: يُستخدم الوكيل الوصفي الصادق `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)` (يعيد الموقع HTTP 200 له). **يُمنع انتحال وكيل متصفح** (`Mozilla/5.0`/Chrome) وترويسات المتصفح.
- **robots.txt**: يُفرض برمجيًا وفق RFC 9309 (مطابقة UA + longest-match) في `common.fetch_page`؛ المسارات المحظورة (`/admin/`، `/login/`، `/checkout/`) لا تُطلب أبدًا، مع احترام Crawl-delay وتأخير مهذب لكل مضيف ومعالجة 429/Retry-After.
- **TLS**: تحقق صارم دائمًا؛ لا استخدام `-k`/`insecure_fallback` (TLS لـ www.rcu.gov.sa يتحقق سليمًا).
- **link-only**: «سياسة الاستخدام الآمن» تحظر الاستخدام/النشر/النسخ غير المصرح به. لذا **لا تُنَزَّل ولا تُعاد استضافتها** ملفات `/getmedia/*.pdf` أو لقطات HTML علنًا دون موافقة كتابية مسبقة من الهيئة؛ `inspect_websites` يستثني الامتدادات (EXCLUDE_EXT) أصلًا. تُحفظ البيانات الوصفية ورابط المصدر الرسمي مع إسناد «الهيئة الملكية لمحافظة العلا (RCU)».
- **وتيرة منخفضة**: ~3 صفحات HTML لكل فحص، تزامن 1 لكل جهة، بلا جلب متزامن/ضخم، وعدم تشغيل `verify_site_profile --live` المتكرر بلا داعٍ.
- **المصدر الرسمي مباشرة**: لا تُعتمد لقطة bawadir للتغطية (bawadir.io متوقف امتثالًا)؛ أي فحص يُسجَّل في `sweep_log.authorities.rcu` أو `inspection_state`، ويُعاد التدقيق عند أي تغيير في robots.txt أو سياسة الاستخدام الآمن.

## الأدلة والروابط المكتشفة
- صفحة الأدوات التنظيمية العربية أعادت HTTP 200 بحجم ~149KB و**7 روابط PDF فريدة**:
  - <https://www.rcu.gov.sa/getmedia/74d47a42-d4e0-460b-b9c3-cf2074c1282c/RCU-Regulation-Arabic-1.pdf> — تنظيم الهيئة (أعاد 200 بصيغة `application/pdf` بحجم 1,718,187 بايت)
  - <https://www.rcu.gov.sa/getmedia/cdb2c86a-be54-43cd-ac51-f0bbd2478c4d/Regulatory-Guidelines-for-Parking-Sunshade-Canopies_1.pdf> — الدليل التنظيمي لمظلات مواقف السيارات
  - <https://www.rcu.gov.sa/getmedia/2879801d-1150-4ce3-acc7-430cff33d45e/Ban-Off-road-Driving-Activities-AR_1.pdf> — قرار حظر أنشطة القيادة المضرة بأراضي الغطاء النباتي
  - <https://www.rcu.gov.sa/getmedia/2b44cc54-5067-455f-87bf-0b51dd1426ec/RCU-External-Lighting-Resolution-and-Instructions-Arabic-(1).pdf> — الدليل الفني لاشتراطات الإضاءة الخارجية
  - <https://www.rcu.gov.sa/getmedia/f695c8af-2fa4-442f-91cd-48da838a5222/vegetation-Land-Violations-(1).pdf> — تطبيق بعض المخالفات على أراضي الغطاء النباتي
  - <https://www.rcu.gov.sa/getmedia/63e1eea1-7039-4e3e-a07c-850400e14658/Grazing-licenses-(2).pdf> — اشتراطات ترخيص الرعي في المناطق المحمية
  - <https://www.rcu.gov.sa/getmedia/b6e80b2a-19c7-4b7c-8e72-a2981cc70c84/Tourist-Rights_AR.pdf> — الحقوق القانونية للسياح
- النسخة الإنجليزية أعادت HTTP 200 بحجم ~134KB و**7 روابط PDF إنجليزية** (المجموع الحي ~20 رابط PDF عبر الصفحات)، منها:
  - <https://www.rcu.gov.sa/getmedia/209394fe-abec-4c7e-9dc2-7856b46a3e31/rcu-statute-english.pdf> — RCU Statute
  - <https://www.rcu.gov.sa/getmedia/091e220e-00c7-4f9f-a759-4008e796ead5/260129_Regulatory-Guidelines-for-Parking-Sunshade-Canopies_English.pdf>
  - <https://www.rcu.gov.sa/getmedia/9b4b61bc-64c0-4358-8a2a-c5cafd0c71ed/RCU-Public-Board-Resolution-Off-road-ENG-1.pdf>
  - <https://www.rcu.gov.sa/getmedia/24cbc41d-cebb-4a11-a0fd-4f96b737d184/RCU-Public-Board-Resolution-External-Lighting-Requirements-ENG-Ver-0.pdf>
  - <https://www.rcu.gov.sa/getmedia/673695ac-2f48-4ca2-8697-066f70e7a7bc/Administrative-Decision-Penalties-of-Violations-for-Vegetation-Cover-Development.pdf>
  - <https://www.rcu.gov.sa/getmedia/34c940d8-c63a-4b38-afd8-651798dc1595/Grazing-Permit.pdf>
- صفحة أدلة المخططات الرئيسية أعادت HTTP 200 بحجم ~139KB و**6 روابط PDF**، منها:
  - <https://www.rcu.gov.sa/getmedia/c81cea3a-3016-4fe5-b109-cc7cd0cbe68a/urban-design-general-guidelines-AR.pdf> — الدليل الإرشادي العام للتصميم العمراني
  - <https://www.rcu.gov.sa/getmedia/44afd64f-972d-4dc3-8a0e-b9c597ef13df/5-AR_architectural-design-guideline.pdf> — دليل التصميم المعماري
- صفحة الأخبار/البيانات الصحفية أعادت HTTP 200 بحجم ~295KB و22 رابط خبر/بيان في الصفحة الأولى (مع ترقيم حتى `/media-resources/news-press/23`).
- `robots.txt` يسمح بالزحف ويشير إلى `https://www.rcu.gov.sa/sitemap.xml` (~388KB)، لكنه يسرد صفحات HTML فقط ولا يسرد ملفات PDF أو الأدوات التنظيمية.
- لا توجد خلاصة RSS/Atom ولا واجهة JSON API: المسارات `/rss` و`/feed` و`/rss.xml` و`/api/search` و`/umbraco/api` و`/rss` الفرعية تحت صفحات القسم كلها ترجع 404.

## القيود
- لا توجد تواريخ نشر على بطاقات الأدوات التنظيمية؛ التاريخ يُقرأ من ملف PDF نفسه أو من الأخبار.
- بعض مسارات PDF تحتوي أقواسًا (مثل `(1).pdf`) ومسافات مشفّرة؛ يجب الحفاظ على الرابط كما هو عند التنزيل.
- صفحة الأخبار تعرض 22 عنصرًا فقط في الصفحة الأولى؛ لتغطية الأرشيف يجب تتبع `/media-resources/news-press/1` … `/23`.
- لا توجد خلاصة RSS/Atom أو API؛ و`sitemap.xml` لا يسرد ملفات PDF، لذا الاعتماد على HTML listing هو الطريقة الرسمية المباشرة.
- الموقع خلف Cloudflare لكنه يستجيب للوكيل الوصفي `t3meem-archive/1.0` دون ملفات تعريف ارتباط أو JavaScript؛ TLS صالح دون `-k`. لا ترويسات إلزامية، ويحظر انتحال وكيل متصفح امتثالًا.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id rcu --live
```
