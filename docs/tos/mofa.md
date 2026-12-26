# تدقيق شروط الاستخدام وrobots — وزارة الخارجية (`mofa`)

**الحكم: `conditional`** (مراجع بتاريخ 2026-12-26). يخص هذا التدقيق سكربتات الموقع الرسمي لـ **mofa** (`www.mofa.gov.sa` وأي مضيف فرعي يُتتبّع منه)، وليس تدقيق المجاميع المشتركة؛ أي ملاحظة على `bawadir.io` وُسِمت GLOBAL/SHARED ولا تُستخدم لتحديد حكم mofa لأن الجهة تُجلب مباشرة عبر موقعها الرسمي.

## Approach

فحصت حياً بـcurl/python (UA المتصفح المستخدم في `common.py` وUA البروفايل `User-Agent: Mozilla/5.0`) ما يلي:

- `_data/fetch_profiles/mofa.json` و`docs/fetch/mofa.md` ومدخل `mofa` في `_data/authorities.json` (`method: manual`, listing `https://www.mofa.gov.sa/`, «تعاميم البعثات والتأشيرات»)، و`_data/feeds.json` (لا يوجد مدخل لـmofa).
- السكربتات المشتركة: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، وكذلك `probe_authorities.py` و`bawadir_probe.py` للتحقق من الجرد وسلوك المجمّع.
- جميع نقاط النهاية المستخدمة فعليًا:
  - 3 واجهات SharePoint REST في `/ar/ministry/_api/...` (مجلد `Regulations`، قائمة أخبار GUID `a2f5fd56-...`، قائمة بيانات/تصريحات GUID `3c130fae-...`) بصيغة `$format=json` وترويسة `Accept: application/json;odata=verbose` (HTTP 200 `application/json;odata=verbose`؛ بدون الترويسة يعيد Atom XML).
  - صفحة HTML `https://www.mofa.gov.sa/ar/ministry/Pages/Regulations.aspx` (HTTP 200 HTML).
  - الصفحة الرئيسية/listing `https://www.mofa.gov.sa/` → redirect إلى `https://www.mofa.gov.sa/ar/Pages/default.aspx`.
  - مضيف فرعي ظهر في `_data/inspection_state.json` (فحص 2026-12-22) عبر تتبّع `inspect_websites.py` مع `follow=2`: `https://securitycouncil.mofa.gov.sa/` → `/ar/Pages/default.aspx` (HTTP 200 HTML).
  - روابط مكتشفة في البروفايل (مرجع يدوي/احتياطي، لا يجلبها السكربت آليًا): 5 ملفات PDF (`/ar/ministry/Regulations/P1.pdf`..`P5.pdf`؛ P1.pdf حي HTTP 200 `application/pdf` 937,007 bytes) وصفحتا أخبار/بيانات نموذجيتان مثل `/ar/ministry/statements/Pages/N5642.aspx`.
  - لا RSS/Atom ولا sitemap (`/sitemap.xml` يعيد صفحة soft-404 HTML بحجم 2,917 bytes).
  - مكوّن المجمّع `bawadir_probe.py` / `_data/bawadir_window.json`: `regulator=mofa` يظهر بـ200 عنصر في نافذة 2026-09-21..2026-12-22؛ لا وجود لـmofa في `_data/arbiter_items.json` أو `watch_state.json` (rufof) ولا `feeds.json`.

## Robots.txt

- `https://www.mofa.gov.sa/robots.txt`: HTTP 200 لكن `Content-Type: text/html` وحجم 2,917 bytes — صفحة 404 المخصصة `<meta name="description" content="الصفحة غير موجودة"/>` ونصها «عفواً الموقع المطلوب غير متاح / Sorry, this requested page is unavailble». **لا توجد أي أسطر** `User-agent` أو `Allow` أو `Disallow` أو `Crawl-delay`. المضيف `mofa.gov.sa/robots.txt` يحوّل 301 إلى نفس العنوان.
- `https://securitycouncil.mofa.gov.sa/robots.txt`: HTTP 200 `text/html` 77,033 bytes، `<title>Page not found</title>` و«The page you're looking for doesn't exist»؛ لا قواعد robots.
- وفق RFC 9309 (استجابة 2xx بمحتوى غير robots لا تحمل قواعد) تُعامل كعدم وجود قواعد؛ لذلك لا يوجد أي `Disallow` مطابق بأطول مطابقة (longest-match) لأي مسار مستخدم على الموقعين: `/ar/ministry/_api/...`، `/ar/ministry/Pages/Regulations.aspx`، `/ar/ministry/Regulations/P*.pdf`، صفحات الأخبار/البيانات، `/` و`/ar/Pages/default.aspx` و`/ar/Pages/default.aspx` على المضيف الفرعي. **لا يوجد `Crawl-delay`**.
- `https://bawadir.io/robots.txt` (للمكوّن GLOBAL/SHARED): HTTP 200 `text/plain` 4,099 bytes؛ `User-agent: *` مع `Allow: /` و`Disallow` لمسارات `/api/` و`/signin` و`/verify` و`/settings` و`/digest` و`/confirm` و`/unsubscribe` و`/en/browse?` و`/ar/browse?` و`/*?*partial=` و`/*?*count=`. مسارات `bawadir_probe.py` المستخدمة (`/en/regulators`, `/en/regulators/mofa?...`, `/en/instruments/...`) مسموحة وفق longest-match ولا Crawl-delay.

