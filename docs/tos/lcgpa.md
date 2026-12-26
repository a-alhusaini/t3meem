# lcgpa — هيئة المحتوى المحلي والمشتريات الحكومية (lcgpa.gov.sa)

- **id:** `lcgpa`
- **authority:** هيئة المحتوى المحلي والمشتريات الحكومية
- **listing:** https://lcgpa.gov.sa/
- **audited:** 2026-12-26
- **verdict:** **conditional**

## Approach

راجعنا `_data/fetch_profiles/lcgpa.json` و`docs/fetch/lcgpa.md`، ومدخل `lcgpa` في `_data/authorities.json` (الطريقة `manual`)، و`_data/tos_profiles/_template.json`، و`docs/tos/README.md`. وفُحصت السكربتات المشتركة: `common.py` و`inspect_websites.py` و`verify_site_profile.py` و`monitor.py` و`coverage_audit.py`، إضافة إلى `probe_authorities.py` وحالة `_data/authority_probe.json`/`_data/inspection_state.json`/`_data/coverage.json`/`_data/sweep_log.json` و`_data/feeds.json`. جرى التحقق الحي عبر `curl` وChromium بلا `-k` (TLS متحقق: `ssl_verify_result=0`) ولم يُعدَّل أي سكربت أو بروفايل.

**جرد المصادر والـendpoints الحية (المضيف النشط الوحيد `lcgpa.gov.sa`):**

- **`_data/fetch_profiles/lcgpa.json` (استراتيجية `sitemap`):**
  - العنوان الحي الوحيد في `fetch_urls`: `https://lcgpa.gov.sa/sitemap.xml` — HTTP 200 `application/xml` 10,899 bytes، 114 عنصر `<ns1:loc>` (57 عربي `ar_SA` و57 إنجليزي `en_US`) تحت `/Link/<lang>/...`. الترويسات في البروفايل: `User-Agent` متصفح Chrome/122 + `Accept: application/xml,text/xml,*/*;q=0.8` + `Accept-Language: ar,en;q=0.9`.
  - `discovered.circular_urls` (12 رابطًا لا يجلبها السكربت): مسارات `/Link/ar_SA/Systems___Guidelines` و`Legislation` و`Policy` و`DocumentAndForms` و`GuidenceManual` و`MandatoryListNationalProducts` و`Factories_National_Sources_of_Mandatory_List_Products` و`News_and_Articles` و`Media_Center` و`Initiatives_Legislation`، و`/Link/en_US/Systems___Guidelines`، و`/p/ar_SA/MandatoryListNationalProducts/Documents`.
  - ملاحظات البروفايل تذكر واجهة Mendix الداخلية `/xas/` و`/filetransfer/` و`/mxclientsystem/` وتحدي `/TSPD/` ومنصة `https://lcgpa.futurex.sa/mod/folder/view.php?id=1096`؛ لا يجلب أي سكربت هذه المسارات حاليًا.
