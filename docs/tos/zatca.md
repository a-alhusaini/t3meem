# ToS & robots audit — zatca (هيئة الزكاة والضريبة والجمارك)

- **id:** `zatca`
- **authority:** هيئة الزكاة والضريبة والجمارك (ZATCA)
- **listing:** https://zatca.gov.sa/ar/MediaCenter/News/Pages/default.aspx
- **audited:** 2026-12-26
- **verdict:** **noncompliant** (in-use RSS path `/_layouts/15/feed.aspx` is Disallowed by robots.txt; public full-HTML rehosting conflicts with Terms of Use)

## Approach

راجعنا `_data/fetch_profiles/zatca.json`، `docs/fetch/zatca.md`، مدخل `zatca` في `_data/authorities.json`، مدخل `zatca_rss` في `_data/feeds.json`، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، جميع السكربتات ذات الصلة: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، `harvest_feeds.py`، `probe_authorities.py`، ومكوّنات المجمّعات (`bawadir_probe.py`، `harvest_arbiter.py`، `watch_indexes.py`) مع فحص لقطة بوادر وسجل أر بيتر/رفوف. أُجري الفحص الحي عبر `curl` وPython على robots.txt والصفحات والشروط والـ JSON APIs والخلاصة وsitemap.

**جرد المصادر المستخدمة فعليًا:**
- `zatca.gov.sa` — البروفايل الرسمي (HTML ثابت): `/ar/RulesRegulations/Taxes/Pages/WithholdingTax.aspx`، `/ar/RulesRegulations/Taxes/Pages/excise-tax.aspx`، `/ar/RulesRegulations/Taxes/Pages/ZakatRegulations.aspx`؛ روابط PDF مكتشفة تحت `/ar/RulesRegulations/Taxes/Documents/` و`/ar/RulesRegulations/InformationExchange/CircularsDocuments/`.
- `zatca.gov.sa` — واجهات JSON عبر SharePoint handler غير موثق: `/ar/_LAYOUTS/15/GAZTInternet/PortalHandler.ashx?op=LoadItems` لـ `Taxes/Pages`، `Elan/Pages`، `CircularsDocuments`، `News/Pages` (HTTP 200 application/json بأحجام 22,485 / 150,578 / 4,963 / 574,479 bytes).
- `zatca.gov.sa` — صفحات القوائم والأخبار: `/ar/MediaCenter/News/Pages/default.aspx` (listing)، `/ar/MediaCenter/Elan/Pages/default.aspx`، وصفحتا العنصرين المؤرشفين `/ar/MediaCenter/News/Pages/Domestic-Minimum-Top-Up-Tax-on-MNEs.aspx` و`/ar/MediaCenter/Elan/Pages/Government-Announcement-18-Nov-2026.aspx`، وصفحتان مكتشفتان في الفحص `/ar/MediaCenter/News/Pages/Submit-VAT-Return-for-Nov-2026.aspx` و`/ar/MediaCenter/Pages/default.aspx`.
- `zatca.gov.sa` — خلاصة RSS في `_data/feeds.json`: `https://zatca.gov.sa/_layouts/15/feed.aspx?xsl=1&web=...` (تُجلب عبر `harvest_feeds.py` الذي يستدعيه `monitor.py`).
- `zatca.gov.sa` — sitemap: `/sitemap.xml` → `sitemap0.xml` و`sitemap_mobile0.xml` (كلاهما `urlset` فارغ).
- `bawadir.io` (مجمّع مشترك): `bawadir_probe.py` يسحب `/en/regulators` و`/en/regulators/zatca?...`، ولقطة `_data/bawadir_window.json` تضم 18 عنصر `regulator=zatca` تُقرأ في `coverage_audit.py`.
- `eservices.zatca.gov.sa`: مضيف مذكور في docs/sources.md/backlog فقط وغير مستخدم في أي سكربت؛ robots.txt يعيد 404. لا استخدام لـ arbiter أو rufof لـ zatca (لا عناصر zatca في `_data/arbiter_items.json`، وwatch_indexes يغطي خمس جهات أخرى).

