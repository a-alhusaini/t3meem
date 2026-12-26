# ToS & robots audit — dga (هيئة الحكومة الرقمية)

- **id:** `dga`
- **authority:** هيئة الحكومة الرقمية
- **listing:** https://dga.gov.sa/
- **audited:** 2026-12-26
- **verdict:** **conditional** (robots.txt يسمح بكل المسارات المستخدمة ولا يوجد منع صريح للحصد/الزحف، لكن «الشروط والأحكام» تمنع صريحًا النسخ/الاستنساخ/إعادة الطبع/التحميل/النشر/التوزيع/العرض العلني/التعديل/إنشاء أعمال مشتقة للجمهور أو لأغراض تجارية دون موافقة خطية مسبقة، مع UA متصفح مزيف وغياب فحص robots/Crawl-delay برمجيًا وخطر إعادة نشر PDF/HTML مستقبلًا؛ لا توجد حاليًا أي إعادة استضافة لمحتوى dga.gov.sa)

## Approach

راجعنا `_data/fetch_profiles/dga.json`، `docs/fetch/dga.md`، مدخل `dga` في `_data/authorities.json`، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، `_data/feeds.json`، `_data/authority_probe.json`، `_data/inspection_state.json`، `_data/coverage.json`، `_data/sweep_log.json`، `_data/circulars.json`، `_data/manual_items.json`، ولقطات المجمّعات `_data/bawadir_window.json` و`_data/arbiter_items.json` و`_data/watch_state.json`. وفُحصت السكربتات: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، و`probe_authorities.py`، إضافة إلى `bawadir_probe.py`/`harvest_arbiter.py`/`watch_indexes.py` للتحقق من عدم ورود dga فيها. جرى الفحص الحي عبر `curl` وPython بـ `common.UA` (Chrome/122) وبدون `-k`. لم يُعدَّل أي سكربت أو بروفايل.

**جرد الروابط والـendpoints الحية للموقع:**

- **`_data/fetch_profiles/dga.json` → `fetch_urls` (4 مصادر):**
  - `https://dga.gov.sa/ar/regulatory_framework` — `section`، HTTP 200 `text/html`، 152,316 bytes في `verify_site_profile --live` (28,719 bytes مضغوطًا عبر curl)، 158 رابطًا مستخرجًا و31 مرشحًا و33 إشارة كلمات مفتاحية، 23 وثيقة تنظيمية + PDF الإطار التنظيمي.
  - `https://dga.gov.sa/ar/news` — `listing`، HTTP 200 `text/html`، 95,322 bytes في `verify` (18,459 bytes مضغوطًا)، 12 بطاقة لكل صفحة؛ الترقيم موثق في البروفايل عبر `?page=0..22` و`?page=22` أعاد HTTP 200.
  - `https://dga.gov.sa/rss.xml` — `rss`، يحوّل 301 إلى `https://dga.gov.sa/ar/rss.xml`، HTTP 200 `application/rss+xml`، 23,860 bytes، 10 عناصر فقط؛ `/ar/rss.xml` و`/en/rss.xml` (5,411 bytes) يعيدان 200.
  - `https://dga.gov.sa/sitemap.xml` — `sitemap`، HTTP 200 `application/xml`، 546 bytes، فهرس `sitemapindex` يشير إلى `?page=1` (2000 رابط، 722,889 bytes) و`?page=2` (106 روابط، 3,998 bytes) وكلاهما 200.
- **`discovered.circular_urls` (روابط مكتشفة/موثقة، لا يجلبها السكربت آليًا):**
  - `https://dga.gov.sa/ar/news/issuance-circular-regulating-new-platforms` — HTTP 200، 18,024 bytes (خبر تعميم تنظيم المنصّات الجديدة).
  - `https://dga.gov.sa/ar/regulatory-documents/cloud-computing-controls-government-agencies` — HTTP 200، 24,645 bytes.
  - `https://dga.gov.sa/ar/regulatory-documents/guideline-digital-project-management` — HTTP 200، 25,185 bytes.
  - ملفا PDF: `.../sites/default/files/2026-07/ضوابط الحوسبة السحابية للجهات الحكومية - V1.0.pdf` (GET 206 نطاق 2048 bytes `application/pdf` يبدأ `%PDF-1.5`؛ HEAD 403 من Cloudflare) و`.../sites/default/files/2023-08/الإطار التنظيمي لأعمال الحكومة الرقمية – V2.0_1.pdf`.
