# ToS & robots audit — chambers (الغرف التجارية — تعاميم منقولة)

- **id:** `chambers`
- **authority:** الغرف التجارية (تعاميم منقولة)
- **listing:** https://www.chamber.org.sa/chamber-service/isc/memos
- **audited:** 2026-12-26
- **verdict:** **conditional** (كل مسارات robots مسموحة والشروط لا تمنع الحصد الآلي صراحةً؛ توجد مخاطر استخدام/نشر وإسناد وUA/TLS قابلة للمعالجة)

## Approach

راجعنا `_data/fetch_profiles/chambers.json`، `docs/fetch/chambers.md`، مدخل `chambers` في `_data/authorities.json`، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، و`_data/feeds.json` (لا خلاصة RSS/Atom لـ chambers)، إضافةً إلى السكربتات المشتركة: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`. لم يُعدَّل أي سكربت أو بروفايل أو ملف مصدر.

**جرد المصادر الحية المستخدمة (www.chamber.org.sa فقط؛ لا hosts أخرى):**
- `https://www.chamber.org.sa/chamber-service/isc/memos` (301) → `https://www.chamber.org.sa/chamber-service/isc/memos/` (قائمة HTML، 12 تعميمًا/صفحة)
- `https://www.chamber.org.sa/chamber-service/isc/memos/?page=2` ... `?page=423` (ترقيم خادمي)
- صفحات التعاميم: `/chamber-service/isc/memos/<slug>/` (مثالها صفحة «الالتزام بضوابط التخفيضات...» و`<time datetime="2026-12-20">`، 200 HTML 69,055 bytes)
- ملفات PDF: `/documents/<id>/<name>.pdf` (مثال `/documents/3044/...pdf` 200 `application/pdf` 149,869 bytes يبدأ `%PDF-1.7`)
- `https://www.chamber.org.sa/sitemap.xml` (200 `application/xml` 353 bytes، sitemapindex يشير إلى `sitemap-pages.xml` و`?p=2` و`?p=3`)
- في `inspect_websites.py`/`monitor.py`: الصفحتان المكتشفتان `/events/events-news/` (200 HTML 83,858 bytes) و`/media-center/chamber-news/` (200 HTML 90,150 bytes)
- لا يوجد RSS/Atom، ولا JSON API، ولا SharePoint `_api`، ولا Next.js `_next/data`، ولا Strapi، ولا search proxy، ولا endpoint داخلي مستخدم.
- `coverage_audit.py` لا يجلب الموقع؛ يعتمد على `sweep_log` و`inspection_state`.
- لا توجد عناصر `chamber.org.sa` في `_data/arbiter_items.json` أو `_data/bawadir_window.json`، لذا لا تُدرج مكوّنات مجمّعة لهذه الجهة.

## Robots.txt

`https://www.chamber.org.sa/robots.txt` → HTTP 200 `text/plain` 163 bytes (و`https://chamber.org.sa/robots.txt` أعاد نفس المحتوى 200):

```text
User-agent: *
Disallow: /admin/
Disallow: /django-admin/
Disallow: /search/
Disallow: /en/search/
Disallow: /api/

Sitemap: https://www.chamber.org.sa/sitemap.xml
```

- وفق RFC 9309 (longest-match): جميع المسارات المستخدمة (`/chamber-service/isc/memos/`، `?page=N`، `/sitemap.xml`، `/sitemap-pages.xml`، `/chamber-service/isc/memos/<slug>/`، `/documents/<id>/*.pdf`، `/events/events-news/`، `/media-center/chamber-news/`) لا تطابق أي `Disallow` فهي **مسموحة**.
- تنطبق المجموعة `*` على `common.UA` (Chrome 122) وعلى `User-Agent` في البروفايل (Chrome 120) وعلى أي وكيل t3meem مستقبلي.
- **Crawl-delay:** غير موجود (`null`).
- لا 403/404 ولا حجب؛ TLS يتحقق دون `-k`، ولا توجد حاجة لمتصفح أو WAF bypass.

## Terms of Service

بحثنا في تذييل الرئيسية (`سياسة الخصوصيه` و`الشروط و الاحكام`) وفي خرائط الموقع، وفحصنا المرشحات المسبقة حيًا:

