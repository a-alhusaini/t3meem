# ToS & robots audit — gaca (الهيئة العامة للطيران المدني)

- **id:** `gaca`
- **authority:** الهيئة العامة للطيران المدني
- **listing:** https://gaca.gov.sa/
- **audited:** 2026-12-26
- **verdict:** **conditional** (كل مسارات robots.txt المستخدمة مسموحة ولا Crawl-delay؛ لا منع صريح للحصد الآلي، لكن المخاطر قائمة: UA متصفح مزيف، سقوط صامت إلى curl -k، غياب الفحص البرمجي لـ robots/Crawl-delay، وشروط ملكية/حقوق نشر تقيّد إعادة النشر، مع خرق GLOBAL/SHARED لشروط bawadir.io لا يحدد حكم gaca)

## Approach

راجعنا `_data/fetch_profiles/gaca.json`، `docs/fetch/gaca.md`، مدخل `gaca` في `_data/authorities.json`، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، `_data/feeds.json` (لا خلاصة RSS/Atom لـ gaca)، و`_data/authority_probe.json` و`_data/inspection_state.json` و`_data/sweep_log.json` و`_data/coverage.json` و`_data/bawadir_window.json` و`_data/arbiter_items.json` و`_data/watch_state.json`، إضافةً إلى السكربتات المشتركة: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، `probe_authorities.py`. لم يُعدَّل أي سكربت أو بروفايل أو ملف مصدر.

**جرد المصادر الحية المستخدمة (المضيف الوحيد gaca.gov.sa):**
- `https://gaca.gov.sa/rules-and-regulations-category?searchKey=&Category=Circulars` — HTTP 200 HTML 860,443 بايت؛ 281 عنصرًا و280 مسار PDF فريدًا في 6 أقسام فرعية، مع كائن `window.lawsData.SelectedCategory` المضمّن وروابط بطاقات وتفاصيل.
- `https://gaca.gov.sa/ar/announcements` — HTTP 200 HTML 100,340 بايت؛ 10 روابط PDF بـ5 مسارات فريدة.
- صفحات التفاصيل: `/rules-and-regulations-category/circulars/<subcategory>/<slug>` — مثالها `/rules-and-regulations-category/circulars/air-transport-facilitations-circulars/283` (HTTP 200 HTML 87,642 بايت).
- ملفات PDF: `/-/media/Files/PDF/LawsAndRegulation/...pdf?as=0&hash=...` — مثال `283.pdf` (HTTP 200 `application/pdf` 1,512,307 بايت، 4 صفحات، `%PDF-1.7`) و`hajj-air-transport-instructions-2027.pdf` (HTTP 200 `application/pdf` 9,386,842 بايت).
- روابط اكتشفها `inspect_websites.py` (follow=2) وسجلها `_data/inspection_state.json`: `...Category=Circulars&SubCategory=Economics+Circulars` و`/ar/rules-and-regulations-category?searchKey=&Category=Circulars&SubCategory=guide-hajj-umrah-flight-instructions-timelines` (كلاهما HTTP 200 مسموح).
- `_data/authorities.json` و`probe_authorities.py`: `https://gaca.gov.sa/` (HTTP 200 → `/ar/`).
- واجهتان رسميتان مذكورتان في notes البروفايل فقط ولا يستدعيهما أي سكربت: `GET /LawsAndRegulations/GetSubCategories?category=Circulars` (HTTP 200 `application/json` 659 بايت) و`POST /LawsAndRegulations/GetCategoryItems` (HTTP 200 HTML fragment 63,350 بايت وليس JSON).
- `https://gaca.gov.sa/sitemap.xml` — HTTP 200 `text/xml`، 45 رابط `<loc>` فقط ولا يسرد صفحة التعاميم أو ملفات PDF؛ غير مستخدم لاستخراج التعاميم. `/rss` و`/ar/rss` و`/feed` و`/rss.xml` و`/atom.xml` ليست خلاصات، و`_data/feeds.json` لا يحتوي أي مدخل gaca.
- `coverage_audit.py` لا يجلب gaca مباشرةً؛ يعتمد على `_data/sweep_log.json → authorities.gaca` (checked 2026-12-21) و`inspection_state.gaca` (2026-12-22، HTTP 200، 3 صفحات).
- لا SharePoint `_api` ولا `_next/data` ولا Strapi ولا search proxy مستخدم لـ gaca. لا توجد عناصر gaca في `_data/circulars.json` أو `_data/manual_items.json` أو `assets/`.
- المجمّعات: gaca يظهر فعليًا في `_data/bawadir_window.json` (25 عنصر `regulator=gaca`، كلها Press Release من `gaca.gov.sa/News` وليست تعاميم) لذا أُدرج مكوّن `bawadir_probe.py`؛ ولا يظهر في `_data/arbiter_items.json` ولا في خط أساس rufof (`watch_state.json` يغطي sama/ia/moj/momah/hrsd فقط).

