# ToS & robots audit — chi (مجلس الضمان الصحي)

- **id:** `chi`
- **authority:** مجلس الضمان الصحي (Council of Health Insurance — CHI)
- **listing:** https://www.chi.gov.sa/Rules/Pages/DecisionsCirculars.aspx
- **audited:** 2026-12-26
- **verdict:** **conditional** (robots allows every in-use path; ToS does not expressly ban scraping, but limits public/commercial reproduction and requires attribution; UA is spoofed, TLS uses a silent `-k` fallback, robots/Crawl-delay are not enforced programmatically, and the SharePoint `_api` endpoint is undocumented)

## Approach

راجعنا `_data/fetch_profiles/chi.json`، `docs/fetch/chi.md`، مدخل `chi` في `_data/authorities.json` (method=manual, bawadir_id=cchi)، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، وكل السكربتات التي تلامس الموقع: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، إضافةً إلى `probe_authorities.py`. تحققنا حيًا عبر `curl`/Python من robots.txt، والصفحة الرسمية، وواجهة SharePoint REST، وملف PDF نموذجي، وsitemap، وصفحات شروط الاستخدام والخصوصية والبيانات المفتوحة واتفاقية مستوى الخدمة، و`_data/feeds.json`، ولقطة بوادر.

**جرد المصادر المستخدمة فعليًا (المضيف الوحيد: `www.chi.gov.sa`):**
- **واجهة JSON (SharePoint REST):** `https://www.chi.gov.sa/Rules/_api/web/getfolderbyserverrelativeurl('DecisionsCirculars')/files?$expand=ListItemAllFields&$select=ListItemAllFields/Title,ListItemAllFields/Modified,ServerRelativeUrl,Name,ListItemAllFields/DisplayTag` — تعيد HTTP 200 `application/json;odata=verbose` بحجم 61,854 bytes و`d.results` بعدد 56 ملفًا.
- **صفحة القرارات والتعاميم (HTML):** `https://www.chi.gov.sa/Rules/Pages/DecisionsCirculars.aspx` — HTTP 200 `text/html` بحجم 242,744 bytes، العنوان «القرارات والتعاميم - مجلس الضمان الصحي».
- **ملفات PDF:** 56 ملفًا تحت `/Rules/DecisionsCirculars/` (أمثلة البروفايل: `doc53.pdf`، `doc5.pdf`، `doc40.pdf`، `doc17.pdf`، `doc9.pdf`). جلب `doc53.pdf` أعاد HTTP 200 `application/pdf` بحجم 104,441 bytes يبدأ بـ `%PDF-1.7`. البروفايل يخزن روابطها ولا تنزلها `inspect_websites.py` تلقائيًا (`EXCLUDE_EXT` يتضمن `.pdf`).
- **صفحات مكتشفة يتتبعها الفحص:** `/Rules/Pages/default.aspx` و`/Rules/Pages/laws-regulations.aspx` (حتى صفحتين لكل دورة حسب `inspection_state.json`).
- **Sitemap:** `https://www.chi.gov.sa/sitemap.xml` يعيد 301 ثم 200 `text/xml` عبر `/seo/sitemap.xml` (19,200 bytes، 130 رابطًا تشمل صفحة القرارات). robots.txt يشير إليه لكن لا سكربت لـ chi يستخدمه.
- **الخلاصات:** لا يوجد أي مدخل لـ chi في `_data/feeds.json`؛ `authority_probe.json` يسجل `https://www.chi.gov.sa/Help/Pages/SiteMap.aspx` كإشارة فقط وليست RSS/Atom.
- **التغطية/المجمّعات:** `coverage.json` يحتوي `auth:chi` (فحص يدوي، بلا مرشحين داخل النافذة)؛ لا عنصر لـ chi في `_data/arbiter_items.json`، ولا عنصر `regulator=cchi` في `_data/bawadir_window.json`، و`watch_indexes.py` يغطي خمس جهات أخرى فقط.

## Robots.txt

`https://www.chi.gov.sa/robots.txt` يعيد **HTTP 200** (`text/plain`، 177 bytes):

```text
User-agent: *

Disallow: /_layouts/
Disallow: /_vti_bin/
Disallow: /_catalogs/
Disallow: /Homehold.aspx
Disallow: /*.svg$

Sitemap: https://www.chi.gov.sa:443/sitemap.xml
```

`https://chi.gov.sa/robots.txt` يعيد 301 إلى `https://www.chi.gov.sa/robots.txt` ثم 200 بنفس الملف. لا يوجد `Allow` ولا `Crawl-delay` (null). جلب robots.txt دون `-k` يفشل بـ `curl: (60) SSL certificate problem: unable to get local issuer certificate`.

