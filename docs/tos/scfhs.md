# تدقيق شروط الاستخدام وrobots.txt — الهيئة السعودية للتخصصات الصحية (`scfhs`)

**الحكم: `conditional`** — جميع مسارات `scfhs.org.sa` المستخدمة مسموحة في robots.txt ولا يوجد بند صريح يمنع الحشد الآلي، لكن سياسة حقوق الملكية الفكرية تمنع صراحةً إعادة إنتاج/تخزين/نقل أي جزء من الموقع دون موافقة خطية مسبقة، والوكيل المستخدم متصفح مزيف، ولا يوجد فرض برمجي لـ robots/Crawl-delay. الأرشيف الحالي لا يعيد استضافة أي محتوى من الجهة.

## Approach

فُحصت جميع المصادر المستخدمة للجهة `scfhs` (الهيئة السعودية للتخصصات الصحية):

- `_data/fetch_profiles/scfhs.json` — `strategy: html-section`، `fetch_urls`: `/ar/ClassGuide`، `/ar/news` (ترقيم `?page=0..14`)، `/ar/sitemap.xml`، `/ar/general/instructions`، مع روابط PDF مكتشفة تحت `/sites/default/files/` (Executive Regulations، لائحة العضوية، أخلاقيات الممارس الصحي، الدليل الإجرائي) وروابط `node/1086` و`node/2269` و`/ar/regulations` وروابط الأخبار.
- مدخل `scfhs` في `_data/authorities.json` (`method: manual`، `listing: https://scfhs.org.sa/`) و`docs/fetch/scfhs.md`.
- `_data/feeds.json` — لا يوجد فيه أي خلاصة لـ `scfhs` (6 خلاصات لجهات أخرى).
- `_data/coverage.json` (`auth:scfhs` فحص يدوي بمرشح واحد مستبعد: «لا تعاميم داخل النافذة») و`_data/circulars.json` و`_data/manual_items.json` — لا عناصر scfhs مؤرشفة.
- السكربتات: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`.
- لقطة المجمّع المشترك `_data/bawadir_window.json` (6 عناصر `regulator=scfhs`) و`bawadir_probe.py` — سُجلت كمكوّن GLOBAL/SHARED فقط ولا تحدد الحكم. لا توجد عناصر scfhs في `_data/arbiter_items.json` ولا `_data/watch_state.json`.

أجري الفحص الحي بـ curl و`common.fetch_page` في 2026-12-26. المضيف المستخدم فعليًا هو `scfhs.org.sa` فقط. `public.scfhs.org.sa` فُحص كصفحة بيانات عامة مرشحة للشروط لكنه غير مستخدم في الجلب. الموقع Drupal 10 ويعيد TLS صالحًا (`SSL certificate verify ok`، CN=`scfhs.org.sa`، issuer Sectigo Public Server Authentication CA OV R36) و`tls_insecure=false` دون حاجة إلى `-k`. لا توجد خلاصات RSS/Atom ولا JSON:API ولا SharePoint `_api` ولا Strapi ولا `_next/data` ولا search proxy مستخدمة؛ المسارات غير الموجودة تعيد HTML الرئيسية `/ar` بحالة 200.

## Robots.txt

`https://scfhs.org.sa/robots.txt` أعاد **HTTP 200** (`text/plain; charset=UTF-8`، **2027 bytes**، `Last-Modified: Thu, 10 Dec 2026 09:41:33 GMT`) بلا `Crawl-delay` وبلا `Sitemap directive`. المحتوى الأساسي:

```
User-agent: *
Allow: /core/*.css$
Allow: /core/*.js$
... (امتدادات CSS/JS/الصور فقط)
Disallow: /core/
Disallow: /profiles/
Disallow: /README.md
Disallow: /web.config
Disallow: /admin/
Disallow: /comment/reply/
Disallow: /filter/tips
Disallow: /node/add/
Disallow: /search/
Disallow: /user/register
Disallow: /user/password
Disallow: /user/login
Disallow: /user/logout
Disallow: /media/oembed
Disallow: /*/media/oembed
```

تطبيق RFC 9309 longest-match لكل من `common.UA` (`Mozilla/5.0 ... Chrome/122.0 Safari/537.36`؛ البروفايل بلا `headers` خاصة) ولأي UA آخر مستخدم (curl الافتراضي أعاد نفس الملف):

