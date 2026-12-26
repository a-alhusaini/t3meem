# ToS & robots audit — gami (الهيئة العامة للصناعات العسكرية / GAMI)

- **id:** `gami`
- **authority:** الهيئة العامة للصناعات العسكرية (GAMI)
- **listing:** https://www.gami.gov.sa/ar/
- **audited:** 2026-12-26
- **verdict:** **conditional** (robots يسمح بكل المسارات المستخدمة وبلا Crawl-delay، والشروط لا تمنع الحصد الآلي صراحةً، لكنها تقيّد الاستخدام بالشخصي غير الربحي مع الإسناد وتمنع النسخ/التحميل/إعادة النشر العلني دون إذن كتابي مسبق؛ توجد مخاطر مدارة: UA متصفح مزيف، غياب فحص robots/Crawl-delay برمجيًا، سقوط TLS `-k` تلقائي، وحذر حقوق نشر قبل أي إعادة استضافة مستقبلية؛ إضافةً إلى مخالفة GLOBAL/SHARED لشروط bawadir.io من المجمّع المشترك)

## Approach

راجعنا `_data/fetch_profiles/gami.json`، `docs/fetch/gami.md`، مدخل `gami` في `_data/authorities.json` (`method=manual`, `bawadir_id=gami`)، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، `_data/feeds.json` (لا توجد خلاصة gami؛ 0 عناصر)، `_data/inspection_state.json`، `_data/authority_probe.json`، `_data/sweep_log.json`، `_data/watch_state.json`، `_data/bawadir_window.json`، `_data/coverage.json`، و`_data/circulars.json`/`_data/manual_items.json`/`_data/arbiter_items.json`، إضافةً إلى السكربتات ذات الصلة: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، `probe_authorities.py`، و`bawadir_probe.py` (regulator=gami). لم يُعدَّل أي سكربت أو بروفايل، وكل الأدلة أدناه من طلبات حية بتاريخ 2026-12-26.

**جرد المصادر والمسارات الحية المستخدمة فعليًا:**
- المضيف الرسمي المستخدم هو `www.gami.gov.sa` (Drupal 11، HTML مصيّر على الخادم، TLS متحقق `ssl_verify_result=0` بلا `-k`):
  - `https://www.gami.gov.sa/ar/` (قائمة `authorities.json`؛ يحوّل إلى `/ar`؛ HTTP 200 HTML 47,988 بايت منقولة/200,394 مفككة في الفحص السابق)
  - `https://www.gami.gov.sa/ar/policies-and-regulations` (مصدر البروفايل الأول؛ HTTP 200 HTML 148,546 بايت مفككة، 26 رابط PDF عربي/27 إجماليًا على `/sites/default/files/YYYY-MM/*.pdf`)
  - `https://www.gami.gov.sa/ar/news` (مصدر ثانٍ؛ HTTP 200 HTML 35,765 بايت منقولة، 18 بطاقة وترقيم `?page=0..19`؛ فحص `?page=19` أعاد 200، وروابط `/ar/news/<slug>`)
  - `https://www.gami.gov.sa/ar/policies-regulations` (مصدر بديل؛ HTTP 200 HTML 46,501 بايت منقولة، نفس المستندات وتبويبات السياسات/الخصوصية/الشروط/إخلاء المسؤولية/ميثاق المواطن ورابط خارجي `sdaia.gov.sa/ndmo/Files/PoliciesAr.pdf`)
  - `https://www.gami.gov.sa/ar/sitemap.xml` (مصدر رابع `sitemap`؛ HTTP 200 `text/xml`، 58,152 بايت مفككة، 275 رابط `<loc>` منها 177 `/ar/news/`؛ معلن في robots.txt)
  - `https://www.gami.gov.sa/ar/media-center` (صفحة الاكتشاف الداخلي التي يختارها `select_discovery_links` من أول مصدر؛ HTTP 200 HTML 35,696 بايت منقولة)
  - `discovered.circular_urls` (8 روابط على www.gami.gov.sa: 5 ملفات PDF على `/sites/default/files/...` و3 صفحات `/ar/news/<slug>`؛ فحص حي لـ `Investor Guide_AR-2_0.pdf` أعاد 200 `application/pdf` 2,358,669 بايت ولـ `GAMI_Licensing_Regulations_OP (1)_1_0_0_0.pdf` أعاد 200 `application/pdf` 810,255 بايت)
  - `discovered.feeds`: `https://www.gami.gov.sa/ar/rss.xml` (HTTP 200 `application/rss+xml`، 10 عناصر «الممكنات» وليست أخبارًا/تعاميم) و`https://www.gami.gov.sa/en/rss.xml` (HTTP 200)؛ غير مضافتين إلى `_data/feeds.json` فلا يستدعيهما `harvest_feeds.py`
  - مسارات مستقلة غير مستخدمة: `/jsonapi` و`/ar/jsonapi` و`/ar/circulars` و`/ar/feed` و`/ar/news/rss.xml` كلها HTTP 404؛ `/en/sitemap.xml` 200؛ `/ar/open-data` 404. لا SharePoint `_api` ولا Next.js `_next/data` ولا Strapi ولا search proxy ولا GraphQL/API مستخدمة.
  - روابط خارجية ظاهرة في HTML ولا يجلبها أي سكربت GAMI: `my.gov.sa/ar/content/e-participation` (أعاد HTTP 403 تحدٍ Cloudflare)، `sdaia.gov.sa/ndmo/Files/PoliciesAr.pdf`، `nca.gov.sa`، `laws.boe.gov.sa`.
