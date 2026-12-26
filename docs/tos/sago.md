# ToS & robots audit — sago (الهيئة العامة للأمن الغذائي / GFSA)

- **id:** `sago`
- **authority:** الهيئة العامة للأمن الغذائي
- **listing:** https://www.gfsa.gov.sa/ (النطاق القديم sago.gov.sa لم يعد يُحلّ DNS)
- **audited:** 2026-12-26
- **verdict:** **conditional** (متوافق مع robots.txt ولا توجد إعادة نشر حالية لمحتوى GFSA، لكن يلزم إصلاح User-Agent، وفحص robots/Crawl-delay برمجيًا، وتقييد سقوط TLS إلى `-k`، والبقاء على الربط والإسناد)

## Approach

راجعنا `_data/fetch_profiles/sago.json`، `docs/fetch/sago.md`، مدخل `sago` في `_data/authorities.json`، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، و`_data/feeds.json` (لا يحتوي أي رابط لـ sago)، بالإضافة إلى الشيفرة ذات الصلة: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، و`bawadir_probe.py` (المجمّع الذي يظهر فيه GFSA في `_data/bawadir_window.json`). لم يُعدَّل أي سكربت أو بروفايل.

**جرد المصادر المستخدمة فعليًا:**
- `www.gfsa.gov.sa` (منصة Odoo):
  - `https://www.gfsa.gov.sa/` (صفحة الإدراج الرسمية، HTTP 200 HTML 49,340 bytes)
  - `https://www.gfsa.gov.sa/blog/khbr-lhyy-1/feed?limit=50` (خلاصة Atom الرسمية، HTTP 200 `application/atom+xml` 46,915 bytes، 50 عنصرًا؛ بدون `Accept-Language` يعيد 303 إلى `/en`)
  - `https://www.gfsa.gov.sa/blog/khbr-lhyy-1` وصفحات الترقيم `/blog/khbr-lhyy-1/page/2..` (HTTP 200 HTML)
  - `https://www.gfsa.gov.sa/regulations` (HTTP 200 HTML 64,850 bytes)
  - `https://www.gfsa.gov.sa/announcements` (HTTP 200 HTML 43,863 bytes)
  - `https://www.gfsa.gov.sa/web/content/10882` (ملف PDF تنظيمي، HTTP 200 `application/pdf` 306,401 bytes يبدأ بـ `%PDF-1.7`)
  - `https://www.gfsa.gov.sa/ln` (تفاصيل إعلان، HTTP 200 HTML 44,002 bytes)
  - `https://www.gfsa.gov.sa/sitemap.xml` (HTTP 200 `application/xml` 23,308 bytes، مذكور في ملاحظات البروفايل للاسترجاع التاريخي)
  - منشورات `/blog/khbr-lhyy-1/<slug>` المذكورة في `discovered` (HTTP 200)
- **غير مستخدم/مرفوض:** توجد `feeds.json` بلا sago؛ `/rss` و`/rss.xml` و`/feed` و`/atom.xml` تعيد 404؛ `POST /web/dataset/call_kw` (Odoo JSON-RPC) يعيد `{"error":{"code":100,"message":"Odoo Session Expired"}}` ولا يُستخدم؛ لا SharePoint `_api` ولا `_next/data` ولا Strapi ولا search proxy. النطاق القديم `sago.gov.sa` و`www.sago.gov.sa` لا يُحلّان (`curl: (6) Could not resolve host`).
- **روابط تذييل/سياسات تم التحقق منها:** `/privacy-policy`، `/safe-use-policy`، `/freedom-of-information-policy`، `/service-level-agreement`، `/cookie-policy`، `/accessibility-policy`، `/terms` و`/en/terms`. `/terms-of-use` و`/terms-and-conditions` و`/disclaimer` تعيد 404. `https://my.gov.sa/ar/content/e-participation` يعيد 403 مع وكيل المتصفح القياسي؛ `https://data.gov.sa/` يعيد 200 ولا يحوي شروطًا خاصة بـ GFSA.
- **مجمّع مشترك:** `https://bawadir.io/en/regulators/gfsa?...` عبر `bawadir_probe.py`؛ `_data/bawadir_window.json` (النافذة 2026-09-21..2026-12-22) يضم **16 عنصرًا** بوسم `regulator=gfsa`. يُدرج كمكوّن GLOBAL/SHARED فقط ولا يحدد حكم sago. لا عناصر sago/GFSA في `arbiter_items.json`.

