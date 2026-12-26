# ToS & robots audit — uqn (جريدة أم القرى / الجريدة الرسمية)

- **id:** `uqn`
- **authority:** جريدة أم القرى (الجريدة الرسمية)
- **listing:** https://portal.uqn.gov.sa/
- **audited:** 2026-12-26
- **verdict:** **noncompliant** (robots.txt يحظر /pdf-download/ المستخدم فعلياً + منع صريح للعملية الآلية والنسخ/النشر العام في الشروط والأحكام)

## Approach

راجعنا `_data/fetch_profiles/uqn.json`، `docs/fetch/uqn.md`، مدخل الجهة في `_data/authorities.json`، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، و«جميع» السكربتات ذات الصلة: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، `uqn_issue.py`، `_data/uqn_issues.json`، و`harvest_feeds.py`/`_data/feeds.json` (لا يوجد سجل uqn في feeds.json)، إضافةً إلى `bawadir_probe.py`/`_data/bawadir_window.json` لأن uqn يظهر في لقطة المجمّع (regulator=uqn، 116 عنصراً). لم نعدّل أي سكربت/بروفايل.

**جرد الروابط والـ endpoints المستخدمة فعلياً:**
- `https://www.uqn.gov.sa/rssFeed/pdf` (RSS أعداد الجمعة) — HTTP 200 text/xml 15,673 bytes.
- `https://www.uqn.gov.sa/digital?date=2026-12-25` (صفحة العدد؛ اكتشاف `pdf-download/<id>`) — HTTP 200 HTML 798,172 bytes؛ والمسار عبر `portal.uqn.gov.sa/digital?date=...` يعيد 301 إلى www.
- `https://www.uqn.gov.sa/pdf-download/163` (PDF كامل للعدد 5203) — HTTP 200 application/pdf 5,614,982 bytes، يبدأ `%PDF-1.6`؛ **محظور robots.txt**.
- `https://www.uqn.gov.sa/cdn/?url=uploads/pdf/2026/12/25/ummalqura_pdf-20261225-1.pdf&ts=122312` (يظهر في `discovered`/docs) — HTTP 200 application/pdf 5,614,982 bytes؛ **محظور robots.txt**.
- `https://www.uqn.gov.sa/rssFeed/21` (RSS القرارات والأنظمة) — HTTP 200 1,178,618 bytes.
- `https://www.uqn.gov.sa/decisions` — HTTP 200 HTML 816,232 bytes.
- `https://portal.uqn.gov.sa/` (الإدراج) — HTTP 301 → `https://www.uqn.gov.sa/` HTTP 200 856,846 bytes.
- صفحات `decisions-and-regulations/...` (روابط عناصر واردة في البروفايل/البارز) — عيّنة `.../4002647` HTTP 200.
- `https://www.uqn.gov.sa/sitemap_0.xml` (HTTP 200 text/xml 24,359 bytes) و`https://www.uqn.gov.sa/api/widget/52/json` (HTTP 200 JSON 1,322 bytes) مذكوران في الأدلة/الـplaybook لكنهما غير مستخدمين في البروفايل أو السكربتات.
- لا يوجد RSS في `_data/feeds.json` لـ uqn؛ لا SharePoint `_api` ولا `_next/data` ولا Strapi ولا search proxy في الشيفرة.
- `uqn_issue.py` ينزّل من `portal.uqn.gov.sa/digital?date=...` ثم `www.uqn.gov.sa/pdf-download/<id>` ويحفظ PDF كاملاً في `assets/pdf/uqn-issue-DATE.pdf`؛ السجل `_data/uqn_issues.json` و`_data/circulars.json`/`_data/manual_items.json` يشيرون إلى ملفات `/assets/pdf/uqn-issue-*.pdf` ولقطات `/assets/html/uqn-*.html` مع حقل `source` الرسمي.
- `coverage_audit.py`/`monitor.py`/`audit_gaps.py`/`expand.py` تبني روابط `portal.uqn.gov.sa/digital?date=...` للعرض فقط ولا تجلبها.
- `bawadir_probe.py` (مجمّع مشترك) يسحب `https://bawadir.io/en/regulators` و`/en/regulators/uqn?...`؛ لقطة `_data/bawadir_window.json` تحتوي 116 عنصراً `source` لها `uqn.gov.sa`.

