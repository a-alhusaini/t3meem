# ToS & robots audit — rdia (هيئة تنمية البحث والتطوير والابتكار / RDIA)

- **id:** `rdia`
- **authority:** هيئة تنمية البحث والتطوير والابتكار (RDIA)
- **listing:** https://rdia.gov.sa/
- **audited:** 2026-12-26
- **verdict:** **conditional** (robots allows every in-use path; ToS has no explicit anti-scraping ban but restricts unreasonable load and public/commercial copying/redistribution to a citation-based research/awareness quotation exception; spoofed UA + no programmatic robots/Crawl-delay + TLS `-k` fallback; shared bawadir ban noted separately)

## Approach

راجعنا `_data/fetch_profiles/rdia.json`، `docs/fetch/rdia.md`، مدخل `rdia` في `_data/authorities.json` (`method=manual`, `listing=https://rdia.gov.sa/`, `bawadir_id=rdia`)، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، و`_data/feeds.json` (لا يوجد أي feed لـ rdia)، إضافةً إلى السكربتات التي تلمس الموقع أو ملفاته: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، `probe_authorities.py`، و`bawadir_probe.py` (مجمّع مشترك). لم يُعدَّل أي سكربت أو بروفايل.

**جرد المصادر الحية والمستخدمة فعليًا:**

- **البروفايل الرسمي (`strategy=html-section`, `headers=[]`)** — أربعة مصادر على `rdia.gov.sa`:
  - `https://rdia.gov.sa/reports/guidelines-regulations/` → HTTP 200 `text/html` 81,611 bytes (المصدر الأساسي لصفحة «الأدلة الاسترشادية واللوائح»).
  - `https://rdia.gov.sa/en/reports/guidelines-regulations/` → HTTP 200 `text/html` 63,994 bytes (المرآة الإنجليزية).
  - `https://rdia.gov.sa/media-center/news/` → HTTP 200 `text/html` 88,478 bytes (قناة ثانوية للأخبار).
  - `https://rdia.gov.sa/sitemap.xml` → HTTP 200 `text/xml` 31,423 bytes، 78 مدخل `<loc>` لصفحات `/ar` و`/en` ولا يسرد PDFs.
- **ملفات PDF مكتشفة فقط (`discovered.circular_urls`)** — 7 روابط تحت `https://rdia.gov.sa/media/*.pdf` (كلها HTTP 206 `application/pdf` بطلب Range وتبدأ بـ `%PDF-1.3`/`%PDF-1.4`/`%PDF-1.7`) ولا يتضمنها `fetch_urls` ولا يجلبها أي سكربت (`.pdf` مستثنى في `inspect_websites.py`).
- **صفحة الإدراج والفحص:** `https://rdia.gov.sa/` → HTTP 200 `text/html` 102,869 bytes؛ `_data/inspection_state.json` يسجل صفحات مفحوصة: `/` و`/reports/guidelines-regulations/` و`/media-center/` (كلها 200). `probe_authorities.py` يجلب الصفحة الرئيسية مرة واحدة.
- **لا توجد** خلاصات RSS/Atom، ولا SharePoint `_api`، ولا `_next/data`، ولا Strapi API، ولا search proxy، ولا JSON API مستخدم. نموذج `POST /umbraco/surface/Report/SearchReports` مذكور في حدود البروفايل فقط وغير مستخدم (أعاد 400 في اختبار سابق). `_data/feeds.json` بلا rdia.
- **مجمّعات مشتركة:** `rdia` مدرج ضمن 78 جهة في قائمة `https://bawadir.io/en/regulators` كما يظهر في `_data/tos_profiles/bawadir.json`، و`bawadir_probe.py` يزور `/en/regulators/rdia?...` (HTTP 200 `text/html` 23,535 bytes، `data-pages="1"`، 0 عناصر لـ rdia في `_data/bawadir_window.json`). لا يوجد rdia في `_data/arbiter_items.json` ولا في `watch_indexes.py` (rufof). تُسجَّل بوادر كمسألة **GLOBAL/SHARED** ولا تحدد حكم rdia لأن للموقع مكشطة رسمية مباشرة.