- **مسار السكربتات:** `inspect_websites.py` يحمّل `fetch_profile` لكل جهة (بما فيها gami رغم `method=manual`) ويجلب المصادر الأربعة ثم حتى صفحتين اكتشاف (حاليًا `/ar/media-center`). `verify_site_profile.py --live` يجلب المصادر الأربعة (تحقق حي: `OK gami ... http=200 bytes=148546 candidates=0 kw=1`). `probe_authorities.py` يجلب `/ar/`. `monitor.py` يشغّل `inspect_websites.py` دوريًا. `coverage_audit.py` لا يجلب gami؛ يقرأ الحالة واللقطات المحلية ويعرض `auth:gami` في `docs/COVERAGE.md`. `auto_ingest.py` يدعم mt/mawani/ia فقط ولا ينزّل أي ملف GAMI.
- **المجمّعات (GLOBAL/SHARED):** `bawadir.io` عبر `bawadir_probe.py`: gami يظهر فعليًا في `_data/bawadir_window.json` بـ13 عنصرًا (`regulator=gami`: 11 other/press، 1 regulation/public consultation، 1 guide) وفي `docs/COVERAGE.md`; الصفحة الحية `https://bawadir.io/en/regulators/gami?from=2026-09-21&to=2026-12-22&sort=newest` أعادت HTTP 200 HTML و«13 results» من «29 instruments tracked». `law.arbiter.sa` لا يحوي gami في `_data/arbiter_items.json`، و`rufof` (`watch_state.json`) لا يحوي gami.
- **الأرشيف وإعادة النشر:** `_data/circulars.json` (50) و`_data/manual_items.json` (29) و`_data/arbiter_items.json` (21) لا تحوي أي عنصر لـ gami/GAMI ولا يوجد `assets/`؛ لا توجد حاليًا إعادة استضافة علنية لملفات PDF أو لقطات HTML أو أخبار من GAMI.

## Robots.txt

`https://www.gami.gov.sa/robots.txt` → HTTP 200 `text/plain` (776 بايت، `Last-Modified: Tue, 08 Dec 2026 21:24:07 GMT`، TLS verify=0):

```text
User-agent: *
Allow: /core/*.css$
Allow: /core/*.js$
...
# Directories
Disallow: /core/
Disallow: /profiles/
# Files
Disallow: /README.md
Disallow: /composer/Metapackage/README.txt
...
Disallow: /sites/README.txt
Disallow: /themes/README.txt
# Paths (clean URLs)
Disallow: /admin/
Disallow: /comment/reply/
Disallow: /filter/tips
Disallow: /node/add/
Disallow: /search/
Disallow: /search?
Disallow: /user/register
Disallow: /user/password
Disallow: /user/login
Disallow: /user/logout
Disallow: /media/oembed
Disallow: /*/media/oembed
...
# Explicitly allow core content & assets
Allow: /
Allow: /en/
Allow: /ar/

# Sitemaps
Sitemap: https://www.gami.gov.sa/ar/sitemap.xml
Sitemap: https://www.gami.gov.sa/en/sitemap.xml
```

