# تدقيق الامتثال (ToS / robots.txt) — rcjy (الهيئة الملكية للجبيل وينبع)

## Approach

تم فحص جميع مصادر ومكوّنات الجهة `rcjy`:
`_data/fetch_profiles/rcjy.json` (استراتيجية `html-section`، `fetch_urls` = صفحتا
`https://www.rcjy.gov.sa/ar/rules-and-regulations` و`https://www.rcjy.gov.sa/ar/news`)،
والإدراج في `_data/authorities.json` (`listing=https://www.rcjy.gov.sa/ar/`،
`method=manual`، `bawadir_id=rcjy`)، و`_data/feeds.json` (لا يوجد أي feed لـ rcjy)،
والسكربتات `common.py` و`inspect_websites.py` و`verify_site_profile.py` و`monitor.py`
و`coverage_audit.py` و`probe_authorities.py` و`ci.sh`، إضافة إلى `docs/fetch/rcjy.md`
وملفات الحالة `_data/inspection_state.json` و`_data/authority_probe.json` و`_data/sweep_log.json`.

المضيف الرسمي الوحيد للجلب المباشر هو `www.rcjy.gov.sa`. `discovered.circular_urls`
يضم أيضًا رابط PDF واحدًا تحت `/documents/5272171/5276821/...pdf/<uuid>` وسبعة روابط
أخبار `/ar/w/news/<slug>`. لا تُستخدم RSS/Atom ولا `sitemap.xml` ولا SharePoint `_api`
ولا Next.js `_next/data` ولا Strapi ولا search proxy ولا أي تنزيل PDF آلي؛
`inspect_websites.py` يستبعد `.pdf` عبر `EXCLUDE_EXT`، وحالة 2026-12-22 سجلت ثلاث
صفحات ناجحة (`/ar/`، `/ar/rules-and-regulations`، `/ar/news`) بلا مرشحات دائرة.
لا توجد عناصر أو أصول لـ rcjy في `_data/circulars.json` أو `_data/manual_items.json`
أو `assets/`، أي لا توجد إعادة استضافة حالية.

**قيود الجلب الحي:** أثناء هذا التدقيق (2026-12-26) أعاد الموقع الرسمي
`HTTP/2 503 Service Unavailable` (صفحة خطأ Liferay 752 بايت، TLS verify=0) لكل
الطلبات بما فيها `robots.txt` والشروط والصفحة الرئيسية. لذلك وُثّقت حالة 503 الحي،
واستُند إلى آخر لقطة أرشيفية رسمية عبر Wayback (2026-05-01 و2026-02-08) وإلى
فهرس البحث للصفحات الرسمية، مع التوصية بإعادة التحقق عند عودة الموقع.

## Robots.txt

- **الحي (2026-12-26):** `https://www.rcjy.gov.sa/robots.txt` → HTTP/2 503،
  `<title>503 Service Unavailable</title>`، «The service is temporarily unavailable»،
  752 بايت `text/html`، TLS verify=0.
- **آخر نسخة أرشيفية رسمية مؤكدة:** `https://web.archive.org/web/20260501104422id_/https://www.rcjy.gov.sa/robots.txt`
  (HTTP 200، 557 بايت، Digest `7DYAIFAVZK3ZSJDQWXBL2BGHEBKPOWYS` ثابت من 2026-02-01
  إلى 2026-05-01). النص:

```
User-Agent: *
Disallow: /c/portal/login
Disallow: /c/portal/logout
Disallow: /c/portal/protected
Disallow: /c/portal/render_portlet
Disallow: /c/portal/layout
Disallow: /c/portal/extend_session
Disallow: /c/portal/session_tree_js_click
Disallow: /c/portal/json_service
Disallow: /c/portal/license
Disallow: /c/portal/spring_security_check
Disallow: /o/*
Disallow: /delegate/*
Disallow: /group/control_panel
Disallow: /group/guest/control_panel
Disallow: /documents/*
Disallow: /w/*
Disallow: /web/rcjy-internet/*
Sitemap: https://www.rcjy.gov.sa/sitemap.xml
```