- `https://www.chamber.org.sa/policy/` — HTTP 200، 63,712 bytes، «الشروط و الأحكام»: يبدأ بـ «يرجى قراءة الشروط والأحكام التالية بعناية قبل استخدام الموقع» ثم «أولاً: المقدمة» و«ثانياً: التسجيل» و«الأحكام والشروط العامة» (تصحيح المعلومات، الروابط الخارجية). **لا يوجد أي بند** عن الحصد الآلي/الزحف/bots، ولا النسخ/إعادة النشر، ولا الاستخدام التجاري، ولا حقول الملكية الفكرية/الترخيص.
- `https://www.chamber.org.sa/privacy/` — HTTP 200، 65,942 bytes، «سياسة الخصوصية»: «تلتزم غرفة الشرقية ... بحماية خصوصية زوار موقعها»، وتذكر «و تتابع غرفة الشرقية حركة المستخدم وفقا لأسماء النطاقات الخاصة بالمستخدمين ، وأنواع المتصفح ، وتاريخ ووقت الوصول والصفحات» و«غرفة الشرقية قد تستخدم الكوكيز على هذا الموقع». لا منع للوصول الآلي.
- `https://www.chamber.org.sa/en/policy/` و`/en/privacy/` — HTTP 200؛ النسختان الإنجليزيتان تكرران النص العام نفسه بلا بنود حصد/نسخ/نشر.
- تذييل الرئيسية: «© 2026 غرفة الشرقية. جميع الحقوق محفوظة».
- `/terms/`، `/disclaimer/`، `/copyright/`، `/usage/`، `/ar/privacy/`، `/ar/policy/` → HTTP 404.
- المرشحان المسبقان الآخران ليسا شروط استخدام: `/chamber-service/legalservice/` (HTTP 200) صفحة «مركز التحكيم»، وصفحة التعميم «الالتزام بضوابط التخفيضات...» (HTTP 200) تعميم عادي.

## Findings

1. **Robots متسامح:** 0 مسارات مستخدمة محظورة، ولا `Crawl-delay`. لا يوجد سبب لرفض `compliant` من جهة robots.
2. **الشروط صامتة/غامضة بشأن الحصد والنشر:** لا بند يمنع الحصد الآلي ولا بند يمنح رخصة إعادة نشر؛ إشعار «جميع الحقوق محفوظة» يجعل إعادة النشر الكاملة محفوفة بحقوق النشر.
3. **إعادة استضافة أصل كامل:** الأرشيف يحتوي `assets/pdf/commerce-chemical-permits.pdf` (145,012 bytes، `%PDF-1.7`) و`assets/html/commerce-chemical-permits.html` (70,951 bytes، لقطة HTML كاملة لصفحة التعميم)، ويعرضهما في الصفحة بعنوان «الأصل (PDF)» و«صفحة المصدر المحفوظة». الإسناد موجود في `entity` و`note` و«المصدر الرسمي»، لكن حقل `source` يشير إلى قائمة التعاميم العامة `https://www.chamber.org.sa/chamber-service/isc/memos/` فقط لا إلى صفحة التعميم القانونية أو رابط الـPDF الرسمي.
4. **User-Agent مزيف:** البروفايل يرسل `User-Agent: Mozilla/5.0 ... Chrome/120 Safari/537.36`، و`common.UA` يرسل Chrome 122؛ لا معرّف t3meem ولا جهة اتصال.
5. **لا احترام برمجي لـ robots/Crawl-delay:** `common.fetch_page` و`inspect_websites.py`/`verify_site_profile.py` لا تقرأ robots.txt؛ السماح الحالي متوافق صدفةً.
6. **TLS:** `insecure_fallback=True` في `common.fetch_page` يسقط إلى `curl -k` عند أي خطأ شهادة (لم يُرصد `tls_insecure=true` لطلبات chambers، لكن المخاطرة عامة).
7. **حمل معتدل حاليًا لكن بلا حد معدل موثّق:** دورة الفحص تجلب القائمة و`?page=2` و`sitemap.xml` وصفحتين مكتشفتين؛ كاش 900 ثانية، `retries=1`، وthreads=12 على مستوى الجهات (طلبات الجهة متسلسلة). البروفايل يوجّه لحصد 423 صفحة ثم كل صفحة تعميم وPDF دون سياسة تأخير صريحة.
8. **لا endpoints داخلية ولا تجاوزات:** لا SharePoint/Strapi/_next/search proxy، ولا CAPTCHA/login/paywall/TLS bypass.

