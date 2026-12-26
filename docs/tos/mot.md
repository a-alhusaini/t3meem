# تدقيق شروط الاستخدام وrobots لموقع mot (وزارة النقل والخدمات اللوجستية)

## Approach

فُحص البروفايل `_data/fetch_profiles/mot.json` وسجل `_data/authorities.json` و`_data/feeds.json` (لا يحتوي أي رابط لـ mot) و`docs/fetch/mot.md`، ثم قُرئت الشيفرة التي تلمس الموقع: `common.py` و`inspect_websites.py` و`verify_site_profile.py` و`monitor.py` و`coverage_audit.py`. جُلب الموقع حيًا عبر `curl` في 2026-12-26: `robots.txt` و`sitemap.xml` وصفحة `/ar/news` وصفحة اللوائح وصفحات السياسات المعلنة في التذييل (`/ar/privacy-policy`، `/en/privacy-policy`، `/ar/social-sharing-policy`، `/ar/open-data`، `/ar/information-access-policy`، `/ar/service-level-agreement`، `/ar/e-participation`). المضيف المستخدم في كل الشيفرة والبروفايل هو `mot.gov.sa` فقط (و`www.mot.gov.sa` يحوّل 301 إلى `mot.gov.sa`). لم تظهر جهة mot كمصدر لدى arbiter/rufof/bawadir (ذكر «وزير النقل» في لقطة bawadir يعود لمصدر gfsa)، لذا لا توجد مكوّنات مجمّعات.

## Robots.txt

`https://mot.gov.sa/robots.txt` أعاد HTTP 200 (`text/plain;charset=UTF-8`، 568 bytes) بالنص الأساسي:

```
User-agent: *
Allow: /
...
Disallow: /ar/news?
Disallow: /en/news?
...
Sitemap: https://mot.gov.sa/sitemap.xml
```

لا يوجد `Crawl-delay`. وفق RFC 9309 longest-match:

- المسارات الصريحة في البروفايل (`/`، `/ar/news`، `/ar/regulations-rules-and-guides`، `/sitemap.xml`، `/ar/postregulations`، وروابط الأخبار `/ar/w/<slug>`) مسموحة.
- المسار `https://mot.gov.sa/ar/news?delta=4` **محجوب**: يطابق `Disallow: /ar/news?` (طول 9) أكثر من `Allow: /` (طول 1). نفس الحكم ينطبق على أي `/ar/news?delta=...&start=...` وعلى `/en/news?`.
- `www.mot.gov.sa/robots.txt` يحوّل 301 إلى `mot.gov.sa/robots.txt` بنفس المحتوى.

## Terms of Service

لا توجد صفحة «شروط الاستخدام / الشروط والأحكام» مستقلة: كل من `/ar/terms-of-use` و`/ar/terms` و`/ar/terms-and-conditions` و`/ar/usage-policy` و`/ar/copyright` و`/ar/disclaimer` و`/en/terms-of-use` و`/en/terms` و`/en/disclaimer` و`/en/copyright` أعاد HTTP 404. السياسات الرسمية الموجودة:

- **سياسة الخصوصية** (`/ar/privacy-policy` و`/en/privacy-policy`، HTTP 200): «إخلاء المسؤولية» تقول إن المعلومات والخدمات «تُقدَّم كما هي» دون ضمانات، و«حدود المسؤولية» تحمّل المستخدم مسؤولية الاستخدام والتصفح وتحميل المواد. لا ترد عبارات تمنع الزحف/الحصد/الروبوتات أو «data mining» صراحةً.
- **سياسة المشاركة المجتمعية** (`/ar/social-sharing-policy`، HTTP 200، يسميها التذييل أحيانًا سياسة الخصوصية): تمنع «استخدام صفحات الوزارة بأية طريقة لأي عمل ترويجي تجاري أو غير مرغوب فيه أو أية إساءة استخدام»، وتمنع «إساءة استخدام أنظمة الوزارة ... بما يؤثر على أدائها، أو مستوى أمانها، أو سرعتها، أو استمراريتها». لا تمنع الوصول الآلي الخفيف بحد ذاته.
- **البيانات المفتوحة** (`/ar/open-data`، HTTP 200): «شروط إعادة الاستخدام» تنص على «عدم تحريف هذه البيانات أو مصدرها» و«الإشارة إلى مصدر المعلومات التي تم إعادة استخدامها عن طريق وضع رابط البوابة الإلكترونية لوزارة النقل للمحافظة على الملكية الفكرية للبيانات ومصداقيتها وصحة مصدرها». صفحة اللوائح تعرض 17 ملف xlsx فقط، والبروفايل لا ينزل الملفات.
- **سياسة الوصول للمعلومات** و**اتفاقية مستوى الخدمة** و**المشاركة الإلكترونية**: إجرائية/خدمية ولا تتضمن منعًا للحصد الآلي.
- تذييل الموقع يذكر «جميع الحقوق محفوظة لوزارة النقل والخدمات اللوجستية - المملكة العربية السعودية 1447 | 2026م»، وهذا يستدعي الحذر من إعادة نشر النص/الملفات كاملة دون إذن.

## Findings

