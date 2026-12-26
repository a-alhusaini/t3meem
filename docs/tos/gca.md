# تدقيق شروط الاستخدام وrobots.txt — الديوان العام للمحاسبة (gca)

## Approach

فُحص الموقع الرسمي الوحيد المستخدم `https://gca.gov.sa/` عبر الجلب الحي (curl/python) بتاريخ 2026-12-26، مع قراءة `_data/fetch_profiles/gca.json` و`docs/fetch/gca.md` وإدخال `gca` في `_data/authorities.json` (method=manual، bawadir_id=gca) و`_data/feeds.json` (لا مدخل)، والسكربتات `common.py` و`inspect_websites.py` و`verify_site_profile.py` و`monitor.py` و`coverage_audit.py` و`probe_authorities.py` ومكوّن المجمّع المشترك `bawadir_probe.py`.

جرد المصادر الحية:
- **fetch_urls (4 واجهات SharePoint REST JSON على gca.gov.sa):** قوائم `News` و`Issuances` و`Announcement` و`StandardsAndPronouncements` عبر `/_api/web/lists/getbytitle('<List>')/items` بترويسة `Accept: application/json; odata=verbose`، وكلها أعادت HTTP 200 JSON (News 266,011 بايت/20 عنصرًا، Issuances 32,591/11، Announcement 16,963/4، Standards 6,291/2).
- **الإدراج والصفحات:** `https://gca.gov.sa/` يعيد 200 (`final=https://gca.gov.sa/Pages/homePage.aspx`، 50,473 بايت). `profile.discovered` يضم ثلاثة روابط تفاصيل أخبار وثلاثة ملفات PDF (مثل `ViewNewsDetails.aspx?newsId=1143` و`Nashra46.pdf` بحجم 15,966,923 بايت و`GCA_Majalah_45.pdf` بحجم 22,459,198 بايت)، لكنها غير محمّلة آليًا؛ `inspect_websites.py` يستبعد `.pdf` عبر `EXCLUDE_EXT`.
- **الخلاصات/الخرائط:** `/rss.xml` و`/feed` يعيدان 404 ولا يوجد gca في `_data/feeds.json`. `sitemap.xml` يعيد 200 (355 بايت) كفهرس لـ `sitemap0.xml` و`sitemap_mobile0.xml` وكلاهما `urlset` فارغ (161 بايت).
- **المجمّعات:** `gca` يظهر في `_data/bawadir_window.json` بـ14 عنصرًا (regulator=gca) وفي `docs/COVERAGE.md` وصفحة `https://bawadir.io/en/regulators/gca` الحية (HTTP 200). لا وجود له في `_data/arbiter_items.json` أو `_data/watch_state.json` (rufof).

## Robots.txt

`https://gca.gov.sa/robots.txt` أعاد HTTP 200 `text/plain` بطول 136 بايت وTLS متحقق (`ssl_verify_result=0`)، ونصه الحرفي:

```
User-agent: *

Disallow: /_layouts/
Disallow: /_vti_bin/
Disallow: /_catalogs/


Sitemap: https://www.gca.gov.sa:443/sitemap.xml
```

`https://www.gca.gov.sa/robots.txt` يعيد نفس المحتوى (HTTP 200، 136 بايت). لا توجد قواعد UA خاصة ولا `Crawl-delay`. وفق RFC 9309 longest-match تنطبق مجموعة `*` على `common.UA` (Chrome/122) وcurl. جميع المسارات النشطة (`/_api/web/lists/getbytitle(...)/items`، `/`، `/Pages/homePage.aspx`، `/Pages/ViewNewsDetails.aspx`، `/Lists/.../Attachments/...`، `/sitemap.xml`) لا تطابق أي `Disallow`؛ أطول قاعدة مطابقة هي السماح الضمني `Allow: /`، لذلك كلها **Allowed** ولا يوجد أي مسار نشط **Disallowed**. المسارات المحظورة فقط `/_layouts/` و`/_vti_bin/` و`/_catalogs/` ولا يستدعيها أي سكربت.

## Terms of Service

