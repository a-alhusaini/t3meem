# ToS & robots audit — saip (الهيئة السعودية للملكية الفكرية)

- **id:** `saip`
- **authority:** الهيئة السعودية للملكية الفكرية
- **listing:** https://saip.gov.sa/
- **audited:** 2026-12-26
- **verdict:** **noncompliant** (English Terms and Conditions §5(c) expressly prohibit “use automated systems to access the site”; Arabic terms also restrict copying/redistribution/public or commercial use without prior written approval)

## Approach

راجعنا `_data/fetch_profiles/saip.json`، `docs/fetch/saip.md`، مدخل `saip` في `_data/authorities.json`، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، `_data/feeds.json`، `_data/authority_probe.json`، `_data/inspection_state.json`، `_data/sweep_log.json`، `_data/coverage.json`، `_data/bawadir_window.json`، `_data/arbiter_items.json`، `_data/watch_state.json`، و`_data/circulars.json`/`_data/manual_items.json`. وفُحصت السكربتات المطلوبة: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، إضافة إلى `probe_authorities.py` و`bawadir_probe.py` (لأن `saip` يظهر في لقطة bawadir) و`harvest_arbiter.py`/`watch_indexes.py` (لا يظهر لهما أثر لـ saip). جرى كل الفحص الحي عبر `curl` وPython بوكيل `common.UA` (Chrome/122 المزيف) ودون `-k`. لم يُعدَّل أي سكربت أو بروفايل.

**جرد المسارات الفعلية:**

- **`_data/fetch_profiles/saip.json` → `fetch_urls` (kind=section):**
  - `https://saip.gov.sa/ar/resources/lows-and-regulations/systems-and-regulations` — HTTP 200 `text/html` (314,709 bytes في `verify_site_profile.py --live`)، 27 قيمة `durationDateValue` و66 إشارة `/api/proxy-file`.
  - `https://saip.gov.sa/ar/media-center/media-library/media-center` — HTTP 200 `text/html` (445,688 bytes في `--live`)، حمولة Next.js RSC فيها `publishDate`.
- **روابط PDF والأخبار المكتشفة في البروفايل:** `https://saip.gov.sa/api/proxy-file?path=%2Fsites%2Fdefault%2Ffiles%2Fsaip_legal%2Fdocuments%2FPolicy.pdf&action=download` (HTTP 200 `application/pdf`، 1,151,060 bytes، يبدأ `%PDF-1.4`)، وصفحات الأخبار `/ar/media-center/media-library/media-center/3177` و`3166` و`3140` و`3115` (مثال 3177: HTTP 200 `text/html`). النسخة الإنجليزية `https://www.saip.gov.sa/en/resources/lows-and-regulations/systems-and-regulations` تعيد HTTP 200.
- **الإدراج والفحص الدوري:** `https://saip.gov.sa/` يحوّل 200 إلى `https://saip.gov.sa/ar`؛ `inspection_state.json` سجّل `/ar` و`/ar/resources/lows-and-regulations/systems-and-regulations` و`/ar/media-center/branding` (HTTP 200)؛ `probe_authorities.py` يجلب رابط الإدراج؛ `verify_site_profile.py` يجلب مصادر البروفايل؛ `inspect_websites.py` يجلب المصادر ثم حتى صفحتين داخليتين مكتشفتين؛ `monitor.py`/`ci.sh` يشغّلان الفحص دوريًا؛ `coverage_audit.py` يعامل saip كفحص يدوي `auth:saip` بلا طلب شبكي.
- **Sitemaps:** `https://saip.gov.sa/sitemap.xml` و`https://www.saip.gov.sa/sitemap.xml` يعيدان HTTP 200 `application/xml`، 228,601 bytes، 506 روابط لصفحات ثابتة فقط (تضم `/ar/terms-conditions` و`/en/terms-conditions`) دون تفاصيل أخبار أو PDF؛ معلن في robots.txt وغير مستخدم في `fetch_urls`.
- **JSON/API:** `https://saip.gov.sa/api/search?searchKey=...&page=1&lang=ar&type=news&items_per_page=10` يعيد HTTP 200 `application/json` (مثال `تعميم`: `{"data":[],...}`)؛ API بحث عام بروكسي للخادم الخارجي وليس قائمة تعاميم. لا SharePoint `_api` ولا `_next/data` ولا Strapi ولا search proxy آخر. المضيف `externalportal-backend-production.saip.gov.sa` يعيد 403 مباشرةً وغير مستخدم.
- **RSS/Atom/feeds:** `_data/feeds.json` بلا أي خلاصة saip؛ `/rss.xml` يعيد HTTP 200 HTML وليس XML، `/ar/rss.xml` و`/feed` يعيدان 404.
- **المجمّعات:** `_data/bawadir_window.json` يضم 3 عناصر `regulator=saip` (Press Releases، مصادرها `saip.gov.sa/en/media-center/media-library/media-center/3167` و`3080` و`3079`)؛ `bawadir_probe.py` يجلب `https://bawadir.io/en/regulators` و`/en/regulators/saip?from=2026-09-21&to=2026-12-22&sort=newest` (حتى 4 صفحات لكل جهة، 8 خيوط). لا توجد عناصر saip في `_data/arbiter_items.json` أو `_data/watch_state.json` (rufof).
- **الأرشيف:** صفر عناصر/ملفات من `saip.gov.sa` في `_data/circulars.json` و`_data/manual_items.json` ولا أصول saip في المستودع؛ لا توجد إعادة استضافة حالية.

