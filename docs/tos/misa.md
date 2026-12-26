# ToS & robots audit — misa (وزارة الاستثمار)

- **id:** `misa`
- **authority:** وزارة الاستثمار
- **listing:** https://misa.gov.sa/circulars/
- **audited:** 2026-12-26
- **verdict:** **conditional** — robots.txt يسمح بكل المسارات المستخدمة (Crawl-delay: 30)، لكن السكربتات لا تفحص robots ولا تفرض Crawl-delay وتستخدم User-Agent غير وصفي، والشروط الرسمية تقيد الاستخدام الشخصي والنسخ/إعادة النشر العلني أو التجاري دون موافقة خطية مسبقة. الأرشيف لا يعيد استضافة أي محتوى من misa.gov.sa حاليًا.

## Approach

راجعنا `_data/fetch_profiles/misa.json`، `docs/fetch/misa.md`، مدخل `misa` في `_data/authorities.json` (`method: manual` و`notes: تعاميم المستثمرين والتراخيص`)، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، `_data/feeds.json`، `_data/authority_probe.json`، `_data/inspection_state.json`، `_data/sweep_log.json`، `_data/coverage.json`، `_data/coverage_summary.json`، `_data/circulars.json`، `_data/manual_items.json`، `_data/arbiter_items.json`، `_data/bawadir_window.json`، و`_data/watch_state.json`. وفُحصت السكربتات: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، `harvest_feeds.py`، `probe_authorities.py`، و`auto_ingest.py` (للتأكد من عدم وجود تنزيل آلي لـ misa). أُجري التحقق الحي عبر `curl` وPython، وشمل `robots.txt` والصفحات والـPDFs والخلاصات والـsitemap وWP REST وحالة TLS واختبار User-Agent. لم يُعدَّل أي سكربت أو بروفايل أو ملف بيانات.

**جرد كل الروابط والـendpoints الحية المستخدمة/المختبرة (المضيف الوحيد: `misa.gov.sa`):**

- **`_data/fetch_profiles/misa.json` — `fetch_urls`:**
  - `https://misa.gov.sa/circulars/` (`kind: section`) — HTTP 200 `text/html`؛ مع `-A Mozilla/5.0` الحجم 158,197 bytes؛ عبر `common.fetch_page` يعيد 200 بعد تحويل إلى `https://misa.gov.sa/ar/circulars/` (158,589 bytes) مع ترويسة البروفايل + `BROWSER_HEADERS`.
  - `https://misa.gov.sa/ar/circulars/` (`kind: section`) — HTTP 200 `text/html`، 161,443 bytes (curl) / 158,589 bytes عبر `common.fetch_page`؛ يعرض نفس الملفين بروابط عربية.
- **روابط PDF في `discovered.circular_urls` (موثقة في البروفايل/الوثيقة، لا يجلبها `_profile_sources` تلقائيًا):**
  - `https://misa.gov.sa/app/uploads/2026/01/5198.pdf` — HTTP 200 `application/pdf`، 213,799 bytes («Circulars» / «التعاميم»).
  - `https://misa.gov.sa/app/uploads/2026/01/%D8%AF%D9%84%D9%8A%D9%84-%D8%AA%D8%B7%D8%A8%D9%8A%D9%82-%D8%A7%D9%84%D8%A7%D9%84%D8%AA%D8%B2%D8%A7%D9%85-%D8%A8%D8%A7%D9%84%D8%B9%D9%82%D9%88%D8%A8%D8%A7%D8%AA-%D8%A7%D9%84%D9%85%D8%A7%D9%84%D9%8A%D8%A9-%D8%A7%D9%84%D9%85%D8%B3%D8%AA%D9%87%D8%AF%D9%81%D8%A9-%D8%A7%D9%84%D8%A3%D9%85%D9%85%D9%8A%D8%A9-%D9%88%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9-%D8%B0%D8%A7%D8%AA-%D8%A7%D9%84%D8%B5%D9%84%D8%A9-%D8%A8%D8%AC%D8%B1%D9%8A%D9%85%D8%A9-%D8%A7%D9%84%D8%A5%D8%B1%D9%87%D8%A7%D8%A8-%D9%88%D8%AA%D9%85%D9%88%D9%8A%D9%84%D9%87-%D8%AA%D8%AD%D8%AF%D9%8A%D8%AB-%D9%A8-%D9%8A%D9%86%D8%A7%D9%8A%D8%B1_-1.pdf` — HTTP 200 `application/pdf`، 450,233 bytes («Guide» / «دليل»).
  - ملاحظة: الصفحة تعرض أيضًا `https://misa.gov.sa/app/uploads/2026/11/Investor_Guide_13_04_EN.pdf` (HTTP 200، 1,844,086 bytes) و`..._AR.pdf` (HTTP 200، 2,051,303 bytes)، وهي غير مدرجة في `discovered.circular_urls`.
