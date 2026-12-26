# ToS & robots audit — arbiter (فهرس آربيتر — مجمّع)

- **id:** `arbiter`
- **authority:** فهرس آربيتر (مجمّع)
- **listing:** https://law.arbiter.sa/circulars
- **audited:** 2026-12-26
- **verdict:** **noncompliant** (إعادة نشر علنية كاملة للقطات/ملفات law.arbiter.sa تخالف بند الملكية الفكرية في شروط الشركة المالكة + تنزيل روابط خارجية محظورة في robots.txt + UA مزيف/عدم فحص robots)

## Approach

راجعنا مدخل `arbiter` في `_data/authorities.json` (method=aggregator)، و`_data/feeds.json` (لا يوجد أي feed لـ arbiter)، و`_data/inspection_state.json` و`_data/authority_probe.json`، و`_data/tos_profiles/_template.json`، و`docs/tos/README.md`، وجميع السكربتات ذات الصلة: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، و`harvest_arbiter.py`، `sync_originals.py`، `update_arbiter_data.py`، `audit_gaps.py`، و`rebuild.py`/`expand.py` وعنوان الموقع `index.html`. **لا يوجد** `_data/fetch_profiles/arbiter.json` ولا `docs/fetch/arbiter.md` (authority method=aggregator؛ `verify_site_profile.py` يستبعد المجمّعات من `--all`، و`--id arbiter` يفشل بخطأ missing profile). لم يُعدَّل أي سكربت أو بروفايل أو ملف بيانات؛ أُجري الفحص الحي عبر `curl`/Python مع تسجيل الاستجابات الفعلية.

**جرد المصادر المستخدمة فعليًا:**
- `law.arbiter.sa` (HTML خادمي server-rendered، بلا RSS/Atom ولا JSON API ولا SharePoint `_api` ولا Next `_next/data` ولا Strapi ولا search proxy):
  - `https://law.arbiter.sa/circulars` (قائمة التعاميم؛ 30 بندًا/صفحة؛ 5843 بندًا إجمالًا).
  - `https://law.arbiter.sa/circulars?page=1..195` (ترقيم عبر `harvest_arbiter.py`؛ تحقق حي من الصفحات 1 و2 و195 = HTTP 200).
  - `https://law.arbiter.sa/circular/<slug>` (صفحات التفاصيل عبر `sync_originals.py`؛ مثال `mt-circulars-3686`، `sfda-circulars-17281`، `sama-circulars-11112`، `mawani-circulars-0001`، `moj-monthly-report-v91-002` = HTTP 200).
  - `https://law.arbiter.sa/circulars?rank=1` و`https://law.arbiter.sa/circular/mt-circulars-3686` (صفحتان اكتشفهما `inspect_websites.py` وأُدرجتا في `_data/inspection_state.json`).
  - `https://law.arbiter.sa/sitemap.xml` (200، 8331 `<loc>`) و`sitemap-articles.xml` (200، 33917 `<loc>`) — موجودان في robots.txt وغير مستخدمين في الزحف.
- `law.arbiter.sa` صفحات تعريفية: `/about`، `/disclaimer`، `/privacy`، `/sources`، `/faq`، `/developers` (كلها HTTP 200)، و`/for/researchers` (200). لا توجد صفحة شروط: `/terms`، `/ar/terms`، `/terms-of-use`، `/legal`، `/copyright`، `/usage`، `/acceptable-use` كلها HTTP 404.
- **روابط المصدر/الملف الخارجية** المستخرجة من صفحات التفاصيل ويتبعها `sync_originals.py` وينزّلها: `www.sfda.gov.sa`، `rulebook.sama.gov.sa`، `mawani.gov.sa`، `www.jeddah.gov.sa`، `mt.gov.sa`، `cdn.mt.gov.sa`، `socpa.org.sa`، `laws-gateway.moj.gov.sa`، و`cma.gov.sa` (مصدر قديم). هذه مضيفات جهات رسمية أخرى ولها تدقيقاتها.
- `arbiter.sa` (مضيف الشروط والأحكام الرسمية للشركة المالكة): `https://arbiter.sa/ar/terms` (200)، `/en/terms` (200)، `/ar/privacy` (200)، `/ar/about` (200)، `/robots.txt` (200). ليس مضيف زحف في المكشطة لكنه المرجع التعاقدي.
- `mcp.law.arbiter.sa` (خادم MCP موثق في `/developers`): `/robots.txt` أعاد 404، وليس مستخدمًا في أي سكربت.
- لا وجود لـ arbiter في `_data/bawadir_window.json` (0 مطابقة من 1478 بندًا) ولا في `_data/watch_state.json` لرفوف (يغطي sama/ia/moj/momah/hrsd)، لذلك لا تُدرج مكوّنات `bawadir_probe.py` أو `watch_indexes.py` هنا.