لا توجد قواعد `Allow` ولا `Crawl-delay` (القيمة `null`). وفق RFC 9309 longest-match،
`common.UA` (Chrome/122) يطابق `User-agent: *`:

- `/ar/` و`/ar/rules-and-regulations` و`/ar/news` و`/ar/w/news/<slug>`: لا يطابق
  أيًا منها أي بادئة `Disallow` ⇒ **Allowed** (لاحظ أن `/w/*` لا يطابق `/ar/w/news`).
- `/documents/5272171/...pdf/<uuid>` المدرج في `discovered.circular_urls`: يطابقه
  `Disallow: /documents/*` ⇒ **Disallowed**. لا يجلب أي سكربت هذا الرابط حاليًا.
- وصف البروفايل الحالي بأن robots يمنع فقط `/c/` و`/delegate/` و`/group/` ويعلن
  `Sitemap: http://...` وصف قديم/ناقص مقارنة بنسخة 2026 الحالية.

## Terms of Service

الصفحات الرسمية: `https://www.rcjy.gov.sa/terms-and-conditions` («الشروط والأحكام»،
آخر تحديث 20 Apr 2026)، `https://www.rcjy.gov.sa/en/terms-and-conditions`
(آخر تحديث 30 Dec 2025)، و`https://www.rcjy.gov.sa/privacy-policy`
(«سياسة الخصوصية»، آخر تحديث 30 Dec 2025). الجلب الحي لها أعاد 503، والمحتوى موثق
من اللقطات الأرشيفية الرسمية وفهرس البحث.

- لا يوجد نص صريح يذكر scraping/crawling/bots/data mining، ولا توجد شروط API أو
  ترخيص بيانات مفتوحة يغطي أخبار/تعليمات الموقع (رابط البيانات المفتوحة يشير إلى
  `eservices.rcjy.gov.sa`).
- بند الروابط يمنع النسخ/النقل والتأطير:

> «استخدام الروابط إلى بوابة الهيئة الملكية للجبيل وينبع باستثناء ما هو منصوص عليه
> أدناه يمنع أي عمليات نقل أو نسخ المحتويات بوابة الهيئة الملكية للجبيل وينبع، كما
> يحظر إنشاءروابط إلكترونية خاصة بها أو عرض محتوياتها في إطار.»
>
> EN: «Users shall not copy or transfer contents of RC Portal and shall not create
> links or frame its contents.»

ويسمح بتضمين الروابط فقط «بشرط أن تتوافق مع أهداف الهيئة وتوجهاتها العامة».
- الاستخدام الشخصي:

> «تُقدم بوابة الهيئة الملكية للجبيل وينبع خدماتها ومعلوماتها ومواردها المتاحة
> لالاستخدام الشخصي "كما هي" و"كما هي متاحة"، دون أي ضمانات أو تعهدات من أي نوع.»
>
> EN: «RC provides its services, information, and resources for personal use "as is"
> and "as available" ...»

- عقوبات إعادة النشر والدخول غير المشروع:

> «تطبق العقوبات المنصوص عليها في نظام مكافحة الجرائم المعلوماتية وسياسات الهيئة
> الملكية في حال الدخول غير المشروع لمنصات الهيئة الملكية أو إلغاء البيانات منها،
> أو حذفها أو تدميرها أو تسريبها أو إتلافها أو تغييرها أو إعادة نشرها.»
>
> وتذييل الصفحة: «جميع الحقوق محفوظة للهيئة الملكية للجبيل وينبع © 2025».

## Findings

1. **لا مخالفة robots نشطة:** جميع مسارات الجلب الفعلية (`/ar/`،
   `/ar/rules-and-regulations`، `/ar/news`) مسموحة وفق robots المؤرشف 2026-05-01.
2. **خطر robots عالٍ غير مفعّل:** رابط PDF في `discovered.circular_urls` و
   `docs/fetch/rcjy.md` تحت `/documents/` محظور بـ `Disallow: /documents/*`؛
   التوثيق يصف زرّي «تحميل/معاينة» دون تحذير. لا سكربت يجلبه الآن، لكن أي تنفيذ
   حرفي للتوثيق يدويًا أو مستقبلًا سيخالف robots.
