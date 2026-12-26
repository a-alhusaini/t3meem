# sera — الهيئة السعودية لتنظيم الكهرباء (SERA)

**Verdict: conditional** — robots.txt يسمح بكل مسارات الموقع العام بلا Crawl-delay ولا يوجد منع صريح للحصد الآلي، لكن سياسة الاستخدام تحظر الاعتراض/التحميل غير المعقول وتقيّد نسخ/تحميل/نشر محتويات البوابة علنًا أو تجاريًا دون موافقة خطية مسبقة، والجالب يعتمد على واجهة Sitecore SSC غير الموثقة كـAPI عام وبـUA متصفح مزيف، كما أن `inspect_websites.py` يتبع روابط `Url` داخلية على `wera-prod-ex.sera.gov.sa` غير القابل للحل. الأرشيف الحالي لا يعيد نشر أي ملف من sera.gov.sa.

## Approach

- راجعت `_data/fetch_profiles/sera.json` و`docs/fetch/sera.md`، ومدخل `sera` في `_data/authorities.json`، و`_data/tos_profiles/_template.json`، و`docs/tos/README.md`، والبروفايل المكرر وظيفيًا `_data/fetch_profiles/wera.json` وتدقيقه `docs/tos/wera.md`.
- السكربتات العامة المستخدمة: `common.py` و`inspect_websites.py` و`verify_site_profile.py` و`monitor.py` و`coverage_audit.py`، وفحصت أيضًا `probe_authorities.py` و`bawadir_probe.py` وأوامر `ci.sh` و`.github/workflows/t3meem.yml`. لا يوجد كود خاص بـ sera في أي سكربت؛ الجلب يقرأ البروفايل/الإدراج. لا توجد خلاصة sera في `_data/feeds.json` ولا عناصر sera في `arbiter_items.json` أو `watch_state.json`.
- جردت كل المسارات الحية: 4 استعلامات JSON على `https://www.sera.gov.sa/sitecore/api/ssc/aggregate/content/Items` (Rule Item، Guideline Item، News Item، Standard Item) بمفتاح `sc_apikey=2E30A104-B0E2-4337-94A2-0143D02F6B7A` العام المضمّن في `/dist/wera/static/js/main.b4e44339.js`؛ الصفحة الرئيسية `https://www.sera.gov.sa/` → 301 إلى `/ar/`؛ `https://www.sera.gov.sa/ar/`؛ `sitemap.xml` (166 رابطًا)؛ صفحات الأقسام `/ar/systems-and-regulations/*` و`/ar/media-center/news` و`/ar/installation-and-connection-of-a-renewable-energy-system`؛ و8 روابط PDF مكتشفة على `/-/media/*.ashx`. لا SharePoint `_api` ولا `_next/data` ولا Strapi ولا search proxy ولا RSS (`/rss` و`/ar/rss` و`sitemap_index.xml` تعيد 404).
- فحصت الشروط الحية: `usage-policy` (الشروط الفعلية)، `privacy-policy`، `access-policy...`، `channels-terms-and-conditions`، `open-data-policy`، `open-data`، `service-level-agreement`، `cybersecurity-policy`، وصفحة حقوق المستهلك. لا توجد صفحة مستقلة terms-of-use في التذييل أو sitemap.
- تحققت حيًا من سلوك الجالب والأرشيف: `verify_site_profile.py --repo . --id sera --live` نجح (HTTP 200، 17,265 بايت للاستعلام الأول، والاستعلامات الأربعة 200). تشغيل `inspect_websites.run(..., write=False, only=['sera'], force=True)` جلب الاستعلامات الأربعة بنجاح ثم جرّب رابطين على `wera-prod-ex.sera.gov.sa` وفشل كلاهما بـ `dns_error`. الأرشيف (`_data/circulars.json` و`_data/manual_items.json`) لا يحتوي أي عنصر أو ملف مصدره sera.gov.sa.

## Robots.txt

- `https://www.sera.gov.sa/robots.txt` → HTTP 200 `text/plain; charset=utf-8`، 70 بايت. و`https://sera.gov.sa/robots.txt` → HTTP 200 بعد التحويل إلى `www.sera.gov.sa` بنفس المحتوى:

```
User-agent: *
Disallow:
Sitemap: https://www.sera.gov.sa/sitemap.xml
```