## Robots.txt

`https://rdia.gov.sa/robots.txt` → HTTP 200 `text/plain` (69 bytes، TLS متحقق `ssl_verify_result=0` بلا `-k`):

```text
User-agent: *
Allow: /

Sitemap: https://www.rdia.gov.sa/sitemap.xml
```

- لا توجد أي قاعدة `Disallow` ولا `Crawl-delay`، ولا توجد قاعدة `User-agent` خاصة. وفق RFC 9309 (longest-match) تنطبق `User-agent: *` على `common.UA` (Chrome/122) وعلى طلبات البروفايل (`headers=[]`).
- **فحص كل مسار مستخدم:** `/`، `/reports/guidelines-regulations/`، `/en/reports/guidelines-regulations/`، `/media-center/news/`، `/media-center/`، `/sitemap.xml`، `/terms-and-conditions/`، `/privacy-policy/`، `/service-level-agreement/`، و`/media/*.pdf` (7 ملفات) — **لا يطابق أي منها أي `Disallow`** (لا يوجد Disallow أصلًا). لا يوجد مسار مستخدم محظور.
- `https://www.rdia.gov.sa/robots.txt` يعيد HTTP 200 وينتهي عند `https://rdia.gov.sa/`؛ نفس سياسة robots. `www.rdia.gov.sa/sitemap.xml` معلن في robots ويعيد التوجيه إلى النطاق الأساسي.
- **Crawl-delay:** لا يوجد (`null`). الطلبات الحية بـ UA المشترك: الصفحات الأربع 200، الصفحة الرئيسية 200، sitemap 200، وTLS يتحقق بلا `-k`.

## Terms of Service

صفحة الشروط الرسمية: `https://rdia.gov.sa/terms-and-conditions/` (HTTP 200 `text/html` 73,105 bytes) والنسخة الإنجليزية `https://rdia.gov.sa/en/terms-and-conditions/` (HTTP 200 58,590 bytes). الصفحة الرئيسية تربط إليها مع «سياسة الخصوصية» و«الوصول المفتوح». المرشح `https://my.gov.sa/ar/content/e-participation` أعاد HTTP 403 (4,980 bytes).

**بند حقوق الملكية (الشروط والأحكام):**

> «ما لم ينص على خلاف ذلك، لا يجوز بيع محتويات البوابة وموادها أو ترخيصها أو تأجيرها أو تعديلها أو نسخها أو استنساخها أو إعادة طبعها أو تحميلها أو الإعلان عنها أو نقلها أو توزيعها أو عرضها بصورة علنية أو تحريرها أو إنشاء أعمال مشتقة منها للجمهور أو لأغراض تجارية، دون الحصول على الموافقة الخطية المسبقة من إدارة بوابة الهيئة إلا للأغراض العلمية والبحثية ونشر الوعي المجانية فيجوز الاقتباس بشرط الإحالة إلى البوابة.»

> «يمنع منعاً باتاً أي تعديل لأي من محتويات البوابة.»

English (`/en/terms-and-conditions/`):

> "Unless stated otherwise, the portal’s contents and materials may not be sold, licensed, rented, modified, copied, reproduced, reprinted, uploaded, advertised, transmitted, distributed, publicly displayed, edited, and you may not create derivative works for the public or for commercial purposes without obtaining the prior written approval of the RDIA portal management, except for scientific and research purposes and spreading awareness free of charge, it is permissible to quote provided referral to the portal."

**بند القيود على الاستخدام:**

> «• استخدام أية وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لبوابة الهيئة.»
> «• القيام بأي إجراء يفرض حملاً غير معقول أو كبير أو بصورة غير مناسبة على البنية التحتية لبوابة الهيئة.»

