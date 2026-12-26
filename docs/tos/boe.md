# ToS & robots audit — boe (هيئة الخبراء بمجلس الوزراء)

- **id:** `boe`
- **authority:** هيئة الخبراء بمجلس الوزراء (BOE)
- **listing:** https://www.boe.gov.sa/
- **audited:** 2026-12-26
- **verdict:** **conditional** (robots متسامح ومسارات مسموحة؛ مخاطر UA مزيف وTLS -k وعدم احترام Crawl-delay: 10 وحذر إعادة نشر PDF/HTML)

## Approach

راجعنا `_data/fetch_profiles/boe.json`، `docs/fetch/boe.md`، مدخل `boe` في `_data/authorities.json`، `_data/feeds.json` (لا يوجد boe)، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، وجميع السكربتات ذات الصلة: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، إضافة إلى `bawadir_probe.py` (المجمّع الذي أُضيف boe من مقارنته) و`watch_indexes.py` و`harvest_arbiter.py` مرجعيًا. فُحصت الحالة الحية عبر `curl -k`/Python لأن سلسلة شهادة `*.boe.gov.sa` ناقصة (`Verify return code: 21`).

**جرد المصادر المستخدمة فعليًا (وكل المضيفات):**
- `www.boe.gov.sa` (و`boe.gov.sa` يحوّل إليه): `https://www.boe.gov.sa/` → `/ar/Pages/default.aspx` (الإدراج)، واجهة JSON `https://www.boe.gov.sa/ar/_LAYOUTS/15/BOE/PortalHandler.ashx?op=LoadItems&listUrl=/ar/MediaCenter/News/Pages&viewName=Home` (4 أخبار)، و`...?op=LatestUpdatedLaws` (15 عنصرًا)، وصفحة الأخبار `https://www.boe.gov.sa/ar/MediaCenter/News/Pages/default.aspx` (4 بطاقات) وروابط الأخبار `.aspx` (مثل `Singaporean-delegation-headed.aspx` و`News_003.aspx`). كما زار `inspection_state.json` (2026-12-22) `/ar/MediaCenter/News` و`/ar/GeneralServices/Newsletter/Pages/default.aspx` كروابط مكتشفة (follow=2) وtls_insecure=true.
- `laws.boe.gov.sa`: بحث HTML `https://laws.boe.gov.sa/BoeLaws/Laws/Search?LanguageId=1&SortDirection=DES` (HTTP 200، «عدد النتائج 538»، 25 رابط LawDetails؛ والترقيم `?PageNumber=2&LanguageId=1&SortDirection=DES` HTTP 200)، وصفحات التفاصيل `/BoeLaws/Laws/LawDetails/<uuid>/1` (HTTP 200)، والعارض `/BoeLaws/Laws/Viewer/<attId>?lawId=<uuid>` (HTTP 200 HTML)، وملفات PDF عبر `/Files/Download/?attId=<attId>` (عيّنة: HTTP 200 `application/pdf` 1,046,528 bytes تبدأ `%PDF-1.5`).
- لا خلاصة RSS/Atom لـ boe في `_data/feeds.json` ولا sitemap صالح: `https://www.boe.gov.sa/sitemap.xml` يحوّل إلى `/_layouts/15/boe/404/404.html` و`https://laws.boe.gov.sa/sitemap.xml` يحوّل إلى `/Error?code=500` (HTTP 200 بصفحة HTML للخطأ). لا SharePoint `_api` ولا Next.js `_next/data` ولا Strapi ولا search proxy؛ يُستخدم `PortalHandler.ashx` وهو معالج SharePoint خاص بالبوابة يعيد JSON علنًا.
- `bawadir.io` (مجمّع مشترك): `bawadir_probe.py` يسحب `/en/regulators` ثم `/en/regulators/<rid>?...` لكل 78 جهة منها `boe`؛ القائمة الحية تضم `boe`، لكن `_data/bawadir_window.json` (2026-09-21..2026-12-22، 1478 بندًا) فيه **0 عنصر boe** (وصفحة النافذة الحية `/en/regulators/boe?...` أعادت 0 article بينما الصفحة التاريخية بلا نافذة فيها 22 مقالًا). `arbiter_items`/`circulars` لا تحتوي boe و`watch_indexes.py` (rufof) يغطي sama/ia/moj/momah/hrsd فقط.

## Robots.txt

- `https://www.boe.gov.sa/robots.txt` → **HTTP 200** `text/plain` **18 bytes** (UTF-8 BOM + `User-agent: *\r\n` فقط):