- لا توجد `Crawl-delay`. وفق RFC 9309 longest-match، مجموعة `User-agent: *` تنطبق على `common.UA` (Chrome/122) وعلى أي UA آخر غير مذكور. كل مسار مستخدم في البروفايل/السكربتات: `/ar`، `/ar/`، `/ar/policies-and-regulations`، `/ar/news`، `/ar/policies-regulations`، `/ar/sitemap.xml`، `/ar/media-center`، `/sites/default/files/**.pdf`، `/ar/rss.xml`، `/en/rss.xml` — يطابق `Allow: /` أو `/ar/` أو `/en/` ولا يطابق أي `Disallow` => **كلها مسموحة ولا يوجد أي مسار مستخدم محظور**. (`/search/node?keys=test` أعاد 200 لكنه محظور بـ `Disallow: /search?` وغير مستخدم).
- `https://bawadir.io/robots.txt` → HTTP 200 `text/plain; charset=utf-8` (4,099 بايت): `User-agent: * / Allow: /` مع `Disallow` لـ `/api/`, `/en/signin`, `/en/verify`, `/en/settings`, `/en/digest`, `/en/browse?`, `/*?*partial=`, `/*?*count=`. مسار `/en/regulators/gami?...` و`/en/instruments/gami-*` مسموحان بلا `Crawl-delay`.

## Terms of Service

- **شروط الاستخدام** — `https://www.gami.gov.sa/ar/terms-and-conditions` (HTTP 200، 39,079 بايت منقولة gzip/157,902 بايت HTML مفككة، آخر تحديث 7 أغسطس 2026) و`https://www.gami.gov.sa/en/terms-and-conditions` (HTTP 200، 36,127 بايت منقولة). **لا يوجد بند يمنع الحصد أو الزحف أو الروبوتات أو البرامج الآلية صراحةً.** «القيود على الاستخدام» تمنع اعتراض التشغيل والحمل غير المعقول:

  > «باستخدامك لبوابة الهيئة العامة للصناعات العسكرية، تقر بالامتناع عما يلي: ... استخدام أية وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لبوابة الهيئة العامة للصناعات العسكرية. القيام بأي إجراء يفرض حملاً غير معقول أو كبير أو بصورة غير مناسبة على البنية التحتية لبوابة الهيئة العامة للصناعات العسكرية.»

  > English: «By using the General Authority for Military Industries portal, you acknowledge and agree to refrain from the following: ... Using any means, program, or procedure to interfere with or attempt to interfere with the proper functioning of the General Authority for Military Industries portal. Taking any action that imposes an unreasonable or disproportionate burden on the infrastructure of the General Authority for Military Industries portal.»

- **حقوق الملكية (البند 10)** — تقيّد الاستخدام بالشخصي غير الربحي مع الإسناد، وتمنع صراحةً النسخ/التحميل/إعادة النشر العلني/التوزيع/إنشاء أعمال مشتقة للجمهور أو تجاريًا دون موافقة خطية مسبقة:

  > «هذه البوابة ... وكل المواد المتوفرة فيها ... محمية بموجب حقوق النشر والعلامات التجارية وأشكال حقوق الملكية الأخرى. ... فيسمح فقط للاستخدام الشخصي وغير الربحي بالاستفادة من محتوى البوابة وأية معلومات منشورة عليها مع ضرورة الإشارة إلى أن بوابة الهيئة العامة للصناعات العسكرية هي مصدر ذلك المحتوى وتلك المعلومات. وعلى الجانب الآخر فلا يجوز بأي شكل من الأشكال بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو استنساخ أو إعادة طبع أو تحميل أو إعلان أو نقل أو توزيع أو العرض بصورة علنية أو تحرير أو إنشاء أعمال مشتقة من أي مواد أو محتويات من هذه البوابة للجمهور أو لأغراض تجارية دون الحصول على الموافقة الخطية المسبقة من الهيئة العامة للصناعات العسكرية بالمملكة العربية السعودية. ويمنع منعا باتا أي تعديل لأي من محتويات البوابة...»

  > English: «only personal and non-profit use of the portal's content and any information published on it is allowed, with the necessity of referring to the General Authority for Military Industries portal as the source of that content and information. On the other hand, it is strictly prohibited to sell, license, lease, modify, copy, reproduce, reprint, download, advertise, transfer, distribute, display publicly, edit, or create derivative works from any materials or contents of this portal for the public or for commercial purposes without obtaining prior written consent from the General Authority for Military Industries...»

