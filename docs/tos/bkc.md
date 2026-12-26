# ToS & robots audit — bkc (لجنة الإفلاس — إيسار / BKC)

- **id:** `bkc`
- **authority:** لجنة الإفلاس (BKC)
- **listing:** https://bankruptcy.gov.sa/ar/ (→ `/ar/Pages/default.aspx`)
- **audited:** 2026-12-26
- **verdict:** **conditional** (robots allows every actively fetched path and has no Crawl-delay; ToS does not expressly ban automated crawling but restricts copying/reproduction/redistribution/public display without prior written consent; undocumented internal SharePoint/announcements endpoints, spoofed browser UA, TLS insecure fallback, and no programmatic robots/Crawl-delay enforcement; no current bkc content re-hosted; shared bawadir ToS violation recorded separately as GLOBAL/SHARED)

## Approach

راجعنا `_data/fetch_profiles/bkc.json`، `docs/fetch/bkc.md`، مدخل `bkc` في `_data/authorities.json` (method=manual)، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، و`_data/feeds.json` (لا يوجد bkc)، إضافةً إلى السكربتات ذات الصلة: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، و`bawadir_probe.py` (المجمّع الذي يحتوي bkc في لقطته)، مع التحقق من `_data/inspection_state.json` و`_data/coverage.json` و`_data/circulars.json` و`_data/manual_items.json` و`_data/bawadir_window.json`. لم يُعدَّل أي سكربت أو بروفايل.

**جرد المصادر المستخدمة فعليًا (كلها على المضيف `bankruptcy.gov.sa`):**
- `https://bankruptcy.gov.sa/ar/` → 302 إلى `https://bankruptcy.gov.sa/ar/Pages/default.aspx` (HTTP 200، 150,415 bytes) — صفحة الإدراج.
- **REST أخبار اللجنة:** `https://bankruptcy.gov.sa/ar/KnowledgeCenter/News/_api/web/lists(guid'9ff96a20-bf77-45f1-a1f8-356facfeb904')/items?$orderby=Created%20desc&$top=50` — HTTP 200 `application/atom+xml;type=feed` 347,958 bytes، 151 عنصرًا، الأحدث `P147.aspx` بتاريخ 2026-12-22.
- **واجهة الإعلانات غير الموثقة:** `https://bankruptcy.gov.sa/eservices/api/AnnouncementNewDataPagedAPI?actionType=&page=1&pageSize=15` — HTTP 200 `application/json` 9,369 bytes (TotalRecords=3528، 236 صفحة بحجم 15)، يستدعيها موقع الجهة عبر `announcementsListDate.js`.
- **REST القرارات:** `https://bankruptcy.gov.sa/ar/BankruptcyLaw/Decisions/_api/web/lists(guid'1ebe453f-c704-4340-88a3-6e8d0bcd9b8b')/items?$orderby=order0%20asc` — HTTP 200 Atom 43,882 bytes (8 قرارات).
- **REST الوثائق النظامية:** `https://bankruptcy.gov.sa/ar/BankruptcyLaw/StatutoryDocuments/_api/web/lists(guid'6cf069b8-42f0-407b-b4a3-313a00451eaf')/items?$orderby=Modified%20desc` — HTTP 200 Atom 151,361 bytes (23 صفحة).
- **احتياط HTML:** `https://bankruptcy.gov.sa/ar/KnowledgeCenter/News/Pages/default.aspx` — HTTP 200 HTML 231,499 bytes، وصفحات الأخبار `P141.aspx`–`P147.aspx` (كلها 200، ~138–142KB).
- **صفحات مكتشفة:** `/ar/BankruptcyLaw/Decisions/Pages/default.aspx`، `/ar/BankruptcyLaw/StatutoryDocuments/Pages/default.aspx`، `/ar/BankruptcyLaw/SystemAndRegulations/Pages/default.aspx` (HTTP 200).
- **لا feeds/sitemap/Next/Strapi/search proxy:** `_data/feeds.json` بلا bkc؛ `sitemap.xml` المعلن في robots.txt يعيد **404** وكذلك `/ar/sitemap.xml`؛ لا RSS/Atom فعلي؛ لا `_next/data` ولا Strapi ولا SharePoint root `_api` (المسارات الفرعية فقط)، ولا download تلقائي لـ PDF في البروفايل.
- **مجمّع مشترك:** `bawadir.io` عبر `bawadir_probe.py` (`/en/regulators` و`/en/regulators/bkc?...`)، ويظهر bkc في `_data/bawadir_window.json` بثمانية بنود؛ يُدرج كمكوّن GLOBAL/SHARED فقط ولا يحدد حكم bkc. لا ذكر لـ bkc في `_data/arbiter_items.json` أو `feeds.json`.

