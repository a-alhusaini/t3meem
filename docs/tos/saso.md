# ToS & robots audit — saso (الهيئة السعودية للمواصفات والمقاييس والجودة)

- **id:** `saso`
- **authority:** الهيئة السعودية للمواصفات والمقاييس والجودة
- **listing:** https://www.saso.gov.sa/
- **audited:** 2026-12-26
- **verdict:** **conditional** (robots.txt مفقود 404 فلا مسار Disallowed؛ الشروط وصفحات الخصوصية/المشاركة الإلكترونية/البيانات المفتوحة كلها صفحات صيانة بلا نص؛ الصفحات تحمل meta robots noindex,nofollow؛ المكشطة تجلب 4-5 مسارات HTML بوتيرة منخفضة بلا PDF/API أو إعادة استضافة، مع UA مزيف وغياب فحص robots/meta robots)

## Approach

راجعنا `_data/fetch_profiles/saso.json`، `docs/fetch/saso.md`، مدخل `saso` في `_data/authorities.json`، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، `_data/feeds.json` (لا مدخل لـ saso)، وجميع السكربتات ذات الصلة: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، `probe_authorities.py`، و`sources.py`/`harvest_feeds.py`/`watch_indexes.py`/`bawadir_probe.py` للتحقق من عدم وجود تغطية/جلب آخر لـ saso. أُجري الفحص الحي عبر `curl` وPython على robots.txt والصفحة الرئيسية وصفحات الصيانة، ومسار الشروط/الخصوصية/سياسة المشاركة الإلكترونية/البيانات المفتوحة، والمسارات البديلة، وe.saso.gov.sa، وopen.data.gov.sa، وشروطي المجمّعين bawadir/rufof. لم يُعدَّل أي سكربت أو بروفايل.

**جرد المصادر الحية المستخدمة (المضيف الوحيد للجلب هو `www.saso.gov.sa`):**
- `_data/fetch_profiles/saso.json` (استراتيجية `html-listing`): 4 مصادر HTML:
  - `https://www.saso.gov.sa/` (HTTP 200، `text/html`، 64,837 bytes، العنوان «الصفحة الرئيسية»، 84 رابطًا، 0 PDF)
  - `https://www.saso.gov.sa/maintenance.html?page=laws` (HTTP 200، 24,278 bytes، «الصفحة قيد التطوير والصيانة»)
  - `https://www.saso.gov.sa/maintenance.html?page=technical` (HTTP 200، 24,278 bytes، صفحة الصيانة)
  - `https://www.saso.gov.sa/maintenance.html?page=news` (HTTP 200، 24,278 bytes، صفحة الصيانة)
  - وفي `discovered.circular_urls`: `maintenance.html?page=news-1` .. `news-5` (كلها HTTP 200، 24,278 bytes، صفحة الصيانة).
