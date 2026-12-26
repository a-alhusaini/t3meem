# ToS & robots audit — sfda (الهيئة العامة للغذاء والدواء)

- **id:** `sfda`
- **authority:** الهيئة العامة للغذاء والدواء (Saudi Food and Drug Authority)
- **listing:** https://www.sfda.gov.sa/ar/circulars
- **audited:** 2026-12-26
- **verdict:** **noncompliant** (express ToS ban on copying/transferring content and linking without prior approval, while t3meem publicly re-hosts full PDFs/HTML; plus spoofed UA and no programmatic robots check)

## Approach

راجعنا `_data/fetch_profiles/sfda.json`، `docs/fetch/sfda.md`، مدخل `sfda` في `_data/authorities.json`، `_data/feeds.json` (لا يوجد إدخال sfda؛ الخلاصة `/ar/rss.xml` مكتشفة في البروفايل فقط)، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، وكل السكربتات التي تلمس الموقع: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، `sources.py` (`SFDA_URL` + `parse_sfda`)، `audit_gaps.py`، `expand.py`، `harvest_feeds.py`، وفحص مرجعي لـ `harvest_arbiter.py` (يظهر عنصرا `sfda-circulars-17281` و`sfda-circulars-19751` في `_data/arbiter_items.json`/`coverage.json`). فُحصت الحالة الحية عبر `curl` و`verify_site_profile.py --live` دون تعديل أي ملف.

**جرد المصادر المستخدمة فعليًا:**
- **www.sfda.gov.sa (المضيف الوحيد المباشر):** HTML Drupal Views على `/ar/circulars` وترقيم `?page=0..39` (10 بطاقات/صفحة)، صفحات العقد `/ar/circulars/<id>` (المكتشفة: 21888، 9639، 21751، 9668، 20209، 20228، 17281، 19751)، وملفات PDF تحت `/sites/default/files/YYYY-MM/...pdf` (مثالان في البروفايل؛ عيّنة حية 582,466 بايت).
- **مكتشف وغير مستخدم للحصد:** `/ar/rss.xml` (HTTP 200، RSS 2.0، 37,464 بايت، 10 عناصر عامة)، `/sitemap.xml` (HTTP 200، 1,565 بايت، 10 خرائط فرعية)، و`/ar/jsonapi` و`/ar/circulars.rss` و`/ar/circulars/feed` (404). لا SharePoint `_api` ولا `_next/data` ولا Strapi ولا search proxy.
- **الأصول المعاد نشرها:** 4 ملفات PDF كاملة و3 لقطات HTML في `assets/pdf/` و`assets/html/` (متعقبة في git) تُعرض علنًا من `index.html` عبر روابط «الأصل (PDF)» و«صفحة المصدر المحفوظة».
- **law.arbiter.sa (مجمّع مشترك):** `harvest_arbiter.py` يزحف `/circulars` و`?page=N` (ThreadPoolExecutor 8) وثق في `arbiter_items.json` عنصرين لـ sfda؛ له تدقيق مستقل (id=arbiter). **rufof** لا يغطي sfda. **bawadir.io** لا يضم sfda كـ regulator (مجرد خبر swa يذكر SFDA)؛ مخالفته المشتركة مسجلة كـ GLOBAL/SHARED أدناه.

## Robots.txt

`https://www.sfda.gov.sa/robots.txt` → HTTP 200 `text/plain` 66 bytes (ونفس المحتوى على `https://sfda.gov.sa/robots.txt`):

```text
User-agent: *
Disallow:

Sitemap: https://sfda.gov.sa/sitemap.xml
```

- **لا يوجد أي `Disallow` فعلي ولا `Crawl-delay`.** وفق RFC 9309 فإن `Disallow:` الفارغ يعني السماح بكل المسارات لمجموعة `User-agent: *` التي تنطبق على `common.UA` (Chrome 122)، وUA البروفايل (Chrome 126)، وUA `t3meem-archive/1.0`، وUA أربيتر.
- كل مسارات sfda المستخدمة مسموحة: `/ar/circulars`، `?page=0..39`، `/ar/circulars/<id>`، `/sites/default/files/...pdf`، `/ar/rss.xml`، `/sitemap.xml`. **لا يوجد مسار مستخدم محظور في robots.txt.**
- `https://open.data.gov.sa/robots.txt` (صفحة مرشحة فقط، غير مستخدمة) أعادت 200: `User-agent: * / Allow: /`؛ لا علاقة لها بالحصد.
- `https://law.arbiter.sa/robots.txt` → 200 `text/plain` 172 bytes: `User-agent: *`, `Allow: /`, `Disallow: /admin`, `/account`, `/api/`؛ `/circulars` مسموح، لا `Crawl-delay`.

