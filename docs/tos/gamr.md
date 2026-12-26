# gamr — الهيئة العامة لتنظيم الإعلام (gmedia.gov.sa)

- **id:** `gamr`
- **authority:** الهيئة العامة لتنظيم الإعلام
- **listing:** https://gmedia.gov.sa/ (النطاق القديم `gamr.gov.sa` لا يُحلّ في DNS)
- **audited:** 2026-12-26
- **verdict:** **conditional**

## Approach

راجعنا `_data/fetch_profiles/gamr.json` و`docs/fetch/gamr.md`، ومدخل `gamr` في `_data/authorities.json` (الطريقة `manual` و`bawadir_id: gmedia`)، و`_data/tos_profiles/_template.json`، و`docs/tos/README.md`. وفُحصت السكربتات المشتركة: `common.py` و`inspect_websites.py` و`verify_site_profile.py` و`monitor.py` و`coverage_audit.py`، إضافة إلى `probe_authorities.py` و`verify_tos_profile.py`. جرى كل التحقق الحي عبر `curl` وPython دون `-k` (TLS متحقق: `ssl_verify_result=0`). لم يُعدَّل أي سكربت أو بروفايل.

**جرد المصادر والـendpoints الحية (كلها على المضيف `gmedia.gov.sa` فقط):**

- **`_data/fetch_profiles/gamr.json` (استراتيجية `json-api`، ترويسات `[]`):**
  - `https://gmedia.gov.sa/api/public/pages/executive-regulations?lang=ar` — HTTP 200 `application/json; charset=utf-8` 3,617 bytes، صفحة «الأنظمة واللوائح» وتعرض 3 ملفات PDF عبر `fileUrl`.
  - `https://gmedia.gov.sa/api/public/news?lang=ar&pageSize=500` — HTTP 200 `application/json` 122,478 bytes، `totalCount=137`, `totalPages=1`، 137 خبراً/إعلاناً.
- **`discovered.circular_urls` (روابط PDF رسمية، لا يجلبها السكربت):**
  - `https://gmedia.gov.sa/media/gmedia-portal/Gamr_Assets/اللائحة.pdf` — HTTP 200 `application/pdf` 13,337,744 bytes.
  - `https://gmedia.gov.sa/media/gmedia-portal/Gamr_Assets/نظام-الإعلام-المرئي-والمسموع.pdf` — HTTP 200 `application/pdf` 4,319,134 bytes.
  - `https://gmedia.gov.sa/media/gmedia-portal/Gamr_Assets/تنظيم-الهيئة-العامة-لتنظيم-الإعلام.pdf` — HTTP 200 `application/pdf` 3,526,631 bytes.
- **الإدراج الرسمي:** `https://gmedia.gov.sa/` — HTTP 200 يحوّل إلى `https://gmedia.gov.sa/ar` (69,998 bytes). يستخدمه `probe_authorities.py` وملفات الحالة.
- **حزمة SPA الرسمية:** `/assets/index-BHsMhoxR.js` (HTTP 200 205,412 bytes) تعرّف `baseURL: "/api"` ونقاط `/public/layout` و`/home` و`/pages/{slug}` و`/news` و`/news/categories` و`/news/{slug}` و`/events` و`/services` و`/search` و`/redirects` و`/feedback` و`/contact`. البروفايل يستخدم نقطتين فقط (pages/executive-regulations وnews).
- **خريطة الموقع:** `https://gmedia.gov.sa/sitemap.xml` — HTTP 200 `application/xml` 250,637 bytes، 427 رابطاً (صفحات/أخبار/خدمات/فعاليات) ولا يسرد PDF ولا تعاميم.
- **`_data/feeds.json`:** لا يحتوي أي خلاصة أو مدخل لـ gamr/gmedia؛ لا توجد RSS/Atom.
- **السكربتات المشتركة:** `inspect_websites.py` يقرأ البروفايل ويجلب العنوانين بـGET عبر `common.fetch_page` (UA Chrome/122 مزيف، `BROWSER_HEADERS`، كاش 900s، `retries=1`، `timeout=20`، `insecure_fallback=True`)؛ `verify_site_profile.py --live` يجلب نفس العنوانين بكاش مؤقت وينجح (`http=200 bytes=3617`)؛ `monitor.py` يشغّل `inspect_websites.py` دورياً؛ `probe_authorities.py` يجلب الإدراج؛ `coverage_audit.py` يعتمد الحالة/الفحص اليدوي `auth:gamr` ولا يجلب gamr.
- **المجمّعات:** لا وجود لـ gamr/gmedia في `_data/bawadir_window.json` ولا `_data/arbiter_items.json` ولا `_data/watch_state.json` ولا `_data/feeds.json`؛ لا مكوّنات مجمّعات لهذه الجهة.
- **الأرشيف:** لا عناصر من gamr/gmedia في `_data/circulars.json` أو `_data/manual_items.json` ولا ملفات gamr/gmedia في المستودع؛ لا إعادة استضافة حالية.

