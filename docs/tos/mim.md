# ToS & robots audit — mim (وزارة الصناعة والثروة المعدنية)

- **id:** `mim`
- **authority:** وزارة الصناعة والثروة المعدنية (Ministry of Industry and Mineral Resources — MIM)
- **listing:** https://mim.gov.sa/ (301 → https://www.mim.gov.sa/ → 302 → /ar)
- **audited:** 2026-12-26
- **verdict:** **conditional** (www robots allows every in-use path and no Crawl-delay; ToS has no express scraping/crawl/reproduction ban, but `cdn.mim.gov.sa` robots is `Disallow: /` while `docs/fetch/mim.md` instructs downloading PDFs from cdn; UA is spoofed and robots/Crawl-delay are not enforced programmatically; no active cdn fetch and no current re-publication of mim content)

## Approach

راجعنا `_data/fetch_profiles/mim.json`، `docs/fetch/mim.md`، مدخل `mim` في `_data/authorities.json` (method=manual، bawadir_id=moim)، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، وكل السكربتات التي تلامس الموقع: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، إضافةً إلى `probe_authorities.py` و`_data/feeds.json` و`sources.py`/السكربتات المشتركة. تحققنا حيًا عبر `curl`/Python من robots.txt على `www.mim.gov.sa` و`mim.gov.sa` و`cdn.mim.gov.sa`، ومن البروفايل الخمسة، وصفحات اللوائح والتقارير الثلاث، وصفحة الأخبار، وsitemap.xml و/ar//en sitemap، وعينة من صفحات الأخبار، وصفحات السياسات، ورابط البيانات المفتوحة، وشروط بوادر (للمسألة المشتركة).

**جرد المصادر المستخدمة فعليًا:**
- **المضيف الرئيسي `www.mim.gov.sa` (5 مصادر في fetch_urls):**
  - JSON API: `https://www.mim.gov.sa/api/news?locale=ar&limit=100` (HTTP 200 `application/json`، 748,483 bytes، 75 عنصرًا، totalPages=1) و`https://www.mim.gov.sa/api/news?locale=ar&page=1` (HTTP 200، 91,174 bytes، 9 عناصر، totalPages=9).
  - صفحة اللوائح والتقارير: `https://www.mim.gov.sa/ar/knowledge-legislation/regulations-reports` (HTTP 200، 426,603 bytes) وصفحات `?page=2` (426,293 bytes) و`?page=3` (407,808 bytes) — 19 مستندًا و26 رابط CDN فريدًا في `documentUrlAr`/`documentUrlEn`.
  - صفحة الأخبار HTML: `https://www.mim.gov.sa/ar/media-center/news` (HTTP 200، 546,062 bytes؛ 10 صفحات حسب البروفايل).
  - خريطة الموقع: `https://www.mim.gov.sa/sitemap.xml` (HTTP 200 `application/xml`، 261 bytes؛ يحيل إلى `/ar/sitemap.xml` و`/en/sitemap.xml`، كل منهما 200 بحجم 26,089 bytes و208 روابط).
  - روابط الأخبار المكتشفة في البروفايل: 4 روابط `/ar/media-center/news/<slug>` (مثل `industrial-activities-regulations-outside-industrial-sites`، HTTP 200، 432,061 bytes).
- **المضيف `mim.gov.sa`:** للإدراج فقط؛ `/` يعيد 301 إلى `www.mim.gov.sa/` ثم 302 إلى `/ar`.
- **المضيف `cdn.mim.gov.sa`:** 26 رابط PDF/ملف مستخرجًا من صفحات اللوائح والتقارير (`invLawAR.pdf`، `executiveregulationsAR.pdf`، `Report_2025.pdf`، وغيرها). **ليس** ضمن `fetch_urls`، ولا يجلبه أي سكربت حاليًا (inspect_websites يستبعد `.pdf` وverify_site_profile لا يتابع روابط HTML)، لكن `docs/fetch/mim.md` الخطوة 4 تنص: «ثم نزّل PDF من cdn.mim.gov.sa».
- **الخلاصات/المجمّعات:** لا يوجد أي مدخل لـ mim في `_data/feeds.json`، ولا عناصر mim في `_data/circulars.json` أو `_data/manual_items.json`، ولا عناصر moim/mim في `_data/bawadir_window.json` أو `_data/arbiter_items.json`؛ `auth:mim` تغطية يدوية.