## Terms of Service

- **سياسة الاستخدام** `https://www.sfda.gov.sa/ar/terms-of-use` (HTTP 200، 67,758 بايت، آخر تحديث 26/07/2024) والنسخة الإنجليزية `https://www.sfda.gov.sa/en/terms-of-use` (200، 61,728 بايت):
  - «هذه البوابة الإلكترونية … متاحة لاستخدامك الشخصي».
  - «يجب عليك تقديم طلب محدد، والحصول على موافقة الهيئة العامة للغذاء والدواء قبل إنشاء روابط إلكترونية لهذه البوابة، أو عرض أي من محتوياتها في إطار».
  - «باستثناء ما هو وارد أعلاه يمنع منعاً باتاً نقل أو نسخ أو إنشاء روابط إلكترونية ببوابة الهيئة العامة للغذاء والدواء أو أي من محتوياتها، أو عرض أي منها في إطار».
  - القيود على الاستخدام: «استخدام أي وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح» و«القيام بأي إجراء يفرض حملاً غير معقول أو كبير بصورة غير مناسبة على البنية التحتية للبوابة».
  - English: *"Except as described above, it is strictly forbidden to transfer copy or create links to the SFDA portal or any of its contents or to display any of them in any form."* و*"You must submit a specific request and obtain SFDA approval before creating links to this portal"*.
  - حقوق النشر: «جميع حقوق الطبع محفوظة … تخضع الصفحات … المعلومات والمواد … لقوانين حقوق الملكية الفكرية».
- **ضوابط استخدام هوية الهيئة الرسمية** `https://www.sfda.gov.sa/en/rules-of-use` (200، 61,996 بايت) — *"SFDA grants you a license to use this site for internal business purposes only … Downloading, printing, copying, distributing or using the contents of any page in the site … without prior written consent from Saudi Food and Drug Authority is prohibited."* النسخة العربية `/ar/rules-of-use` (200، 65,617 بايت) تؤكد حقوق الطبع.
- **سياسة الخصوصية** `https://www.sfda.gov.sa/ar/privacy-policy` (200، 76,851 بايت): بيانات شخصية فقط، لا تمنع الحصد.
- **البيانات المفتوحة** `https://www.sfda.gov.sa/ar/open-data` (200، 73,017 بايت): تتحدث عن بيانات مفتوحة للاستخدام الحر، لكنها قوائم منفصلة ولا تشمل التعاميم.
- **arbiter:** `https://law.arbiter.sa/terms` و`/ar/terms` أعادا HTTP 404 (لا شروط متاحة).
- **GLOBAL/SHARED — bawadir.io:** `https://bawadir.io/en/terms` (200، 23,919 بايت) يمنع «scrape, crawl, or use any robot or automated means» و«copy, republish, redistribute … other than for your own internal use». `bawadir_probe.py` يخالفه، لكن sfda لا تظهر كـ regulator في `_data/bawadir_window.json`، فلا يدخل في حكم sfda.

## Findings

