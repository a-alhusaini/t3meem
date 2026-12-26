# ToS & robots audit — kacst (مدينة الملك عبدالعزيز للعلوم والتقنية / KACST)

- **id:** `kacst`
- **authority:** مدينة الملك عبدالعزيز للعلوم والتقنية (KACST)
- **listing:** https://kacst.gov.sa/
- **audited:** 2026-12-26
- **verdict:** **conditional** (robots allows every in-use path; ToS has no explicit anti-scraping ban but its copyright clause restricts commercial copying/redistribution to a citation-based research/awareness exception; spoofed UA + no programmatic robots/Crawl-delay + TLS `-k` fallback)

## Approach

راجعنا `_data/fetch_profiles/kacst.json`، `docs/fetch/kacst.md`، مدخل `kacst` في `_data/authorities.json` (`method=manual`, `bawadir_id=kacst`)، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، و`_data/feeds.json` (لا يوجد أي feed لـ kacst)، إضافةً إلى السكربتات التي تلمس الموقع أو ملفاته: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `probe_authorities.py`، `monitor.py`، `coverage_audit.py`، و`bawadir_probe.py` (مجمّع مشترك). لم يُعدَّل أي سكربت أو بروفايل.

**جرد المصادر الحية والمستخدمة فعليًا:**

- **البروفايل الرسمي (`strategy=json-api`, `headers=[]`)** — أربعة مصادر على `kacst.gov.sa`:
  - `https://kacst.gov.sa/assets/data/1/app_pages.json` → HTTP 200 `application/json` 3,512,432 bytes، 59 صفحة، منها `terms-and-conditions` (id=161169) و`privacy-policy` (id=161211) و`open-data` (id=161130) و`transport-platform` (id=161116).
  - `https://kacst.gov.sa/assets/data/1/news_events.json` → HTTP 200 `application/json` 1,153,412 bytes، 124 عنصرًا.
  - `https://kacst.gov.sa/assets/data/1/app_pages_routes.json` → HTTP 200 `application/json` 7,123 bytes، 59 مسارًا.
  - `https://kacst.gov.sa/sitemap.xml` → HTTP 200 `text/xml` 42,590 bytes، 83 مدخل `<loc>` لصفحات `/ar|/en/internal/*` و`techLicense`.
- **ملفات PDF مكتشفة فقط (`discovered.circular_urls`)** — 7 روابط تحت `https://kacst.gov.sa/docs/*.pdf` (كلها HTTP 206 `application/pdf` بطلب Range وتبدأ بـ `%PDF-1.6`/`%PDF-1.7`) ولا يتضمنها `fetch_urls` ولا يجلبها أي سكربت.
- **صفحة الإدراج** — `https://kacst.gov.sa/` → HTTP 200 `text/html` 1,725 bytes، قوقعة Angular SPA فيها `<app-root></app-root>` فقط. `probe_authorities.py` يجلبها مرة واحدة وتصنّفها `page-no-circ`.
- **لا توجد** خلاصات RSS/Atom، ولا SharePoint `_api`، ولا `_next/data`، ولا Strapi، ولا search proxy، ولا `/api/` (المسار `/api/` محظور أصلًا في robots.txt). `inspect_websites.py` مع البروفايل يجلب المصادر الأربعة فقط ولا يتابع روابط PDF (تُستبعد `.pdf` ولأن استخراج JSON لا ينتج روابط).
- **مجمّعات مشتركة:** `kacst` مدرج ضمن 78 جهة في `https://bawadir.io/en/regulators` و`bawadir_probe.py` يزور `/en/regulators/kacst?...` (HTTP 200 لكن 0 results و0 عنصر لـ kacst في `_data/bawadir_window.json`). لا يوجد kacst في `_data/arbiter_items.json` ولا في `watch_indexes.py` (rufof). تُسجَّل بوادر كمسألة **GLOBAL/SHARED** ولا تحدد حكم kacst.

## Robots.txt

`https://kacst.gov.sa/robots.txt` → HTTP 200 `text/plain` (304 bytes):

```text
User-agent: *

Disallow: /search-result
Disallow: /404
Disallow: /500
Disallow: /error
Disallow: /not-found
Disallow: /internal-server-error
Disallow: /admin/
Disallow: /cms/
Disallow: /login
Disallow: /auth/
Disallow: /api/
Disallow: /backend/

Sitemap: https://kacst.gov.sa/sitemap.xml
```