```text
User-agent: *
```

لا توجد أي قاعدة `Disallow` أو `Allow` ولا `Crawl-delay`. و`https://boe.gov.sa/robots.txt` يعيد نفس المحتوى (200، 18 bytes).

- `https://laws.boe.gov.sa/robots.txt` → **HTTP 200** `text/plain` **808 bytes** (عبر `curl -k`؛ curl الافتراضي يفشل RC=60):

```text
User-agent: *
Crawl-delay: 10

# Directories
Disallow: /Identity/

# Files
Disallow: /CHANGELOG.txt

# Paths (clean URLs)
Disallow: /admin/
Disallow: /comment/reply/
Disallow: /filter/tips/
Disallow: /node/add/
Disallow: /search/
Disallow: /user/register/
Disallow: /user/password/
```

- **تقييم RFC 9309 longest-match لكلٍّ من `common.UA` (Chrome/122) و`User-Agent: Mozilla/5.0` (كلاهما ضمن `User-agent: *`):**
  - على `www.boe.gov.sa`: لا قواعد منع → جميع المسارات المستخدمة (`/`، `/ar/Pages/default.aspx`، `/_LAYOUTS/15/BOE/PortalHandler.ashx`، `/ar/MediaCenter/News/Pages/default.aspx`، صفحات الأخبار `.aspx`، وصفحات الاكتشاف) **مسموحة**. لا `Crawl-delay`.
  - على `laws.boe.gov.sa`: القواعد المطبقة `Disallow` للـ8 مسارات أعلاه. المسارات المستخدمة `/BoeLaws/Laws/Search` (يختلف عن `/search/` ولا يبدأ بها؛ RFC 9309 مطابقة حساسة لحالة الأحرف وحدود المسار)، `/BoeLaws/Laws/LawDetails/...`، `/BoeLaws/Laws/Viewer/...`، `/Files/Download/?attId=...` **مسموحة** ولا تطابق أي بادئة Disallow. `/Identity/` (رابط تسجيل الدخول) غير مستخدم.
- **Crawl-delay = 10 ثوانٍ** على `laws.boe.gov.sa`، و**لا يوجد** على `www.boe.gov.sa`. **لا يوجد أي مسار مستخدم محظور في robots.txt** لأي مضيف.

## Terms of Service

صفحات الشروط الرسمية في تذييل الرئيسية (ويرتبط بها تذييل laws بروابط معطوبة `http://www.boe.gov.saar/Pages/...` لكن المقصود صفحات www):

- **شروط الاستخدام (عربي):** <https://www.boe.gov.sa/ar/Pages/TermsOfUse.aspx> — HTTP 200 `text/html` (~45KB)، آخر تعديل 14/10/1445 10:49 ص.
- **Terms of use (إنجليزي):** <https://www.boe.gov.sa/en/Pages/TermsOfUse.aspx> — HTTP 200 (~43KB)، آخر تحديث 4/23/2024 5:06 PM.
- **سياسة الخصوصية:** <https://www.boe.gov.sa/ar/Pages/Privacy.aspx> و<https://www.boe.gov.sa/en/Pages/Privacy.aspx> — HTTP 200.
- **المرشح المسبق:** <https://www.boe.gov.sa/ar/GeneralServices/Newsletter/Pages/default.aspx> — HTTP 200 (55,854 bytes)، عنوانه «الاشتراك في القائمة البريدية» وهو نموذج اشتراك بريدي وليس صفحة شروط؛ لا يحتوي بنود استخدام.

**مقتطفات حرفية:**
- عربي «القيود على الاستخدام»: «استخدام أي وسيلة أو برنامج أو إجراء لاعتراض (أو محاولة اعتراض) التشغيل الصحيح لبوابة هيئة الخبراء بمجلس الوزراء. القيام بأي إجراء يفرض حملاً غير معقول أو كبيرا بصورة غير مناسبة على البنية التحتية لبوابة هيئة الخبراء بمجلس الوزراء أو يكون من شأنه التأثير السلبي على تلك البنية أو محتواها .»
- إنجليزي «Restriction on Use»: "Use any device, software or routine to interfere or to attempt to interfere with the proper working of the BOE Portal. Take any action which imposes an unreasonable or disproportionately large load on the BOE portal infrastructure."
- الخصوصية: «حرصاً من هيئة الخبراء بمجلس الوزراء على بيانات المستخدمين ومعلوماتهم فإنها تلتزم بالمحافظة على سرية وخصوصية هذه البيانات» — تخص البيانات الشخصية والكوكيز ولا تتضمن حظر حصد آلي.