- **الإدراج الرسمي:** `https://lcgpa.gov.sa/` — HTTP 200 `text/html` 19,610 bytes، هيكل Mendix SPA + تحدي F5 TSPD فقط (لا محتوى في HTML الثابت). يستخدمه `probe_authorities.py` والحالة المحفوظة. نفس الشيء لـ`www.lcgpa.gov.sa/robots.txt` و`index-rtl.html`.
- **`_data/feeds.json`:** لا يحتوي أي مدخل أو خلاصة لـ`lcgpa`؛ لا يوجد RSS/Atom.
- **الشروط/السياسات:** مسارات `Terms_of_Use` و`Usage_Policy` و`Privacy_Policy` و`Open_Data` بالعربية والإنجليزية مدرجة في `sitemap.xml` وتعود 301 → `/p/...` ثم 301 → `/#/<lang>/...`، ثم 200 `text/html` 19,610 bytes هيكل SPA/TSPD بلا نص. المسار القديم `/en/DataCenter/OpenData/Pages/Usage-Policy.aspx` يعيد 302 إلى `/#/error-page/404.html`.
- **السكربتات المشتركة:** `inspect_websites.py` يقرأ البروفايل ويجلب `sitemap.xml` وحده (طلبات GET بـ`common.fetch_page`، UA Chrome/122، `BROWSER_HEADERS`، كاش 900s، `retries=1`، `timeout=20`، `insecure_fallback=True`) ولا يتتبع روابط sitemap لأن المستخرج لا يعالج `<ns1:url>/<ns1:loc>` (0 روابط/0 مرشحين). `verify_site_profile.py --live` يجلب نفس sitemap وينجح (`http=200 bytes=10899 candidates=0 kw=4`). `monitor.py` يشغّل `inspect_websites.py` دوريًا؛ `probe_authorities.py` يجلب الإدراج؛ `coverage_audit.py` يقرأ `sweep_log`/`inspection_state` ولا يجلب lcgpa.
- **المجمّعات:** لا وجود لـ`lcgpa` في `_data/bawadir_window.json` أو `_data/arbiter_items.json` أو `_data/watch_state.json` أو `_data/feeds.json`؛ لا مكوّنات مجمّعات.
- **الأرشيف:** السند `lcgpa-local-content-roads` مصدره `https://www.alwatan.com.sa/article/1189643` ويشير إلى لقطة `/assets/html/lcgpa-local-content-roads.html`؛ لا إعادة استضافة حالية لملف PDF/HTML رسمي من `lcgpa.gov.sa`، ولا ملفات `lcgpa` في المستودع.

## Robots.txt

`https://lcgpa.gov.sa/robots.txt` → **HTTP 200** (215 bytes، بلا `Content-Type` معلن وبلا `Crawl-delay`):

```text
User-agent: * Allow /
User-agent: *
Allow: /
Disallow: /login
Disallow: /admin
Disallow: /private
Disallow: /api/
Disallow: /mxapi/
Disallow: /*?session=
Disallow: /*?token=
Sitemap: https://lcgpa.gov.sa/sitemap.xml
```

- **Crawl-delay:** لا يوجد (`null`).
- **RFC 9309 longest-match:** السطر الأول مشوّه (`User-agent: * Allow /`) لكن المجموعة التالية `User-agent: *` صحيحة وتنطبق على `common.UA` (Chrome/122) وعلى أي UA وصفي. المسارات المستخدمة فعليًا: `/sitemap.xml` و`/` و`/Link/*` و`/p/*` — **كلها مسموحة** (أطول مطابقة لا تطابق `/api/` أو `/mxapi/` أو `/*?session=` أو `/*?token=` أو `/login` أو `/admin` أو `/private`). **لا يوجد أي مسار Disallowed مستخدم.**
- **ملاحظة WAF/UA:** `curl/8.5.0` على `sitemap.xml` يعيد HTTP 200 بحجم 244 bytes «Request Rejected»، بينما `User-Agent: t3meem-archive/1.0 (+https://example.org/t3meem)` يعيد 200 `application/xml` 10,899 bytes؛ انتحال متصفح Chrome/122 غير ضروري.
- **TLS:** `ssl_verify_result=0`؛ لا حاجة إلى `-k`. `https://lcgpa.futurex.sa/robots.txt` يعيد Cloudflare HTTP 403 «Just a moment...» (2,894 bytes) لكن futurex غير مستخدم في أي بروفايل/سكربت.

## Terms of Service

