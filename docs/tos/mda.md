# تدقيق شروط الاستخدام و robots.txt — هيئة تطوير منطقة المدينة المنورة (`mda`)

- **المعرّف:** `mda`
- **الجهة:** هيئة تطوير منطقة المدينة المنورة (MDA)
- **الإدراج:** `https://mda.gov.sa/` (يحوّل 308 إلى `https://www.mda.gov.sa/` ثم 302 إلى `/ar`)
- **تاريخ التدقيق:** 2026-12-26
- **الحكم:** `conditional`

## Approach

فُحص البروفايل الرسمي `_data/fetch_profiles/mda.json` (strategy=`html-listing`) وشرحه `docs/fetch/mda.md`، ومدخل الجهة في `_data/authorities.json` (`id=mda`، `method=manual`، `listing=https://mda.gov.sa/`، `bawadir_id=mda`)، و`_data/feeds.json` (لا خلاصة لـ mda)، والحالة المحفوظة `_data/authority_probe.json` و`_data/inspection_state.json` و`_data/coverage.json` و`_data/sweep_log.json`، وكل السكربتات التي تجلب الموقع أو تفحصه: `common.py` و`inspect_websites.py` و`verify_site_profile.py` و`probe_authorities.py` و`monitor.py` و`coverage_audit.py`. لا يوجد حاصد مخصص لـ mda ولا `auto_ingest.py --source mda`. كما فُحص المكوّن المشترك `bawadir_probe.py` / `_data/bawadir_window.json` لأن `mda` مدرج في كتالوج بوادر (78 جهة) وفي تغطية `auth:mda`، وفُحص `_data/arbiter_items.json` و`_data/watch_state.json` (لا ذكر لـ mda). جرى التحقق الحي في 2026-12-26 بـ `curl`/Python دون `-k` (TLS متحقق: `ssl_verify_result=0`، `tls_insecure=false`). لم يُعدَّل أي سكربت أو بروفايل.

**جرد الـendpoints الحية المستخدمة لـ mda:**

- **`_data/fetch_profiles/mda.json` — `fetch_urls`:**
  - `https://www.mda.gov.sa/ar/news` — HTTP 200 HTML (318,900 بايت مفكوكة)، 100 بطاقة `div.News-item` و99 رابط تفاصيل فريدًا `/ar/news/details/<id>?title=...`؛ الترقيم 9 بطاقات/صفحة يتم في المتصفح عبر `/assets/js/pagination.min.js`.
  - `https://www.mda.gov.sa/ar/ads` — HTTP 200 HTML؛ إعلانات رسمية بروابط خارجية وليست تعاميم حاليًا.
  - `https://www.mda.gov.sa/files/Regulations.pdf` — HTTP 200 `application/pdf`، 6,506,139 بايت، 61 صفحة (وثيقة الأنظمة واللوائح).
  - `https://www.mda.gov.sa/ar/home/GetNewsHtml` — HTTP 200 `text/plain` (يحوّل إلى `/ar/home/getnewshtml`) ويعيد أحدث 10 بطاقات؛ نقطة HTML غير مدرجة في `sitemap.xml` لكنها مسموحة في robots.
- **`discovered.circular_urls`:** 8 روابط تفاصيل (`/ar/news/details/3417`، `3418`، `3419`، `3420`، `3421`، `3422`، `3423`، `3426`) و`/files/Regulations.pdf` و`/ar/ads`؛ عيّنة تفاصيل `/ar/news/details/3417` تعيد HTTP 200 (~62KB) وصورتها على `cms.mda.gov.sa`.
- **الإدراج/الفحص:** `https://mda.gov.sa/` (308 → `www` → 302 → `/ar`، HTTP 200 HTML 13,066 بايت مضغوطة) عبر `probe_authorities.py` و`inspect_websites.py`؛ `https://www.mda.gov.sa/ar` و`https://www.mda.gov.sa/ar/news` و`/ar/ads` في `inspection_state`.
- **لا يوجد:** RSS/Atom (ولا مدخل mda في `_data/feeds.json`)، JSON API، SharePoint `_api`، `_next/data`، Strapi، search proxy، أو استخدام لـ `sitemap.xml` (HTTP 200 `application/xml`، 16 `<loc>` ثابتة بلا تفاصيل أخبار). فحوصات `/api/` و`/search` و`/Error/` تعيد 404 بعد تحويل إلى `/ar/...`.
- **مضيف وسائط مرجعي:** `cms.mda.gov.sa` (صور الأخبار مثل `/Media/NewsImages/...png`) مذكور في صفحة التفاصيل/ملاحظات البروفايل ولا يجلب أي سكربت أي URL منه؛ `https://cms.mda.gov.sa/robots.txt` → HTTP 404، والجذر HTTP 200.