## Verdict

**conditional** — لا يوجد خرق لـ robots.txt ولا بند تعاقدي صريح يمنع الحصد الآلي أو إعادة النشر، والأرشيف يذكر `chambers`/غرفة الشرقية ويحمل رابط المصدر الرسمي. لكن المخاطر قائمة وتحتاج ضبطًا: وكيل متصفح مزيف، غياب فحص robots/Crawl-delay برمجيًا، إمكانية `curl -k` صامت، وإعادة نشر PDF/HTML كاملين مع «جميع الحقوق محفوظة» وإسناد مصدر غير دقيق للرابط القانوني. لذلك لا يصح `compliant`، ولا يوجد أساس لـ `noncompliant`.

## Required changes / Mitigations

**تغييرات مطلوبة:**
- استخدام User-Agent وصفي مثل `t3meem-archive/1.0 (+contact)` في البروفايل و`common.py`.
- إضافة فحص برمجي لـ robots.txt واحترام Crawl-delay/تأخير بين صفحات الترقيم الـ423 وصفحات التعاميم والـPDF، مع سقف معدل واضح.
- تقييد `insecure_fallback` بحيث لا يُستخدم `curl -k` إلا باستثناء موثق ومُسجّل.
- تحديث `source` للسند `commerce-chemical-permits` إلى رابط صفحة التعميم القانونية (canonical) ورابط PDF الرسمي بدل قائمة التعاميم، مع إسناد صريح لغرفة الشرقية/وزارة التجارة.

**مخففات:**
- الاكتفاء بالبيانات الوصفية ورابط المصدر الرسمي وإيقاف النشر العلني الكامل لـ`assets/pdf/commerce-chemical-permits.pdf` و`assets/html/commerce-chemical-permits.html`، أو نشرها فقط بعد إذن كتابي من غرفة الشرقية؛ إن أُبقيت داخليًا فيجب إبراز إشعار «© 2026 غرفة الشرقية. جميع الحقوق محفوظة» ورابط الأصل.
- إبقاء الحصد على HTML الرسمي فقط وعدم إضافة أي API داخلي أو تجاوز حماية.
- الإبقاء على الكاش 900 ثانية و`retries=1` وإضافة تأخير قصير إذا توسّع الحصد إلى كل الصفحات.
- مراجعة دورية لـ robots.txt و`/policy/` و`/privacy/` وتسجيل النتيجة في `_data/sweep_log.json`.

## Evidence quotes

```text
# https://www.chamber.org.sa/robots.txt (HTTP 200, text/plain, 163 bytes)
User-agent: *
Disallow: /admin/
Disallow: /django-admin/
Disallow: /search/
Disallow: /en/search/
Disallow: /api/

Sitemap: https://www.chamber.org.sa/sitemap.xml
```

```text
# https://www.chamber.org.sa/policy/ (HTTP 200, 63,712 bytes)
يرجى قراءة الشروط والأحكام التالية بعناية قبل استخدام الموقع
```

```text
# https://www.chamber.org.sa/privacy/ (HTTP 200, 65,942 bytes)
و تتابع غرفة الشرقية حركة المستخدم وفقا لأسماء النطاقات الخاصة بالمستخدمين ، وأنواع المتصفح ، وتاريخ ووقت الوصول والصفحات.
```

```text
# https://www.chamber.org.sa/ (HTTP 200, 122,423 bytes)
© 2026 غرفة الشرقية. جميع الحقوق محفوظة
```

```text
# https://www.chamber.org.sa/chamber-service/isc/memos/ (HTTP 200, 91,946 bytes)
التعاميم | غرفة الشرقية
روابط الترقيم: ?page=2 ... ?page=423 — 12 تعميمًا في الصفحة
```

```text
# https://www.chamber.org.sa/chamber-service/isc/memos/<slug>/ (HTTP 200, 69,055 bytes)
<title>الالتزام بضوابط التخفيضات والمسابقات التجارية واستضافة المؤثرين | غرفة الشرقية</title>
<time datetime="2026-12-20">20 ديسمبر 2026</time>
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id chambers
```