## Robots.txt

`https://law.arbiter.sa/robots.txt` → HTTP 200 `text/plain` (172 bytes):

```text
User-agent: *
Allow: /
Disallow: /admin
Disallow: /account
Disallow: /api/
Sitemap: https://law.arbiter.sa/sitemap.xml
Sitemap: https://law.arbiter.sa/sitemap-articles.xml
```

- لا يوجد `Crawl-delay`. وفق RFC 9309 longest-match، فإن `Allow: /` يطابق كل مسارات `law.arbiter.sa` المستخدمة: `/circulars`، `/circulars?page=N`، `/circular/<slug>`، `/circulars?rank=1`. لا يوجد أي مسار مستخدم تحت `/admin` أو `/account` أو `/api/`. القاعدة تنطبق على كلٍّ من UA في `harvest_arbiter.py` و`sync_originals.py` و`common.UA` عبر `User-agent: *`.
- **لا يوجد مسار مستخدم على law.arbiter.sa محظور في robots.txt.**
- `https://arbiter.sa/robots.txt` (مضيف الشروط فقط) → 200: `User-agent: * / Allow: / / Disallow: /api/ / Disallow: /__dev/`؛ لا Crawl-delay.
- **مضيفات الروابط الخارجية (مكوّن `sync_originals.py` الخارجي):** `www.sfda.gov.sa` → 200 `User-agent: * / Disallow: /`؛ `rulebook.sama.gov.sa` → 200 `User-agent: * / Disallow: /` (لمجموعة غير GoogleBot)؛ `mawani.gov.sa` → 200 `Disallow: /` مع سماح لمسارات محددة لا تشمل `/uploads/` لذا `/uploads/temym41_aec3ff0c55.pdf` محظور؛ `www.jeddah.gov.sa` و`mt.gov.sa` و`cma.gov.sa` تسمح بالمسارات المستخدمة؛ `socpa.org.sa` و`laws-gateway.moj.gov.sa` → 404 robots.txt؛ `cdn.mt.gov.sa/robots.txt` → 401 `NoAuthenticationInformation`. أي أن جزءًا من الروابط الخارجية المستخدمة فعليًا محظور في robots.txt.

## Terms of Service

**law.arbiter.sa:** لا توجد صفحة شروط استخدام (`/terms` وغيرها HTTP 404). الصفحات المتاحة:
- **إخلاء المسؤولية** (`/disclaimer`، HTTP 200): «هذه المنصّة ليست مصدرًا رسميًّا للأنظمة واللوائح… ورابط المصدر مرفق في كل صفحة.» و«تُستخرج النصوص آليًّا من صفحات المصادر وملفاتها، ومنها وثائق ممسوحة تُفرَّغ بالتعرّف الضوئي…». لا يتضمن منع حصد أو نسخ.
- **الخصوصية** (`/privacy`، HTTP 200): تخص البيانات الشخصية/الكوكيز/العضوية ولا تتضمن حظر حصد آلي.
- **FAQ** (`/faq`، HTTP 200): التضمين المصرح به محدود: «يظهر في موقعك بطاقةٌ فيها عنوان المادة ونظامها وحالته ومقتطفٌ من نصّها، ورابطٌ إلى المادة كاملةً على البوابة… والمقتطف محدود الطول، والنص الكامل على البوابة.»
- **المطورون** (`/developers`، HTTP 200): توثق خادم MCP `https://mcp.law.arbiter.sa/mcp` وواجهة REST للشركاء `/api/v1/search` و`/api/v1/analyze` و`/api/v1/get`؛ المكشطة لا تستخدم أيًا منها.

