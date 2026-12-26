# ToS & robots audit — momah (وزارة البلديات والإسكان)

- **id:** `momah`
- **authority:** وزارة البلديات والإسكان
- **listing:** https://momah.gov.sa/
- **audited:** 2026-12-26
- **verdict:** **conditional** (robots مسموح والشروط صامتة/غامضة، لكن توجد مخاطر مدارة: UA مزيف، غياب فحص robots/Crawl-delay، سقوط TLS -k محتمل، وحذر حقوق نشر مستقبلي؛ إضافةً إلى مخالفات GLOBAL/SHARED لشروط rufof.com وbawadir.io)

## Approach

راجعنا `_data/fetch_profiles/momah.json`، `docs/fetch/momah.md`، مدخل `momah` في `_data/authorities.json` (`method=manual`, `bawadir_id=momrah`)، `_data/feeds.json` (لا توجد خلاصة RSS/Atom لـ momah)، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، و`_data/inspection_state.json` و`_data/sweep_log.json` و`_data/watch_state.json` و`_data/bawadir_window.json`، إضافةً إلى السكربتات ذات الصلة: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، `watch_indexes.py` (rufof/momah)، و`bawadir_probe.py` (regulator=momrah). لم يُعدَّل أي سكربت أو بروفايل، وكل الأدلة أدناه من طلبات حية بتاريخ 2026-12-26.

**جرد المصادر والمسارات الحية المستخدمة فعليًا:**
- `momah.gov.sa` (Drupal 10، HTML ثابت، TLS متحقق `ssl_verify_result=0`):
  - `https://momah.gov.sa/` (قائمة الجهة في `authorities.json` — تعيد 301 إلى `/ar` ثم 200)
  - `https://momah.gov.sa/ar`
  - `https://momah.gov.sa/ar/regulations` (المصدر الأساسي في البروفايل؛ 21 صفحة عبر `?pageNumber=1..21`، 10 روابط PDF في الصفحات العادية و6 في الصفحة 21)
  - `https://momah.gov.sa/ar/announcements` (مصدر ثانوي؛ 3 صفحات عبر `?pageNumber=1..3`، 12 رابط تفصيل إعلان في الصفحة الأولى)
  - الروابط المكتشفة التي يتبعها `inspect_websites.py` (follow=2): `https://momah.gov.sa/ar/regulations?pageNumber=1` و`https://momah.gov.sa/ar/news`
  - ملفات PDF تحت `https://momah.gov.sa/sites/default/files/YYYY-MM/...pdf` (مثال حي 200 `application/pdf` 9,400,196 بايت يبدأ بـ `%PDF-1.7`)
  - صفحات تفصيل إعلانات مثل `https://momah.gov.sa/ar/announcements/frs-astthmaryt-lsyf-albaht-2021m`
  - `https://momah.gov.sa/sitemap.xml` (200 `application/xml`، 2424 عنوانًا، لكنه لا يضم `/regulations` أو `/announcements` فلا يُستخدم كفهرس)
  - `https://momah.gov.sa/ar/content-search` (موثّق في البروفايل كبحث غير مفيد للتعاميم)
- **المسارات غير المستخدمة:** لا SharePoint `_api` ولا `_next/data` ولا Strapi ولا search proxies. اختبار `? _format=json` مع `Accept: application/json` أعاد صفحة WAF 245 بايت «Request Rejected»، و`/jsonapi` أعاد 301 إلى `/ar`؛ السكربتات لا تعتمد عليها. لا توجد خلاصات RSS/Atom ولا صفحة `/ar/circulars` (404 حسب البروفايل).
- **المجمّعات التي تغطي momah فعليًا (GLOBAL/SHARED):**
  - `rufof.com` عبر `watch_indexes.py`/`monitor.py`: فهرس `https://rufof.com/التعاميم/الجهات/وزارة البلديات والإسكان` (الطلب الحي 200 HTML 235,696 بايت و204 عناصر؛ `watch_state.rufof.momah` يحفظ `count=204` و203 keys).
  - `bawadir.io` عبر `bawadir_probe.py`: `/en/regulators` ثم `/en/regulators/momrah?from=2026-09-21&to=2026-12-22&sort=newest` (الطلب الحي 200 HTML 86,741 بايت، 50 مقالة صفحة 1 من 2؛ لقطة `_data/bawadir_window.json` تضم 56 عنصر `momrah`).
  - `law.arbiter.sa`: لا توجد عناصر momah في `_data/arbiter_items.json` (21 عنصرًا، ولا شيء لـ momah) ولا يُستخدم لـ momah.