## Robots.txt

- `https://mda.gov.sa/robots.txt` → **HTTP 308** `Location: https://www.mda.gov.sa/robots.txt`؛ `https://www.mda.gov.sa/robots.txt` → **HTTP 200** `text/plain`، **111 بايت** (`Last-Modified: Tue, 16 Jun 2026 10:32:33 GMT`). لا يوجد `Crawl-delay`.
- المحتوى الحرفي:
  ```
  User-agent: *
  Disallow: /api/
  Disallow: /Error/
  Disallow: /search

  Sitemap: https://mda.gov.sa/sitemap.xml
  ```
- لا توجد مجموعة بوت محددة، فتسري `User-agent: *` على `common.UA` (Chrome/122 المزيف) وعلى أي وكيل وصفي مثل `t3meem-tos-audit/1.0`.
- **تقييم RFC 9309 longest-match:** كل المسارات المستخدمة فعليًا — `/`, `/ar`, `/ar/news`, `/ar/ads`, `/files/Regulations.pdf`, `/ar/home/GetNewsHtml` (يحوّل إلى `/ar/home/getnewshtml`), `/ar/news/details/<id>` — لا تطابق أي `Disallow` (المطابقات المحتملة فقط `/api/` و`/Error/` و`/search`) ⇒ **كلها Allowed**؛ لا يوجد أي مسار مستخدم Disallowed. المسارات المحجوبة `/api/` و`/Error/` و`/search` غير مستخدمة (تحقق حي: 404).
- `https://cms.mda.gov.sa/robots.txt` → **HTTP 404** بلا قواعد؛ المضيف غير مستخدم في الجلب (تصنيف `not-applicable`).
- `common.fetch_page` لا يجلب robots.txt ولا يطبق RFC 9309 أو Crawl-delay برمجيًا؛ التقييم أعلاه يدوي/تدقيقي.

## Terms of Service

- **`https://www.mda.gov.sa/ar/pages/termsandconditions`** — HTTP 200 HTML (95,808 بايت خام؛ النص العربي مرمّز ككيانات HTML عددية) بعنوان «الشروط و الأحكام».
- **`https://www.mda.gov.sa/en/pages/termsandconditions`** — HTTP 200 (Terms And Conditions).
- **صفحات ذات صلة:** `https://www.mda.gov.sa/ar/pages/view/562` سياسة الخصوصية (HTTP 200، محدثة 14-01-2025)، `https://www.mda.gov.sa/ar/pages/servicelevelagreement` اتفاقية مستوى الخدمة (HTTP 200)، `https://www.mda.gov.sa/ar/home/opendatapolicy` و`https://www.mda.gov.sa/ar/pages/view/1752` سياسة البيانات المفتوحة (HTTP 200)، `https://www.mda.gov.sa/ar/pages/tasksandpolicies` المهام والسياسات (HTTP 200). لا توجد صفحة شروط API منفصلة.

**لا يوجد في شروط الاستخدام منع صريح لـ scraping/crawling/bots/data mining.** لكن البنود ذات الصلة تنص حرفيًا على:

- «هذه البوابة الإلكترونية لهيئة تطوير منطقة المدينة المنورة متاحة لاستخدامك الشخصي، ويخضع دخولك واستخدامك لهذه البوابة لبنود وشروط الاستخدام...»
- «يسمح فقط للمستخدم الشخصي وللاستخدام غير الربحي بالاستفادة من محتوى البوابة وأية معلومات منشورة عليها مع ضرورة الإشارة إلى أن بوابة هيئة تطوير منطقة المدينة المنورة هي مصدر ذلك المحتوى وتلك المعلومات.»
- «لا يجوز بأي شكل من الأشكال بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو استنساخ أو إعادة طبع أو تحميل أو إعلان أو نقل أو توزيع أو العرض بصورة علنية أو تحرير أو إنشاء أعمال مشتقة من أي مواد أو محتويات من هذه البوابة للجمهور أو لأغراض تجارية، إلا بعد الحصول على موافقة خطية مسبقة.»
- «يمنع منعا باتا أي تعديل لأي من محتويات البوابة.»
- «الرسومات والصور في هذه البوابة محمية بموجب حقوق النشر، ولا يجوز استنساخها أو استغلالها بأية طريقة كانت دون موافقة خطية مسبقة من إدارة البوابة.»
- «استخدام أية وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح للبوابة.»
- «القيام بأي إجراء يفرض حملاً غير معقول أو كبير أو بصورة غير مناسبة على البنية التحتية لبوابة الهيئة.»
- الروابط: «باستثناء ما هو وارد أدناه، يمنع نقل أو نسخ أي من محتويات البوابة أو إنشاء أية روابط إلكترونية خاصة بها أو عرض أي منها في إطار.» ثم «يمكن وضع روابط خاصة بالبوابة في أية مواقع أخرى لا تتعارض في أهدافها وتوجهها العام مع أهداف وسياسات وأطر عمل البوابة الإلكترونية للهيئة.»
- النسخة الإنجليزية: «You may not in any way sell, license, rent, modify, copy, reproduce, reprint, upload, post, transmit, distribute, publicly display, edit or create derivative works from any materials or contents of this portal for public or commercial purposes, except with prior written consent.» و«Taking any action that imposes an unreasonable, disproportionately large or excessive load on the Authority's portal infrastructure.»

**سياسة البيانات المفتوحة** تسمح بإعادة استخدام البيانات المفتوحة وتوزيعها بشرط الترخيص والإسناد وعدم التعديل: «يمكن لأي فرد أو جهة عامة أو خاصة الوصول إلى هذه البيانات واستخدامها أو مشاركتها بحرية دون قيود فنية أو مالية أو قانونية. كما يمكن إعادة استخدامها وتوزيعها مع مراعاة متطلبات الترخيص الخاصة التي تنظم نشر البيانات المفتوحة.» لكنها تخص مجموعات البيانات المفتوحة (CSV/XLS/JSON/XML) وليس أخبار/إعلانات/Regulations.pdf. سياسة الخصوصية واتفاقية مستوى الخدمة بلا منع للحصد الآلي.

## Findings