- **`_data/authorities.json` — listing:** `https://misa.gov.sa/circulars/` (يستخدمه `probe_authorities.py` و`inspect_websites.py` كقائمة/fallback؛ `method: manual`).
- **`_data/feeds.json` — مدخلان بالمعرّف المكرر `misa_rss`:**
  - `https://misa.gov.sa/feed/` — HTTP 200 `application/rss+xml`، 47,072 bytes، 9 عناصر أخبار.
  - `https://misa.gov.sa/ar/feed/` — HTTP 200 `application/rss+xml`، 47,665 bytes، 9 عناصر أخبار.
  - `https://misa.gov.sa/circulars/feed/` — HTTP 200 `application/rss+xml`، 675 bytes، 0 عناصر (Comments on: Circulars) وهو غير مستخدم في `feeds.json`.
- **الصفحات المكتشفة عبر `inspect_websites.py` (حالة `inspection_state.json` 2026-12-22 والفحص الحي):**
  - `https://misa.gov.sa/ar/activities/laws/` — HTTP 200 `text/html`، 416,656 bytes.
  - `https://misa.gov.sa/ar/activities/laws-regulations-copy/` — HTTP 200 `text/html`، 220,896 bytes.
  - النسخ الإنجليزية `/activities/laws/` و`/activities/laws-regulations-copy/` تعيد 200 كذلك، ولا تظهر في الجرد الحالي كثوابت.
- **sitemap/REST موثقة أو مفحوصة (غير مستخدمة في الجلب النشط):**
  - `https://misa.gov.sa/sitemap.xml` → `https://misa.gov.sa/sitemap_index.xml` (HTTP 200 `text/xml`، 644 bytes)؛ ويسرد `post-sitemap.xml` و`page-sitemap.xml` (HTTP 200 `text/xml`، 12,205 bytes) و`category-sitemap.xml`.
  - `https://misa.gov.sa/wp-json/wp/v2/pages/3666` (HTTP 200 `application/json`، 2,713 bytes، يبدأ بـ UTF-8 BOM `EF BB BF`) و`https://misa.gov.sa/wp-json/wp/v2/pages?slug=circulars` (200، 2,715 bytes).
  - `https://misa.gov.sa/media-center/announcements/` (200، «There are no announcements available») و`https://misa.gov.sa/media-center/latest-news/` (200).
- **نقاط غير موجودة/غير داخلية:** لا SharePoint `_api`، ولا Next.js `_next/data`، ولا Strapi، ولا search proxy، ولا JSON API داخلي غير WP REST الموثق.
- **الخلاصات والمجمّعات:** `misa` غير موجود في `bawadir_window.json` (1,478 عنصرًا) ولا `arbiter_items.json` (21 عنصرًا) ولا `watch_state.json`؛ لذلك لا مكوّنات مجمّعات في هذا التدقيق ولا مخالفة GLOBAL/SHARED مرتبطة بـ misa. `coverage_audit.py` يعامل `auth:misa` كفحص يدوي بلا طلب شبكي، ويعتمد على `sweep_log.json` (`checked: 2026-12-21`، «لا تعاميم داخل النافذة»).

## Robots.txt

`https://misa.gov.sa/robots.txt` → **HTTP 200** `text/plain`، 83 bytes، `last-modified: Sun, 18 Oct 2026 15:14:15 GMT`، `etag: "6ad4e247-53"`:

```text
User-agent: *
Crawl-delay: 30
Disallow: /wp-admin/
Allow: /wp-admin/admin-ajax.php
```