1. **Robots متسامح:** robots.txt 200 (66 بايت) بلا `Disallow` فعلي ولا `Crawl-delay`؛ كل مسارات sfda المستخدمة مسموحة.
2. **منع صريح للنسخ والنشر والروابط:** سياسة الاستخدام تحظر «نقل أو نسخ … أي من محتوياتها» و«إنشاء روابط إلكترونية» دون موافقة مسبقة، وتقصر الاستخدام على الاستخدام الشخصي؛ ضوابط الاستخدام الإنجليزية أضيق («internal business purposes only») وتشترط إذنًا كتابيًا للنسخ/التوزيع.
3. **إعادة نشر فعلية علنية:** المشروع يحفظ ويعيد نشر 4 PDFs كاملة (582,466 + 1,253,784 + 215,875 + 1,740,012 بايت) و3 لقطات HTML (28,643 + 19,175 + 61,794 بايت) في `assets/` ويربطها من `index.html`. هذا نشاط نسخ/إعادة توزيع فعلي يتعارض مباشرة مع البند الصريح ⇒ **noncompliant**.
4. **الإسناد موجود لكنه غير كافٍ:** كل عنصر يحمل اسم الجهة ورابط المصدر؛ `sfda-ban-mechanism` يشير لصفحة القائمة `/ar/circulars` بدل رابط عقدة محدد.
5. **User-Agent مزوّر:** البروفايل يرسل Chrome 126 و`common.UA` يرسل Chrome 122. اختبار حي: `Mozilla/5.0` المختصر يعيد 200 «Request Rejected» (245 بايت)، بينما UA الوصفي `t3meem-archive/1.0` أعاد 200 (81,297 بايت) بعد إعادة محاولة — لا حاجة لانتحال متصفح.
6. **TLS:** لا `curl -k` مفعّل حاليًا لـ sfda (`tls_insecure=false` في `inspection_state.json` وإثبات live)، لكن `common.insecure_fallback=True` يسقط تلقائيًا إلى `-k` عند أي فشل شهادة دون اشتراط موافقة. تظهر أخطاء `SSL_read: unexpected eof` عابرة على بعض الطلبات.
7. **لا احترام برمجي لـ robots/Crawl-delay** في `common.py`/`inspect_websites.py`/`verify_site_profile.py`، والبروفايل يوصي بـ 40 صفحة `?page=0..39` بلا تأخير. `monitor.py`/`audit_gaps.py` توصيان بتنزيل PDF بترويسات متصفح + Referer (مخاطرة تجاوز WAF).
8. **الحجم الحالي منخفض:** `coverage_audit.py`/`monitor.py`/`audit_gaps.py` يجلبون `/ar/circulars` فقط (كاش 900s، retries=1)؛ `inspect_websites.py` يجلب القائمة + صفحتين داخليتين (`follow=2`) مع `tls_insecure=false`؛ `verify_site_profile.py --live` ناجح (proven=true، 200، 81297 بايت، pdf_links=7).
9. **لا endpoints داخلية:** `/ar/jsonapi`، `/ar/circulars.rss`، `/ar/circulars/feed` 404؛ لا SharePoint/Strapi/Next.js/search proxy. لا CAPTCHA/login/paywall bypass.
10. **المجمّعات:** arbiter يحتوي عنصرين sfda وrobots يسمح، وشروطه 404، وله تدقيق مستقل. rufof لا يغطي sfda. مخالفة بوادر مسجلة GLOBAL/SHARED فقط ولا تحدد حكم sfda.

## Verdict

**noncompliant** — مسارات `www.sfda.gov.sa` مسموحة في robots.txt والسلوك الحالي خفيف ومُسنَد نسبيًا، **لكن** سياسة الاستخدام الرسمية تمنع صراحةً «نقل أو نسخ أو إنشاء روابط إلكترونية ببوابة الهيئة العامة للغذاء والدواء أو أي من محتوياتها» وتشترط موافقة مسبقة للروابط وتقصر الاستخدام على الاستخدام الشخصي/الداخلي، والمشروع يعيد نشر 4 PDFs كاملة و3 لقطات HTML علنًا في `assets/` عبر `index.html`. ينطبق تعريف `noncompliant`: منع صريح في الشروط لإعادة إنتاج/توزيع محتوى يقوم t3meem بنشره علنًا فعلًا. تُضاف مخاطر UA المزوّر وغياب فحص robots/Crawl-delay التزامًا.

## Required changes / Mitigations

**مطلوب (لإزالة عدم الامتثال):**
1. إزالة إعادة النشر العامة لمحتوى sfda: حذف/إيقاف عرض `assets/pdf/sfda-*.pdf` و`assets/html/sfda-*.html` وإزالة روابط `pdf`/`html` المحلية من `_data/circulars.json`/`manual_items.json`/`arbiter_items.json`، أو الحصول على موافقة كتابية مسبقة من الهيئة قبل النسخ/النشر.
2. الحصول على موافقة الهيئة المسبقة قبل إنشاء روابط إلكترونية لبوابتها/محتوياتها كما تشترط سياسة الاستخدام، وتوثيق الإذن (قناة التواصل 19999@sfda.gov.sa) قبل الإبقاء على الروابط أو الأصول.
3. إزالة UA المزوّر من البروفايل (Chrome 126) ومن `common.py` (Chrome 122) واستخدام UA وصفي مثل `t3meem-archive/1.0` مع جهة اتصال، وعدم إرسال ترويسات لتفادي WAF.
4. إضافة احترام `robots.txt`/`Crawl-delay` برمجيًا وتأخير مهذب بين `?page=0..39`، وتقييد/تعطيل سقوط `curl -k` التلقائي أو تسجيله واشتراط موافقة صريحة.