1. **robots.txt:** جميع المسارات المستخدمة مسموحة وفق RFC 9309 ولا يوجد Crawl-delay؛ `/api/` و`/Error/` و`/search` محجوبة وغير مستخدمة. robots على `mda.gov.sa` يصل عبر 308 إلى `www.mda.gov.sa` ويعيد 200.
2. **لا حاصد مخصص ولا خلاصة:** الجلب عبر `inspect_websites.py` (يوميًا عبر `monitor.py`/`ci.sh`) و`verify_site_profile.py --live` و`probe_authorities.py` عبر `common.py`. `_data/feeds.json` بلا mda، و`_data/authority_probe.json` يسجل `ok=true`، `HTTP 200`، `size=62,699`، `capability=page-no-circ`؛ `_data/inspection_state.json` (2026-12-22) يسجل `status=ok` و3 صفحات و`tls_insecure=false`.
3. **الشروط لا تحظر الزحف صراحةً لكنها تقيد إعادة النشر:** الاستخدام الشخصي/غير الربحي مع الإسناد، ومنع النسخ/الاستنساخ/إعادة الطبع/التحميل/النشر/النقل/التوزيع/العرض العلني للجمهور أو للأغراض التجارية إلا بموافقة خطية مسبقة، ومنع تعديل المحتوى، ومنع استنساخ الصور/الرسومات دون موافقة، ومنع الحمل غير المعقول/الاعتراض.
4. **سلوك الجلب:** `common.UA` متصفح Chrome/122 مزيف مع `BROWSER_HEADERS`؛ الموقع يستجيب HTTP 200 لوكيل وصفي `t3meem-tos-audit/1.0`. لا فحص برمجي لـ robots/Crawl-delay. لا تجاوز CAPTCHA/login/paywall/WAF أو ترويسات سرية أو API داخلي. TLS يتحقق سليمًا (`ssl_verify_result=0`، `tls_insecure=false`) ولا `-k` فعلي، لكن `insecure_fallback=True` يبقى افتراضيًا. الوتيرة منخفضة (~4 مصادر بروفايل + حتى رابطهين مكتشفين لكل فحص، probe طلب واحد، كاش 900s، `retries=1`، `ThreadPoolExecutor(12)` موزع على كل الجهات وليس 12 اتصالًا متزامنًا على mda)، لكن بلا حد معدل لكل مضيف وجلب `Regulations.pdf` (6.5MB) في كل تحقق حي.
5. **حقوق النشر/إعادة الاستضافة:** الأرشيف الحالي لا يحوي أي عنصر mda: لا مجلد `assets/`، و0 عناصر مصدرها `mda.gov.sa`/جهتها في `_data/circulars.json` (50 عنصرًا) و`_data/manual_items.json` (29 عنصرًا)؛ `_data/coverage.json` يسجل `auth:mda` مرشحًا واحدًا `excluded` و0 `archived`. لا يوجد إعادة استضافة PDF/HTML/صور حاليًا؛ أي أرشفة أو نشر مستقبلي كامل/مقتطفات/صور يحتاج موافقة خطية مسبقة وإسنادًا وعدم تعديل، مع الحذر من حقوق طرف ثالث في الأخبار الصحفية (بعضها من وكالة الأنباء السعودية).
6. **نقطة غير موثقة:** `/ar/home/GetNewsHtml` مسموحة في robots وتعيد `text/plain` بأحدث 10 عناصر لكنها غير مدرجة في `sitemap.xml`؛ يُفضّل توثيقها أو الاكتفاء بـ `/ar/news`.
7. **مضيف الوسائط `cms.mda.gov.sa`:** robots 404 ولا قواعد، والصور محمية بحقوق النشر وفق الشروط؛ لا يجلب أي سكربت هذا المضيف حاليًا.
8. **GLOBAL/SHARED — بوادر:** `mda` مدرج في كتالوج 78 جهة وفي تغطية `auth:mda` («فُحص عبر لقطة بوادر (78 جهة): لا إصدارات لهذه الجهة داخل النافذة»؛ 0 نتائج داخل النافذة مع 113 أداة تاريخية على `https://bawadir.io/en/regulators/mda`، `data-pages="1"`). `bawadir_probe.py` يجلب صفحة regulator لـ mda آليًا ضمن كل تشغيل، بينما شروط بوادر `https://bawadir.io/en/terms` البند 8(b) تحظر «scrape, crawl, or use any robot or automated means to access the Service» و8(a) تحظر النسخ/إعادة النشر/التوزيع خارج الاستخدام الداخلي. هذه مخالفة GLOBAL/SHARED مسجلة في تدقيق `id=bawadir` ولا تحدد حكم mda لأن له بروفايل رسمي مباشر و`method=manual`. لا تظهر mda في `_data/arbiter_items.json` ولا `_data/watch_state.json` ولا `_data/feeds.json` (0 ذكر).

## Verdict