## Robots.txt

`https://www.gfsa.gov.sa/robots.txt` → HTTP 200 `text/plain; charset=utf-8` (1,528 bytes)، و`https://gfsa.gov.sa/robots.txt` يحوّل إلى نفس الملف. المقتطف:

```text
User-agent: *
Sitemap: https://www.gfsa.gov.sa/sitemap.xml

Allow: /
Disallow: /my/*
Disallow: /*/my/*
...
Disallow: */page/*/*
Disallow: *?*page=
Disallow: *?*search=*
...
Disallow: */web/login*
Disallow: /web?*
```

- يوجد 53 قاعدة `Disallow` **ولا يوجد `Crawl-delay`**.
- وفق RFC 9309 (longest-match) مجموعة `User-agent: *` تنطبق على كلٍّ من `common.UA` (Chrome 122) وطلبات البروفايل (لا توجد ترويسة UA بديلة). قاعدة السماح `Allow: /` تطابق كل المسارات، ولا توجد قاعدة `Disallow` أطول تطابق أي مسار مستخدم:
  - خلاصة `/blog/khbr-lhyy-1/feed?limit=50` مسموحة (لا تطابق `*?*page=` ولا `*?*search=*`).
  - `/regulations` و`/announcements` و`/blog/khbr-lhyy-1` و`/ln` مسموحة.
  - `/web/content/10882` مسموح (قواعد `/web/*` تحظر login/reset/signup و`/web?*` فقط).
  - `/blog/khbr-lhyy-1/page/2` مسموح؛ قاعدة `*/page/*/*` تتطلب مقطعين بعد `/page/` ولا تطابق `/page/2` (تم الجلب حيًا HTTP 200).
  - `sitemap.xml` مسموح.
- **لا يوجد أي مسار مستخدم محظور في robots.txt.**
- **التحقق الحي:** كل عناوين البروفايل أعادت HTTP 200 مع TLS متحقق دون `-k` (`SSL certificate verify ok`، شهادة DigiCert لـ `*.gfsa.gov.sa`). لكن `_data/inspection_state.json` يحفظ `tls_insecure: true` لسجلات sago بتاريخ 2026-12-22، أي أن `common.fetch_page` استخدم سقوط `curl -k` سابقًا.
- `https://bawadir.io/robots.txt` → HTTP 200 `text/plain` (283 bytes): `User-agent: * / Allow: /` مع `Disallow` لـ `/api/` و`/en/signin` و`/en/browse?` ومسارات مشابهة؛ مسار `/en/regulators/gfsa?...` مسموح، ولا `Crawl-delay`.

## Terms of Service

- **صفحة `/terms`** — `https://www.gfsa.gov.sa/terms` (HTTP 200 HTML 44,465 bytes؛ `/en/terms` 200): قالب Odoo افتراضي غير مكتمل:
  > "STANDARD TERMS AND CONDITIONS OF SALE ... You should update this document to reflect your T&C. Below text serves as a suggestion and doesn’t engage Odoo S.A. responsibility."
