# تدقيق شروط الاستخدام و robots.txt — الهيئة العامة للموانئ (`mawani`)

**تاريخ التدقيق:** 2026-12-26 · **الحكم:** `noncompliant`

## Approach

فُحصت جميع المصادر والملفات التي تلمس موقع `mawani.gov.sa`: البروفايل `_data/fetch_profiles/mawani.json`، وثيقة `docs/fetch/mawani.md`، مدخل الجهة في `_data/authorities.json` (listing = `https://mawani.gov.sa/regulations/circulars`)، والسكربتات `harvest_mawani.py` و`auto_ingest.py` و`common.py` و`inspect_websites.py` و`verify_site_profile.py` و`monitor.py` و`coverage_audit.py`، إضافة إلى `_data/feeds.json` / `harvest_feeds.py` (لا توجد خلاصة RSS/Atom لموانئ) والمكوّن المشترك `harvest_arbiter.py` / `_data/arbiter_items.json` لأن الموانئ تظهر في تغطية آربيتر. تم الجلب الحي بـ curl وPython، وتقييم robots.txt وفق RFC 9309 (أطول تطابق، سماح عند التعادل).

## Robots.txt

- `https://mawani.gov.sa/robots.txt` يعيد **HTTP 200** (`text/plain`، 6714 بايت مفكوكة)، ونسخة `https://www.mawani.gov.sa/robots.txt` متطابقة تمامًا (`diff` فارغ).
- السياسة: `User-agent: *` ثم `Disallow: /` افتراضيًا، مع قواعد `Allow` محددة تنتهي بـ `$` لمسارات ثابتة، ثم `Disallow: /api/` و`Disallow: /mawani-api/` و`Disallow: /cgi-bin/`. **لا يوجد `Crawl-delay`**.
- أطول تطابق (RFC 9309):
  - `/api/circulars?...` يطابق `Disallow: /api/` (5 octets) ولا يطابق أي `Allow`؛ يتغلب على `Disallow: /` (1) ⇒ **Disallowed**.
  - `/uploads/*.pdf` لا يطابق أي `Allow`؛ يطابق `Disallow: /` فقط ⇒ **Disallowed**.
  - `/regulations/circulars` يطابق `Allow: /regulations/circulars$` (22) ⇒ **Allowed**؛ وكذلك `/terms$` و`/privacy-policy$` و`/sitemap.xml$` و`/assets/`.
- وكيل الطلبات هو `common.UA` (متصفح Chrome/122 مموّه)؛ `common.fetch_page` لا يجلب robots.txt ولا يطبّق أي فحص له ولا لـ Crawl-delay.

## Terms of Service

- `https://mawani.gov.sa/terms` (HTTP 200، هيكل SPA) و`https://mawani.gov.sa/privacy-policy` (HTTP 200، هيكل SPA). النصوص الفعلية في `https://mawani.gov.sa/assets/translation-BKmE9Jsm.js` (عربي) و`translation-Duj6GhW5.js` (إنجليزي).
- **لا يوجد بند صريح يمنع الحصد الآلي/bots/scraping**، ولا توجد شروط API منفصلة على موقع الهيئة (رابط البيانات المفتوحة في التذييل يشير إلى `open.data.gov.sa` الخارجي). لكن تنص شروط الاستخدام على:
  - البند 3: «يحتوي موقع الإنترنت هذا على مواد مملوكة لنا أو لدينا ترخيص باستخدامها. تشمل هذه المواد، دون حصر، التصميم والتخطيط والمظهر العام والرسومات. تحظر إعادة إنتاج هذه المواد فيما عدا بموجب شروط إشعار حقوق الملكية المحفوظة والذي يشكل جزءا لا يتجزأ من هذه الشروط والأحكام».
  - البند 5: «إن أي استخدام غير مصرح به لموقع الإنترنت هذا قد يؤدي إلى نشوء مطالبة بدفع تعويضات عن أضرار و/أو يشكل مخالفة جنائية».
  - البند 7: «لا يجوز لك عمل وصلة إلى موقع الإنترنت هذا من موقع إنترنت آخر أو من مستند بدون موافقة خطية مسبقة من الموانئ السعودية».
  - المقدمة: «إذا واصلت التصفح واستخدام موقعنا الإلكتروني فإنك توافق على مراعاة شروط وأحكام الاستخدام التالية وعلى أن تكون ملزما بها».

