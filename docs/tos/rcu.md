# ToS & robots audit — rcu (الهيئة الملكية لمحافظة العلا)

- **id:** `rcu`
- **authority:** الهيئة الملكية لمحافظة العلا (RCU)
- **listing:** https://www.rcu.gov.sa/
- **audited:** 2026-12-26
- **verdict:** **conditional** (robots يسمح بكل المسارات المستخدمة، لكن سياسة الاستخدام الآمن تحظر «الاستخدام أو النشر أو النسخ غير المصرح به» وتحتفظ بحقوق النشر؛ لا يوجد منع صريح للحصد الآلي، والأرشيف لا يستضيف أي محتوى rcu حاليًا؛ مع UA مزيف/غياب فحص robots برمجيًا/سقوط TLS صامت ومخالفة بوادر مشتركة)

## Approach

راجعنا `_data/fetch_profiles/rcu.json`، `docs/fetch/rcu.md`، مدخل `rcu` في `_data/authorities.json`، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، و`_data/feeds.json` (لا توجد خلاصة RSS/Atom لـ rcu؛ المدخلات فقط hrsd/zatca/misa/hrc/rcrc)، والسكربتات المشتركة: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، `probe_authorities.py`، وفحصنا `bawadir_probe.py`/`harvest_arbiter.py`/`watch_indexes.py` للتأكد من عدم استخدام aggregators أخرى لـ rcu. جرى التحقق الحي في 2026-12-26 بـ `curl` وPython بوكيل تدقيق وصفي `t3meem-tos-audit/1.0` دون `-k` (TLS متحقق: `ssl_verify_result=0` و`tls_insecure=false`). لم يُعدَّل أي سكربت أو بروفايل أو بيانات.

**جرد المصادر والـendpoints الحية (المضيف المباشر الوحيد `www.rcu.gov.sa`):**

- **`_data/fetch_profiles/rcu.json` (`strategy=html-section`، `User-Agent: Mozilla/5.0`):** أربع صفحات HTML:
  - `https://www.rcu.gov.sa/about-rcu/regulatory-pages` — HTTP 200 HTML ~150,348 بايت مفكوكة (32,137 منقولة)، 7 روابط PDF.
  - `https://www.rcu.gov.sa/en/about-rcu/regulatory-pages` — HTTP 200 HTML ~133,693 بايت مفكوكة، 7 روابط PDF (فيها `rcu-statute-english.pdf` و`Tourist-Rights-EN.pdf`؛ ملاحظة البروفايل القديمة «8 PDF» تحتاج تحديثًا).
  - `https://www.rcu.gov.sa/about-rcu/regulatory-pages/alula-masterplans-guidelines` — HTTP 200 HTML ~139,553 بايت مفكوكة، 6 روابط PDF.
  - `https://www.rcu.gov.sa/media-resources/news-press` — HTTP 200 HTML ~298,037 بايت مفكوكة، 22 بطاقة خبر/بيان، 0 PDF.
  - روابط `/getmedia/<guid>/<file>.pdf` المكتشفة/الموثقة (10 في `discovered.circular_urls`)؛ الصفحات الحية تعرض **20 رابط PDF فريدًا** (7 عربي + 7 إنجليزي + 6 مخططات). فحص Range لكل العشرين أعاد HTTP 206 `application/pdf` ورؤوس `%PDF`؛ وعيّنة كاملة `RCU-Regulation-Arabic-1.pdf` أعادت HTTP 200 `application/pdf` (1,718,187 بايت داخليًا). **لا يجلب أي سكربت هذه الملفات آليًا** (`EXCLUDE_EXT` يمنع `.pdf` في `inspect_websites.py`؛ `verify_site_profile.py` يجلب `fetch_urls` فقط).