## Robots.txt

`https://saip.gov.sa/robots.txt` → **HTTP 200** (`text/plain; charset=UTF-8`، 122 bytes، `Last-Modified: Thu, 17 Dec 2026 16:48:22 GMT`):

```text
# *
User-agent: *
Allow: /

# Host
Host: https://www.saip.gov.sa

# Sitemaps
Sitemap: https://www.saip.gov.sa/sitemap.xml
```

`https://www.saip.gov.sa/robots.txt` → **HTTP 200** بنفس المحتوى (122 bytes). `https://externalportal-backend-production.saip.gov.sa/robots.txt` → **HTTP 403** `Request forbidden by administrative rules` (غير مستخدم).

- **Crawl-delay:** لا يوجد (`null`).
- **تقييم RFC 9309 longest-match:** المجموعة الوحيدة `User-agent: *` مع `Allow: /` بلا أي `Disallow`، لذلك لا يوجد أي مسار محظور لأي UA بما فيه `common.UA` (Chrome/122). جميع المسارات المستخدمة مسموحة: صفحتا الأنظمة واللوائح والمركز الإعلامي، `/api/proxy-file`، صفحات تفاصيل الأخبار، `/api/search`، `/ar`، `/ar/media-center/branding`، `/sitemap.xml`، وروابط www. **لا يوجد أي مسار Disallowed.**
- **TLS:** `saip.gov.sa` و`www.saip.gov.sa` يتحققان دون `-k` (`ssl_verify_result=0`)؛ `common.fetch_page` يملك `insecure_fallback=True` عامًا لكنه لم يُستدعَ هنا.

## Terms of Service

الصفحات الرسمية الحية المرتبطة من التذييل (عربي/إنجليزي) وفي sitemap:

- **`https://saip.gov.sa/en/terms-conditions`** — HTTP 200، `text/html`، 49,616 bytes، **Terms and Conditions** (مربوطة من تذييل `/en`).
- **`https://saip.gov.sa/ar/terms-conditions`** — HTTP 200، `text/html`، 59,786 bytes، **الشروط والأحكام** (مربوطة من تذييل `/ar`).
- **`https://saip.gov.sa/ar/cookies`** — HTTP 200، 67,729 bytes، **ملفات تعريف الارتباط والخصوصية** (تكرر قيود حقوق الهيئة والحمل غير المعقول).
- **`https://saip.gov.sa/ar/privacy-policy`** و**`/en/privacy-policy`** — HTTP 200، لكن الصفحتين تعرضان فعليًا محتوى **إمكانية الوصول/Accessibility** لا سياسة خصوصية منفصلة، ولا تمنحان ترخيص حصد.
- **`https://saip.gov.sa/ar/service-level-agreement`** — HTTP 200، اتفاقية مستوى خدمة ولا ترخّص الحصد.
- **`https://saip.gov.sa/ar/resources/tools-and-research/open-data`** — HTTP 200، 58,154 bytes، صفحة البيانات المفتوحة؛ روابط «عرض الملف/تحميل سياسة استخدام البيانات المفتوحة» تشير إلى `#`، والصفحة تحيل إلى منصة `open.data.gov.sa`؛ لا ترخّص ملفات الأنظمة/الأخبار PDF.
- **`https://saip.gov.sa/ar/resources/tools-and-research/data-sharing`** — HTTP 200، نموذج طلب مشاركة بيانات وليس صفحة شروط.

**النتائج الحاسمة:**

- **النسخة الإنجليزية** تنص صراحة في البند 4: «You may access the content for personal, non-commercial use only»، وفي البند 5: «You agree not to: ... (c) use automated systems to access the site; (d) interfere with or disrupt the website or its servers.» هذه **عبارة صريحة تمنع الوصول الآلي** إلى موقع الهيئة، وتنطبق على طلبات `curl` الآلية التي يقوم بها البروفايل والسكربتات.
- **النسخة العربية** لا تستخدم لفظ «آلي» لكنها في «سادساً: حقوق الهيئة» تمنع «بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو استنساخ أو تحميل أو إعلان أو نقل أو توزيع أو العرض بصورة علنية أو تحرير أو إنشاء أعمال مشتقة ... للجمهور أو لأغراض تجارية، دون الحصول على الموافقة الخطية المسبقة من إدارة البوابة»، وفي أولاً/5-6 تمنع «استخدام أي وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح للبوابة» و«أي إجراء يفرض حملا غير معقول أو كبير»، وفي «الاستخدام الآمن» تمنع «تعطيل أي جانب من جوانب الخدمة» و«عمليات مسح الثغرات الأمنية» و«انتهاك أي إجراءات أمان أو مصادقة».
- لا توجد شروط API منشورة؛ `/api/proxy-file` و`/api/search` مساران عامان رسميان يستدعيهما الموقع نفسه، وليسا endpoint داخليًا مخفيًا.

## Findings