- **Crawl-delay:** **30 ثانية** (قيمة معلنة واجبة الاحترام هنا).
- **تقييم RFC 9309 (longest-match، مطابقة البادئة):**
  - **المسموح:** `/circulars/`، `/ar/circulars/`، `/app/uploads/2026/01/5198.pdf`، `/app/uploads/2026/01/<الدليل>.pdf`، `/app/uploads/2026/11/Investor_Guide_13_04_EN.pdf`, `/feed/`، `/ar/feed/`، `/circulars/feed/`، `/sitemap.xml`، `/sitemap_index.xml`، `/page-sitemap.xml`، `/post-sitemap.xml`، `/category-sitemap.xml`، `/wp-json/wp/v2/pages/3666`، `/wp-json/wp/v2/pages?slug=circulars`، `/ar/activities/laws/`، `/ar/activities/laws-regulations-copy/`، `/media-center/announcements/`، `/media-center/latest-news/`، `/resources/open-data/`، `/privacy-policy/`، وصفحات الشروط/الخصوصية PDF تحت `/app/uploads/` — لا يبدأ أي منها بـ `/wp-admin/`، والافتراضي مسموح. تنطبق `User-agent: *` على `common.UA` (Chrome/122) وعلى ترويسة البروفايل `User-Agent: Mozilla/5.0` وعلى أي UA وصفي.
  - **المحظور:** `/wp-admin/` فقط (مع استثناء `/wp-admin/admin-ajax.php`)، وهو غير مستخدم في أي مصدر أو سكربت لهذه الجهة. **لا يوجد أي مسار مستخدم Disallowed.**
- **الوتيرة الفعلية:** لا يوجد في `common.py` أي قراءة لـ `robots.txt` أو فحص لـ `Crawl-delay` (grep على السكربتات لا يجد سوى `verify_tos_profile.py`). `fetch_page` ينفذ `curl` مع cache TTL=900s و`retries=1` و`timeout=30`، و`sleep` الوحيد `time.sleep(1.0)` بعد خطأ عابر. `inspect_websites.py` يجلب `/circulars/` (يحوّل إلى `/ar/circulars/`) ثم يضيف حتى `follow=2` صفحتي discovery (`/ar/activities/laws/` و`/ar/activities/laws-regulations-copy/`) في نفس التشغيل (3 طلبات متتالية)، و`harvest_feeds.py` يجلب `/feed/` و`/ar/feed/` متتاليًا، و`verify_site_profile.py --live` يجلب مصادر البروفايل (`sources[:6]`). أي أن الطلبات المتعددة تحدث خلال أقل من 30 ثانية — **عدم احترام فعلي لـ Crawl-delay** رغم أن الحجم الإجمالي منخفض (3–5 طلبات/يوم).
- **TLS وwww:** `https://misa.gov.sa/` يتحقق دون `-k` (`ssl_verify_result=0`، و`inspection_state.json` يسجل `tls_insecure: false`)؛ `common.fetch_page` يحتوي `insecure_fallback=True` لكنه لم يُستخدم هنا. `https://www.misa.gov.sa/` يفشل TLS handshake (curl exit 35) وهو غير مستخدم في أي مسار.

## Terms of Service

صفحات الشروط الرسمية مربوطة في تذييل الصفحة الرئيسية وصفحة `/circulars/` و`/ar/circulars/` وهي PDFs (لا توجد صفحة HTML للشروط: `/terms/` و`/terms-of-use/` و`/disclaimer/` تعيد 404):