1. **مخالفة robots قائمة**: تشغيل `select_discovery_links` على HTML الحية لصفحة `/ar/news` يعيد `['https://mot.gov.sa/ar/regulations-rules-and-guides', 'https://mot.gov.sa/ar/news?delta=4']`؛ لأن نص الرابط «4 الإدخالات لكل صفحة» لا يُستبعد، و`DISCOVERY_RULES` يمنحه نقاطًا لكلمة `news`، و`_inspect_authority` في `inspect_websites.py` (سطور 555-563) يجلب الروابط المكتشفة عند `follow=2` (الافتراضي في `inspect_websites.py` و`monitor.py`). النتيجة جلب `/ar/news?delta=4` المحجوب في robots.txt. هذا يخالف البروفايل نفسه الذي يقول في `limits` إنه يُكتفى بالصفحة الأولى وsitemap.xml.
2. **سلوك الحاصد**: `common.fetch_page` لا يقرأ `robots.txt` ولا يطبق Disallow/Crawl-delay برمجيًا؛ `common.UA` (Chrome/122 على Windows) متصفح مزيف غير وصفي؛ `insecure_fallback=True` يجرب `curl -k` تلقائيًا عند أخطاء TLS رغم أن `mot.gov.sa` يتحقق طبيعيًا (`tls_insecure=false`). لا يوجد تجاوز WAF/CAPTCHA/login/paywall، والكاش 900 ثانية وretries=1 وطلبات قليلة (لا Crawl-delay).
3. **الملكية والنشر**: الأرشيف الحالي يحتوي 0 سندات لـ mot.gov.sa؛ البروفايل يحفظ روابط وبيانات وصفية ولا يعيد استضافة HTML أو PDF/XLSX. لا مخالفة copyright قائمة الآن، لكن أي تنزيل/نشر مستقبلي لملفات xlsx أو أخبار يجب أن يلتزم بشروط إعادة الاستخدام والإسناد.
4. **لا مكوّنات مجمّعات**: mot غير ممثلة في arbiter/rufof/bawadir، فلا توجد مسؤولية مشتركة من مجمّعات على هذه الجهة.

## Verdict

**`noncompliant`** — المكوّن الصريح للبروفايل مسموح، لكن مكوّن الفحص الآلي (`inspect_websites.py` + `common.py`) يجلب فعليًا مسارًا محجوبًا في robots.txt هو `/ar/news?delta=4` (وأي ترقيم من نوع `/ar/news?...`) عند الإعداد الافتراضي. بما أن robots-disallowed component لا يجوز أن يكون `compliant`، والحالة الحالية فيها جلب نشط لمسار محجوب، فالحكم `noncompliant` مع تغييرات مطلوبة محدودة.

## Required changes / Mitigations

**مطلوب:**
- إضافة فحص `robots.txt` وفق RFC 9309 قبل الجلب في `common.py`/`inspect_websites.py`، أو على الأقل استبعاد أي رابط يبدأ بـ `/ar/news?` أو `/en/news?` أو يطابق Disallow من `select_discovery_links` قبل تمريره لـ `fetch_page`.
- تعديل `EXCLUDE_PATH_RE`/الاكتشاف بحيث تُتجاهل روابط الترقيم وروابط الاستعلام في `/ar/news` (مثل `?delta=4&start=...`)؛ الاكتفاء بـ `/ar/news` و`/ar/regulations-rules-and-guides` و`sitemap.xml`.
- استبدال `common.UA` المزيف بـ User-Agent وصفي يذكر t3meem (وجهة اتصال/رابط المشروع).
- تعطيل `insecure_fallback`/`-k` لمضيف `mot.gov.sa` أو قصره على حالة موثقة، لأن TLS يعمل بدون `-k`.
- عند أي أرشفة مستقبلية لمحتوى mot: الاكتفاء بالروابط والإسناد وعدم إعادة نشر النص/الملفات كاملة، والتقيد بشروط البيانات المفتوحة (عدم التحريف + رابط البوابة).

**تخفيفات جارية:**
- عدم اتباع أي رابط `/ar/news?...` والاكتفاء بالصفحة الأولى وsitemap.xml كما هو موثق في البروفايل.
- إبقاء الطلبات خفيفة (كاش 900 ثانية، retries=1، دون رفع التزامن لهذا المضيف).
- إبقاء الأرشيف على الروابط والبيانات الوصفية فقط.

## Evidence quotes

- robots.txt (HTTP 200): `User-agent: *\nAllow: /\n...\nDisallow: /ar/news?\nDisallow: /en/news?\n...\nSitemap: https://mot.gov.sa/sitemap.xml` — لا Crawl-delay.
- `/ar/news` (HTTP 200، ~296876 bytes) يحتوي على `<a ...>4 الإدخالات لكل صفحة</a>` بهدف `https://mot.gov.sa/ar/news?delta=4`، وعلى «الصفحة التالية» بهدف `https://mot.gov.sa/ar/news?delta=12&start=2`.
- `/ar/privacy-policy` (HTTP 200): «تقع مسؤولية الاستخدام، والتصفح، وتحميل المواد، وتقديم المعلومات، وكافة السلوكيات التي تصدر منك تجاه هذا الموقع على عاتق مسؤوليتك الشخصية» — لا منع صريح للحصد الآلي.
- `/ar/social-sharing-policy` (HTTP 200): «عدم استخدام صفحات الوزارة بأية طريقة لأي عمل ترويجي تجاري أو غير مرغوب فيه أو أية إساءة استخدام» و«عدم إساءة استخدام أنظمة الوزارة ... بما يؤثر على أدائها، أو مستوى أمانها، أو سرعتها، أو استمراريتها».
- `/ar/open-data` (HTTP 200): «شروط إعادة الاستخدام • يجب على المستخدم عدم تحريف هذه البيانات أو مصدرها ... • يجب الإشارة إلى مصدر المعلومات ... عن طريق وضع رابط البوابة الإلكترونية لوزارة النقل».
- `/ar/terms-of-use` و`/ar/terms` و`/ar/terms-and-conditions` و`/ar/usage-policy` و`/ar/copyright` و`/ar/disclaimer` و`/en/terms-of-use` و`/en/terms` و`/en/disclaimer` و`/en/copyright`: HTTP 404.

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id mot
```