## Robots.txt

`curl -L https://www.uqn.gov.sa/robots.txt` → **HTTP 200** `text/plain` 556 bytes؛ و`https://portal.uqn.gov.sa/robots.txt` → **HTTP 301** إلى `https://www.uqn.gov.sa/robots.txt`:

```text
User-agent: Baiduspider
Disallow: /
...
User-agent: Twitterbot
Crawl-delay: 25

User-agent: *
Disallow: /*page=
Disallow: /*redirect=
Disallow: /ajax/
# Gazette issue PDFs - temporarily excluded from search (Dec 2026) 
Disallow: /pdf-download/ 
Disallow: /cdn/*url=uploads/pdf/*.pdf 
Disallow: /cdn/*url=uploads%2Fpdf%2F*.pdf

Sitemap: https://www.uqn.gov.sa/sitemap_0.xml
```

- **User-Agent الفعلي:** `common.UA` هو `Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36`، والبروفايل يرسل `User-Agent: Mozilla/5.0`، و`uqn_issue.py` يرسل Chrome 122 الكامل. كلها تنتمي لمجموعة `User-agent: *` (لا تطابق Twitterbot أو البوتات المذكورة بالاسم).
- **Crawl-delay:** القيمة `25` ثانية موجودة فقط في مجموعة `Twitterbot`. **لا يوجد Crawl-delay لمجموعة `*`** التي تنطبق علينا؛ لذلك `crawl_delay_seconds = null`. (يفسّر هذا ملاحظة الفحص المسبق الخاطئة.)
- **RFC 9309 longest-match لكل مسار مستخدم:**
  - `https://www.uqn.gov.sa/rssFeed/pdf` → **مسموح** (لا Disallow مطابق).
  - `https://www.uqn.gov.sa/rssFeed/21` → **مسموح**.
  - `https://www.uqn.gov.sa/digital?date=...` و`https://portal.uqn.gov.sa/digital?date=...` → **مسموح** (`/*page=` لا يطابق `?date=`).
  - `https://www.uqn.gov.sa/decisions` و`.../decisions-and-regulations/...` → **مسموح**.
  - `https://www.uqn.gov.sa/pdf-download/163` → **محظور** بقاعدة `Disallow: /pdf-download/` (أطول مطابقة).
  - `https://www.uqn.gov.sa/cdn/?url=uploads/pdf/...pdf` → **محظور** بقاعدة `Disallow: /cdn/*url=uploads/pdf/*.pdf`.
- **الخلاصة:** يوجد مسار مستخدم فعلياً محظور (PDF downloads) في البروفايل و`uqn_issue.py` و`inspect_websites.py` و`verify_site_profile.py`، وهذا وحده يمنع حكم `compliant`.

## Terms of Service

- **الشروط والأحكام:** `https://www.uqn.gov.sa/terms-and-conditions` HTTP 200 HTML 794,376 bytes (الرابط موجود في تذييل الموقع). النصوص الحرفية:
  - «الاستخدام الغير المشروع»: «استخدام عملية آلية لمعالجة، مراقبة، نسخ، استخراج أي صفحات موجودة على موقع جريدة أم القرى أو أي معلومات أو محتوى أو بيانات يحتويها... دون الحصول على الموافقة الخطية المسبقة من قبلنا.» وكذلك «استخدام عملية آلية لتجميع أو دمج المعلومات...» و«إقامة عرض عام، لأي جزء من محتوى موقع جريدة أم القرى دون الموافقة الخطية المسبقة من قبلنا.»
  - «الاستخدام المشروع»: «تلتزم بعدم نسخ، تحميل، إعادة إنتاج، إعادة نشر، تأطير، بث، أو إرسال بأي شكل من الأشكال أي من المواد التي يوفرها موقع جريدة أم القرى باستثناء استخداماتك الشخصية غير التجارية فقط.»