- `Disallow:` فارغ ⇒ السماح بكل المسارات لجميع الوكلاء وفق RFC 9309 longest-match. لا يوجد أي مسار مستخدم على المضيف العام محظور ولا `Crawl-delay` (null). ينطبق ذلك على `common.UA` (Chrome/122 المزيف) ولأي UA وصفي/curl.
- المضيف الداخلي `wera-prod-ex.sera.gov.sa` (الذي يتبعه `inspect_websites.py` من حقل `Url` في JSON): `curl` أعاد rc=6 «Could not resolve host» وHTTP 000، و`getent hosts` rc=2 ⇒ `robots.txt` **unreachable** ولا وصول فعلي. لا يوجد Disallowed معروف لأن المضيف غير متاح.
- TLS صالح عادي دون `-k`؛ الطلبات الأربعة للـAPI تعيد HTTP 200 `application/json; odata.metadata=minimal` (8 Rule Item، 23 Guideline Item، 67 News Item، 5 Standard Item)؛ بدون `sc_apikey` تعيد HTTP 400 بحجم 0. `sitemap.xml` HTTP 200 `application/xml` (34,197 بايت، 166 رابطًا ar/en، بلا PDFs أو circulars أو terms-of-use). الصفحة الرئيسية HTTP 200 `text/html` بعد تحويل 301 (~270,836 بايت UTF-8). ملف PDF تجريبي أعاد HTTP 206 `application/pdf` ويبدأ بـ `%PDF-1.7`.

## Terms of Service

- **سياسة الإستخدام** (`/ar/knowledge-center/data-management-office/data-management-office-categories/office-policies/office-policies-categories/usage-policy`، HTTP 200، 9,539 حرفًا نصيًا، آخر تعديل 2025-04-08 10:57:50) هي الشروط الفعلية. لا يوجد فيها منع صريح لـ scraping/crawling/bots/data mining، لكنها تقرّ بالامتناع عن:
  - «استخدام أي وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح للبوابة.»
  - «القيام بأي إجراء يفرض حملاً غير معقول أو كبير بصورة غير مناسبة على البنية التحتية للبوابة.»
- **حقوق الملكية** في السياسة نفسها: «جميع محتويات البوابة من برامج ومعلومات تعد محمية بالكامل طبقا للأنظمة السعودية لحقوق النشر والعلامات التجارية وحقوق الملكية المختلفة. جميع حقوق الملكية الفكرية لمحتويات البوابة ملك للهيئة. وباستثناء ما يبين خلاف ذلك، لا يجوز لك بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو استنساخ أو إعادة طبع أو تحميل أو إعلان أو نقل أو توزيع أو العرض بصورة علنية أو تحرير أو إنشاء أعمال مشتقة من أي مواد أو محتويات من هذه البوابة للجمهور أو لأغراض تجارية، دون الحصول على الموافقة الخطية المسبقة من إدارة البوابة. يمنع منعاً باتاً أي تعديل لأي من محتويات البوابة.»
- **سياسة الوصول** (HTTP 200، آخر تعديل 2026-06-08): «الامتناع عن إساءة استخدام القنوات الرقمية أو محاولة الوصول غير المصرح به لأي جزء من النظام.»
- **سياسة البيانات المفتوحة** (HTTP 200، آخر تعديل 2025-04-08): تجيز إعادة استخدام مجموعات البيانات المفتوحة المقروءة آليًا وفق ترخيص البوابة الوطنية للبيانات المفتوحة وتشترط «يجب على مستخدم البيانات ذكر مصدر البيانات وعدم تحريفها ومراعاة حقوق الهيئة»، ولا تمنح ترخيصًا علنيًا لملفات اللوائح/الأدلة PDF.
- **سياسة الخصوصية** (HTTP 200، 2026-09-07) للبيانات الشخصية ولا تحظر الزحف؛ **دليل شروط القنوات الإلكترونية** (HTTP 200، 2026-06-16) لقنوات التواصل وتسجيل المكالمات/المحادثات؛ **اتفاقية مستوى الخدمة** (HTTP 200، 2026-10-04) لمعايير الخدمة؛ **السياسة العامة للأمن السيبراني** (HTTP 200، 2025-06-26) تنظيمية داخلية.

## Findings

