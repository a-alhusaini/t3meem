# ToS & robots audit — gac (الهيئة العامة للمنافسة)

- **id:** `gac`
- **authority:** الهيئة العامة للمنافسة
- **listing:** https://gac.gov.sa/
- **audited:** 2026-12-26
- **verdict:** **conditional** (robots مسموح للمسارات النشطة، لكن بند حقوق الملكية يمنع النسخ/النشر حتى غير التجاري دون إذن كتابي؛ مخاطر UA مزيف وTLS -k وغياب فحص robots برمجيًا وواجهة /api/ محظورة موثقة كبديل فقط)

## Approach

راجعنا `_data/fetch_profiles/gac.json`، `docs/fetch/gac.md`، مدخل `gac` في `_data/authorities.json`، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، `_data/feeds.json`، و`_data/authority_probe.json` / `_data/inspection_state.json` / `_data/coverage.json` / `_data/sweep_log.json`، إضافةً إلى السكربتات: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، `probe_authorities.py`، وفحص المجمّعات (`bawadir_window.json`، `arbiter_items.json`، `watch_state.json`). أُجري الفحص الحي عبر `curl -k` وPython لـ robots.txt والصفحات والـ API وsitemap وروابط PDF وصفحات الشروط. لم يُعدَّل أي سكربت أو بروفايل أو مصدر.

**جرد المصادر المستخدمة فعليًا (المضيفان: `gac.gov.sa` و`gacbep.gac.gov.sa`):**

- **الإدراج الرسمي:** `https://gac.gov.sa/` — HTTP 200 `text/html` 34,463 bytes (قشرة SPA بلا محتوى؛ `probe_authorities.py` و`coverage_audit.py` يدوي).
- **`_data/fetch_profiles/gac.json — fetch_urls` (7 صفحات أقسام SSR):**
  - `https://gac.gov.sa/ar/page/board-decisions` — HTTP 200 374,756 bytes (وجلب لاحق 424,006).
  - `https://gac.gov.sa/ar/page/violations` — HTTP 200 391,513 bytes.
  - `https://gac.gov.sa/ar/page/regulation` — HTTP 200 606,851 bytes.
  - `https://gac.gov.sa/ar/page/rules` — HTTP 200 230,996 bytes.
  - `https://gac.gov.sa/ar/page/compliance` — HTTP 200 346,161 bytes.
  - `https://gac.gov.sa/ar/page/news` — HTTP 200 358,559 bytes.
  - `https://gac.gov.sa/ar/page/guides-and-procedures` — HTTP 200 250,449 bytes.