| المسار المستخدم | الحالة |
|---|---|
| `/` → `/ar` (listing) | مسموح |
| `/ar/ClassGuide` | مسموح |
| `/ar/news` و`/ar/news?page=0..14` | مسموح |
| `/ar/sitemap.xml` و`/sitemap.xml` (301) | مسموح |
| `/ar/general/instructions` | مسموح |
| `/ar/regulations` و`/node/1086` و`/node/2269` | مسموح |
| `/sites/default/files/*.pdf` | مسموح |
| `/ar/news/<slug>` | مسموح |
| `/ar/search/data?que=` (مذكور في الملاحظات فقط) | **محظور** بـ `Disallow: /search/` لكنه **غير مستخدم** في `fetch_urls` ولا أي سكربت |

لا يوجد أي مسار مستخدم فعليًا محظور. الطلبات الحية: `/ar/ClassGuide` 200 (126,897 bytes، 30 رابط PDF)، `/ar/news` 200 (141,788 bytes)، `/ar/sitemap.xml` 200 `text/xml` (124,882 bytes، 436 `<loc>`)؛ روابط PDF المفحوصة بـ Range أعادت 206 `application/pdf` ببداية `%PDF-1.4`/`%PDF-1.7`. `inspect_websites.py` يستبعد PDFs من الاكتشاف (`EXCLUDE_EXT`) ويتبع حتى رابطين داخليين فقط. `public.scfhs.org.sa/robots.txt` أعاد HTTP 404 (غير مستخدم).

## Terms of Service

لا يوجد بند صريح يمنع الحصد أو الزحف أو الروبوتات أو data mining في أي من الصفحات التي فُحصت:

- **الخصوصية وشروط الاستخدام** `/ar/privacy-and-terms-of-use` و`/en/privacy-and-terms-of-use` (200): رغم العنوان، المحتوى **إشعار خصوصية** وفق نظام حماية البيانات الشخصية فقط: «إن زيارتك لموقع الهيئة السعودية للتخصصات الصحية واستخدامك للمنصات التابعة لها تعني اطلاعك وموافقتك على ما ورد في إشعار الخصوصية هذا». لا يذكر النسخ أو الحشد.
- **السياسات** `/ar/policies` (200): سياسة الجودة، سياسة التعامل مع شكاوى العملاء، السياسة العامة لأمن المعلومات، سياسة إمكانية الوصول، سياسة حقوق الملكية الفكرية، استمرارية الأعمال، إدارة المخاطر. لا منع آلي؛ التذييل: «جميع الحقوق محفوظة لـ الهيئة السعودية للتخصصات الصحية © 2026».
- **سياسة حقوق الملكية الفكرية** `/ar/سياسة-حقوق-الملكية-الفكرية` (200) و`/en/Intellectual-Property-Rights-for-Websites-of-SCFHS` (200) — **البند الجوهري**:
  - «جميع محتويات هذا الموقع، بما في ذلك على سبيل المثال لا الحصر (النصوص، الرسومات، الشعارات، الأيقونات، الصور، والمقاطع الصوتية، والبرمجيات) هي ملك للهيئة السعودية للتخصصات الصحية ومحمية بموجب الأنظمة المطبقة في المملكة العربية السعودية والاتفاقيات الدولية لحماية حقوق التأليف والنشر والملكية الفكرية. **لا يجوز إعادة إنتاج أي جزء من هذا الموقع أو تخزينه أو نقله بأي شكل من الأشكال دون الحصول على موافقة خطية مسبقة من الهيئة.**»
  - «All content on this website... is the property of the Saudi Commission for Health Specialties (SCFHS)... **No part of this website may be reproduced, stored, or transmitted in any form or by any means without prior written consent from the Commission.**»
- **المشاركة الإلكترونية** `/ar/E-Participation` و`/en/E-Participation` (200): ضوابط المشاركات («ألا تتضمن المشاركة أي انتهاك للحقوق النظامية أو حقوق الملكية الفكرية») وقسم البيانات المفتوحة يشير إلى المنصة الوطنية للبيانات المفتوحة دون ترخيص إعادة استخدام لملفات التعاميم/PDF.
- **السياسة العامة لأمن المعلومات** (200): أهداف أمنية وISO 27001 دون منع وصول عام.
- **بوابة البيانات العامة** `https://public.scfhs.org.sa/` (200، 5,292 bytes): لوحات بيانات أداء تدريبية بلا شروط استخدام أو ترخيص إعادة استخدام، وrobots.txt 404؛ غير مستخدمة في الجلب.