1. كل مسارات الموقع العام المستخدمة (`/sitecore/api/ssc/aggregate/content/Items`، `/`، `/ar/`، `/sitemap.xml`، صفحات الأقسام، `/-/media/*.ashx`) مسموحة في robots.txt بلا Crawl-delay؛ لا مسار Disallowed. المضيف الداخلي `wera-prod-ex.sera.gov.sa` غير قابل للحل (robots unreachable).
2. لا منع صريح للحصد الآلي في سياسة الاستخدام، لكنها تحظر الاعتراض والتحميل غير المعقول على البنية التحتية.
3. بند حقوق الملكية يقيّد النسخ/التحميل/النشر العلني أو التجاري/التعديل دون موافقة كتابية مسبقة؛ الأرشيف الحالي لا يحتوي أي عنصر أو PDF من sera.gov.sa فلا إعادة استضافة قائمة.
4. واجهة `/sitecore/api/ssc/aggregate/content/Items` داخلية لـSitecore SSC يستدعيها JS الرسمي بمفتاح `sc_apikey` مضمّن؛ ليست API عامة موثقة بشروط، ويلزم الاكتفاء بـ4 طلبات GET قليلة ومتسلسلة مع كاش.
5. `inspect_websites.py` يستخرج حقل `Url` من استجابة JSON ويعتبر `wera-prod-ex.sera.gov.sa` «نفس الموقع» وفق `_same_site`، فيتبع رابطين إليه يوميًا ويسجل مرشحين معلّقين (`Controls 4 determining repair costs...` و`Electric Tariff Guidelines`) بعناوين مضيف داخلي غير محلول؛ يجب تصفية الروابط للمضيف العام فقط.
6. `common.UA` متصفح Chrome/122 مزيف مع `BROWSER_HEADERS` محاكية، و`common.fetch_page` لا يفحص robots.txt ولا يطبق Crawl-delay برمجيًا، ويملك `insecure_fallback=True` يسقط إلى `curl -k` عند أخطاء الشهادة (لم يُستخدم مع sera.gov.sa؛ TLS متحقق، `tls_insecure=false`). الوتيرة منخفضة: 4 طلبات GET للجهة، كاش 900s، retries=1، timeout 20-30s، ولا تجاوز WAF/CAPTCHA/login.
7. `probe_authorities.py` يجلب الصفحة الرئيسية ضمن المسح العام (200، `authority_probe.json` capability=`page-no-circ`)؛ `coverage_audit.py` لا يجري طلب HTTP للموقع ويكتفي بحالة `inspection_state.json`. تسجيل `inspection_state` (2026-12-22) يثبت زيارة `/ar/` و`/ar/systems-and-regulations/systems-and-regulations` و`/ar/installation-and-connection-of-a-renewable-energy-system` بنجاح.
8. لا توجد خلاصات RSS/Atom، ولا SharePoint `_api`/`_next/data`/Strapi/search proxy. ملفات PDF تُكتشف فقط ولا ينزّلها أي سكربت من sera.
9. **GLOBAL/SHARED:** `_data/bawadir_window.json` يضم 3 عناصر `regulator=sera` وتظهر عناوينها في `docs/COVERAGE.md`؛ `bawadir_probe.py` يخالف البند 8(ب) من شروط بوادر (منع scraping/crawl/automated means) ويلامس 8(أ) (نسخ/إعادة نشر لغير الاستخدام الداخلي). هذه المخالفة مسجلة في تدقيق id=bawadir (noncompliant) ولا تُستخدم لتحديد حكم sera لأن sera له جالب رسمي مباشر وid ≠ bawadir.

## Verdict

**conditional** — لا يوجد تعارض مع robots.txt (كل مسارات www مسموحة بلا Crawl-delay) ولا منع صريح للحصد الآلي، لكن مخاطر حقوق النشر (إعادة نشر PDF/HTML كامل علنًا)، واعتماد واجهة Sitecore غير الموثقة، والـUA المزيف/عدم تطبيق robots برمجيًا، وتتبّع المضيف الداخلي غير القابل للحل تستلزم معالجات موثقة. لا توجد `required_changes` عاجلة على الأرشيف الحالي لأنه لا يعيد استضافة أي ملف من الموقع.

## Required changes / Mitigations

**تغييرات مطلوبة:**