- **`discovered.feeds`:** `/rss.xml`، `/ar/rss.xml`، `/en/rss.xml`؛ `_data/feeds.json` **لا يحوي** أي خلاصة dga.
- **`_data/authorities.json`:** `dga` بطريقة `manual` ورابط `https://dga.gov.sa/` (يحوّل 301 إلى `/ar`، HTTP 200، 17,230 bytes مضغوطًا) تجلبه `probe_authorities.py`؛ `inspect_websites.py` يجلب مصادر البروفايل الأربعة (وحالة 2026-12-22 القديمة تحمل `/ar/DGA-Regulatory` و`/ar/studies/regulatory` كروابط مكتشفة، وكلاهما 200). `coverage_audit.py` يعامل `auth:dga` كفحص يدوي بلا طلب شبكي؛ `monitor.py` يشغّل `inspect_websites.py` دوريًا.
- **غير مستخدم:** لا SharePoint `_api` ولا Next.js `_next/data` ولا Strapi ولا search proxy ولا JSON:API في البروفايل أو السكربتات؛ البروفايل يذكر أن `/jsonapi` يعيد 404 HTML و`?_format=json` يعيد 406، والبحث الداخلي `/search/node?keys=...` ممنوع في robots.txt ولا يستدعيه أي fetch_url. المضيف الوحيد المستخدم هو `dga.gov.sa` (و`www.dga.gov.sa` مجرد تحويل 301 إليه). المسار الممنوع الوحيد المذكور في الملاحظات اليدوية هو `/search/node?keys=...` ويجب إبقاؤه غير مستخدم آليًا.
- **المجمّعات:** لا يظهر `dga` في `_data/bawadir_window.json` (45 جهة في اللقطة، لا regulator=dga ولا مصدر dga.gov.sa)، ولا في `_data/arbiter_items.json`، ولا في `_data/watch_state.json` (rufof يغطي sama/ia/moj/momah/hrsd)، وليس له `bawadir_id`؛ لذلك لا يوجد مكوّن مجمّع لهذه الجهة.
- **الأرشيف:** `_data/circulars.json` (50 عنصرًا) و`_data/manual_items.json` (29 عنصرًا) لا يحويان أي عنصر/ملف مصدره `dga.gov.sa` أو يخص «هيئة الحكومة الرقمية»؛ `_data/coverage.json` يسجل `auth:dga` فحصًا يدويًا 2026-12-21 «لا تعاميم داخل النافذة».

## Robots.txt

- **`https://dga.gov.sa/robots.txt` → HTTP 200 `text/plain`، 663 bytes بـ `common.UA` (وتنويع كاش 688 bytes):**

```text
User-agent: *
Sitemap: https://dga.gov.sa/sitemap.xml
Allow: /core/*.css$ ... /profiles/*.png
Disallow: /core/
Disallow: /profiles/
Disallow: /README.txt
Disallow: /web.config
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
Disallow: /taxonomy/
Disallow: /taxonomy
Disallow: /taxonomy/*
Disallow: /search/*
Disallow: /search/node?*
Disallow: /search/node?keys
Disallow: /search/node?keys*
Disallow: /search/node?keys/*
```

(بعض استجابات كاش Cloudflare تضيف Disallow لـ `/composer/...` و`/modules/README.txt` و`/themes/README.txt`؛ كلها بنفس النتيجة للمسارات المستخدمة. لا يوجد `Crawl-delay`.)

