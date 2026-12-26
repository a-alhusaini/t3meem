# تدقيق شروط الاستخدام وrobots.txt — الهيئة العليا للأمن الصناعي (HASI)

## Approach

فُحص الموقع الرسمي الوحيد المستخدم `https://sais.gov.sa/` عبر الجلب الحي (curl/python) بتاريخ 2026-12-26، مع قراءة `_data/fetch_profiles/hasi.json` و`docs/fetch/hasi.md` وإدخال `hasi` في `_data/authorities.json` (method=manual، bawadir_id=hasi، listing=https://sais.gov.sa/) و`_data/feeds.json` (لا مدخل لـ hasi)، والسكربتات `common.py` و`inspect_websites.py` و`verify_site_profile.py` و`monitor.py` و`coverage_audit.py` و`probe_authorities.py` ومكوّن المجمّع المشترك `bawadir_probe.py`.

جرد المصادر الحية (المضيف النشط الوحيد `sais.gov.sa`؛ `www.sais.gov.sa` لا يُحل DNS و`eservices.sais.gov.sa` رابط خارجي في الموقع لا يستدعيه أي سكربت):
- **الإدراج والجذر:** `https://sais.gov.sa/` يعيد HTTP 302 → `https://sais.gov.sa/ar/` (HTTP 200 text/html 145,845 بايت)؛ يجذبه `probe_authorities.py` ويمثل listing في authorities/profile.
- **fetch_urls (صفحتان ثابتتان):** `https://sais.gov.sa/ar/regulations-ar.html` (HTTP 200 text/html 127,750 بايت) و`https://sais.gov.sa/ar/news-main-ar.html` (HTTP 200 text/html 139,480 بايت)؛ يجذبهما `inspect_websites.py` (ضمن monitor/ci) و`verify_site_profile.py --live`.
- **discovered.circular_urls:** الصفحتان أعلاه + `https://sais.gov.sa/assets/images/regulation1.pdf` (HTTP 200 application/pdf 1,449,291 بايت) و`regulation2.pdf` (HTTP 200 application/pdf 1,487,847 بايت) + خمس صفحات أخبار (`/ar/news-autherity-stratigic.html`، `news-autherity-program.html`، `news-cooperation-agreement.html`، `news-commission-Industrial.html`، `news-signing-cooperation-king-saud-university.html`؛ كلها HTTP 200 text/html 139,082–139,766 بايت). هذه الروابط غير محمّلة آليًا؛ `inspect_websites.py` يستبعد `.pdf` عبر `EXCLUDE_EXT`.
- **الخلاصات/الخرائط/API:** لا يوجد مدخل hasi في `_data/feeds.json`؛ `sitemap.xml` و`sitemap-ar.html` و`rss` و`ar/rss` تعيد جميعها HTTP 200 text/html (صفحة HTML عامة وليست XML/RSS)؛ `probe_authorities.py` سجّل `sitemap-ar.html` كإشارة فقط. لا يوجد RSS/Atom ولا JSON API ولا SharePoint `_api` ولا `_next/data` ولا Strapi ولا search proxy.
- **المجمّعات:** `hasi` مدرج ضمن 78 جهة في `bawadir_probe.py` ويظهر في صفحة `https://bawadir.io/en/regulators/hasi` الحية (HTTP 200، «2 instruments tracked · Last May 22, 2025»)، مع 0 عنصر داخل النافذة 2026-09-21..2026-12-22 وفي `docs/COVERAGE.md` (`auth:hasi`). لا وجود له في `_data/arbiter_items.json` أو `_data/watch_state.json` (rufof) أو `_data/bawadir_window.json` الحالي.

## Robots.txt

`https://sais.gov.sa/robots.txt` أعاد HTTP 200 مع `Content-Type: text/html` و`Content-Length: 112,724` بايت وTLS متحقق (`ssl_verify_result=0`)، ونصه صفحة HTML عامة للموقع:

```
HTTP/1.1 200 OK
Content-Type: text/html
Content-Length: 112724
<!DOCTYPE html> <html lang="ar" dir="rtl"> ... <meta name="robots" content="index, follow">
```

لا يحوي الملف أي سطر `User-agent` أو `Allow` أو `Disallow` أو `Crawl-delay`؛ فهو ليس robots.txt صالحًا وفق RFC 9309 (لا قواعد = سماح شامل). لذلك لا توجد قاعدة `Disallow` مطابقة لأي مسار مستخدم — `/`، `/ar/`، `/ar/regulations-ar.html`، `/ar/news-main-ar.html`، `/assets/images/regulation1.pdf`، `/assets/images/regulation2.pdf`، `/ar/news-*.html` — ولا يوجد أي مسار **Disallowed**، و`Crawl-delay` غير موجود. المضيف البديل `https://www.sais.gov.sa/robots.txt` فشل في DNS (`curl: (6) Could not resolve host`) ولا يستخدمه أي سكربت.

## Terms of Service

صفحتا التذييل الرسميتان:
- «سياسات الاستخدام الأمن» `https://sais.gov.sa/ar/secure-usage-policies.html` (HTTP 200 text/html 124,771 بايت) — هي شروط الاستخدام الفعلية.
- «سياسة الخصوصية» `https://sais.gov.sa/ar/policy.html` (HTTP 200 text/html 146,153 بايت) — سياسة بيانات شخصية وملفات ارتباط (Cookies/IP) ولا تمنع الحصد الآلي.

نصوص الشروط الرسمية الحرفية:
- الاستخدام الشخصي والموافقة: «الموقع الإلكتروني متاح لاستخدامك الشخصي، ويخضع دخولك واستخدامك له لبنود وشروط الاستخدام هذه، وللأنظمة المعمول بها في المملكة، وكذلك يعد وصولك ودخولك إلى الموقع موافقة دون قيد أو شرط على بنود وشروط الاستخدام، سواء أكنت مستخدماً مسجلاً أم لا».
- القيود على الاستخدام: «تعطيل أي جانب من جوانب الخدمة أو القيام بأي تصرف يضع حملاً غير مناسب أو مفرط على الموقع» و«المساهمة في أو استخدام الموقع للوصول إلى أي خدمة أو نظام أو البحث في نقاط الضعف فيه دون تصريح، بما في ذلك، على سبيل المثال لا الحصر، الانتهاكات أو عمليات مسح الثغرات الأمنية».
- الروابط: «يُمنع نسخ أو نقل محتويات الموقع. يُسمح بوضع روابط للمواقع التابعة للهيئة بشرط عدم التعارض مع أهدافها».
- حقوق الملكية والتذييل: «حقوق الملكية: تحظر أي تعديلات على محتويات الموقع دون الحصول على إذن خطي مسبق من الهيئة» و«جميع الحقوق محفوظة للهيئة العليا للأمن الصناعي ©».

لا يرد أي منع صريح للزحف/الحصد الآلي أو bots/scraping/crawling/data mining، ولا توجد شروط API أو ترخيص بيانات مفتوحة منفصل. لكن بند «يُمنع نسخ أو نقل محتويات الموقع» مع «متاح لاستخدامك الشخصي» يقيّد النسخ/النقل/إعادة الاستضافة العامة للمحتوى دون إذن خطي مسبق. مسارات مثل `/ar/terms.html` و`/en/terms.html` و`/ar/privacy.html` تعيد صفحة HTML عامة 200 وليست صفحات شروط.

## Findings

- **robots.txt:** لا يوجد ملف robots صالح (HTTP 200 text/html بلا توجيهات)؛ جميع المسارات المستخدمة **Allowed** ولا يوجد أي مسار Disallowed ولا Crawl-delay.
- **الشروط:** لا تمنع الحصد الآلي صراحةً، لكنها تقيد الاستخدام بالشخصي وتمنع «نسخ أو نقل محتويات الموقع» وتعديل المحتوى دون إذن خطي مسبق، وتلزم بعدم الحمل المفرط/الوصول غير المصرح به. الأرشيف الحالي لا يعيد نشر أي محتوى من الموقع، لذا لا يوجد خرق فعلي لبند النسخ/النشر حتى الآن.
- **سلوك السكربتات:** `common.UA` متصفح Chrome/122 مزيف غير وصفي مع ترويسات شبيهة بالمتصفح (`Accept-Language`، `Upgrade-Insecure-Requests`)؛ `common.fetch_page` لا يفحص robots/Crawl-delay برمجيًا ويملك `insecure_fallback=True` افتراضيًا لكن TLS لـ sais سليم (`ssl_verify_result=0`، `tls_insecure=false`) ولم يُستخدم `curl -k`. لا تجاوز CAPTCHA/تسجيل دخول/WAF/paywall ولا نقاط API داخلية؛ الجلب فقط لصفحتي HTML ثابتتين عامتين.
- **الوتيرة والإعادة النشر:** كاش 900 ثانية، retries=1، معالجة متسلسلة لمصادر الجهة، 12 خيطًا على مستوى جميع الجهات، وعدم تنزيل PDFات. الأرشيف (`_data/circulars.json`، `manual_items.json`، `arbiter_items.json`) لا يحوي أي عنصر من `sais.gov.sa` ولا يوجد مجلد `assets`؛ `inspection_state` يخزن hash/عنوان/حجم فقط. لا توجد إعادة استضافة عامة حالية، وأي أرشفة كاملة مستقبلية لـ PDF/HTML ستتعارض مع «يُمنع نسخ أو نقل محتويات الموقع» و«متاح لاستخدامك الشخصي».
- **GLOBAL/SHARED (بوادر):** `bawadir_probe.py` يسحب 78 جهة منها hasi، وشروط بوادر `https://bawadir.io/en/terms` البند 8(b) تحظر صراحةً «scrape, crawl, or use any robot or automated means to access the Service» والبند 8(a) تمنع copy/republish/redistribute خارج الاستخدام الداخلي. كما أن `docs/COVERAGE.md`/`_data/coverage.json` يحويان فحص `auth:hasi` مبنيًا على لقطة بوادر. هذه مخالفة مشتركة مسجلة ضمن تدقيق `id=bawadir` (noncompliant) ولا تحدد حكم hasi لأن لها جالبًا رسميًا مباشرًا في `_data/fetch_profiles/hasi.json`.

## Verdict

**conditional** — لا يوجد تعارض مع robots.txt (لا يوجد ملف صالح ولا مسار محظور) ولا منع صريح للحصد الآلي في شروط الهيئة، والسلوك الحالي مهذب ولا يعيد نشر محتوى الموقع. لكن توجد مخاطر قابلة للإدارة تستوجب تعديلات: UA متصفح مزيف، غياب فحص robots/Crawl-delay برمجيًا، `insecure_fallback` افتراضي إلى `-k` (غير مستخدم فعليًا)، وقيود «يُمنع نسخ أو نقل محتويات الموقع» و«متاح لاستخدامك الشخصي» التي تمنع أي إعادة استضافة كاملة مستقبلية لملفات PDF أو HTML دون إذن خطي مسبق، إضافة إلى مخالفة مجمّع بوادر المشتركة (GLOBAL/SHARED).

## Required changes / Mitigations

**مطلوب:**
1. إضافة فحص robots.txt وفق RFC 9309 (مطابقة UA + مجموعة `*` + longest-match + wildcards) في `common.fetch_page` واستخدامه في `inspect_websites.py` و`verify_site_profile.py` و`probe_authorities.py`، مع معالجة صريحة لملف robots غير الصالح/HTML 200 كـ«لا قواعد = سماح شامل» واحترام أي `Crawl-delay` مستقبلي.
2. استبدال UA المزيف Chrome/122 بوكيل وصفي مثل `t3meem-archive/1.0 (+contact)` وإبقاء الترويسات في الحد الأدنى.
3. الالتزام ببند «يُمنع نسخ أو نقل محتويات الموقع» و«متاح لاستخدامك الشخصي»: عدم تنزيل/إعادة استضافة ملفات PDF أو نشر HTML/محتوى كامل من `sais.gov.sa` علنًا دون إذن خطي مسبق من الهيئة؛ الاكتفاء بالرابط الرسمي والبيانات الوصفية/مقتطف قصير مع الإسناد إلى «الهيئة العليا للأمن الصناعي (HASI)».
4. جعل `insecure_fallback` صريحًا ومسجلًا لكل مضيف بدل السقوط الصامت إلى `curl -k` (رغم أن TLS لـ sais سليم حاليًا).
5. تسجيل مخالفة بوادر 8(b)/8(a) ضمن تدقيق `id=bawadir` وتصحيح `bawadir_probe.py` ونشر اللقطة/المشتقات هناك.

**تخفيفات:**
- البقاء على صفحتي HTML الثابتتين المسموحتين فقط وعدم تفعيل أي API أو endpoint آخر.
- إبقاء PDFs في `discovered` فقط بلا تنزيل، وعدم تخزين HTML كامل في الأرشيف (`EXCLUDE_EXT` و`inspection_state` يحفظ hash/عنوان/حجم فقط).
- الحفاظ على الوتيرة المنخفضة (كاش 900 ثانية، retries=1، معالجة متسلسلة لمصادر الجهة) وعدم الحمل المفرط.
- الإبقاء على حصد hasi مستقلًا عن مجمّع بوادر وعدم استخدام لقطة بوادر كمصدر نشر لمحتوى الهيئة.
- مراجعة robots.txt دوريًا لأنه قد يتغير من HTML 200 إلى ملف صالح بقواعد، والرجوع إلى الهيئة عبر `info@hcis.gov.sa` (كما في تذييل الموقع) قبل أي أرشفة كاملة أو استخدام تجاري.

## Evidence quotes

- robots.txt (HTTP 200، `Content-Type: text/html`، `Content-Length: 112724`): `<!DOCTYPE html> <html lang="ar" dir="rtl"> ... <meta name="robots" content="index, follow">` — لا `User-agent`/`Allow`/`Disallow`/`Crawl-delay`.
- `https://www.sais.gov.sa/robots.txt`: `curl: (6) Could not resolve host: www.sais.gov.sa`.
- شروط الاستخدام / `secure-usage-policies.html` (HTTP 200 text/html 124,771 بايت):
  - «الموقع الإلكتروني متاح لاستخدامك الشخصي، ويخضع دخولك واستخدامك له لبنود وشروط الاستخدام هذه...»
  - «تعطيل أي جانب من جوانب الخدمة أو القيام بأي تصرف يضع حملاً غير مناسب أو مفرط على الموقع.»
  - «يُمنع نسخ أو نقل محتويات الموقع.»
  - «حقوق الملكية: تحظر أي تعديلات على محتويات الموقع دون الحصول على إذن خطي مسبق من الهيئة.»
  - «جميع الحقوق محفوظة للهيئة العليا للأمن الصناعي ©»
- سياسة الخصوصية / `policy.html` (HTTP 200 text/html 146,153 بايت): «أي بيانات يتم جمعها تلقائيا أثناء استخدام المنصة الشاملة، مثل ملفات تعريف الارتباط (Cookies) وعناوين بروتوكول الإنترنت (IP address).»
- صفحات اللوائح والأخبار: `regulations-ar.html` HTTP 200 text/html 127,750 بايت، `news-main-ar.html` HTTP 200 text/html 139,480 بايت.
- ملفات PDF في discovered: `regulation1.pdf` HTTP 200 application/pdf 1,449,291 بايت؛ `regulation2.pdf` HTTP 200 application/pdf 1,487,847 بايت.
- `sitemap-ar.html` و`sitemap.xml` و`rss` و`ar/rss`: HTTP 200 text/html وليست XML/RSS؛ لا مدخل hasi في `_data/feeds.json`.
- بوادر (GLOBAL/SHARED): `https://bawadir.io/robots.txt` (HTTP 200 text/plain 4,099 بايت، `/en/regulators/hasi` مسموح)؛ `https://bawadir.io/en/terms` البند 8(b) «scrape, crawl, or use any robot or automated means to access the Service»؛ `https://bawadir.io/en/regulators/hasi` HTTP 200 «2 instruments tracked · Last May 22, 2025»؛ `_data/bawadir_window.json` يحوي 0 عنصر regulator=hasi.

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id hasi
```