- **`_data/authorities.json` (`id=rcu`، `method=manual`، `bawadir_id=rcu`):** `listing=https://www.rcu.gov.sa/` — HTTP 200 HTML ~351–352KB. `inspect_websites.py` يجلب الجذر + صفحتين مكتشفتين (`/about-rcu/regulatory-pages` و`/media-resources/news-press`) وفق `_data/inspection_state.json` (3 صفحات، `tls_insecure=false`)؛ `probe_authorities.py` يجلب الجذر فقط (HTTP 200، 352,542 بايت، capability=`page-no-circ`)؛ `verify_site_profile.py --live` يجلب مصادر البروفايل الأربعة (proven=true)؛ `monitor.py` يشغّل `inspect_websites.py`؛ `coverage_audit.py` لا يجري طلب HTTP لـ rcu (يقرأ `sweep_log.json`/`coverage.json`).
- **`sitemap.xml`:** `https://www.rcu.gov.sa/sitemap.xml` → HTTP 200 `application/xml` 19,986 بايت، 605 `<loc>` صفحات HTML فقط (0 `getmedia`، 0 `.pdf`)، معلن في robots وغير مستخدم في البروفايل/السكربتات ولا يسرد صفحات شروط استخدام.
- **لا RSS/Atom ولا JSON API ولا SharePoint `_api` ولا Next.js `_next/data` ولا Strapi ولا search proxy:** `/rss`، `/feed`، `/rss.xml`، `/en/rss`، `/ar/rss`، `/search`، `/api/search`، `/api/circulars`، `/umbraco/api`، `/_api/web`، `/_next/data` كلها HTTP 404 (فحص حي 2026-12-26).
- **مكوّن مشترك وحيد (GLOBAL/SHARED):** `bawadir.io` عبر `bawadir_probe.py` (`/en/regulators` ثم `/en/regulators/rcu?from=2026-09-21&to=2026-12-22&sort=newest`، و`/en/terms` للتدقيق). rcu موجود في كتالوج 78 جهة وفي صفحة الجهة الحية (HTTP 200، 6,437 بايت، `data-pages="1"`، **0 مقالات داخل النافذة**)، و`_data/bawadir_window.json` (1,478 عنصرًا) لا يحوي أي عنصر `regulator=rcu`، لكن `_data/sweep_log.json → authorities.rcu` و`_data/coverage.json → auth:rcu` يعتمدان على «فُحص عبر لقطة بوادر (78 جهة): لا إصدارات لهذه الجهة داخل النافذة». لا تُستخدم `law.arbiter.sa` ولا `rufof.com` لـ rcu (0 ذكر في `arbiter_items.json`/`watch_state.json`/`feeds.json`؛ `watch_indexes.py` يغطي خمس جهات فقط).

## Robots.txt

`https://www.rcu.gov.sa/robots.txt` → HTTP/2 **200** `text/plain`، **120 بايت**، `Last-Modified: Fri, 25 Dec 2026 18:25:13 GMT` (عبر Cloudflare):

```text
User-agent: *
Disallow: /admin/
Disallow: /login/
Disallow: /checkout/
Sitemap: https://www.rcu.gov.sa/sitemap.xml
```

- **لا يوجد `Crawl-delay`.**
- وفق **RFC 9309 longest-match**، فإن `common.UA` (Chrome/122 المزيف) و`User-Agent: Mozilla/5.0` في البروفايل ووكيل التدقيق الوصفي `t3meem-tos-audit/1.0` لا تطابق أي مجموعة UA محددة فتخضع جميعها لمجموعة `User-agent: *`. لا توجد قاعدة `Allow` صريحة، لكن غياب أي `Disallow` مطابق يعني السماح ضمنيًا؛ والقواعد الوحيدة هي `Disallow: /admin/` و`/login/` و`/checkout/`.
- **كل المسارات المستخدمة** — `/`، `/about-rcu/regulatory-pages`، `/en/about-rcu/regulatory-pages`، `/about-rcu/regulatory-pages/alula-masterplans-guidelines`، `/media-resources/news-press`، و`/getmedia/*.pdf` — لا تبدأ بأي من البادئات المحظورة، فهي **Allowed** ولا يوجد أي مسار Disallowed مستخدم.
- `robots.txt` أعاد نفس النص لوكيل `common.UA` (HTTP 200، 120 بايت). `common.py`/`inspect_websites.py`/`verify_site_profile.py` **لا تقرأ robots.txt ولا تطبق Crawl-delay برمجيًا**؛ السماح الحالي متوافق صدفةً بسبب شكل القواعد.
- `https://bawadir.io/robots.txt` (للمكوّن المشترك) → HTTP 200 `text/plain` 4,099 بايت، `User-agent: * / Allow: /` مع Disallow لـ `/api/` ومسارات الحساب و`/en|ar/browse?` و`/*?*partial=` و`/*?*count=`، بلا Crawl-delay؛ مسارات `/en/regulators` و`/en/regulators/rcu?...` و`/en/terms` مسموحة robots لكنها تخالف الشروط (أدناه).