## Robots.txt

`https://gaca.gov.sa/robots.txt` → HTTP 200 `text/plain` (3,118 بايت بعد فك gzip، Content-Length 1006 مضغوط؛ تعليق آخر تحديث 2026-11-12). التحقق الصارم فشل محليًا بـ `curl: (60) SSL certificate problem: unable to get local issuer certificate` ونجح الجلب بـ `-k`. `www.gaca.gov.sa/robots.txt` يعيد صفحة الرئيسية 200 بعد تحويل ولا يُستخدم.

```text
User-agent: *
Allow: /

# Faceted navigation and parameterised URLs (crawl-budget waste)
Disallow: /*?sort=
Disallow: /*?filter=
Disallow: /*?page=
Disallow: /*?utm_

# Internal site search result pages (thin / infinite URL space)
Disallow: /*search?
Disallow: /*Search?

# Print and export renderings (duplicate content)
Disallow: /*?print=
Disallow: /*?export=

# Thank-you and confirmation pages (no search value)
Disallow: /thank-you
Disallow: /confirmation

# Permit rendering resources so pages can be evaluated correctly
Allow: /*.css$
Allow: /*.js$
Allow: /*.svg$
Allow: /*.woff$
Allow: /*.woff2$
Allow: /*.png$
Allow: /*.jpg$
Allow: /*.webp$
Allow: /*.pdf$

User-agent: AhrefsBot
Disallow: /

User-agent: MJ12bot
Disallow: /

User-agent: DotBot
Disallow: /

User-agent: PetalBot
Disallow: /

User-agent: spbot
Disallow: /

User-agent: JobboerseBot
Disallow: /

User-agent: SerendeputyBot
Disallow: /

Sitemap: https://gaca.gov.sa/sitemap.xml
```

- وفق RFC 9309 (longest-match؛ `*` و`$` فقط محارف خاصة و`?` محرف حرفي): كل المسارات المستخدمة أعلاه **مسموحة** ولا يطابق أيّها أي `Disallow`. خصوصًا `?searchKey=&Category=Circulars` لا يطابق `/*search?` لأن النص `searchKey=` لا يحتوي `search?`. ملفات PDF تحت `/-/media/Files/PDF/` لا تطابق أي Disallow (وإن كان `Allow: /*.pdf$` لا يشمل query فإن `Allow: /` يكفي).
- المجموعة المنطبقة على `common.UA` (Chrome/122) وعلى البروفايل (بلا UA مخصص) هي `User-agent: *`؛ أسماء مثل Googlebot وChrome-Lighthouse وSemrushBot وAhrefsBot لا تطابق وكيلنا. لا يوجد مسار مستخدم محظور.
- **Crawl-delay:** غير موجود (`null`). لا 403/404 ولا JS/WAF block.

## Terms of Service

لا توجد صفحة شروط استخدام مستقلة: `/terms` و`/terms-of-use` و`/ar/terms` و`/ar/terms-of-use` و`/conditions-of-use` و`/disclaimer` و`/ar/disclaimer` و`/copyright` و`/en/terms-of-use` كلها أعادت HTTP 200 بعنوان «الهيئة العامة للطيران المدني | 404» ونص «خطأ 404 هذه الصفحة غير موجودة» (soft 404).