**الخلاصة:** لا يوجد نص يمنع الحصد/الزحف/الروبوتات/تعدين البيانات/استخدام API صراحةً، ولا يوجد بند حقوق ملكية/نسخ/إعادة نشر/إعادة توزيع/استخدام تجاري في صفحة الشروط الحالية، ولا ترخيص بيانات مفتوحة أو شروط API منفصلة. عنصر حقوق النشر في التذييل `<span class="copyrights"></span>` فارغ. القيود العامة (عدم اعتراض التشغيل وعدم فرض حمل غير معقول) هي المطبقة، والسلوك الحالي خفيف.

## Findings

1. **Robots متسامح وكل المسارات المستخدمة مسموحة:** `www` بلا قواعد و`laws` يسمح بـ `/BoeLaws/` و`/Files/` ويحظر مسارات إدارية فقط. لا مسار Disallowed مستخدم. `Crawl-delay: 10` على laws.
2. **عدم احترام Crawl-delay برمجيًا:** `common.fetch_page` لا يقرأ robots.txt ولا يطبق longest-match/Crawl-delay؛ `inspect_websites.py` يجلب مصادر البروفايل الأربعة ثم يتبع حتى `follow=2` روابط (وقد تشمل laws) بلا انتظار 10 ثوانٍ، و`monitor.py` يستدعي `threads=12` على مستوى الجهات. المخالفة حالية لروح Crawl-delay (وهي امتداد غير قياسي في RFC 9309) وليست مسار Disallowed.
3. **User-Agent مزيف/غير وصفي:** البروفايل يرسل `User-Agent: Mozilla/5.0` لكل `fetch_urls` (يغلب `common.UA`)، و`common.UA` نفسه متصفح Chrome 122 مزيّف. لا هوية t3meem ولا جهة اتصال. لا ترويسات تجاوز WAF/CAPTCHA/تسجيل دخول، ولا `curl -k` يدويًا مقصود للتجاوز.
4. **TLS غير متحقق:** شهادة `*.boe.gov.sa` من `DigiCert Global G2 TLS RSA SHA256 2020 CA1` وسلسلتها ناقصة؛ `curl` بلا `-k` يفشل RC=60 و`openssl s_client` يعطي `Verify return code: 21 (unable to verify the first certificate)`. `common.fetch_page` يسقط تلقائيًا إلى `curl -k` لأن `insecure_fallback=True`، و`inspection_state.json` يسجل `tls_insecure: true`.
5. **نقاط API/داخلية:** يُستخدم `PortalHandler.ashx` (SharePoint handler خاص بالبوابة) الذي يعيد JSON علنًا دون مفتاح؛ ليس موثقًا كواجهة عامة ولا توجد شروط API، لكنه ليس SharePoint `_api` ولا Next `_next/data` ولا Strapi ولا search proxy. لا يوجد تسجيل دخول أو تحايل على paywall.
6. **الوتيرة والحجم:** ~4 مصادر بروفايل + حتى صفحتين مكتشفتين (~6 طلبات HTML/JSON لكل دورة boe)، كاش 900 ثانية، `retries=1`، تايم أوت 20-35 ثانية؛ `EXCLUDE_EXT` يمنع تنزيل PDF تلقائيًا و`verify_site_profile.py` يجلب 4 مصادر فقط. لا يشكل «حملاً غير معقول» حاليًا.
7. **حقوق النشر/إعادة الاستضافة:** لا توجد عناصر boe في `_data/circulars.json` أو `_data/manual_items.json` أو `_data/arbiter_items.json` ولا مجلد `assets/` ولا PDF/HTML معاد الاستضافة؛ لا إعادة نشر حالية. البروفايل يوسم PDF كامل (`/Files/Download/?attId=...`) وصفحات LawDetails/Viewer؛ أي أرشفة/نشر كامل مستقبلي يحتاج إذنًا/مراجعة قانونية لأن الشروط صامتة ولا تمنح ترخيصًا.
8. **التغطية:** `coverage.json` و`sweep_log.authorities.boe` يقولان «فُحص عبر لقطة بوادر (78 جهة): لا إصدارات لهذه الجهة داخل النافذة»؛ لكن اللقطة الحالية فيها 0 عنصر boe، وصفحة بوادر الحية للنافذة فيها 0 article. arbiter/rufof لا يستخدمان لـ boe.
9. **GLOBAL/SHARED — مخالفة شروط بوادر:** `bawadir_probe.py` يسحب `bawadir.io/en/regulators` و`/en/regulators/boe?...` آليًا عبر `common.fetch` و`ThreadPoolExecutor(8)`. شروط خدمة بوادر (`https://bawadir.io/en/terms`، Effective 29 August 2026) البند 8(b): «scrape, crawl, or use any robot or automated means to access the Service» والبند 8(a) تمنع النسخ/إعادة النشر/إعادة التوزيع خارج الاستخدام الداخلي. هذا خلل مشترك مسجل هنا ولا يحدد حكم boe لأن للجهة بروفايل/كاشفًا رسميًا مباشرًا ولا تُحصد حصريًا عبر مجمّع؛ يُعالج في تدقيق `bawadir`.