## Terms of Service

لا يوجد رابط «شروط الاستخدام» في تذييل الصفحة الرئيسية ولا صفحة منفصلة: `/terms` و`/terms-of-use` و`/ar/terms-of-use` و`/terms-and-conditions` و`/en/terms-of-use` كلها **HTTP 404**. الصفحات الرسمية ذات الصلة:

- **سياسة الاستخدام الآمن** — `https://www.rcu.gov.sa/secure-usage-policy` (HTTP 200 HTML 30,257 بايت، نص ~4,542 حرفًا) والنسخة الإنجليزية `https://www.rcu.gov.sa/en/secure-usage-policy` (HTTP 200، 28,162 بايت). تعمل كشروط استخدام: «باستخدام هذا الموقع، فإنك توافق على الالتزام بهذه الشروط والأحكام=وأي تحديثات يتم نشرها بصفة دورية على هذا الموقع» / "By using this website, you agree to these terms and conditions and any periodic updates published on this site."
  - **الأنشطة المحظورة:** «يوافق المستخدم على عدم استخدام أو تشجيع أو تعزيز أو تسهيل أو إرشاد الآخرين لاستخدام الخدمات على النحو الآتي: انتهاك أي قوانين أو أنظمة... الوصول إلى الأنظمة أو الخدمات دون وجود تصريح، بما في ذلك -على سبيل المثال لا الحصر- الانتهاكات أو عمليات القرصنة أو فحص الثغرات الأمنية ومسحها أو اختبار الاختراق. التعطيل أو التحايل أو التدخل في أي جانب من جوانب الموقع أو إجراءاته الأمنية... سرقة الموارد...».
  - **الملكية الفكرية:** «جميع محتويات هذا الموقع محمية بموجب أنظمة واتفاقيات ومعاهدات الملكية الفكرية التي تكون المملكة العربية السعودية منظمة لها، و. يحظر الاستخدام أو النشر أو النسخ غير المصرح به.» / "All content on this website is protected under intellectual property laws, treaties, and agreements to which Saudi Arabia is a party. Unauthorized use, publication, or reproduction is prohibited."
  - **لا يوجد أي بند يمنع صراحةً scraping/crawling/bots/data mining أو automated access**، ولا ترخيص صريح لإعادة النشر أو الأرشفة العامة.