## Robots.txt

`https://zatca.gov.sa/robots.txt` يعيد **HTTP 200** (`text/plain`، 134 bytes):

```text
User-agent: *

Disallow: /_layouts/
Disallow: /_vti_bin/
Disallow: /_catalogs/


Sitemap: https://zatca.gov.sa:443/sitemap.xml
```

- **Crawl-delay:** لا يوجد (null).
- **تقييم RFC 9309 (longest-match، مطابقة المسار SHOULD case-sensitive):**
  - **مسموح:** مسارات البروفايل كلها تبدأ بـ `/ar/` — صفحات HTML `/ar/RulesRegulations/...`، واجهات `/ar/_LAYOUTS/15/GAZTInternet/PortalHandler.ashx?...`، PDFs تحت `/ar/...`، الإدراج `/ar/MediaCenter/...`، و`/sitemap.xml`. لا تبدأ بأي بادئة محظورة، فلا تنطبق قاعدة Disallow والافتراضي مسموح. ينطبق هذا على كلٍّ من `common.UA` (Chrome/122) و`User-Agent: Mozilla/5.0` في البروفايل لأن كليهما يطابق `User-agent: *`.
  - **محظور:** `https://zatca.gov.sa/_layouts/15/feed.aspx?...` (مدخل `zatca_rss` في `_data/feeds.json`) يطابق `Disallow: /_layouts/` — أطول قاعدة مطابقة — لذا هو **Disallowed** لكل UA يطابق `*`. لا توجد Allow أطول.
- `https://www.zatca.gov.sa/robots.txt` يعيد 200 بنفس 134 bytes؛ `https://eservices.zatca.gov.sa/robots.txt` يعيد 404 (غير مستخدم في السكربتات).

## Terms of Service

الشروط الرسمية موجودة حية على:

- **`https://zatca.gov.sa/ar/Pages/Terms.aspx`** — HTTP 200، `text/html`، 318,152 bytes، العنوان **«شروط الاستخدام»**، آخر تحديث 09 يونيو 2026.
- **`https://zatca.gov.sa/en/Pages/Terms.aspx`** — HTTP 200، `text/html`، 312,496 bytes، العنوان **«Terms of Use»**، آخر تحديث 26 Aug 2026.
- **`https://zatca.gov.sa/ar/Pages/PrivacyPolicy.aspx`** — HTTP 200، 344,055 bytes، العنوان **«سياسة الخصوصية»**، آخر تحديث 29 يناير 2025؛ تنص على أنها «جزءًا لا يتجزأ من شروط وأحكام استخدام الموقع». (رابط الصفحة الرسمية الظاهر في التذييل هو سياسة الخصوصية؛ صفحة الشروط غير مرتبطة من التذييل لكنها صفحة رسمية حية.)

**النتائج:** لا يوجد نص صريح يمنع الحصد/الزحف/الروبوتات/data mining. لكن «قيود استخدام البوابة» تمنع اعتراض التشغيل والتحميل غير المعقول، و«حقوق الملكية» تقصر الاستفادة على الاستخدام الشخصي وغير الربحي مع الإسناد وتمنع النسخ/التوزيع/العرض العلني للجمهور أو تجاريًا دون موافقة خطية مسبقة. كما يمنع بند الروابط نقل/نسخ محتويات البوابة أو إنشاء روابط إلا وفق ضوابط معينة. لا توجد شروط API منشورة لواجهة `PortalHandler.ashx` غير الموثقة.