- تصفية الروابط المكتشفة من JSON في `inspect_websites.py` بحيث لا تُتبع ولا تُسجَّل عناوين `Url`/`@odata.context` على `wera-prod-ex.sera.gov.sa`؛ اقتصر على المضيف العام `www.sera.gov.sa` أو الروابط النسبية وامنع طلبات DNS للأسماء الداخلية.
- الاكتفاء بالبيانات الوصفية والروابط الرسمية مع إسناد «الهيئة السعودية لتنظيم الكهرباء (SERA)»؛ عدم إعادة استضافة PDF/HTML كامل علنًا ولا استخدام تجاري/تعديل دون موافقة خطية مسبقة من إدارة البوابة.
- تقييد استدعاء واجهة Sitecore على 4 طلبات GET الحالية المتسلسلة مع كاش، وعدم زيادتها أو استخدامها خارج الفهرسة، ومراقبة تغيّر `sc_apikey`/بنية الواجهة وتوثيق أنها غير موثقة كـAPI عام.
- إضافة فحص robots.txt برمجيًا وفق RFC 9309 واحترام Crawl-delay مستقبلًا، واستخدام UA وصفي مثل `t3meem-archive/1.0 (+contact)` بدل Chrome/122، وجعل `insecure_fallback` (-k) صريحًا أو معطّلًا افتراضيًا، ومراجعة السياسات دوريًا.

**تخفيفات قائمة:** الوتيرة منخفضة (4 GET متسلسلة/دورة، كاش 900s، retries=1)؛ TLS متحقق بلا `-k` ولا تجاوز CAPTCHA/login/WAF؛ الأرشيف الحالي لا يعيد استضافة ملفات الهيئة؛ `coverage_audit.py` بلا طلب HTTP إضافي؛ ومخالفة بوادر تُعالج تحت تدقيق id=bawadir المستقل.

## Evidence quotes

- robots.txt: `User-agent: *` / `Disallow:` / `Sitemap: https://www.sera.gov.sa/sitemap.xml` (HTTP 200 text/plain 70 بايت؛ نفس المحتوى على `sera.gov.sa`).
- `wera-prod-ex.sera.gov.sa/robots.txt`: `curl: (6) Could not resolve host: wera-prod-ex.sera.gov.sa` (HTTP 000؛ getent rc=2) ⇒ robots unreachable.
- سياسة الاستخدام: «استخدام أي وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح للبوابة. القيام بأي إجراء يفرض حملاً غير معقول أو كبير بصورة غير مناسبة على البنية التحتية للبوابة.»
- سياسة الاستخدام (حقوق الملكية): «لا يجوز لك بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو استنساخ أو إعادة طبع أو تحميل أو إعلان أو نقل أو توزيع أو العرض بصورة علنية أو تحرير أو إنشاء أعمال مشتقة من أي مواد أو محتويات من هذه البوابة للجمهور أو لأغراض تجارية، دون الحصول على الموافقة الخطية المسبقة من إدارة البوابة. يمنع منعاً باتاً أي تعديل لأي من محتويات البوابة.»
- سياسة الوصول: «الامتناع عن إساءة استخدام القنوات الرقمية أو محاولة الوصول غير المصرح به لأي جزء من النظام.»
- سياسة البيانات المفتوحة: «يجب على مستخدم البيانات ذكر مصدر البيانات وعدم تحريفها ومراعاة حقوق الهيئة.»
- استجابة API: `application/json; odata.metadata=minimal`، 8 Rule Item و23 Guideline Item و67 News Item و5 Standard Item؛ بدون `sc_apikey` HTTP 400. أول استجابة تحمل `"@odata.context":"https://wera-prod-ex.sera.gov.sa/..."` و`"Url":"https://wera-prod-ex.sera.gov.sa/sitecore/api/ssc/aggregate/content/Items('2f30e63c-...')"`.
- PDF تجريبي: HTTP 206، `application/pdf`، `%PDF-1.7`؛ والأرشيف لا يحتوي عناصر sera.gov.sa.
- شروط بوادر (`https://bawadir.io/en/terms`، HTTP 200): «8. Acceptable use  You agree not to: ... (b) scrape, crawl, or use any robot or automated means to access the Service; ...» (مخالفة مشتركة مسجلة تحت id=bawadir ولا تحدد حكم sera).

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id sera
```