- لا توجد أي قاعدة `Allow` صريحة ولا `Crawl-delay`. وفق RFC 9309 (longest-match) تنطبق `User-agent: *` على `common.UA` (Chrome/122) وعلى ترويسات البروفايل الفارغة.
- **فحص كل مسار مستخدم:** `/` و`/assets/data/1/app_pages.json` و`/assets/data/1/news_events.json` و`/assets/data/1/app_pages_routes.json` و`/sitemap.xml` و`/docs/*.pdf` و`/ar/internal/terms-and-conditions` و`/ar/internal/privacy-policy` و`/ar/internal/open-data` — **لا يطابق أي منها أي `Disallow`** (الممنوع فقط البادئات أعلاه). لا يوجد مسار مستخدم محظور.
- **Crawl-delay:** لا يوجد (`null`).
- الطلبات الحية بـ UA المشترك: JSON/XML كلها 200 `application/json`/`text/xml`، الصفحة الرئيسية 200 `text/html` 1,725 bytes، صفحات HTML الداخلية 200 قوقعة SPA 1,725 bytes، وTLS يتحقق بنجاح دون `-k`.

## Terms of Service

صفحة الشروط الرسمية هي `https://kacst.gov.sa/ar/internal/terms-and-conditions` (والنسخة الإنجليزية `/en/internal/terms-and-conditions`) — HTTP 200 لكنها قوقعة SPA (1,725 bytes)؛ المحتوى الفعلي داخل `https://kacst.gov.sa/assets/data/1/app_pages.json` للصفحة `id=161169` (`internal_name=terms-and-conditions`).

**بند حقوق الملكية الفكرية — `articles_list[0].content_ar`:**

> «لا يجوز بيع محتوى الموقع وترخيصه وتأجيره وتعديله ونسخه وإعادة طبعه أو تحميلها أو الإعلان عنه و نقله وتوزيعه وعرضه بصورة علنية أو تحريره للأغراض التجارية، دون الحصول على الموافقة الخطية المسبقة من مسؤولي الموقع ويستثنى من ذلك الأغراض العلمية والبحثية، ونشر الوعي فيجوز الاقتباس بشرط الإحالة إلى الموقع. يمنع منعاً باتاً أي تعديل لمحتويات الموقع.»

English (`content_en`):

> "Content of the site cannot be sold, licensed, rented, modified, copied, reprinted, downloaded, advertised, transferred, distributed, publicly displayed, or edited for commercial purposes without prior written consent from site officials. Exceptions are made for scientific, research, and awareness purposes, with proper citation to the site. Modification of site content is strictly prohibited."

**قيود الاستخدام (`content_ar`):**

> «رفع أو تحميل الملفات التي تحتوي على البرمجيات والمواد والمعلومات غير المملوكة لك ولا يوجد ترخيصاً بشأنها. ... استخدام الوسائل أو البرامج أو الإجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لموقع المدينة.»

- **لا يوجد بند يمنع الحصد الآلي أو الزحف أو البوتات أو data mining صراحةً**، ولا يوجد شرط API منفصل.
- سياسة الخصوصية (`id=161211`، آخر تحديث 10/02/2025) لا تتضمن منعًا للحصد الآلي.
- صفحة البيانات المفتوحة (`id=161130`) تصف «بيانات إحصائية غير ربحية متاحة لجميع زوّار ومستخدمي البوابة الإلكترونية لـ "كاكست"» و«المبدأ السادس: بدون مقابل مالي» و«ترخيص البيانات المفتوحة في المملكة»؛ لا تحظر القراءة الآلية.
- **تقييم المخاطر:** الاستعمال البحثي/التوثيقي غير التجاري مع الإحالة إلى الموقع يبدو داخل الاستثناء («الأغراض العلمية والبحثية، ونشر الوعي فيجوز الاقتباس بشرط الإحالة إلى الموقع»)، لكن صياغة «الاقتباس» قد لا تغطي إعادة النشر الكامل للمحتوى/PDF، وبند «تحميل الملفات ... غير المملوكة لك» يثير حذرًا بشأن تنزيل/إعادة استضافة الأصول كاملة.