- **Terms & Conditions (English):** `https://misa.gov.sa/app/uploads/2026/12/Terms_and_Conditions_08_02-1.pdf` — HTTP 200 `application/pdf`، 378,436 bytes، 10 صفحات، «Eighth Edition - 02 2026»، `last-modified: Sun, 06 Dec 2026 16:16:41 GMT`.
- **الشروط والأحكام (العربية):** `https://misa.gov.sa/app/uploads/2026/12/%D8%A7%D9%84%D8%B4%D8%B1%D9%88%D8%B7-%D9%88%D8%A7%D9%84%D8%A7%D8%AD%D9%83%D8%A7%D9%85-_08-_-02-1.pdf` — HTTP 200 `application/pdf`، 406,740 bytes، 10 صفحات، `last-modified: 2026-12-06 16:17:12 GMT`.
- **Safe Usage Policy (العربية):** `https://misa.gov.sa/app/uploads/2025/04/%D8%B3%D9%8A%D8%A7%D8%B3%D8%A9-%D8%A7%D9%84%D8%A7%D8%B3%D8%AA%D8%AE%D8%AF%D8%A7%D9%85-%D8%A7%D9%84%D8%A2%D9%85%D9%86.pdf` — HTTP 200 `application/pdf`، 267,421 bytes، 5 صفحات، وقواعدها تعيد «القيود على الاستخدام» و«حقوق الملكية».
- **Privacy Policy (English / Arabic):** `https://misa.gov.sa/app/uploads/2026/12/Final-%D8%B3%D9%8A%D8%A7%D8%B3%D8%A9-%D8%A7%D9%84%D8%AE%D8%B5%D9%88%D8%B5%D9%8A%D8%A9-%D8%A7%D9%84%D9%86%D8%B3%D8%AE%D8%A9-%D8%A7%D9%84%D8%AE%D8%A7%D9%85%D8%B3%D8%A9_En-1.pdf` (325,198 bytes، 16 صفحة) و`https://misa.gov.sa/app/uploads/2026/12/%D8%B3%D9%8A%D8%A7%D8%B3%D8%A9-%D8%A7%D9%84%D8%AE%D8%B5%D9%88%D8%B5%D9%8A%D8%A9-%D8%A7%D9%84%D9%86%D8%B3%D8%AE%D8%A9-%D8%A7%D9%84%D8%AE%D8%A7%D9%85%D8%B3%D8%A9_Ar-%D9%84%D9%84%D9%85%D8%B1%D8%A7%D8%AC%D8%B9%D8%A9-final-1.pdf` (473,701 bytes، 13 صفحة)، Fifth version نوفمبر 2026؛ تخص البيانات الشخصية ولا تمنع الحصد الآلي.
- **صفحة Privacy Notice قديمة:** `https://misa.gov.sa/privacy-policy/` — HTTP 200 HTML، 168,522 bytes، آخر تحديث 2022، وتقول «Privacy Notice ... part of the terms of your use»؛ لا تمنع الحصد.
- **Open Data:** `https://misa.gov.sa/resources/open-data/` — HTTP 200 HTML، 215,054 bytes؛ ترخص البيانات المفتوحة (CSV/XLS/JSON/XML) للاستخدام وإعادة النشر المجاني مع الإسناد وعدم التحريف، ولا تغطي التعاميم/الأخبار.

**النتائج (نصوص الشروط الفعلية):**

- **لا يوجد نص صريح يمنع scraping/crawling/robots/bots/data mining** في المستند الإنجليزي أو العربي (البحث عن `scrap| crawl| robot| bot| data min| automated| harvest| spider` يعيد 0). لكن البنود التالية تنطبق:
  - **الاستخدام الشخصي (القسم 4.1 و9.1):** البوابة «available for your personal use» والخدمات «provided for your personal use».
  - **قيود الاستخدام (القسم 5.7 و5.8):** «Using any mean, program or procedure to intercept or attempt to intercept the correct operation of E-Services Portal / Ministry.» و«Performing any action that imposes an unreasonable, significant or inappropriate load on the infrastructure of E-Services Portal / Ministry.»
  - **استخدام الروابط (القسم 6.1):** «Except as set out below, it is prohibited to transfer or copy any of the contents of the E-Services Portal / Ministry, to create any links to them or to display any of them in a framework.» مع السماح في 6.2 بروابط لمواقع لا تتعارض أهدافها/سياساتها مع أهداف البوابة وسياساتها.
  - **حقوق الملكية (القسم 13.2 و13.3):** «You may not sell, license, rent, amend, copy, reproduce, reprint, upload, advertise, transmit, distribute, publicly display, edit or create materials derived from any material or content from this Portal to the public or for commercial purposes without prior written approval from MINISTRY.» و«It is strictly prohibited to amend any contents of the Portal. The graphics and images in this Portal are protected by copyright and may not be reproduced or used in any manner without prior written consent from MINISTRY.»
  - **القسم 1.2:** يحظر الوصول إلى بيانات غير مصرحة، ومحاولة اختبار/مسح/فحص ثغرات النظام أو إتلاف الإجراءات دون تصريح، والتدخل في الخدمة أو زيادة الحمل/الإغراق/السبام.
  - **التذييل:** «© 2026 MISA. All Rights Reserved.»
- **سياسة البيانات المفتوحة** تخص مجموعات البيانات المفتوحة ولا ترخص التعاميم أو الأخبار؛ **وسياسة الاستخدام الآمن** تعيد قيود الاستخدام وحقوق الملكية نفسها.
- **الأرشيف:** لا يحوي حاليًا أي عنصر من `misa.gov.sa` (البحث عن `misa` / `MISA` / `وزارة الاستثمار` في `circulars.json` و`manual_items.json` = 0) ولا أصول PDF/HTML من misa في `assets` (غير موجود في هذه النسخة). `auto_ingest.py` لا يدعم misa؛ `inspect_websites.py` يستبعد `.pdf` من `discovery` ويخزن فقط العناوين/الروابط/الهاشات في `inspection_state.json`. لذلك **لا توجد إعادة استضافة علنية حالية**؛ أي إضافة مستقبلية لـ PDF/HTML/نصوص كاملة علنًا أو تجاريًا تتطلب موافقة خطية مسبقة وفق الشروط.