**تخفيفات:**
- الإبقاء على الإسناد الكامل ورابط المصدر الرسمي، وتصحيح `sfda-ban-mechanism` ليشير إلى رابط العقدة.
- إبقاء الفحوص الدورية على صفحة واحدة مع كاش 900s وretries=1 وعدم تنزيل PDF تلقائيًا.
- التراجع مع backoff عند رفض WAF/أخطاء SSL بدل التكرار السريع.
- عدم الاستخدام التجاري وإبقاء تصفية «تعميم/آلية» واستبعاد قرارات الحظر.
- معالجة مخالفة بوادر المشتركة ضمن تدقيق `bawadir` المستقل.

## Evidence quotes

```text
# https://www.sfda.gov.sa/robots.txt (HTTP 200, 66 bytes; apex same)
User-agent: *
Disallow:

Sitemap: https://sfda.gov.sa/sitemap.xml
```

```text
# https://www.sfda.gov.sa/ar/terms-of-use (HTTP 200, 67,758 bytes, last updated 26/07/2024)
هذه البوابة الإلكترونية ... متاحة لاستخدامك الشخصي
القيام بأي إجراء يفرض حملاً غير معقول أو كبير بصورة غير مناسبة على البنية التحتية للبوابة
يجب عليك تقديم طلب محدد، والحصول على موافقة الهيئة العامة للغذاء والدواء قبل إنشاء روابط إلكترونية لهذه البوابة، أو عرض أي من محتوياتها في إطار
باستثناء ما هو وارد أعلاه يمنع منعاً باتاً نقل أو نسخ أو إنشاء روابط إلكترونية ببوابة الهيئة العامة للغذاء والدواء أو أي من محتوياتها، أو عرض أي منها في إطار.
```

```text
# https://www.sfda.gov.sa/en/terms-of-use (HTTP 200, 61,728 bytes)
You must submit a specific request and obtain SFDA approval before creating links to this portal, displaying any of its contents in a framework, or participating in any similar activities.
Except as described above, it is strictly forbidden to transfer copy or create links to the SFDA portal or any of its contents or to display any of them in any form.
```

```text
# https://www.sfda.gov.sa/en/rules-of-use (HTTP 200, 61,996 bytes, dated 2024-07-26)
Saudi Food and Drug Authority grants you a license to use this site for internal business purposes only. ... Downloading, printing, copying, distributing or using the contents of any page in the site in any manner inconsistent with the license granted above and without prior written consent from Saudi Food and Drug Authority is prohibited.
```

```text
# live checks (2026-12-26)
https://www.sfda.gov.sa/ar/circulars: HTTP 200 text/html 81297 bytes with common.UA and t3meem-archive/1.0; UA "Mozilla/5.0" -> HTTP 200 245 bytes "Request Rejected"
https://www.sfda.gov.sa/ar/circulars/21888: HTTP 200 text/html 60834 bytes
sample PDF /sites/default/files/2026-12/...%282%29_0.pdf: HTTP 200 application/pdf 582466 bytes, %PDF-1.4, 13 pages
https://www.sfda.gov.sa/ar/rss.xml: HTTP 200 application/rss+xml 37464 bytes (not in feeds.json)
https://www.sfda.gov.sa/ar/circulars.rss and /ar/circulars/feed: HTTP 404 35753 bytes
verify_site_profile.py --repo . --id sfda --live --json: proven=true, http_status=200, bytes=81297, tls_insecure=false, pdf_links=7
```

```text
# republished assets (tracked in git, linked from index.html lines 121-123)
assets/pdf/sfda-ban-mechanism.pdf 582466
assets/pdf/sfda-circulars-17281.pdf 1253784
assets/pdf/sfda-circulars-19751.pdf 215875
assets/pdf/sfda-tobacco-registration.pdf 1740012
assets/html/sfda-circulars-17281.html 28643
assets/html/sfda-circulars-19751.html 19175
assets/html/sfda-tobacco-registration.html 61794
```

```text
# https://law.arbiter.sa/robots.txt (HTTP 200, 172 bytes); /terms and /ar/terms -> HTTP 404
User-agent: *
Allow: /
Disallow: /admin
Disallow: /account
Disallow: /api/
Sitemap: https://law.arbiter.sa/sitemap.xml
```

```text
# GLOBAL/SHARED — https://bawadir.io/en/terms (HTTP 200, 23,919 bytes)
You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id sfda
```
