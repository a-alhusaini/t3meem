# ToS & robots audit — tga (الهيئة العامة للنقل)

- **id:** `tga`
- **authority:** الهيئة العامة للنقل
- **listing:** https://tga.gov.sa/ar/activities-services/maritime-circulars
- **audited:** 2026-12-26
- **verdict:** **conditional** (robots.txt allows all in-use paths and no express scraping ban exists, but ToS limits content to personal use/prohibits commercial use without a licence, UA is a spoofed browser, and robots/Crawl-delay are not enforced programmatically)

## Approach

راجعنا `_data/fetch_profiles/tga.json`، `docs/fetch/tga.md`، مدخل `tga` في `_data/authorities.json`، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، `_data/feeds.json`، `_data/authority_probe.json`، `_data/inspection_state.json`، `_data/coverage.json`، `_data/circulars.json`، `_data/manual_items.json`، ولقطات المجمّعات (`_data/bawadir_window.json`، `_data/arbiter_items.json`، `_data/watch_state.json`). وفُحصت السكربتات: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، إضافة إلى `probe_authorities.py` (يجلب قائمة الإدراج) و`ci.sh`. جرى كل الفحص الحي عبر `curl` وPython مع `User-Agent` الخاص بـ `common.UA` (Chrome/122) وبدون `-k`. لم يُعدَّل أي سكربت أو بروفايل.

**جرد المسارات الفعلية (المضيف المباشر: `tga.gov.sa`):**

- **`_data/fetch_profiles/tga.json` → `fetch_urls`:**
  - `https://tga.gov.sa/ar/MediaCenter/MediaContent?page=1&recordId=27&recordType=ActivitiesServices&isFile=true&sortType=descending&pagesize=100` (`kind: section`، ترويسة `X-Requested-With: XMLHttpRequest`) — HTTP 200 بعد تحويل 301 إلى `/ar/media-center/media-content?...`، `text/html`، 222,522 bytes، 84 رابط `/ar/WebSiteFile/<guid>`.
  - `https://tga.gov.sa/ar/activities-services/maritime-circulars` (`kind: listing`) — HTTP 200، `text/html`، 49,622 bytes، العنوان «التعليمات والتعاميم».
- **روابط ملفات PDF:** `https://tga.gov.sa/ar/WebSiteFile/<guid>` (مثال `1e6e52cb-236c-410b-a0dd-7f6bd0d42322`) — HTTP 200 `application/pdf`، 77,872 bytes، يبدأ `%PDF-1.4`، مع ترويسة `X-Robots-Tag: noindex, nofollow` (ليست قاعدة robots.txt).
- **`_data/authorities.json` والإدراج/الفحص:** `inspect_websites.py` يبني `sources` من `fetch_urls` ويجلب كل مصادر البروفايل ثم حتى صفحتين داخليتين مكتشفتين؛ `verify_site_profile.py --live` يجلب مصادر البروفايل؛ `monitor.py`/`ci.sh` يشغّلان `inspect_websites.py` دوريًا؛ `probe_authorities.py` يجلب صفحة الإدراج. الصفحات الداخلية المسجلة في `inspection_state`: `https://tga.gov.sa/ar/activities-services/maritime-circulars` (200، 49,622 bytes)، `https://tga.gov.sa/ar/regulations` (200، 49,491 bytes)، `https://tga.gov.sa/ar/media-center/news` (200، 48,448 bytes).
- **sitemap:** `https://tga.gov.sa/sitemap.xml` — HTTP 200 `application/xml`، 42,271 bytes، 983 رابطًا؛ معلن في robots.txt ويضم صفحة maritime-circulars فقط دون تفاصيل/ملفات PDF، وغير مستخدم في الجلب النشط. `www.tga.gov.sa` يحوّل 301 إلى `tga.gov.sa` لـ robots.txt وsitemap وصفحة القسم.
- **غير موجود/غير مستخدم:** لا RSS/Atom (ولا مدخل tga في `feeds.json`)، لا SharePoint `_api`، لا `_next/data`، لا Strapi، لا search proxy. الطلب الوحيد الخاص هو AJAX الرسمي لصفحة القسم نفسها.
- **المجمّعات:** لا توجد عناصر tga في `_data/bawadir_window.json` (1,478 عنصرًا، لا `regulator=tga` ولا مصدر `tga.gov.sa`)، ولا في `_data/arbiter_items.json` (21 عنصرًا)، ولا في `_data/watch_state.json` (rufof)؛ لذلك لا يوجد مكوّن مجمّع في هذا التدقيق. `coverage_audit.py` يعامل tga كفحص يدوي `auth:tga` بلا طلب شبكي.
- **الأرشيف:** صفر عناصر مصدرها `tga.gov.sa` في `_data/circulars.json` و`_data/manual_items.json`، ولا ملفات/أصول tga في المستودع؛ لا توجد إعادة استضافة حالية.