3. **شروط مقيدة للنسخ/النشر:** لا منع صريح للحصد الآلي، لكن بند «نقل أو نسخ
   المحتويات» + الاستخدام الشخصي + عقوبات إعادة النشر تجعل أرشفة/إعادة استضافة
   PDF/HTML كاملة عالية المخاطر. يخفف ذلك أن الأرشيف لا يحوي حاليًا أي عنصر rcjy.
4. **سلوك الجالب:** وتيرة مهذبة (مصدران + حتى صفحتان، كاش 900s، retries=1،
   timeout 20-35s، بلا تنزيل PDF آلي، بلا تجاوز CAPTCHA/تسجيل دخول/WAF/paywall).
   لكن `common.UA` متصفح Chrome/122 مزيف، ولا يوجد فحص robots/Crawl-delay برمجيًا،
   و`insecure_fallback=True` يسقط إلى `curl -k` عند أخطاء TLS (غير مستخدم هنا لأن
   TLS verify=0). بند «عدم التلاعب بالمعرّفات بهدف إخفاء مصدر أي محتويات» يجعل
   UA المزيف خطرًا إضافيًا.
5. **المجمّعات:** rcjy غير موجود في `_data/bawadir_window.json` (0 عنصر) ولا في
   `arbiter_items.json`/`watch_state.json`، لكن `bawadir_probe.py` يجلب
   `/en/regulators/rcjy?...` (HTTP 200، 6,479 بايت) ضمن 78 جهة. شروط
   `https://bawadir.io/en/terms` البند 8(b) تحظر صراحة «scrape, crawl, or use any
   robot or automated means to access the Service» و8(a) تحظر النسخ/إعادة النشر.
   هذه مخالفة **GLOBAL/SHARED** مسجلة في تدقيق `bawadir` ولا تُستخدم وحدها لحكم rcjy.
6. **الحالة الحية:** الموقع أعاد HTTP 503 طوال فترة التدقيق؛ يلزم إعادة جلب
   robots.txt والشروط عند عودته.

## Verdict

**conditional** — المسارات النشطة مسموحة في robots.txt والشروط لا تحظر scraping
صراحةً، والأرشيف لا يعيد نشر أي محتوى من rcjy؛ لكن توجد مخاطر قابلة للإدارة:
رابط PDF محظور robots موجود في `discovered.circular_urls` والتوثيق، قيود واسعة على
النسخ/النقل/إعادة النشر، UA متصفح مزيف، غياب فحص robots/Crawl-delay برمجيًا،
وسقوط TLS غير متحقق محتمل. الحكم ليس compliant لأن المكوّن المحظور (discovered PDF)
موجود في البروفايل ويجب تصحيحه، وليس noncompliant لأن لا مسار نشط محظور ولا إعادة
نشر قائمة ولا بند صريح يمنع الزحف الآلي.

## Required changes / Mitigations

**Required changes:**
- عدم جلب/تنزيل `/documents/...` أو أي مسار يبدأ بـ `/w/` أو `/web/rcjy-internet/`؛
  إزالة رابط PDF من `discovered.circular_urls` أو وسمه `disallowed`، وتصحيح
  `docs/fetch/rcjy.md` للتحذير من زرّي «تحميل/معاينة» وعدم اتباع `/documents/`.
- تصحيح وصف robots في البروفايل/التوثيق (إضافة `/documents/*` و`/w/*`
  و`/web/rcjy-internet/*` وSitemap https) وإعادة جلب robots الحي بعد زوال 503.
- إضافة فحص robots وفق RFC 9309 (UA + longest-match + wildcards) وCrawl-delay
  برمجيًا في `common.fetch_page` واستخدامه في `inspect_websites.py` و
  `verify_site_profile.py` و`probe_authorities.py`.