- **لا يوجد بند يمنع الحصد الآلي أو الزحف أو البوتات أو data mining صراحةً**، ولا يوجد شرط API منفصل.
- **سياسة الخصوصية** (`https://rdia.gov.sa/privacy-policy/`، HTTP 200 65,456 bytes) و**اتفاقية مستوى الخدمة** (`https://rdia.gov.sa/service-level-agreement/`، HTTP 200 83,687 bytes) لا تتضمنان منعًا للحصد الآلي.
- صفحة **الوصول المفتوح** (`/programs/infrastructure/open-access2/`، HTTP 200 130,063 bytes) صفحة برنامج/سياسة وصول وليست شروط استخدام، وصفحة **زمالة الباحثين** صفحة برنامج كذلك.
- **تقييم المخاطر:** الاستعمال البحثي/التوثيقي غير التجاري مع الإحالة يبدو داخل استثناء «الأغراض العلمية والبحثية ونشر الوعي المجانية فيجوز الاقتباس بشرط الإحالة إلى البوابة»، لكن صياغة «الاقتباس» قد لا تغطي إعادة النشر الكامل للمحتوى/PDF، وبند «تحميلها» و«نسخها» و«توزيعها» يثير حذرًا بشأن تنزيل/إعادة استضافة الأصول كاملة، كما أن أي استعمال تجاري يتطلب موافقة خطية مسبقة. بند «الحمل غير المعقول» يستلزم إبقاء الوتيرة منخفضة.

## Findings

1. **Robots متسامح:** كل المسارات المستخدمة (صفحات HTML، sitemap، `/media/*.pdf`، الصفحة الرئيسية، الشروط) مسموحة في robots.txt بلا `Disallow` وبلا `Crawl-delay`.
2. **لا منع صريح للحصد الآلي في الشروط:** Terms of Use لا تذكر bots/scraping/crawling؛ القيود الأساسية هي منع الحمل غير المعقول ومنع اعتراض التشغيل وبند حقوق الملكية المرتبط بالاستعمال العام/التجاري مع استثناء البحث/الوعي بشرط الإحالة ومنع التعديل.
3. **لا إعادة نشر حالية لـ rdia:** لا يوجد أي سند `rdia` في `_data/circulars.json` أو `_data/manual_items.json` أو `_data/arbiter_items.json` أو `assets/`؛ ملفات PDF السبعة في `discovered.circular_urls` فقط ولا يجلبها أي سكربت. لذلك لا يوجد خرق فعلي الآن.
4. **لا endpoints داخلية:** لا SharePoint `_api` ولا `_next/data` ولا Strapi ولا search proxy ولا JSON API؛ `POST /umbraco/surface/Report/SearchReports` غير مستخدم.
5. **تحذير حقوق النشر عند الإضافة المستقبلية:** أي رفع كامل لـ PDF/HTML خاص بـ rdia إلى الأرشيف العلني (GitHub Pages) قد يتجاوز «الاقتباس بشرط الإحالة»؛ يلزم إسناد صريح، عدم تعديل، استخدام غير تجاري/بحثي، وتفضيل الربط الرسمي أو الحصول على إذن كتابي مسبق.
6. **User-Agent غير وصفي:** البروفايل لا يحدد UA، و`common.UA` متصفح Chrome/122 مزيف مع `BROWSER_HEADERS` متصفحية؛ لا يذكر t3meem.
7. **لا احترام برمجي لـ robots/Crawl-delay:** `common.fetch_page` لا يقرأ robots.txt ولا يطبق Crawl-delay/Retry-After؛ الامتثال الحالي ناتج عن تسامح robots.txt.
8. **TLS/WAF:** TLS يتحقق على rdia دون `-k` ولا يوجد WAF/CAPTCHA/تسجيل دخول/تجاوز، لكن `insecure_fallback=True` في `common.py` قد يسقط تلقائيًا إلى `curl -k` عند أي خطأ شهادة.
9. **سلوك خفيف:** 4 مصادر + حتى صفحتين داخليتين لكل فحص، كاش 900 ثانية، `retries=1`، timeout 20–35 ثانية، threads=12 على مستوى الجهات مع طلبات متسلسلة لكل جهة؛ لا تنزيل PDFs تلقائيًا ولا توقف مبكر عند 429/403.
10. **GLOBAL/SHARED — bawadir.io:** البند 8(b) في شروط bawadir.io يمنع «scrape, crawl, or use any robot or automated means to access the Service» بينما `bawadir_probe.py` يسحب bawadir.io آليًا لكل 78 جهة ومنها `rdia` (صفحة rdia حية HTTP 200 مع 0 نتائج؛ 0 عنصر rdia في اللقطة). تُسجَّل كمسألة مشتركة ولا تحدد حكم rdia.