- **سياسة الخصوصية** — `https://www.gfsa.gov.sa/privacy-policy` (HTTP 200 HTML 60,504 bytes، آخر تعديل 02/09/2026):
  > «إن حقوق الطبع والنشر والمعلومات والمواد المتوفرة والموجودة على موقع الهيئة العامة للأمن الغذائي هي أصول تعود ملكيتها للهيئة. يمنع منعاً باتاً نسخها أو نشرها أو استخدامها بطريقة تخالف ما نشرت لأجله أو أن تستغل لأهداف ومصالح شخصية دون إذن خطي مسبق من الهيئة. لذا في أي من حالات الاستخدام النظامي؛ يجب الإشارة إلى الهيئة العامة للأمن الغذائي كمصدر لتلك المعلومات.»
  >
  > «كما يمنع منعاً باتاً إجراء محاولات الوصول غير المصرح بها إلى هذا الموقع، أو أي من أنظمته، أو محاولات تغيير محتوياته، أو تعطيل الوصول إليه، أو محاولات إلحاق الضرر بالموقع بأي شكل من الأشكال.»
- **سياسة الاستخدام الآمن** — `https://www.gfsa.gov.sa/safe-use-policy` (HTTP 200 HTML 46,975 bytes، آخر تعديل 16/01/2026):
  > «إن حقوق الطبع والنشر والمعلومات والمواد وكافة حقوق الملكية الفكرية المتوفرة والموجودة على الموقع وصفحات الخدمات فيه هي أصول تعود ملكيتها للهيئة أو جهات أخرى تابعة أو تتعامل مع الهيئة ويمنع منعاً باتاً نسخها أو نشرها أو استخدامها بطريقة تخالف ما نشرت لأجله أو أن تستغل لأهداف ومصالح شخصية دون إذن خطي مسبق من الهيئة. وفي حال موافقة الهيئة الخطية، تجب الإشارة إلى الهيئة كمصدر لتلك المعلومات خلال الاستخدام.»
  >
  > «حيث لا يجوز استخدام هذه البيانات أو المعلومات لغرض آخر غير الاستخدام العام.»
- **سياسة حرية المعلومات** (`/freedom-of-information-policy`، 200، آخر تعديل 13/01/2026)، **اتفاقية مستوى الخدمة** (`/service-level-agreement`، 200، 13/04/2025)، و**سياسة ملفات تعريف الارتباط** (`/cookie-policy`، 200) لا تتضمن منعًا لـ scraping/الحشد الآلي.
- **الخلاصة:** لا يوجد بند يمنع صراحةً الحصد/الزحف الآلي أو bots أو scraping للصفحات العامة؛ الممنوع هو الوصول غير المصرح به/التحايل/التعطيل، واستخدام المحتوى على وجه يخالف ما نُشر لأجله أو لمصالح شخصية دون إذن خطي. **bawadir.io Terms** — `https://bawadir.io/en/terms` (HTTP 200 HTML 7,740 bytes): البند 8 Acceptable use:
  > "You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation."

## Findings