- **الروابط إلى البوابة (البند 3)** — `https://www.gami.gov.sa/ar/terms-and-conditions`:

  > «باستثناء ما هو وارد أدناه، يُحظر عليك نقل أو نسخ أو إنشاء روابط إلكترونية ببوابة الهيئة العامة للصناعات العسكرية أو أي من محتوياتها، أو عرض أي منها في إطار. يمكن وضع روابط خاصة ببوابة الهيئة العامة للصناعات العسكرية في أية مواقع أخرى لا تتعارض مع أهدافها وتوجهها العام...»

- **إخلاء المسؤولية** — `https://www.gami.gov.sa/ar/disclaimer` (HTTP 200، آخر تحديث 7 أغسطس 2026): «إن المعلومات المشمولة في موقع الهيئة الإلكتروني هي معلومات عامة و موجودة لأغراض إرشادية فقط...» ولا يمنع القراءة ولا يمنح ترخيص إعادة نشر. **الخصوصية** — `https://www.gami.gov.sa/ar/privacy-policy` (HTTP 200، آخر تحديث 5 فبراير 2025) للبيانات الشخصية (بريد مسؤول حماية البيانات `DMO@gami.gov.sa`) ولا تتضمن منعًا للحصد الآلي. **صفحات أخرى مفحوصة (كلها 200):** `/ar/electronic-services-level-agreement-esla` (مستويات خدمة إلكترونية)، `/ar/e-participation` (المشاركة الإلكترونية)، `/ar/data-sharing` (خدمة طلب مشاركة بيانات عبر النفاذ الوطني وليست شروط استخدام)، `/ar/citizen-charter` (ميثاق المواطن)، `/ar/policies-regulations` و`/ar/policies-and-regulations` (تبويبات السياسات). لا صفحة بيانات مفتوحة (`/ar/open-data` 404) ولا ترخيص API/إعادة نشر صريح.
- **شروط المجمّعات (GLOBAL/SHARED):** `https://bawadir.io/en/terms` (HTTP 200، HTML 23,827 بايت مفككة، Effective 29 August 2026) البند 8 Acceptable use:

  > «You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.»

## Findings