- **`https://www.dga.gov.sa/robots.txt` → 301 إلى `https://dga.gov.sa/robots.txt` بنفس المحتوى.**
- **تقييم RFC 9309 longest-match:** `User-agent: *` ينطبق على `common.UA` (Chrome/122) ولأي UA آخر. لا توجد قاعدة `Allow: /` عامة؛ لكن غياب Disallow المطابق يعني السماح. قواعد `Allow` للملفات تحت `/core/` و`/profiles/` فقط. المسارات المستخدمة فعليًا: `/`، `/ar`، `/ar/regulatory_framework`، `/ar/news` (و`?page=N`؛ الاستعلام لا يؤثر على المطابقة)، `/rss.xml`، `/ar/rss.xml`، `/en/rss.xml`، `/sitemap.xml` (و`?page=1/2`)، `/ar/news/<slug>`، `/ar/regulatory-documents/<slug>`، `/ar/DGA-Regulatory`، `/ar/studies/regulatory`، `/ar/regulations`، وملفات `/sites/default/files/...pdf` — لا شيء منها يبدأ بـ `/core/` أو `/profiles/` أو `/admin/` أو `/search/` أو `/user/` أو `/taxonomy/` أو يطابق أي Disallow، لذا **جميعها مسموحة**.
- **`/search/` ممنوع:** ذكره البروفايل ضمن ملاحظات فحص يدوي فقط (`/search/node?keys=تعميم`)؛ لا يستدعيه أي `fetch_urls` أو سكربت. يجب عدم استخدامه آليًا والاكتفاء بالمسارات العامة المسموحة.
- **TLS:** جميع طلبات `dga.gov.sa` تحققت بشهادة صالحة (`ssl_verify_result=0`، `tls_insecure=false` في `verify_site_profile.py --live`) دون `-k`. `common.fetch_page` لديه `insecure_fallback=True` عام لكنه لم يُستخدم هنا.
- **لا 403/404/unreachable لـ robots.txt.**

## Terms of Service

الشروط الفعلية موجودة في تذييل الصفحة الرئيسية (وصفحات السياسات المرتبطة):

- **`https://dga.gov.sa/ar/terms_and_conditions`** — HTTP 200، `text/html`، 20,706 bytes، العنوان «الشروط والأحكام | هيئة الحكومة الرقمية»، نُشرت 25/10/2022، آخر تحديث 26/11/2026.
- **`https://dga.gov.sa/en/terms_and_conditions`** — HTTP 200، 18,900 bytes، DGA Terms and Conditions، آخر تحديث 26/11/2026.
- **`https://dga.gov.sa/ar/privacy_policy`** — HTTP 200، 20,321 bytes، آخر تحديث 27/11/2025؛ سياسة خصوصية للبيانات الشخصية وتذكر مراقبة الوصول غير المشروع/التغيير دون إذن.
- **`https://dga.gov.sa/ar/safe-use-policy`** — HTTP 200، 16,767 bytes، آخر تحديث 05/01/2025؛ تؤكد الاستخدام الشخصي والخضوع للشروط.
- **`https://dga.gov.sa/ar/e-participation/open-data`** — HTTP 200، 20,200 bytes، آخر تحديث 07/12/2026؛ تتعلق بإعادة استخدام «البيانات المفتوحة» المنشورة عبر البوابة الوطنية للبيانات المفتوحة «مع مراعاة متطلبات الرخصة القانونية»، وليست ترخيصًا صريحًا لوثائق/أخبار الموقع.
- **`https://dga.gov.sa/ar/information-policy`** — HTTP 200، حق الحصول على المعلومة (ليس صفحة شروط).
- **الصفحات المرشحة من الفحص المسبق:** `open-data`، `Digital-government-policies`، `controls-and-standards-overview`، `WE-indicators`، `E-Participation-Controls`، `Platform-Security-Policy`، `digital-accessibility-policy` كلها HTTP 200 لكنها صفحات محتوى/سياسات تنظيمية وليست «شروط استخدام»؛ `od.data.gov.sa/Data/ar/organization/digital-government-authority` يحوّل 302 إلى `https://open.data.gov.sa/` (واجهة SPA ثابتة 1,245 bytes) وليس مضيف جلب في بروفايل dga.
- **حماية robots/الشروط:** ملف `open.data.gov.sa/robots.txt` = `User-agent: * / Allow: / / Sitemap: https://open.data.gov.sa/sitemap.xml` (HTTP 200، 72 bytes)، بينما `od.data.gov.sa/robots.txt` يحوّل 302 إلى جذر `open.data.gov.sa` HTML وليس robots.txt.

**النتائج النصية:**