- **الأرشيف وإعادة النشر:** `_data/circulars.json` (50 عنصرًا) و`_data/manual_items.json` (29) و`_data/arbiter_items.json` (21) لا تحتوي أي عنصر لـ momah (`0`)، فلا توجد حاليًا إعادة استضافة علنية لملفات PDF أو لقطات HTML من الموقع. `coverage_audit.py` لا يجلب momah.gov.sa مباشرة؛ يقرأ حالة الفحص واللقطات المحفوظة فقط.

## Robots.txt

`https://momah.gov.sa/robots.txt` → HTTP 200 `text/plain` (2047 bytes؛ `last-modified: Mon, 07 Dec 2026 13:04:42 GMT`):

```text
User-agent: *
# CSS, JS, Images
Allow: /core/*.css$
Allow: /core/*.css?
...
# Paths (clean URLs)
Disallow: /admin/
Disallow: /comment/reply/
Disallow: /filter/tips
Disallow: /node/add/
Disallow: /search/
Disallow: /user/register
Disallow: /user/password
Disallow: /user/login
Disallow: /user/logout
Disallow: /media/oembed
Disallow: /*/media/oembed
...
Sitemap: https://momah.gov.sa/sitemap.xml
```

- لا توجد قواعد `Disallow` على `/` أو `/ar` أو `/ar/regulations` أو `/ar/announcements` أو `/ar/news` أو `/ar/regulations?pageNumber=...` أو `/sites/default/files/...pdf` (الاستثناء الوحيد تحت `/sites` هو `/sites/README.txt`) أو `/sitemap.xml`. وفق RFC 9309 longest-match تُسمح كلها ضمن User-agent: *، وكلٌّ من `common.UA` (Chrome 122) وأي `Mozilla/5.0` يقعان تحت *.
- **لا يوجد `Crawl-delay`.**
- الطلبات الحية: الصفحات 200 HTML (~153KB للأنظمة، ~155KB للإعلانات)، `pageNumber=21` 200 مع 6 PDFs، والـPDF التجريبي 200 `application/pdf` 9,400,196 bytes (`%PDF-1.7`) مع `ssl_verify_result=0` (بلا `-k`).
- **لا يوجد أي مسار مستخدم محظور في robots.txt.**

**رويوت المجمّعات:**
- `https://rufof.com/robots.txt` → HTTP 200 `text/plain` 2071 bytes: `User-Agent: * / Allow: /` مع `Disallow` لـ `/admin`, `/account`, `/api/`, `/login`, `/register`, `/search`, `/documents`, `/create`, `/shelves`؛ مسار فهرس الوزارة `/التعاميم/الجهات/...` مسموح وبلا Crawl-delay. توجد مجموعة لاحقة تحظر `/` لبعض بوتات الذكاء الاصطناعي (ClaudeBot/GPTBot/CCBot/Google-Extended وغيرها) لكن UA الحالي Chrome 122 يقع تحت `*`.
- `https://bawadir.io/robots.txt` → HTTP 200 `text/plain; charset=utf-8` 4099 bytes: `User-agent: * / Allow: /` مع `Disallow` لـ `/api/`, `/en/signin`, `/en/verify`, `/en/settings`, `/en/digest`, `/en/browse?`, `/*?*partial=`, `/*?*count=`؛ مسار `/en/regulators/momrah?...` مسموح وبلا Crawl-delay.

## Terms of Service

- **سياسة الاستخدام / شروط الاستخدام** — `https://momah.gov.sa/ar/node/14820` (HTTP 200، 142,211 bytes، آخر تحديث 09/09/2026 - 12:56) والنسخة الإنجليزية `https://momah.gov.sa/en/node/14820` (HTTP 200، 133,378 bytes). الصفحة عامة ولا تتضمن بندًا صريحًا عن الحصد/الزحف/الروبوتات أو النسخ أو إعادة النشر أو الاستخدام التجاري أو التعديل أو الإسناد أو API؛ بند «4. شروط الاستخدام» إحالة عامة فقط:

> «إن ميثاق شروط الاستخدام وعدم المسؤولية هذا يحتوي من جهة على التزامات الموقع تجاه زوارها ومسؤوليات هؤلاء الزوار تجاه الموقع من الجهة الأخرى ... 4. شروط الاستخدام: يجب على مستخدم البوابة الاطلاع على الشروط والاحكام الواجب اتباعها اثناء استخدام هذه البوابة.»