## Terms of Service

- لا توجد صفحة شروط استخدام/سياسة استخدام/سياسة خصوصية/إخلاء مسؤولية متاحة:
  - رابط التذييل «سياسة الإستخدام» `https://www.mofa.gov.sa/ar/digital-documents/policies/usage-policy` → HTTP 200 `text/html` 2,917 bytes، نصها «عفواً الموقع المطلوب غير متاح Sorry, this requested page is unavailble».
  - رابط «سياسة الخصوصية» `https://www.mofa.gov.sa/ar/digital-documents/policies/privacy` → نفس صفحة soft-404.
  - `https://www.mofa.gov.sa/ar/Pages/footer.usagePolicyUrl` → HTTP 200 بعنوان «Request Rejected» ونص «Sorry, The requested URL was rejected. Please consult with the administrator. Your support ID is: 11731091472623668913».
  - الصفحات المتاحة فعليًا:
    - «سياسة المشاركة الالكترونية» `.../e-participation/Pages/policy.aspx` (HTTP 200، آخر تعديل 14/06/2026): «يعتبر الدخول إلى منصات المشاركة الإلكترونية قبول ضمني بشروط وضوابط هذه السياسة.» و«الامتناع عن استخدام منصات الوزارة الإلكترونية لأغراض ترويجية تجارية أو إعلانية.» و«عدم محاولة اختراق أو تعطيل أنظمة الوزارة أو المساس بأمانها.» و«إخلاء المسؤولية : الوزارة غير مسؤولة قانوناً عن نشر أي تعليقات أو ملاحظات عبر وسائل المشاركة الإلكترونية» — لا تمنع الحصد الآلي ولا إعادة النشر.
    - «سياسة الوصول الى المعلومات والخدمات الرقمية» `.../e-participation/Pages/DigitalServicesPolicy.aspx` (HTTP 200، آخر تعديل 14/06/2026): «و. الملكية الفكرية والأبحاث : الأبحاث العلمية والتطويرية والمحمية بموجب أنظمة الملكية الفكرية.» — لا تتضمن شرطا للاستخدام الآلي أو الإسناد.
  - منصة البيانات المفتوحة `https://www.mofa.gov.sa/opendata/ar/Pages/default.aspx` (HTTP 200 HTML) تعرض مجموعة واحدة «قائمة بعثات المملكة في الخارج» بلا نص ترخيص أو شروط استخدام/API (لا ذكر لـ«ترخيص/شروط/إعادة/نسخ/نشر»).
- التذييل في الصفحات يحمل «جميع الحقوق محفوظة 2026 | وزارة خارجية المملكة العربية السعودية»؛ لا يوجد ترخيص إعادة نشر.
- `https://bawadir.io/en/terms` (GLOBAL/SHARED): Effective 29 August 2026، §8 Acceptable use تنص حرفيًا: «You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.» و`bawadir_probe.py` يخالف §8(b) صراحةً.

## Findings