## Robots.txt

`https://tga.gov.sa/robots.txt` → **HTTP 200** (`text/plain`، 62 bytes مع BOM، `Last-Modified: Wed, 05 Aug 2026 07:52:56 GMT`):

```text
Sitemap: https://www.tga.gov.sa/sitemap.xml
```

`https://www.tga.gov.sa/robots.txt` → **HTTP 301** إلى `https://tga.gov.sa/robots.txt` بنفس المحتوى.

- **Crawl-delay:** لا يوجد (`null`).
- **تقييم RFC 9309 longest-match:** الملف لا يحتوي أي مجموعة `User-agent` ولا أي `Allow` أو `Disallow`؛ لذلك لا توجد قاعدة مطبقة على أي UA (بما في ذلك `common.UA` = Chrome/122 وأي UA افتراضي/مخصص)، والافتراضي مسموح. **جميع المسارات المستخدمة مسموحة:** `/ar/MediaCenter/MediaContent` (المحوّل إلى `/ar/media-center/media-content`)، `/ar/activities-services/maritime-circulars`، `/ar/WebSiteFile/<guid>`، `/ar/regulations`، `/ar/media-center/news`، و`sitemap.xml`. لا يوجد أي مسار Disallowed.
- **TLS:** `tga.gov.sa` يتحقق دون `-k`؛ `verify_site_profile.py --live` و`inspection_state` يسجلان `tls_insecure=false`. `common.fetch_page` يملك `insecure_fallback=True` عامًا لكنه لم يُستدعَ هنا.

## Terms of Service

الصفحات الرسمية الحية في تذييل الصفحة الرئيسية/القسم:

- **`https://tga.gov.sa/ar/terms-of-use`** — HTTP 200، `text/html`، 50,757 bytes، العنوان **«شروط الاستخدام | الهيئة العامة للنقل»**.
- **`https://tga.gov.sa/en/terms-of-use`** — HTTP 200، `text/html`، 47,270 bytes، Terms of Use.
- **`https://tga.gov.sa/ar/safe-use-policy`** و**`/en/safe-use-policy`** — HTTP 200، 49,924 / 46,628 bytes، **«سياسة الاستخدام الآمن»** / Safe Use Policy.
- **`https://tga.gov.sa/ar/privacy-policy`** و**`/PrivacyPolicy`** — HTTP 200 (الأخير يحوّل إلى `/ar/privacy-policy`)، 64,146 bytes، **«سياسة الخصوصية»** (بيانات شخصية).
- **`https://tga.gov.sa/ar/knowledge-center/open-data`** — HTTP 200، 71,636 bytes، **«البيانات المفتوحة»**.
- المرشحات الأخرى ليست شروطًا: `/ar/knowledge-center/right-obligations` (200، 63,342 bytes) صفحة حقوق والتزامات المستفيدين؛ `/ar/knowledge-center/open-data/open-data-collection` (200، 50,981 bytes) صفحة مجموعات البيانات؛ `/ar/e-participation-policy` (200، 49,993 bytes) سياسة المشاركة الإلكترونية؛ `/ar/service-level-agreement` (200، 60,093 bytes) جدول اتفاقية مستوى الخدمة؛ وطلبا `/eservices/ar/data-sharing-request` و`/eservices/ar/information-access-request` يحوّلان إلى تسجيل دخول `tsso.tga.gov.sa/Account/Login` وليسا صفحة شروط.

**النتائج:** لا يوجد نص صريح يمنع الحصد/الزحف/الروبوتات/data mining (search عن `scrap|crawl|robot|bot|harvest|automated|زحف|حصد|روبوت` لم يجد سوى تعريفات البيانات الشخصية والقراءة الآلية للبيانات المفتوحة). لكن:

- **شروط الاستخدام** تقول إن البوابة «متاحة لاستخدامك الشخصي» / «available for your personal use»، وتنص: «عليك ألّا تستخدم أي جزء من أجزاء محتوى موقع وبوابات الهيئة لأغراض تجارية دون الحصول على ترخيص بذلك من الهيئة العامة للنقل»، وتشترط «الاحتفاظ بجميع حقوق التأليف والنشر وغيرها من الإشعارات على أي محتوى تم الحصول عليه من خلال الموقع».
- **سياسة الاستخدام الآمن** تمنع «الوصول إلى أي خدمة أو نظام أو البحث في نقاط الضعف فيه دون تصريح… عمليات مسح الثغرات الأمنية أو اختبار الاختراق»، و«تعطيل أي جانب من جوانب الخدمة أو التدخل فيه أو التحايل عليه؛ أو انتهاك أي إجراءات أمان أو مصادقة»، و«أي سرقة للموارد».
- **شروط البيانات المفتوحة** تسمح بالاطلاع والاستخدام والدراسات وتشترط الإشارة إلى المصدر برابط الهيئة، وعدم تحريف البيانات، وعدم الإيحاء بأن المستخدم جهة رسمية، وعدم القيام بحمل غير معقول أو كبير على البنية التحتية؛ وهي تخص بيانات المنصة المفتوحة وليس ملفات التعاميم PDF.