1. **Robots متسامح:** robots.txt حي (200، 776 بايت) يسمح بـ `Allow: /` و`/ar/` و`/en/` بلا `Crawl-delay`، وكل مسارات gami المستخدمة مسموحة وفق RFC 9309 longest-match؛ لا يوجد مسار مستخدم محظور.
2. **الشروط لا تمنع الحصد الآلي صراحةً لكنها تقيّد إعادة النشر:** البند 2 يمنع اعتراض التشغيل والحمل غير المعقول فقط؛ البند 10 يقصر الاستخدام على «الاستخدام الشخصي وغير الربحي» مع الإسناد، ويمنع النسخ/التحميل/إعادة الطبع/النشر/التوزيع/العرض العلني/إنشاء أعمال مشتقة «للجمهور أو لأغراض تجارية» دون موافقة خطية مسبقة. هذا يوجب حذرًا في أي إعادة نشر مستقبلية ولا يمنع الجلب الحالي الخفيف للصفحات العامة.
3. **السلوك المباشر خفيف ولا توجد نقاط داخلية:** HTML عام وصفحات أقسام وsitemap فقط عبر البروفايل/الفحص؛ لا JSON:API (404) ولا SharePoint `_api` ولا `_next/data` ولا Strapi ولا search proxy ولا PDFs تنزّل آليًا (`EXCLUDE_EXT` يستبعد `.pdf`)، ولا تجاوز WAF/CAPTCHA/login/paywall.
4. **TLS وUser-Agent:** GAMI يتحقق TLS عاديًا (`ssl_verify_result=0`، curl بلا `-k` أعاد 200) ولا يحتاج `-k`؛ لكن `common.UA` هو Chrome/122 مزيف و`common.fetch_page` يحتفظ بـ `insecure_fallback=True` الذي يسقط تلقائيًا إلى `curl -k` عند أي خطأ شهادة. لا ترويسات خاصة في البروفايل (`headers=[]`)، فقط `Accept-Language: ar,en;q=0.9` و`Upgrade-Insecure-Requests: 1`.
5. **غياب فحص robots/Crawl-delay برمجيًا:** `common.fetch_page` و`inspect_websites.py` لا يقرآن `robots.txt`؛ السماح الحالي متوافق صدفةً وبلا `Crawl-delay` لتطبيقه أصلًا.
6. **الوتيرة مهذبة:** 4 مصادر بروفايل فقط لكل دورة/إثبات + حتى صفحتين اكتشاف (`/ar/media-center` حاليًا) + طلب listing واحد في probe؛ كاش 900 ثانية، `retries=1`، timeout 20–35s، 12 خيطًا على مستوى جميع الجهات مع طلب متسلسل لكل جهة، ولا توازٍ داخل gami.
7. **لا إعادة استضافة حالية:** `circulars.json`/`manual_items.json`/`arbiter_items.json` لا تحوي أي عنصر GAMI ولا يوجد `assets/`؛ `docs/fetch/gami.md` والبروفايل يعرضان عناوين وروابط رسمية فقط. أي إضافة مستقبلية يجب أن تكتفي بالرابط الرسمي والإسناد وتتجنب نشر PDF/HTML/نصوص كاملة علنًا دون إذن كتابي (البند 10). الإسناد مطلوب صراحةً في البند 10، وعدم التعديل/الإيحاء برعاية رسمية مطلوب.
8. **GLOBAL/SHARED — bawadir.io:** `bawadir_probe.py` يسحب `bawadir.io/en/regulators/gami?...` آليًا (13 نتيجة حية، 29 أداة متتبعة) و`_data/bawadir_window.json` يحوي 13 عنصرًا `regulator=gami` تُعرض بعض عناوينها/روابطها في `docs/COVERAGE.md` (سطران: `gami-6e11a77e3a4f` و`gami-b721ea34ed85`). البند 8(b) يحظر scrape/crawl/robots/automated means والبند 8(a) يحظر copy/republish/redistribute خارج الاستخدام الداخلي، وrobots يسمح بالمسار. مخالفة مشتركة تُسجَّل هنا لوجود gami في التغطية ولا تُستخدم منفردة لتحديد حكم gami لوجود بروفايل جلب رسمي مباشر.
9. **حدود التغطية:** `coverage_audit.py` يسجل `auth:gami` كفحص يدوي بتاريخ 2026-12-22 عبر لقطة بوادر (13 إصدارًا: 11 other، 1 regulation، 1 guide، لا تعاميم) بدل التحقق الرسمي المباشر؛ يُستحسن توثيق فحص مباشر للموقع الرسمي مستقبلًا. لا gami في `feeds.json` ولا `arbiter_items.json` ولا `watch_state.json`.

## Verdict

**conditional** — لا يوجد خرق robots (كل المسارات مسموحة بلا Crawl-delay) ولا منع صريح للحصد الآلي في شروط GAMI، والسلوك المباشر خفيف وعلى HTML/sitemap رسميين فقط، والأرشيف لا يعيد استضافة أي ملف/محتوى GAMI حاليًا. لكن المخاطر قابلة للإدارة: UA مزيف Chrome/122، غياب فحص robots/Crawl-delay برمجيًا، سقوط TLS `-k` تلقائي محتمل (غير مستخدم حاليًا)، وتقييد الشروط للاستخدام بالشخصي غير الربحي مع الإسناد ومنع النسخ/التحميل/إعادة النشر العلني دون موافقة خطية مسبقة (حذر حقوق نشر قبل أي إعادة استضافة مستقبلية)؛ إضافةً إلى مخالفة GLOBAL/SHARED لشروط bawadir.io من `bawadir_probe.py` لا تحدد حكم gami.

## Required changes / Mitigations

