# ToS & robots audit — sfda (الهيئة العامة للغذاء والدواء)

- **id:** `sfda`
- **authority:** الهيئة العامة للغذاء والدواء
- **listing:** https://www.sfda.gov.sa/ar/circulars
- **audited:** 2026-12-26
- **verdict:** **noncompliant** (public re-hosting of full SFDA PDFs/HTML conflicts with express no-copy clause)

## Approach

راجعنا `_data/fetch_profiles/sfda.json`، `docs/fetch/sfda.md`، مدخل الجهة في `_data/authorities.json`، `_data/feeds.json` (لا يوجد مدخل sfda)، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، وجميع السكربتات ذات الصلة: `common.py`، `sources.py` (`SFDA_URL` + `parse_sfda`)، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، `audit_gaps.py`، إضافة إلى `sync_originals.py`/`harvest_arbiter.py`/`update_arbiter_data.py` لأن المشروع يحتوي عنصرَي SFDA من لقطة arbiter. فُحص الموقع حيًا عبر `curl`/Python بترويسات متصفح كاملة وبدون `-k`، وفحصنا TLS (سليم؛ `tls_insecure=false` في `inspection_state`).

**جرد المصادر المستخدمة فعليًا:**
- `www.sfda.gov.sa` (Drupal HTML ثابت): `/ar/circulars` (قائمة 10 بطاقات)، ترقيم موثق `?page=0..39` (آخر صفحة `?page=39` أعادت 200 و7 بطاقات)، صفحات العقد `/ar/circulars/<id>` (تتبع `inspect_websites.py` حتى صفحتين داخليتين)، وروابط PDF مباشرة تحت `/sites/default/files/YYYY-MM/*.pdf`.
- `www.sfda.gov.sa/ar/rss.xml` و`/sitemap.xml` مكتشفتان في البروفايل لكن غير مستخدمتين في الحصْد؛ `_data/feeds.json` بلا sfda؛ `/ar/circulars.rss` و`/ar/circulars/feed` أعادا 404 حيًا. لا SharePoint `_api` ولا Next `_next/data` ولا Strapi ولا JSON API ولا بروكسي بحث مستخدم.
- `sfda.gov.sa` (robots.txt يعيد 200 بنفس المحتوى).
- `law.arbiter.sa`: عنصرا SFDA (`sfda-circulars-17281`، `sfda-circulars-19751`) في `_data/arbiter_items.json`/`_data/coverage.json` ولهما أصول محفوظة في `assets/`.
- `open.data.gov.sa`: مشار إليه في تذييل SFDA فقط، غير مستخدم في أي سكربت. `bawadir_window.json` لا يحتوي `regulator=sfda` (الذكر الوحيد لخبر swa)، و`watch_indexes.py` يغطي sama/ia/moj/momah/hrsd فقط.

## Robots.txt

`https://www.sfda.gov.sa/robots.txt` و`https://sfda.gov.sa/robots.txt` يعيدان HTTP 200 `text/plain` بحجم 66 bytes:

```text
User-agent: *
Disallow:

Sitemap: https://sfda.gov.sa/sitemap.xml
```

- قيمة `Disallow:` فارغة = لا حظر على أي مسار؛ لا يوجد `Crawl-delay`. وفق RFC 9309 (longest-match) فإن كل مسارات SFDA المستخدمة (القائمة، `?page=1..39`، `/ar/circulars/<id>`، `/sites/default/files/...pdf`، `rss.xml`، `sitemap.xml`) مسموحة ضمن مجموعة `*` لكلٍّ من `common.UA` (Chrome 122) وUA البروفايل (Chrome 126). **لا يوجد مسار مستخدم محظور في robots.txt.**
- `https://law.arbiter.sa/robots.txt` (HTTP 200، 172 bytes): `User-agent: * / Allow: / / Disallow: /admin / Disallow: /account / Disallow: /api/`؛ لا Crawl-delay. مسارات `/circulars` و`/circular/<slug>` مسموحة.
- `https://open.data.gov.sa/robots.txt` (HTTP 200، 72 bytes مع UA متصفح): `User-agent: * / Allow: /`؛ المضيف غير مستخدم.
- **WAF مؤكد حيًا:** UA المختصر `Mozilla/5.0` يعيد HTTP 200 بحجم 245 bytes «Request Rejected» من F5، بينما UA متصفح كامل يعيد القائمة 81,297 bytes؛ `common.fetch_page` بـ UA Chrome 122 + `Accept-Language` يعمل أيضًا (200، 77,532 bytes، TLS سليم).

## Terms of Service