- `inspect_websites.py` + `monitor.py`: يجلب المصادر الأربعة في البروفايل ثم حتى صفحتين داخليتين مكتشفتين؛ وفق المحاكاة الحية للصفحة الرئيسية يختار رابطًا واحدًا `https://www.saso.gov.sa/maintenance.html?page=news-1` (المصادر الأربعة مستبعدة من الاكتشاف لأنها مجلوبة أصلًا). `monitor.py` الخطوة 0 و`ci.sh` يشغّلانه دوريًا.
- `verify_site_profile.py --live`: يجلب أول 6 مصادر من البروفايل بـ `force=True` (4 لـ saso)؛ نُفِّذ حيًا ونجح `[OK] saso ... http=200 bytes=64837 candidates=1 kw=0` (exit 0).
- `probe_authorities.py` + `_data/authority_probe.json`: يجلب `https://www.saso.gov.sa/` ثم يكتشف الرابط `https://www.saso.gov.sa/maintenance.html?page=sitemap` (من regex لـ `sitemap` في href) ويعتبره مرشح خلاصة فيجلبه؛ النتيجة HTTP 200 HTML 24,278 bytes وليس RSS/Atom. لا يوجد مدخل saso في `_data/feeds.json`.
- `common.py`: طبقة `curl -sS -L --compressed` المشتركة مع `-A common.UA` (Chrome/122) وترويسات `Accept-Language: ar,en;q=0.9` و`Upgrade-Insecure-Requests: 1`، كاش 900s، `retries=1`، و`insecure_fallback=True` (لم يُستخدم مع saso؛ TLS سليم `ssl_verify_result=0` و`tls_insecure=false`).
- `coverage_audit.py` + `_data/authorities.json` + `_data/sweep_log.json` + `_data/inspection_state.json`: لا يجري `coverage_audit.py` أي طلب HTTP لـ saso؛ يقرأ الحالة المحلية. الإدراج `method: manual` مع `listing: https://www.saso.gov.sa/`؛ `sweep_log.authorities.saso` (2026-12-21) يقول «لا تعاميم داخل النافذة»، و`inspection_state.saso` (2026-12-22) status ok ويحتفظ بصفحتين فقط (الرئيسية وlaws).
- **غير مستخدم/غير مجلوب:** لا خلاصة RSS/Atom، لا `sitemap.xml` (404)، لا JSON API، لا SharePoint `_api`، لا Next.js `_next/data`، لا Strapi، لا search proxy، لا PDFs. `https://e.saso.gov.sa/` و`https://open.data.gov.sa` روابط تنقّل في الصفحة الرئيسية/التذييل فقط ولا يجلبها أي سكربت لـ saso؛ و`/sitemap.xml`, `/rss.xml`, `/feed`, `/atom.xml`, `/api` كلها 404.
- **المجمّعات:** لا وجود لـ saso في `_data/arbiter_items.json` ولا `_data/watch_state.json` (watch_indexes يغطي sama/ia/moj/momah/hrsd)؛ و`_data/bawadir_window.json` يضم عنصرًا واحدًا نصّه يذكر saso في رابط مصدر `mewa.gov.sa` لكن `regulator=mewa` (بيان صحفي لوزارة البيئة والمياه والزراعة عن مذكرة تفاهم مع SASO) وليس saso. لذلك لا تُضاف مكوّنات مجمّعات لـ saso.

## Robots.txt

- `https://www.saso.gov.sa/robots.txt` → **HTTP 404 Not Found**، `Content-Type: text/html`، 1,245 bytes:

```html
<title>404 - File or directory not found.</title>
<h2>404 - File or directory not found.</h2>
<h3>The resource you are looking for might have been removed, had its name changed, or is temporarily unavailable.</h3>
```

- `https://saso.gov.sa/robots.txt` → **HTTP 404 Not Found** كذلك (`text/html`، 1,245 bytes). `http://www.saso.gov.sa/` و`http://saso.gov.sa/` يعيدان 302 إلى HTTPS.
- **Crawl-delay:** لا يوجد (null) لعدم وجود ملف robots.txt.
- **تقييم RFC 9309:** استجابة 4xx تعني `unavailable`؛ لا توجد أي قاعدة `Disallow`/`Allow` ولا Crawl-delay، ويمكن للزاحف افتراض عدم وجود قيود. جميع المسارات المستخدمة على `www.saso.gov.sa` — `/` و`/maintenance.html?page=laws|technical|news|news-1..5|sitemap` — **مسموحة** لـ `common.UA` (Chrome/122) ولأي UA آخر. **لا يوجد أي مسار Disallowed في الاستخدام.**
- **meta robots:** الصفحات الحية نفسها تحمل `<meta name="robots" content="noindex,nofollow">` (الصفحة الرئيسية، `maintenance.html?page=terms|privacy|epolicy|opendata`، `contact-us.html`). هذه إشارة بعدم الفهرسة/عدم تتبّع الروابط وليست قاعدة robots.txt، لكن `inspect_websites.py` يتجاهلها ويستخرج الروابط ويتتبّع `maintenance.html?page=news-1`.
- **مضيفات أخرى:** `https://e.saso.gov.sa/robots.txt` يعيد HTTP 200 لكن `Content-Type: text/html` (18,065 bytes) بهيكل SPA `<title>Saso</title><base href="/content/">` وليس robots.txt صالحًا (ولا يستخدمه أي سكربت لـ saso). `https://open.data.gov.sa/robots.txt` يعيد WAF «Request Rejected» (HTTP 200، ~244 bytes) وهو أيضًا غير مستخدم.

## Terms of Service

**لا توجد صفحة شروط استخدام حية قابلة للتحقق.** روابط التذييل الرسمية في الصفحة الرئيسية:

- **«الشروط والأحكام»** → `https://www.saso.gov.sa/maintenance.html?page=terms` — HTTP 200، `text/html`، 24,278 bytes، العنوان **«الصفحة قيد التطوير والصيانة»**، والنص الفعلي:

> «هذه الصفحة قيد التطوير والصيانة — نعمل حاليًا على تجهيز هذه الصفحة ضمن النموذج الأولي. يمكنك العودة إلى الصفحة الرئيسية أو الانتقال إلى الخدمات الإلكترونية مباشرة.»

- **«سياسة الخصوصية»** → `https://www.saso.gov.sa/maintenance.html?page=privacy` — HTTP 200، 24,278 bytes، نفس صفحة الصيانة.
- **«سياسة المشاركة الإلكترونية»** → `https://www.saso.gov.sa/maintenance.html?page=epolicy` — HTTP 200، 24,278 bytes، نفس صفحة الصيانة.
- **«البيانات المفتوحة»** → `https://www.saso.gov.sa/maintenance.html?page=opendata` — HTTP 200، 24,278 bytes، نفس صفحة الصيانة.
- كل المسارات البديلة المفحوصة أعادت **HTTP 404** (1,245 bytes): `/terms`, `/terms.html`, `/privacy`, `/privacy.html`, `/epolicy.html`, `/opendata.html`, `/ar/terms`, `/en/terms`, `/ar/Pages/terms.aspx`, `/en/Pages/terms.aspx`, `/ar/Pages/TermsConditions.aspx` (وكذلك `/sitemap.xml`, `/sitemap_index.xml`, `/rss.xml`, `/feed`, `/atom.xml`, `/api`).
- تذييل الصفحة الرسمية ينص: **«جميع الحقوق محفوظة للهيئة السعودية للمواصفات والمقاييس والجودة © 2026»**.
- `https://www.saso.gov.sa/ar/Pages/Default.aspx` و`/en/Pages/default.aspx` يعيدان 200 بعد التوجيه إلى `index.html` (نسخة عربية واحدة)، و`/ar/Pages/laws.aspx` يعيد 404.

**الخلاصة:** ToS/الخصوصية/سياسة المشاركة الإلكترونية/البيانات المفتوحة كلها **غير متاحة (صفحات صيانة)**، لذا لا يوجد نص حي عن الحصد الآلي/crawling/bots/data mining أو النسخ/إعادة النشر/الاستخدام التجاري/التعديل/الإسناد/الترخيص/API يمكن اقتباسه. لا يمكن تأكيد السماح أو المنع؛ يجب إعادة التدقيق عند استعادة الموقع.

**مرشحات pre-scan الإضافية:** `https://e.saso.gov.sa/` SPA للخدمات (18,065 bytes، `<title>Saso</title>`، base `/content/`، حزمة JS تتضمن مسارات `/api/...` مثل `/api/Wasif/` و`/api/SLS/` و`/api/Appointment/`) وليس صفحة شروط ولا يستخدمه أي سكربت لـ saso. `https://open.data.gov.sa/` (و`/robots.txt` و`/terms` و`/en/terms`) يرد WAF «Request Rejected» (~244 bytes) ولا يستخدمه أي سكربت لـ saso.

**شروط المجمّعات (GLOBAL/SHARED فقط، لا تحدد حكم saso):**
- `https://bawadir.io/en/terms` (HTTP 200، 23,919 bytes، Effective 29 August 2026) البند 8 Acceptable use: «You agree not to: … (b) scrape, crawl, or use any robot or automated means to access the Service; …».
- `https://rufof.com/الشروط-والأحكام` (HTTP 200، 97,877 bytes) البند 6: «يلتزم المستخدم بعدم: سحب المحتوى آليًا (Scraping) أو نسخه بالجملة بأي وسيلة، أو إعادة نشره أو بيعه، أو بناء خدمة منافسة عليه، أو استعماله في تدريب نماذج الذكاء الاصطناعي.».

## Findings