## Findings

1. **robots.txt**: كل المسارات المستخدمة مسموحة، ولا `Crawl-delay`؛ البحث المحظور `/ar/search/` غير مستخدم.
2. **حقوق الملكية الفكرية**: بند عريض يمنع إعادة الإنتاج/التخزين/النقل بأي شكل دون موافقة خطية مسبقة. الأرشيف الحالي لا يحوي أي عنصر أو PDF/HTML من `scfhs.org.sa` (0 في `circulars.json`/`manual_items.json` ولا `assets`)، والسكربتات تكتفي بجلب صفحات HTML وsitemap وتسجيل الروابط/العناوين/البصمات دون تنزيل PDFs؛ لذا لا توجد إعادة نشر فعلية الآن. أي إعادة استضافة مستقبلية لملفات PDF أو لقطات HTML أو نص كامل قد تخالف السياسة مباشرة.
3. **User-Agent والتقنية**: `common.UA` متصفح Chrome/122 مزيف وغير وصفي بلا هوية t3meem. لا توجد ترويسات إلزامية للموقع ولا WAF يفرض انتحال متصفح. `common.fetch_page` لديه `insecure_fallback=True` قد يسقط إلى `curl -k`، لكن TLS صالح ولم يُستخدم (`tls_insecure=false`). لا تجاوز CAPTCHA/تسجيل/جدار دفع ولا endpoints داخلية غير موثقة.
4. **الوتيرة**: كاش 900 ثانية، `retries=1` (محاولتان)، تايم أوت 20–35 ثانية، 4 مصادر + حتى رابطي اكتشاف لكل دورة، معالجة متسلسلة داخل الجهة (12 خيطًا على مستوى جميع الجهات). لا يوجد فرض برمجي لـ robots/Crawl-delay.
5. **GLOBAL/SHARED (بوادر)**: `_data/bawadir_window.json` يضم 6 عناصر `regulator=scfhs`، وبوادر تمنع في البند 8(a) النسخ/إعادة التوزيع خارج الاستخدام الداخلي وفي 8(b) الحصد الآلي. هذا لا يحدد حكم `scfhs` لأن له بروفايلًا رسميًا مباشرًا، لكنه مخالفة مشتركة واجبة التسوية في تدقيق `bawadir`.
6. **أربيتر/رفوف**: لا ظهور لـ scfhs؛ لا توجد خلاصة scfhs في `feeds.json`.

## Verdict

**`conditional`** — لا تعارض حالي مع robots.txt (كل المسارات المستخدمة مسموحة ولا Crawl-delay)، ولا منع صريح للحصد الآلي، ولا إعادة استضافة حالية لمحتوى الجهة. لكن المخاطر متوسطة وقابلة للإدارة: بند حقوق الملكية الفكرية العريض يمنع إعادة إنتاج/تخزين/نقل أي جزء دون موافقة خطية، والوكيل مزيف، ولا يوجد فرض برمجي لـ robots، وإمكانية سقوط TLS إلى `-k` قائمة افتراضيًا. لذلك الحكم `conditional` وليس `compliant`.

## Required changes / Mitigations

**Required changes**

- عدم تنزيل أو إعادة استضافة ملفات PDF أو لقطات HTML أو نص كامل من `scfhs.org.sa` علنًا؛ الاكتفاء بروابط المصدر الرسمية والإسناد وحقول `source`/البيانات الوصفية، وطلب موافقة خطية مسبقة قبل أي أرشفة/إعادة نشر فعلية وفق سياسة حقوق الملكية الفكرية.
- استبدال `common.UA` المزيف بوكيل وصفي مثل `t3meem-archive/1.0 (+contact)` وعدم انتحال متصفح.
- إضافة قراءة وتطبيق `robots.txt` برمجيًا وفق RFC 9309 (longest-match للـ UA الفعلي) وفرض `Crawl-delay` إن وجد قبل أي طلب؛ تخطي/تسجيل أي مسار `Disallowed`، والإبقاء على `/ar/search/data?que=` (المحظور) غير مستخدم.
- تقييد/تعطيل `insecure_fallback` (`curl -k`) لمضيف `scfhs.org.sa` لأن شهادته صالحة (`ssl_verify_result=0`).
- الإبقاء على وتيرة منخفضة وعدم إضافة تنزيل تلقائي لملفات PDF أثناء الفحص الدوري.
- **GLOBAL/SHARED**: إيقاف/تسوية الحصد الآلي لبوادر (`bawadir_probe.py`) في تدقيق `bawadir` وإزالة الاعتماد على `_data/bawadir_window.json` أو عدم توسيعه، مع إبقاء المصدر الرسمي `scfhs.org.sa` هو الأساس.