السياسات المنشورة فعليًا:

- **سياسة الاستخدام الآمن** `https://gaca.gov.sa/secure-usage-policy` (HTTP 200، 95,250 بايت؛ و`/en/secure-usage-policy` و`/ar/secure-usage-policy`): تقول إن الدخول/الاستخدام «إقرارًا وموافقةً صريحة وغير مشروطة على الالتزام بكافة شروط الاستخدام المعتمدة»، وتمنع في 4.2 «تعطيل أي جانب من جوانب الخدمة أو القيام بأي تصرف يؤثر على أداء الموقع بأي شكل»، و«الوصول إلى أي خدمة أو نظام أو البحث في نقاط الضعف فيه دون تصريح»، و«انتهاك أي إجراءات أمان أو مصادقة مستخدمة ضمن الموقع»، و«انتحال هوية أي شخص أو جهة». وفي 4.6: «حقوق الملكية: تُحظر أي تعديلات على محتويات الموقع دون الحصول على إذن خطي مسبق من الهيئة». النسخة الإنجليزية تضيف: «All trademarks, content, and intellectual property rights remain the property of the General Authority of Civil Aviation (GACA).» **لا يرد منع صريح للحصد/الزحف/الروبوتات/data mining.**
- **سياسة الخصوصية** `https://gaca.gov.sa/privacy-policy` (HTTP 200، 108,548 بايت، آخر تحديث 14/7/1446هـ؛ و`/ar/privacy-policy` و`/en/privacy-policy`): للبيانات الشخصية وحقوق صاحب البيانات فقط، بلا بنود حصد أو إعادة نشر.
- **سياسة استخدام البيانات المفتوحة** `https://gaca.gov.sa/open-data-policy` (HTTP 200، 89,952 بايت؛ و`/ar/` و`/en/`): تتيح البيانات المفتوحة (XLS/CSV/JSON/XML) مجانًا وتشترط «عدم تحريف هذه البيانات أو مصدرها»، وعدم الاستخدام لأغراض سياسية/غير مشروعة/عنصرية، و«الإشارة إلى أن مصدرها الهيئة العامة للطيران المدني، مع وضع رابط الموقع الإلكتروني للمؤسسة». ليست ترخيصًا عامًا لتعاميم PDF في `/-/media/Files/PDF/`.
- **اتفاقية مستوى الخدمة** `https://gaca.gov.sa/service-level-agreement` (HTTP 200، 188,437 بايت): «الالتزام بسياسات الخصوصية يُعد شرطًا أساسيًا لاستخدام الموقع» فقط، وليست شروط استخدام.
- **تذييل الرئيسية** (`https://gaca.gov.sa/`): «جميع الحقوق محفوظة للهيئة العامة للطيران المدني ©» و`meta copyright © 2025 General Authority of Civil Aviation`، ويربط فقط `/privacy-policy` و`/secure-usage-policy` و`/site-map-page`.
- المرشحات المسبقة ليست شروط استخدام: `Customer Rights Regulations` و`Customer Rights Circulars` صفحات أنظمة/تعاميم، و`/passenger-rights` و`/ar/passenger-rights` و`/open-data` و`/ar/open-data` و`/service-level-agreement` صفحات محتوى/خدمات، و`/ar/News/abha-airport-winning-consortium-2026` خبر بتاريخ 24 ديسمبر 2026، و`/ar/privacy-policy` سياسة الخصوصية.

## Findings