## Verdict

**conditional** — مسارات boe الرسمية على `www.boe.gov.sa` و`laws.boe.gov.sa` مسموحة في robots.txt والسلوك الحالي خفيف ومُسنَد ولا توجد إعادة استضافة حالية، وشروط الاستخدام لا تمنع الحصد الآلي صراحةً. لكن توجد مخاطر قابلة للإدارة: عدم تطبيق `Crawl-delay: 10` على laws برمجيًا، وUA متصفح مزيف/غير وصفي، وسقوط TLS غير متحقق `-k` لكل الطلبات، وغياب فحص robots في العميل المشترك، وحذر حقوق النشر عند أي أرشفة/إعادة استشارة كاملة مستقبلية. خلل بوادر المشترك (GLOBAL/SHARED) مسجل ولا يغيّر حكم هذه الجهة وفق نطاق التدقيق.

## Required changes / Mitigations

**التغييرات المطلوبة:**
- استبدال `User-Agent: Mozilla/5.0` في `_data/fetch_profiles/boe.json` و`common.UA` (Chrome 122) بوكيل وصفي مثل `t3meem-archive/1.0 (+رابط/بريد تواصل)`.
- إضافة احترام برمجي لـ `robots.txt` (RFC 9309 longest-match) و`Crawl-delay: 10` قبل أي طلب إلى `laws.boe.gov.sa` بما فيه البحث والتفاصيل والعارض وPDF، وتأخير 10 ثوانٍ بين الطلبات على نفس المضيف.
- تقييد `insecure_fallback` في `common.fetch_page` بحيث لا يسقط تلقائيًا إلى `curl -k` لكل خطأ TLS؛ توثيق استثناء سلسلة `*.boe.gov.sa` الناقصة (أو تثبيت السلسلة الوسيطة) وعدم استخدام `-k` كميزة عامة.
- قبل أي أرشفة أو إعادة استضافة علنية لـ PDF أو HTML أو نصوص كاملة: الاكتفاء بالرابط الرسمي والبيانات الوصفية والإسناد أو الحصول على إذن كتابي/مراجعة قانونية.
- الإبقاء على `PortalHandler.ashx` ضمن الحدود الحالية المنخفضة وعدم إضافة `_api`/نقاط داخلية أو تنزيل PDF آليًا دون مراجعة.
- **GLOBAL/SHARED (لا يغير حكم boe):** إيقاف `bawadir_probe.py` أو الحصول على موافقة خطية من `hello@bawadir.io`، وعدم نسخ/إعادة توزيع بيانات بوادر خارج الاستخدام الداخلي (يُعالج ضمن تدقيق `bawadir`).

**تخفيفات:**
- الإبقاء على الوتيرة الحالية (~4-6 طلبات HTML/JSON/دورة، كاش 900 ثانية، `retries=1`، بلا PDF تلقائي، تتابع لكل جهة) وعدم توسيع تتبع الروابط.
- إبقاء رابط المصدر الرسمي والإسناد الصريح إلى هيئة الخبراء بمجلس الوزراء وعدم التعديل أو الإيحاء برعاية رسمية.
- تحديث `inspection_state.json` بعد تطبيق احترام robots/Crawl-delay للتأكد من جلب مصادر laws الأربعة وتوثيق `tls_insecure`.
- مراجعة دورية لـ robots والشروط/الخصوصية وتسجيل boe في `sweep_log` استنادًا إلى الفحص المباشر لا لقطة بوادر.

## Evidence quotes

```text
# https://www.boe.gov.sa/robots.txt (HTTP 200 text/plain, 18 bytes via curl -k; default curl RC=60)
User-agent: *
# (فقط سطر واحد مع BOM؛ لا Disallow ولا Allow ولا Crawl-delay)
```