**`conditional`** — robots.txt يسمح بكل المسارات المستخدمة ولا Crawl-delay، ولا يوجد منع صريح للحصد الآلي في شروط الاستخدام، ولا توجد إعادة استضافة فعلية لمحتوى mda. لكن المخاطر قابلة للإدارة وموثقة: UA مزيف، غياب فرض robots/Crawl-delay برمجيًا، `insecure_fallback` (-k) الخطر، شروط تقيد الاستخدام للاستخدام الشخصي/غير الربحي مع الإسناد وتمنع النشر/التوزيع/العرض العلني للجمهور أو للأغراض التجارية إلا بموافقة خطية مسبقة، نقطة `/ar/home/GetNewsHtml` غير الموثقة، وجلب PDF بحجم 6.5MB في الفحص الحي؛ إضافة إلى مخالفة مشتركة GLOBAL/SHARED لشروط بوادر لا تُنسب لحكم mda.

## Required changes / Mitigations

**مطلوب:**
1. استبدال `common.UA` المزيف (Chrome/122) و`BROWSER_HEADERS` بوكيل وصفي صادق مثل `t3meem-archive/1.0 (+URL/contact)` وإزالة محاكاة المتصفح؛ mda.gov.sa يستجيب 200 لوكيل وصفي.
2. إضافة فحص `robots.txt` وفق RFC 9309 (مطابقة UA + longest-match + Allow/Disallow) واحترام Crawl-delay برمجيًا قبل الجلب في `common.fetch_page`/المستدعين، وتخطي أي مسار Disallowed تلقائيًا؛ يجب ألا يُستخدم `/api/` أو `/Error/` أو `/search` مستقبلًا.
3. تعطيل `insecure_fallback` (`curl -k`) افتراضيًا أو جعله اختياريًا صريحًا؛ TLS متحقق لـ mda.gov.sa/www/cms فلا حاجة لأي `-k`.
4. عدم إعادة استضافة أو نشر PDF/HTML كاملة أو صور من mda.gov.sa/cms.mda.gov.sa علنًا دون موافقة خطية مسبقة؛ الاكتفاء بالبيانات الوصفية/رابط المصدر الرسمي مع الإسناد الظاهر وعدم تعديل المحتوى، ومراجعة حقوق طرف ثالث في الأخبار.
5. توثيق `/ar/home/GetNewsHtml` أو إزالتها من البروفايل والاكتفاء بـ `/ar/news`؛ وجعل جلب `/files/Regulations.pdf` (6.5MB) اختياريًا/غير دوري وإضافة حد معدل/فاصل لكل مضيف إن تعددت الطلبات.
6. متابعة إصلاح مخالفة شروط بوادر ضمن تدقيق `id=bawadir` (إيقاف الوصول الآلي أو الحصول على إذن كتابي من `hello@bawadir.io`)؛ مخالفة GLOBAL/SHARED لا تحدد حكم mda.
7. إعادة التدقيق عند أي تغيير في robots.txt أو الشروط أو عند إضافة عناصر mda إلى الأرشيف العام.

**تخفيفات مستمرة:** الإبقاء على الوتيرة المنخفضة والكاش 900s و`retries=1`؛ الإبقاء على TLS متحقق بلا تجاوزات؛ اكتفاء حالي بالبيانات الوصفية/الروابط دون PDF/HTML/صور معاد استضافتها؛ الإسناد ورابط المصدر الرسمي لكل مرجع مستقبلي؛ مراقبة `/ar/news` و`/ar/ads` فقط ضمن المسارات المسموحة.

## Evidence quotes

- `https://mda.gov.sa/robots.txt`: `HTTP/1.1 308 Permanent Redirect` → `Location: https://www.mda.gov.sa/robots.txt`.
- `https://www.mda.gov.sa/robots.txt` (HTTP 200 `text/plain`، 111 بايت، بلا Crawl-delay):
  ```
  User-agent: *
  Disallow: /api/
  Disallow: /Error/
  Disallow: /search

  Sitemap: https://mda.gov.sa/sitemap.xml
  ```