> English: «4. Terms of Use Users must review and adhere to the terms and conditions set for using this portal.»

- **سياسة استخدام البيانات المفتوحة** — `https://momah.gov.sa/ar/node/3445` (HTTP 200، 141,778 bytes، آخر تحديث 27/09/2026) والنسخة الإنجليزية `/en/node/3445` (200): تتيح الاستخدام المجاني للبيانات المفتوحة وتشترط الإشارة إلى المصدر برابط البوابة وعدم تحريف البيانات وعدم الاستخدام السياسي/غير النظامي وعدم الإيحاء بأن المستخدم جهة رسمية. نطاقها البيانات المفتوحة الإحصائية (PDF/XLS/CSV في `/ar/open-data`) ولا ترخص إعادة نشر جداول الأنظمة/الإعلانات أو PDFs:

> «تتيح الوزارة لمستخدمي البوابة الاطلاع على البيانات المفتوحة، كما أن لهم الحق في استخدام هذه البيانات على مسؤوليتهم الشخصية، وهذا الحق مكفول لكافة المستفيدين كما أنها تقدم مجانًا. ... تجب الإشارة إلى مصدر المعلومات التي تم إعادة استخدامها عن طريق وضع رابط البوابة الإلكترونية الخاصة بوزارة البلديات والإسكان للمحافظة على الملكية الفكرية للبيانات ومصداقيتها وصحة مصدرها. ... يجب على المستخدم عدم تحريف البيانات المفتوحة والمنشورة على البوابة الإلكترونية الخاصة بوزارة البلديات والإسكان ... لا يحق استخدام البيانات بطريقة توحي بأن المستخدم هو جهة رسمية، أو بأنه قد تم التصريح له بنشر تلك البيانات بشكل خاص.»

- **إشعار الخصوصية** — `https://momah.gov.sa/ar/node/50` (HTTP 200، 156,136 bytes): يعالج البيانات الشخصية وفق نظام حماية البيانات الشخصية ولا يمنع قراءة الصفحات العامة.
- **صفحات أخرى مفحوصة (كلها 200):** `https://momah.gov.sa/ar/node/3446` (سياسة حق الحصول على المعلومة)، `/ar/node/3442` (اتفاقية مستوى الخدمة)، `/ar/node/14819` (سهولة الوصول)، `/ar/open-data` (البيانات المفتوحة)، `/ar/surveys` (الاستبيانات)، `/ar/customer-charter` (ميثاق المستخدمين)، `/ar/node/3443` (أمن المعلومات) — لا تضيف منعًا للحصد الآلي أو تقييدًا لإعادة التوزيع.
- **شروط المجمّعات (GLOBAL/SHARED):**
  - `https://rufof.com/الشروط-والأحكام` (HTTP 200، 97,877 bytes، آخر تحديث أكتوبر 2026) — البند 6 «ما لا يجوز»:

    > «يلتزم المستخدم بعدم: سحب المحتوى آليًا (Scraping) أو نسخه بالجملة بأي وسيلة، أو إعادة نشره أو بيعه، أو بناء خدمة منافسة عليه، أو استعماله في تدريب نماذج الذكاء الاصطناعي.»

    والبند 7 «الملكية الفكرية»: «نصوص الأنظمة واللوائح والتعاميم والأحكام القضائية وثائق رسمية غير محمية. أما ما أنشأته رُفوف القانون — من ترتيب المحتوى وفهرسته، وصيغ النصوص السارية، وبطاقات التعديل، وربط المواد والإحالة إلى بعضها، وعرض وتنسيق وترتيب السوابق القضائية وفق تصانيف وملخصات وطريقة عرض من إنشاءنا، والمعجم، وواجهة الموقع وتصميمه وشعاره وعلامته التجارية — فمحمي لصالح رُفوف القانون، ولا يجوز استعماله أو نسخه أو توزيعه إلا بإذن مكتوب.»

  - `https://bawadir.io/en/terms` (HTTP 200، 23,919 bytes، Effective 29 August 2026) — البند 8 Acceptable use:

    > «You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.»

## Findings