**شروط bawadir.io (GLOBAL/SHARED):** `https://bawadir.io/en/terms` (HTTP 200، 23,919 bytes، Effective 29 August 2026) البند 8 «Acceptable use» يمنع صراحةً `scrape, crawl, or use any robot or automated means` (8b) والنسخ/إعادة النشر/التوزيع خارج الاستخدام الداخلي (8a). يُسجّل ذلك كمسألة مشتركة لأن `bawadir_probe.py` هو المستخدم للبوابة وليس أصل الحكم هنا.

## Findings

1. **مخالفة robots قائمة:** `harvest_feeds.py` يجلب كل مدخل في `_data/feeds.json`؛ مدخل `zatca_rss` هو `/_layouts/15/feed.aspx?...` المحظور بـ `Disallow: /_layouts/`. `monitor.py` (الخطوة 8) يستدعي `harvest_feeds.py` تلقائيًا، و`ci.sh` يشغّل `monitor.py`. الجلب الفعلي أعاد HTTP 200 text/xml (12–14KB) مع انقطاع `curl (56) OpenSSL unexpected eof`، لكن الطلب نفسه يقع على مسار محظور.
2. **لا احترام برمجي لـ robots/Crawl-delay:** لا `common.py` ولا `inspect_websites.py` ولا `harvest_feeds.py` يقرأ robots.txt؛ السماح للمسارات الرسمية حالياً صدفةً.
3. **User-Agent مزيف:** `common.UA` هو Chrome/122، والبروفايل يفرض `User-Agent: Mozilla/5.0` (غير وصفيين، لا يذكر t3meem أو جهة اتصال).
4. **TLS:** `common.fetch_page` فيه fallback إلى `curl -k` عند أخطاء الشهادات، لكنه **لم يُستخدم** مع zatca (TLS العادي ناجح، `tls_insecure=false`).
5. **واجهات غير موثقة:** `PortalHandler.ashx?op=LoadItems` تحت `/ar/_LAYOUTS/15/GAZTInternet/` هي SharePoint handler مخصصة وغير موثقة بلا شروط API عامة؛ تُستخدم لفهرسة مئات العناصر. (المسار يبدأ `/ar/_LAYOUTS/` فلا يطابق `Disallow: /_layouts/`.)
6. **إعادة استضافة HTML كامل علنًا:** `_data/circulars.json` و`_data/manual_items.json` يحتويان عنصرين لـ zatca مع `assets/html/zatca-topup-tax.html` (~254KB) و`assets/html/zatca-1118.html` (~250KB) — نسخ كاملة من الصفحتين مع source رسمي وإسناد. هذا يلامس منع «نسخ… أو العرض علنًا… للجمهور… دون الحصول على الموافقة الخطية المسبقة».
7. **لا تنزيل PDF تلقائي:** `inspect_websites.py` يستبعد `.pdf` عبر `EXCLUDE_EXT`؛ الروابط تبقى للتنزيل/الأرشفة اليدوية. لا توجد حالياً PDFs لـ zatca في `assets/pdf/`.
8. **سلوك الطلبات:** ~7 مصادر بروفايل + حتى صفحتين مكتشفتين لكل دورة، thread pool 12 على مستوى الجهات مع معالجة متسلسلة لكل جهة، كاش 900 ثانية، retries=1؛ لا WAF/CAPTCHA/login/paywall bypass ولا ترويسات خفية.
9. **sitemap فارغ:** `sitemap.xml` يشير إلى `sitemap0.xml` و`sitemap_mobile0.xml` وكلاهما `urlset` فارغ (0 رابط).
10. **GLOBAL/SHARED (لا يحدد الحكم):** `bawadir_probe.py` يزحف آليًا إلى bawadir.io بما فيه `regulator=zatca` (18 عنصرًا في `_data/bawadir_window.json`) مخالفًا البند 8(b) ويلامس 8(a)؛ يُحال إلى تدقيق المجمّعات. arbiter/rufof غير مستخدمين لـ zatca.

## Verdict