**تقييم RFC 9309 (longest-match، مطابقة المسار):**
- مجموعتا UA — `common.UA` (`Mozilla/5.0 ... Chrome/122.0 Safari/537.36`) و`User-Agent: Mozilla/5.0` في البروفايل — تطابقان `User-agent: *` (لا توجد مجموعة خاصة).
- **مسموح:** صفحة `/Rules/Pages/DecisionsCirculars.aspx`، واجهة `/Rules/_api/web/getfolderbyserverrelativeurl('DecisionsCirculars')/files?...` (تبدأ `/Rules/` وليست `/_layouts/` أو `/_vti_bin/` أو `/_catalogs/`)، ملفات `/Rules/DecisionsCirculars/*.pdf`، الصفحتان `/Rules/Pages/default.aspx` و`/Rules/Pages/laws-regulations.aspx`، و`/sitemap.xml`→`/seo/sitemap.xml`. لا قاعدة `Disallow` مطابقة ونمط `/*.svg$` لا ينطبق (لا مسار منتهٍ بـ `.svg`)، والافتراضي مسموح.
- **غير محظور أي مسار مستخدم.** `chi.gov.sa` غير مستخدم في أي طلب فعلي (فقط إعادة توجيه).

## Terms of Service

الصفحات الرسمية الحية:

- **شروط الاستخدام:** `https://www.chi.gov.sa/Help/Pages/TermsOfUse.aspx` — HTTP 200 `text/html`، 286,102 bytes، العنوان «شروط الاستخدام - مجلس الضمان الصحي»، آخر تحديث 04/05/2026 12:34 م.
- **سياسة الخصوصية:** `https://www.chi.gov.sa/Help/Pages/PrivacyPolicy.aspx` — HTTP 200، 352,766 bytes؛ إشعار خصوصية (إصدار 1.0/2.0) لا يتضمن منعًا للحصد الآلي.
- **اتفاقية مستوى الخدمة:** `https://www.chi.gov.sa/aboutchi/Pages/SLA.aspx` — HTTP 200، 211,640 bytes؛ التزامات جاهزية/أوقات استجابة فقط، وتذكر `info@chi.gov.sa` للدعم.
- **البيانات المفتوحة:** `openData.aspx` (200)، `requirements.aspx` (200)، `odataAPI.aspx` (200)، `freedom-of-information.aspx` (200).

**النتائج:**
- لا يوجد نص صريح يمنع الحصد/الزحف/الروبوتات/data mining. الموجود منع «استخدام أية وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح للبوابة» ومنع «أي إجراء يفرض حملاً غير معقول أو كبير أو بصورة غير مناسبة على البنية التحتية».
- **حقوق الملكية:** «فيسمح فقط للمستخدم الشخصي وللاستخدام غير الربحي… مع ضرورة الإشارة إلى أن بوابة مجلس الضمان الصحي هي مصدر ذلك المحتوى وتلك المعلومات»، ويمنع «بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو استنساخ أو إعادة طبع أو تحميل أو إعلان أو نقل أو توزيع أو العرض بصورة علنية أو تحرير أو إنشاء أعمال مشتقة … للجمهور أو لأغراض تجارية دون الحصول على الموافقة الخطية المسبقة من مجلس الضمان الصحي»، و«يمنع منعا باتاً أي تعديل لأي من محتويات البوابة».
- **الروابط:** «باستثناء ما هو وارد أدناه، يمنع نقل أو نسخ أي من محتويات بوابة مجلس الضمان الصحي أو إنشاء أي روابط إلكترونية خاصة بها أو عرض أي منها في إطار» (مع استثناء وضع روابط للبوابة في مواقع لا تتعارض أهدافها معها).
- **البيانات المفتوحة:** سياستها تشترط الإسناد لمجلس الضمان الصحي، وعدم تعديل/تحريف البيانات، والاستخدام القانوني، وتخضع لترخيص قانوني، و«يجب الحصول على موافقة مسؤول البيانات المفتوحة قبل النشر». هي تخص البيانات المفتوحة وليست ترخيصًا عامًا لملفات PDF في `/Rules/DecisionsCirculars/`.
- **واجهة API:** صفحة `odataAPI.aspx` للبيانات المفتوحة لا تنشر شروط API ولا علاقة لها بواجهة SharePoint `/Rules/_api`؛ لا توجد شروط API منشورة للواجهة المستخدمة.
- **تواصل:** شروط الاستخدام تذكر `portal@cchi.gov.sa`؛ اتفاقية مستوى الخدمة تذكر `info@chi.gov.sa`.

## Findings