## Robots.txt

`https://gmedia.gov.sa/robots.txt` → **HTTP 200** `text/plain`، 83 bytes، `Last-Modified: Tue, 20 Oct 2026 18:14:50 GMT`:

```text
User-agent: *
Allow: /
Disallow: /admin

Sitemap: https://gmedia.gov.sa/sitemap.xml
```

- **Crawl-delay:** لا يوجد (`null`).
- **تقييم RFC 9309 longest-match:** المجموعة الوحيدة `User-agent: *` تنطبق على `common.UA` (Chrome/122 المزيف) وعلى أي وكيل وصفي أو افتراضي. المسار المحظور الوحيد هو `/admin` ولا يستخدمه أي سكربت أو بروفايل. جميع المسارات المستخدمة فعلياً: `/` و`/ar` و`/api/public/pages/executive-regulations` و`/api/public/news` و`/media/gmedia-portal/Gamr_Assets/*.pdf` و`/sitemap.xml` — **كلها مسموحة** (أطول مطابقة لا تطابق `/admin`). **لا يوجد أي مسار Disallowed.**
- **TLS:** `https://gmedia.gov.sa/` يتحقق دون `-k` (`ssl_verify_result=0`)؛ لا حجب WAF ولا حاجة لـUA متصفح (curl بدون UA خاص يعيد 200).
- **النطاق القديم:** `https://gamr.gov.sa/` يفشل في DNS (`curl: (6) Could not resolve host: gamr.gov.sa` و`getent: no gamr.gov.sa`).

## Terms of Service

- **لا توجد صفحة شروط استخدام أو إخلاء مسؤولية منشورة.** الروابط العربية `/ar/terms-of-use` و`/ar/terms` و`/ar/conditions` و`/ar/disclaimer` تعيد HTTP 404، وواجهات المحتوى `/api/public/pages/{terms-of-use,terms,terms-and-conditions,conditions,disclaimer,usage-policy,acceptable-use,copyright,terms-of-service,policy,policies,legal,privacy-statement}` تعيد HTTP 404 `Page.NotFound`. تذييل الموقع لا يحتوي إلا روابط: خريطة الموقع، أدوات الإتاحة والوصول، وسياسة الخصوصية.
- **سياسة الخصوصية** (`/ar/privacy-policy` → API `/api/public/pages/privacy-policy?lang=ar`، HTTP 200، آخر تحديث 21 يناير 2025): تخص حماية البيانات الشخصية ولا تمنع الزحف/الحصد/البوتات أو الاستخراج الآلي. تذكر «شروط الاستخدام التابعة للهيئة» مرة واحدة فقط في البند التاسع دون رابط أو نص:
  > «إذا وجب على الهيئة الإفصاح عن معلوماتك وبياناتك الشخصية أو مشاركتها من أجل التقيد بأي التزام نظامي أو تنفيذًا لشروط الاستخدام التابعة للهيئة أو تطبيقها وغير ذلك من الاتفاقيات، أو من أجل حماية حقوق الهيئة وملكياتها وسلامتها وسلامة منسوبيها أو غيرهم.»