- **سياسة الخصوصية:** `https://www.uqn.gov.sa/privacy-policy` HTTP 200 HTML 789,377 bytes: «إن حقوق الطبع والنشر والمعلومات والمواد المتوفرة والموجودة على جريدة أم القرى هي أصول تعود ملكيتها للجريدة.» و«يمنع منعاً باتاً نسخها أو نشرها أو استخدامها بطريقة تخالف ما نشرت لأجله أو أن تستغل لأهداف ومصالح شخصية دون إذن خطي مسبق من جريدة أم القرى، لذا في أي من حالات الاستخدام النظامي؛ يجب الإشارة إلى جريدة أم القرى كمصدر لتلك المعلومات.»
- **بيانات رسمية** `https://www.uqn.gov.sa/news/official-statements` HTTP 200 (815,638 bytes) صفحة محتوى وليست شروط استخدام إضافية. لا صفحة API/open-data بشروط منفصلة رصدت في الشيفرة أو التذييل.
- **bawadir.io (مجمّع مشترك):** `https://bawadir.io/en/terms` HTTP 200 23,919 bytes؛ البند 8: «You agree not to: ... (b) scrape, crawl, or use any robot or automated means to access the Service ... (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use». `https://bawadir.io/robots.txt` HTTP 200 ويسمح بمسار `/en/regulators/...` لكن الشروط تمنعه تعاقدياً.

## Findings

1. **مخالفة robots.txt قائمة:** `/pdf-download/163` مستخدم في `fetch_urls` ويجلبه `inspect_websites.py`/`verify_site_profile.py`، و`uqn_issue.py` ينزّل `/pdf-download/<id>` ويحفظه. القاعدة `Disallow: /pdf-download/` تنطبق على UA لدينا؛ الطلب الحي أعاد PDF كاملاً (5.6MB). كذلك رابط CDN المحظور مذكور في `discovered`.
2. **منع صريح في الشروط للعملية الآلية:** بند «الاستخدام الغير المشروع» يمنع المعالجة/المراقبة/النسخ/الاستخراج الآلي دون موافقة خطية مسبقة — ينطبق على `inspect_websites.py`/`monitor.py`/`verify_site_profile.py`/`uqn_issue.py` وجميع طلبات RSS/HTML.
3. **إعادة النشر/الاستضافة الكاملة:** الأرشيف يشير إلى `assets/pdf/uqn-issue-*.pdf` و`assets/html/uqn-*.html` (في `circulars.json` و`manual_items.json`)؛ الشروط تسمح بالنسخ/التحميل للاستخدام الشخصي غير التجاري فقط وتمنع «إقامة عرض عام» لأي جزء دون موافقة خطية، وسياسة الخصوصية تمنع النسخ/النشر دون إذن خطي. حقل `source` الرسمي موجود (إسناد جيد) لكنه لا يكفي وحده.
4. **UA/TLS/robots:** البروفايل و`common.py` يستخدمان UA متصفحاً مزيفاً غير وصفي؛ `common.fetch_page` فيه `insecure_fallback=True` (curl -k عند فشل TLS)؛ لا فحص برمجي لـ robots.txt ولا التزام بـ Crawl-delay. لا WAF/CAPTCHA/login/paywall bypass ولا endpoints داخلية غير موثقة في المسار المستخدم.
5. **معدل الطلبات:** `inspect_websites.py` threads=12 على مستوى الجهات (متسلسل داخل الجهة)، follow=2، كاش 900s، retries=1؛ خفيف نسبياً لكنه لا يزيل مخالفة robots/الشروط. `feeds.json` لا يتضمن uqn.
6. **GLOBAL/SHARED — bawadir.io:** `bawadir_probe.py` يسحب bawadir.io آلياً بما فيه `regulator=uqn` (116 عنصراً في `_data/bawadir_window.json`)؛ البند 8(b) يمنع الحصد الآلي صراحةً والبند 8(a) يمنع النسخ/إعادة النشر خارج الاستخدام الداخلي. يسجّل كمكوّن مشترك/عام ويُعالج في تدقيق bawadir؛ uqn ليست معتمدة عليه حصراً (لها سكربت رسمي مباشر).
7. **arbiter/rufof:** لا توجد عناصر uqn في `arbiter_items.json` ولا في فهارس rufof/watch_indexes؛ لا ينطبق عليهما.

## Verdict

**noncompliant** — يوجد مسار مستخدم فعلياً محظور في robots.txt لمجموعة `User-agent: *` (`/pdf-download/`، وأيضاً CDN PDFs)، إضافةً إلى منع صريح في الشروط والأحكام لأي «عملية آلية لمعالجة، مراقبة، نسخ، استخراج» دون موافقة خطية مسبقة ومنع النسخ/التحميل/إعادة النشر إلا للاستخدام الشخصي غير التجاري، مع إشارة الأرشيف إلى إعادة استضافة PDF/HTML كاملة. كما يستخدم المشروع UA مزيفاً وسقوط TLS `-k`، ويسحب bawadir.io آلياً بما فيه uqn بمخالفة شروطه (مشكلة مشتركة/عامة إضافية).

## Required changes / Mitigations

**إلزامي (لإزالة عدم الامتثال):**
1. إزالة `https://www.uqn.gov.sa/pdf-download/<id>` (ورابط `/cdn/?url=uploads/pdf/...pdf`) من البروفايل وجميع مسارات الجلب (`uqn_issue.py`، `inspect_websites.py`، `verify_site_profile.py`، `common.py`)؛ احترام `Disallow: /pdf-download/` فعلياً أو الحصول على موافقة خطية مسبقة من جريدة أم القرى.
2. إيقاف أي عملية آلية على uqn.gov.sa (RSS، `/digital?date=...`، `/decisions`، فحص HTML الدوري عبر `inspect_websites.py`) حتى الحصول على موافقة خطية مسبقة من الجريدة وفق بند «الاستخدام الغير المشروع»، أو إزالة المصدر من الحصد الآلي والاعتماد على مصدر/اتفاق مسموح.
3. إيقاف إعادة الاستضافة العامة لملفات `/assets/pdf/uqn-issue-*.pdf` ولقطات `/assets/html/uqn-*.html` ما لم يوجد إذن خطي؛ الاكتفاء بالبيانات الوصفية ورابط المصدر الرسمي مع الإسناد الصريح «جريدة أم القرى» وعدم الاستخدام التجاري، أو الحصول على إذن كتابي.
4. إيقاف/تقييد `bawadir_probe.py` عن الزحف الآلي لـ bawadir.io (وإزالة الاعتماد على `_data/bawadir_window.json` لـ uqn) التزاماً بالبند 8(a)/(b) من شروط bawadir.io.
5. استبدال UA المزيف بمعرّف وصفي (مثل `t3meem-archive/1.0`) مع جهة اتصال، وتنفيذ فحص robots.txt وCrawl-delay/تأخير مهذب في `common.fetch_page`، وتعطيل `insecure_fallback=True` لـ uqn.

**تخفيفات إضافية:**
- تثبيت سلسلة شهادات uqn بدل السقوط إلى `curl -k`.
- الإبقاء على الكاش (900s)، retries=1، والطلب المتسلسل داخل الجهة، وحد أعلى للصفحات عند أي إذن مستقبلي.
- الإبقاء على رابط المصدر الرسمي والإسناد وعدم الإيحاء برعاية رسمية/تعديل المحتوى والامتناع عن الاستخدام التجاري.
- توثيق أي موافقة خطية مستقبلية وتحديث البروفايل/الحكم.

## Evidence quotes

```text
# https://www.uqn.gov.sa/robots.txt (HTTP 200, 556 bytes; portal 301 -> www)
User-agent: Twitterbot
Crawl-delay: 25

User-agent: *
Disallow: /*page=
Disallow: /*redirect=
Disallow: /ajax/
# Gazette issue PDFs - temporarily excluded from search (Dec 2026) 
Disallow: /pdf-download/ 
Disallow: /cdn/*url=uploads/pdf/*.pdf 
Disallow: /cdn/*url=uploads%2Fpdf%2F*.pdf

Sitemap: https://www.uqn.gov.sa/sitemap_0.xml
```

```text
# https://www.uqn.gov.sa/terms-and-conditions (HTTP 200, 794,376 bytes)
الاستخدام الغير المشروع
يقر الزائر بعدم استخدام موقع جريدة أم القرى أو الخدمات التابعة له التالية سواء قام بها الزائر / المستخدم شخصياً أو من خلال طرف ثالث.
استخدام عملية آلية لمعالجة، مراقبة، نسخ، استخراج أي صفحات موجودة على موقع جريدة أم القرى أو أي معلومات أو محتوى أو بيانات يحتويها أو يتم الوصول إليها عن طريق جريدة أم القرى أو الخدمات التابعة له، دون الحصول على الموافقة الخطية المسبقة من قبلنا.
استخدام عملية آلية لتجميع أو دمج المعلومات، أو المحتوى أو البيانات التي يحتويها أو يمكن الوصول إليها عن طريق جريدة أم القرى...
إقامة عرض عام، لأي جزء من محتوى موقع جريدة أم القرى دون الموافقة الخطية المسبقة من قبلنا.

الاستخدام المشروع
تلتزم بعدم نسخ، تحميل، إعادة إنتاج، إعادة نشر، تأطير، بث، أو إرسال بأي شكل من الأشكال أي من المواد التي يوفرها موقع جريدة أم القرى باستثناء استخداماتك الشخصية غير التجارية فقط.
```

```text
# https://www.uqn.gov.sa/privacy-policy (HTTP 200, 789,377 bytes)
حقوق الملكية
إن حقوق الطبع والنشر والمعلومات والمواد المتوفرة والموجودة على جريدة أم القرى هي أصول تعود ملكيتها للجريدة.
يمنع منعاً باتاً نسخها أو نشرها أو استخدامها بطريقة تخالف ما نشرت لأجله أو أن تستغل لأهداف ومصالح شخصية دون إذن خطي مسبق من جريدة أم القرى، لذا في أي من حالات الاستخدام النظامي؛ يجب الإشارة إلى جريدة أم القرى كمصدر لتلك المعلومات.
```

```text
# https://www.uqn.gov.sa/pdf-download/163 (live; Disallowed by /pdf-download/)
HTTP 200 final=https://www.uqn.gov.sa/pdf-download/163 type=application/pdf size=5614982
%PDF-1.6
# https://www.uqn.gov.sa/cdn/?url=uploads/pdf/2026/12/25/ummalqura_pdf-20261225-1.pdf&ts=122312
HTTP 200 type=application/pdf size=5614982  (Disallowed by /cdn/*url=uploads/pdf/*.pdf)
```

```text
# https://bawadir.io/en/terms (HTTP 200, 23,919 bytes)
8. Acceptable use
You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.
```

```text
# Allowed components (HTTP 200)
https://www.uqn.gov.sa/rssFeed/pdf   text/xml 15673
https://www.uqn.gov.sa/rssFeed/21    text/xml 1178618
https://www.uqn.gov.sa/digital?date=2026-12-25  text/html 798172
https://www.uqn.gov.sa/decisions     text/html 816232
https://portal.uqn.gov.sa/           301 -> https://www.uqn.gov.sa/ (200, 856846)
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id uqn
```