- **إخلاء مسؤولية** — `https://www.rcu.gov.sa/disclaimers` (HTTP 200 HTML 29,445 بايت) و`/en/disclaimers` (HTTP 200): «المعلومات المتوفرة في هذا الموقع تم توفيرها بحسن نية مجاناً بلا مقابل مادي... تحتفظ الهيئة بكافة حقوق النشر والملكية الفكرية لكافة محتويات الموقع بما في ذلك شعار الهيئة» و«جميع الحقوق محفوظة © 2026 الهيئة الملكية لمحافظة العلا» / "RCU owns all copyright and any other intellectual property rights in all contents on this website including the RCU logo" و"© 2026 Royal Commission for AlUla. All rights reserved".
- **سياسة الخصوصية** — `https://www.rcu.gov.sa/privacy-policy` (HTTP 200، 39,592 بايت) و`/en/privacy-policy` (HTTP 200): تشرح جمع IP/بيانات الجهاز/سجلات الاستخدام والكوكيز لأغراض الأمن/التحليلات، ولا تمنع الحصد الآلي ولا ترخص النشر.
- **سياسة حرية الوصول للمعلومة** — `https://www.rcu.gov.sa/freedom-of-information-policy` (HTTP 200، 31,065 بايت): تنظم تقديم طلب عبر منصة الخدمات ورسومًا/إجراءات ولا تمنح ترخيص نسخ/نشر.
- **مكتبة البيانات المفتوحة** — `https://www.rcu.gov.sa/open-data-library` (HTTP 200، 30,962 بايت): تحيل إلى منصة البيانات المفتوحة السعودية/سياسات NDMO ولا تحدد ترخيصًا لملفات PDF التنظيمية.
- المرشحات المسبقة `/media-resources/reports-data` (HTTP 200 32,936 بايت)، `/about-rcu` (HTTP 200 40,479 بايت)، `/strategic-initiatives/scholarship-program` (يحوّل 200 إلى `/about-rcu/human-capability-development/scholarship-program`)، وصفحة الخبر `/media-resources/news-press/rcu-signs-partnership-with-alliance-aviation` (HTTP 200) هي صفحات محتوى وليست شروطًا.
- **بوادر (GLOBAL/SHARED)** — `https://bawadir.io/en/terms` (HTTP 200 HTML 7,738 بايت) البند 8 «Acceptable use»: "You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation." والبند 9 يؤكد ملكية بوادر للتجميعات/التصنيفات.

## Findings

1. **Robots متسامح:** كل مسارات `www.rcu.gov.sa` المستخدمة مسموحة في `robots.txt` (`User-agent: *` مع Disallow فقط لـ `/admin/` `/login/` `/checkout/`)، بلا `Crawl-delay`، ولا مسار Disallowed مستخدم.
2. **السياسة تقيد النسخ/النشر دون منع صريح للحصد:** «سياسة الاستخدام الآمن» تحظر «الاستخدام أو النشر أو النسخ غير المصرح به» و«إخلاء مسؤولية» يحتفظ بجميع حقوق النشر؛ لا يوجد بند صريح يمنع scraping/crawling/bots. لا ترخيص صريح للأرشفة/إعادة النشر، لذا أي حفظ/نشر علني كامل مستقبلًا يتطلب إذنًا كتابيًا مسبقًا.
3. **لا إعادة استضافة حالية:** `_data/circulars.json` (50) و`_data/manual_items.json` (29) و`_data/arbiter_items.json` (21) و`_data/overrides.json` بلا أي عنصر rcu/العلا؛ لا مجلد `assets/` ولا `_site/` في المستودع؛ `_data/coverage.json → auth:rcu` لديه `candidates=1، excluded=1، archived=0، gaps=0`. لا سكربت ينزّل PDFs الخاصة بـ rcu (`EXCLUDE_EXT` يمنع `.pdf`). لا خرق نشر فعلي حاليًا.
4. **User-Agent غير وصفي:** البروفايل يرسل `User-Agent: Mozilla/5.0` و`common.UA` متصفح Chrome/122 مزيف مع `BROWSER_HEADERS` متصفحية؛ لا يوجد معرّف t3meem أو جهة اتصال. الموقع يستجيب HTTP 200 لوكيل التدقيق الوصفي.
5. **لا احترام برمجي لـ robots/Crawl-delay:** `common.fetch_page` و`inspect_websites.py` و`verify_site_profile.py` و`probe_authorities.py` لا تقرأ `robots.txt` ولا تطبق RFC 9309؛ الاعتماد على أن المسارات الحالية لا تطابق Disallow.
6. **TLS:** TLS يتحقق لـ `www.rcu.gov.sa` دون `-k` (`ssl_verify_result=0`، `tls_insecure=false`)، لكن `common.fetch_page` يحتفظ بـ `insecure_fallback=True` الذي يسقط صامتًا إلى `curl -k` عند أي خطأ شهادة (مخاطرة عامة لم تُستخدم هنا).
7. **سلوك مهذب بلا تجاوزات:** طلبات GET عامة فقط لصفحات HTML (نحو 3 صفحات لكل `inspect_websites`، 4 مصادر لكل `verify --live`، طلب واحد لكل `probe_authorities`)، كاش 900s، `retries=1`، timeout 20–35s، طلب متسلسل لكل جهة رغم `ThreadPoolExecutor(12)` على مستوى 96 جهة. لا CAPTCHA/login/paywall/WAF bypass، ولا كوكيز/ترويسات سرية، ولا SharePoint `_api`/`_next/data`/Strapi/search API (كلها 404)، ولا تنزيل PDF آلي. لا يوجد حد معدل/backoff صريح لكل مضيف.
8. **GLOBAL/SHARED — مخالفة شروط بوادر:** `bawadir_probe.py` يجلب `bawadir.io/en/regulators` ثم صفحات 78 جهة ومنها `/en/regulators/rcu?...` آليًا رغم أن البند 8(b) يحظر «scrape, crawl, or use any robot or automated means to access the Service»؛ والبند 8(a)/9 يقيّدان نسخ/إعادة نشر/توزيع محتوى/تجميعات بوادر. `rcu` موجود في الكتالوج الحي وصفحته 200 بـ0 مقالات داخل النافذة، و`bawadir_window.json` بلا عناصر rcu، لكن `sweep_log`/`coverage` يعتمدان على لقطة بوادر. هذه مخالفة مشتركة لا تحدد حكم rcu (له بروفايل رسمي مباشر وليس scraped exclusively via aggregator) وتُعالج في تدقيق `id=bawadir`.
9. **اتساق البيانات:** `_data/inspection_state.json` (2026-12-22) لـ rcu status=ok، 3 صفحات، HTTP 200، `tls_insecure=false`، `new=[]`؛ `authority_probe.json` ok=true capability=page-no-circ؛ `verify_site_profile.py --id rcu --live` proven=true لجميع المصادر الأربعة. ملاحظة البروفايل عن «8 PDFs» في النسخة الإنجليزية قديمة (الحي 7)، وتحديثها توثيقي فقط.

