# ToS & robots audit — nhic (المركز الوطني للتأمين الصحي / NHIC)

- **id:** `nhic`
- **authority:** المركز الوطني للتأمين الصحي (NHIC)
- **listing:** https://www.cnhi.gov.sa/ar/
- **audited:** 2026-12-26
- **verdict:** **conditional** (robots allows all in-use profile paths but declares Crawl-Delay 10s that no script enforces; no Terms of Use page, only a Privacy Policy limiting the site to personal use with all rights reserved; spoofed UA, TLS `-k` fallback, and a robots-disallowed discovery endpoint documented but not called by scripts)

## Approach

راجعنا `_data/fetch_profiles/nhic.json`، `docs/fetch/nhic.md`، مدخل `nhic` في `_data/authorities.json` (`method=manual`, `bawadir_id=nhic`)، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، و`_data/feeds.json` (لا يوجد أي feed لـ nhic)، إضافةً إلى السكربتات التي تلمس الموقع أو ملفاته: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، و`bawadir_probe.py` (مجمّع مشترك). لم يُعدَّل أي سكربت أو بروفايل أو ملف بيانات.

**جرد المصادر الحية والمستخدمة فعليًا (تحقق حي 2026-12-26):**

- **البروفايل الرسمي (`strategy=html-section`, `headers=[]`)** — المضيف الوحيد `www.cnhi.gov.sa`:
  - `https://www.cnhi.gov.sa/ar/` → HTTP 302 إلى `https://www.cnhi.gov.sa/ar/Pages/default.aspx` → HTTP 200 `text/html` 418,521 bytes (صفحة الإدراج).
  - `https://www.cnhi.gov.sa/ar/Pages/Policies-And-Regulations.aspx` → HTTP 200 `text/html` 178,351 bytes (قسم الأنظمة والتشريعات، بطاقتا `shared-card--regulation` وروابط PDF مباشرة).
  - `https://www.cnhi.gov.sa/ar/mediacenter/news/Pages/default.aspx` → HTTP 200 `text/html` 186,725 bytes (الأخبار/الإعلانات، 14 عنصرًا).
- **روابط مكتشفة فقط (`discovered.circular_urls`، لا يجلبها أي سكربت):**
  - `https://www.cnhi.gov.sa/RegulationsLegislation/RegulationsLegislation-File1.pdf` → HTTP 200 `application/pdf` 566,427 bytes (`%PDF-1.7`).
  - `https://www.cnhi.gov.sa/RegulationsLegislation/RegulationsLegislation-File2.pdf` → HTTP 200 `application/pdf` 401,783 bytes.
  - `https://www.cnhi.gov.sa/Documents/ummalqura_pdf-20260319-1.pdf` → HTTP 200 `application/pdf` 369,431 bytes.
  - صفحات التفاصيل `/ar/mediacenter/news/Pages/News8.aspx` و`News12.aspx` و`News14.aspx` → HTTP 200 `text/html` ~166–170KB.
- **واجهات مفحوصة وغير مستخدمة:** `/ar/_api/web/lists` يعيد HTTP 200 لكنه يحوّل إلى الصفحة الرئيسية HTML لا JSON؛ `/_layouts/15/RssGenerator.aspx` غير صالح؛ `sitemap.xml` → HTTP 200 `text/xml` 357 bytes فهرس إلى `sitemap0.xml` و`sitemap_mobile0.xml` وكلاهما يحوّل إلى الرئيسية (لا sitemap فعّال)؛ `/_layouts/15/External/CNHI.ashx?listname=Menu|SubMenu&viewname=Public` → HTTP 200 `application/json` (2,058/3,216 bytes) لكنه تحت `/_layouts/` المحظور في robots ولا يستدعيه أي سكربت. لا RSS/Atom، ولا SharePoint `_api` مستخدم، ولا `_next/data`، ولا Strapi، ولا search proxy.
- **مجمّعات مشتركة:** `nhic` مدرج في `_data/authorities.json` بـ `bawadir_id=nhic`، ويظهر فعلًا في تغطية بوادر: عنصر واحد في `_data/bawadir_window.json` (`nhic-3830636c515d`، مستبعد في `docs/COVERAGE.md`)، والصفحة الحية `https://bawadir.io/en/regulators/nhic?...` تعرض عنصرين (`nhic-3830636c515d`, `nhic-862d529c4382`) مع `data-pages="1"`. لا يوجد nhic في `arbiter_items.json` أو `feeds.json` أو `watch_indexes.py`/rufof. تُسجَّل مخالفة شروط بوادر كمسألة **GLOBAL/SHARED** ولا تحدد حكم nhic.