## Findings

1. **robots.txt متسامح:** HTTP 200، `text/plain` 83 bytes، `User-agent: *`، `Crawl-delay: 30`، `Disallow: /wp-admin/`، `Allow: /wp-admin/admin-ajax.php`. كل المسارات المستخدمة تقع خارج `/wp-admin/` وهي **Allowed** وفق RFC 9309 longest-match لكل من `common.UA` و`User-Agent: Mozilla/5.0` وأي UA وصفي؛ لا يوجد أي مسار Disallowed.
2. **Crawl-delay لا يُحترم فعليًا:** `Crawl-delay: 30` معلن، لكن `common.fetch_page` لا يقرأ robots ولا يفرض أي فاصل بين الطلبات؛ `inspect_websites.py` يطلب `/circulars/` + صفحتي discovery ثم `harvest_feeds.py` يطلب خلاصتين إضافيتين في تشغيل يومي واحد، و`verify_site_profile.py --live` يطلب المصدرين متتاليتين. `sleep` الوحيد هو ثانية واحدة بعد خطأ عابر. هذا هو السبب الرئيسي للحكم `conditional`.
3. **User-Agent غير وصفي:** `common.UA` هو Chrome/122 وترويسة البروفايل `User-Agent: Mozilla/5.0` (مكررة لأنها في `headers` العامة وفي `headers` لكل `fetch_url`). الموقع يرد **403** (134 bytes) على `curl/8.5.0` لكل من `/circulars/` و`/robots.txt` و`/feed/`، لكنه يرد **200** على UA وصفي `t3meem-archive/1.0 (+contact@example.invalid)` وعلى `Mozilla/5.0` وعلى `common.UA`. لذا انتحال المتصفح ليس ضروريًا، ويُستحسن استبداله بوكيل وصفي مع إزالة التكرار.
4. **الشروط لا تمنع الحصد بعبارة صريحة، لكنها تقيد الاستخدام والنسخ وإعادة النشر:** لا ذكر لـ scraping/crawling/bots/data mining؛ لكن البوابة للاستخدام الشخصي (4.1/9.1)، ويحظر اعتراض التشغيل والحمل غير المعقول (5.7/5.8)، ويحظر نقل/نسخ المحتويات (6.1)، ويمنع البيع/الترخيص/النسخ/الاستنساخ/إعادة الطبع/التحميل/النشر/التوزيع/العرض العلني/إنشاء أعمال مشتقة للجمهور أو لأغراض تجارية دون موافقة خطية مسبقة (13.2-13.3). لا توجد شروط API منشورة، ولا ترخيص صريح للأرشفة العامة.
5. **البيانات المفتوحة والخصوصية ليست ترخيصًا للتعاميم:** صفحة Open Data ترخص البيانات المفتوحة (CSV/XLS/JSON/XML) بإسناد وعدم تحريف، وسياسة الخصوصية PDF وصفحة `/privacy-policy/` تخصان البيانات الشخصية فقط. لا يوجد ترخيص لإعادة نشر PDFs/HTML للتعاميم أو الأخبار.
6. **لا توجد إعادة استضافة قائمة:** الأرشيف الحالي (50 + 29 عنصرًا) لا يحوي أي عنصر من `misa.gov.sa` أو وزارة الاستثمار، ولا أصول PDF/HTML لها؛ المخاطر المستقبلية محكومة بند حقوق الملكية والقسم السادس. البروفايل link-only ولا ينزل PDF تلقائيًا.
7. **الخلاصات أخبار فقط:** `feeds.json` يحوي مدخلين `misa_rss` (نفس المعرّف) لـ `/feed/` و`/ar/feed/`، وكلاهما 200 RSS 9 عناصر أخبار بلا كلمات تعاميم/ضوابط؛ `/circulars/feed/` 675 bytes فارغة. `harvest_feeds.py` لا يفحص robots/Crawl-delay، لكن الخلاصات ليست مصدر تعاميم حاليًا. ينبغي إزالة التكرار أو توحيد المعرّف.
8. **sitemap/WP REST:** `sitemap.xml` → `sitemap_index.xml` (644 bytes) و`page-sitemap.xml` (12,205 bytes) و`wp-json/wp/v2/pages/3666` (2,713 bytes مع BOM) تعمل HTTP 200، وليست مستخدمة في `fetch_urls`؛ لا توجد endpoints داخلية أو SharePoint `_api` أو Next.js `_next/data` أو Strapi أو search proxy.
9. **لا مجمّعات:** لا وجود لـ misa في `bawadir_window.json` (1,478 عنصرًا)، ولا `arbiter_items.json` (21 عنصرًا)، ولا `watch_state.json`؛ `coverage_audit.py` يعامل `auth:misa` يدويًا بلا طلب شبكي (آخر `sweep_log`: 2026-12-21، لا تعاميم داخل النافذة). لا توجد مشكلة GLOBAL/SHARED مرتبطة بهذه الجهة.
10. **TLS سليم:** `ssl_verify_result=0` على `misa.gov.sa`، ولا يُستخدم `-k` (`inspection_state.json`: `tls_insecure=false`). `www.misa.gov.sa` يفشل TLS handshake وهو غير مستخدم. لا CAPTCHA/تسجيل دخول/paywall ولا تجاوز WAF أو ترويسات خفية.