1. **Robots:** robots.txt غير موجود (404 على www.saso.gov.sa وsaso.gov.sa، `text/html` 1,245 bytes)؛ لا قواعد ولا Crawl-delay. وفق RFC 9309 لا يوجد أي مسار مستخدم محظور. لا يمكن الاستناد إلى وجود robots.txt كإذن صريح؛ مجرد غيابه.
2. **meta robots noindex,nofollow:** كل الصفحات المفحوصة تحمل `<meta name="robots" content="noindex,nofollow">`؛ المكشطة تستخرج الروابط وتتبع `maintenance.html?page=news-1`. إشارة معاكسة للفهرسة/التتبّع وتستوجب خفض التتبّع أثناء الصيانة.
3. **الشروط غير متاحة:** روابط «الشروط والأحكام» و«سياسة الخصوصية» و«سياسة المشاركة الإلكترونية» و«البيانات المفتوحة» كلها `maintenance.html?page=...` (HTTP 200، 24,278 bytes) بلا أي نص؛ المسارات البديلة 404. لا يمكن إثبات منع/سماح الحصد أو شروط إعادة النشر؛ التذييل يحمل «جميع الحقوق محفوظة … © 2026».
4. **لا إعادة استضافة حالياً:** لا يوجد أي عنصر saso في `_data/circulars.json` أو `_data/manual_items.json` أو `_data/arbiter_items.json`، ولا مجلد `assets` في المستودع؛ الأرشيف لا يعيد نشر PDF/HTML لـ saso ولا توجد مشكلة إسناد قائمة. أي أرشفة مستقبلية يجب أن تكتفي بالبيانات الوصفية/الرابط الرسمي والإسناد أو تحصل على إذن خطي مسبق.
5. **جرد كامل بلا نقاط API/خلاصات/PDF:** الصفحة الرئيسية 64,837 bytes و84 رابطًا و5 بطاقات أخبار/إعلانات فقط (روابطها `maintenance.html?page=news-1..5`) و0 PDF. لا RSS/Atom (`feeds.json` بلا saso)، لا `sitemap.xml` (404)، لا JSON/SharePoint `_api`/`_next/data`/Strapi/search proxy. `probe_authorities.py` يجلب `maintenance.html?page=sitemap` كمرشح خلاصة لكنه HTML وليس RSS/Atom.
6. **سلوك الطلبات:** TLS صالح دون `-k` (`ssl_verify_result=0`، `tls_insecure=false` في `inspection_state.json`)؛ لا تجاوز WAF/CAPTCHA/login/paywall ولا ترويسات خفية. لكن `common.UA` متصفح Chrome/122 مزيف/غير وصفي بلا ذكر t3meem. لا يوجد فحص برمجي لـ robots.txt/Crawl-delay ولا لـ meta robots في `common.fetch_page` أو `inspect_websites.py` أو `probe_authorities.py` أو `verify_site_profile.py`.
7. **الوتيرة مهذبة:** ~4-5 طلبات HTML لكل دورة (4 مصادر بروفايل + رابط اكتشاف واحد)، كاش 900 ثانية، `retries=1`، معالجة متسلسلة لكل جهة ضمن thread pool 12 على مستوى ~96 جهة، بلا تنزيل PDF تلقائي (`EXCLUDE_EXT`). `verify_site_profile.py --live` يجلب 4 مصادر بـ `force=True` فقط عند التشغيل اليدوي.
8. **مضيفون مرتبطون غير مستخدمين:** `e.saso.gov.sa` (SPA خدمات، robots يُرجع HTML وليس robots.txt، مسارات `/api/` في JS) و`open.data.gov.sa` (WAF «Request Rejected») روابط تنقّل فقط ولا يجلبها أي سكربت لـ saso. يجب عدم إضافتهما دون تدقيق منفصل.
9. **GLOBAL/SHARED (لا يؤثر على الحكم):** لا تغطية لـ saso في arbiter/rufof/bawadir (عنصر بوادر الوحيد `regulator=mewa` بمصدر mewa.gov.sa يذكر saso). `bawadir_probe.py` يسحب bawadir.io رغم منع البند 8(b)، و`watch_indexes.py` يسحب rufof.com رغم منع البند 6؛ تُسجَّل لمكوّنات المجمّعات المخصصة.
10. **حالة الصيانة:** `laws` و`technical` و`news` و`news-1..5` كلها HTTP 200 بحجم 24,278 bytes بعنوان «الصفحة قيد التطوير والصيانة» بلا تعاميم/لوائح/PDF؛ والتحقق الحي للبروفايل ناجح (`verify_site_profile.py --repo . --id saso --live` → `[OK] saso ... http=200 bytes=64837 candidates=1 kw=0`, exit 0).

## Verdict