- **لا يوجد منع صريح للحصد/الزحف/الروبوتات:** بحث آلي عربي/إنجليزي عن `scrap|crawl|robot|bot|automated|data mining|harvest|زحف|حصد|روبوت|آلي|تلقائي|كشف/استخراج البيانات` في نص الشروط العربية والإنجليزية وسياسة الاستخدام الآمن لم يجد سوى كلمة «chatbot» في الشروط الإنجليزية (بخصوص المساعد الرقمي) و«تلقائياً» في سياسة الخصوصية (الخوادم تلتقط IP تلقائيًا). لا يوجد بند يمنع الحصد الآلي بعبارة صريحة.
- **لكن بند حقوق الملكية صريح وقوي (عربي معتمد):** «هذه البوابة تشرف عليها هيئة الحكومة الرقمية، جميع محتويات البوابة من برامج ومعلومات تعد محمية بالكامل طبقاً للأنظمة السعودية لحقوق النشر والعلامات التجارية وحقوق الملكية المختلفة. وجميع حقوق الملكية الفكرية لمحتويات البوابة تعد ملكاً لهيئة الحكومة الرقمية وباستثناء ما يبين خلاف ذلك، لا يجوز لك بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو استنساخ أو إعادة طبع أو تحميل أو الإعلان عن أو نقل أو توزيع أو العرض بصورة علنية أو تحرير أو إنشاء أعمال مشتقة من أي مواد أو محتويات من هذه البوابة للجمهور أو لأغراض تجارية، دون الحصول على الموافقة الخطية المسبقة من إدارة الهيئة. يُمنع منعاً باتاً أي تعديل لأي من محتويات البوابة.»
- **قيود الاستخدام:** «استخدام أي وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح للبوابة. القيام بأي إجراء يفرض حملاً كبيراً على البنية التحتية للبوابة أو القيام بكل ما من شأنه التأثير على سلامة المعلومات في الموقع أو موثوقيتها أو استمرار توفرها.»
- **الروابط إلى البوابة:** «يُمنع نقل أو نسخ أي من محتويات بوابة هيئة الحكومة الرقمية، أو إنشاء أية روابط إلكترونية خاصة بها، أو عرض أي منها في أي إطار، بما لا يتوافق مع هذه الشروط والأحكام.»
- **الاستخدام الشخصي:** افتتاحية الشروط تقول «بوابة هيئة الحكومة الرقمية ... متاحة لاستخدامك الشخصي»، وسياسة الاستخدام الآمن تؤكد «الموقع الإلكتروني متاح لاستخدامك الشخصي، ويخضع دخولك واستخدامك له لبنود وشروط الاستخدام هذه».
- **سياسة الخصوصية:** «تقوم هيئة الحكومة الرقمية ... بمراقبة البيانات و حركتها داخل الموقع ... للكشف عن أي محاولات اختراق أو وصول غير مشروع أو تعدي أو تغيير لمحتويات الموقع دون أذن مسبق أو أي محاولات اضرار به. و تحتفظ الهيئة بالحق في رفع الدعوى و المطالبة القانونية لأي متسبب...» — لا تحظر الحصد الآلي صراحة.
- **البيانات المفتوحة:** صفحة `/ar/e-participation/open-data` تقول «يُقصد بالبيانات المفتوحة تلك التي يُمكن لأي فرد استخدامها بحرية، ودون قيود تقنية أو مالية أو قانونية، وأيضًا إعادة استخدامها ونشرها، مع مراعاة متطلبات الرخصة القانونية التي تم نشر هذه البيانات بموجبها من خلال البوابة الوطنية للبيانات المفتوحة ... وتنطبق أحكام هذه السياسة على جميع البيانات والمعلومات العامة "غير المحمية" (البيانات المفتوحة) التي تنتجها هيئة الحكومة الرقمية.» هذا يتعلق بالبيانات المفتوحة المنشورة عبر بوابة البيانات المفتوحة، ولا يمنح ترخيصًا صريحًا لإعادة نشر وثائق/أخبار البوابة.
- **لا توجد شروط API أو شروط بيانات مفتوحة خاصة بالبروفايل**؛ البروفايل لا يستخدم أي API.

## Findings