## Verdict

**conditional** — لا يوجد أي مسار محظور في robots.txt، ولا يوجد منع صريح للزحف/الحصد الآلي في الشروط، والأرشيف لا يعيد استضافة أي محتوى من `misa.gov.sa` حاليًا، والوتيرة الإجمالية منخفضة. لكن المخاطر قائمة وقابلة للإدارة: (أ) **Crawl-delay: 30 لا يُحترم برمجيًا** وتُرسل عدة طلبات متتالية لنفس المضيف في التشغيل نفسه؛ (ب) User-Agent غير وصفي (Chrome/122 و`Mozilla/5.0`) مع تكرار الترويسة رغم أن وكيلًا وصفيًا يعمل HTTP 200؛ (ج) الشروط الرسمية تقيد الاستخدام بالاستخدام الشخصي وتمنع نقل/نسخ المحتوى وبيع/نسخ/نشر/توزيع/عرض علني أو إنشاء أعمال مشتقة للجمهور أو لأغراض تجارية دون موافقة خطية مسبقة، ولا توجد شروط API أو رخصة إعادة نشر للتعاميم؛ (د) الخلاصات المدرجة أخبار فقط ومعرّفها مكرر. لذلك لا يصح `compliant`، ولا يوجد فعل مخالف صريح يستوجب `noncompliant` (لا مسار Disallowed، ولا منع صريح للحصد الآلي، ولا إعادة نشر علنية حالية).

## Required changes / Mitigations

**تغييرات مطلوبة:**

1. إضافة فحص `robots.txt` وفق RFC 9309 (مطابقة UA + longest-match، مع معالجة 403/404/5xx) في `common.fetch_page` وتطبيقه قبل كل طلب في `inspect_websites.py` و`verify_site_profile.py` و`probe_authorities.py` و`harvest_feeds.py` و`monitor.py`.
2. احترام `Crawl-delay: 30` برمجيًا لكل مضيف (فاصل 30 ثانية على الأقل بين الطلبات المتتابعة لنفس المضيف)، وعدم جلب `/circulars/` وصفحتي discovery والخلاصتين في نافذة 30 ثانية؛ إلى حين التعديل يجب تخفيف/إيقاف الجلب الآلي المتكرر لـ misa أو إضافة المهلة يدويًا.
3. استبدال `common.UA` (Chrome/122) وترويسة البروفايل `User-Agent: Mozilla/5.0` بوكيل وصفي يحمل اسم الأرشيف وجهة اتصال (مثل `t3meem-archive/1.0 (+contact/URL)`)، وإزالة تكرار `User-Agent` بين `headers` العامة و`headers` كل `fetch_url`. الاختبار الحي يثبت أن الوكيل الوصفي يعيد 200.
4. إبقاء أرشفة misa بنمط link-only/بيانات وصفية وعدم تنزيل أو إعادة نشر PDFs كاملة (`5198.pdf`، الدليل، دليل المستثمر) أو لقطات HTML/نصوص كاملة علنًا دون موافقة خطية مسبقة من الوزارة؛ عند الإذن يلزم الإسناد لـ«وزارة الاستثمار — misa.gov.sa» وعدم التعديل.
5. حذف/توحيد المدخل المكرر `misa_rss` في `_data/feeds.json`، وعدم استخدام الخلاصتين لاكتشاف التعاميم (أخبار فقط)، وتحديث `docs/fetch/misa.md` عند أي تغيير.

**تخفيفات حالية:**