**conditional** — لا يوجد أي مسار مستخدم محظور في robots.txt (الملف 404 ولا قواعد ولا Crawl-delay؛ كل مسارات `www.saso.gov.sa` المستخدمة مسموحة وفق RFC 9309)، ولا يوجد بند شروط صريح متاح يمنع الحصد الآلي، والأرشيف الحالي لا يعيد نشر أي PDF/HTML لـ saso. لكن المخاطر تحتاج ضبطًا وتوثيقًا: الشروط والخصوصية وسياسة المشاركة الإلكترونية والبيانات المفتوحة كلها صفحات صيانة بلا نص (ToS غامض/غير متاح)، وصفحات الموقع تحمل `meta robots noindex,nofollow`، و`common.UA` متصفح مزيف، ولا يوجد فحص برمجي لـ robots/Crawl-delay/meta robots، مع تذييل «جميع الحقوق محفوظة © 2026» يستوجب الحذر عند أي أرشفة مستقبلية. لا يستوفي تعريف `noncompliant` لأن الشروط غير متاحة ولا يوجد مسار Disallowed ولا إعادة نشر فعلية، ولا `unknown` لأن الموقع نفسه متاح ولا robots معلّق (404) وإنما الشروط/المحتوى في وضع صيانة؛ لذلك `conditional` مع إعادة تدقيق فورية عند استعادة الموقع.

## Required changes / Mitigations

**مطلوب:**
1. استبدال User-Agent المزيف في `common.py` (Chrome/122) بوكيل وصفي يذكر t3meem والغرض وجهة اتصال مثل `t3meem-archive/1.0 (+contact)` وعدم إضافة ترويسات متصفح مزيفة.
2. إضافة قراءة وتطبيق `robots.txt` برمجيًا (RFC 9309 longest-match لكل مضيف) في `common.fetch_page`: تخطي/تسجيل أي مسار Disallowed، احترام Crawl-delay إن وجد، ومعاملة 4xx كـ unavailable مع تسجيل النتيجة؛ واحترام `<meta name="robots" content="noindex,nofollow">` بعدم الفهرسة/تتبّع الروابط أثناء الصيانة.
3. اعتبار الشروط غير متاحة مؤقتًا: تقليل الفحص إلى أدنى حد أثناء وضع الصيانة/النموذج الأولي، وإعادة تدقيق robots/الشروط فور عودة صفحات terms/privacy/epolicy/opendata أو عودة المحتوى في laws/technical/؛ عدم إضافة مضيفات أو مسارات أو ترقيم قبل ذلك.
4. الحفاظ على الأرشيف بلا إعادة نشر كامل: الاكتفاء بالعنوان/التاريخ/رابط المصدر الرسمي والإسناد الصريح «الهيئة السعودية للمواصفات والمقاييس والجودة»؛ عدم حفظ أو نشر PDF/HTML كامل لـ saso علنًا دون إذن خطي مسبق لأن التذييل يعلن «جميع الحقوق محفوظة … © 2026» والشروط غير قابلة للتحقق.
5. تقييد `insecure_fallback` في `common.py` بحيث لا يسقط صامتًا إلى `curl -k`؛ الإبقاء على تحقق TLS الصالح لـ saso وتسجيل أي استثناء مستقبلي.
6. عدم إضافة `e.saso.gov.sa` أو `open.data.gov.sa` إلى أي مكشطة دون تدقيق منفصل (e.saso robots يُرجع SPA HTML وليس robots.txt صالحًا وواجهات `/api/` غير مستخدمة؛ open.data.gov.sa يرد WAF «Request Rejected»).
7. **GLOBAL/SHARED:** معالجة `bawadir_probe.py` (شروط bawadir.io البند 8) و`watch_indexes.py` (شروط rufof.com البند 6) ضمن تدقيق المجمّعات المخصص دون تعليق حكم saso عليهما.

**تخفيفات (لم تُعدّل أي سكربتات في هذه المهمة):**
- الوتيرة الحالية مهذبة: 4 مصادر HTML + رابط اكتشاف واحد لكل دورة، كاش 900s، `retries=1`، معالجة متسلسلة لكل جهة، بلا تنزيل PDF/صور تلقائيًا.
- TLS متحقق فعليًا دون `-k` (`ssl_verify_result=0`، `tls_insecure=false`)؛ لا تجاوز WAF/CAPTCHA/login/paywall ولا ترويسات سرية.
- لا إعادة استضافة PDF/HTML أو لقطات لـ saso ولا عناصر saso في الأرشيف؛ الإسناد الرسمي ورابط المصدر مطلوبان لأي سند مستقبلي والامتناع عن الاستخدام التجاري والتعديل.
- عدم استخدام أي خلاصة RSS/Atom أو sitemap.xml أو API/SharePoint/_next/Strapi أو PDF؛ لا مدخل saso في `_data/feeds.json`.
- عدم جلب e.saso.gov.sa أو open.data.gov.sa (روابط تنقّل فقط) وعدم استخدام مسارات `/api/` الظاهرة في حزمة e.saso.
- مراقبة robots.txt والشروط دوريًا وتحديث `_data/sweep_log.json`/`_data/inspection_state.json` وإعادة التدقيق عند استعادة الموقع.