## Robots.txt

**`https://bankruptcy.gov.sa/robots.txt`** → HTTP 200 `text/plain` (304 bytes، Last-Modified Thu, 30 Apr 2026 08:51:15 GMT):

```text
User-agent: *
Disallow: /_layouts/
Disallow: /_catalogs/
Disallow: /_vti_bin/
Disallow: /_api/
Disallow: /Forms/
Disallow: /Lists/
Disallow: /SiteAssets/
Disallow: /Style%20Library/
Disallow: /_private/
Disallow: /_controltemplates/

Allow: /

Sitemap: https://bankruptcy.gov.sa/sitemap.xml
```

**تقييم RFC 9309 (longest-match):**
- `common.UA` (Chrome/122) والطلبات الافتراضية تطابق `User-agent: *` (لا توجد مجموعة UA خاصة).
- كل المسارات المستخدمة مسموحة: `/ar/`، `/ar/Pages/default.aspx`، `/eservices/api/AnnouncementNewDataPagedAPI...`، صفحات `/ar/KnowledgeCenter/News/Pages/...`، `/ar/BankruptcyLaw/.../Pages/...`؛ أطول قاعدة مطابقة لها `Allow: /` (طول 1).
- **مهم:** قاعدة `Disallow: /_api/` تطابق فقط المسارات التي تبدأ بـ `/_api/` من جذر المضيف. مسارات REST الفرعية المستخدمة فعليًا مثل `/ar/KnowledgeCenter/News/_api/...` و`/ar/BankruptcyLaw/Decisions/_api/...` **لا تبدأ** بـ `/_api/`، لذلك لا تطابقها القاعدة وتظل مسموحة. (هذا هو سبب عدم وجود أي مسار Disallowed مستخدم.)
- لا يوجد `Crawl-delay` (null).
- `sitemap.xml` المعنون في robots.txt يعيد HTTP 404؛ غير مستخدم.
- **bawadir.io** (مكوّن مشترك): `https://bawadir.io/robots.txt` → HTTP 200 (4,099 bytes) فيها `Allow: /` و`Disallow: /api/` ومسارات signin/browse و`/*?*partial=` و`/*?*count=`؛ مسارا `/en/regulators` و`/en/regulators/bkc?...` مسموحان، بلا Crawl-delay.

## Terms of Service

الصفحات الرسمية الحية:
- **الشروط والأحكام / الاستخدام وإخلاء المسؤولية:** `https://bankruptcy.gov.sa/ar/Pages/TermsOfUse.aspx` — HTTP 200 (179,233 bytes). النسخة الإنجليزية `/en/Pages/TermsOfUse.aspx` تعيد 200 لكنها تقول «This page is not available in English, kindly refer to the Arabic version».
- **الخصوصية وسرية المعلومات:** `https://bankruptcy.gov.sa/ar/Pages/PrivacyPolicy.aspx` — HTTP 200 (170,208 bytes).
- **روابط مقترحة غير موجودة:** Terms/privacy/Disclaimer/OpenData/API الشائعة تحت `/ar/Pages/` تعيد 404 (ما عدا TermsOfUse وPrivacyPolicy).
- **تذييل الصفحة:** «© جميع الحقوق محفوظة لإيسار».