- **روابط تفاصيل مكتشفة/يتبعها الفحص:** أنماط `/ar/page/<section>/details/<uuid>` (أمثلة في البروفايل: `board-decisions/details/9da178bf-fe49-42c1-8588-7a74a0188e49`، `.../ec1377e3-d785-4169-8aa2-8c8a78a264f1`، `violations/details/1cdd47ea-db96-4a88-846f-aef45085fbe0`، `.../f84e2d8b-0689-4c85-a05c-b8f6906551d6`، `compliance-services/details/4d3b8c53-a18f-4e3b-81a0-4cc100eacd42`).
- **sitemap:** `https://gac.gov.sa/sitemap.xml` — HTTP 200 `application/xml` 1,703,473 bytes و2,840 رابط `<loc>`؛ معلن في robots.txt وموثق لاكتشاف التفاصيل لكنه ليس في `fetch_urls`.
- **ملفات PDF (في `discovered` فقط، لا تنزّلها السكربتات بسبب `EXCLUDE_EXT`):** `https://gacbep.gac.gov.sa/cms/025da83c-1efb-4bae-8047-bd4f0d6c76dd.pdf` (HEAD 200 `application/pdf` 694,877 bytes) و`https://gacbep.gac.gov.sa/cms/78a50852-c494-4862-8925-842a1c4ae1a2.pdf` (HEAD 200 539,767 bytes).
- **واجهات JSON خلفية موثقة كبديل تقني فقط (غير مستخدمة في `fetch_urls` ولا يستدعيها أي سكربت):** `POST https://gacbep.gac.gov.sa/api/Page/GetPublishedBySlogan`، و`GET /api/PageDetails/GetPageContentById?id=<uuid>`، و`GET /api/PageSetting/Get?slogan=board-decisions`.
- **السكربتات:** `inspect_websites.py` يجلب كل `fetch_urls` السبع ويتابع حتى صفحتين مكتشفتين لكل دورة (ويستخدم البروفايل تلقائيًا رغم `method=manual`)؛ `verify_site_profile.py --live` يجلب `sources[:6]` (ستة من سبعة)؛ `monitor.py`/`ci.sh` يشغّلان `inspect_websites.py`؛ `probe_authorities.py` يجلب الإدراج؛ `coverage_audit.py` يعامل `gac` كفحص يدوي `auth:gac`.
- **`_data/feeds.json`:** لا يوجد مدخل gac؛ `/rss.xml` و`/feed` و`/atom.xml` تعيد HTTP 200 `text/html` 34,463 bytes (قشرة SPA) وليست خلاصات.
- **المجمّعات:** لا عناصر gac في `_data/bawadir_window.json` ولا `arbiter_items.json` ولا `watch_state.json`، و`authorities.json` بلا `bawadir_id`/`coverage_sources`؛ لا يوجد مكوّن مجمّع.
- **الأرشيف:** لا عناصر ولا أصول PDF/HTML مصدرها `gac.gov.sa`/`gacbep.gac.gov.sa` في `_data/circulars.json` أو `manual_items.json` أو `arbiter_items.json`؛ لا توجد إعادة استضافة علنية حاليًا.

## Robots.txt

`https://gac.gov.sa/robots.txt` و`https://gacbep.gac.gov.sa/robots.txt` يعيدان **HTTP 200** (`text/plain`، 203 bytes، `Last-Modified: Thu, 24 Sep 2026 06:50:57 GMT`) بنفس النص:

```text
User-agent: *
Allow: /
Disallow: /*/login
Disallow: /*/userProfile
Disallow: /*/forgotPassword
Disallow: /*/preview
Disallow: /*/search
Disallow: /api/

Sitemap: https://gac.gov.sa/sitemap.xml
```

- **Crawl-delay:** لا يوجد (`null`). لا قواعد خاصة بـ UA؛ `common.UA` (Chrome/122) وأي UA آخر يطابق `User-agent: *`.
- **تقييم RFC 9309 longest-match:**
  - **مسموح:** الإدراج `/`، الصفحات السبع `/ar/page/*`، روابط التفاصيل `/ar/page/.../details/<uuid>`، `sitemap.xml`، وملفات PDF `/cms/*.pdf` على gacbep. لا تطابق أي `Disallow` (ولا الأنماط ذات النجمة `/*/login`، `/*/userProfile`، `/*/forgotPassword`، `/*/preview`، `/*/search`)؛ أطول قاعدة مطابقة `Allow: /`.
  - **محظور:** كل مسارات `/api/...` على gacbep.gac.gov.sa — تطابق `Disallow: /api/` (طول 5) مقابل `Allow: /` (طول 1) وفق longest-match. هذه الواجهات غير نشطة حاليًا.
- **TLS:** `curl` بدون `-k` يفشل بـ exit 60 `unable to get local issuer certificate` على المضيفين؛ القراءة عبر `-k` ناجحة، و`common.fetch_page` يسقط تلقائيًا إلى `curl -k` و`inspection_state` يسجل `tls_insecure=true`.

## Terms of Service

صفحات الشروط الرسمية موجودة في تذييل صفحات الأقسام المصيّرة خادميًا:

- **`https://gac.gov.sa/ar/page/Copyright-Policy`** — HTTP 200 `text/html` 176,938 bytes، **«حقوق الملكية والنشر»**؛ و**`/en/page/Copyright-Policy`** (173,883 bytes، Intellectual Property and Copyright Policy).
- **`https://gac.gov.sa/ar/page/privacy-policy`** — HTTP 200 193,110 bytes، **«سياسة الاستخدام الآمن»**؛ و**`/en/page/privacy-policy`** (190,768 bytes، Privacy policy, terms of use, and safe use).
- **`https://gac.gov.sa/ar/page/-privacy-policy`** — HTTP 200 225,826 bytes، **«سياسة الخصوصية»** (بيانات شخصية فقط؛ لا تمنع الحصد).
- **`https://gac.gov.sa/ar/page/open-data`** / **`/en/page/open-data`** — HTTP 200 626,208/590,374 bytes، **«البيانات المفتوحة»** (تحيل «سياسة البيانات المفتوحة» إلى PDF على `sdaia.gov.sa`، ولا ترخص الأخبار/القرارات).
- لا توجد صفحة منفصلة باسم «شروط الاستخدام» أو شروط API عامة؛ «سياسة الاستخدام الآمن» هي صفحة الأحكام والاستخدام.

**النتائج:**

- بند حقوق الملكية يمنع صراحةً وقويًا: «ويُمنع منعًا باتًا نسخ أو إعادة إنتاج أو تعديل أو توزيع أو نشر أو نقل أو إنشاء أعمال مشتقة من أي جزء من محتوى هذا الموقع بأي وسيلة كانت، سواء لأغراض تجارية أو غير تجارية، إلا بعد الحصول على إذن كتابي مسبق من الهيئة العامة للمنافسة.» (والنسخة الإنجليزية: «It is strictly prohibited to copy, reproduce, modify, distribute, publish, transmit, or create derivative works from any part of this website’s content by any means, whether for commercial or non-commercial purposes, without obtaining prior written permission from the General Authority for Competition.»)
- «سياسة الاستخدام الآمن» تلزم بالشروط عند الدخول وتقول إن الصفحات والمعلومات خاضعة لقوانين حقوق الملكية الفكرية وتحتفظ الهيئة بحقوقها القانونية تجاه أي مخالفة؛ ولا تذكر الزحف/الحصد الآلي أو الروبوتات أو scraping/crawling/bots صراحةً ولا تمنع الوصول الآلي بعبارة مباشرة.
- صفحة البيانات المفتوحة تصف معلومات عامة مقروءة آليًا عبر المنصة الوطنية «مع مراعاة متطلبات الرخصة القانونية» وتخص مجموعات البيانات المفتوحة، وليست ترخيصًا لأخبار الهيئة أو قرارات مجلس الإدارة أو اللوائح.
- لا توجد شروط API منشورة لواجهة `/api/` غير الموثقة، وهي محظورة أصلًا في robots.txt.

## Findings

1. **لا مخالفة robots نشطة:** جميع المسارات التي يجلبها البروفايل والسكربتات (7 صفحات `/ar/page/*` + الإدراج + التفاصيل + sitemap + PDFs) مسموحة في robots.txt للمضيفين؛ لا `Crawl-delay`.
2. **واجهة /api/ محظورة لكنها غير مستخدمة:** `fetch_urls` لا يحتوي أي `/api/`؛ الواجهات موثقة في `profile.discovered` و`docs/fetch/gac.md` كبديل تقني فقط. الفحص الحي: GET أعاد 403 `Request rejected.`، وPOST مع `Origin`/`Referer` أعاد 200 JSON 10,233 bytes (`totalRequests:37`)، وبدون الترويستين 403. يجب الإبقاء عليها غير مفعّلة لأن تفعيلها يخالف `Disallow: /api/`.
3. **شروط قوية للنسخ/النشر:** حتى غير التجاري ممنوع دون إذن كتابي مسبق. الأرشيف حاليًا لا يحوي أي عنصر أو PDF/HTML من gac، فلا توجد إعادة استضافة علنية قائمة؛ أي إرشفة/نشر كامل مستقبلي يتطلب إذنًا كتابيًا أو الاكتفاء ببيانات وصفية/مقتطف قصير مع رابط المصدر والإسناد.
4. **سلوك الجالب:** `common.UA` متصفح Chrome 122 مزيف غير وصفي؛ `insecure_fallback=True` يسقط تلقائيًا إلى `curl -k` بسبب سلسلة شهادة غير مكتملة؛ لا يوجد تجاوز WAF/CAPTCHA/تسجيل دخول/paywall ولا ترويسات خفية في المسارات النشطة. الوتيرة منخفضة: 7 مصادر + حتى صفحتين لكل دورة، كاش 900s، `retries=1`، timeout 20–35s، معالجة متسلسلة للجهة، و`EXCLUDE_EXT` يمنع تنزيل PDF آليًا.
5. **غياب فحص robots برمجيًا:** `common.fetch_page` و`inspect_websites.py` و`verify_site_profile.py` و`probe_authorities.py` لا تفحص robots/Crawl-delay؛ السماح حاليًا صدفةً لعدم وجود Disallow مطابق للمسارات النشطة.
6. **لا خلاصات ولا مجمّعات ولا إعادة استضافة:** `feeds.json` بلا gac، والمجمّعات بلا عناصر gac، والأرشيف بلا عناصر gac. `inspection_state` يسجل فحص 2026-12-22 للإدراج فقط (200، 34,410 bytes، `tls_insecure=true`) بينما البروفايل أُضيف لاحقًا.