**التغييرات الموصى بها (وقائية/مشتركة):**
- استبدال `common.UA` (Chrome/122 المزيف) بوكيل وصفي صادق مثل `t3meem-archive/1.0 (+رابط/جهة تواصل)` وعدم انتحال متصفح.
- إضافة قراءة وتطبيق `robots.txt` وفق RFC 9309 (مطابقة UA + longest-match + معالجة 4xx) واحترام `Crawl-delay` برمجيًا في `common.fetch_page`/`inspect_websites.py`/`verify_site_profile.py`/`probe_authorities.py` قبل الطلبات.
- تقييد `insecure_fallback` في `common.fetch_page` أو جعله صريحًا لكل مضيف مع تسجيل الاستخدام؛ الإبقاء على تحقق TLS مفعّلًا لـ www.gami.gov.sa (ssl_verify_result=0).
- إبقاء حصد gami link-only/بيانات وصفية (الأقسام والأخبار وsitemap) وعدم تنزيل/إعادة استضافة PDFs أو HTML أو نصوص كاملة علنًا دون إذن كتابي مسبق؛ أي عنصر مستقبلي يحمل رابط المصدر الرسمي وإسناد «الهيئة العامة للصناعات العسكرية (GAMI)» بلا تعديل أو إيحاء برعاية رسمية.
- عدم إضافة JSON:API/SharePoint `_api`/`_next/data`/Strapi/search proxies أو تجاوز WAF/CAPTCHA/login/paywall، وعدم توسيع تتبع PDFs أو كل صفحات الترقيم آليًا دون حاجة.
- **GLOBAL/SHARED (لا يغير حكم gami):** إصلاح `bawadir_probe.py` ضمن تدقيق `bawadir` بإيقاف الجلب الآلي أو الحصول على إذن `hello@bawadir.io`، وحصر/إزالة إعادة نشر عناوين/روابط لقطة بوادر (خصوصًا عناصر gami الثلاثة عشر في `_data/bawadir_window.json` والعنصرين في `docs/COVERAGE.md`) التزامًا بـ §8(a)-(b).

**تخفيفات:**
- الإبقاء على الوتيرة المنخفضة: 4 مصادر بروفايل + حتى صفحتين اكتشاف + طلب listing واحد، كاش 900s، `retries=1`، timeout 20–35s، معالجة متسلسلة لكل جهة، وبلا PDFs تلقائية.
- الاكتفاء حاليًا بالروابط والبيانات الوصفية والإسناد الصريح للهيئة، وطلب الإذن قبل أي إعادة نشر كاملة.
- مراجعة دورية لـ robots والشروط/الخصوصية (آخر تحديث للشروط 7 أغسطس 2026) وتسجيل فحص رسمي مباشر في `sweep_log` بدل الاعتماد على لقطة بوادر وحدها.
- إعادة التقييم فورًا إذا تغيرت الشروط أو أضيف منع آلي صريح أو توسّع البروفايل إلى تنزيل/rehosting.

## Evidence quotes

```text
# https://www.gami.gov.sa/robots.txt (HTTP 200 text/plain, 776 bytes, Last-Modified Tue, 08 Dec 2026 21:24:07 GMT, no Crawl-delay)
User-agent: *
Allow: /core/*.css$
...
Disallow: /core/
Disallow: /profiles/
Disallow: /sites/README.txt
Disallow: /admin/
Disallow: /comment/reply/
Disallow: /filter/tips
Disallow: /node/add/
Disallow: /search/
Disallow: /search?
Disallow: /user/register
Disallow: /user/password
Disallow: /user/login
Disallow: /user/logout
Disallow: /media/oembed
Disallow: /*/media/oembed
Allow: /
Allow: /en/
Allow: /ar/
Sitemap: https://www.gami.gov.sa/ar/sitemap.xml
Sitemap: https://www.gami.gov.sa/en/sitemap.xml
```

```text
# https://www.gami.gov.sa/ar/terms-and-conditions (HTTP 200, 157,902 bytes HTML decompressed, last updated 7 August 2026)
2. القيود على الاستخدام
باستخدامك لبوابة الهيئة العامة للصناعات العسكرية، تقر بالامتناع عما يلي:
... استخدام أية وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لبوابة الهيئة العامة للصناعات العسكرية.
القيام بأي إجراء يفرض حملاً غير معقول أو كبير أو بصورة غير مناسبة على البنية التحتية لبوابة الهيئة العامة للصناعات العسكرية.
...
10. حقوق الملكية
... فيسمح فقط للاستخدام الشخصي وغير الربحي بالاستفادة من محتوى البوابة وأية معلومات منشورة عليها مع ضرورة الإشارة إلى أن بوابة الهيئة العامة للصناعات العسكرية هي مصدر ذلك المحتوى وتلك المعلومات.
وعلى الجانب الآخر فلا يجوز بأي شكل من الأشكال بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو استنساخ أو إعادة طبع أو تحميل أو إعلان أو نقل أو توزيع أو العرض بصورة علنية أو تحرير أو إنشاء أعمال مشتقة من أي مواد أو محتويات من هذه البوابة للجمهور أو لأغراض تجارية دون الحصول على الموافقة الخطية المسبقة من الهيئة العامة للصناعات العسكرية بالمملكة العربية السعودية.
```