1. **Robots متسامح:** كل مسارات momah.gov.sa المستخدمة مسموحة (`User-agent: *` بلا Disallow مطابق)، بلا `Crawl-delay`. لا يوجد مسار مستخدم محظور.
2. **الشروط صامتة/غامضة:** صفحة «سياسة الاستخدام/شروط الاستخدام» لا تمنع الحصد الآلي صراحةً، ولا تمنح ترخيصًا صريحًا لإعادة نشر PDFs/HTML. سياسة البيانات المفتوحة تشترط الإسناد وعدم التحريف وعدم الإيحاء بالصفة الرسمية للبيانات المفتوحة فقط.
3. **السلوك المباشر متحفظ:** HTML عام فقط عبر البروفايل الرسمي (regulations/announcements) وحتى صفحتين داخليتين مكتشفتين (`?pageNumber=1` و`/ar/news`)؛ لا SharePoint `_api` ولا `_next/data` ولا Strapi ولا search proxies؛ `?_format=json` أعاد WAF «Request Rejected» 245 بايت و`/jsonapi` أعاد 301، وكلاهما غير مستخدم.
4. **TLS وUser-Agent:** momah يتحقق TLS بنجاح حاليًا (`ssl_verify_result=0`) ولا يحتاج `-k`، لكن `common.fetch_page` يحتفظ بـ `insecure_fallback=True` الذي يسقط تلقائيًا إلى `curl -k` عند أي خطأ شهادة. `common.UA` متصفح Chrome 122 مزيف غير وصفي ولا يذكر t3meem.
5. **لا فحص برمجي لـ robots/Crawl-delay:** `common.fetch_page` و`inspect_websites.py` لا يقرآن `robots.txt`؛ السماح الحالي متوافق صدفةً. لا يوجد `Crawl-delay` لتطبيقه أصلًا.
6. **الوتيرة مهذبة:** نحو 4 طلبات HTML لكل دورة فحص لـ momah (مصدرا البروفايل + صفحتان مكتشفتان)، كاش 900 ثانية، `retries=1`، timeout 20-35 ثانية، 12 خيطًا على مستوى جميع الجهات مع طلب متسلسل لكل جهة، و`EXCLUDE_EXT` يمنع تنزيل PDFs تلقائيًا. لا تجاوز TLS/WAF/CAPTCHA/login/paywall.
7. **لا إعادة استضافة حالية:** الأرشيف يحتوي 0 عنصر لـ momah، لذا لا توجد حاليًا إعادة نشر علنية لملفات PDF أو لقطات HTML. أي إضافة مستقبلية يجب أن تحمل `source` الرسمي وإسناد «وزارة البلديات والإسكان» وعدم الإيحاء بالصفة الرسمية، والأفضل الاكتفاء بالرابط/مقتطف أو طلب إذن كتابي قبل إعادة الاستضافة الكاملة (حذر حقوق نشر بسبب غموض الشروط).
8. **GLOBAL/SHARED — rufof.com:** `watch_indexes.py` (يُشغّله `monitor.py`) يجلب فهرس rufof لـ momah (204 عناصر في `watch_state`، والطلب الحي 200 HTML 235,696 بايت) رغم أن البند 6 من شروط رفوف يمنع سحب المحتوى آليًا وإعادة نشره/بيعه صراحةً. robots يسمح بالمسار. تُسجَّل كمخالفة مشتركة ولا تُستخدم وحدها لتحديد حكم momah لوجود مكشطة رسمية مباشرة.
9. **GLOBAL/SHARED — bawadir.io:** `bawadir_probe.py` يسحب bawadir.io لكل الجهات ومنها `momrah` (56 عنصرًا في `_data/bawadir_window.json`؛ صفحة momrah الحية 200 HTML 86,741 بايت بـ50 مقالة وصفحتين) رغم أن البند 8(b) يمنع scrape/crawl/automated means والبند 8(a) يمنع النسخ/إعادة التوزيع خارج الاستخدام الداخلي. robots يسمح بالمسار. تُسجَّل كمخالفة مشتركة ولا تُستخدم وحدها لتحديد حكم momah.
10. **`coverage_audit.py`:** لا يجلب momah.gov.sa؛ يعتمد على الحالة واللقطات المحفوظة فقط.

## Verdict

**conditional** — لا يوجد خرق robots ولا منع صريح للحصد الآلي في شروط momah، والسلوك المباشر خفيف وعلى صفحات HTML رسمية فقط، والأرشيف لا يعيد استضافة أي ملف momah حاليًا. لكن المخاطر قائمة وقابلة للإدارة: User-Agent مزيف، عدم تطبيق robots/Crawl-delay برمجيًا، سقوط TLS `-k` التلقائي، غموض الشروط تجاه إعادة النشر (حذر حقوق نشر مستقبلي)، إضافةً إلى خرقين GLOBAL/SHARED لشروط rufof.com وbawadir.io من سكربتات المجمّعات المشتركة (لا تحدد حكم momah لوجود مكشطة رسمية مباشرة).