## Robots.txt

`https://www.cnhi.gov.sa/robots.txt` → HTTP 200 `text/plain` 154 bytes (TLS يتحقق دون `-k`):

```text
User-agent: *

Disallow: /_layouts/
Disallow: /_vti_bin/
Disallow: /_catalogs/
Crawl-Delay: 10


Sitemap: https://www.cnhi.gov.sa:443/sitemap.xml
```

- وفق RFC 9309 (longest-match) تنطبق `User-agent: *` على `common.UA` (Chrome/122 المزيف) وعلى أي وكيل وصفي؛ لا توجد مجموعة أخرى ولا قاعدة `Allow` أطول.
- **فحص كل مسار مستخدم:** `/ar/` (→ `/ar/Pages/default.aspx`)، `/ar/Pages/Policies-And-Regulations.aspx`، `/ar/mediacenter/news/Pages/default.aspx`، `/ar/mediacenter/news/Pages/News8.aspx` و`News12.aspx` و`News14.aspx`، `/RegulationsLegislation/RegulationsLegislation-File1.pdf` و`File2.pdf`، `/Documents/ummalqura_pdf-20260319-1.pdf`، و`/sitemap.xml` — **لا يطابق أي منها `Disallow`** (الممنوع فقط بادئات `/_layouts/` و`/_vti_bin/` و`/_catalogs/`). لا مسار مستخدم محظور في `fetch_urls`.
- **استثناء مهم:** واجهة الاستكشاف الموثقة `/_layouts/15/External/CNHI.ashx` **Disallowed** لأنها تحت `/_layouts/`؛ لا يستدعيها أي سكربت حاليًا لكن البروفايل/الدليل يذكرانها كطريقة اكتشاف تاريخية فيجب إزالة الاعتماد عليها.
- **Crawl-delay:** `10` ثوانٍ معلنة في robots.txt؛ `common.fetch_page` لا يقرأ robots.txt ولا يطبّق `Crawl-Delay` برمجيًا (ولا `Retry-After`).

## Terms of Service

**لا توجد صفحة «شروط الاستخدام» أو «الأحكام والشروط» أو «إخلاء مسؤولية» أو «سياسة الاستخدام» منشورة:**
`/ar/Pages/Terms.aspx`، `/ar/Pages/terms.aspx`، `/ar/Pages/TermsAndConditions.aspx`، `/ar/Pages/UsagePolicy.aspx`، `/ar/Pages/Disclaimer.aspx`، `/ar/Pages/Copyright.aspx`، `/ar/Pages/TermsOfUse.aspx` كلها HTTP 404 (بأحجام ~695–708 bytes)؛ أما `/en/Pages/terms.aspx` و`TermsAndConditions.aspx` و`TermsOfUse.aspx` فتحوّل إلى الصفحة الرئيسية `/ar/Pages/default.aspx` (HTTP 200) وليست شروطًا.

**الصفحة الرسمية الوحيدة ذات الصلة: «سياسة الخصوصية»**
`https://www.cnhi.gov.sa/ar/Pages/privacy.aspx` (HTTP 200 HTML 263,275 bytes) و`https://www.cnhi.gov.sa/en/Pages/privacy.aspx` (HTTP 200 HTML 218,434 bytes). لا ترد فيها عبارة تحظر scraping/crawling/bots/data mining أو تمنع الوصول الآلي صراحةً.

**الاقتباس الحرفي — «خامساً: إخلاء المسؤولية» (عربي):**

> «يقدم المركز موقعه وخدماته للاستخدام الشخصي. يعني الوصول إلى هذه الخدمات واستخدامها الموافقة غير المشروطة على سياسة الخصوصية. لا يتحمل المركز المسؤولية عن أي أضرار مباشرة أو غير مباشرة أو عرضية أو تبعية ناتجة عن استخدام الموقع أو منصاته وتطبيقاته أو عدم القدرة على استخدامها.»