**arbiter.sa — الشروط والأحكام الرسمية للشركة المالكة** (`https://arbiter.sa/ar/terms` و`https://arbiter.sa/en/terms`، HTTP 200، تاريخ النفاذ 15 أكتوبر 2026):
- تعريف المنصة: «الموقع الإلكتروني arbiter.sa وبوابة العملاء الإلكترونية التابعة له، وما يرتبط بهما من أنظمة وتطبيقات وخدمات رقمية.» وصفحة `arbiter.sa/ar/about` تذكر: «منصتانا المعرفيتان أحكام (ahkam.arbiter.sa). المنصة الميسّرة للأنظمة (law.arbiter.sa).»، وتذييل `arbiter.sa` يربط `law.arbiter.sa`.
- **الملكية الفكرية:** «جميع حقوق الملكية الفكرية المتعلقة بالمنصة — بما في ذلك الاسم التجاري والشعار والتصميم والمحتوى والبرمجيات — مملوكة للشركة أو مرخصة لها، ولا يجوز نسخها أو إعادة إنتاجها أو استخدامها دون إذن كتابي مسبق.»
  English: "All intellectual property rights relating to the Platform — including the trade name, logo, design, content and software — are owned by or licensed to the Company and may not be copied, reproduced or used without prior written permission."
- **التزامات المستخدم:** «عدم محاولة الوصول غير المصرح به إلى أنظمة المنصة أو بيانات مستخدمين آخرين، أو الإخلال بأمنها أو تشغيلها، أو التحايل على أدوات الحماية فيها.» و«عدم إعادة نشر أو بيع الاستشارات المقدمة له…».
- لا يوجد بند صريح يمنع scrape/crawl/bots للصفحات العامة، لكن النسخ/إعادة الإنتاج/الاستخدام محظور كتابيًا. ملاحظة انطباق: law.arbiter.sa لا تربط صفحة الشروط وتعيد 404 لـ`/terms`، لكن التعريف الواسع «وما يرتبط بهما… من خدمات رقمية» + وصف `arbiter.sa/ar/about` لـ law.arbiter.sa كإحدى منصتي الشركة يجعل شروط الشركة المرجع التعاقدي المنطبق (أو على الأقل الوحيد المتاح).

## Findings