- **النسخة الحالية محجوبة/غير قابلة للقراءة آليًا:** `/Link/ar_SA/Terms_of_Use` يعيد 301 → `/p/ar_SA/Terms_of_Use` → 301 → `/#/ar_SA/Terms_of_Use` ثم 200 `text/html` 19,610 bytes يحتوي فقط `TSPD` و`mxclientsystem/mxui/mxui.js`. تشغيل Chromium فعلي حمّل الصفحة ثم أعاد `POST https://lcgpa.gov.sa/xas/` «Request Rejected»، فلم يظهر نص الشروط. لم نعثر على صفحة شروط حالية منشورة كـHTML ثابت أو API عام.
- **نسخة Wayback الرسمية لصفحة Usage-Policy القديمة** (`https://web.archive.org/web/20241105012145id_/https://lcgpa.gov.sa/en/DataCenter/OpenData/Pages/Usage-Policy.aspx`، HTTP 200، 19,013 bytes) تنص حرفيًا:
  > «This website ... is available for your browsing and personal use in communicating with the Local Content and Government Procurement Authority.»
  > «The Website contains materials owned by the Authority, either under a license or a permission to use such materials. These materials include, but are not limited to, design, planning, general appearance and graphics. Reproduction of this material is prohibited. Violation of the website's terms and regulations shall result in accountability before the relevant judicial authorities»
  > «The user may not place a direct link to transfer the Browser from any website to this Website or from a document to this Website without a prior written approval of the Authority.»
- **سياسة الخصوصية المؤرشفة** (`https://web.archive.org/web/20250421151310id_/https://lcgpa.gov.sa/EN/GeneralServices/Pages/PrivacyPolicy.aspx`، HTTP 200، آخر تحديث 2025-02-11) تخص حماية البيانات الشخصية والكوكيز ولا تمنع الزحف/الحصد/البوتات.
- **الخلاصة:** لا يوجد منع صريح للزحف الآلي في الأدلة المتاحة، لكن نصوص الشروط الحالية غير قابلة للجلب (SPA/TSPD ورفض `/xas/`)، والنسخة القديمة تحظر «Reproduction of this material» وتشترط موافقة كتابية للربط المباشر؛ صفحة `Open_Data` مدرجة في sitemap لكن محتواها/رخصتها غير قابلة للقراءة الحي.

## Findings

1. **جرد كامل:** البروفايل يستخدم `sitemap.xml` فقط؛ لا RSS/Atom ولا JSON/API ولا SharePoint `_api` ولا `_next/data` ولا Strapi ولا search proxy ولا PDF في sitemap ولا مدخل في `feeds.json`. المسارات الداخلية `/xas/` و`/filetransfer/` و`/mxclientsystem/` وTSPD وfuturex مذكورة في الملاحظات فقط وغير مستخدمة.
2. **robots.txt متسامح:** HTTP 200، 215 bytes، `User-agent: *` / `Allow: /` مع منع `/login` و`/admin` و`/private` و`/api/` و`/mxapi/` و`/*?session=` و`/*?token=`؛ لا Crawl-delay. جميع المسارات المستخدمة مسموحة وفق RFC 9309 longest-match.
3. **الشروط غامضة/محجوبة:** المسارات الحالية مدرجة في sitemap لكن نصوصها خلف TSPD و`/xas/` مرفوض من WAF؛ النسخة القديمة المؤرشفة تمنع نسخ مواد الموقع وتشترط موافقة للربط المباشر؛ سياسة الخصوصية للبيانات الشخصية فقط.
4. **سلوك السكربتات:** `common.UA` Chrome/122 مزيف و`BROWSER_HEADERS` تحاكي متصفحًا؛ اختبار UA الوصفي نجح على sitemap.xml. `common.fetch_page` لا يفحص robots/Crawl-delay برمجيًا، ويحتفظ بـ`insecure_fallback=True` إلى `curl -k` (لم يُستخدم لأن TLS سليم). لا CAPTCHA/login/paywall bypass ولا استخدام حالي لـ`/xas/` الداخلي.
5. **الوتيرة مهذوبة:** طلب GET واحد لـ`sitemap.xml` (~10.9KB) لكل دورة مع كاش 900s و`retries=1` و`timeout=20`؛ لا تنزيل PDF ولا تتبع 114 مسارًا. `monitor.py` يشغّل inspect دوريًا و`coverage_audit.py` لا يجلب الموقع.
6. **حقوق النشر/إعادة النشر:** لا توجد إعادة استضافة حالية لمحتوى lcgpa.gov.sa؛ السند الحالي مصدره صحيفة الوطن. أي إعادة نشر مستقبلية لملفات PDF أو لقطات HTML أو المحتوى الرسمي قد تتعارض مع «Reproduction of this material is prohibited» وقيود الربط المباشر؛ يلزم الاكتفاء بالبيانات الوصفية والروابط الرسمية مع الإسناد.
7. **المجمّعات:** لا ظهور لـlcgpa في snapshots المجمّعات ولا مكوّنات مجمّعة؛ لا مخالفة GLOBAL/SHARED.
8. **قصور استخراج:** مستخرج sitemap في `inspect_websites.py` يعيد 0 روابط من `<ns1:url>/<ns1:loc>` (نقطة جودة لا امتثال).