## Required changes / Mitigations

**تغييرات وقائية (مُوصى بها):**
- استبدال `common.UA` (Chrome 122) بوكيل وصفي مثل `t3meem-archive/1.0 (+contact)` وعدم انتحال متصفح، وعدم إضافة ترويسة UA خاصة تخفي الهوية.
- إضافة فحص برمجي لـ `robots.txt` في `common.fetch_page` يطبّق RFC 9309 longest-match و`Crawl-delay` قبل الجلب، مع تسجيل/تخطي أي مسار محظور ومراقبة `robots.txt` دوريًا.
- تقييد `insecure_fallback` في `common.py` وتسجيل سبب أي استخدام لـ `curl -k` لكل مضيف؛ والإبقاء على تحقق TLS مفعّلًا لـ momah (ناجح حاليًا).
- الإبقاء على الحجم المنخفض والكاش (900s) و`retries=1` وعدم تنزيل PDFs آليًا أثناء الفحص، وعدم إضافة SharePoint `_api`/`_next/data`/Strapi/search proxies أو تجاوز WAF/CAPTCHA/login.
- عند إضافة أي سند momah مستقبلًا: حفظ `source` الرسمي ورابط الصفحة/PDF وإسناد «وزارة البلديات والإسكان»، وعدم الإيحاء بأن t3meem جهة رسمية أو أن النشر مصرّح به؛ والاكتفاء بالرابط/مقتطف قصير أو الحصول على إذن كتابي مسبق قبل إعادة استضافة PDF/HTML كامل.
- الالتزام بشروط البيانات المفتوحة عند استخدام ملفات `/ar/open-data`: رابط المصدر، عدم التحريف، عدم الاستخدام السياسي/غير النظامي، وعدم الإيحاء بالصفة الرسمية.
- عدم توسيع الفهرسة إلى زحف شامل لصفحات `/ar/regulations` (21) و`/ar/announcements` (3) وكل PDFs دون حاجة.
- **GLOBAL/SHARED:** إيقاف سحب `rufof.com` في `watch_indexes.py` أو الحصول على إذن كتابي، التزامًا بالبند 6 من شروطه (مع مراعاة حظر rufof لبعض بوتات الذكاء الاصطناعي).
- **GLOBAL/SHARED:** إيقاف `bawadir_probe.py` أو الحصول على إذن خطي من bawadir.io، وعدم نسخ/إعادة توزيع محتواه خارج الاستخدام الداخلي التزامًا بالبند 8(a)-(c).

**لا توجد تغييرات إلزامية على المكشطة الرسمية المباشرة لـ momah بموجب robots/الشروط الحالية؛** البنود أعلاه إجراءات وقائية ومشتركة.

## Evidence quotes

```text
# https://momah.gov.sa/robots.txt (HTTP 200, text/plain, 2047 bytes, last-modified Mon, 07 Dec 2026 13:04:42 GMT)
User-agent: *
# CSS, JS, Images
Allow: /core/*.css$
Allow: /core/*.css?
...
# Paths (clean URLs)
Disallow: /admin/
Disallow: /comment/reply/
Disallow: /filter/tips
Disallow: /node/add/
Disallow: /search/
...
Sitemap: https://momah.gov.sa/sitemap.xml

(no Disallow on /ar/regulations, /ar/announcements, /ar/news, /sites/default/files/*.pdf; no Crawl-delay)
```

```text
# https://momah.gov.sa/ar/node/14820 (HTTP 200, 142,211 bytes, last updated 09/09/2026 - 12:56)
إن ميثاق شروط الاستخدام وعدم المسؤولية هذا يحتوي من جهة على التزامات الموقع تجاه زوارها ومسؤوليات هؤلاء الزوار تجاه الموقع من الجهة الأخرى ... 4. شروط الاستخدام: يجب على مستخدم البوابة الاطلاع على الشروط والاحكام الواجب اتباعها اثناء استخدام هذه البوابة.
```

```text
# https://momah.gov.sa/en/node/14820 (HTTP 200, 133,378 bytes)
4. Terms of Use Users must review and adhere to the terms and conditions set for using this portal.
```