## Findings

1. **مخالفة robots نشطة:** البروفايل و`harvest_mawani.py` و`inspect_websites.py` و`verify_site_profile.py` و`monitor.py` و`coverage_audit.py` تستدعي `/api/circulars` المحجوب بـ `Disallow: /api/`. الـ API يعيد HTTP 200 (`application/json`، `meta.pagination = {"page":1,"pageSize":100,"pageCount":3,"total":205}`، `x-ratelimit-remaining: 99`)، لكن إتاحته التقنية لا تلغي الحجب في robots.txt.
2. **ملفات PDF محجوبة:** `discovered` في البروفايل و`media_url` في `harvest_mawani.py` و`auto_ingest.py --source mawani` تستخدم `/uploads/*.pdf`؛ التحقق الحي لـ `temym_rqm_41_27dee6752c.pdf` أعاد HTTP 200 (`application/pdf`، 1142523 بايت) لكن المسار تحت `Disallow: /` بلا `Allow`.
3. **إعادة استضافة علنية:** `git HEAD` يتضمن 6 ملفات PDF كاملة لموانئ (`assets/pdf/mawani-circulars-0001.pdf` بحجم 2068927 بايت وغيرها) و6 لقطات HTML (`assets/html/mawani-circulars-*.html`، مثال 28046 بايت لصفحة arbiter)؛ `index.html` يعرض «الأصل (PDF)» و«صفحة المصدر المحفوظة» و«المصدر الرسمي». الإسناد ورابط المصدر موجودان، لكن إعادة النشر الكاملة مع بند 3 (حظر إعادة الإنتاج) وبند 7 (موافقة خطية مسبقة للوصلات) يمثل خطر حقوق/شروط واضحًا.
4. **سلوك الجلب:** `common.UA` منتحل Chrome/122، لا احترام لـ robots/Crawl-delay، لا تجاوز CAPTCHA/login/paywall، وTLS يتحقق سليمًا (`ssl_verify_result=0`؛ `inspection_state.tls_insecure=false`) رغم وجود fallback `-k` افتراضي في `common.py`. الحجم منخفض (3 صفحات متتابعة، كاش 900 ثانية، retries=1)، لكن المسار نفسه محجوب.
5. **لا خلاصة RSS/Atom** لموانئ في `_data/feeds.json`، و`sitemap.xml` (HTTP 200، 1168 بايت) لا يتضمن روابط تعاميم.
6. **مكوّن مشترك GLOBAL/SHARED — arbiter:** `law.arbiter.sa/robots.txt` يسمح بـ `/` ويمنع `/api/` و`/admin` و`/account` فقط؛ `/circulars` يعرض `mawani-circulars-0001/0004` و`_data/arbiter_items.json` يضم 6 عناصر للموانئ. صفحة `/about` تصفه بأنه «ناقلٌ للمنشور الرسمي... ونبقي المصدر الرسمي مرجعًا مرفقًا في كل صفحة»، و`/privacy` بلا منع حصد، و`/terms` يعيد 404. لا مخالفة ToS ملحوظة؛ لا يحدد حكم `mawani`. لا يظهر موانئ كـ regulator في `_data/bawadir_window.json` ولا يوجد فهرس rufof له في `watch_state`.

## Verdict

**`noncompliant`** — يوجد استخدام نشط لمسارات محجوبة في robots.txt لوكيلنا: `/api/circulars` (`Disallow: /api/`) و`/uploads/*.pdf` (`Disallow: /`)، إضافة إلى إعادة نشر علنية لملفات PDF/HTML كاملة تتعارض مع التحفظات التعاقدية (إعادة الإنتاج والاستخدام غير المصرح به والوصلات دون موافقة كتابية). لا يمكن أن يكون الحكم compliant أو conditional مع وجود مسار robots-disallowed مستخدم فعليًا.