1. **Robots متسامح:** `robots.txt` على `saip.gov.sa` و`www.saip.gov.sa` يحتوي `User-agent: * / Allow: /` فقط بلا Disallow أو Crawl-delay؛ جميع المسارات المستخدمة مسموحة وفق RFC 9309.
2. **منع صريح للوصول الآلي في الشروط:** البند 5(c) الإنجليزي «use automated systems to access the site» يمنع الجلب الآلي صراحةً. وجود نسخة عربية أوسع/مختلفة لا يلغي الشروط الإنجليزية الرسمية المتاحة والمربوطة من الموقع؛ أي استمرار آلي يحتاج إذنًا كتابيًا/توضيحًا من الهيئة.
3. **قيود حقوق النشر:** الشروط العربية تمنع النسخ/الاستنساخ/التحميل/النشر/التوزيع/العرض العلني أو التجاري دون موافقة خطية مسبقة، والإنجليزية تقصر الوصول على الاستخدام الشخصي غير التجاري. الأرشيف حاليًا بلا أي عنصر saip فلا إعادة استضافة قائمة، لكن أي أرشفة كاملة لـ PDF/HTML علنًا لاحقًا قد تخالف هذه البنود.
4. **سلوك الجالب:** `common.UA` متصفح Chrome/122 مزيف غير وصفي ولا يعرّف t3meem؛ البروفايل يضيف `Accept-Language: ar,en;q=0.8` ويستخدم curl آليًا. `common.fetch_page` لا يفحص `robots.txt`/`Crawl-delay` برمجيًا، و`insecure_fallback=True` يسقط إلى `curl -k` عند خطأ شهادة (لم يُستخدم مع saip لأن TLS متحقق). لا تجاوز WAF/CAPTCHA/تسجيل دخول/paywall ولا ترويسات خفية. الوتيرة منخفضة: مصدران + حتى صفحتين مكتشفتين، كاش 900s، `retries=1`، timeout 20–35s، معالجة متسلسلة لكل جهة.
5. **`/api/proxy-file` vs internal endpoints:** مسار عام رسمي لروابط PDF المضمنة في HTML (HTTP 200 `application/pdf` 1,151,060 bytes)، وليس SharePoint `_api` أو `_next/data` أو Strapi؛ ومع ذلك إعادة نشر الملفات الكاملة علنًا مسألة حقوق نشر منفصلة.
6. **API/الخلاصات:** `/api/search` بحث JSON عام وليس قائمة كاملة؛ لا RSS/Atom في `feeds.json`؛ `sitemap.xml` 506 روابط ثابتة فقط.
7. **مكوّن المجمّع bawadir:** لقطة `_data/bawadir_window.json` تضم 3 عناصر `regulator=saip`، و`bawadir_probe.py` يجلب bawadir.io آليًا عبر `common.fetch` بوكيل Chrome/122 و8 خيوط. شروط Bawadir §8(b) تمنع صراحة «scrape, crawl, or use any robot or automated means to access the Service» و§8(a) تمنع copy/republish/redistribute خارج الاستخدام الداخلي. **GLOBAL/SHARED:** هذه مخالفة لمجمّع bawadir ولا تُستخدم وحدها لتحديد حكم saip؛ saip لديه جالب رسمي مباشر فلا ينطبق استثناء الاعتماد الحصري على المجمّع.

## Verdict

**noncompliant** — robots.txt يسمح بكل المسارات ولا يوجد Crawl-delay، لكن الشروط والأحكام الإنجليزية الرسمية لموقع الهيئة (`/en/terms-conditions` البند 5(c)) تمنع صراحةً «use automated systems to access the site»، والجالب الرسمي والسكربتات الدورية تقوم بوصول آلي عبر curl. كما تقيد الشروط العربية النسخ/التوزيع العلني أو التجاري دون موافقة خطية مسبقة. لا توجد إعادة استضافة حالية (صفر عناصر saip في الأرشيف)، لكن المنع الصريح للوصول الآلي وحده كافٍ لعدم الامتثال. يُضاف إليه اكتشاف GLOBAL/SHARED مستقل بمخالفة شروط Bawadir في `bawadir_probe.py` لا يغيّر حكم saip المباشر.

## Required changes / Mitigations

**تغييرات مطلوبة:**
- إيقاف جميع عمليات الجلب الآلي لموقع `saip.gov.sa` (البروفايل، `inspect_websites.py`، `verify_site_profile.py --live`، `probe_authorities.py`، ومهام `monitor.py`/`ci.sh`) فورًا حتى الحصول على إذن كتابي/ترخيص من الهيئة (`legal@saip.gov.sa`) أو تحديث الشروط بما يسمح صراحةً بالوصول الآلي؛ إلى ذلك الحين يُدار saip كفحص يدوي موثق.
- تحديث `_data/fetch_profiles/saip.json` (أو تعطيله) ليعكس حالة blocked/manual بسبب منع الشروط الإنجليزية للأنظمة الآلية، وعدم استخدامه في أي طلب شبكي آلي.
- استبدال `common.UA` (Chrome/122) بوكيل وصفي مثل `t3meem-archive/1.0 (+contact/URL)` وعدم انتحال متصفح.
- إضافة فحص `robots.txt` وفق RFC 9309 (مطابقة UA + longest-match) واحترام `Crawl-delay` برمجيًا في `common.fetch_page` واستخدامه في سكربتات الفحص.
- جعل `insecure_fallback` صريحًا ومسجلًا لكل مضيف أو تعطيله افتراضيًا بدل `curl -k` الصامت.
- عدم إعادة نشر ملفات PDF أو لقطات HTML كاملة من `saip.gov.sa` علنًا دون موافقة خطية مسبقة؛ الاكتفاء بالبيانات الوصفية/مقتطف قصير مع رابط المصدر الرسمي وإسناد «الهيئة السعودية للملكية الفكرية» وحفظ إشعار حقوق النشر، ومنع أي استخدام تجاري.
- **GLOBAL/SHARED (bawadir):** إيقاف `bawadir_probe.py` أو الحصول على إذن كتابي من Bawadir قبل الجلب الآلي، وعدم إعادة نشر محتوى bawadir خارج الاستخدام الداخلي، واستبدال UA المزيف وفرض robots/Crawl-delay؛ هذا بند لمجمّع bawadir المستقل.