- **البيانات المفتوحة** (`/ar/open-data` → API، HTTP 200): تشجّع إعادة الاستخدام الحر وفق الرخصة:
  > «تُعنى بالبيانات التي يمكن لأي شخص استخدامها بحرية، دون وجود أي قيود تقنية أو مالية أو قانونية. يمكن إعادة استخدامها ونشرها بشكل حر، وذلك وفقاً لمتطلبات الرخصة القانونية التي تم نشر هذه البيانات بموجبها»
  وتحتوي بطاقة «طلب البيانات عبر الواجهات البرمجية (API)» برابط `/media/gmedia-portal/news_gamr/Gmedia-Mawthoq-api.docx` (دليل تكامل خدمة موثوق بمصادقة Bearer)، ونموذج طلب بيانات مفتوحة، وسياسة حرية المعلومات (PDF 544,100 bytes). هذه ليست شروطاً منشورة لواجهة `/api/public/*` المستخدمة في الجالب.
- **اتفاقية مستوى الخدمات** (`/ar/service-level-agreement`، HTTP 200) و**أدوات الإتاحة** (`/ar/accessibility`، HTTP 200) و**الضوابط والإجراءات الجمركية** (`/ar/customs-procedures`، HTTP 200) لا تتضمن منعاً للحصد الآلي ولا شروط استخدام. صفحة `استبيان لتطوير خدمة فسح وتصنيف محتوى سينمائي` (`/ar/cinema-survey`) تعيد 404.
- **إشعار الحقوق في التذييل** من `/api/public/layout?lang=ar` (HTTP 200):
  > `"copyright": "جميع الحقوق محفوظة للهيئة العامة لتنظيم الإعلام بالمملكة العربية السعودية"`
- **الخلاصة:** لا يوجد منع صريح للوصول الآلي/الحصد/الزحف في أي نص متاح، لكن الشروط غامضة/غير منشورة (صفحة ToS مفقودة، وسياسة الخصوصية تحيل إليها دون نص)، وإشعار الحقوق العام يستوجب الحذر في إعادة النشر.

## Findings