1. **Robots الرسمي متسامح:** كل مسارات law.arbiter.sa المستخدمة مسموحة بـ`Allow: /` بلا `Crawl-delay`؛ لا مسار محظور على مضيف arbiter. لكن `sync_originals.py` ينزّل أيضًا ملفات من مضيفات خارجية بعضها يمنع `User-agent: *` في robots.txt (SFDA، SAMA Rulebook، Mawani `/uploads/`).
2. **لا صفحة شروط على law.arbiter.sa:** كل مسارات الشروط 404؛ الصفحات المتاحة إخلاء مسؤولية/خصوصية/مصادر/FAQ/مطورون فقط.
3. **بند الملكية الفكرية هو أساس الحكم:** شروط arbiter.sa/ar/terms تمنع نسخ أو إعادة إنتاج أو استخدام المحتوى والتصميم والبرمجيات دون إذن كتابي مسبق، وتُعرّف المنصة لتشمل الخدمات الرقمية المرتبطة (ومنها law.arbiter.sa بحسب about وتذييل arbiter.sa).
4. **إعادة نشر علنية فعلية:** 23 ملف `assets/html/*.html` تشير إلى `law.arbiter.sa` (مثل `mt-circulars-3686.html` بحجم 18,003 bytes)، و41 ملف PDF/صور في `assets/pdf` و`assets/img`، و21 سندًا في `_data/arbiter_items.json` جميعها تحمل `pdf` و`html` محليين. `index.html` يعرض روابط «الأصل (PDF)» و«صفحة المصدر المحفوظة» و«المصدر الرسمي»، والموقع منشور على GitHub Pages (`_config.yml`: `https://a-alhusaini.github.io`، `baseurl: /t3meem`). هذا نسخ وإعادة إنتاج كامل لمحتوى law.arbiter.sa وبعض ملفات الجهات المصدرة دون إذن كتابي.
5. **الإسناد موجود لكنه غير كافٍ:** كل سند يحمل `source` الرسمي و`entity`، والموقع يعرض «المصدر الرسمي» ونص الرابط. الإسناد لا يحوّل إعادة النشر الكاملة إلى استخدام مرخّص، وFAQ يسمح فقط ببطاقة تضمين محدودة.
6. **UA غير وصفي/مزيف:** `harvest_arbiter.py` يستخدم `Mozilla/5.0 (X11; Linux x86_64) t3meem-archive/1.0` (بادئة متصفح)، `sync_originals.py` يستخدم Chrome/120 مزيفًا بلا t3meem، و`common.py` يستخدم Chrome/122 مزيفًا. لا معرّف موحد وصفي مع جهة اتصال.
7. **لا احترام برمجي لـ robots/Crawl-delay:** لا `common.py` ولا `harvest_arbiter.py` ولا `sync_originals.py` ولا `inspect_websites.py` يقرأ robots.txt أو يطبق Crawl-delay؛ السماح الحالي على law.arbiter.sa صدفةً.
8. **TLS:** law.arbiter.sa بشهادة سليمة وTLS يتحقق دون `-k` (`tls_insecure=false`)؛ لكن `common.fetch_page` يضبط `insecure_fallback=True` فيعيد المحاولة بـ`curl -k` عند أي خطأ شهادة (مخاطرة عامة غير متفعلة هنا).
9. **الطلبات/الحجم:** `harvest_arbiter.py` يفتح 195 صفحة عبر `ThreadPoolExecutor(8)` بلا تأخير، وworkflow اليومي يشغّل `harvest_arbiter.py --refresh` يوميًا؛ `sync_originals.py` يستخدم `ThreadPoolExecutor(6)` لجلب التفاصيل والملفات بلا تأخير؛ `inspect_websites.py`/`monitor.py` يفحصان ~3 صفحات HTML لكل دورة مع كاش 900 ثانية وretries=1 و12 خيطًا على مستوى كل الجهات. لا تجاوز WAF/CAPTCHA/login/paywall ولا endpoints داخلية غير موثقة (لا `/api/` ولا MCP ولا Strapi/SharePoint `_api`).
10. **لا بروفايل ولا وثائق fetch:** `_data/fetch_profiles/arbiter.json` و`docs/fetch/arbiter.md` غير موجودين؛ `verify_site_profile.py --all` يستبعد method=aggregator، و`--id arbiter` يفشل. `audit_gaps.py` و`coverage_audit.py` يقرآن كاش `<cache>/items.jsonl` فقط بلا شبكة لـ arbiter.
11. **المجمّعات المشتركة:** arbiter ليس في لقطة بوادر ولا في فهرس رفوف؛ لذلك لا تدخل مكوّنات bawadir_probe.py/watch_indexes.py في هذا التدقيق (arbiter نفسه هو المجمّع المشمول).

## Verdict

**noncompliant** — robots.txt على law.arbiter.sa يسمح بكل المسارات المستخدمة ولا يوجد `Crawl-delay`، ولا يوجد بند صريح يمنع الزحف الآلي للصفحات العامة. لكن الشروط والأحكام الرسمية للشركة المالكة (`arbiter.sa/ar/terms`) تمنع صراحةً نسخ أو إعادة إنتاج أو استخدام المحتوى والتصميم والبرمجيات دون إذن كتابي مسبق، والمشروع يعيد نشر لقطات HTML كاملة (23 ملفًا من law.arbiter.sa) وملفات PDF/صور (41 ملفًا) علنًا عبر GitHub Pages، وهذا نسخ وإعادة إنتاج فعلي لمحتوى المنصة دون إذن. يُضاف إلى ذلك أن `sync_originals.py` ينزّل روابط خارجية محظورة في robots.txt لمضيفات SFDA/SAMA Rulebook/Mawani، ويستخدم UA متصفح مزيفًا في sync/common، ولا يفحص robots/Crawl-delay برمجيًا.

## Required changes / Mitigations