**النسخة الإنجليزية — “Fifth: Disclaimer”:**

> “CNHI provides its website and services for personal use. Accessing and using these services implies unconditional agreement to the Privacy Policy. CNHI is not liable for any direct, indirect, incidental, or consequential damages resulting from the use or inability to use the website or its platforms and applications.”

**التذييل في كل الصفحات:**

> «جميع الحقوق محفوظة - مركز التأمين الصحي الوطني © 2026» / “All Rights Reserved - Center For National Insurance © 2026”.

**صفحة البيانات المفتوحة** `https://www.cnhi.gov.sa/ar/Pages/OpenData.aspx` (HTTP 200 HTML 181,927 bytes):

> «البيانات المفتوحة هي بيانات يمكن لأي شخص استخدامها بحرية دون قيود تقنية أو مالية أو قانونية. كما يمكن إعادة استخدامها وإعادة توزيعها وفقاً لمتطلبات رخصة البيانات المفتوحة التي تُنشر بموجبها ( رخصة البيانات المفتوحة ).»

وهي تشير إلى مجموعات منصة البيانات الوطنية المفتوحة ولا تمنح ترخيصًا مفتوحًا لصفحات/PDF الموقع.

**صفحة حرية المعلومات** `https://www.cnhi.gov.sa/ar/Pages/FOIA.aspx` (HTTP 200 HTML 178,604 bytes) تنظم طلبات الوصول إلى المعلومات العامة ولا تتضمن منعًا للحصد الآلي.

**تقييم الشروط:** لا منع صريح للزحف/الحصد الآلي؛ لكن «الاستخدام الشخصي» و«جميع الحقوق محفوظة © 2026» وغياب شروط استخدام مكتوبة يجعلان إعادة النشر الكامل للمحتوى/PDF مستقبلاً محفوفة بمخاطر حقوق النشر، ويستحسن الاكتفاء بالربط الرسمي والإسناد وعدم التعديل إلى أن يتضح الإذن.

## Findings

1. **Robots متسامح للمسارات المستخدمة مع Crawl-Delay 10s:** كل مسارات البروفايل/pages/PDFs/sitemap مسموحة؛ `/_layouts/15/External/CNHI.ashx` محظور لكنه غير مستدعى من السكربتات.
2. **لا صفحة شروط استخدام:** كل مسارات Terms/Disclaimer/Usage/Copyright 404؛ سياسة الخصوصية الوحيدة لا تحظر الحصد الآلي لكنها تقيد الموقع بالاستخدام الشخصي مع «جميع الحقوق محفوظة © 2026».
3. **البيانات المفتوحة ليست ترخيصًا لتعاميم الموقع:** نصوص رخصة البيانات المفتوحة تخص منصة البيانات الوطنية المفتوحة ولا تشمل صفحات/PDF التعاميم.
4. **لا إعادة نشر حالية لـ NHIC:** لا يوجد أي سند/ملف nhic في `_data/circulars.json` أو `manual_items.json` أو `arbiter_items.json` أو `feeds.json` أو `watch_state.json`، ولا مجلد `assets/` في المستودع؛ `sweep_log` لـ nhic فيه `found=[]`. ملفات PDF الثلاثة في `discovered.circular_urls` فقط ولا يجلبها أي سكربت.
5. **مخاطر مستقبلية لحقوق النشر:** أي إضافة مستقبلية تربط PDF/HTML كاملًا في مستودع عام يجب أن تراعي «الاستخدام الشخصي» و«جميع الحقوق محفوظة © 2026»؛ الأفضل link-only + إسناد + عدم تعديل أو الحصول على إذن.
6. **User-Agent مزيف وترويسات متصفح:** `common.UA` = Chrome/122 على Windows مع `BROWSER_HEADERS` متصفحية؛ لا يذكر t3meem ولا جهة اتصال.
7. **لا احترام برمجي لـ robots/Crawl-Delay:** `common.fetch_page` لا يقرأ robots.txt ولا يطبق `Crawl-Delay: 10` أو `Retry-After`؛ الامتثال الحالي ناتج عن صلاحية المسارات فقط.
8. **TLS/WAF:** TLS يتحقق على `www.cnhi.gov.sa` دون `-k` (`tls_insecure=false`)، ولا CAPTCHA/تسجيل دخول/paywall/تجاوز WAF؛ لكن `insecure_fallback=True` في `common.py` قد يسقط تلقائيًا إلى `curl -k` عند أي خطأ شهادة.
9. **وتيرة مهذبة حاليًا:** مصدرا البروفايل فقط لكل دورة `inspect_websites.py`، كاش 900 ثانية، `retries=1`، timeout 20–35 ثانية، `ThreadPoolExecutor(12)` على مستوى الجهات مع طلبات متسلسلة لكل جهة، ولا تنزيل PDFs أثناء الفحص؛ `probe_authorities.py` يجلب `/ar/` مرة واحدة، و`coverage_audit.py` محلي بلا جلب nhic.
10. **GLOBAL/SHARED — bawadir.io:** `bawadir_probe.py` يسحب bawadir.io آليًا ضمن 78 جهة منها nhic، والبند 8(b) من شروط bawadir.io يمنع «scrape, crawl, or use any robot or automated means to access the Service» (و8(a) يمنع النسخ/إعادة النشر/التوزيع خارج الاستخدام الداخلي). nhic يظهر في `_data/bawadir_window.json` (عنصر واحد) وفي الصفحة الحية (عنصران). تُسجَّل كمسألة مشتركة لا تحدد حكم nhic لوجود بروفايل رسمي مباشر.