**سياسة الاستخدام الرسمية — `https://www.sfda.gov.sa/ar/terms-of-use`** (HTTP 200، 61,434 bytes HTML، نص 5,887 حرفًا، المحتوى بتاريخ 2024-02-27 وآخر تحديث 26/07/2024؛ رابط التذييل «سياسة الاستخدام»):

- «حقوق النشر والملكية الفكرية»: «جميع حقوق الطبع محفوظة للهيئة العامة للغذاء والدواء» و«تحتفظ الهيئة العامة للغذاء والدواء بحقوقها القانونية تجاه أي مخالفة لذلك.»
- تحت «القيود على الاستخدام»:
  - «استخدام أي وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لبوابة الهيئة العامة للغذاء والدواء.»
  - «القيام بأي إجراء يفرض حملاً غير معقول أو كبير بصورة غير مناسبة على البنية التحتية للبوابة.»
- «استخدام الروابط إلى بوابة الهيئة العامة للغذاء والدواء»: «يجب عليك تقديم طلب محدد، والحصول على موافقة الهيئة العامة للغذاء والدواء قبل إنشاء روابط إلكترونية لهذه البوابة، أو عرض أي من محتوياتها في إطار، أو الاشتراك في أية نشاطات مماثلة.»
- الخاتمة الصريحة: «باستثناء ما هو وارد أعلاه يمنع منعاً باتاً نقل أو نسخ أو إنشاء روابط إلكترونية ببوابة الهيئة العامة للغذاء والدواء أو أي من محتوياتها، أو عرض أي منها في إطار.»
- لا يوجد منع حرفي بكلمة scraping/crawling/robot، لكن منع «نقل أو نسخ ... أي من محتوياتها» و«إنشاء روابط إلكترونية» صريح ويشمل إعادة النشر.

**صفحات ذات صلة:**
- `https://www.sfda.gov.sa/ar/rules-of-use` (HTTP 200، 65,617 bytes): «جميع حقوق الطبع محفوظة للهيئة العامة للغذاء والدواء لعام 1439 - 2018» + إخلاء مسؤولية؛ لا يمنح ترخيص نسخ.
- `https://www.sfda.gov.sa/ar/privacy-policy` (HTTP 200، 76,851 bytes؛ آخر تحديث للسياسة 8 يناير 2025م): بيانات شخصية وكوكيز فقط، لا حظر حصد.
- `https://www.sfda.gov.sa/ar/open-data` (HTTP 200، 73,017 bytes): «البيانات المفتوحة هي تلك البيانات التي يُمكن لأي فرد استخدامها بحرية ودون قيود تقنية أو مالية أو قانونية.» لكنها تخص مجموعات البيانات المفتوحة (قوائم منتجات/منشآت) ولا تشمل التعاميم/PDFs.
- `https://www.sfda.gov.sa/ar/eservices` (HTTP 200) صفحة «الأكثر استخدامًا» للخدمات وليست شروط استخدام.
- `https://open.data.gov.sa/ar/home` (200، 1,245 bytes هيكل Angular) و`/ar/terms` (200، 247 bytes هيكل تطبيق دون نص شروط ثابت)؛ غير مستخدمين.
- `https://law.arbiter.sa/terms` و`/ar/terms` أعادا **404** (5,978 bytes)، و`/privacy` أعاد 200 (26,773 bytes) بلا منع صريح للحصد أو إعادة التوزيع.

## Findings

1. **Robots متسامح:** كل مسارات sfda.gov.sa المستخدمة مسموحة (`Disallow:` فارغ)، لا `Crawl-delay`، ولا مسار محظور.
2. **مخالفة صريحة لحقوق النشر/النسخ (سبب الحكم):** سياسة الاستخدام تمنع «نقل أو نسخ أو إنشاء روابط إلكترونية ... لأي من محتوياتها» دون موافقة/طلب مسبق، بينما المستودع يتتبع وينشر علنًا **4 ملفات PDF كاملة و3 لقطات HTML كاملة** من محتوى SFDA:
   - `assets/pdf/sfda-ban-mechanism.pdf` (582,466 bytes)
   - `assets/pdf/sfda-circulars-17281.pdf` (1,253,784 bytes)
   - `assets/pdf/sfda-circulars-19751.pdf` (215,875 bytes)
   - `assets/pdf/sfda-tobacco-registration.pdf` (1,740,012 bytes)
   - `assets/html/sfda-tobacco-registration.html` (61,794 bytes)
   - `assets/html/sfda-circulars-17281.html` (28,643 bytes)
   - `assets/html/sfda-circulars-19751.html` (19,175 bytes)
   هذه إعادة استضافة/نشر فعلي لمحتوى الهيئة، تتجاوز الإسناد، وتتعارض مع «يمنع منعاً باتاً نقل أو نسخ ... أي من محتوياتها» و«جميع حقوق الطبع محفوظة».