1. **Robots متسامح:** `robots.txt` على `dga.gov.sa` يعيد HTTP 200 ويسمح بكل المسارات المستخدمة فعليًا، بلا `Crawl-delay`؛ `www.dga.gov.sa/robots.txt` يحوّل إليه. المسار `/search/` وما تحته ممنوع ولا يستخدمه أي سكربت. لا يوجد أي مسار Disallowed قيد الاستخدام.
2. **شروط صريحة لحقوق النشر:** «الشروط والأحكام» تمنع النسخ/الاستنساخ/إعادة الطبع/التحميل/النشر/التوزيع/العرض العلني/التعديل/إنشاء أعمال مشتقة للجمهور أو لأغراض تجارية دون موافقة خطية مسبقة، وتقصر الاستخدام على الاستخدام الشخصي وتشترط عدم الإضرار بالتشغيل/البنية التحتية. لا يوجد منع صريح للحصد الآلي، لكن إعادة نشر PDF/HTML الخاص بالهيئة علنًا أو تعديله أو استخدامه تجاريًا قد تخالف البند مباشرة.
3. **السلوك:** `common.UA` متصفح Chrome/122 مزيف وغير وصفي ولا يعرّف t3meem؛ لا يوجد UA مخصص في البروفايل. `common.fetch_page` لا يفحص `robots.txt`/`Crawl-delay` برمجيًا رغم أن النتيجة الحالية مسموحة. `insecure_fallback=True` يسقط تلقائيًا إلى `curl -k` عند أخطاء شهادة (لم يُستخدم مع dga؛ TLS متحقق). لا يوجد تجاوز WAF/CAPTCHA/تسجيل دخول/paywall ولا ترويسات خفية؛ الترويسات `Accept-Language` و`Upgrade-Insecure-Requests` فقط. الوتيرة منخفضة: 4 مصادر لكل فحص، كاش 900s، `retries=1`، timeout 20–30s، 12 خيطًا على مستوى الجهات مع معالجة متسلسلة لكل جهة، ولا تنزيل آلي لـPDF.
4. **لا إعادة استضافة حالية:** الأرشيف (`circulars.json` و`manual_items.json`) لا يحوي أي عنصر/ملف مصدره `dga.gov.sa`؛ وبالتالي لا توجد إعادة نشر حالية لمحتوى الهيئة ولا عنصر يحتاج إسنادًا بعد. يجب عند إضافة أي عنصر مستقبلي ربط المصدر الرسمي وإسناد «هيئة الحكومة الرقمية» وعدم إعادة استضافة PDF/HTML كامل دون إذن كتابي.
5. **لا واجهات داخلية/غير موثقة ولا خلاصات dga في feeds.json:** `_data/feeds.json` بلا dga؛ البروفايل لا يستخدم JSON:API أو `_next/data` أو Strapi أو SharePoint `_api` أو search proxy؛ sitemap.xml لا يفصل التعاميم ولا يقرأ `inspect_websites.py` عناصر `<url><loc>` (محلل feed يبحث عن item/entry).
6. **لا مجمّعات:** dga غير موجود في لقطات bawadir (45 جهة) أو arbiter أو rufof ولا يحمل `bawadir_id`، فلا توجد مخالفة مجمّع مشتركة تنطبق عليه.
7. **التحقق الحي:** `verify_site_profile.py --repo . --id dga --live` انتهى بالرمز 0: `[OK ] dga (هيئة الحكومة الرقمية) | http=200 bytes=152315 candidates=31 kw=33`؛ المصادر الأربعة كلها HTTP 200 و`tls_insecure=false`.

## Verdict

**conditional** — لا تعارض مع `robots.txt` (كل المسارات المستخدمة مسموحة، بلا `Crawl-delay`؛ `/search/` الممنوع غير مستخدم) ولا منع صريح للحصد/الزحف/الروبوتات في «الشروط والأحكام»، والوتيرة منخفضة، ولا توجد حاليًا إعادة استضافة لملفات/صفحات `dga.gov.sa`. لكن المخاطر متوسطة وقابلة للإدارة: بند حقوق الملكية يمنع صراحة النسخ/التحميل/النشر/التوزيع/العرض العلني/التعديل/إنشاء أعمال مشتقة للجمهور أو لأغراض تجارية دون موافقة خطية مسبقة، والشروط تصف البوابة بأنها للاستخدام الشخصي؛ وUA متصفح مزيف؛ وغياب فحص robots/Crawl-delay برمجيًا؛ وسقوط TLS عام إلى `curl -k` (غير مستخدم هنا)؛ وملاحظات البروفايل تذكر مسار بحث ممنوع في robots. لا يوجد سبب لـ`noncompliant` لأن لا مسار Disallowed قيد الاستخدام، ولا منع صريح للحصد الآلي، ولا إعادة نشر حالية لمحتوى الهيئة.

## Required changes / Mitigations

**تغييرات مطلوبة/موصى بها:**