1. **جرد كامل:** كل الطلبات على `gmedia.gov.sa` فقط؛ عنوانا API هما `pages/executive-regulations` و`news`، مع 3 روابط PDF في `discovered.circular_urls` و`sitemap.xml` (427 رابطاً) والإدراج `/`. لا SharePoint `_api` ولا `_next/data` ولا Strapi ولا search proxy ولا RSS/Atom، ولا مدخل في `feeds.json`.
2. **robots.txt متسامح:** HTTP 200، `User-agent: *` / `Allow: /` / `Disallow: /admin` فقط، بلا Crawl-delay. جميع المسارات المستخدمة مسموحة وفق RFC 9309 longest-match؛ `/admin` غير مستخدم.
3. **غياب شروط الاستخدام:** صفحة ToS وإخلاء المسؤولية غير موجودة (404 على HTML وAPI). سياسة الخصوصية تنظم البيانات الشخصية فقط ولا تمنع الحصد، وتشير إلى «شروط الاستخدام» دون نشرها. صفحة البيانات المفتوحة تجيز إعادة الاستخدام الحر وفق الرخصة، بينما إشعار التذييل «جميع الحقوق محفوظة».
4. **واجهة API غير موثقة:** `/api/public/*` هي واجهة التطبيق الأمامي (Vue SPA) العامة بلا مصادقة، وليست API منشورة بشروط. صفحة البيانات المفتوحة تنشر دليل تكامل منفصل `Gmedia-Mawthoq-api.docx` (بمصادقة Bearer) ونموذج طلب بيانات مفتوحة، ما يشير إلى أن الوصول البرمجي المنظم قد يحتاج طلباً/توضيحاً من الهيئة.
5. **سلوك الجالب:** `common.UA` متصفح Chrome/122 مزيف مع `BROWSER_HEADERS`، ولا فحص برمجي لـrobots/Crawl-delay، و`insecure_fallback=True` يسقط صامتاً إلى `curl -k` عند أخطاء TLS. لكن TLS هنا سليم ولم يُستخدم `-k`، ولا توجد تجاوزات CAPTCHA/login/paywall أو ترويسات خفية.
6. **الوتيرة مهذوبة:** البروفايل يطلب عنوانين فقط (بدل 137 طلباً)، مع كاش 900s و`retries=1` و`timeout=20`؛ `verify_site_profile --live` يطلب العنوانين فقط. لا توجد طلبات متوازية ثقيلة خاصة بـgamr.
7. **حقوق النشر/إعادة النشر:** الأرشيف الحالي فارغ من gamr/gmedia فلا إعادة استضافة قائمة. لكن أي تنزيل/نشر كامل لملفات PDF (13.3MB و4.3MB و3.5MB) أو لقطات HTML أو محتوى مستخرج مستقبلاً قد يتعارض مع «جميع الحقوق محفوظة» ومع غياب ترخيص صريح للمحتوى غير المفتوح؛ يلزم الاكتفاء بالبيانات الوصفية والروابط الرسمية مع الإسناد.
8. **المجمّعات:** `authorities.json` يذكر `bawadir_id: gmedia`، لكن لا توجد عناصر gamr/gmedia في `bawadir_window.json` أو `arbiter_items.json` أو `watch_state.json`؛ لا مخالفة GLOBAL/SHARED ولا مكوّن مجمّع.
9. **بيانات محفوظة متسقة:** `_data/inspection_state.json` (gamr: status=ok، http_status=200، final_url=https://gmedia.gov.sa/ar، 69,998 bytes، 3 صفحات) و`_data/authority_probe.json` (http_status=200، size=69,998) و`_data/coverage.json` (`auth:gamr` فحص يدوي بلا تعاميم داخل النافذة).

## Verdict

**conditional** (لـ gamr) — لا يوجد تعارض مع robots.txt ولا مسار محظور مستخدم، ولا منع صريح للزحف/الحصد الآلي في النصوص المنشورة، والأرشيف الحالي لا يعيد استضافة أي ملف من gamr، والوتيرة منخفضة. لكن المخاطر قائمة وقابلة للإدارة: (أ) عدم وجود صفحة شروط استخدام/إخلاء مسؤولية منشورة وسياسة خصوصية تحيل إلى شروط غير متاحة؛ (ب) إشعار «جميع الحقوق محفوظة» يقيّد إعادة نشر PDF/HTML الكامل دون إذن؛ (ج) واجهة `/api/public/*` غير موثقة كـAPI عامة بشروط رغم أنها واجهة التطبيق الأمامي العامة؛ (د) `common.UA` مزيف وغياب فحص robots/Crawl-delay برمجياً ووجود `insecure_fallback` عام. لذلك لا يصح `compliant`، ولا يوجد فعل مخالف صريح قائم يستوجب `noncompliant`.

## Required changes / Mitigations

**تغييرات مطلوبة:**

- استبدال `common.UA` (Chrome/122 المزيف) بوكيل وصفي مثل `t3meem-archive/1.0 (+contact/URL)` وإزالة محاكاة المتصفح غير الضرورية (الموقع يستجيب 200 لـcurl/UA وصفي).
- إضافة فحص `robots.txt` وفق RFC 9309 (مطابقة UA + longest-match) واحترام `Crawl-delay` برمجياً في `common.fetch_page` و`inspect_websites.py` و`verify_site_profile.py` و`probe_authorities.py`.
- تعطيل/تقييد `insecure_fallback` (`curl -k`) لمضيف `gmedia.gov.sa` لأن TLS سليم، ومنع السقوط الصامت إلى `-k`.
- عدم إعادة نشر ملفات PDF الكاملة أو لقطات HTML أو محتوى مستخرج علناً من gmedia.gov.sa دون إذن/ترخيص مناسب؛ الاكتفاء بالبيانات الوصفية والروابط الرسمية مع الإسناد.
- توثيق أن `/api/public/*` واجهة أمامية غير منشورة بشروط، والاكتفاء بالعنوانين المستخدمين فعلياً، ومتابعة الهيئة لطلب توضيح شروط الاستخدام/الـAPI إن لزم.

**تخفيفات حالية:**

- الإبقاء على طلبين فقط لكل فحص لـ gamr (executive-regulations وnews) مع كاش 900s و`retries=1` و`timeout=20`، وعدم استخدام نقاط إضافية أو `search` أو صفحات PDF في الفحص الدوري.
- الإسناد الواضح «الهيئة العامة لتنظيم الإعلام — gmedia.gov.sa» وحفظ رابط المصدر لكل عنصر مستقبلي، وعدم الإيحاء برعاية أو استخدام تجاري.
- عدم نشر أي PDF/HTML كامل من gamr في المستودع العلني ما لم يوجد إذن/ترخيص؛ عند النشر اكتفِ بالوصف والرابط الرسمي.
- مراجعة دورية لـrobots.txt وصفحات الخصوصية/البيانات المفتوحة/أي شروط استخدام جديدة، والاكتفاء بـTLS متحقق وطلبات GET عامة دون ترويسات تجاوز.

## Evidence quotes

```text
# https://gmedia.gov.sa/robots.txt
# HTTP 200 text/plain 83 bytes, Last-Modified: Tue, 20 Oct 2026 18:14:50 GMT
User-agent: *
Allow: /
Disallow: /admin

Sitemap: https://gmedia.gov.sa/sitemap.xml
```

```text
# https://gmedia.gov.sa/api/public/pages/executive-regulations?lang=ar
HTTP 200 application/json; charset=utf-8 3,617 bytes
{"id":14,"slug":"executive-regulations","title":"الأنظمة واللوائح",...,"fileUrl":...}

# https://gmedia.gov.sa/api/public/news?lang=ar&pageSize=500
HTTP 200 application/json 122,478 bytes
{"page":1,"pageSize":500,"totalCount":137,"totalPages":1}
```

```text
# discovered.circular_urls — PDFs (HTTP 200 application/pdf)
13,337,744 bytes — .../%D8%A7%D9%84%D9%84%D8%A7%D9%8A%D9%94%D8%AD%D8%A9.pdf
 4,319,134 bytes — .../%D9%86%D8%B8%D8%A7%D9%85-...pdf
 3,526,631 bytes — .../%D8%AA%D9%86%D8%B8%D9%8A%D9%85-...pdf
# sitemap.xml: HTTP 200 application/xml 250,637 bytes, 427 <loc>
```

```text
# https://gmedia.gov.sa/ar/privacy-policy (سياسة الخصوصية)
«إذا وجب على الهيئة الإفصاح عن معلوماتك وبياناتك الشخصية أو مشاركتها من أجل التقيد بأي التزام نظامي
أو تنفيذًا لشروط الاستخدام التابعة للهيئة أو تطبيقها وغير ذلك من الاتفاقيات، أو من أجل حماية حقوق الهيئة
وملكياتها وسلامتها وسلامة منسوبيها أو غيرهم.»

# https://gmedia.gov.sa/ar/open-data (البيانات المفتوحة)
«تُعنى بالبيانات التي يمكن لأي شخص استخدامها بحرية، دون وجود أي قيود تقنية أو مالية أو قانونية.
يمكن إعادة استخدامها ونشرها بشكل حر، وذلك وفقاً لمتطلبات الرخصة القانونية التي تم نشر هذه البيانات بموجبها»

# https://gmedia.gov.sa/api/public/layout?lang=ar
"copyright": "جميع الحقوق محفوظة للهيئة العامة لتنظيم الإعلام بالمملكة العربية السعودية"

# https://gmedia.gov.sa/api/public/pages/terms-of-use?lang=ar
HTTP 404 {"title":"Page 'terms-of-use' was not found.","status":404,"code":"Page.NotFound"}
# وكذلك 404 لـ terms/conditions/disclaimer/usage-policy/acceptable-use/copyright/terms-of-service/policy/policies/legal/privacy-statement
```

```text
# النطاق القديم
$ curl -I https://gamr.gov.sa/
curl: (6) Could not resolve host: gamr.gov.sa
# TLS الحالي
https://gmedia.gov.sa/ -> HTTP 200, ssl_verify_result=0 (بدون -k)
# البروفايل الحي
python3 verify_site_profile.py --repo . --id gamr --live -> [OK ] gamr ... http=200 bytes=3617 candidates=0 kw=1
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id gamr
```