## Verdict

**conditional** — لا يوجد مسار في `fetch_urls` محظور في robots.txt ولا منع صريح للحصد الآلي في السياسة المنشورة، ولا إعادة نشر حالية لمحتوى NHIC. لكن المخاطر الموجودة قابلة للإدارة وتشمل: غياب شروط استخدام منشورة مع بند «الاستخدام الشخصي» و«جميع الحقوق محفوظة © 2026» (تحذير حقوق نشر لأي إعادة استضافة مستقبلية)، عدم احترام `Crawl-Delay: 10` برمجيًا، `User-Agent` مزيف، `insecure_fallback` إلى `curl -k` رغم سلامة TLS، وتوثيق endpoint استكشاف محظور (`CNHI.ashx` تحت `/_layouts/`) وإن لم يستدعه أي سكربت.

## Required changes / Mitigations

**تغييرات مطلوبة:**

- عدم استدعاء `/_layouts/15/External/CNHI.ashx` آليًا أو توثيقه كطريقة استكشاف لأنه محظور بـ `Disallow: /_layouts/` في robots.txt؛ الاكتفاء بالروابط الرسمية المعلنة.
- تطبيق قراءة robots.txt وفق RFC 9309 واحترام `Crawl-Delay: 10` (و`Retry-After`/التوقف عند 429/403) برمجيًا في `common.fetch_page` قبل جلب `www.cnhi.gov.sa`.
- استبدال `common.UA` المزيف (Chrome/122) بوكيل وصفي مثل `t3meem-archive/1.0 (+contact/URL)` وإزالة ترويسات محاكاة المتصفح غير الضرورية.
- تعطيل/تقييد `insecure_fallback` (`curl -k`) لمضيف `www.cnhi.gov.sa` لأنه يتحقق دون `-k`.
- إبقاء محتوى NHIC المستقبلي link-only أو مقتبسًا مع الإسناد ورابط المصدر الرسمي وعدم التعديل؛ عدم إعادة استضافة PDF/HTML كامل علنًا دون إذن كتابي أو توضيح احترامًا لـ«الاستخدام الشخصي» و«جميع الحقوق محفوظة © 2026».

**تحسينات وقائية:**

- الإبقاء على جلب صفحتي الأنظمة والتشريعات والأخبار الرسميتين فقط (ولا PDFs) في الفحص الدوري، مع الكاش/الوتيرة المنخفضة الحالية وإضافة فاصل 10 ثوانٍ لكل مضيف.
- عدم استدعاء SharePoint `_api` أو `RssGenerator` أو أي endpoint غير معلن.
- **GLOBAL/SHARED:** إيقاف `bawadir_probe.py` أو الحصول على إذن كتابي من bawadir.io التزامًا بالبند 8(b) من شروطها؛ يُعالج في تدقيق bawadir ولا يغيّر حكم nhic.