صفحتا التذييل الرسميتان:
- «الشروط والأحكام» `https://gca.gov.sa/Pages/TermsAndConditions.aspx` (HTTP 200، 69,365 بايت) — القشرة HTML والمحتوى يُحمّل عبر `TermsAndConditions.js` من `/Lists/AboutDewan` (`ComponentName='Terms and Conditions'`) و`/Lists/Tabs` (Tabs 21–27).
- «سياسة الخصوصية» `https://gca.gov.sa/Pages/privacy.aspx` (HTTP 200، 69,068 بايت) — يُحمّل عبر `Privacy/privacy.js` من `AboutDewan` و`Tabs` (15–20 و46)، وهي للبيانات الشخصية.

قرئت القائمتان حيًا عبر REST. لا يرد أي منع صريح للزحف/الحصد الآلي أو bots/scraping/crawling/data mining، ولا توجد شروط API أو ترخيص بيانات مفتوحة منفصل. لكن ثمة بنود ملكية فكرية ملزمة:
- **حقوق الملكية (Tabs Id=17):** «إن حقوق الطبع والنشر والمعلومات والمواد المتوفرة والموجودة على موقع الديوان العام للمحاسبة هي أصول تعود ملكيتها للديوان، ويمنع منعًا باتًا نسخها أو نشرها أو استخدامها بطريقة تخالف ما نشرت لأجله، أو أن تستغل لأهداف ومصالح شخصية دون إذن رسمي مسبق من الديوان، وفي حالات الإستخدام النظامي؛ يجب الإشارة إلى الديوان العام للمحاسبة كمصدر لتلك المعلومات».
- **حماية الموقع (Id=16):** يحظر «محاولات الوصول غير المصرح بها إلى هذا الموقع».
- **الشروط العامة للاستخدام (Id=21):** الدخول إلى أي صفحة موافقة غير مشروطة على الشروط.
- **حقوق الطبع للمجلة (Id=39):** «جميع حقوق الطبع والنشر محفوظة للديوان العام للمحاسبة ... ولا يجوز إعادة طبع أي جزءٍ من الأعمال العلمية المقبولة للنشر في المجلة ... دون موافقةٍ مسبقةٍ من الديوان، إلا في حالات الاقتباس المحدود بهدف الدراسة والبحث العلمي، مع وجوب ذكر المرجع».

## Findings

- robots.txt يسمح بجميع المسارات النشطة؛ لا يوجد أي مسار Disallowed.
- الشروط لا تحظر الحصد الآلي صراحةً، لكنها تقيد النسخ/النشر المخالف للغرض أو لأهداف شخصية دون إذن رسمي وتوجب الإسناد، وتمنع إعادة إنتاج أعمال المجلة إلا للاقتباس المحدود.
- الجالب يستخدم SharePoint REST API الرسمية العامة المجهولة التي تعتمد عليها واجهة الموقع نفسها (مسموحة في robots.txt)، دون تجاوز CAPTCHA/تسجيل دخول/WAF/paywall أو ترويسات Origin/Referer.
- `common.UA` متصفح Chrome/122 مزيف غير وصفي، و`common.fetch_page` لا يفحص robots.txt/Crawl-delay برمجيًا، مع أن gca.gov.sa يجتاز TLS طبيعيًا (`ssl_verify_result=0`، `tls_insecure=false`) ولم يُستخدم `curl -k`.
- الوتيرة منخفضة: كاش 900 ثانية، retries=1، `$top` محدود، معالجة متسلسلة لمصادر الجهة، ولا تنزيل PDF.
- الأرشيف الحالي لا يحوي أي عنصر أو PDF/HTML مصدره gca.gov.sa؛ لذلك لا توجد إعادة استضافة قائمة، لكن أي أرشفة/نشر كامل مستقبلي للمرفقات أو أعداد المجلة يتطلب مراجعة/إذنًا.
- **GLOBAL/SHARED:** `gca` يظهر في لقطة بوادر (14 عنصرًا)، و`bawadir_probe.py` يخالف البند 8(b) من شروط بوادر («scrape, crawl, or use any robot or automated means to access the Service») والبند 8(a)؛ هذه مسألة مشتركة لتدقيق `id=bawadir` (noncompliant) ولا تحدد حكم gca لوجود جالب رسمي مباشر.

## Verdict