1. **Robots متسامح:** 0 مسارات مستخدمة محظورة ولا Crawl-delay. لا يوجد سبب لعدم الأهلية من جهة robots، ولا يجوز اعتبار الموقع `compliant` نظرًا للمخاطر الأخرى.
2. **شروط صامتة عن الحصد لكنها ليست رخصة إعادة نشر:** لا بند يمنع scraping/crawling/bots/data mining صراحةً، لكن هناك حظر «تعطيل الخدمة/التأثير على الأداء» و«انتحال هوية» و«تعديل المحتوى دون إذن خطي مسبق»، مع «جميع الحقوق محفوظة» وملكية GACA للمحتوى في النسخة الإنجليزية.
3. **User-Agent مزيف:** `common.UA` = Chrome/122 كامل، والبروفايل `headers=[]` فلا يعرّف t3meem ولا جهة اتصال. هذا شكل من انتحال هوية متصفح ويخالف روح الشفافية، وإن لم يكن بندًا يحظر الطلب الخفيف.
4. **TLS -k فعلي وصامت:** `common.fetch_page` بـ `insecure_fallback=True` يعيد المحاولة بـ `curl -k` عند أخطاء SSL؛ السلسلة ناقصة محليًا (`curl exit 60`)، و`inspection_state.gaca.tls_insecure=true` و`authority_probe.gaca.tls_insecure=true` يثبتان الاستخدام الفعلي. لا يوجد WAF/CAPTCHA/login/paywall bypass ولا ترويسات خفية.
5. **لا فحص برمجي لـ robots/Crawl-delay:** `common.py` و`inspect_websites.py` و`verify_site_profile.py` و`probe_authorities.py` لا تقرأ robots.txt؛ السماح الحالي ناتج عن المسارات المختارة صدفةً.
6. **حمل منخفض لكن بلا مهلة لكل مضيف:** مصدران + حتى صفحتان مكتشفتان (~4 طلبات/دورة)، كاش 900 ثانية، `retries=1`، thread pool 12 على مستوى الجهات (requests gaca نفسها قليلة)، `verify` طلبان force، `probe` طلب واحد. `EXCLUDE_EXT` يمنع تنزيل PDF تلقائيًا.
7. **لا endpoints داخلية مستخدمة:** الحصد من صفحة HTML عامة و`window.lawsData` المضمّن. `GetSubCategories`/`GetCategoryItems` مذكورتان في notes فقط وغير مستخدمتين؛ `sitemap.xml` لا يفيد التعاميم؛ لا RSS/Atom.
8. **لا إعادة نشر حالية لمحتوى gaca:** `_data/circulars.json` و`_data/manual_items.json` بلا عناصر gaca، ولا ملفات في `assets/pdf` أو `assets/html`. البروفايل والوثائق تحفظ روابط وبيانات وصفية وروابط PDF رسمية وصفحات تفاصيل (إسناد/مصدر). أي إعادة استضافة كاملة لاحقة لـ PDF/HTML علنًا تتطلب إذنًا خطيًا مسبقًا أو تبقى link-only.
9. **GLOBAL/SHARED — bawadir.io:** `bawadir_probe.py` يزحف آليًا إلى bawadir.io ويجلب `/en/regulators/gaca`، بينما البند 8 من `https://bawadir.io/en/terms` ينص: «You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure...». خرق صريح ومشترك؛ اللقطة تضم 25 عنصر Press Release لـ gaca. لا يُستخدم لتعيين حكم gaca لأن للجهة بروفايل رسمي مباشر.
10. **arbiter/rufof:** gaca لا يظهر في `_data/arbiter_items.json` ولا في `watch_state.json`؛ لا مكوّنات لهما.

## Verdict

**conditional** — لا يوجد مسار مستخدم محظور في robots.txt ولا منع تعاقدي صريح للحصد/الزحف ولا إعادة نشر حالية لمحتوى gaca. لكن الملف ليس `compliant` لوجود مخاطر موثقة قابلة للمعالجة: User-Agent متصفح مزيف، سقوط تلقائي فعلي إلى `curl -k`، عدم فحص robots/Crawl-delay برمجيًا، شروط ملكية وحقوق نشر تمنع التعديل دون إذن وتعلن جميع الحقوق محفوظة، إضافةً إلى خرق GLOBAL/SHARED لشروط bawadir.io (لا يحدد حكم gaca). لا يوجد أساس لـ `noncompliant` بالنسبة لحاصد gaca الرسمي المباشر.