**Mitigations**

- الأرشيف الحالي خالٍ من أي عنصر/ملف معاد استضافته لـ `scfhs.org.sa`؛ الحفاظ على ذلك يلغي خطر إعادة النشر الحالي.
- `inspect_websites.py` و`verify_site_profile.py` يجلبان صفحات HTML وsitemap فقط ويستخرجان روابط/عناوين/بصمات دون تنزيل PDFs أو تخزين نسخ HTML كاملة في المستودع.
- كل المسارات المستخدمة مسموحة في robots.txt ولا `Crawl-delay`؛ `robots.txt` صغير وواضح (2027 bytes).
- TLS متحقق فعليًا دون `-k`؛ لا تجاوز WAF/CAPTCHA/login/paywall ولا endpoints غير موثقة.
- الوتيرة محدودة بالكاش 900 ثانية و`retries=1` وطلبات قليلة لكل جهة.

## Evidence quotes

- **robots.txt** (`https://scfhs.org.sa/robots.txt`، HTTP 200، 2027 bytes):
  > `User-agent: *` ... `Disallow: /search/` ... `Disallow: /admin/` ... `Disallow: /core/` ... `Disallow: /profiles/` ... `Disallow: /node/add/` ... `Disallow: /*/media/oembed`
- **سياسة حقوق الملكية الفكرية (عربي)** (`https://scfhs.org.sa/ar/سياسة-حقوق-الملكية-الفكرية`، HTTP 200):
  > «لا يجوز إعادة إنتاج أي جزء من هذا الموقع أو تخزينه أو نقله بأي شكل من الأشكال دون الحصول على موافقة خطية مسبقة من الهيئة.»
- **Intellectual Property Policy (English)** (`https://scfhs.org.sa/en/Intellectual-Property-Rights-for-Websites-of-SCFHS`، HTTP 200):
  > “No part of this website may be reproduced, stored, or transmitted in any form or by any means without prior written consent from the Commission.”
- **الخصوصية وشروط الاستخدام** (`https://scfhs.org.sa/ar/privacy-and-terms-of-use`، HTTP 200):
  > «إن زيارتك لموقع الهيئة السعودية للتخصصات الصحية واستخدامك للمنصات التابعة لها تعني اطلاعك وموافقتك على ما ورد في إشعار الخصوصية هذا»
- **المشاركة الإلكترونية** (`https://scfhs.org.sa/ar/E-Participation`، HTTP 200):
  > «ألا تتضمن المشاركة أي انتهاك للحقوق النظامية أو حقوق الملكية الفكرية.»
- **التذييل/السياسات** (`https://scfhs.org.sa/ar/policies`، HTTP 200):
  > «جميع الحقوق محفوظة لـ الهيئة السعودية للتخصصات الصحية © 2026»
- **بوابة البيانات العامة** (`https://public.scfhs.org.sa/`، HTTP 200؛ robots.txt HTTP 404):
  > «البيانات العامة» — لوحات بيانات أداء تدريبية بلا شروط استخدام أو ترخيص إعادة استخدام؛ غير مستخدمة في الجلب.
- **بوادر — شروط الخدمة** (`https://bawadir.io/en/terms`، HTTP 200، GLOBAL/SHARED؛ `_data/bawadir_window.json` فيه 6 عناصر `regulator=scfhs`):
  > “You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service...”
- **بوادر — robots.txt** (`https://bawadir.io/robots.txt`، HTTP 200، 4099 bytes):
  > `User-agent: *` / `Allow: /` / `Disallow: /api/` / ... / `Sitemap: https://bawadir.io/sitemap.xml` (بلا Crawl-delay).

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id scfhs
```