## Evidence quotes

```text
# https://www.saso.gov.sa/robots.txt (HTTP 404 Not Found, text/html, 1,245 bytes)
HTTP/1.1 404 Not Found
Content-Type: text/html
Content-Length: 1245
<title>404 - File or directory not found.</title>
<h2>404 - File or directory not found.</h2>
<h3>The resource you are looking for might have been removed, had its name changed, or is temporarily unavailable.</h3>
```

```text
# https://saso.gov.sa/robots.txt (HTTP 404 Not Found, text/html, 1,245 bytes)
HTTP/1.1 404 Not Found
Content-Type: text/html
Content-Length: 1245
<title>404 - File or directory not found.</title>
```

```text
# https://e.saso.gov.sa/robots.txt (HTTP 200, text/html, 18,065 bytes — SPA fallback, not valid robots)
HTTP/1.1 200 OK
Content-Type: text/html
Content-Length: 18065
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Saso</title>
  <base href="/content/">
```

```text
# https://open.data.gov.sa/robots.txt (HTTP 200, text/html ~244 bytes — WAF)
<html><head><title>Request Rejected</title></head><body>The requested URL was rejected. Please consult with your administrator.<br><br>Your support ID is: ...</body></html>
```

```text
# https://www.saso.gov.sa/ (HTTP 200, text/html, 64,837 bytes, «الصفحة الرئيسية», 84 links, 0 PDF)
<meta name="robots" content="noindex,nofollow">
<title>الصفحة الرئيسية</title>
```

```text
# https://www.saso.gov.sa/maintenance.html?page=terms (HTTP 200, 24,278 bytes, «الصفحة قيد التطوير والصيانة»)
<title>الصفحة قيد التطوير والصيانة</title>
...
هذه الصفحة قيد التطوير والصيانة
نعمل حاليًا على تجهيز هذه الصفحة ضمن النموذج الأولي. يمكنك العودة إلى الصفحة الرئيسية أو الانتقال إلى الخدمات الإلكترونية مباشرة.
```

```text
# https://www.saso.gov.sa/maintenance.html?page=privacy (HTTP 200, 24,278 bytes — same for epolicy/opendata/laws/technical/news/news-1..5/sitemap)
<title>الصفحة قيد التطوير والصيانة</title>
```

```text
# https://www.saso.gov.sa/ar/Pages/terms.aspx and alternatives (HTTP 404, 1,245 bytes)
HTTP/1.1 404 Not Found — 404 - File or directory not found.
```

```text
# https://www.saso.gov.sa/ — footer copyright
جميع الحقوق محفوظة للهيئة السعودية للمواصفات والمقاييس والجودة © 2026
```

```text
# https://www.saso.gov.sa/maintenance.html?page=laws (HTTP 200, text/html 24,278 bytes, «الصفحة قيد التطوير والصيانة», 0 PDF)
HTTP 200 text/html 24,278 bytes — <title>الصفحة قيد التطوير والصيانة</title>
```

```text
# https://e.saso.gov.sa/ (HTTP 200, text/html, 18,065 bytes — linked from homepage, not fetched by any saso scraper)
<title>Saso</title>
<base href="/content/">
<app-root></app-root>
```

```text
# https://bawadir.io/en/terms (HTTP 200, 23,919 bytes, Effective 29 August 2026) — GLOBAL/SHARED
8. Acceptable use — You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.
```

```text
# https://rufof.com/الشروط-والأحكام (HTTP 200, 97,877 bytes) — GLOBAL/SHARED
6. ما لا يجوز — يلتزم المستخدم بعدم: سحب المحتوى آليًا (Scraping) أو نسخه بالجملة بأي وسيلة، أو إعادة نشره أو بيعه، أو بناء خدمة منافسة عليه، أو استعماله في تدريب نماذج الذكاء الاصطناعي.
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id saso
```

نتيجة التحقق الحي الإضافية للبروفايل (exit 0):

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id saso --live
# [OK ] saso (الهيئة السعودية للمواصفات والمقاييس والجودة) | http=200 bytes=64837 candidates=1 kw=0
# PROFILES: total=1 passed=1 failed=0 live=True
```