**noncompliant** — المسارات الرسمية للبروفايل (`/ar/...`) مسموحة في robots.txt، ولكن هناك **مسار مستخدم فعليًا محظور صراحةً**: خلاصة RSS في `_data/feeds.json` (`https://zatca.gov.sa/_layouts/15/feed.aspx?...`) تطابق `Disallow: /_layouts/` وتُجلب آليًا عبر `harvest_feeds.py` الذي يستدعيه `monitor.py`/`ci.sh`، دون أي فحص robots. إضافةً إلى ذلك، شروط الاستخدام تمنع نسخ/عرض المحتوى علنًا للجمهور دون موافقة خطية مسبقة، والمشروع يعيد نشر نسختين HTML كاملتين علنًا في `assets/html/`. وفق قواعد التصنيف، وجود مسار robots محظور مستخدم فعليًا يوجب `noncompliant`.

## Required changes / Mitigations

**مطلوب لإزالة عدم الامتثال:**
1. إزالة مدخل `zatca_rss` من `_data/feeds.json` أو إيقاف جلب `/_layouts/15/feed.aspx`؛ عدم إرسال أي طلب إلى مسار يبدأ `/_layouts/` (أو `/_vti_bin/` أو `/_catalogs/`).
2. إضافة فحص `robots.txt` برمجيًا (RFC 9309) في `common.fetch_page` قبل الطلب وتخطي/تسجيل أي مسار محظور مع احترام `Crawl-delay` إن وجد.
3. حذف نسختي HTML الكاملتين من `assets/html/` أو تقليصهما إلى بيانات وصفية/مقتطف قصير مع رابط المصدر والإسناد، أو الحصول على موافقة خطية مسبقة من الهيئة قبل النشر العلني للنسخ الكاملة (بند حقوق الملكية في `/ar/Pages/Terms.aspx`).
4. استبدال UA المزيف بمعرّف وصفي يذكر t3meem والغرض وجهة اتصال، وتقييد/تسجيل سقوط TLS `-k` بدل تفعيله الصامت.
5. مراجعة الاعتماد على `PortalHandler.ashx` غير الموثق تحت `/ar/_LAYOUTS/15/` والاكتفاء بالمصادر العلنية أو طلب توضيح من الهيئة، مع إبقاء المعدل منخفضًا وعدم تنزيل PDF تلقائيًا.

**تخفيفات (لم تُعدّل أي سكربتات في هذه المهمة):**
- الإبقاء على ~7 طلبات HTML/JSON لكل دورة + صفحتين مكتشفتين، كاش 900s، retries=1، بلا زحف كامل عبر API.
- الإبقاء على رابط المصدر الرسمي والإسناد وعدم التعديل أو الإيحاء برعاية رسمية والامتناع عن الاستخدام التجاري.
- GLOBAL/SHARED: إيقاف `bawadir_probe.py` أو الحصول على إذن من bawadir.io وعدم نسخ/إعادة توزيع محتواه خارج الاستخدام الداخلي.

## Evidence quotes

```text
# https://zatca.gov.sa/robots.txt (HTTP 200, text/plain, 134 bytes)
User-agent: *

Disallow: /_layouts/
Disallow: /_vti_bin/
Disallow: /_catalogs/


Sitemap: https://zatca.gov.sa:443/sitemap.xml
```

```text
# https://zatca.gov.sa/_layouts/15/feed.aspx?... (HTTP 200 text/xml 12–14KB; curl exit 56 unexpected eof)
<?xml version="1.0" encoding="utf-8"?><rss version="2.0"><channel><title>هيئة الزكاة والضريبة والجمارك</title>...
# Path /_layouts/15/feed.aspx matches Disallow: /_layouts/ → Disallowed
```

```text
# https://zatca.gov.sa/ar/Pages/Terms.aspx (HTTP 200, 318,152 bytes, «شروط الاستخدام», آخر تحديث 09 يونيو 2026)
استخدام أي وسيلة، أو برنامج، أو إجراء لاعتراض، أو محاولة اعتراض التشغيل الصحيح لبوابة هيئة الزكاة والضريبة والجمارك.
القيام بأي إجراء يفرض حملًا غير معقول أو كبيرًا أو بصورة غير مناسبة على البنية التحتية لبوابة هيئة الزكاة والضريبة والجمارك.
```