## Robots.txt

**المضيف `www.mim.gov.sa`** — `https://www.mim.gov.sa/robots.txt` يعيد **HTTP 200** `text/plain` (68 bytes):

```text
User-Agent: *
Allow: /

Sitemap: https://www.mim.gov.sa/sitemap.xml
```

`https://mim.gov.sa/robots.txt` يعيد **HTTP 301** إلى `https://www.mim.gov.sa/robots.txt` ثم 200 بنفس المحتوى. لا يوجد `Disallow` ولا `Crawl-delay`.

**المضيف `cdn.mim.gov.sa`** — `https://cdn.mim.gov.sa/robots.txt` يعيد **HTTP 200** `text/plain` (25 bytes):

```text
User-Agent: *
Disallow: /
```

لا يوجد `Allow` ولا `Crawl-delay`.

**تقييم RFC 9309 (longest-match):**
- مجموعتا UA — `common.UA` (Chrome/122) وUA الافتراضي لـ curl (ولا توجد ترويسات UA في البروفايل) — تطابقان `User-Agent: *` (لا توجد مجموعة خاصة).
- **مسموح على `www.mim.gov.sa`:** `/api/news?locale=ar&limit=100`، `/api/news?locale=ar&page=1`، `/ar/knowledge-legislation/regulations-reports` و`?page=2/?page=3`، `/ar/media-center/news`، `/sitemap.xml`، `/ar/sitemap.xml`، `/en/sitemap.xml`، وروابط `/ar/media-center/news/<slug>`. أطول قاعدة مطابقة هي `Allow: /` بلا أي `Disallow`، والافتراضي مسموح. **لا مسار www محظور.**
- **محظور على `cdn.mim.gov.sa`:** كل المسارات بما فيها الـ26 PDF (مثل `/invLawAR.pdf`، `/executiveregulationsAR.pdf`، `/Report_2025.pdf`) و`/u/...`. أطول قاعدة مطابقة `Disallow: /` بلا `Allow`. الفحص الحي أعاد HTTP 200 `application/pdf` لـ `invLawAR.pdf` (5,746,828 bytes) و`executiveregulationsAR.pdf` (2,253,728 bytes) و`Report_2025.pdf` (21,328,745 bytes)، لكن الاستجابة لا تلغي حظر robots. **حالة cdn: disallowed.**
- لا يوجد `Crawl-delay` على أي من المضيفين.

## Terms of Service

الصفحات الرسمية الحية في التذييل:
- **سياسة الاستخدام وإخلاء المسؤولية:** `https://www.mim.gov.sa/ar/knowledge-legislation/policies/usage-and-disclaimer` — HTTP 200 `text/html`، آخر تعديل 2025/10/15 - 02:19 PM. النسخة الإنجليزية: `https://www.mim.gov.sa/en/knowledge-legislation/policies/usage-and-disclaimer` — HTTP 200.
- **سياسة الخصوصية:** `https://www.mim.gov.sa/ar/knowledge-legislation/policies/privacy-policy` — HTTP 200، آخر تعديل 2025/10/27 - 09:57 AM.
- **سياسة إمكانية الوصول:** `/ar/knowledge-legislation/policies/accessibility-policy` — HTTP 200.
- **اتفاقية مستوى الخدمات الإلكترونية:** `/ar/knowledge-legislation/policies/electronic-service-level-agreement` — HTTP 200.
- **السياسات:** `/ar/knowledge-legislation/policies` — HTTP 200 (7 سياسات).
- **البيانات المفتوحة (رابط خارجي في التذييل):** `https://open.data.gov.sa/ar/publishers/2601d6d6-ee7b-4a03-aaa9-7f2a2412f7e5` — HTTP 200، 1,245 bytes (هيكل SPA) وليس مصدر جلب؛ `/ar/terms` و`/en/terms` على open.data.gov.sa يعيدان صفحة WAF «Request Rejected».