1. **Robots متسامح:** كل مسارات gfsa المستخدمة مسموحة (`User-agent: *`، `Allow: /` بلا `Disallow` مطابق) ولا `Crawl-delay`.
2. **لا منع صريح للحصد الآلي:** سياسة الخصوصية وسياسة الاستخدام الآمن تمنعان الوصول غير المصرح به والتحايل والنسخ/النشر المخالف، لكنهما لا تمنعان قراءة الصفحات العامة آليًا. صفحة `/terms` قالب Odoo غير مستكمل.
3. **حقوق النشر وخطة الأرشفة:** الأرشيف الحالي لا يحتوي أي سند لـ sago (`circulars.json` و`manual_items.json` بلا gfsa/sago، ولا توجد مجلدات `assets` في هذه الشجرة)، لذا لا توجد إعادة نشر حالية لـ PDF/HTML. أي إضافة مستقبلية يجب أن تكتفي بالرابط الرسمي والإسناد وعدم إعادة نشر PDF `/web/content/10882` أو لقطات HTML كاملة علنًا إلا بإذن خطي.
4. **User-Agent مزيف:** `common.UA` هو `Mozilla/5.0 ... Chrome/122.0 Safari/537.36` غير وصفي ولا يذكر t3meem.
5. **لا احترام برمجي لـ robots/Crawl-delay:** `common.fetch_page` و`inspect_websites.py` لا يقرآن `robots.txt`؛ السماح الحالي صدفةً متوافق.
6. **سقوط TLS غير آمن:** `insecure_fallback=True` في `common.fetch_page` يسقط صامتًا إلى `curl -k` عند أي خطأ شهادة؛ `_data/inspection_state.json` يسجل `tls_insecure: true` لـ sago في 2026-12-22 رغم أن TLS يتحقق حاليًا دون `-k`.
7. **بلا تجاوزات أو endpoints داخلية:** لا `curl -k` مطلوب حاليًا، ولا CAPTCHA/login/WAF bypass، ولا SharePoint `_api` أو `_next/data` أو Strapi أو search proxy. Odoo JSON-RPC المذكور في الملاحظات يفشل بجلسة ولا يُستخدم.
8. **سلوك خفيف:** يفحص `inspect_websites.py` مصادر البروفايل (4) ثم حتى صفحتين استكشافيتين لكل جهة، `timeout=20s`، `threads=12` على مستوى الجهات (تسلسلي لكل جهة)، كاش 900 ثانية و`retries=1`. `verify_site_profile.py --repo . --id sago --live` ينجح (`http=200`, `bytes=46915`, `candidates=0`).
9. **إسناد المصدر:** البروفايل يحفظ روابط المنشورات الرسمية على `www.gfsa.gov.sa`؛ لا توجد حاليًا سندات معاد نشرها لـ sago.
10. **GLOBAL/SHARED:** `bawadir_probe.py` يسحب bawadir.io آليًا رغم أن البند 8(b) من شروطه يمنع scrape/crawl/automated means، وتظهر 16 عنصر GFSA في `_data/bawadir_window.json`. تسجَّل كمسألة مشتركة ولا تُستخدم وحدها لتحديد حكم sago (للموقع بروفايل/مكشطة رسمية مباشرة).

## Verdict

**conditional** — لا خرق لـ robots.txt (كل المسارات مسموحة بلا Crawl-delay)، ولا منع صريح للحصد الآلي في شروط GFSA، ولا إعادة نشر حالية لمحتوى sago (0 سندات في الأرشيف). المخاطر القابلة للإدارة: User-Agent مزيف، غياب فحص robots/Crawl-delay برمجيًا، سقوط TLS إلى `curl -k` مسجل سابقًا، وقيد حقوق الملكية الذي يوجب الإسناد وعدم إعادة النشر الكامل دون إذن. المخالفة المشتركة لباوادر GLOBAL/SHARED منفصلة ولا تحدد حكم الموقع.

## Required changes / Mitigations

**مطلوب:**
- تغيير `common.UA`/البروفايل إلى وكيل وصفي مثل `t3meem-archive/1.0 (+contact)` بدل Chrome 122 المزيف.
- إضافة فحص برمجي لـ `robots.txt` وفق RFC 9309 واحترام أي `Crawl-delay` قبل الطلبات.
- تقييد/تعطيل السقوط الصامت إلى `curl -k` لمضيف gfsa وعدم استخدام TLS غير متحقق إلا بتبرير مسجل.
- الاكتفاء بالروابط الرسمية والإسناد لأي سند sago مستقبلي، وعدم إعادة استضافة PDF `/web/content/10882` أو لقطات HTML كاملة علنًا دون إذن خطي مسبق.
- إيقاف/تقييد سحب bawadir.io في `bawadir_probe.py` التزامًا بالبند 8(b) من شروطه (مسألة GLOBAL/SHARED).

**تحسينات وقائية:**
- البقاء على خلاصة Atom وصفحات HTML الرسمية فقط وعدم استخدام JSON-RPC الداخلي أو أي API غير معلن.
- الإبقاء على الوتيرة المنخفضة والكاش (900 ثانية) و`retries=1` وعدم تنزيل PDFs تلقائيًا أثناء الفحص.
- مراجعة سياسة الخصوصية وسياسة الاستخدام الآمن دوريًا لأن `/terms` قالب Odoo غير مستكمل.