## Evidence quotes

| URL | الاقتباس / الملاحظة |
|---|---|
| https://www.cnhi.gov.sa/robots.txt | `User-agent: *` … `Disallow: /_layouts/` `Disallow: /_vti_bin/` `Disallow: /_catalogs/` `Crawl-Delay: 10` `Sitemap: https://www.cnhi.gov.sa:443/sitemap.xml` — HTTP 200 text/plain 154 bytes؛ مسارات البروفايل مسموحة و`CNHI.ashx` محظور. |
| https://www.cnhi.gov.sa/ar/Pages/privacy.aspx | «يقدم المركز موقعه وخدماته للاستخدام الشخصي. يعني الوصول إلى هذه الخدمات واستخدامها الموافقة غير المشروطة على سياسة الخصوصية. لا يتحمل المركز المسؤولية عن أي أضرار مباشرة أو غير مباشرة أو عرضية أو تبعية ناتجة عن استخدام الموقع…» — HTTP 200 HTML 263,275 bytes. |
| https://www.cnhi.gov.sa/en/Pages/privacy.aspx | “CNHI provides its website and services for personal use. Accessing and using these services implies unconditional agreement to the Privacy Policy. CNHI is not liable…” — HTTP 200 HTML 218,434 bytes؛ والتذييل “All Rights Reserved - Center For National Insurance © 2026”. |
| https://www.cnhi.gov.sa/ar/Pages/OpenData.aspx | «البيانات المفتوحة هي بيانات يمكن لأي شخص استخدامها بحرية دون قيود تقنية أو مالية أو قانونية… يمكن إعادة استخدامها وإعادة توزيعها وفقاً لمتطلبات رخصة البيانات المفتوحة» — HTTP 200 HTML 181,927 bytes؛ تخص منصة البيانات الوطنية المفتوحة. |
| https://www.cnhi.gov.sa/ar/Pages/Terms.aspx | `HTTP 404 text/html 695 bytes` — وباقي مسارات Terms/Disclaimer/Usage/Copyright 404؛ `/en/Pages/terms.aspx` يحوّل للصفحة الرئيسية. |
| https://www.cnhi.gov.sa/ar/Pages/Policies-And-Regulations.aspx | HTTP 200 HTML 178,351 bytes — أحد مصدري `fetch_urls`، يعرض بطاقتي اللوائح وروابط PDF. |
| https://www.cnhi.gov.sa/ar/mediacenter/news/Pages/default.aspx | HTTP 200 HTML 186,725 bytes — مصدر `fetch_urls` الثاني (14 خبرًا/إعلانًا). |
| https://www.cnhi.gov.sa/RegulationsLegislation/RegulationsLegislation-File1.pdf | `%PDF-1.7` — HTTP 200 application/pdf 566,427 bytes؛ مع `File2.pdf` (401,783) و`/Documents/ummalqura_pdf-20260319-1.pdf` (369,431) مدرجة في `discovered` فقط ولا يجلبها أي سكربت. |
| https://www.cnhi.gov.sa/_layouts/15/External/CNHI.ashx?listname=Menu&viewname=Public | HTTP 200 application/json 2,058 bytes — موثق للاستكشاف لكنه تحت `Disallow: /_layouts/` وغير مستدعى من أي سكربت. |
| https://www.cnhi.gov.sa/sitemap.xml | `<sitemapindex>` يشير إلى `sitemap0.xml` و`sitemap_mobile0.xml` وكلاهما يحوّل إلى الصفحة الرئيسية — HTTP 200 text/xml 357 bytes؛ لا sitemap فعّال. |
| https://bawadir.io/en/terms | “You agree not to: … (b) scrape, crawl, or use any robot or automated means to access the Service” — HTTP 200 HTML 23,919 bytes؛ مخالفة GLOBAL/SHARED لـ bawadir_probe.py، وnhic في اللقطة (`nhic-3830636c515d`) والصفحة الحية (عنصران). |
| https://bawadir.io/robots.txt | `User-agent: *` / `Allow: /` مع Disallow لـ `/api/` و`/en/browse?` — HTTP 200 text/plain 4,099 bytes؛ `/en/regulators/nhic?...` مسموح في robots. |

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id nhic
```