**النتائج:**
- **لا يوجد نص صريح يمنع الحصد/الزحف/الروبوتات/data mining** في سياسة الاستخدام أو الخصوصية أو السياسات الأخرى، ولا يوجد بند صريح يمنع النسخ أو إعادة النشر أو الاستخدام التجاري أو التعديل.
- **القيود الاستخدام (البندان 7 و8):** «استخدام أي وسيلة، أو برنامج، أو إجراء لاعتراض، أو محاولة اعتراض التشغيل الصحيح للمنصة» و«القيام بأي إجراء يفرض حملاً كبيراً على البنية التحتية للمنصة». النسخة الإنجليزية: «Using any means, software, or procedure to interfere with or attempt to interfere with the proper operation of the platform» و«Taking any action that imposes a significant burden on the infrastructure of the platform».
- **تذييل كل الصفحات:** «جميع الحقوق محفوظة @ 2026 وزارة الصناعة والثروة المعدنية.» — إشارة حقوق نشر عامة تستدعي الحذر من إعادة النشر الكاملة رغم غياب بند صريح.
- **API:** لا توجد شروط API منشورة لواجهة `/api/news`؛ لا توجد واجهات SharePoint/Strapi/_next data مستخدمة.
- **ملاحظة:** المسار `/ar/knowledge-legislation/policies/terms-of-use` و`/ar/terms-and-conditions` و`/ar/terms` كلها 404؛ الصفحة الرسمية للشروط هي `usage-and-disclaimer`.

## Findings

1. **Robots على www متسامح:** HTTP 200، `Allow: /`، بلا Disallow وبلا Crawl-delay؛ كل مسارات www النشطة مسموحة وفق RFC 9309. `mim.gov.sa` يعيد 301 إلى www.
2. **Robots على cdn صارم:** `https://cdn.mim.gov.sa/robots.txt` → HTTP 200 «User-Agent: * / Disallow: /» بلا Allow وبلا Crawl-delay؛ كل روابط PDF الـ26 محظورة لكل الوكلاء.
3. **cdn غير مفعّل حاليًا لكنه موصى به في التوثيق:** `docs/fetch/mim.md` الخطوة 4 تقول «ثم نزّل PDF من cdn.mim.gov.sa»، والبروفايل يذكر روابط PDF على cdn؛ لكن `fetch_urls` الخمسة كلها على www، و`inspect_websites.py` يستبعد `.pdf` عبر `EXCLUDE_EXT`، و`verify_site_profile.py` لا يتابع روابط HTML. لذلك لا يوجد جلب cdn نشط حاليًا، لكن يجب إزالة/تقييد هذه الخطوة لمنع مخالفة robots مستقبلية.
4. **الشروط لا تمنع الحصد صراحةً:** لا بند scrape/crawl/automated/data mining ولا بند صريح يمنع النسخ/إعادة النشر؛ توجد قيود على اعتراض التشغيل والتحميل الكبير، وتذييل «جميع الحقوق محفوظة». لا توجد إعادة نشر حالية لمحتوى mim (لا عناصر في circulars/manual_items ولا ملفات mim في assets).
5. **User-Agent مزيف:** `common.UA` هو Chrome/122 ولا يذكر t3meem؛ لا يوجد UA خاص في البروفايل. لا توجد تجاوزات TLS (-k لم يُستخدم؛ TLS متحقق وtls_insecure=false)، ولا WAF/CAPTCHA/login/paywall bypass، ولا ترويسات خفية. `insecure_fallback=True` موجود عالميًا لكنه لم يُفعّل مع mim.
6. **لا فحص برمجي لـ robots/Crawl-delay:** `common.fetch_page` و`inspect_websites.py` و`verify_site_profile.py` و`probe_authorities.py` لا تقرأ robots.txt؛ السماح الحالي على www ناتج عن المسارات المختارة.
7. **API عامة مباشرة:** `/api/news` هي JSON رسمي يعيد الأخبار/الإعلانات؛ لا SharePoint `_api` ولا `_next/data` ولا Strapi ولا search proxy. الحجم مهذب: 5 مصادر per cycle، كاش 900s، retries=1، thread pool 12 على مستوى الجهات مع معالجة متسلسلة لكل جهة.
8. **GLOBAL/SHARED (لا يحدد الحكم):** `bawadir_probe.py` يزحف آليًا إلى bawadir.io، وشروط bawadir.io البند 8(b) تمنع «scrape, crawl, or use any robot or automated means to access the Service» والبند 8(a) يمنع النسخ/إعادة التوزيع خارج الاستخدام الداخلي. صفحة `/en/regulators/moim` حية، لكن `_data/bawadir_window.json` لا يحوي أي عنصر `regulator=moim`/`mim` (0 من 1,478)، و`auth:mim` تغطية يدوية؛ لذلك لم يُدرج مكوّن مجمّع ولم يُستخدم هذا الخرق لتحديد حكم mim.