- استبدال `common.UA` (Chrome/122) بوكيل وصفي مثل `t3meem-archive/1.0 (+contact/URL)` وعدم انتحال متصفح.
- إضافة فحص `robots.txt` وفق RFC 9309 (مطابقة UA + longest-match، ومعالجة 4xx كافتراضي سماح موثق) واحترام `Crawl-delay` قبل الطلبات في `common.fetch_page`، واستخدامه في `inspect_websites.py` و`verify_site_profile.py` و`probe_authorities.py`؛ والامتناع عن أي طلب لمسار `/search/` الممنوع.
- جعل `insecure_fallback` صريحًا ومسجلًا لكل مضيف أو تعطيله افتراضيًا بدل `curl -k` الصامت؛ `dga.gov.sa` يعمل بشهادة صالحة.
- عدم إعادة نشر PDF/HTML الكامل من `dga.gov.sa` علنًا أو تعديله أو استخدامه تجاريًا دون موافقة خطية مسبقة من إدارة الهيئة؛ الاكتفاء بالبيانات الوصفية/مقتطف قصير عند الحاجة مع رابط المصدر الرسمي وإسناد «هيئة الحكومة الرقمية» وعدم الإطارات (framing) أو الإيحاء برعاية/ارتباط غير مصرح به.
- الاكتفاء بالمسارات العامة المسموحة في robots وعدم استدعاء `/search/` أو واجهات غير موثقة؛ وعدم الاعتماد على صفحة البيانات المفتوحة كترخيص لإعادة نشر الوثائق/الأخبار إلا بعد تأكيد الرخصة من الهيئة.
- مراجعة «الشروط والأحكام» (آخر تحديث 26/11/2026) وسياسة الخصوصية وسياسة الاستخدام الآمن دوريًا لرصد أي تحديث يضيف قيدًا على الحصد الآلي أو إعادة النشر.

**تخفيفات حالية:**

- إبقاء الوتيرة منخفضة: 4 مصادر فقط في البروفايل، كاش 900s، `retries=1`، timeout 20–30s، معالجة متسلسلة لكل جهة، وعدم تحميل PDF آليًا أثناء الفحص.
- عدم تجاوز CAPTCHA/تسجيل الدخول/WAF أو استخدام endpoints داخلية؛ الاكتفاء بمسارات GET العامة والترويسات الافتراضية.
- إبقاء الأرشيف خاليًا من إعادة استضافة PDF/HTML الكامل، والاعتماد على الروابط الرسمية والإسناد عند إضافة أي عنصر مستقبلي.
- توثيق أن robots.txt متاح 200 ويسمح بكل المسارات المستخدمة ولا يوجد `Crawl-delay`، وأن `/search/` ممنوع وغير مستخدم.

## Evidence quotes