## Findings

1. **Robots متسامح:** `robots.txt` يحتوي سطر Sitemap فقط بلا أي Disallow وCrawl-delay؛ جميع المسارات المستخدمة مسموحة لكل UA وفق RFC 9309، ولا يوجد أي مسار Disallowed.
2. **لا منع صريح للحصد:** الشروط لا تمنع scraping/crawling/bots/data mining بعبارة صريحة. نعم هناك قيود على الاستخدام الشخصي/التجاري وحفظ إشعارات حقوق النشر، ومنع الوصول غير المصرح به/المسح الأمني/التعطيل/سرقة الموارد؛ استخدامنا لصفحات عامة دون تسجيل دخول وبوتيرة منخفضة لا يخرق هذه البنود، لكن إعادة النشر التجاري أو العلني الكامل دون ترخيص قد يخرقها.
3. **السلوك:** `common.UA` متصفح Chrome/122 مزيف غير وصفي ولا يعرّف t3meem؛ لا يوجد UA مخصص في البروفايل. `common.fetch_page` لا يفحص `robots.txt`/`Crawl-delay` برمجيًا، رغم أن النتيجة الحالية مسموحة. `insecure_fallback=True` يسقط تلقائيًا إلى `curl -k` عند أخطاء شهادة (لم يُستخدم مع `tga.gov.sa` لأن TLS صالح). ولا يوجد تجاوز WAF/CAPTCHA/تسجيل دخول/paywall ولا ترويسات خفية؛ ترويسة `X-Requested-With` هي ما يستدعيه الموقع نفسه. الوتيرة منخفضة: مصدران في `fetch_urls` (أحدهما `pagesize=100` يجلب 84 تعميمًا في طلب واحد) + حتى صفحتين مكتشفتين، كاش 900 ثانية، `retries=1`، timeout 20–35 ثانية، معالجة متسلسلة لكل جهة، و`EXCLUDE_EXT` يمنع تنزيل PDF تلقائيًا.
4. **لا إعادة استضافة حالية:** الأرشيف لا يحوي أي عنصر/ملف من `tga.gov.sa`، فلا يوجد نشر PDF/HTML كامل للهيئة الآن. أي إضافة مستقبلية يجب أن تكتفي بالبيانات الوصفية/الرابط مع الإسناد وحفظ إشعار حقوق النشر أو تحصل على ترخيص قبل النشر العلني الكامل.
5. **sitemap:** 983 رابطًا ويضم صفحة maritime-circulars فقط دون تفاصيل/ملفات PDF، ومعلن في robots.txt لكنه غير مستخدم في الجلب النشط.
6. **لا مجمّعات:** لا توجد عناصر tga في bawadir أو arbiter أو rufof، و`feeds.json` بلا خلاصة tga.
7. **الأرشيف والبيانات الوصفية:** `_data/authority_probe.json` يصنف tga `direct-html`؛ `coverage_audit.py` يعاملها كفحص يدوي `auth:tga`.

## Verdict

**conditional** — لا تعارض مع robots.txt (كل المسارات مسموحة، بلا Crawl-delay) ولا منع صريح للحصد/الزحف في الشروط، والوتيرة منخفضة، ولا توجد إعادة استضافة حالية لمحتوى الهيئة. لكن المخاطر منخفضة وقابلة للإدارة: User-Agent منتحل لمتصفح، غياب فحص robots/Crawl-delay برمجيًا، سقوط TLS تلقائي عام إلى `-k` (غير مستخدم هنا)، وشروط الاستخدام تقصر المحتوى على الاستخدام الشخصي وتمنع الاستخدام التجاري دون ترخيص وتشترط حفظ إشعارات حقوق النشر.

## Required changes / Mitigations

**تغييرات موصى بها:**
- استبدال `common.UA` (Chrome/122) بوكيل وصفي مثل `t3meem-archive/1.0 (+contact/URL)` وعدم انتحال متصفح.
- إضافة فحص `robots.txt` وفق RFC 9309 (مطابقة UA + longest-match) واحترام `Crawl-delay` قبل الطلبات في `common.fetch_page`، واستخدامه في `inspect_websites.py` و`verify_site_profile.py` و`probe_authorities.py`.
- جعل `insecure_fallback` صريحًا ومسجلًا لكل مضيف أو تعطيله افتراضيًا بدل `curl -k` الصامت.
- قبل إضافة أي تعميم tga للأرشيف: عدم إعادة نشر PDF/HTML كامل علنًا دون ترخيص/إذن من الهيئة، والاكتفاء بالوصف/الرابط الرسمي مع إسناد «الهيئة العامة للنقل» وحفظ إشعارات حقوق النشر، ومنع أي استخدام تجاري.