```text
# https://www.gami.gov.sa/en/terms-and-conditions (HTTP 200, 36,127 bytes transferred)
Restrictions on Use ... Using any means, program, or procedure to interfere with or attempt to interfere with the proper functioning of the General Authority for Military Industries portal. Taking any action that imposes an unreasonable or disproportionate burden on the infrastructure of the General Authority for Military Industries portal.
Intellectual Property Rights ... only personal and non-profit use of the portal's content and any information published on it is allowed, with the necessity of referring to the General Authority for Military Industries portal as the source of that content and information. ... it is strictly prohibited to sell, license, lease, modify, copy, reproduce, reprint, download, advertise, transfer, distribute, display publicly, edit, or create derivative works from any materials or contents of this portal for the public or for commercial purposes without obtaining prior written consent from the General Authority for Military Industries.
```

```text
# https://www.gami.gov.sa/ar/terms-and-conditions — links clause
3. الروابط إلى بوابتنا
باستثناء ما هو وارد أدناه، يُحظر عليك نقل أو نسخ أو إنشاء روابط إلكترونية ببوابة الهيئة العامة للصناعات العسكرية أو أي من محتوياتها، أو عرض أي منها في إطار.
يمكن وضع روابط خاصة ببوابة الهيئة العامة للصناعات العسكرية في أية مواقع أخرى لا تتعارض مع أهدافها وتوجهها العام...
```

```text
# https://www.gami.gov.sa/ar/disclaimer (HTTP 200) و /ar/privacy-policy (HTTP 200, last updated 5 Feb 2025)
إن المعلومات المشمولة في موقع الهيئة الإلكتروني هي معلومات عامة و موجودة لأغراض إرشادية فقط...
تلتزم الهيئة العامة للصناعات العسكرية بحماية البيانات الشخصية ... DMO@gami.gov.sa
```

```text
# https://www.gami.gov.sa/ar/policies-and-regulations (HTTP 200, 148,546 bytes decompressed, 26 Arabic PDF links)
السياسات واللوائح ... أدلة اللوائح والأنظمة ... اللائحة المنظمة لمزاولة أنشطة الصناعات العسكرية في المملكة ... تحميل الملف
# https://www.gami.gov.sa/ar/news (HTTP 200, 35,765 bytes transferred)
المركز الإعلامي ... الأخبار ... الهيئة تطرح مسودة تحديث اللائحة المنظمة لمزاولة أنشطة الصناعات العسكرية عبر منصة استطلاع
# https://www.gami.gov.sa/ar/sitemap.xml (HTTP 200 text/xml, 58,152 bytes decompressed, 275 <loc>, 177 /ar/news/)
# https://www.gami.gov.sa/ar/rss.xml (HTTP 200 application/rss+xml, 10 "enablers" items, not news/circulars)
# https://www.gami.gov.sa/ar/media-center (HTTP 200, 35,696 bytes, discovered by select_discovery_links)
# https://www.gami.gov.sa/jsonapi -> HTTP 404
```

```text
# https://bawadir.io/robots.txt (HTTP 200, 4,099 bytes, no Crawl-delay)
User-agent: *
Allow: /
Disallow: /api/
Disallow: /en/signin
...
Disallow: /*?*partial=
Disallow: /*?*count=
```

```text
# https://bawadir.io/en/terms (HTTP 200, 23,827 bytes decompressed, Effective 29 August 2026)
8. Acceptable use
You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.
```

```text
# https://bawadir.io/en/regulators/gami?from=2026-09-21&to=2026-12-22&sort=newest (HTTP 200)
General Authority for Military Industries (GAMI) ... 29 instruments tracked · Last December 13, 2026 ... 13 results
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id gami
```