3. **الإسناد موجود لكنه غير كافٍ:** حقل `source` لكل عنصر SFDA يشير للموقع الرسمي (عدا `sfda-ban-mechanism` يشير لصفحة القائمة فقط)، لكن الإسناد لا يلغي منع النسخ/النقل، وسياسة الاستخدام تشترط موافقة مسبقة حتى للروابط.
4. **سلوك الجلب مهذب الحجم:** `monitor.py`/`coverage_audit.py`/`audit_gaps.py` تجلب صفحة القائمة الأولى فقط (10 بطاقات)؛ `inspect_websites.py` يزور القائمة + حتى صفحتين داخليتين (follow=2) بلا تنزيل PDF (`EXCLUDE_EXT`)؛ `verify_site_profile --live` مصدر واحد؛ `retries=1` وكاش 900 ثانية وطلب متسلسل لكل جهة ضمن 12 خيطًا عبر الجهات. لا CAPTCHA/login/paywall bypass ولا endpoints داخلية غير موثقة (لا SharePoint `_api`/Next/Strapi/search proxy).
5. **User-Agent مزيف وتجاوز WAF:** `common.UA` متصفح Chrome 122 والبروفايل Chrome 126 مع `Accept`/`Accept-Language` صراحةً لتفادي WAF (الذي يرفض UA المختصر بصفحة «Request Rejected» 245 bytes). لا معرّف وصفي مثل `t3meem-archive/1.0`.
6. **لا فحص برمجي لـ robots/Crawl-delay:** `common.fetch_page` و`inspect_websites.py` لا يقرآن robots.txt؛ السماح الحالي ناتج عن سياسة robots المتسامحة لا عن فحص.
7. **TLS:** الشهادة سليمة حيًا (`tls_insecure=false`) لكن `common.fetch_page` ما زال يملك `insecure_fallback=True` يعيد المحاولة بـ `curl -k` عند أي خطأ شهادة دون تسجيل/حد.
8. **RSS/Sitemap:** `/ar/rss.xml` (200، 37,464 bytes، RSS 2.0 عام) و`/sitemap.xml` (200، 1,565 bytes، 10 sub-sitemaps) غير مستخدمين؛ `/ar/circulars.rss` و`/ar/circulars/feed` أعادا 404.
9. **المجمّعات:** SFDA يظهر في arbiter (عنصران) وrobots مسموح و`/terms` 404 و`/privacy` بلا منع؛ لا يظهر في bawadir كـ regulator ولا في rufof. لا يوجد انتهاك شروط مجمّع يحدد حكم sfda، وSFDA يملك زاحفًا رسميًا مباشرًا.

## Verdict

**noncompliant** — robots.txt يسمح بكل مسارات sfda.gov.sa والسلوك التقني منخفض الحجم، **لكن** سياسة الاستخدام الرسمية تمنع منعًا باتًا «نقل أو نسخ أو إنشاء روابط إلكترونية ... لأي من محتوياتها ... دون» الاستثناءات/الموافقة المسبقة، والمشروع يعيد نشر نسخ كاملة من 4 PDFs و3 لقطات HTML من محتوى الهيئة علنًا في `assets/`. هذا تعارض صريح مع منع إعادة إنتاج/نشر المحتوى الذي يعيد t3meem نشره فعليًا، فيوجب `noncompliant` وفق قواعد التصنيف. تُضاف مخاطر تقنية (UA متصفح مزيف لتجاوز WAF، غياب فحص robots/Crawl-delay، سقوط TLS `-k` الافتراضي).

## Required changes / Mitigations

**مطلوب:**
1. حذف النسخ الكاملة المنشورة من محتوى SFDA (`assets/pdf/sfda-*.pdf` و`assets/html/sfda-*.html`) وإزالة مساراتها من `_data/circulars.json` و`_data/manual_items.json` و`_data/groups.json` و`_data/arbiter_items.json` مع إبقاء البيانات الوصفية ورابط المصدر الرسمي فقط — أو الحصول على موافقة خطية مسبقة من الهيئة تسمح بالنسخ/النشر.
2. عدم إنشاء/نشر روابط إلكترونية لمحتوى SFDA إلا بعد «تقديم طلب محدد والحصول على موافقة الهيئة» وفق بند «استخدام الروابط»، أو الاكتفاء بالإسناد النصي/المعاينة بالصيغة المصرح بها.
3. استبدال UA المتصفح المزيف بمعرّف وصفي (مثل `t3meem-archive/1.0` مع بريد/رابط)، والتواصل مع الهيئة إذا رفض WAF المعرّف الوصفي بدل محاكاة متصفح كامل بصمت.
4. إضافة احترام robots.txt/Crawl-delay برمجيًا في `common.fetch_page`/`inspect_websites.py`، وتقييد سقوط TLS `-k` التلقائي وتوثيقه (لم يُفعّل حاليًا لـ SFDA).
5. إيقاف مسار التنزيل اليدوي الذي ينتهي بحفظ PDFs/HTML في `assets/` (`docs/fetch/sfda.md`، `monitor.py`، `audit_gaps.py`) أو تحويله لحفظ وصفي + رابط رسمي حتى موافقة الهيئة.