## Required changes / Mitigations

**تغييرات مطلوبة:**
- استبدال `common.UA` المزيف (Chrome/122) بوكيل وصفي صادق مثل `t3meem-archive/1.0 (+contact)` وعدم إرسال ترويسات تضليل متصفح.
- إضافة قراءة robots.txt وتطبيق RFC 9309 longest-match وCrawl-delay برمجيًا في `common.fetch_page` قبل كل طلب.
- تقييد `insecure_fallback`/`curl -k`: تثبيت سلسلة الشهادة الصحيحة أو حصر الاستثناء في gaca.gov.sa بإقرار وتسجيل صريحين بدل السقوط الصامت العالمي.
- إبقاء gaca link-only (رابط صفحة التفاصيل الرسمية + رابط PDF + بيانات وصفية + إسناد الجهة) وعدم إعادة نشر ملفات PDF أو لقطات HTML كاملة علنًا دون إذن خطي مسبق من الهيئة، وعدم تعديل المحتوى.
- إضافة حد معدل/مهلة مهذبة لكل مضيف مع الإبقاء على الكاش 900 ثانية و`retries=1`، وعدم استدعاء `GetSubCategories`/`GetCategoryItems` ما لم تلزم.
- **GLOBAL/SHARED:** إيقاف `bawadir_probe.py` أو الحصول على إذن خطي مسبق من bawadir.io، وعدم نسخ/إعادة توزيع محتوى bawadir خارج الاستخدام الداخلي وعدم استخدامه لتدريب نماذج AI.

**مخففات:**
- الإبقاء على الحجم الحالي المنخفض (~4 طلبات/دورة، `verify` طلبان، `probe` طلب واحد، بلا تنزيل PDF تلقائيًا) وعدم توسيع الزحف.
- الاكتفاء بطلب GET واحد لصفحة `Category=Circulars` (~860KB) واستخراج `window.lawsData` المضمّن بدل أي API داخلي.
- إبراز الإسناد «الهيئة العامة للطيران المدني» ورابط المصدر/PDF الرسمي في أي عرض، وعدم الإيحاء برعاية رسمية أو استخدام تجاري.
- مراجعة robots.txt والسياسات دوريًا (robots معلن تحديثه 2026-11-12؛ سياسة الخصوصية 14/7/1446هـ) وتسجيل الفحص في `_data/sweep_log.json`.
- الالتزام بشروط `/open-data-policy` (عدم التحريف، عدم الاستخدام السياسي/غير المشروع، الإسناد ورابط الموقع) عند استخدام أي بيانات مفتوحة من gaca.
- فصل مخالفة bawadir المشتركة إلى تدقيق المجمّعات المخصص دون تعليق حكم gaca عليها.

## Evidence quotes

```text
# https://gaca.gov.sa/robots.txt (HTTP 200, text/plain, 3,118 bytes decompressed)
User-agent: *
Allow: /
Disallow: /*?sort=
Disallow: /*?filter=
Disallow: /*?page=
Disallow: /*?utm_
Disallow: /*search?
Disallow: /*Search?
Disallow: /*?print=
Disallow: /*?export=
Disallow: /thank-you
Disallow: /confirmation
Allow: /*.pdf$
User-agent: AhrefsBot
Disallow: /
User-agent: MJ12bot
Disallow: /
Sitemap: https://gaca.gov.sa/sitemap.xml
# لا Crawl-delay؛ التحقق الصارم: curl exit 60 unable to get local issuer certificate
```

```text
# https://gaca.gov.sa/ (HTTP 200 HTML بعد التحويل إلى /ar/)
جميع الحقوق محفوظة للهيئة العامة للطيران المدني ©
meta name="copyright" content="© 2025 General Authority of Civil Aviation"
footer links: /privacy-policy | /secure-usage-policy | /site-map-page
```