**conditional** — لا يوجد تعارض مع robots.txt ولا منع صريح للحصد الآلي في شروط gca، والسلوك الحالي مهذب ولا يعيد نشر محتوى الديوان. لكن المخاطر قابلة للإدارة وتستوجب تعديلات: UA مزيف، عدم فحص robots/Crawl-delay برمجيًا، وقيود حقوق الملكية وحقوق طبع المجلة على أي إعادة نشر مستقبلية، إضافة إلى مخالفة مجمّع بوادر المشتركة (GLOBAL/SHARED).

## Required changes / Mitigations

**مطلوب:**
1. إضافة فحص robots.txt وفق RFC 9309 (مطابقة UA + longest-match + wildcards) واحترام Crawl-delay برمجيًا في `common.fetch_page` و`inspect_websites.py` و`verify_site_profile.py` و`probe_authorities.py`.
2. استبدال UA المزيف Chrome/122 بوكيل وصفي مثل `t3meem-archive/1.0 (+contact)` وإبقاء الترويسات في الحد الأدنى.
3. عدم إعادة نشر/استضافة PDF كاملة (خاصة المجلة والنشرات والمعايير) أو HTML كامل علنًا دون إذن رسمي مسبق؛ الاكتفاء بالبيانات الوصفية/مقتطف قصير مع ذكر «الديوان العام للمحاسبة (GCA)» ورابط المصدر.
4. تسجيل مخالفة بوادر 8(b)/8(a) ضمن تدقيق `id=bawadir` وتصحيح `bawadir_probe.py` ونشر اللقطة هناك.

**تخفيفات:**
- البقاء على واجهات REST الأربع المسموحة فقط وعدم تفعيل أي endpoint آخر.
- إبقاء `insecure_fallback` صريحًا ومسجلًا (دون استخدامه فعليًا لأن TLS سليم لـ gca).
- الحفاظ على الوتيرة المنخفضة وعدم تنزيل المرفقات، وتجنب أي استخدام تجاري أو إيحاء برعاية رسمية.
- إبقاء حصد gca مستقلًا عن مجمّع بوادر وعدم استخدام لقطة بوادر كمصدر نشر للديوان.

## Evidence quotes

- robots.txt (HTTP 200، 136 بايت): `User-agent: *` / `Disallow: /_layouts/` / `Disallow: /_vti_bin/` / `Disallow: /_catalogs/` / `Sitemap: https://www.gca.gov.sa:443/sitemap.xml` — لا Crawl-delay.
- Tabs Id=17 «حقوق الملكية»: «ويمنع منعًا باتًا نسخها أو نشرها أو استخدامها بطريقة تخالف ما نشرت لأجله، أو أن تستغل لأهداف ومصالح شخصية دون إذن رسمي مسبق من الديوان، وفي حالات الإستخدام النظامي؛ يجب الإشارة إلى الديوان العام للمحاسبة كمصدر لتلك المعلومات».
- Tabs Id=16 «حماية الموقع»: «ويمنع منعًا باتًا إجراء محاولات الوصول غير المصرح بها إلى هذا الموقع، أو أي من مكوناته وأنظمته».
- Tabs Id=39 «حقوق الطبع والنشر»: «ولا يجوز إعادة طبع أي جزءٍ من الأعمال العلمية المقبولة للنشر في المجلة ... دون موافقةٍ مسبقةٍ من الديوان، إلا في حالات الاقتباس المحدود بهدف الدراسة والبحث العلمي، مع وجوب ذكر المرجع».
- News API: `https://gca.gov.sa/_api/web/lists/getbytitle('News')/items?...` → HTTP 200 `application/json;odata=verbose` 266,011 بايت.
- sitemap.xml: `sitemapindex` يشير إلى `https://www.gca.gov.sa:443/sitemap0.xml` و`sitemap_mobile0.xml` وكلاهما `<urlset ... />` فارغ (161 بايت)؛ `/rss.xml` و`/feed` → HTTP 404.
- بوادر (GLOBAL/SHARED): `https://bawadir.io/en/terms` البند 8(b) «scrape, crawl, or use any robot or automated means to access the Service»؛ `_data/bawadir_window.json` فيه 14 عنصرًا `regulator=gca`.

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id gca
```