**الاقتباسات الحرفية المهمة:**
- البند (2) القيود على الاستخدام: «استخدام أية وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لبوابة لجنة الإفلاس. القيام بأي إجراء يفرض حملاً غير معقول أو كبير أو بصورة غير مناسبة على البنية التحتية لبوابة لجنة الإفلاس.»
- البند (3) الروابط إلى بوابتنا: «يمنع نقل أو نسخ أي من محتويات بوابة لجنة الإفلاس أو إنشاء أية روابط إلكترونية خاصة بها أو عرض أي منها في إطار. يمكن وضع روابط خاصة ببوابة لجنة الإفلاس في أية مواقع أخرى لا تتعارض في أهدافها وتوجهها العام مع أهداف وسياسات وأطر عمل البوابة الإلكترونية للجنة الإفلاس.»
- البند (10) حقوق الملكية: «فيسمح فقط للمستخدم الشخصي وللاستخدام غير الربحي بالاستفادة من محتوى البوابة وأية معلومات منشورة عليها مع ضرورة الإشارة إلى أن بوابة لجنة الإفلاس هي مصدر ذلك المحتوى وتلك المعلومات. وعلى الجانب الآخر فلا يجوز بأي شكل من الأشكال بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو استنساخ أو إعادة طبع أو تحميل أو إعلان أو نقل أو توزيع أو العرض بصورة علنية أو تحرير أو إنشاء أعمال مشتقة من أي مواد أو محتويات من هذه البوابة للجمهور أو لأغراض تجارية دون الحصول على الموافقة الخطية المسبقة من لجنة الإفلاس بالمملكة العربية السعودية.»
- الخصوصية: «تعتبر الخصوصية وسرية المعلومات الموضحة أدناه جزءًا من شروط استخدام البوابة الإلكترونية للجنة الإفلاس وأحكامها.»

**النتيجة:** لا يوجد منع صريح للحصد/الزحف الآلي أو bots أو data mining. يوجد قيد صريح على النسخ/إعادة الطبع/التحميل/النقل/التوزيع/العرض العلني/العمل المشتق للجمهور أو للأغراض التجارية دون موافقة خطية مسبقة، مع السماح بالاستخدام الشخصي غير الربحي والإشارة إلى المصدر. لا توجد صفحة شروط API أو بيانات مفتوحة منشورة؛ والواجهات المستخدمة (SharePoint REST الفرعية وAnnouncementNewDataPagedAPI) غير موثقة علنًا.

**شروط بوادر (GLOBAL/SHARED):** `https://bawadir.io/en/terms` (HTTP 200، 23,919 bytes، Effective 29 August 2026)، البند 8 Acceptable use:

> "You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation."

## Findings