```text
# https://momah.gov.sa/ar/node/3445 (HTTP 200, 141,778 bytes, last updated 27/09/2026)
تتيح الوزارة لمستخدمي البوابة الاطلاع على البيانات المفتوحة، كما أن لهم الحق في استخدام هذه البيانات على مسؤوليتهم الشخصية، وهذا الحق مكفول لكافة المستفيدين كما أنها تقدم مجانًا. ...
تجب الإشارة إلى مصدر المعلومات التي تم إعادة استخدامها عن طريق وضع رابط البوابة الإلكترونية الخاصة بوزارة البلديات والإسكان للمحافظة على الملكية الفكرية للبيانات ومصداقيتها وصحة مصدرها. ...
يجب على المستخدم عدم تحريف البيانات المفتوحة والمنشورة على البوابة الإلكترونية الخاصة بوزارة البلديات والإسكان ...
لا يحق استخدام البيانات بطريقة توحي بأن المستخدم هو جهة رسمية، أو بأنه قد تم التصريح له بنشر تلك البيانات بشكل خاص.
```

```text
# https://momah.gov.sa/ar/node/50 (HTTP 200, 156,136 bytes)
يتم تخزين بياناتك الشخصية بشكل آمن وذلك في خوادم الوزارة داخل المملكة أو مراكز بيانات تابعة للحكومة، ويتم الاحتفظ بالبيانات الشخصية للفترة الزمنية اللازمة بحسب نوع البيانات والغرض منها والمتطلبات النظامية، وسنقوم بعد ذلك بالتخلص من هذه البيانات بطريقة آمنة لايمكن من خلالها الاطلاع عليها أو استعادتها مرة أخرى.
```

```text
# https://momah.gov.sa/sites/default/files/2026-08/...v3%2009.01.25.pdf
HTTP 200 application/pdf 9,400,196 bytes, starts with %PDF-1.7, ssl_verify_result=0 (no -k)
```

```text
# https://momah.gov.sa/ar/regulations?_format=json (with Accept: application/json)
HTTP 200 text/html 245 bytes:
<html><head><title>Request Rejected</title></head><body>The requested URL was rejected. Please consult with your administrator.<br><br>Your support ID is: 385594654168938075<br><br><a href='javascript:history.back();'>[Go Back]</a></body></html>
```

```text
# https://rufof.com/الشروط-والأحكام (HTTP 200, 97,877 bytes, last updated October 2026)
6. ما لا يجوز — يلتزم المستخدم بعدم: سحب المحتوى آليًا (Scraping) أو نسخه بالجملة بأي وسيلة، أو إعادة نشره أو بيعه، أو بناء خدمة منافسة عليه، أو استعماله في تدريب نماذج الذكاء الاصطناعي.
7. الملكية الفكرية — نصوص الأنظمة واللوائح والتعاميم والأحكام القضائية وثائق رسمية غير محمية. أما ما أنشأته رُفوف القانون — من ترتيب المحتوى وفهرسته، وصيغ النصوص السارية، وبطاقات التعديل، وربط المواد والإحالة إلى بعضها، وعرض وتنسيق وترتيب السوابق القضائية وفق تصانيف وملخصات وطريقة عرض من إنشاءنا، والمعجم، وواجهة الموقع وتصميمه وشعاره وعلامته التجارية — فمحمي لصالح رُفوف القانون، ولا يجوز استعماله أو نسخه أو توزيعه إلا بإذن مكتوب.
```

```text
# https://rufof.com/التعاميم/الجهات/وزارة البلديات والإسكان (HTTP 308 -> 200, 235,696 bytes)
idx-agency: 204 items (watch_state.rufof.momah: count=204, keys=203, checked=2026-12-22)
```

```text
# https://bawadir.io/robots.txt (HTTP 200, text/plain; charset=utf-8, 4099 bytes)
User-agent: *
Allow: /
Disallow: /api/
Disallow: /en/signin
...
Disallow: /en/browse?
Disallow: /*?*partial=
Disallow: /*?*count=
```

```text
# https://bawadir.io/en/terms (HTTP 200, 23,919 bytes, Effective 29 August 2026)
8. Acceptable use — You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.
```

```text
# https://bawadir.io/en/regulators/momrah?from=2026-09-21&to=2026-12-22&sort=newest
HTTP 200 HTML 86,741 bytes; 50 articles on page 1 of 2; _data/bawadir_window.json has 56 items with regulator=momrah
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id momah
```