## Required changes / Mitigations

**مطلوب:**
- إيقاف استخدام `/api/circulars` (وكل `/api/` و`/mawani-api/`) نهائيًا في البروفايل والسكربتات؛ إما الاعتماد على مسار مسموح أو الحصول على إذن/تفويض كتابي رسمي من الهيئة للـ API وتوثيقه.
- إيقاف تنزيل `/uploads/*.pdf` المحجوبة في `auto_ingest.py` والبروفايل والحاصد.
- مراجعة وإزالة/تعليق إعادة الاستضافة الكاملة لملفات PDF والـ HTML الخاصة بموانئ حتى الحصول على موافقة كتابية، والتحول إلى link-only/metadata مع إسناد رسمي، والامتثال للبند 7 (موافقة خطية مسبقة للوصلات) والبند 3 (حظر إعادة الإنتاج).
- إضافة فحص robots.txt وفق RFC 9309 (أطول تطابق) في `common.fetch_page` قبل الطلب، واحترام Crawl-delay، وتخطي مصادر البروفايل المحجوبة.
- استخدام UA وصفي صادق لحاصد موانئ بدل انتحال متصفح Chrome، ومنع fallback `-k` للمضيفات ذات شهادة سليمة مثل `mawani.gov.sa`.
- تحديث `_data/fetch_profiles/mawani.json` و`docs/fetch/mawani.md` لإزالة توثيق الاعتماد على المسارات المحجوبة.

**تخفيف مؤقت:** تعليق `monitor.py` و`coverage_audit.py` و`auto_ingest.py --source mawani` حتى إذن رسمي؛ الإبقاء على رابط المصدر والإسناد؛ الإبقاء على الكاش (900 ثانية) وفاصل زمني ≥ ثانية بين الطلبات؛ إبقاء تحقق TLS مفعّلًا؛ إضافة اختبارات robots في CI.

## Evidence quotes

- `https://mawani.gov.sa/robots.txt` (HTTP 200): `User-agent: *` / `Disallow: /` … `Allow: /regulations/circulars$` … `Disallow: /api/` / `Disallow: /mawani-api/` / `Disallow: /cgi-bin/` (لا Crawl-delay).
- `https://mawani.gov.sa/api/circulars?...` (HTTP 200): `"meta":{"pagination":{"page":1,"pageSize":100,"pageCount":3,"total":205}}` و`x-ratelimit-remaining: 99`.
- `https://mawani.gov.sa/terms` + `assets/translation-BKmE9Jsm.js`: «تحظر إعادة إنتاج هذه المواد فيما عدا بموجب شروط إشعار حقوق الملكية المحفوظة»، «إن أي استخدام غير مصرح به لموقع الإنترنت هذا قد يؤدي إلى نشوء مطالبة بدفع تعويضات عن أضرار و/أو يشكل مخالفة جنائية»، «لا يجوز لك عمل وصلة إلى موقع الإنترنت هذا من موقع إنترنت آخر أو من مستند بدون موافقة خطية مسبقة من الموانئ السعودية».
- `https://mawani.gov.sa/privacy-policy` (HTTP 200): يعيد بند الاستخدام والمسؤولية دون منع صريح للحصد الآلي.
- `https://mawani.gov.sa/uploads/temym_rqm_41_27dee6752c.pdf` (HTTP 200 `application/pdf`، 1142523 بايت) رغم أنه محجوب تحت `Disallow: /`.
- `https://law.arbiter.sa/robots.txt` (HTTP 200): `User-agent: *` / `Allow: /` / `Disallow: /admin` / `Disallow: /account` / `Disallow: /api/` (لا Crawl-delay).
- `https://law.arbiter.sa/about` (HTTP 200): «ناقلٌ للمنشور الرسمي مع تحسينات عرض وبحث... ونبقي المصدر الرسمي مرجعًا مرفقًا في كل صفحة».

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id mawani
```