## Verdict

**conditional** — لا مخالفة robots.txt ولا منع صريح للحصد الآلي في شروط RDIA، ولا إعادة نشر حالية لمحتوى rdia. لكن المخاطر قابلة للإدارة وتشمل: غموض بند حقوق الملكية (الاقتباس مقابل إعادة النشر الكامل)، وضرورة الإسناد وعدم التعديل، والسماح بالاستعمال البحثي/الوعي غير التجاري فقط، وبند منع الحمل غير المعقول، إضافةً إلى وكيل User-Agent مزيف وغياب فحص robots/Crawl-delay برمجيًا واحتمال سقوط TLS إلى `-k`، ومسألة GLOBAL/SHARED في مجمّع بوادر.

## Required changes / Mitigations

**تغييرات مطلوبة:** لا توجد تغييرات إلزامية عاجلة لوقف مخالفة فعلية (لذلك `required_changes=[]`)؛ الالتزام بالشروط يقتضي تطبيق الإجراءات الوقائية التالية قبل أرشفة أي إصدار مستقبلي.

**تحسينات وقائية:**

- تغيير `User-Agent` إلى وكيل وصفي مثل `t3meem-archive/1.0 (+contact)` بدل Chrome/122 المزيف.
- إضافة فحص برمجي لـ `robots.txt` وتطبيق RFC 9309 و`Crawl-delay` و`Retry-After` في `common.fetch_page`، مع التوقف عند 429/403.
- تقييد `insecure_fallback` أو تسجيل سبب استخدام `curl -k` لكل مضيف؛ على rdia لا حاجة إليه.
- عند إضافة تعميم/وثيقة rdia مستقبلًا: الإبقاء على رابط المصدر الرسمي وإسناد «هيئة تنمية البحث والتطوير والابتكار (RDIA)» وعدم تعديل النص؛ استخدام غير تجاري/بحثي/توثيقي؛ تفضيل الاقتباس والربط الرسمي بدل إعادة نشر PDF/HTML كامل إلى أن يُحصل على إذن كتابي مسبق أو يتضح نطاق الاستثناء.
- عدم استدعاء `POST /umbraco/surface/Report/SearchReports` أو أي endpoints داخلية غير معلنة.
- إبقاء الوتيرة منخفضة والكاش وعدم تنزيل PDFs تلقائيًا أثناء الفحص.
- **GLOBAL/SHARED:** إيقاف `bawadir_probe.py` أو الحصول على إذن من bawadir.io التزامًا بالبند 8(b) من شروطها.

## Evidence quotes