- **robots.txt (https://dga.gov.sa/robots.txt، HTTP 200، 663 bytes مع common.UA / 688 bytes نسخة كاش):**
  ```text
  User-agent: *
  Sitemap: https://dga.gov.sa/sitemap.xml
  ...
  Disallow: /core/
  Disallow: /profiles/
  Disallow: /search/
  Disallow: /taxonomy/
  Disallow: /search/node?keys*
  ```
  بلا `Crawl-delay`؛ `https://www.dga.gov.sa/robots.txt` → 301 إلى نفس الملف.
- **الشروط والأحكام العربية (https://dga.gov.sa/ar/terms_and_conditions، HTTP 200، 20,706 bytes، آخر تحديث 26/11/2026):**
  > «هذه البوابة تشرف عليها هيئة الحكومة الرقمية، جميع محتويات البوابة من برامج ومعلومات تعد محمية بالكامل طبقاً للأنظمة السعودية لحقوق النشر والعلامات التجارية وحقوق الملكية المختلفة. وجميع حقوق الملكية الفكرية لمحتويات البوابة تعد ملكاً لهيئة الحكومة الرقمية وباستثناء ما يبين خلاف ذلك، لا يجوز لك بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو استنساخ أو إعادة طبع أو تحميل أو الإعلان عن أو نقل أو توزيع أو العرض بصورة علنية أو تحرير أو إنشاء أعمال مشتقة من أي مواد أو محتويات من هذه البوابة للجمهور أو لأغراض تجارية، دون الحصول على الموافقة الخطية المسبقة من إدارة الهيئة. يُمنع منعاً باتاً أي تعديل لأي من محتويات البوابة.»
- **قيود الاستخدام (نفس الصفحة):**
  > «استخدام أي وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح للبوابة. القيام بأي إجراء يفرض حملاً كبيراً على البنية التحتية للبوابة أو القيام بكل ما من شأنه التأثير على سلامة المعلومات في الموقع أو موثوقيتها أو استمرار توفرها.»
- **الروابط إلى البوابة (نفس الصفحة):**
  > «يُمنع نقل أو نسخ أي من محتويات بوابة هيئة الحكومة الرقمية، أو إنشاء أية روابط إلكترونية خاصة بها، أو عرض أي منها في أي إطار، بما لا يتوافق مع هذه الشروط والأحكام.»
- **الشروط الإنجليزية (https://dga.gov.sa/en/terms_and_conditions، HTTP 200، 18,900 bytes):**
  > «You are not entitled to sell, license, rent, modify, copy, reproduce, reprint, upload, advertise, transmit, distribute, edit, create derivative works from any materials or content from this portal to the public or for commercial purposes, or display them publicly without obtaining a prior written approval of the Authority. It is strictly prohibited to modify any of the contents, graphics, and images in this portal as they are protected by copyright and shall not be reproduced or exploited in any way without the prior written consent of the Authority.»
- **سياسة الخصوصية (https://dga.gov.sa/ar/privacy_policy، HTTP 200، 20,321 bytes):**
  > «تقوم الهيئة بمراقبة البيانات و حركتها داخل الموقع و لذلك للكشف عن أي محاولات اختراق أو وصول غير مشروع أو تعدي أو تغيير لمحتويات الموقع دون أذن مسبق أو أي محاولات اضرار به. و تحتفظ الهيئة بالحق في رفع الدعوى و المطالبة القانونية لأي متسبب و ذلك بموجب قانون ( نظام مكافحة جرائم المعلوماتية) و التشريعات الخاصة بالمملكة العربية السعودية»
- **سياسة الاستخدام الآمن (https://dga.gov.sa/ar/safe-use-policy، HTTP 200، 16,767 bytes):**
  > «الموقع الإلكتروني متاح لاستخدامك الشخصي، ويخضع دخولك واستخدامك له لبنود وشروط الاستخدام هذه، وللأنظمة المعمول بها في المملكة ... وأي انتهاك أو تجاوز لهذه السياسة سوف يخضع المخالف للمساءلة من قبل الأطراف المعنية داخل الهيئة.»
- **البيانات المفتوحة (https://dga.gov.sa/ar/e-participation/open-data، HTTP 200، 20,200 bytes):**
  > «يُقصد بالبيانات المفتوحة تلك التي يُمكن لأي فرد استخدامها بحرية، ودون قيود تقنية أو مالية أو قانونية، وأيضًا إعادة استخدامها ونشرها، مع مراعاة متطلبات الرخصة القانونية التي تم نشر هذه البيانات بموجبها من خلال البوابة الوطنية للبيانات المفتوحة. ... وتنطبق أحكام هذه السياسة على جميع البيانات والمعلومات العامة "غير المحمية" (البيانات المفتوحة) التي تنتجها هيئة الحكومة الرقمية.»
- **regulatory_framework (https://dga.gov.sa/ar/regulatory_framework):** HTTP 200 `text/html`، 152,316 bytes في `verify_site_profile --live`؛ 158 رابطًا، 31 مرشحًا، 33 إشارة كلمات مفتاحية.
- **news (https://dga.gov.sa/ar/news):** HTTP 200 `text/html`، 12 بطاقة/صفحة؛ `?page=22` HTTP 200.
- **rss.xml:** يحوّل إلى `https://dga.gov.sa/ar/rss.xml`، HTTP 200 `application/rss+xml` 23,860 bytes، 10 عناصر؛ `/en/rss.xml` 200 `application/rss+xml` 5,411 bytes.
- **sitemap.xml:** HTTP 200 `application/xml`، فهرس من صفحتين `?page=1` (2000 رابط، 722,889 bytes) و`?page=2` (106 روابط، 3,998 bytes)، معلن في robots.txt.
- **PDF (https://dga.gov.sa/sites/default/files/2026-07/...V1.0.pdf):** `%PDF-1.5`، GET نطاق 2048 bytes أعاد HTTP 206 `application/pdf`، HEAD 403 من Cloudflare؛ لا تنزّله السكربتات.
- **od.data.gov.sa/Data/ar/organization/digital-government-authority:** يحوّل 302 إلى `https://open.data.gov.sa/` (HTML 1,245 bytes واجهة SPA)؛ `open.data.gov.sa/robots.txt` = `User-agent: * / Allow: / / Sitemap: https://open.data.gov.sa/sitemap.xml` (HTTP 200، 72 bytes)، و`od.data.gov.sa/robots.txt` يحوّل 302 إلى جذر HTML.

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id dga
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id dga --live
```