## Verdict

**conditional** — لا توجد مخالفة robots نشطة ولا منع صريح للحصد أو إعادة النشر في الشروط، ولا توجد إعادة نشر حالية لمحتوى mim. لكن توجد مخاطر قابلة للإدارة: `cdn.mim.gov.sa` يمنع كل المسارات في robots.txt بينما التوثيق يأمر بتنزيل PDF منه (غير مفعّل حاليًا)، وUA متصفح مزيف، وغياب فحص robots/Crawl-delay برمجيًا، وعبارة «جميع الحقوق محفوظة» تستدعي عدم إعادة استضافة PDF/HTML كاملة. المطلوب إزالة أمر تنزيل PDF من cdn وعدم تفعيله، تصحيح UA، وإضافة احترام robots.

## Required changes / Mitigations

**Required changes:**
- إزالة/تصحيح الخطوة 4 في `docs/fetch/mim.md` التي تقول «ثم نزّل PDF من cdn.mim.gov.sa» وتوضيح أن robots على cdn هو `Disallow: /`؛ عدم إضافة أي رابط cdn إلى `fetch_urls` وعدم جلب أي PDF من cdn آليًا في أي سكربت أو حاصد مستقبلي.
- استبدال `common.UA` المزيف (Chrome/122) بمعرّف وصفي يذكر t3meem والغرض وجهة اتصال/رابط المشروع.
- إضافة قراءة robots.txt وتطبيق RFC 9309 (مطابقة UA + longest-match + wildcards) وCrawl-delay برمجيًا قبل الطلبات في `common.fetch_page` (أو طبقة مشتركة)، مع تخطي/تسجيل أي مسار Disallowed، واستخدامه في `inspect_websites.py` و`verify_site_profile.py` و`probe_authorities.py`.
- قبل أي أرشفة مستقبلية: الاكتفاء بالبيانات الوصفية والمقتطفات القصيرة والروابط الرسمية مع الإسناد وعدم الإيحاء برعاية رسمية؛ عدم إعادة استضافة PDF كاملة (خاصة من cdn) أو لقطات HTML كاملة دون موافقة كتابية من الوزارة (`info@mim.gov.sa` / 199001).
- GLOBAL/SHARED: إيقاف `bawadir_probe.py` أو الحصول على إذن خطي من bawadir.io، وعدم نسخ/إعادة توزيع محتوى بوادر خارج الاستخدام الداخلي.