## Verdict

**conditional** — `robots.txt` يسمح بكل المسارات المستخدمة وبلا Crawl-delay، ولا يوجد منع صريح للحصد الآلي في سياسات rcu، والأرشيف الحالي لا يعيد نشر أو استضافة أي PDF/HTML من rcu (0 عناصر، بلا `assets/`). لكن بند الملكية الفكرية في «سياسة الاستخدام الآمن» يحظر «الاستخدام أو النشر أو النسخ غير المصرح به» و«إخلاء مسؤولية» يحتفظ بجميع حقوق النشر، مع UA متصفح مزيف وغياب فحص robots برمجيًا وسقوط TLS صامت محتمل؛ لذلك الحكم **conditional** مع تخفيفات/تغييرات موثقة، والحذر قبل أي أرشفة أو إعادة استضافة مستقبلية. كما تُسجَّل مخالفة شروط بوادر (8(b)/(a)) كمسألة **GLOBAL/SHARED** لا تحدد حكم rcu.

## Required changes / Mitigations

**تغييرات مطلوبة/وقائية:**
- استبدال `User-Agent: Mozilla/5.0` في البروفايل و`common.UA` (Chrome/122) و`BROWSER_HEADERS` بوكيل وصفي صادق مثل `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)` أو بريد اتصال؛ الموقع يستجيب 200 للوكيل الوصفي.
- إضافة قراءة `robots.txt` وتطبيق RFC 9309 (مطابقة UA + longest-match + Allow/Disallow) واحترام `Crawl-delay` برمجيًا في `common.fetch_page` وكل المستدعين، ورفض `/admin/` و`/login/` و`/checkout/` مستقبلًا (الحالي بلا Crawl-delay وبلا مسار محظور مستخدم).
- تعطيل `insecure_fallback` (`curl -k`) افتراضيًا أو جعله صريحًا اختياريًا مسجلًا؛ TLS لـ rcu متحقق سليمًا فلا حاجة له.
- الامتناع عن حفظ/إعادة استضافة/نشر PDF/HTML/لقطات كاملة من rcu علنًا دون موافقة كتابية مسبقة من الهيئة، التزامًا ببند الملكية الفكرية وحقوق النشر؛ الاكتفاء بالميتاداتا/مقتطف قصير مع رابط المصدر الرسمي وإسناد «الهيئة الملكية لمحافظة العلا (RCU)» وعدم الإيحاء برعاية رسمية.
- إبقاء السكربتات على عدم تنزيل `/getmedia/*.pdf` تلقائيًا (`EXCLUDE_EXT` الحالي) وعدم إضافة حاصد PDF/HTML لـ rcu ما لم يوجد إذن كتابي؛ وتحديث `docs/fetch/rcu.md`/البروفايل ليعكسا 7 PDFs إنجليزية حاليًا (20 رابطًا حيًا) بدل 8.
- إضافة حد/فاصل زمني مهذب لكل مضيف (1–2 ثانية، تزامن 1 لـ rcu) ومعالجة 429/`Retry-After`، مع الإبقاء على الوتيرة المنخفضة وعدم تكرار `verify_site_profile --live` بلا داعٍ.
- **GLOBAL/SHARED (ليس أساس حكم rcu):** إيقاف `bawadir_probe.py` وعدم الجلب الآلي لـ `bawadir.io` حتى إذن كتابي من `hello@bawadir.io`، ومنع إعادة نشر اللقطة/المخرجات المشتقة (8(a)/9)، واستبدال الاعتماد على لقطة بوادر في `sweep_log.authorities.rcu` بفحص رسمي مباشر مؤرخ لـ `www.rcu.gov.sa`.
- إعادة التدقيق عند أي تغيير في robots أو السياسات أو عند إضافة عناصر rcu إلى الأرشيف.