## Verdict

**conditional** (لـ lcgpa) — لا يوجد تعارض مع robots.txt ولا أي مسار Disallowed مستخدم، ولا منع صريح مثبت للحصد الآلي في النصوص المتاحة، والأرشيف الحالي لا يعيد استضافة أي ملف من lcgpa.gov.sa، والوتيرة منخفضة جدًا. لكن المخاطر قابلة للإدارة وليست معدومة: (أ) صفحات الشروط الحالية محجوبة بـTSPD ورفض `/xas/` والنسخة القديمة تمنع نسخ مواد الموقع وتشترط موافقة كتابية للربط المباشر؛ (ب) `common.UA` متصفح مزيف بلا داعٍ وترويسات محاكاة متصفح؛ (ج) لا فحص robots/Crawl-delay برمجيًا ووجود `insecure_fallback` عام إلى `-k`؛ (د) ملاحظات البروفايل تطرح `/xas/` الداخلي ومتصفحًا فعليًا مستقبلًا دون شروط منشورة؛ (هـ) الحذر من حقوق النشر. لذلك لا يصح `compliant`، ولا يوجد فعل مخالف صريح قائم يستوجب `noncompliant`.

## Required changes / Mitigations

**تغييرات مطلوبة:**

- استبدال `common.UA` (Chrome/122 المزيف) وترويسات محاكاة المتصفح بوكيل وصفي مثل `t3meem-archive/1.0 (+contact/URL)`؛ UA الوصفي أثبت حيًا أنه يعيد 200 لـ`sitemap.xml`.
- إضافة فحص `robots.txt` وفق RFC 9309 (مطابقة UA + longest-match) واحترام `Crawl-delay` برمجيًا في `common.fetch_page` و`inspect_websites.py` و`verify_site_profile.py` و`probe_authorities.py`.
- تقييد/تعطيل `insecure_fallback` (`curl -k`) لمضيف `lcgpa.gov.sa` لأن TLS سليم (`ssl_verify_result=0`) ومنع السقوط الصامت.
- متابعة يدوية لصفحات `Terms_of_Use`/`Usage_Policy`/`Privacy_Policy`/`Open_Data` الحالية المحجوبة للحصول على نسخة شروط حالية موثقة، وعدم استخدام `/xas/` الداخلي أو جلسات/تحديات TSPD لحصد المحتوى قبل توضيح الشروط والسماح.
- عدم إعادة استضافة PDFs أو لقطات HTML كاملة من lcgpa.gov.sa دون إذن؛ الاكتفاء بالبيانات الوصفية والروابط الرسمية مع الإسناد وعدم تجاوز قيود الربط المباشر.
- إصلاح استخراج sitemap namespaced إن أريد حصد مسارات الأقسام فعليًا مع الحفاظ على الوتيرة المهذوبة.

**تخفيفات حالية:**