**مطلوب (لإزالة عدم الامتثال):**
1. إيقاف إعادة الاستضافة العلنية الكاملة لمحتوى `law.arbiter.sa`: إزالة/إلغاء نشر اللقطات الكاملة في `assets/html` (23 ملفًا تخص law.arbiter.sa) والملفات الكاملة المرتبطة بالسندات من `assets/pdf` و`assets/img`، أو الحصول على إذن كتابي مسبق من شركة آربيتر (`info@arbiter.sa` / `majed@arbiter.sa`) وفق بند الملكية الفكرية. البديل الآمن: الاحتفاظ بالبيانات الوصفية ورابط «المصدر الرسمي» والإسناد فقط دون نسخ الصفحة أو الملف.
2. تأكيد كتابيًا من آربيتر نطاق انطباق `arbiter.sa/ar/terms` على `law.arbiter.sa` (لأن `/terms` على law.arbiter.sa يعيد 404)، وعدم نشر أي محتوى/لقطات/ملفات قبل الحصول على ترخيص صريح.
3. تعديل `sync_originals.py` لعدم تنزيل الملفات من المضيفات التي يمنع robots.txt فيها وكيلنا (`www.sfda.gov.sa`، `rulebook.sama.gov.sa`، `mawani.gov.sa/uploads`)؛ الاكتفاء برابط المصدر الرسمي أو ترك التنزيل لمكشطة الجهة المصدرة مع احترام robots الخاص بها.
4. استبدال User-Agent المزيف في `sync_originals.py` و`common.py` (وفي `harvest_arbiter.py` إزالة بادئة المتصفح) بمعرّف وصفي خالص يحمل جهة اتصال، مثل `t3meem-archive/1.0 (+contact)`.
5. إضافة فحص برمجي لـ `robots.txt` وفق RFC 9309 longest-match و`Crawl-delay` في `common.fetch_page` قبل أي طلب (مع كاش لكل مضيف)، وتطبيقه أيضًا في `harvest_arbiter.py` و`sync_originals.py`.
6. تقليل التوازي/الإلحاح: خفض `ThreadPoolExecutor(8)` و`ThreadPoolExecutor(6)` إلى 1-2 مع تأخير مهذب/backoff، وإلغاء `--refresh` اليومي الكامل لـ195 صفحة أو استبداله بطلبات شرطية/فحص تدريجي.

**تخفيفات وقائية:**
- الإبقاء على رابط المصدر الرسمي وإسناد الجهة في كل بطاقة وفي `_data/arbiter_items.json`، مع إشعار أن المحتوى ملك لآربيتر/الجهات المصدرة وأن الأرشيف ليس مصدرًا رسميًا.
- عدم استخدام `/api/` أو `/admin` أو `/account` أو خادم MCP/واجهة الشركاء دون موافقة/OAuth؛ المكشطة الحالية لا تستخدمها.
- الإبقاء على الكاش (900 ثانية لـ common، وكاش `/tmp/t3meem-harvest` لصفحات arbiter) وretries=1 وعدم تنزيل PDFs في `inspect_websites.py` (`EXCLUDE_EXT`)، وتقييد أي تنزيل مستقبلي بالعناصر داخل النافذة فقط.
- عدم استخدام `curl -k` مع law.arbiter.sa (TLS يتحقق بنجاح) وتوثيق أي استثناء TLS بدل تعطيل التحقق افتراضيًا.
- إضافة تأخير مهذب بين طلبات الترقيم/التفاصيل ومراقبة robots.txt دوريًا (النسخة الحالية تسمح بكل المسارات المستخدمة وبلا Crawl-delay).
- قبل أي استخدام لاحق لملفات المصادر الخارجية، الرجوع إلى تدقيقات الجهات المصدرة (sfda/sama/mawani/mt/socpa/jeddah) واحترام robots وشروط كل جهة.

## Evidence quotes

```text
# https://law.arbiter.sa/robots.txt (HTTP 200, text/plain, 172 bytes)
User-agent: *
Allow: /
Disallow: /admin
Disallow: /account
Disallow: /api/
Sitemap: https://law.arbiter.sa/sitemap.xml
Sitemap: https://law.arbiter.sa/sitemap-articles.xml
```