**تخفيفات قائمة:**
- الوتيرة الحالية منخفضة (~3 صفحات HTML لكل `inspect_websites`، 4 مصادر لكل `verify --live`، طلب واحد لكل `probe_authorities`؛ كاش 900s، `retries=1`، timeout 20–35s، `EXCLUDE_EXT` يمنع PDF).
- عدم وجود أي تجاوز CAPTCHA/login/paywall/WAF أو ترويسات سرية أو API داخلي؛ الطلبات GET عامة لصفحات مسموحة.
- TLS متحقق فعليًا (`ssl_verify_result=0`، `tls_insecure=false`) ولا يُستخدم `-k`؛ مراقبة علم `tls_insecure` في الحالة.
- الأرشيف الحالي بلا أي عنصر rcu أو أصول PDF/HTML؛ البروفايل والوثائق روابط فقط، فأي إشارة مستقبلية يجب أن تبقى رابط مصدر رسمي + إسناد.

## Evidence quotes

- `https://www.rcu.gov.sa/robots.txt` (HTTP 200، 120 بايت): `User-agent: * / Disallow: /admin/ / Disallow: /login/ / Disallow: /checkout/ / Sitemap: https://www.rcu.gov.sa/sitemap.xml` — بلا Crawl-delay؛ جميع المسارات المستخدمة Allowed وفق RFC 9309 longest-match.
- `https://www.rcu.gov.sa/secure-usage-policy` (HTTP 200، 30,257 بايت): «الملكية الفكرية: جميع محتويات هذا الموقع محمية بموجب أنظمة واتفاقيات ومعاهدات الملكية الفكرية التي تكون المملكة العربية السعودية منظمة لها، ويحظر الاستخدام أو النشر أو النسخ غير المصرح به.» و«باستخدام هذا الموقع، فإنك توافق على الالتزام بهذه الشروط والأحكام=وأي تحديثات يتم نشرها بصفة دورية على هذا الموقع.» و«يوافق المستخدم على عدم استخدام... الوصول إلى الأنظمة أو الخدمات دون وجود تصريح... التعطيل أو التحايل أو التدخل في أي جانب من جوانب الموقع أو إجراءاته الأمنية... سرقة الموارد».
- `https://www.rcu.gov.sa/en/secure-usage-policy` (HTTP 200، 28,162 بايت): `"Intellectual Property: All content on this website is protected under intellectual property laws, treaties, and agreements to which Saudi Arabia is a party. Unauthorized use, publication, or reproduction is prohibited."` و`"By using this website, you agree to these terms and conditions and any periodic updates published on this site."`
- `https://www.rcu.gov.sa/disclaimers` (HTTP 200، 29,445 بايت): «المعلومات المتوفرة في هذا الموقع تم توفيرها بحسن نية مجاناً بلا مقابل مادي... تحتفظ الهيئة بكافة حقوق النشر والملكية الفكرية لكافة محتويات الموقع بما في ذلك شعار الهيئة.» و«جميع الحقوق محفوظة © 2026 الهيئة الملكية لمحافظة العلا». / `https://www.rcu.gov.sa/en/disclaimers`: `"RCU owns all copyright and any other intellectual property rights in all contents on this website including the RCU logo"` و`"© 2026 Royal Commission for AlUla. All rights reserved"`.
- `https://www.rcu.gov.sa/terms` → HTTP 404؛ و`/terms-of-use` و`/ar/terms-of-use` و`/terms-and-conditions` و`/en/terms-of-use` → HTTP 404 (لا صفحة شروط منفصلة).
- `https://www.rcu.gov.sa/sitemap.xml` (HTTP 200 `application/xml`، 19,986 بايت): 605 `<loc>` صفحات HTML فقط (0 `getmedia`، 0 `.pdf`)، غير مستخدم ولا يسرد صفحات شروط.
- `https://www.rcu.gov.sa/about-rcu/regulatory-pages` (HTTP 200 HTML، 150,348 بايت مفكوكة): 7 روابط PDF؛ `https://www.rcu.gov.sa/en/about-rcu/regulatory-pages`: 7 PDF؛ `https://www.rcu.gov.sa/about-rcu/regulatory-pages/alula-masterplans-guidelines`: 6 PDF؛ المجموع الحي 20 رابطًا كلها HTTP 206 `application/pdf` في فحص Range. عيّنة كاملة: `https://www.rcu.gov.sa/getmedia/74d47a42-d4e0-460b-b9c3-cf2074c1282c/RCU-Regulation-Arabic-1.pdf` → HTTP 200 `application/pdf` يبدأ `%PDF-1.6`.
- `https://www.rcu.gov.sa/api/search` → HTTP 404؛ و`/rss` و`/feed` و`/rss.xml` و`/search` و`/api/circulars` و`/umbraco/api` و`/_api/web` و`/_next/data` كلها 404.
- `https://bawadir.io/en/terms` (HTTP 200، 7,738 بايت)، البند 8: `"You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation."` والبند 9: `"The Service, its design, software, compilation, summaries, and classifications are owned by Bawadir or its licensors and protected by applicable laws. The underlying official documents remain the property of their respective sources."`
- `https://bawadir.io/en/regulators/rcu?from=2026-09-21&to=2026-12-22&sort=newest` (HTTP 200 HTML، 6,437 بايت): `data-pages="1"`، 0 مقالات؛ `_data/bawadir_window.json` لا يحوي عناصر rcu؛ `_data/sweep_log.json → authorities.rcu`: «فُحص عبر لقطة بوادر (78 جهة): لا إصدارات لهذه الجهة داخل النافذة.»
- `https://bawadir.io/robots.txt` (HTTP 200، 4,099 بايت): `User-agent: * / Allow: /` مع Disallow لـ `/api/` ومسارات الحساب/البحث، بلا Crawl-delay.

## Proof command

```sh
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id rcu
```

يجب أن يطبع `OK   rcu` ويخرج بالرمز 0. تحقق إضافي حي أُجري بـ `python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id rcu --live` ونجح (`proven=true`، 4 مصادر HTTP 200).