## Findings

1. **Robots متسامح:** كل المسارات المستخدمة (JSON الثابتة، sitemap، /docs/*.pdf، الصفحة الرئيسية) مسموحة في robots.txt بلا `Crawl-delay`.
2. **لا منع صريح للحصد الآلي في الشروط:** Terms of Use لا تذكر bots/scraping/crawling؛ القيد الأساسي هو بند حقوق الملكية الفكرية المرتبط بالاستعمال التجاري، مع استثناء البحث/الوعي بشرط الإحالة ومنع التعديل.
3. **لا إعادة نشر حالية لـ KACST:** لا يوجد أي سند `kacst` في `_data/circulars.json` أو `_data/manual_items.json` ولا أصول KACST في `assets/`؛ ملفات PDF السبعة في `discovered.circular_urls` فقط ولا يجلبها أي سكربت. لذلك لا يوجد خرق فعلي الآن.
4. **تحذير حقوق النشر عند الإضافة المستقبلية:** أي رفع كامل لـ PDF/HTML خاص بـ KACST إلى الأرشيف العلني (GitHub Pages) قد يتجاوز «الاقتباس بشرط الإحالة»؛ يلزم إسناد صريح، عدم تعديل، استخدام غير تجاري، وتفضيل الربط الرسمي أو الحصول على إذن كتابي مسبق.
5. **User-Agent غير وصفي:** البروفايل لا يحدد UA، و`common.UA` متصفح Chrome/122 مزيف مع `BROWSER_HEADERS` متصفحية؛ لا يذكر t3meem.
6. **لا احترام برمجي لـ robots/Crawl-delay:** `common.fetch_page` لا يقرأ robots.txt ولا يطبق Crawl-delay/Retry-After؛ الامتثال حالي صدفةً.
7. **TLS/WAF:** TLS يتحقق على kacst دون `-k` ولا يوجد WAF/CAPTCHA/تسجيل دخول/تجاوز، لكن `insecure_fallback=True` في `common.py` قد يسقط تلقائيًا إلى `curl -k` عند أي خطأ شهادة.
8. **سلوك خفيف:** 4 ملفات لكل دورة، كاش 900 ثانية، `retries=1`، timeout 20–35 ثانية، threads=12 على مستوى الجهات مع طلبات متسلسلة لكل جهة؛ `probe_authorities` يجلب الصفحة الرئيسية مرة واحدة؛ لا تنزيل PDFs تلقائيًا.
9. **GLOBAL/SHARED — bawadir.io:** البند 8(b) في شروط bawadir.io يمنع «scrape, crawl, or use any robot or automated means to access the Service» بينما `bawadir_probe.py` يسحب bawadir.io آليًا لكل 78 جهة ومنها `kacst` (صفحة kacst حية HTTP 200 مع 0 نتائج؛ 0 عنصر kacst في اللقطة). تُسجَّل كمسألة مشتركة ولا تحدد حكم kacst لأن له مكشطة رسمية مباشرة.

## Verdict

**conditional** — لا مخالفة robots.txt ولا منع صريح للحصد الآلي في شروط KACST، ولا إعادة نشر حالية لمحتوى kacst. لكن المخاطر قابلة للإدارة وتشمل: غموض بند حقوق الملكية (الاقتباس مقابل إعادة النشر الكامل)، وضرورة الإسناد وعدم التعديل، والسماح باستعمال بحثي/وعي غير تجاري فقط، إضافةً إلى وكيل User-Agent مزيف وغياب فحص robots/Crawl-delay برمجيًا واحتمال سقوط TLS إلى `-k`.

## Required changes / Mitigations

**تغييرات مطلوبة:** لا توجد تغييرات إلزامية عاجلة لوقف مخالفة فعلية (لذلك `required_changes=[]`)؛ الالتزام بالشروط يقتضي تطبيق الإجراءات الوقائية التالية قبل أرشفة أي إصدار مستقبلي.

**تحسينات وقائية:**

- تغيير `User-Agent` إلى وكيل وصفي مثل `t3meem-archive/1.0 (+contact)` بدل Chrome/122 المزيف.
- إضافة فحص برمجي لـ `robots.txt` وتطبيق RFC 9309 و`Crawl-delay` و`Retry-After` في `common.fetch_page`، مع التوقف عند 429/403.
- تقييد `insecure_fallback` أو تسجيل سبب استخدام `curl -k` لكل مضيف؛ على kacst لا حاجة إليه.
- عند إضافة تعميم KACST مستقبلًا: الإبقاء على رابط المصدر الرسمي وإسناد الجهة وعدم تعديل النص؛ استخدام غير تجاري/بحثي/توثيقي؛ تفضيل الاقتباس والربط الرسمي بدل إعادة نشر PDF/HTML كامل إلى أن يُحصل على إذن كتابي مسبق أو يتضح نطاق الاستثناء.
- عدم استدعاء المسارات المحظورة (`/api/`, `/backend/`, `/cms/`, `/admin/`, `/auth/`, `/login`, `/search-result`) وعدم استخدام endpoints داخلية.
- إبقاء الوتيرة منخفضة والكاش وعدم تنزيل PDFs تلقائيًا أثناء الفحص.
- **GLOBAL/SHARED:** إيقاف `bawadir_probe.py` أو الحصول على إذن من bawadir.io التزامًا بالبند 8(b) من شروطها.

## Evidence quotes

| URL | الاقتباس / الملاحظة |
|---|---|
| https://kacst.gov.sa/robots.txt | `User-agent: *` … `Disallow: /api/` `Disallow: /backend/` … `Sitemap: https://kacst.gov.sa/sitemap.xml` — HTTP 200 text/plain 304 bytes، بلا Crawl-delay. |
| https://kacst.gov.sa/assets/data/1/app_pages.json | «لا يجوز بيع محتوى الموقع وترخيصه وتأجيره وتعديله ونسخه وإعادة طبعه أو تحميلها أو الإعلان عنه و نقله وتوزيعه وعرضه بصورة علنية أو تحريره للأغراض التجارية، دون الحصول على الموافقة الخطية المسبقة من مسؤولي الموقع ويستثنى من ذلك الأغراض العلمية والبحثية، ونشر الوعي فيجوز الاقتباس بشرط الإحالة إلى الموقع. يمنع منعاً باتاً أي تعديل لمحتويات الموقع.» — صفحة شروط الاستخدام id=161169. |
| https://kacst.gov.sa/assets/data/1/app_pages.json | "Content of the site cannot be sold, licensed, rented, modified, copied, reprinted, downloaded, advertised, transferred, distributed, publicly displayed, or edited for commercial purposes without prior written consent from site officials. Exceptions are made for scientific, research, and awareness purposes, with proper citation to the site. Modification of site content is strictly prohibited." |
| https://kacst.gov.sa/assets/data/1/app_pages.json | «رفع أو تحميل الملفات التي تحتوي على البرمجيات والمواد والمعلومات غير المملوكة لك ولا يوجد ترخيصاً بشأنها.» و«استخدام الوسائل أو البرامج أو الإجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لموقع المدينة.» — قيود الاستخدام. |
| https://kacst.gov.sa/sitemap.xml | HTTP 200 text/xml 42,590 bytes، 83 مدخل `<loc>` لصفحات داخلية فقط؛ لا PDFs. |
| https://kacst.gov.sa/ | HTTP 200 text/html 1,725 bytes — `<app-root></app-root>` قوقعة SPA. |
| https://kacst.gov.sa/docs/KACST_Regulations.pdf | HTTP 206 `application/pdf` `%PDF-1.6`؛ ملفات `/docs/*.pdf` السبعة مكتشفة فقط وغير مجلوبة في `fetch_urls`. |
| https://bawadir.io/en/terms | "You agree not to: … (b) scrape, crawl, or use any robot or automated means to access the Service" — HTTP 200 HTML 23,919 bytes؛ مخالفة GLOBAL/SHARED لـ bawadir_probe.py ولا تحدد حكم kacst. |
| https://bawadir.io/robots.txt | `User-agent: *` / `Allow: /` مع `Disallow: /api/` و`/en/browse?`؛ مسار `/en/regulators/kacst?...` مسموح في robots. |
| https://kacst.gov.sa/ar/internal/terms-and-conditions | HTTP 200 text/html 1,725 bytes (SPA shell)؛ المحتوى من `app_pages.json` id=161169. |

## Proof command

```sh
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id kacst
```