1. كل المسارات المستخدمة لـmofa على `www.mofa.gov.sa` و`securitycouncil.mofa.gov.sa` مسموحة في robots (لا قواعد منشورة؛ صفحات soft-404)، ولا يوجد Crawl-delay. لا يوجد تعارض robots نشط.
2. لا يوجد منع صريح للحصد الآلي في الصفحات السياساتية المتاحة؛ لكن شروط الموقع/الاستخدام/الخصوصية غير منشورة فعليًا (soft-404 لروابط التذييل)، فهناك غموض شروط وغياب ترخيص.
3. المخاطر التشغيلية: UA منتحل لمتصفح (`common.UA` = Chrome 122 كاملًا، وبروفايل mofa يضيف `User-Agent: Mozilla/5.0`)؛ لا يقوم `common.py`/`inspect_websites.py`/`verify_site_profile.py`/`monitor.py`/`coverage_audit.py` بجلب robots.txt أو احترام Crawl-delay؛ `common.fetch_page` يفعّل fallback TLS بـ`-k` عند أخطاء SSL (لم يُحتج live لـmofa: `ssl_verify_result=0`)؛ الحجم منخفض (4 مصادر متسلسلة للبروفايل، cache TTL=900s، retry=1، threads=12).
4. واجهات `/ar/ministry/_api/...` هي SharePoint REST غير موثقة علنًا وتستخدم GUIDs ثابتة؛ تعمل بلا مصادقة وتعطي JSON لكنها ليست API عامًا موثقًا في شروط الموقع.
5. حقوق النشر: المحتوى موسوم «جميع الحقوق محفوظة». الأرشيف الحالي (`_data/circulars.json`, `_data/manual_items.json`) لا يحتوي أي عنصر mofa ولم يُعد استضافة أي PDF/HTML؛ mofa مُصنّف `manual` و`sweep_log.json` يقول «لا تعاميم داخل النافذة»، فلا يوجد إعادة نشر فعلية الآن. أي إدخال يدوي مستقبلي يحفظ PDF/HTML محليًا يتطلب إذنًا/حذرًا وإسنادًا.
6. GLOBAL/SHARED (لا يغيّر حكم mofa): `bawadir.io` يظهر فيه `regulator=mofa` بـ200 عنصر في `_data/bawadir_window.json`، و`bawadir_probe.py` يحصد bawadir.io آليًا بينما شروطها §8(b) تمنع scrape/crawl/robot و§8(a) تمنع copy/republish/redistribute. هذا خرق لمسار المجمّع (تدقيق `bawadir`) وليس لسكربت mofa الرسمي.

## Verdict

**`conditional`** — لا يوجد تعارض robots نشط ولا منع تعاقدي صريح للحصد أو إعادة النشر في الصفحات المتاحة لوزارة الخارجية (mofa)، لكن المخاطر قائمة وقابلة للإدارة: robots.txt غير صالح فعليًا (soft-404)، غياب شروط استخدام/خصوصية منشورة، UA منتحل، غياب فحص robots/Crawl-delay برمجيًا، fallback TLS `-k`، واجهات SharePoint `_api` غير موثقة، وحقوق محفوظة تستوجب عدم إعادة استضافة PDFs/HTML. المخالفة الصريحة الموجودة على `bawadir.io` مسجلة GLOBAL/SHARED ولا تُستخدم لتغيير حكم mofa.

## Required changes / Mitigations

**تغييرات مطلوبة:**
- استعمال User-Agent وصفي يحمل اسم t3meem ورابط/بريد تواصل بدل انتحال متصفح في `common.UA` وheaders البروفايل.
- إضافة جلب `robots.txt` واحترام RFC 9309 و`Crawl-delay` في طبقة الجلب المشتركة (حتى لو كان الحالي بلا قواعد).
- تعطيل fallback `-k` لنطاق mofa.gov.sa بعد نجاح التحقق TLS أو قصره على حالات موثقة.
- عدم إعادة استضافة PDFs/HTML الخاصة بـmofa محليًا والاكتفاء بالرابط الرسمي والإسناد، أو الحصول على إذن كتابي؛ وطلب توضيح رسمي بخصوص الاستخدام الآلي وواجهات `_api`.
- GLOBAL/SHARED (تدقيق `bawadir`): إيقاف `bawadir_probe.py` أو الحصول على إذن من bawadir.io قبل الحصد.

**تخفيفات:**
- الإبقاء على mofa كجهة `manual` وعدم أتمتة حصد الأخبار/التصريحات؛ استخدام اللوائح الخمس يدويًا مع source URL وإسناد الوزارة.
- الحفاظ على cache TTL=900s وretry=1 وتقليل الطلبات (4 مصادر بروفايل بلا pagination؛ عدم رفع `$top`).
- توثيق soft-404 لـrobots/سياسة الاستخدام وإعادة التدقيق فور نشر شروط أو تغيير robots، وإيقاف الجلب عند ظهور منع صريح.
- إزالة ترويسات المتصفح المزيفة غير الضرورية (Accept-Language/Upgrade-Insecure-Requests) قدر الإمكان.

## Evidence quotes