- الإبقاء على الحجم المنخفض (3 طلبات inspect + طلبا خلاصة يوميًا)، والكاش 900s، `retries=1`، `timeout` 20-35s، وعدم تجاوز CAPTCHA/تسجيل دخول/WAF/paywall أو استخدام ترويسات خفية.
- إبقاء `coverage_audit.py` يعامل `auth:misa` يدويًا بلا طلب شبكي، وعدم إضافة عناصر/أصول من misa إلى الأرشيف.
- إبقاء رابط المصدر الرسمي والإسناد «وزارة الاستثمار — misa.gov.sa» في أي عرض مستقبلي، وعدم الإيحاء برعاية رسمية أو استخدام تجاري، وعدم اعتبار سياسة البيانات المفتوحة غطاءً للتعاميم/الأخبار.
- مراجعة PDFs الشروط والخصوصية وسياسة الاستخدام الآمن دوريًا لرصد أي تحديث، وطلب إذن كتابي إذا لزم نشر محتوى كامل أو أتمتة أوسع.
- إذا أعاد الخادم 403/429 لاحقًا فاعتبره رفضًا للوصول الآلي وتوقف/اخفض الوتيرة بدل تغيير الترويسات.

## Evidence quotes

```text
# https://misa.gov.sa/robots.txt — HTTP 200 text/plain 83 bytes, last-modified 2026-10-18 15:14:15 GMT
User-agent: *
Crawl-delay: 30
Disallow: /wp-admin/
Allow: /wp-admin/admin-ajax.php
```

```text
# https://misa.gov.sa/circulars/ and https://misa.gov.sa/ar/circulars/ (HTTP 200 HTML)
- /circulars/ with -A Mozilla/5.0 -> 158,197 bytes; via common.fetch_page -> final URL /ar/circulars/ 158,589 bytes
- /ar/circulars/ with -A Mozilla/5.0 -> 161,443 bytes
- Circulars => https://misa.gov.sa/app/uploads/2026/01/5198.pdf (200 application/pdf 213,799 bytes)
- Guide => https://misa.gov.sa/app/uploads/2026/01/دليل-تطبيق-الالتزام-بالعقوبات-المالية-المستهدفة-الأممية-والوطنية-ذات-الصلة-بجريمة-الإرهاب-وتمويله-تحديث-٨-يناير_-1.pdf (200 application/pdf 450,233 bytes)
- Investor Guide => https://misa.gov.sa/app/uploads/2026/11/Investor_Guide_13_04_EN.pdf (1,844,086 bytes) / ..._AR.pdf (2,051,303 bytes)
```

```text
# https://misa.gov.sa/feed/ (HTTP 200 application/rss+xml 47,072 bytes, 9 news items)
<item><title>Minister of Investment Concludes Official Visit to the United Kingdom</title>
<link>https://misa.gov.sa/news/minister-of-investment-concludes-official-visit-to-the-united-kingdom/</link>
# https://misa.gov.sa/ar/feed/ -> 200 47,665 bytes, 9 news items
# https://misa.gov.sa/circulars/feed/ -> 200 675 bytes, 0 items (Comments on: Circulars)
# no تعميم / تعاميم / ضوابط in either feed
```

```text
# https://misa.gov.sa/app/uploads/2026/12/Terms_and_Conditions_08_02-1.pdf
# Terms and Conditions, Eighth Edition - 02 2026, HTTP 200 application/pdf 378,436 bytes, 10 pages, last-modified 2026-12-06
Thirteenth: Property Rights
2. You may not sell, license, rent, amend, copy, reproduce, reprint, upload, advertise, transmit,
distribute, publicly display, edit or create materials derived from any material or content from
this Portal to the public or for commercial purposes without prior written approval from
MINISTRY.
3. It is strictly prohibited to amend any contents of the Portal. The graphics and images in this
Portal are protected by copyright and may not be reproduced or used in any manner without
prior written consent from MINISTRY.
```

```text
# https://misa.gov.sa/app/uploads/2026/12/Terms_and_Conditions_08_02-1.pdf — Fifth: Restrictions on Use
7. Using any mean, program or procedure to intercept or attempt to intercept the correct
operation of E-Services Portal / Ministry.
8. Performing any action that imposes an unreasonable, significant or inappropriate load on the
infrastructure of E-Services Portal / Ministry.
```