```text
# https://gaca.gov.sa/secure-usage-policy (HTTP 200 HTML, 95,250 bytes)
يُحظر على المستخدمين القيام بأي من الممارسات التالية: ... تعطيل أي جانب من جوانب الخدمة أو القيام بأي تصرف يؤثر على أداء الموقع بأي شكل . ... المساهمة في أو استخدام الموقع للوصول إلى أي خدمة أو نظام أو البحث في نقاط الضعف فيه دون تصريح ... انتهاك أي إجراءات أمان أو مصادقة مستخدمة ضمن الموقع . انتحال هوية أي شخص أو جهة .
4.6حقوق الملكية والاختصاص القضائي في المملكة: حقوق الملكية: تُحظر أي تعديلات على محتويات الموقع دون الحصول على إذن خطي مسبق من الهيئة.
```

```text
# https://gaca.gov.sa/en/secure-usage-policy (HTTP 200 HTML)
Intellectual Property Rights: Any modification of the website content is prohibited without prior written consent from the Authority. All trademarks, content, and intellectual property rights remain the property of the General Authority of Civil Aviation (GACA).
```

```text
# https://gaca.gov.sa/open-data-policy (HTTP 200 HTML, 89,952 bytes)
شروط إعادة الاستخدام: يجب على المستخدم عدم تحريف هذه البيانات أو مصدرها. ... يجب عند استخدام هذه البيانات الإشارة إلى أن مصدرها الهيئة العامة للطيران المدني، مع وضع رابط الموقع الإلكتروني للمؤسسة؛ للمحافظة على الملكية الفكرية للبيانات ومصداقيتها وصحة مصدرها.
```

```text
# https://gaca.gov.sa/privacy-policy (HTTP 200 HTML, 108,548 bytes)
يعد استخدامك لهذا الموقع بمثابة موافقة على سياسة الخصوصية للمستخدم. ... تاريخ آخر تحديث تم إجراء آخر تحديث على إشعار الخصوصية بتاريخ (14/7/1446هـ).
```

```text
# https://gaca.gov.sa/service-level-agreement (HTTP 200 HTML, 188,437 bytes)
الالتزام بسياسات الخصوصية يُعد شرطًا أساسيًا لاستخدام الموقع الإلكتروني
```

```text
# https://gaca.gov.sa/terms (HTTP 200 HTML — soft 404)
الهيئة العامة للطيران المدني | 404
خطأ 404 هذه الصفحة غير موجودة
# نفس النتيجة لـ /terms-of-use و/ar/terms و/conditions-of-use و/disclaimer و/copyright
```

```text
# https://gaca.gov.sa/rules-and-regulations-category?searchKey=&Category=Circulars (HTTP 200 HTML, 860,443 bytes)
الهيئة العامة للطيران المدني | الأنظمه واللوائح
281 عنصرًا، 280 مسار PDF فريدًا، 6 أقسام فرعية، window.lawsData.SelectedCategory مضمّن
```

```text
# https://gaca.gov.sa/ar/announcements (HTTP 200 HTML, 100,340 bytes)
الهيئة العامة للطيران المدني | الإعلانات الهامة لآخر التحديثات
5 مسارات PDF فريدة (10 روابط)
```

```text
# https://gaca.gov.sa/-/media/Files/PDF/LawsAndRegulation/Circulars/Air-Transport-Facilitation-Circulars/283.pdf?as=0&hash=535762BD31F53BE88BAC597FF58224B0
HTTP 200 application/pdf, 1,512,307 bytes, %PDF-1.7, 4 pages
# hajj-air-transport-instructions-2027.pdf: HTTP 200 application/pdf, 9,386,842 bytes, %PDF-1.7
```

```text
# https://bawadir.io/en/terms (HTTP 200 HTML)
8. Acceptable use You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.
```

```text
# https://bawadir.io/robots.txt (HTTP 200 text/plain, 283 bytes)
User-agent: *
Allow: /
Disallow: /api/
Disallow: /en/signin
...
Disallow: /en/browse?
Disallow: /*?*partial=
Disallow: /*?*count=
# لا Crawl-delay؛ مسارات /en/regulators/gaca مسموحة في robots لكن شروط البند 8(b) تحظر الزحف الآلي
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id gaca
```