**تخفيفات حالية:**
- إبقاء saip ضمن الفحص اليدوي فقط (`auth:saip` في `coverage_audit.py`) واستثناؤه من الفحص الآلي إلى حين الإذن الكتابي.
- مراسلة الهيئة عبر `legal@saip.gov.sa` أو إدارة البوابة لطلب إذن/ترخيص مكتوب للوصول الآلي والأرشفة غير التجارية مع الإسناد، وحفظ الرد في سجل التدقيق.
- إن مُنح إذن: الإبقاء على وتيرة منخفضة (مصدران + صفحات قليلة، كاش 900s، `retries=1`، timeout 20–35s، معالجة متسلسلة)، وعدم تجاوز CAPTCHA/تسجيل الدخول/WAF، وعدم تنزيل PDF آليًا أثناء الفحص (`EXCLUDE_EXT`)، واحترام robots/Crawl-delay.
- اعتبار شروط البيانات المفتوحة غير قابلة للتطبيق على ملفات الأنظمة/الأخبار PDF، ومراجعة `/en/terms-conditions` و`/ar/terms-conditions` دوريًا لرصد أي تحديث يرفع قيد الأنظمة الآلية.

## Evidence quotes

```text
# https://saip.gov.sa/robots.txt (HTTP 200, text/plain, 122 bytes, Last-Modified Thu, 17 Dec 2026 16:48:22 GMT)
# *
User-agent: *
Allow: /

# Host
Host: https://www.saip.gov.sa

# Sitemaps
Sitemap: https://www.saip.gov.sa/sitemap.xml
```

```text
# https://www.saip.gov.sa/robots.txt (HTTP 200, text/plain, 122 bytes)
User-agent: *
Allow: /
```

```text
# https://externalportal-backend-production.saip.gov.sa/robots.txt (HTTP 403; host unused)
<html><body><h1>403 Forbidden</h1>
Request forbidden by administrative rules.
</body></html>
```

```text
# https://saip.gov.sa/en/terms-conditions (HTTP 200, text/html, 49,616 bytes; linked from /en footer and sitemap)
4. License All content on this website (text, graphics, logos, images, audio clips, and software) is the property of SAIP or its licensors and is protected by intellectual property laws. You may access the content for personal, non-commercial use only. 5. User Conduct You agree not to: (a) use the website unlawfully; (b) attempt unauthorized access; (c) use automated systems to access the site; (d) interfere with or disrupt the website or its servers.
```

```text
# https://saip.gov.sa/ar/terms-conditions (HTTP 200, text/html, 59,786 bytes; linked from /ar footer)
سادساً: حقوق الهيئة ... لا يجوز لك بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو استنساخ أو تحميل أو إعلان أو نقل أو توزيع أو العرض بصورة علنية أو تحرير أو إنشاء أعمال مشتقة من أي مواد أو محتويات من هذه البوابة للجمهور أو لأغراض تجارية، دون الحصول على الموافقة الخطية المسبقة من إدارة البوابة.
أولاً: ... 5. عدم استخدام أي وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح للبوابة. 6. عدم القيام بأي إجراء يفرض حملا غير معقول أو كبير بصورة غير مناسبة على البنية للبوابة.
الاستخدام الآمن: ... العمل على تعطيل أي جانب من جوانب الخدمة، بالإضافة إلى عمليات البحث بنقاط الضعف على الموقع الإلكتروني دون تصريح على سبيل المال لا الحصر عمليات مسح الثغرات الأمنية، أو انتهاك أي إجراءات أمان أو مصادقة مستخدمة ضمن الموقع.
```