1. **robots.txt مسموح بالكامل للمسارات المستخدمة** (HTTP 200، 177 bytes، بلا Crawl-delay)؛ لا مسار Disallowed.
2. **الشروط لا تحظر الحصد صراحةً**، لكنها تقيد النسخ/إعادة النشر/العرض العلني أو التجاري دون موافقة خطية مسبقة وتشترط الإسناد للاستخدام الشخصي/غير الربحي، وتمنع أي تعديل.
3. **لا إعادة نشر حالية لمحتوى chi:** `_data/circulars.json` و`_data/manual_items.json` بلا عناصر chi، ولا ملفات chi في `assets/pdf`/`assets/html`؛ البروفايل والوثائق تحفظ روابط وبيانات وصفية مع الإسناد «مجلس الضمان الصحي».
4. **User-Agent مزيف:** البروفايل يفرض `User-Agent: Mozilla/5.0` و`common.UA` هو Chrome/122؛ لا معرّف t3meem ولا جهة اتصال.
5. **TLS غير متحقق:** شهادة `www.chi.gov.sa` تفشل محليًا (`curl exit 60`)، و`common.fetch_page` يسقط تلقائيًا إلى `curl -k` عبر `insecure_fallback=True`؛ `inspection_state.json` و`authority_probe.json` يسجلان `tls_insecure=true`. ليس تجاوز WAF/CAPTCHA لكنه يتجاوز التحقق من الشهادة بصمت.
6. **لا فحص robots/Crawl-delay برمجيًا** في `common.py` أو `inspect_websites.py`؛ السماح الحالي صدفةً لأن المسارات تحت `/Rules/` غير محظورة.
7. **واجهة `_api` غير موثقة:** `/Rules/_api/web/getfolderbyserverrelativeurl('DecisionsCirculars')/files?...` واجهة SharePoint خلفية غير منشورة كـ API عام ولا لها شروط؛ يعتمد عليها البروفايل لجلب 56 ملفًا.
8. **حجم الطلبات مهذب:** مصدرا البروفايل + حتى صفحتين مكتشفتين لكل دورة، كاش 900 ثانية، `retries=1`، thread pool 12 على مستوى الجهات مع معالجة متسلسلة لكل جهة، بلا تنزيل PDF تلقائي، وبلا WAF/CAPTCHA/login/paywall bypass.
9. **sitemap:** `/sitemap.xml` → `/seo/sitemap.xml` (130 رابطًا) غير محظور وغير مستخدم من السكربتات.
10. **GLOBAL/SHARED (لا يحدد الحكم):** `bawadir_probe.py` يزحف آليًا إلى bawadir.io بما فيه `/en/regulators/cchi` (المجلس مسجل `bawadir_id=cchi` وcchi حي في صفحة المزوّدين)، مخالفًا البند 8(b) من شروط bawadir.io (وملامسًا 8(a) للنسخ/إعادة التوزيع). لقطة `_data/bawadir_window.json` لا تضم عناصر `cchi`، وتغطية `auth:chi` يدوية؛ لذا لم يُدرج مكوّن مجمّع هنا.

## Verdict

**conditional** — كل مسارات chi المستخدمة مسموحة في robots.txt ولا يوجد Crawl-delay، والشروط لا تحظر الحصد الآلي صراحةً، ولا توجد إعادة نشر علنية حالية لمحتوى chi. لكن توجد مخاطر قابلة للإدارة: UA متصفح مزيف، سقوط صامت إلى TLS `-k`، غياب فحص robots برمجيًا، الاعتماد على واجهة SharePoint `_api` غير الموثقة، وشروط حقوق ملكية تقيد النسخ/النشر العلني/التجاري دون موافقة خطية مسبقة وتشترط الإسناد. لا يوجد سبب لـ `noncompliant` لأن أي مسار غير محظور ولا يوجد بند يمنع الحصد صراحةً ولا إعادة نشر قائمة.

## Required changes / Mitigations

**تغييرات مطلوبة قبل التوسع/النشر:**
1. استبدال UA المزيف (`Mozilla/5.0` وChrome/122) بمعرّف وصفي يذكر t3meem والغرض وجهة اتصال.
2. إضافة قراءة robots.txt وتطبيق RFC 9309 وCrawl-delay برمجيًا قبل الطلبات في `common.fetch_page`.
3. تقييد سقوط TLS `-k`: تثبيت سلسلة الشهادة الصحيحة أو استثناء موثق/مسجل لـ chi بدل التفعيل الصامت العالمي.
4. قبل أي أرشفة أو إعادة نشر علني لملفات PDF/HTML من chi: الحصول على موافقة خطية مسبقة (`portal@cchi.gov.sa` / `info@chi.gov.sa`) أو الاكتفاء بالبيانات الوصفية والمقتطفات القصيرة والروابط الرسمية مع الإسناد وعدم التعديل؛ وتوثيق/توضيح الاعتماد على `_api` غير الموثقة.
5. **GLOBAL/SHARED:** إيقاف `bawadir_probe.py` أو الحصول على إذن خطي من bawadir.io، وعدم نسخ/إعادة توزيع محتوى بوادر خارج الاستخدام الداخلي (يُعالج في تدقيق المجمّعات ولا يحدد حكم chi).