```text
# https://misa.gov.sa/app/uploads/2026/12/Terms_and_Conditions_08_02-1.pdf — Sixth: Use of the links
1. Except as set out below, it is prohibited to transfer or copy any of the contents of the E-Services
Portal / Ministry, to create any links to them or to display any of them in a framework.
2. Links to E-Services Portal / Ministry can be placed in any other websites whose objectives and
orientation do not conflict with the general objectives, policies and frameworks of E-Services
Portal / Ministry.
```

```text
# https://misa.gov.sa/app/uploads/2026/12/%D8%A7%D9%84%D8%B4%D8%B1%D9%88%D8%B7-%D9%88%D8%A7%D9%84%D8%A7%D8%AD%D9%83%D8%A7%D9%85-_08-_-02-1.pdf
# الشروط والأحكام، الإصدار الثامن - الطبعة الثانية 2026، HTTP 200 application/pdf 406,740 bytes، 10 صفحات
# يعكس نفس البنود: منع بيع/ترخيص/تأجير/تعديل/نسخ/استنساخ/إعادة طبع/تحميل/إعلان/نقل/توزيع/العرض العلني/إنشاء أعمال مشتقة
# للجمهور أو لأغراض تجارية دون الحصول على الموافقة الخطية المسبقة من وزارة الاستثمار، ومنع اعتراض التشغيل والحمل غير المعقول.
```

```text
# https://misa.gov.sa/resources/open-data/ (HTTP 200 HTML 215,054 bytes)
Open data is the machine-readable data that anyone (individual, Business, or Public Entity) can use
freely without restrictions, as well as their re-use and publishing, taking into account the requirements
of legal license according to which this data was published through the National Open Data Portal. ...
The source of the reused data must be referred to the Ministry of Investment, to maintain the intellectual
property of the data, as well as the credibility and validity of its source.
```

```text
# https://misa.gov.sa/privacy-policy/ (HTTP 200 HTML 168,522 bytes)
The Privacy Notice stated below is part of the terms of your use for the Ministry of Investment portal.
# Privacy Policy PDF Fifth version November 2026 (EN 325,198 bytes / AR 473,701 bytes) covers personal data only.
```

```text
# Live User-Agent test (same paths /circulars/, /robots.txt, /feed/)
UA=curl/8.5.0                                      -> HTTP 403 text/html 134 bytes
UA=Mozilla/5.0                                     -> HTTP 200
UA=common.UA (Chrome/122 spoofed)                  -> HTTP 200
UA=t3meem-archive/1.0 (+contact@example.invalid)   -> HTTP 200
TLS: ssl_verify_result=0 (no -k); www.misa.gov.sa -> TLS handshake failure (exit 35), not used
```

```text
# Scraper code evidence
common.py: UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 ... Chrome/122.0 Safari/537.36'
common.py: fetch_page(..., insecure_fallback: bool = True, retries: int = 1)
common.py: no robots.txt or Crawl-delay check; only time.sleep(1.0) on transient retry
inspect_websites.py: _profile_sources() combines profile headers + per-source headers (duplicate User-Agent: Mozilla/5.0)
inspect_websites.py: fetches main source, all fetch_urls, then up to follow=2 discovery links sequentially
verify_site_profile.py: live_proof() fetches sources[:6] with GET
monitor.py: iw.run() then harvest_feeds.py; probe_authorities.py: listing GET; coverage_audit.py: no network for auth:misa
auto_ingest.py: supports only --source mt|mawani|ia; no misa download path
_data/feeds.json: two entries with id "misa_rss" for /feed/ and /ar/feed/
```

```text
# Inventory endpoints (all HTTP 200, not all actively fetched)
https://misa.gov.sa/sitemap.xml -> https://misa.gov.sa/sitemap_index.xml (text/xml 644 bytes)
https://misa.gov.sa/page-sitemap.xml (text/xml 12,205 bytes)
https://misa.gov.sa/wp-json/wp/v2/pages/3666 (application/json 2,713 bytes, starts EF BB BF)
https://misa.gov.sa/wp-json/wp/v2/pages?slug=circulars (application/json 2,715 bytes)
https://misa.gov.sa/ar/activities/laws/ (text/html 416,656 bytes)
https://misa.gov.sa/ar/activities/laws-regulations-copy/ (text/html 220,896 bytes)
https://misa.gov.sa/media-center/announcements/ (text/html, "There are no announcements available")
https://misa.gov.sa/media-center/latest-news/ (text/html)
# no SharePoint _api, Next.js _next/data, Strapi, or search proxy
# no misa in bawadir_window.json / arbiter_items.json / watch_state.json
# no misa items or assets in archive (0 in circulars.json/manual_items.json; assets absent)
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id misa
```
