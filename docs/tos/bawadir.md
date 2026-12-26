# bawadir — مجمّع بوادر (78 جهة — مقارنة) (bawadir.io)

- **id:** `bawadir`
- **authority:** مجمّع بوادر (78 جهة — مقارنة)
- **listing:** https://bawadir.io/en/regulators
- **audited:** 2026-12-26
- **verdict:** **noncompliant**

## Approach

فُحصت هوية المجمّع نفسها `id=bawadir` (authority=مجمّع بوادر، method=aggregator، listing=https://bawadir.io/en/regulators) عبر مدخل `_data/authorities.json`، مع `_data/tos_profiles/_template.json` و`docs/tos/README.md`، وفحص `_data/feeds.json` (لا مدخل لبوادر). لا يوجد `_data/fetch_profiles/bawadir.json` ولا `docs/fetch/bawadir.md`؛ تشغيل `verify_site_profile.py --id bawadir` يفشل بـ `missing profile`، و`--all` يستبعد `method=aggregator`. فُحصت السكربتات المشتركة `common.py` و`inspect_websites.py` و`verify_site_profile.py` و`monitor.py` و`coverage_audit.py`، والسكربتات ذات الصلة `bawadir_probe.py` و`probe_authorities.py` و`cycle_runner.py` و`ci.sh` و`.github/workflows/t3meem.yml`، والحالة المحفوظة `_data/inspection_state.json` و`_data/authority_probe.json` و`_data/coverage.json` و`_data/bawadir_window.json`. جرى التحقق الحي في 2026-12-26 بـ `curl` وPython دون `-k` (TLS متحقق: `tls_insecure=false`). لم يُعدَّل أي سكربت أو بروفايل.

**جرد المصادر والـendpoints الحية (المضيف المستخدم الوحيد `bawadir.io`):**

- **`bawadir_probe.py` (استراتيجية `aggregator-probe`، عبر `common.fetch`):**
  - `https://bawadir.io/en/regulators` — الإدراج؛ HTTP 200 HTML 55,319 بايت، 78 معرّف جهة.
  - `https://bawadir.io/en/regulators/<rid>?from=<since>&to=<until>&sort=newest` ثم `&page=2..4` — لكل `rid` من 78 معرّفًا حيًا: balady, bkc, boe, bog, cchi, citc, cma, dga, dgda, ecza, expro, gaca, gaft, gami, gastat, gca, gdcd, geosa, gfsa, gmedia, gosi, gso, hasi, hrc, ia, infath, kacst, mcit, mda, mewa, mhrsd, mim, misa, moci, modon, moe, mof, mofa, moh, mohu, moi, moim, moj, momrah, monshaat, mwan, nazaha, nca, ncosh, nhic, nrrc, pp, rcjy, rcmc, rcrc, rcu, rdia, rega, saac, saip, sama, saso, sba, sce, scfhs, sdaia, sera, sfda, sgs, sjc, socpa, srsa, swa, taqeem, tvtc, uqn, weqaya, zatca. القيم الحالية `since=2026-09-21` و`until=2026-12-22`. عينة حية: `/en/regulators/taqeem?from=2026-09-21&to=2026-12-22&sort=newest` → HTTP 200 HTML 33,127 بايت (9 مقالات و18 رابط أداة، `data-pages="1"`)؛ `&page=2` → HTTP 200 HTML 6,488 بايت.
  - روابط `/en/instruments/<slug>` (1,478 رابطًا فريدًا) تُخزَّن في اللقطة وتُعرض في `docs/COVERAGE.md` ولا يجلبها أي سكربت.
- **`inspect_websites.py` + `monitor.py` + `ci.sh` (يومي عبر GitHub Actions):** `https://bawadir.io/en/regulators` ثم يتبع `select_discovery_links(follow=2)` الرابطين `https://bawadir.io/en/topics` (HTTP 200 HTML 18,620 بايت) و`https://bawadir.io/en/roundup` (HTTP 200 HTML 31,892 بايت) حسب `_data/inspection_state.json` (2026-12-22، 3 صفحات، `tls_insecure=false`).
- **`probe_authorities.py`:** `https://bawadir.io/en/regulators` فقط (`_data/authority_probe.json`: HTTP 200، 55,319 بايت، capability=auto).
- **`coverage_audit.py`:** لا يجري طلب HTTP إلى `bawadir.io`؛ يقرأ `_data/bawadir_window.json` محليًا ويكتب `_data/coverage.json` و`docs/COVERAGE.md` (209 مرشحًا: 2 archived، 207 excluded، 0 gaps).
- **لا توجد** خلاصات RSS/Atom في `_data/feeds.json`، ولا JSON API، ولا SharePoint `_api`، ولا Next.js `_next/data`، ولا Strapi، ولا search proxy، ولا تنزيل PDF. `https://bawadir.io/api/` يعيد HTTP 404، و`https://bawadir.io/sitemap.xml` (HTTP 200 application/xml، 7 خرائط فرعية) معلن في robots وغير مستخدم. لا ملفات بوادر في `assets/` ولا في `_data/circulars.json` أو `_data/manual_items.json`.

## Robots.txt

- **https://bawadir.io/robots.txt** → HTTP/2 **200** `text/plain; charset=utf-8`، **4,099 بايت** (2026-12-26). لا يوجد `Crawl-delay`.
- مجموعة `User-agent: *` تنص على:
  - `Allow: /`
  - `Disallow: /api/`
  - `Disallow: /en/signin` و`/ar/signin` و`/en/verify` و`/ar/verify` و`/en/settings` و`/ar/settings` و`/en/digest` و`/ar/digest` و`/en/confirm` و`/ar/confirm` و`/en/unsubscribe` و`/ar/unsubscribe`
  - `Disallow: /en/browse?` و`/ar/browse?`
  - `Disallow: /*?*partial=` و`/*?*count=`
  - وتتكرر القواعد نفسها لمجموعات OAI-SearchBot وPerplexityBot وGPTBot وClaudeBot وanthropic-ai وGoogle-Extended وCCBot وMeta-ExternalAgent وApplebot-Extended، مع `Sitemap: https://bawadir.io/sitemap.xml`.
- **تقييم RFC 9309 longest-match لوكيلنا `common.UA`** (Mozilla/5.0 Chrome/122 المزيف) ولأي وكيل وصفي/curl: لا يطابق أي مجموعة بوت محددة، فتسري `User-agent: *`. المسارات المستخدمة فعليًا — `/en/regulators`، `/en/regulators/<rid>?from=...&to=...&sort=newest[&page=N]`، `/en/topics`، `/en/roundup` — تطابق `Allow: /` (طول 1) ولا تطابق أي `Disallow`؛ معاملات `from/to/sort/page` لا تحوي `partial=` أو `count=`، والمسار ليس `/api/` ولا `/en/browse?`. لذلك **كلها Allowed ولا يوجد أي مسار Disallowed ولا Crawl-delay**. المسارات المحظورة اختُبرت حيًا (`/en/browse?q=x` و`?…&partial=1` و`?…&count=10` تعيد 200 لكنها Disallowed) وغير مستخدمة في أي سكربت.
- لا يحتوي `common.py` ولا أي من السكربتات المفحوصة على قراءة برمجية لـ robots.txt أو تطبيق لـ Crawl-delay (بحث نصي: لا ذكر لـ robots/Crawl-delay).

## Terms of Service

- الصفحات الرسمية الموصولة من تذييل الموقع:
  - **https://bawadir.io/en/terms** → HTTP 200 HTML **23,919 بايت**، `Effective 29 August 2026`، البند 8 «Acceptable use» ينص حرفيًا:
    > You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.
  - **https://bawadir.io/ar/terms** → HTTP 200 HTML **30,508 بايت**، «ساري اعتباراً من 29 أغسطس 2026»، والبند 8 «الاستخدام المقبول»:
    > توافق على ألّا: (أ) تنسخ المحتوى أو تعيد نشره أو توزيعه أو بيعه أو ترخيصه لغير استخدامك الداخلي؛ (ب) تستخرج البيانات آلياً أو تستخدم أي روبوت أو وسيلة آلية للوصول إلى الخدمة؛ (ج) تستخدم الخدمة أو محتواها لتدريب أي نموذج تعلّم آلي أو ذكاء اصطناعي؛ (د) تتجاوز أي إجراء للوصول أو الأمان أو تحديد المعدّل؛ (هـ) تستخدم الخدمة على نحو مخالف للنظام أو بما يضرّ بتشغيلها.
  - البند 9 «Intellectual property» في النسخة الإنجليزية:
    > The Service, its design, software, compilation, summaries, and classifications are owned by Bawadir or its licensors and protected by applicable laws. The underlying official documents remain the property of their respective sources.
- النسخة العربية هي الحاكمة عند الاختلاف (البند 15). فُحص أيضًا `/en/privacy` (HTTP 200، 9,019 بايت، Effective 29 August 2026)، `/en/disclaimer` (HTTP 200، 5,025 بايت)، `/en/about` و`/en/faq` (200)؛ لا توجد صفحة شروط API/بيانات مفتوحة منفصلة (`/api/` 404، `/terms` 404). لا يوجد أي بند يجيز الزحف الآلي أو إعادة النشر/التوزيع خارج الاستخدام الداخلي.

## Findings

1. **مخالفة صريحة ونشطة للبند 8(b):** `bawadir_probe.py` يجلب `https://bawadir.io/en/regulators` ثم 78 صفحة جهة (حتى 4 صفحات لكل جهة) آليًا عبر `common.fetch`؛ ويُشغَّل ضمن `cycle_runner.py` بـ `job=bawadir`. كما أن `inspect_websites.py` (يوميًا عبر `ci.sh` وGitHub Actions) و`probe_authorities.py` يزوران إدراج `bawadir` آليًا لأن `method=aggregator` مُدرج في `_data/authorities.json`، و`inspect_websites` يتبع `/en/topics` و`/en/roundup`. هذا هو «automated means to access the Service» المحظور صراحةً، ولا يوجد إذن كتابي من `hello@bawadir.io`.
2. **البند 8(a) وإعادة التوزيع العلني:** اللقطة `_data/bawadir_window.json` (نافذة 2026-09-21..2026-12-22، **1,478 عنصرًا** لـ**45 جهة**، لكل عنصر `title`, `url`, `notation`, `date`, `source`, `action`) مثبتة في git ومرفوعة إلى المستودع العام `https://github.com/a-alhusaini/t3meem` (GitHub API: `"private":false,"visibility":"public"`؛ raw file HTTP 200 1,629,353 بايت). كما أن `docs/COVERAGE.md` العام (raw HTTP 200 305,617 بايت) يعيد نشر **209 عناوين وروابط** بوادر (2 archived، 207 excluded، 0 gaps) عبر `coverage_audit.py`. هذا نسخ/إعادة نشر/توزيع علني لمحتوى/تجميع/تصنيفات بوادر خارج الاستخدام الداخلي، ويلامس 8(a) والبند 9.
3. **البند 8(c)/(d):** لا دليل على استخدام المحتوى لتدريب نموذج AI (8(c))؛ ولا يوجد تجاوز WAF/TLS/CAPTCHA/login/paywall أو ترويسات سرية أو API داخلي (8(d)). `bawadir.io` يستجيب HTTP 200 لوكيل وصفي `t3meem-tos-audit/1.0` وTLS متحقق (`tls_insecure=false`)، فلا حاجة لأي تحايل.
4. **سلوك الجلب والمعدل:** `common.UA` متصفح Chrome/122 مزيف و`BROWSER_HEADERS` تحاكي المتصفح. `bawadir_probe.py` يستخدم `ThreadPoolExecutor(default 8)` بلا تأخير بين الطلبات، وقد يصل نظريًا إلى 313 طلبًا (1 + 78×4) في التشغيل، مع كاش 900s و`retries=1` و`timeout=35`؛ لا يوجد حد معدل لكل مضيف. `common.fetch_page` يحتفظ بـ `insecure_fallback=True` يسقط صامتًا إلى `curl -k` عند أخطاء TLS (لم يُستخدم فعليًا هنا).
5. **حقوق النشر/إعادة الاستضافة:** لا يعيد الأرشيف استضافة أي PDF أو HTML كامل من بوادر؛ اللقطة وصفية فقط وكل العناصر الـ1,478 تحمل `source` إلى الموقع الرسمي للجهة (مثل `mofa.gov.sa`, `nca.gov.sa`, `moi.gov.sa`, `uqn.gov.sa`). الخطر القائم هو نشر اللقطة والمخرجات المشتقة علنًا، وليس إعادة استضافة ملفات.
6. **نطاق التدقيق:** لأن `id=bawadir` هو نفسه المجمّع، فإن مخالفة شروط بوادر تحدد حكمه مباشرة (وليست GLOBAL/SHARED فقط). لا توجد مكوّنات arbiter/rufof لأن `bawadir` لا يظهر في `_data/arbiter_items.json` ولا `_data/watch_state.json` ولا `_data/feeds.json`.
7. **عدم وجود بروفايل:** `_data/fetch_profiles/bawadir.json` و`docs/fetch/bawadir.md` غير موجودين؛ `inspect_websites.py` يسقط إلى `listing` فقط. `_data/inspection_state.json` (2026-12-22، status=ok، 3 صفحات) و`_data/authority_probe.json` (ok=true، 55,319 بايت) متسقان مع الفحص الحي.

## Verdict

**noncompliant** — يوجد خرق صريح ونشط للبند 8(b) من شروط خدمة بوادر (منع scrape/crawl/robot/automated means) عبر `bawadir_probe.py` و`inspect_websites.py` و`probe_authorities.py`، وخرق/تلامس للبند 8(a) عبر نشر `_data/bawadir_window.json` (1,478 عنصرًا) و`docs/COVERAGE.md` (209 عناوين/روابط) في مستودع GitHub عام. رغم أن robots.txt يسمح بكل المسارات المستخدمة وبلا Crawl-delay، فإن الحظر في الشروط أقوى وينطبق مباشرة لأن id=bawadir هو المجمّع.

## Required changes / Mitigations

**تغييرات إلزامية:**

- إيقاف `bawadir_probe.py` فورًا وإزالة `job=bawadir` من `cycle_runner.py` والمهام المجدولة، ووقف أي جلب آلي لـ `bawadir.io` عبر `inspect_websites.py`/`monitor.py`/`probe_authorities.py` لمدخل `bawadir`، التزامًا بالبند 8(b). لا يُستأنف أي وصول آلي إلا بإذن كتابي صريح من `hello@bawadir.io` يحدد النطاق والمعدل.
- معالجة البند 8(a): إزالة `_data/bawadir_window.json` والمخرجات المشتقة منه (`docs/COVERAGE.md`, `_data/coverage.json` لبيانات بوادر) من المستودع العام/تاريخ git أو حصرها في استخدام داخلي خاص غير منشور بعد إذن كتابي؛ والاعتماد على المصادر الرسمية للجهات لا على المجمّع كمصدر وحيد.
- الامتناع عن أي استخدام لمحتوى بوادر في تدريب نماذج AI (8(c)) وعن أي تجاوز للوصول/الأمان/تحديد المعدل (8(d)).
- استبدال `common.UA` المزيف (Chrome/122) و`BROWSER_HEADERS` بوكيل وصفي مثل `t3meem-archive/1.0 (+URL/contact)` وإزالة محاكاة المتصفح؛ فبوادر تستجيب 200 لوكيل وصفي.
- تعطيل `insecure_fallback` (`curl -k`) لبوادر أو جعله صريحًا اختياريًا فقط؛ TLS متحقق حاليًا.
- إضافة فحص robots.txt وفق RFC 9309 (مطابقة UA + longest-match) واحترام Crawl-delay برمجيًا في `common.fetch_page` وكل المستدعين، ومنع `/api/` و`/en/browse?` و`/*?*partial=` و`/*?*count=`.
- إن مُنح إذن مستقبلي: إلغاء `ThreadPoolExecutor(8)` على 78 صفحة، وإضافة تأخير/حد معدل مهذب وretry/backoff، وتقليل الصفحات؛ واستثناء `method=aggregator` من الجلب الآلي في `inspect_websites`/`probe_authorities` أو إخضاعه لسياسة الإذن.
- إعادة التدقيق عند أي تغيير في robots.txt أو الشروط أو عند الحصول على إذن.

**تخفيفات قائمة:** المسارات المستخدمة مسموحة في robots.txt ولا Crawl-delay (لا مخالفة robots مباشرة)؛ اللقطة وصفية فقط بلا PDF/HTML كامل وكل العناصر تحمل رابط المصدر الرسمي؛ TLS متحقق بلا `-k` ولا تجاوز CAPTCHA/login/paywall/WAF أو API داخلي؛ `coverage_audit.py` لا يجري طلب HTTP إضافيًا لبوادر.

## Evidence quotes

- `https://bawadir.io/robots.txt` (HTTP 200، 4,099 بايت): `User-agent: * / Allow: / / Disallow: /api/ … Disallow: /en/browse? / Disallow: /*?*partial= / Disallow: /*?*count= … Sitemap: https://bawadir.io/sitemap.xml` — بلا Crawl-delay؛ جميع المسارات المستخدمة Allowed وفق RFC 9309 longest-match.
- `https://bawadir.io/en/regulators` (HTTP 200، 55,319 بايت): `Regulators — Bawadir` مع 78 معرّف `/en/regulators/<rid>`.
- `https://bawadir.io/en/regulators/taqeem?from=2026-09-21&to=2026-12-22&sort=newest` (HTTP 200، 33,127 بايت): 9 مقالات و18 رابط أداة؛ `page=2` (HTTP 200، 6,488 بايت).
- `https://bawadir.io/en/terms` (HTTP 200، 23,919 بايت، Effective 29 August 2026)، البند 8: «You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.»
- `https://bawadir.io/ar/terms` (HTTP 200، 30,508 بايت)، البند 8: «توافق على ألّا: (أ) تنسخ المحتوى أو تعيد نشره أو توزيعه أو بيعه أو ترخيصه لغير استخدامك الداخلي؛ (ب) تستخرج البيانات آلياً أو تستخدم أي روبوت أو وسيلة آلية للوصول إلى الخدمة؛ (ج) تستخدم الخدمة أو محتواها لتدريب أي نموذج تعلّم آلي أو ذكاء اصطناعي؛ (د) تتجاوز أي إجراء للوصول أو الأمان أو تحديد المعدّل؛ (هـ) تستخدم الخدمة على نحو مخالف للنظام أو بما يضرّ بتشغيلها.»
- `https://bawadir.io/en/terms` البند 9: «The Service, its design, software, compilation, summaries, and classifications are owned by Bawadir or its licensors and protected by applicable laws. The underlying official documents remain the property of their respective sources.»
- `https://github.com/a-alhusaini/t3meem/blob/main/_data/bawadir_window.json` (raw HTTP 200، 1,629,353 بايت؛ GitHub API `private=false, visibility=public`): اللقطة 1,478 عنصرًا/45 جهة منشورة علنًا؛ و`docs/COVERAGE.md` (raw HTTP 200، 305,617 بايت) يعيد نشر 209 عناوين/روابط بوادر.
- `https://bawadir.io/sitemap.xml` (HTTP 200 application/xml): 7 خرائط فرعية معلنة في robots وغير مستخدمة.

## Proof command

```sh
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id bawadir
```

يجب أن يطبع `OK   bawadir` ويخرج بالرمز 0.