**تخفيفات جارية:**
- الإبقاء على الحجم المنخفض (مصدران + حتى صفحتان لكل دورة، كاش 900s، `retries=1`، بلا تنزيل PDF تلقائي) وعدم توسيع الزحف.
- الإبقاء على الإسناد الرسمي «مجلس الضمان الصحي» ورابط المصدر وعدم التعديل أو الإيحاء برعاية رسمية أو الاستخدام التجاري.
- مراقبة robots.txt والشروط دوريًا (آخر تحديث للشروط 04/05/2026).

## Evidence quotes

- **robots.txt** (`https://www.chi.gov.sa/robots.txt`, HTTP 200, `text/plain`, 177 bytes):
  `User-agent: *` / `Disallow: /_layouts/` / `Disallow: /_vti_bin/` / `Disallow: /_catalogs/` / `Disallow: /Homehold.aspx` / `Disallow: /*.svg$` / `Sitemap: https://www.chi.gov.sa:443/sitemap.xml` — لا Crawl-delay.
- **Terms — القيود على الاستخدام** (`/Help/Pages/TermsOfUse.aspx`):
  «استخدام أية وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لبوابة مجلس الضمان الصحي.»
  «القيام بأي إجراء يفرض حملاً غير معقول أو كبير أو بصورة غير مناسبة على البنية التحتية لبوابة مجلس الضمان الصحي.»
- **Terms — حقوق الملكية**:
  «فيسمح فقط للمستخدم الشخصي وللاستخدام غير الربحي بالاستفادة من محتوى البوابة وأي معلومات منشورة عليها مع ضرورة الإشارة إلى أن بوابة مجلس الضمان الصحي هي مصدر ذلك المحتوى وتلك المعلومات.»
  «وعلى الجانب الآخر فلا يجوز بأي شكل من الأشكال بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو استنساخ أو إعادة طبع أو تحميل أو إعلان أو نقل أو توزيع أو العرض بصورة علنية أو تحرير أو إنشاء أعمال مشتقة من أي مواد أو محتويات من هذه البوابة للجمهور أو لأغراض تجارية دون الحصول على الموافقة الخطية المسبقة من مجلس الضمان الصحي بالمملكة العربية السعودية.»
  «ويمنع منعا باتاً أي تعديل لأي من محتويات البوابة.»
- **Terms — الروابط**:
  «باستثناء ما هو وارد أدناه، يمنع نقل أو نسخ أي من محتويات بوابة مجلس الضمان الصحي أو إنشاء أي روابط إلكترونية خاصة بها أو عرض أي منها في إطار.»
- **Open data — requirements.aspx**:
  «الإسناد لمجلس الضمان الصحي: يجب الإشارة إلى مجلس الضمان الصحي كمصدر عند استخدام بياناته المفتوحة في أي دراسات أو تحليلات أو أبحاث.»
  «الحفاظ على دقة البيانات: يجب استخدام البيانات كما هي دون تعديل أو تحريف قد يؤثر على صحتها أو يغيّر سياقها الأصلي.»
- **Open data — openData.aspx**:
  «البيانات المفتوحة هي المعلومات التي يمكن للجميع الوصول إليها واستخدامها وإعادة نشرها دون قيود قانونية أو تقنية أو مالية، مع الالتزام بالرخصة القانونية المعتمدة.»
  «يجب الحصول على موافقة مسؤول البيانات المفتوحة قبل النشر.»
- **REST API** (`/Rules/_api/.../files?...`, HTTP 200, 61,854 bytes): `{"d":{"results":[{"__metadata":{"id":"https://www.chi.gov.sa/Rules/_api/Web/GetFileByServerRelativePath(decodedurl='/Rules/DecisionsCirculars/doc53.pdf')"` — 56 ملفًا.
- **PDF** (`/Rules/DecisionsCirculars/doc53.pdf`, HTTP 200, `application/pdf`, 104,441 bytes): `%PDF-1.7`.
- **TLS**: `curl: (60) SSL certificate problem: unable to get local issuer certificate` (التحقق العادي يفشل؛ `inspection_state.tls_insecure=true`).
- **bawadir.io terms** (`https://bawadir.io/en/terms`, HTTP 200, 23,919 bytes):
  `8. Acceptable use You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; ...`

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id chi
```