- `https://www.mda.gov.sa/ar/news` (HTTP 200 HTML 318,900 بايت مفكوكة): 100 `div.News-item` و99 رابط `/ar/news/details/<id>?title=...`.
- `https://www.mda.gov.sa/files/Regulations.pdf` (HTTP 200 `application/pdf` 6,506,139 بايت، `ssl_verify_result=0`).
- `https://www.mda.gov.sa/ar/home/GetNewsHtml` (HTTP 200 `text/plain`، يحوّل إلى `/ar/home/getnewshtml`).
- `https://www.mda.gov.sa/sitemap.xml` (HTTP 200 `application/xml`، 16 `<loc>` ثابتة بلا تفاصيل أخبار).
- `https://www.mda.gov.sa/ar/pages/termsandconditions` (HTTP 200 HTML 95,808 بايت): «هذه البوابة الإلكترونية لهيئة تطوير منطقة المدينة المنورة متاحة لاستخدامك الشخصي...» و«يسمح فقط للمستخدم الشخصي وللاستخدام غير الربحي بالاستفادة من محتوى البوابة... مع ضرورة الإشارة إلى أن بوابة هيئة تطوير منطقة المدينة المنورة هي مصدر ذلك المحتوى وتلك المعلومات.» و«لا يجوز بأي شكل من الأشكال بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو استنساخ أو إعادة طبع أو تحميل أو إعلان أو نقل أو توزيع أو العرض بصورة علنية أو تحرير أو إنشاء أعمال مشتقة من أي مواد أو محتويات من هذه البوابة للجمهور أو لأغراض تجارية، إلا بعد الحصول على موافقة خطية مسبقة.» و«استخدام أية وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح للبوابة.» و«القيام بأي إجراء يفرض حملاً غير معقول أو كبير أو بصورة غير مناسبة على البنية التحتية لبوابة الهيئة.» و«الرسومات والصور... محمية بموجب حقوق النشر، ولا يجوز استنساخها أو استغلالها بأية طريقة كانت دون موافقة خطية مسبقة».
- `https://www.mda.gov.sa/en/pages/termsandconditions` (HTTP 200): «You may not in any way sell, license, rent, modify, copy, reproduce, reprint, upload, post, transmit, distribute, publicly display, edit or create derivative works from any materials or contents of this portal for public or commercial purposes, except with prior written consent.»
- `https://www.mda.gov.sa/ar/pages/view/562` (HTTP 200): سياسة الخصوصية (محدثة 14-01-2025) بلا منع للحصد؛ `https://www.mda.gov.sa/ar/pages/servicelevelagreement` HTTP 200.
- `https://www.mda.gov.sa/ar/home/opendatapolicy` (HTTP 200): «يمكن لأي فرد أو جهة عامة أو خاصة الوصول إلى هذه البيانات واستخدامها أو مشاركتها بحرية دون قيود فنية أو مالية أو قانونية. كما يمكن إعادة استخدامها وتوزيعها مع مراعاة متطلبات الترخيص الخاصة التي تنظم نشر البيانات المفتوحة.»
- `https://cms.mda.gov.sa/robots.txt`: HTTP 404 (الجذر HTTP 200)؛ الصور على cms.mda.gov.sa محمية بحقوق النشر ولا تُجلب حاليًا.
- `https://bawadir.io/en/terms` (HTTP 200 HTML 23,919 بايت، Effective 29 August 2026)، البند 8: «You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; ...» — GLOBAL/SHARED.
- `https://bawadir.io/en/regulators/mda?from=2026-09-21&to=2026-12-22&sort=newest` (HTTP 200 HTML 6,541 بايت، `data-pages="1"`): «Madinah Region Development Authority (MDA)... 113 instruments tracked... 0 results».
- `https://bawadir.io/robots.txt` (HTTP 200): `User-agent: *` / `Allow: /` / `Disallow: /api/` … — مسارات بوادر المستخدمة Allowed ولا Crawl-delay.

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id mda
```