**تخفيفات:**
- الإبقاء على الحجم المنخفض (صفحة قائمة/تشغيل + حتى صفحتين داخليتين، بلا PDF تلقائي، كاش 900s، retries=1).
- عدم توسيع البروفايل ليجلب `?page=0..39` آليًا دون حاجة/موافقة، وإضافة تأخير مهذب وحد للصفحات.
- الإبقاء على رابط المصدر الرسمي وإسناد الهيئة في كل بطاقة، وتصحيح `source` للعنصر `sfda-ban-mechanism`.
- مراقبة robots.txt دوريًا، وتوثيق أن arbiter `/terms` 404 و`/privacy` لا يمنح ترخيص إعادة توزيع.

## Evidence quotes

```text
# https://www.sfda.gov.sa/robots.txt (HTTP 200, text/plain, 66 bytes; same on sfda.gov.sa)
User-agent: *
Disallow:

Sitemap: https://sfda.gov.sa/sitemap.xml
```

```text
# https://www.sfda.gov.sa/ar/terms-of-use (HTTP 200, 61,434 bytes HTML, content 2024-02-27, updated 26/07/2024)
جميع حقوق الطبع محفوظة للهيئة العامة للغذاء والدواء

استخدام أي وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لبوابة الهيئة العامة للغذاء والدواء.
القيام بأي إجراء يفرض حملاً غير معقول أو كبير بصورة غير مناسبة على البنية التحتية للبوابة.

يجب عليك تقديم طلب محدد، والحصول على موافقة الهيئة العامة للغذاء والدواء قبل إنشاء روابط إلكترونية لهذه البوابة، أو عرض أي من محتوياتها في إطار، أو الاشتراك في أية نشاطات مماثلة.

باستثناء ما هو وارد أعلاه يمنع منعاً باتاً نقل أو نسخ أو إنشاء روابط إلكترونية ببوابة الهيئة العامة للغذاء والدواء أو أي من محتوياتها، أو عرض أي منها في إطار.
```

```text
# https://www.sfda.gov.sa/ar/open-data (HTTP 200, 73,017 bytes)
البيانات المفتوحة هي تلك البيانات التي يُمكن لأي فرد استخدامها بحرية ودون قيود تقنية أو مالية أو قانونية.
# (open-data datasets only; circulars/PDFs are not listed there)
```

```text
# Live behaviour
https://www.sfda.gov.sa/ar/circulars UA Chrome full -> HTTP 200 81,297 bytes
https://www.sfda.gov.sa/ar/circulars UA "Mozilla/5.0" -> HTTP 200 245 bytes "Request Rejected"
common.fetch_page (UA Chrome 122) -> OK 200 77,532 bytes, tls_insecure=false
https://www.sfda.gov.sa/ar/circulars?page=39 -> 200 75,393 bytes (7 cards)
https://www.sfda.gov.sa/ar/circulars/20209 -> 200 61,353 bytes
sample PDF -> 200 application/pdf 169,249 bytes
```

```text
# Re-hosted copies tracked in git (git cat-file -s HEAD:<path>)
assets/pdf/sfda-ban-mechanism.pdf          582,466 bytes
assets/pdf/sfda-circulars-17281.pdf      1,253,784 bytes
assets/pdf/sfda-circulars-19751.pdf        215,875 bytes
assets/pdf/sfda-tobacco-registration.pdf 1,740,012 bytes
assets/html/sfda-tobacco-registration.html  61,794 bytes
assets/html/sfda-circulars-17281.html       28,643 bytes
assets/html/sfda-circulars-19751.html       19,175 bytes
```

```text
# https://law.arbiter.sa/robots.txt (HTTP 200, 172 bytes)
User-agent: *
Allow: /
Disallow: /admin
Disallow: /account
Disallow: /api/
Sitemap: https://law.arbiter.sa/sitemap.xml
# https://law.arbiter.sa/terms -> 404; /privacy -> 200 (no scraping/redistribution ban found)
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id sfda
```