- الإبقاء على طلب `sitemap.xml` واحد فقط لكل دورة (~10.9KB) مع كاش 900s و`retries=1` و`timeout=20`، وعدم تحميل PDFs أو تتبع 114 مسارًا.
- الإسناد الواضح «هيئة المحتوى المحلي والمشتريات الحكومية — lcgpa.gov.sa» وحفظ رابط المصدر الرسمي لأي عنصر مستقبلي، وعدم الإيحاء برعاية أو استخدام تجاري.
- عدم استدعاء `/xas/` أو `/mxapi/` أو `/api/` أو `/filetransfer/` أو أي مسار داخلي محجوب، والاكتفاء بـ`GET` عام وTLS متحقق دون `-k`.
- مراجعة دورية لـrobots.txt والشروط الحالية وتحديث البروفايل عند توفر نصها أو صدور سياسة وصول آلي/API.

## Evidence quotes

```text
# https://lcgpa.gov.sa/robots.txt
# HTTP 200, 215 bytes, no Crawl-delay
User-agent: * Allow /
User-agent: *
Allow: /
Disallow: /login
Disallow: /admin
Disallow: /private
Disallow: /api/
Disallow: /mxapi/
Disallow: /*?session=
Disallow: /*?token=
Sitemap: https://lcgpa.gov.sa/sitemap.xml
```

```text
# https://lcgpa.gov.sa/sitemap.xml
HTTP 200 application/xml 10,899 bytes, 114 <ns1:loc> (57 ar_SA + 57 en_US)
<ns1:urlset xmlns:ns1="http://www.sitemaps.org/schemas/sitemap/0.9">
<ns1:url><ns1:loc>https://lcgpa.gov.sa/Link/ar_SA/Home</ns1:loc></ns1:url>
...
<ns1:loc>https://lcgpa.gov.sa/Link/ar_SA/Terms_of_Use</ns1:loc>
<ns1:loc>https://lcgpa.gov.sa/Link/ar_SA/Usage_Policy</ns1:loc>
<ns1:loc>https://lcgpa.gov.sa/Link/ar_SA/Privacy_Policy</ns1:loc>
<ns1:loc>https://lcgpa.gov.sa/Link/ar_SA/Open_Data</ns1:loc>
# UA curl/8.5.0 -> HTTP 200 244 bytes <title>Request Rejected</title>
# UA t3meem-archive/1.0 (+https://example.org/t3meem) -> HTTP 200 application/xml 10,899 bytes
```

```text
# https://lcgpa.gov.sa/Link/ar_SA/Terms_of_Use
301 -> /p/ar_SA/Terms_of_Use
301 -> /#/ar_SA/Terms_of_Use
200 text/html 19,610 bytes (Mendix SPA + F5 TSPD only)
<script>window["loaderConfig"] = "/TSPD/?type=20";</script>
...
# Chromium load: POST https://lcgpa.gov.sa/xas/ -> "Request Rejected" (no terms text rendered)
# legacy https://lcgpa.gov.sa/en/DataCenter/OpenData/Pages/Usage-Policy.aspx
302 -> /#/error-page/404.html
```

```text
# Archived official Usage Policy (Wayback 2024-11-05 of lcgpa.gov.sa/en/DataCenter/OpenData/Pages/Usage-Policy.aspx)
This website ... is available for your browsing and personal use in communicating with the Local Content and Government Procurement Authority.
The Website contains materials owned by the Authority, either under a license or a permission to use such materials. These materials include, but are not limited to, design, planning, general appearance and graphics. Reproduction of this material is prohibited.
The user may not place a direct link to transfer the Browser from any website to this Website or from a document to this Website without a prior written approval of the Authority.

# Archived official Privacy Policy (Wayback 2025-04-21, last update 2025-02-11)
This Policy aims to outline how collected personal data is handled, the purpose of collecting it, methods of sharing, exchanging, storing, and disposing of it, as well as the rights of its owners.
```

```text
# common.py (shared HTTP layer)
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36'
BROWSER_HEADERS = ['Accept-Language: ar,en;q=0.9', 'Upgrade-Insecure-Requests: 1']
fetch_page(... insecure_fallback=True, retries=1)  # no robots/Crawl-delay enforcement
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id lcgpa
# (optional live fetch profile proof) python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id lcgpa --live
```