1. **Robots متسامح:** كل مسارات `bankruptcy.gov.sa` المستخدمة مسموحة وفق RFC 9309 longest-match؛ لا `Crawl-delay`؛ `sitemap.xml` 404.
2. **الشروط لا تمنع الحصد صراحةً لكنها تقيّد إعادة النشر:** البند (10) يمنع النسخ/إعادة النشر/التوزيع/العرض العلني/الأعمال المشتقة للجمهور أو تجاريًا دون موافقة خطية مسبقة، ويسمح بالاستخدام الشخصي غير الربحي مع الإسناد؛ البند (2) يمنع الاعتراض أو الحمل غير المعقول؛ البند (3) يمنع نقل/نسخ المحتوى أو عرضه في إطار.
3. **لا توجد إعادة نشر حالية لمحتوى bkc:** `_data/circulars.json` و`_data/manual_items.json` و`_data/arbiter_items.json` و`assets/` لا تحوي عناصر bkc، و`_data/coverage.json` يسجل `auth:bkc` بندًا مستبعدًا واحدًا («لا تعاميم داخل النافذة») و0 مؤرشف. `inspect_websites.py` يخزن hash وبيانات وصفية/مرشحات فقط ولا يحفظ أو يعيد نشر HTML/PDF كامل. لذا لا توجد مخالفة نشطة الآن.
4. **واجهات داخلية غير موثقة:** البروفايل يستخدم SharePoint REST على مسارات `_api` فرعية وواجهة `AnnouncementNewDataPagedAPI` المستدعاة من JS الموقع؛ هي قراءة علنية 200 بدون مصادقة، لكنها غير موثقة في شروط عامة ولا يوجد ترخيص API/بيانات مفتوحة.
5. **سلوك الجلب:** `common.UA` سلسلة Chrome/122 مزيفة غير وصفية؛ لا ترويسات في البروفايل. `common.fetch_page` يفشل أولًا في التحقق ثم يعيد بـ `-k` (`tls_insecure=True`) لأن سلسلة شهادة الموقع ناقصة (curl rc 60)؛ لا يوجد تجاوز WAF/CAPTCHA/login/paywall أو ترويسات خفية. لا فحص برمجي لـ robots.txt/Crawl-delay في `common.py`/`inspect_websites.py`/`verify_site_profile.py`.
6. **الحمل مهذب حاليًا:** 5 مصادر بروفايل لكل دورة + حتى صفحتين مكتشفتين، كاش 900 ثانية، retries=1، timeout 20–35 ثانية، بلا تنزيل PDF تلقائي؛ لكن يجب عدم ترقيم 236 صفحة إعلانات أو جلب `PublishingPageContent` الكامل إلا عند الحاجة (البروفايل يوصي بـ `$select`).
7. **حقوق النشر مستقبلًا:** إذا أُضيف بند bkc لاحقًا إلى الأرشيف المنشور، فإن إعادة استضافة PDF/HTML/`PublishingPageContent` علنًا دون موافقة خطية مسبقة قد تخالف البند (10)؛ الاكتفاء بالرابط الرسمي والمقتطف القصير والإسناد «لجنة الإفلاس (إيسار)» هو المسار الآمن.
8. **GLOBAL/SHARED (لا يحدد الحكم):** `bawadir_probe.py` يسحب bawadir.io آليًا بـ UA متصفح مزيف و8 خيوط، ويشمل bkc بثمانية بنود في `_data/bawadir_window.json`؛ شروط بوادر البند 8(a)(b)(c) تمنع النسخ/إعادة النشر والحصد الآلي واستخدام المحتوى لتدريب النماذج صراحةً. هذه مخالفة مشتركة يجب معالجتها على مستوى المشروع، ولا تُستخدم لحكم bkc لأن لـ bkc بروفايلًا رسميًا مباشرًا.

## Verdict

**conditional** — لا يوجد مسار robots محظور مستخدم، ولا منع صريح للحصد الآلي في شروط bkc، ولا توجد إعادة نشر حالية لمحتوى bkc. لكن المخاطر قابلة للإدارة وتستوجب معالجة: واجهات REST/API غير موثقة، UA مزيف، TLS fallback بـ `-k`، غياب فحص robots/Crawl-delay برمجيًا، والبند (10) الذي يقيّد النسخ/إعادة النشر/العرض العلني دون موافقة خطية مسبقة (مهم لأي أرشفة مستقبلية). كما تُسجَّل مخالفة شروط بوادر كمسألة GLOBAL/SHARED منفصلة.

## Required changes / Mitigations