## Evidence quotes

```text
# https://www.gfsa.gov.sa/robots.txt (HTTP 200, text/plain, 1,528 bytes)
User-agent: *
Sitemap: https://www.gfsa.gov.sa/sitemap.xml

Allow: /
Disallow: /my/*
Disallow: /*/my/*
...
Disallow: */page/*/*
Disallow: *?*page=
Disallow: *?*search=*
...
Disallow: */web/login*
Disallow: /web?*
# لا Crawl-delay؛ 53 قاعدة Disallow لا تحجب أي مسار مستخدم وفق RFC 9309
```

```text
# https://www.gfsa.gov.sa/privacy-policy (HTTP 200, 60,504 bytes, آخر تعديل 02/09/2026)
إن حقوق الطبع والنشر والمعلومات والمواد المتوفرة والموجودة على موقع الهيئة العامة للأمن الغذائي هي أصول تعود ملكيتها للهيئة. يمنع منعاً باتاً نسخها أو نشرها أو استخدامها بطريقة تخالف ما نشرت لأجله أو أن تستغل لأهداف ومصالح شخصية دون إذن خطي مسبق من الهيئة. لذا في أي من حالات الاستخدام النظامي؛ يجب الإشارة إلى الهيئة العامة للأمن الغذائي كمصدر لتلك المعلومات.

كما يمنع منعاً باتاً إجراء محاولات الوصول غير المصرح بها إلى هذا الموقع، أو أي من أنظمته، أو محاولات تغيير محتوياته، أو تعطيل الوصول إليه، أو محاولات إلحاق الضرر بالموقع بأي شكل من الأشكال.
```

```text
# https://www.gfsa.gov.sa/safe-use-policy (HTTP 200, 46,975 bytes, آخر تعديل 16/01/2026)
إن حقوق الطبع والنشر والمعلومات والمواد وكافة حقوق الملكية الفكرية المتوفرة والموجودة على الموقع وصفحات الخدمات فيه هي أصول تعود ملكيتها للهيئة أو جهات أخرى تابعة أو تتعامل مع الهيئة ويمنع منعاً باتاً نسخها أو نشرها أو استخدامها بطريقة تخالف ما نشرت لأجله أو أن تستغل لأهداف ومصالح شخصية دون إذن خطي مسبق من الهيئة. وفي حال موافقة الهيئة الخطية، تجب الإشارة إلى الهيئة كمصدر لتلك المعلومات خلال الاستخدام.

حيث لا يجوز استخدام هذه البيانات أو المعلومات لغرض آخر غير الاستخدام العام.
```

```text
# https://www.gfsa.gov.sa/terms (HTTP 200, 44,465 bytes)
STANDARD TERMS AND CONDITIONS OF SALE ... You should update this document to reflect your T&C. Below text serves as a suggestion and doesn’t engage Odoo S.A. responsibility.
```

```text
# https://www.gfsa.gov.sa/blog/khbr-lhyy-1/feed?limit=50 (HTTP 200, application/atom+xml, 46,915 bytes)
<?xml version="1.0" encoding="utf-8"?>
<feed xmlns="http://www.w3.org/2005/Atom">
```

```text
# https://www.gfsa.gov.sa/web/content/10882 (HTTP 200, application/pdf, 306,401 bytes)
%PDF-1.7
```

```text
# https://www.gfsa.gov.sa/web/dataset/call_kw (POST JSON-RPC, HTTP 200 application/json)
{"jsonrpc": "2.0", "id": null, "error": {"code": 100, "message": "Odoo Session Expired", ...}}
```

```text
# https://bawadir.io/en/terms (HTTP 200, HTML, 7,740 bytes)
8. Acceptable use — You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.
```

```text
# https://bawadir.io/robots.txt (HTTP 200, text/plain, 283 bytes)
User-agent: *
Allow: /
Disallow: /api/
Disallow: /en/signin
...
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id sago
```