| URL | الاقتباس / الملاحظة |
|---|---|
| https://rdia.gov.sa/robots.txt | `User-agent: *` / `Allow: /` / `Sitemap: https://www.rdia.gov.sa/sitemap.xml` — HTTP 200 text/plain 69 bytes، بلا Disallow وبلا Crawl-delay. |
| https://rdia.gov.sa/terms-and-conditions/ | «ما لم ينص على خلاف ذلك، لا يجوز بيع محتويات البوابة وموادها أو ترخيصها أو تأجيرها أو تعديلها أو نسخها أو استنساخها أو إعادة طبعها أو تحميلها أو الإعلان عنها أو نقلها أو توزيعها أو عرضها بصورة علنية أو تحريرها أو إنشاء أعمال مشتقة منها للجمهور أو لأغراض تجارية، دون الحصول على الموافقة الخطية المسبقة من إدارة بوابة الهيئة إلا للأغراض العلمية والبحثية ونشر الوعي المجانية فيجوز الاقتباس بشرط الإحالة إلى البوابة.» و«يمنع منعاً باتاً أي تعديل لأي من محتويات البوابة.» — HTTP 200 73,105 bytes. |
| https://rdia.gov.sa/terms-and-conditions/ | «• القيام بأي إجراء يفرض حملاً غير معقول أو كبير أو بصورة غير مناسبة على البنية التحتية لبوابة الهيئة.» و«• استخدام أية وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لبوابة الهيئة.» — بند القيود على الاستخدام. |
| https://rdia.gov.sa/en/terms-and-conditions/ | "…may not be sold, licensed, rented, modified, copied, reproduced, reprinted, uploaded, advertised, transmitted, distributed, publicly displayed, edited… without obtaining the prior written approval… except for scientific and research purposes and spreading awareness free of charge, it is permissible to quote provided referral to the portal." — HTTP 200 58,590 bytes. |
| https://rdia.gov.sa/privacy-policy/ | HTTP 200 text/html 65,456 bytes؛ سياسة الخصوصية لا تتضمن منع الحصد الآلي. |
| https://rdia.gov.sa/service-level-agreement/ | HTTP 200 text/html 83,687 bytes؛ اتفاقية مستوى خدمة لا تتضمن منع الحصد الآلي. |
| https://rdia.gov.sa/programs/infrastructure/open-access2/ | HTTP 200 text/html 130,063 bytes؛ صفحة برنامج/سياسة وصول مفتوح وليست شروط استخدام. |
| https://my.gov.sa/ar/content/e-participation | HTTP 403 text/html 4,980 bytes؛ تعذّر جلب مرشح بيان المشاركة الإلكترونية. |
| https://rdia.gov.sa/reports/guidelines-regulations/ | HTTP 200 text/html 81,611 bytes؛ المصدر الأساسي للبروفايل؛ مسار مسموح في robots. |
| https://rdia.gov.sa/en/reports/guidelines-regulations/ | HTTP 200 text/html 63,994 bytes؛ المرآة الإنجليزية؛ مسار مسموح. |
| https://rdia.gov.sa/media-center/news/ | HTTP 200 text/html 88,478 bytes؛ صفحة الأخبار؛ مسار مسموح. |
| https://rdia.gov.sa/ | HTTP 200 text/html 102,869 bytes؛ الصفحة الرئيسية/listing وفيها روابط الشروط والخصوصية والوصول المفتوح. |
| https://rdia.gov.sa/sitemap.xml | HTTP 200 text/xml 31,423 bytes؛ 78 `<loc>` لصفحات `/ar` و`/en` فقط؛ لا PDFs. |
| https://rdia.gov.sa/media/2jsnisrp/innovation-district-blueprint-feb-2026.pdf | HTTP 206 `application/pdf` (Range 0-7) `%PDF-1.4`؛ و7 ملفات PDF مكتشفة كلها 206 `application/pdf` وغير مجلوبة تلقائيًا. |
| https://bawadir.io/en/terms | البند 8: "You agree not to: … (b) scrape, crawl, or use any robot or automated means to access the Service" — مخالفة GLOBAL/SHARED لـ bawadir_probe.py ولا تحدد حكم rdia. |
| https://bawadir.io/en/regulators/rdia?from=2026-09-21&to=2026-12-22&sort=newest | HTTP 200 text/html 23,535 bytes، `data-pages="1"`، 0 عنصر rdia في `_data/bawadir_window.json`. |

## Proof command

```sh
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id rdia
```