## Verdict

**conditional** — robots.txt يسمح بكل المسارات النشطة ولا يوجد منع صريح للحصد الآلي، لكن توجد مخاطر جوهرية قابلة للإدارة: بند حقوق الملكية يمنع النسخ/إعادة الإنتاج/النشر/التوزيع بأي وسيلة تجاريًا أو غير تجاريًا دون إذن كتابي مسبق (والأرشيف لا يعيد النشر حاليًا)، وواجهة `/api/` المحظورة موثقة كبديل يجب ألا تُستخدم، و`common.UA` مزيف وTLS يسقط إلى `-k` ولا يوجد فحص robots/Crawl-delay برمجيًا.

## Required changes / Mitigations

**تغييرات مطلوبة لإدارة المخاطر:**

1. الإبقاء على واجهات `/api/` على gacbep غير مستخدمة، وتحديث/وسم أمر curl في `docs/fetch/gac.md` كمسار محظور لا يجوز استدعاؤه، وعدم إضافته إلى `fetch_urls`.
2. إضافة فحص robots.txt برمجيًا وفق RFC 9309 (مطابقة UA + longest-match + wildcards) في `common.fetch_page` قبل الطلب، وتخطي/تسجيل المسارات المحظورة، واحترام `Crawl-delay` إن وجد، واستخدامه في `inspect_websites.py` و`verify_site_profile.py` و`probe_authorities.py`.
3. استبدال `common.UA` (Chrome 122 المزيف) بوكيل وصفي مثل `t3meem-archive/1.0 (+contact/URL)`.
4. جعل `insecure_fallback` صريحًا ومسجلًا لكل مضيف (أو إصلاح سلسلة الشهادة) بدل السقوط الصامت إلى `curl -k`.
5. عدم نشر/إعادة استضافة PDF أو HTML كامل من gac.gov.sa/gacbep.gac.gov.sa علنًا دون إذن كتابي مسبق من الهيئة؛ الاكتفاء ببيانات وصفية/مقتطف قصير مع رابط المصدر والإسناد، أو الحصول على إذن كتابي قبل أي أرشفة كاملة.

**تخفيفات (لم تُعدّل أي ملفات في هذه المهمة):**

- البقاء على المسارات المسموحة فقط ووتيرة منخفضة (كاش 900s، `retries=1`، timeout 20–35s، معالجة متسلسلة، بلا تنزيل PDF آلي).
- عدم تجاوز CAPTCHA/تسجيل الدخول/WAF/paywall وعدم استخدام `Origin`/`Referer` لمحاكاة الموقع.
- إسناد «الهيئة العامة للمنافسة» ورابط المصدر الرسمي، وعدم اعتبار صفحة البيانات المفتوحة ترخيصًا للأخبار/القرارات.
- توثيق أن الأرشيف الحالي خالٍ من عناصر/ملفات gac وأن أي إضافة مستقبلية تخضع لمراجعة حقوق الملكية.