- استبدال UA المزيف بوكيل وصفي `t3meem-archive/1.0 (+contact/URL)`.
- جعل `insecure_fallback` صريحًا/مسجلًا أو تعطيله لـ rcjy.
- عدم نشر أو إعادة استضافة PDF/HTML كاملة من rcjy علنًا دون إذن كتابي؛ الاكتفاء
  ببيانات وصفية/مقتطف قصير مع رابط رسمي وإسناد وعدم التأطير.
- GLOBAL/SHARED: إيقاف `bawadir_probe.py` أو الحصول على إذن كتابي من bawadir.io
  وعدم نسخ/إعادة توزيع محتواه خارج الاستخدام الداخلي.

**Mitigations:**
- إبقاء الحجم الحالي المنخفض (مصدران + حتى رابطين، كاش 900s، retries=1،
  timeout 20-35s) وعدم توسيع الزحف إلى sitemap/PDF/تفاصيل الأخبار.
- عدم تجاوز CAPTCHA/تسجيل الدخول/WAF/paywall أو استخدام ترويسات سرية.
- عدم إضافة أي عنصر/أصل من rcjy إلى الأرشيف قبل تصحيح مسار الـPDF ومراجعة الشروط،
  والاكتفاء بالرابط الرسمي والإسناد عند أي إضافة مستقبلية.
- إعادة التحقق اليدوي من robots.txt والشروط عند عودة الموقع من 503.

## Evidence quotes

- `https://www.rcjy.gov.sa/robots.txt` (حي 2026-12-26): «HTTP/2 503 Service
  Unavailable — `<title>503 Service Unavailable</title> ... The service is
  temporarily unavailable.`» (752 بايت، TLS verify=0).
- `https://web.archive.org/web/20260501104422id_/https://www.rcjy.gov.sa/robots.txt`
  (HTTP 200، 557 بايت): «`User-Agent: *` ... `Disallow: /documents/*` ...
  `Disallow: /w/*` ... `Disallow: /web/rcjy-internet/*` ...
  `Sitemap: https://www.rcjy.gov.sa/sitemap.xml`»؛ بلا Crawl-delay.
- `https://web.archive.org/web/20260501104617id_/https://www.rcjy.gov.sa/terms-and-conditions`:
  «استخدام الروابط إلى بوابة الهيئة الملكية للجبيل وينبع باستثناء ما هو منصوص عليه
  أدناه يمنع أي عمليات نقل أو نسخ المحتويات بوابة الهيئة الملكية للجبيل وينبع، كما
  يحظر إنشاءروابط إلكترونية خاصة بها أو عرض محتوياتها في إطار.»
- `https://web.archive.org/web/20260208223453id_/https://www.rcjy.gov.sa/en/terms-and-conditions`:
  «Users shall not copy or transfer contents of RC Portal and shall not create
  links or frame its contents.»
- `https://web.archive.org/web/20260501104617id_/https://www.rcjy.gov.sa/terms-and-conditions`:
  «تُقدم بوابة الهيئة الملكية للجبيل وينبع خدماتها ومعلوماتها ومواردها المتاحة
  لالاستخدام الشخصي "كما هي" و"كما هي متاحة"، دون أي ضمانات أو تعهدات من أي نوع.»
  و«تطبق العقوبات المنصوص عليها في نظام مكافحة الجرائم المعلوماتية وسياسات الهيئة
  الملكية في حال الدخول غير المشروع لمنصات الهيئة الملكية ... أو تغييرها أو إعادة
  نشرها.»
- `https://bawadir.io/en/terms` (HTTP 200، 7,741 بايت): «You agree not to: (a)
  copy, republish, redistribute, sell, or sub-license the content other than for
  your own internal use; (b) scrape, crawl, or use any robot or automated means to
  access the Service; ...» (GLOBAL/SHARED).
- `https://bawadir.io/en/regulators/rcjy?from=2026-09-21&to=2026-12-22&sort=newest`:
  «Royal Commission for Jubail and Yanbu (RCJY): latest circulars, regulations &
  decisions | Bawadir» (HTTP 200، 6,479 بايت، بلا عناصر في اللقطة).

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id rcjy
```