**تخفيفات حالية:**
- إبقاء الوتيرة منخفضة (`pagesize=100` في طلب واحد، كاش 900s، `retries=1`، timeout 20–35s، حتى صفحتين إضافيتين، دون تنزيل PDF آليًا أثناء الفحص).
- عدم تجاوز CAPTCHA/تسجيل الدخول/WAF أو استخدام endpoints داخلية؛ الاكتفاء بالطلب AJAX الرسمي العام وترويسة `X-Requested-With` المطابقة للموقع.
- الحفاظ على رابط المصدر الرسمي وإسناد الهيئة في أي سند مستقبلي، وعدم اعتبار شروط البيانات المفتوحة ترخيصًا لملفات PDF، ومراجعة الشروط دوريًا.

## Evidence quotes

```text
# https://tga.gov.sa/robots.txt (HTTP 200, text/plain, 62 bytes, BOM, Last-Modified Wed, 05 Aug 2026 07:52:56 GMT)
Sitemap: https://www.tga.gov.sa/sitemap.xml
```

```text
# https://tga.gov.sa/ar/activities-services/maritime-circulars (HTTP 200, text/html, 49,622 bytes)
<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1" />
```

```text
# https://tga.gov.sa/ar/MediaCenter/MediaContent?page=1&recordId=27&recordType=ActivitiesServices&isFile=true&sortType=descending&pagesize=100
GET with X-Requested-With: XMLHttpRequest -> HTTP 200 final https://tga.gov.sa/ar/media-center/media-content?... 222,522 bytes; 84 links href="/ar/WebSiteFile/<guid>"
# example WebSiteFile: HTTP 200 application/pdf 77,872 bytes, starts %PDF-1.4, X-Robots-Tag: noindex, nofollow
```

```text
# https://tga.gov.sa/ar/terms-of-use (HTTP 200, text/html, 50,757 bytes)
هذه البوابة الإلكترونية للهيئة العامة للنقل ... متاحة لاستخدامك الشخصي ... عليك ألّا تستخدم أي جزء من أجزاء محتوى موقع وبوابات الهيئة لأغراض تجارية دون الحصول على ترخيص بذلك من الهيئة العامة للنقل. ... توافق على الإحتفاظ بجميع حقوق التأليف والنشر وغيرها من الإشعارات على أي محتوى تم الحصول عليه من خلال الموقع.
```

```text
# https://tga.gov.sa/en/terms-of-use (HTTP 200, text/html, 47,270 bytes)
You must not use any part of the content of the Authority’s website and portals for commercial purposes without obtaining a license from the Transport General Authority.
```

```text
# https://tga.gov.sa/ar/safe-use-policy (HTTP 200, text/html, 49,924 bytes)
الوصول إلى أي خدمة أو نظام أو البحث في نقاط الضعف فيه دون تصريح، بما في ذلك، على سبيل المثال لا الحصر، الانتهاكات أو عمليات مسح الثغرات الأمنية أو اختبار الاختراق.
تعطيل أي جانب من جوانب الخدمة أو التدخل فيه أو التحايل عليه؛ أو انتهاك أي إجراءات أمان أو مصادقة يستخدمها النظام أو الخدمة.
أي سرقة للموارد بما في ذلك المعلومات الحساسة.
```

```text
# https://tga.gov.sa/ar/knowledge-center/open-data (HTTP 200, text/html, 71,636 bytes)
يلتزم مستخدم البيانات بالإشارة إلى مصدر المعلومات التي تم إعادة استخدامها عن طريق وضع رابط موقع الهيئة العامة للنقل أو المصادر الأخرى للمحافظة على الملكية الفكرية للبيانات ومصداقيتها وصحة مصدرها.
عدم القيام بأي إجراء يفرض حملاً غير معقول أو كبير أو بصورة غير مناسبة على البنية التحتية للمنصة.
```

```text
# https://tga.gov.sa/ar/privacy-policy (HTTP 200, text/html, 64,146 bytes; /PrivacyPolicy -> /ar/privacy-policy)
تؤمن الهيئة العامة للنقل بأهمية خصوصية بياناتك الشخصية كمبدأ أساسي لنا ... سيتم جمع البيانات الشخصية واستخدامها بما يتوافق مع نظام حماية البيانات الشخصية
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id tga
```

Live profile proof (already passing before audit): `python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id tga --live`