**Mitigations:**
- الإبقاء على الحجم الحالي المنخفض (5 مصادر فقط لكل دورة/إثبات، كاش 900 ثانية، retries=1، بلا تنزيل PDF تلقائي) وعدم توسيع الزحف.
- الإبقاء على الإسناد الرسمي «وزارة الصناعة والثروة المعدنية» ورابط المصدر على www.mim.gov.sa في أي عرض، وعدم تعديل المحتوى أو الإيحاء برعاية رسمية أو استخدام تجاري.
- مراقبة robots.txt وسياسة الاستخدام دوريًا (آخر تعديل للسياسة 2025/10/15) قبل أي تغيير في المسارات أو إضافة مضيف، خصوصًا robots الخاص بـ cdn.
- الاعتماد على `/api/news` وصفحة اللوائح والتقارير وصفحة الأخبار وsitemap كرموز اكتشاف فقط، وعدم استدعاء واجهات SharePoint `_api` أو `_next/data` أو Strapi أو search proxies.
- إبقاء التحقق من TLS مفعّلًا لـ www.mim.gov.sa (يعمل دون `-k`) وتقييد أي `insecure_fallback` مستقبلي بدل السقوط الصامت إلى `curl -k`.
- الاكتفاء بروابط PDF الرسمية للإشارة إلى المستندات دون جلبها من cdn.mim.gov.sa، ومراجعة أي محتوى جديد قبل نشره علنًا.

## Evidence quotes

```text
# https://www.mim.gov.sa/robots.txt (HTTP 200, text/plain, 68 bytes)
User-Agent: *
Allow: /

Sitemap: https://www.mim.gov.sa/sitemap.xml
```

```text
# https://cdn.mim.gov.sa/robots.txt (HTTP 200, text/plain, 25 bytes)
User-Agent: *
Disallow: /
```

```text
# https://www.mim.gov.sa/ar/knowledge-legislation/policies/usage-and-disclaimer (HTTP 200; last modified 2025/10/15 02:19 PM)
3. القيود الاستخدام
...
7. استخدام أي وسيلة، أو برنامج، أو إجراء لاعتراض، أو محاولة اعتراض التشغيل الصحيح للمنصة.
8. القيام بأي إجراء يفرض حملاً كبيراً على البنية التحتية للمنصة.
...
جميع الحقوق محفوظة @ 2026 وزارة الصناعة والثروة المعدنية.
```

```text
# https://www.mim.gov.sa/en/knowledge-legislation/policies/usage-and-disclaimer (HTTP 200)
3. Usage Restrictions
...
7. Using any means, software, or procedure to interfere with or attempt to interfere with the proper operation of the platform.
8. Taking any action that imposes a significant burden on the infrastructure of the platform.
```

```text
# https://cdn.mim.gov.sa/invLawAR.pdf (HTTP 200 application/pdf 5,746,828 bytes; robots-disallowed path)
%PDF-1.7
# https://cdn.mim.gov.sa/executiveregulationsAR.pdf (HTTP 200 application/pdf 2,253,728 bytes)
%PDF-1.5
# https://cdn.mim.gov.sa/Report_2025.pdf (HTTP 200 application/pdf 21,328,745 bytes)
%PDF-1.5
```

```text
# https://www.mim.gov.sa/api/news?locale=ar&limit=100 (HTTP 200 application/json 748,483 bytes)
{"success":true,"data":[...75 items...],"currentPage":1,"totalPages":1,"totalCount":75}
# https://www.mim.gov.sa/api/news?locale=ar&page=1 (HTTP 200 application/json 91,174 bytes)
totalCount=75, totalPages=9, 9 items
```

```text
# https://bawadir.io/en/terms (HTTP 200, text/html 23,919 bytes) — GLOBAL/SHARED only
8. Acceptable use You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; ...
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id mim
```