```text
# https://saip.gov.sa/ar/cookies (HTTP 200, text/html, 67,729 bytes)
لا يجوز لك بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو رفع أو الإعلان عن أو نقل أو توزيع أو عرض علنًا أو تحرير أو إنشاء أعمال مشتقة من أي مواد أو محتويات من هذه البوابة، دون الحصول على موافقة خطية مسبقة من إدارة البوابة.
عدم اتخاذ أي إجراء يفرض حملًا غير معقول أو غير متناسب على بنية البوابة.
```

```text
# https://saip.gov.sa/ar/resources/tools-and-research/open-data (HTTP 200, text/html, 58,154 bytes)
تعمل الهيئة السعودية للملكية الفكرية على تعزيز مستوى الشفافية من خلال تبني ممارسات البيانات المفتوحة ...
أقر بالاطلاع والموافقة على سياسة استخدام البيانات المفتوحة وسياسة الخصوصية المنشورتين في الموقع ...
انتقل إلى منصة البيانات المفتوحة الوطنية https://open.data.gov.sa/ar/publishers/4c0cbbcc-3bb8-4e5f-aeb6-ba0d20adbf48
# policy links on the page point to "#"
```

```text
# https://saip.gov.sa/api/proxy-file?path=%2Fsites%2Fdefault%2Ffiles%2Fsaip_legal%2Fdocuments%2FPolicy.pdf&action=download
HTTP 200 application/pdf, content-length: 1151060, content-disposition: attachment; filename="Policy.pdf", starts %PDF-1.4, ssl_verify_result=0
```

```text
# https://saip.gov.sa/ar/resources/lows-and-regulations/systems-and-regulations (HTTP 200, verify --live bytes 314,709)
27 durationDateValue, 66 /api/proxy-file references

# https://saip.gov.sa/ar/media-center/media-library/media-center (HTTP 200, verify --live bytes 445,688)
publishDate payload with news detail links /ar/media-center/media-library/media-center/<id>
```

```text
# https://saip.gov.sa/api/search?searchKey=%D8%AA%D8%B9%D9%85%D9%8A%D9%85&page=1&lang=ar&type=news&items_per_page=10 (HTTP 200, application/json)
{"data":[],"_debug":{"branch":"ok","endpoint":"https://externalportal-backend-production.saip.gov.sa/api/search?searchKey=%D8%AA%D8%B9%D9%85%D9%8A%D9%85&page=1&lang=ar&type=news","backendStatus":200,"itemCount":0}}
```

```text
# https://saip.gov.sa/sitemap.xml (HTTP 200, application/xml, 228,601 bytes; www.same)
506 <loc> entries; static pages only, includes /ar/terms-conditions and /en/terms-conditions
```

```text
# https://bawadir.io/robots.txt (HTTP 200, text/plain, 283 bytes; no Crawl-delay)
User-agent: *
Allow: /
Disallow: /api/
Disallow: /en/signin
...
Disallow: /*?*partial=
Disallow: /*?*count=
```

```text
# https://bawadir.io/en/terms (HTTP 200, 7,743 bytes, Effective 29 August 2026)
8. Acceptable use You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.
```

```text
# https://bawadir.io/en/regulators/saip (HTTP 200, 8,090 bytes; _data/bawadir_window.json has 3 regulator=saip items)
12 instruments tracked · Last December 17, 2026 · Official site →
sources: https://saip.gov.sa/en/media-center/media-library/media-center/3167, .../3080, .../3079
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id saip
```

Live profile proof (passing before audit): `python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id saip --live`