```text
# https://law.arbiter.sa/terms (HTTP 404 text/html 2310 bytes) — وكذلك /ar/terms, /terms-of-use, /legal, /copyright, /usage, /acceptable-use
HTTP/1.1 404
Content-Type: text/html;charset=utf-8
```

```text
# https://law.arbiter.sa/disclaimer (HTTP 200, text/html)
هذه المنصّة ليست مصدرًا رسميًّا للأنظمة واللوائح. النصّ المعتمد هو ما ينشره المصدر الرسمي: هيئة الخبراء بمجلس الوزراء، و البوابة القانونية بوزارة العدل، ومواقع الجهات المصدرة — ورابط المصدر مرفق في كل صفحة.
```

```text
# https://law.arbiter.sa/faq (HTTP 200, text/html)
يظهر في موقعك بطاقةٌ فيها عنوان المادة ونظامها وحالته ومقتطفٌ من نصّها، ورابطٌ إلى المادة كاملةً على البوابة. ... والمقتطف محدود الطول، والنص الكامل على البوابة.
```

```text
# https://arbiter.sa/ar/terms (HTTP 200, text/html, تاريخ النفاذ 15 أكتوبر 2026)
«المنصة»: الموقع الإلكتروني arbiter.sa وبوابة العملاء الإلكترونية التابعة له، وما يرتبط بهما من أنظمة وتطبيقات وخدمات رقمية.

جميع حقوق الملكية الفكرية المتعلقة بالمنصة — بما في ذلك الاسم التجاري والشعار والتصميم والمحتوى والبرمجيات — مملوكة للشركة أو مرخصة لها، ولا يجوز نسخها أو إعادة إنتاجها أو استخدامها دون إذن كتابي مسبق.

عدم محاولة الوصول غير المصرح به إلى أنظمة المنصة أو بيانات مستخدمين آخرين، أو الإخلال بأمنها أو تشغيلها، أو التحايل على أدوات الحماية فيها.
```

```text
# https://arbiter.sa/en/terms (HTTP 200, text/html)
All intellectual property rights relating to the Platform — including the trade name, logo, design, content and software — are owned by or licensed to the Company and may not be copied, reproduced or used without prior written permission.
```

```text
# https://arbiter.sa/ar/about (HTTP 200, text/html)
منصتانا المعرفيتان أحكام (ahkam.arbiter.sa). المنصة الميسّرة للأنظمة (law.arbiter.sa).
```

```text
# https://www.sfda.gov.sa/robots.txt (HTTP 200, text/plain, 66 bytes)
User-agent: *
Disallow: /
```

```text
# https://rulebook.sama.gov.sa/robots.txt (HTTP 200, text/plain, 116 bytes)
User-agent: GoogleBot
User-agent: Googlebot-Image
User-agent: AdsBot-Google
Allow: /

User-agent: *
Disallow: /
```

```text
# https://mawani.gov.sa/robots.txt (HTTP 200, text/plain, 1253 bytes)
User-agent: *
Disallow: /
...
Allow: /regulations/circulars
```

```text
# repository public re-hosting evidence (HEAD)
23 files in assets/html mention law.arbiter.sa; 41 files in assets/pdf; 21/21 items in _data/arbiter_items.json have local pdf+html;
index.html links «الأصل (PDF)» and «صفحة المصدر المحفوظة»; _config.yml: url=https://a-alhusaini.github.io baseurl=/t3meem;
assets/html/mt-circulars-3686.html = 18,003 bytes starting <!doctype html>
```

```text
# scraper code evidence
harvest_arbiter.py:17  UA = 'Mozilla/5.0 (X11; Linux x86_64) t3meem-archive/1.0'
harvest_arbiter.py:99  with cf.ThreadPoolExecutor(8) as ex:
sync_originals.py:15   UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36'
sync_originals.py:132  with cf.ThreadPoolExecutor(6) as ex:
common.py:36-39        UA = Mozilla/5.0 ... Chrome/122.0 Safari/537.36
.github/workflows/t3meem.yml: harvest_arbiter.py --refresh (daily cron)
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id arbiter
```