```text
# https://zatca.gov.sa/ar/Pages/Terms.aspx — حقوق الملكية
فيسمح فقط للمستخدم الشخصي وللاستخدام غير الربحي بالاستفادة من محتوى البوابة وأي معلومات منشورة عليها، مع ضرورة الإشارة إلى أن بوابة هيئة الزكاة والضريبة والجمارك هي مصدر ذلك المحتوى وتلك المعلومات.
وعلى الجانب الآخر لا يجوز بأي شكل من الأشكال بيع، أو ترخيص، أو تأجير، أو تعديل، أو نسخ، أو استنساخ، أو إعادة طبع، أو تحميل، أو إعلان، أو نقل، أو توزيع، أو العرض علنًا، أو تحرير، أو إنشاء أعمال مشتقة من أي مواد أو محتويات من هذه البوابة للجمهور أو لأغراض تجارية دون الحصول على الموافقة الخطية المسبقة من هيئة الزكاة والضريبة والجمارك بالمملكة العربية السعودية.
ويمنع منعًا باتًا أي تعديل لأي من محتويات البوابة.
```

```text
# https://zatca.gov.sa/en/Pages/Terms.aspx (HTTP 200, 312,496 bytes, «Terms of Use», last update 26 Aug 2026)
Furthermore, it is not allowed under any circumstances to sell, license, rent, modify, copy, imitate, re-print, download, advertise, transfer, distribute, publicly display, edit, or create works derived from any of this portal's materials or content for audience or commercial purposes without obtaining a previous written acceptance from the Zakat, Tax and Customs Authority (ZATCA) in the Kingdom of Saudi Arabia.
```

```text
# https://zatca.gov.sa/ar/Pages/PrivacyPolicy.aspx (HTTP 200, 344,055 bytes, آخر تحديث 29 يناير 2025)
وتعد سياسة الخصوصية هذه جزءًا لا يتجزأ من شروط وأحكام استخدام الموقع وجميع المنصات والتطبيقات التابعة له والخدمات المباشرة الموجودة على الموقع.
```

```text
# https://zatca.gov.sa/ar/_LAYOUTS/15/GAZTInternet/PortalHandler.ashx?op=LoadItems&listUrl=/ar/RulesRegulations/Taxes/Pages&viewName=Home
HTTP 200 application/json 22,485 bytes
[{"DocIcon":"aspx","LinkFilename":"ZakatRegulations.aspx",...}]
# Other endpoints: Elan 150,578 bytes; CircularsDocuments 4,963 bytes; News 574,479 bytes
```

```text
# https://zatca.gov.sa/sitemap.xml (HTTP 200, 351 bytes)
<sitemapindex ...><sitemap><loc>https://zatca.gov.sa:443/sitemap0.xml</loc></sitemap><sitemap><loc>https://zatca.gov.sa:443/sitemap_mobile0.xml</loc></sitemap></sitemapindex>
# sitemap0.xml (161 bytes) and sitemap_mobile0.xml (225 bytes) are empty <urlset/> (0 URLs)
```

```text
# https://zatca.gov.sa/ar/MediaCenter/News/Pages/Domestic-Minimum-Top-Up-Tax-on-MNEs.aspx (HTTP 200, 254,516 bytes)
assets/html/zatca-topup-tax.html (254,498 bytes) وassets/html/zatca-1118.html (250,747 bytes)
# Full HTML clones of two official pages republished publicly; source/entity attribution present
```

```text
# https://bawadir.io/en/terms (HTTP 200, 23,919 bytes, Effective 29 August 2026) — GLOBAL/SHARED
8. Acceptable use — You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id zatca
```