**Required changes:**
- قبل أي إعادة نشر علنية لمحتوى bkc (PDF/HTML كامل/`PublishingPageContent`)، الحصول على موافقة خطية مسبقة من لجنة الإفلاس أو الاكتفاء بالبيانات الوصفية والمقتطفات القصيرة ورابط المصدر الرسمي مع الإسناد «لجنة الإفلاس (إيسار)».
- استبدال `common.UA` المزيف (Chrome/122) بوكيل وصفي يذكر t3meem والغرض وجهة الاتصال، أو تعيين ترويسة `User-Agent` وصفية لطلبات `bankruptcy.gov.sa`.
- إضافة فحص `robots.txt` وتطبيق RFC 9309 (مطابقة UA + longest-match + wildcards) و`Crawl-delay` برمجيًا قبل الطلبات، ورفض المسارات Disallowed.
- تقييد/توثيق `insecure_fallback` لمضيف `bankruptcy.gov.sa` (سلسلة شهادة ناقصة) وعدم استخدام `-k` لتجاوز WAF أو حجب.
- توثيق الاعتماد على SharePoint REST الفرعي و`AnnouncementNewDataPagedAPI` كواجهات قراءة غير موثقة، وعدم ترقيم كل صفحات الإعلانات (236)؛ استخدام `$select=Id,Title,ArticleStartDate,Created,FileRef,Summary` وتفضيل صفحة الأخبار HTML عند الإمكان.
- GLOBAL/SHARED: إيقاف `bawadir_probe.py` أو الحصول على إذن من bawadir.io، وعدم إعادة توزيع محتوى بوادر أو استخدامه لتدريب النماذج.

**Mitigations:**
- الإبقاء على حجم الطلبات المنخفض (5 مصادر بروفايل + صفحات قليلة، كاش 900s، retries=1، بلا تنزيل PDF تلقائي) وعدم توسيع الزحف.
- ربط كل عنصر بمصدره الرسمي والإشارة إلى «لجنة الإفلاس (إيسار)» وعدم التعديل أو الإيحاء برعاية رسمية.
- عدم تجاوز مصادقة/CAPTCHA/WAF، والاعتماد فقط على القراءة العلنية؛ ومراجعة robots والشروط دوريًا (تاريخ التدقيق 2026-12-26).
- التحقق يدويًا من أي بند bkc قبل أرشفته وتقييم حقوق إعادة النشر بموجب البند (10) قبل النشر العام.

## Evidence quotes

- **robots.txt** (`https://bankruptcy.gov.sa/robots.txt`, HTTP 200, 304 bytes): `User-agent: *` / `Disallow: /_api/` ... `Allow: /` / `Sitemap: https://bankruptcy.gov.sa/sitemap.xml` — لا `Crawl-delay`.
- **Terms of Use** (`https://bankruptcy.gov.sa/ar/Pages/TermsOfUse.aspx`, HTTP 200): «فيسمح فقط للمستخدم الشخصي وللاستخدام غير الربحي بالاستفادة من محتوى البوابة ... مع ضرورة الإشارة إلى أن بوابة لجنة الإفلاس هي مصدر ذلك المحتوى ... فلا يجوز بأي شكل من الأشكال ... نسخ ... أو إعادة طبع ... أو نقل أو توزيع أو العرض بصورة علنية ... للجمهور أو لأغراض تجارية دون الحصول على الموافقة الخطية المسبقة من لجنة الإفلاس».
- **Terms of Use (استخدام/حمل):** «القيام بأي إجراء يفرض حملاً غير معقول أو كبير أو بصورة غير مناسبة على البنية التحتية لبوابة لجنة الإفلاس».
- **Privacy** (`/ar/Pages/PrivacyPolicy.aspx`, HTTP 200): «تعتبر الخصوصية وسرية المعلومات الموضحة أدناه جزءًا من شروط استخدام البوابة الإلكترونية للجنة الإفلاس وأحكامها.»
- **Footer:** «© جميع الحقوق محفوظة لإيسار».
- **Live endpoints:** REST أخبار 200 (347,958 bytes)، Announcement API 200 (9,369 bytes)، قرارات 200 (43,882 bytes)، وثائق نظامية 200 (151,361 bytes)، صفحة أخبار HTML 200 (231,499 bytes)، sitemap.xml 404.
- **TLS:** `curl` متحقق يفشل `rc=60` «SSL certificate problem: unable to get local issuer certificate»؛ `common.fetch_page` ينجح بـ `tls_insecure=True`.
- **Bawadir Terms** (`https://bawadir.io/en/terms`, HTTP 200): «You agree not to: ... (b) scrape, crawl, or use any robot or automated means to access the Service» — GLOBAL/SHARED.

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id bkc
```