```text
# https://laws.boe.gov.sa/robots.txt (HTTP 200 text/plain, 808 bytes via curl -k)
User-agent: *
Crawl-delay: 10

Disallow: /Identity/
Disallow: /CHANGELOG.txt
Disallow: /admin/
Disallow: /comment/reply/
Disallow: /filter/tips/
Disallow: /node/add/
Disallow: /search/
Disallow: /user/register/
Disallow: /user/password/
```

```text
# https://www.boe.gov.sa/ar/Pages/TermsOfUse.aspx (HTTP 200 ~45KB, آخر تعديل 14/10/1445 10:49 ص)
القيود على الاستخدام … استخدام أي وسيلة أو برنامج أو إجراء لاعتراض (أو محاولة اعتراض) التشغيل الصحيح لبوابة هيئة الخبراء بمجلس الوزراء. القيام بأي إجراء يفرض حملاً غير معقول أو كبيرا بصورة غير مناسبة على البنية التحتية لبوابة هيئة الخبراء بمجلس الوزراء أو يكون من شأنه التأثير السلبي على تلك البنية أو محتواها .
```

```text
# https://www.boe.gov.sa/en/Pages/TermsOfUse.aspx (HTTP 200 ~43KB, Last Update 4/23/2024 5:06 PM)
Restriction on Use In your using this Portal you agree Not to: … Use any device, software or routine to interfere or to attempt to interfere with the proper working of the BOE Portal. Take any action which imposes an unreasonable or disproportionately large load on the BOE portal infrastructure.
```

```text
# https://www.boe.gov.sa/ar/Pages/Privacy.aspx (HTTP 200 ~51KB)
حرصاً من هيئة الخبراء بمجلس الوزراء على بيانات المستخدمين ومعلوماتهم فإنها تلتزم بالمحافظة على سرية وخصوصية هذه البيانات
```

```text
# https://www.boe.gov.sa/ar/GeneralServices/Newsletter/Pages/default.aspx (HTTP 200 55,854 bytes)
الاشتراك في القائمة البريدية
# نموذج اشتراك بريدي وليس صفحة شروط
```

```text
# https://laws.boe.gov.sa/BoeLaws/Laws/Search?LanguageId=1&SortDirection=DES (HTTP 200 HTML)
عدد النتائج 538
# 25 رابط LawDetails; ?PageNumber=2&LanguageId=1&SortDirection=DES => HTTP 200 HTML
# LawDetails/67dd54bc-c33a-48c8-8356-b44700a9ab55/1 => HTTP 200 HTML (~43KB)
# /Files/Download/?attId=fd994824-0c2c-4423-b86d-b49d00d779eb => HTTP 200 application/pdf 1,046,528 bytes (%PDF-1.5)
# /BoeLaws/Laws/Viewer/212d6cb4-2186-4f67-aa7a-b44700a9ac8a?lawId=... => HTTP 200 HTML
```

```text
# https://www.boe.gov.sa/ar/_LAYOUTS/15/BOE/PortalHandler.ashx?op=LoadItems&listUrl=/ar/MediaCenter/News/Pages&viewName=Home (HTTP 200 application/json 1,332 bytes)
[{"DocIcon":"aspx","LinkFilename":"Singaporean-delegation-headed.aspx",...
# ?op=LatestUpdatedLaws => HTTP 200 application/json 4,018 bytes (15 عناصر)
# /ar/MediaCenter/News/Pages/default.aspx => HTTP 200 HTML (4 أخبار)
```

```text
# TLS (curl default, openssl s_client)
curl: (60) SSL certificate problem: unable to get local issuer certificate
Verify return code: 21 (unable to verify the first certificate)
# CN=*.boe.gov.sa, issuer=DigiCert Global G2 TLS RSA SHA256 2020 CA1
```

```text
# https://bawadir.io/en/terms (HTTP 200 23,919 bytes, Effective 29 August 2026)
8. Acceptable use You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.
```

```text
# https://bawadir.io/en/regulators (HTTP 200 55,319 bytes) — 78 معرّفًا منها boe
# https://bawadir.io/en/regulators/boe => HTTP 200 HTML (22 article تاريخيًا)
# https://bawadir.io/en/regulators/boe?from=2026-09-21&to=2026-12-22&sort=newest => HTTP 200 HTML (0 article)
# _data/bawadir_window.json: 1478 بندًا، 0 عنصر regulator=boe
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id boe
```