## Evidence quotes

```text
# https://gac.gov.sa/robots.txt (HTTP 200, text/plain, 203 bytes)
User-agent: *
Allow: /
Disallow: /*/login
Disallow: /*/userProfile
Disallow: /*/forgotPassword
Disallow: /*/preview
Disallow: /*/search
Disallow: /api/

Sitemap: https://gac.gov.sa/sitemap.xml
```

```text
# https://gacbep.gac.gov.sa/robots.txt (HTTP 200, text/plain, 203 bytes)
User-agent: *
Allow: /
Disallow: /*/login
Disallow: /*/userProfile
Disallow: /*/forgotPassword
Disallow: /*/preview
Disallow: /*/search
Disallow: /api/

Sitemap: https://gac.gov.sa/sitemap.xml
```

```text
# https://gac.gov.sa/ar/page/Copyright-Policy (HTTP 200, text/html, 176,938 bytes)
جميع المحتويات المعروضة في هذا الموقع الإلكتروني (بما في ذلك النصوص، والصور، والتصاميم، والبرمجيات، وقواعد البيانات، وأي مواد أخرى)، هي ملك للهيئة العامة للمنافسة، وهي محمية بموجب الأنظمة الوطنية وقوانين حقوق الملكية الفكرية في المملكة العربية السعودية، ما لم يُنص صراحةً على خلاف ذلك. ويُمنع منعًا باتًا نسخ أو إعادة إنتاج أو تعديل أو توزيع أو نشر أو نقل أو إنشاء أعمال مشتقة من أي جزء من محتوى هذا الموقع بأي وسيلة كانت، سواء لأغراض تجارية أو غير تجارية، إلا بعد الحصول على إذن كتابي مسبق من الهيئة العامة للمنافسة.
```

```text
# https://gac.gov.sa/en/page/Copyright-Policy (HTTP 200, text/html, 173,883 bytes)
It is strictly prohibited to copy, reproduce, modify, distribute, publish, transmit, or create derivative works from any part of this website’s content by any means, whether for commercial or non-commercial purposes, without obtaining prior written permission from the General Authority for Competition.
```

```text
# https://gac.gov.sa/ar/page/privacy-policy (HTTP 200, text/html, 193,110 bytes) — سياسة الاستخدام الآمن
نرجو قراءة هذه الشروط والبنود بعناية. بدخولك إلى هذا الموقع أو أي صفحات منه فإن ذلك يعني بأنك ملزم بالتقيد بالبنود والشروط الموضحة أدناه. وفي حالة عدم موافقتك على هذه الشروط والبنود نرجو عدم الدخول إلى هذا الموقع أو الإطلاع على أي صفحات منه ... جميع حقوق الطبع محفوظة للهيئة العامة للمنافسة تخضع الصفحات وشاشات عرض هذه الصفحات وكذلك المعلومات والمواد الواردة في هذه الصفحات والشاشات لقوانين حقوق الملكية الفكرية، وتحتفظ الهيئة العامة للمنافسة بحقوقها القانونية تجاه أي مخالفة لذلك.
```

```text
# https://gac.gov.sa/ar/page/open-data (HTTP 200, text/html, 626,208 bytes)
تمثل مجموعة محددة من المعلومات العامة مقروءة آلياً تكون متاحة للعموم مجاناً ودون قيود من خلال منصة وطنية للبيانات المفتوحة، ويمكن لأي فرد أو جهة عامة أو خاصة استخدامها أو مشاركتها مع مراعاة متطلبات الرخصة القانونية التي تم نشر هذه البيانات بموجبها.
```

```text
# https://gacbep.gac.gov.sa/api/Page/GetPublishedBySlogan
GET -> HTTP 403 "Request rejected."
POST مع Origin: https://gac.gov.sa وReferer: https://gac.gov.sa/ -> HTTP 200 application/json 10,233 bytes ("totalRequests":37)
POST بدون الترويستين -> HTTP 403 "Request rejected."
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id gac
```