- `https://www.mofa.gov.sa/robots.txt` (HTTP 200 `text/html`, 2,917 bytes): `<meta name="description" content="الصفحة غير موجودة"/> ... عفواً الموقع المطلوب غير متاح Sorry, this requested page is unavailble` — لا directives ولا Crawl-delay.
- `https://mofa.gov.sa/robots.txt`: `HTTP/1.1 301 Moved Permanently … Location: https://www.mofa.gov.sa/robots.txt`.
- `https://securitycouncil.mofa.gov.sa/robots.txt` (HTTP 200 `text/html`, 77,033 bytes): `<title>Page not found</title> ... The page you're looking for doesn't exist`.
- `https://www.mofa.gov.sa/ar/ministry/_api/web/getfolderbyserverrelativeurl('/ar/ministry/Regulations')/files?$select=Name,ServerRelativeUrl,Title,TimeLastModified&$format=json` (HTTP 200 `application/json;odata=verbose`, 3,543 bytes): `{"d":{"results":[{"__metadata":{"id":"https://www.mofa.gov.sa/ar/ministry/_api/Web/GetFileByServerRelativePath(decodedurl='/ar/ministry/Regulations/P3.pdf')"` — 5 ملفات PDF.
- `https://www.mofa.gov.sa/ar/ministry/news/_api/web/lists(guid'a2f5fd56-e6c5-42c6-a256-ece069bc23b1')/items?...&$top=100&$format=json` (HTTP 200, 216,350 bytes): 100 عنصر؛ أول Title «معالي نائب وزير الخارجية يلتقي نائب وزير خارجية روسيا».
- `https://www.mofa.gov.sa/ar/ministry/statements/_api/web/lists(guid'3c130fae-3068-4b55-be5b-0af566381b7f')/items?...&$top=100&$format=json` (HTTP 200, 235,089 bytes): 100 عنصر؛ أول Title «نيابةً عن سمو وزير الخارجية.. معالي نائب وزير الخارجية يشارك في المنتدى العربي الروسي على المستوى الوزاري».
- `https://www.mofa.gov.sa/ar/ministry/Pages/Regulations.aspx`: `<title>الأنظمة و اللوائح</title>` (HTTP 200 HTML, 169,637 bytes).
- `https://www.mofa.gov.sa/ar/ministry/Regulations/P1.pdf`: `%PDF-1.3` (HTTP 200 `application/pdf`, 937,007 bytes).
- `https://www.mofa.gov.sa/ar/Pages/default.aspx`: `جميع الحقوق محفوظة 2026 | وزارة خارجية المملكة العربية السعودية`.
- `https://www.mofa.gov.sa/ar/digital-documents/policies/usage-policy`: `عفواً الموقع المطلوب غير متاح Sorry, this requested page is unavailble` (HTTP 200 soft-404)؛ ومثله `/ar/digital-documents/policies/privacy`؛ و`/ar/Pages/footer.usagePolicyUrl` يعيد `Request Rejected Sorry, The requested URL was rejected... Your support ID is: 11731091472623668913`.
- `https://www.mofa.gov.sa/ar/ministry/e-participation/Pages/policy.aspx`: `يعتبر الدخول إلى منصات المشاركة الإلكترونية قبول ضمني بشروط وضوابط هذه السياسة.` و`الامتناع عن استخدام منصات الوزارة الإلكترونية لأغراض ترويجية تجارية أو إعلانية.` و`عدم محاولة اختراق أو تعطيل أنظمة الوزارة أو المساس بأمانها.` (آخر تعديل 14/06/2026).
- `https://www.mofa.gov.sa/ar/ministry/e-participation/Pages/DigitalServicesPolicy.aspx`: `و. الملكية الفكرية والأبحاث : الأبحاث العلمية والتطويرية والمحمية بموجب أنظمة الملكية الفكرية.` (آخر تعديل 14/06/2026).
- `https://www.mofa.gov.sa/opendata/ar/Pages/default.aspx`: `قائمة بعثات المملكة في الخارج` — لا نص ترخيص/شروط (0 نتائج لبحث ترخيص/شروط/إعادة/نسخ/نشر).
- `https://bawadir.io/en/terms` (GLOBAL/SHARED): `You agree not to: ... (b) scrape, crawl, or use any robot or automated means to access the Service; ...` (Effective 29 August 2026).
- `https://bawadir.io/robots.txt`: `User-agent: *\nAllow: /\nDisallow: /api/\n...\nDisallow: /*?*count=` (HTTP 200 `text/plain`, 4,099 bytes؛ مسارات `bawadir_probe.py` مسموحة، بلا Crawl-delay).

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id mofa
```
