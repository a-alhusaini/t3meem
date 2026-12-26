# ToS & robots audit — balady (منصة بلدي / BALADY)

- **id:** `balady`
- **authority:** منصة بلدي (BALADY)
- **listing:** https://balady.gov.sa/ar
- **audited:** 2026-12-26
- **verdict:** **conditional** (robots مسموح وكل المسارات المستخدمة مستوفاة، والشروط لا تمنع الحصد الآلي صراحةً، لكن توجد مخاطر مدارة: UA مزيف، غياب فحص robots/Crawl-delay، سقوط TLS `-k` محتمل، غموض الشروط مع «الاستخدام الشخصي/جميع الحقوق محفوظة» وحذر حقوق نشر مستقبلي؛ إضافةً إلى مخالفة GLOBAL/SHARED لشروط bawadir.io من المجمّع المشترك)

## Approach

راجعنا `_data/fetch_profiles/balady.json`، `docs/fetch/balady.md`، مدخل `balady` في `_data/authorities.json` (`method=manual`, `bawadir_id=balady`)، `_data/feeds.json` (لا توجد خلاصة RSS/Atom لـ balady؛ 0 عناصر)، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، `_data/inspection_state.json`، `_data/authority_probe.json`، `_data/sweep_log.json`، `_data/watch_state.json`، `_data/bawadir_window.json`، `_data/coverage.json`، و`_data/circulars.json`/`_data/manual_items.json`/`_data/arbiter_items.json`، إضافةً إلى السكربتات ذات الصلة: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، `probe_authorities.py`، و`bawadir_probe.py` (regulator=balady). لم يُعدَّل أي سكربت أو بروفايل، وكل الأدلة أدناه من طلبات حية بتاريخ 2026-12-26.

**جرد المصادر والمسارات الحية المستخدمة فعليًا:**
- `balady.gov.sa` (Drupal، HTML ثابت، TLS متحقق `ssl_verify_result=0`):
  - `https://balady.gov.sa/ar` (قائمة الجهة في `authorities.json`؛ 200 HTML 261,676 بايت في `authority_probe.json`)
  - `https://balady.gov.sa/ar/about-balady/rules` (المصدر الأساسي في البروفايل؛ 200 HTML 246,159 بايت، 10 روابط PDF مباشرة + دليل البوابة، ترقيم `?page=0..17`؛ `?page=0` و`?page=17` أعادا 200)
  - `https://balady.gov.sa/ar/about-balady/news` (مصدر ثانوي؛ 200 HTML 263,460 بايت، 12 رابط خبر `/ar/about-balady/news/<slug>`، ترقيم `?page=0..11`؛ `?page=0` و`?page=11` أعادا 200)
  - `https://balady.gov.sa/ar/news` (صفحة أخبار بديلة يكتشفها `select_discovery_links` من رابط «الأخبار» في rules؛ 200 HTML 84,846 بايت)
  - تفاصيل الأخبار مثل `https://balady.gov.sa/ar/about-balady/news/%D8%A7%D9%84%D8%AD%D9%82%D9%8A%D9%84-...` (200 HTML 76,296 بايت)
  - ملفات PDF تحت `https://balady.gov.sa/sites/default/files/YYYY-MM/....pdf` (الخمسة المكتشفة في البروفايل حية؛ مثال حي 200 `application/pdf` 9,945,358 بايت يبدأ بـ `%PDF-1.7` بلا `-k`؛ الثاني 19,092,102 بايت)
  - `https://balady.gov.sa/en/rss.xml` (200 `application/rss+xml` 669,411 بايت؛ بطيء/ثقيل ولا يغطي اللوائح؛ غير مستخدم كطريقة رئيسية وغير مضاف إلى `feeds.json`)
  - `https://balady.gov.sa/sitemap.xml` (200 مع تحويل إلى `/ar/sitemap.xml`، 95,728 بايت؛ يسرد صفحات الأخبار فقط) و`https://balady.gov.sa/ar/sitemap` (200 HTML 72,564 بايت)
  - صفحات السياسات المفحوصة: `/ar/about-balady/policy`، `/ar/about-balady/policy/شروط-الاستخدام`، `/ar/about-balady/policy/شروط-الإستخدام-و-إخلاء-المسؤولية`، `/ar/about-balady/policy/سياسة-استخدام-البيانات-المفتوحة`، `/ar/about-balady/open-data`، `/ar/node/22490` (سياسة الخصوصية)، `/ar/about-balady/policy/سياسة-المحتوى`، `.../أمن-المعلومات`، `.../e-participation-controls`، `.../سياسة-حق-الحصول-على-المعلومة`، `.../اتفاقية-مستوى-الخدمة` — كلها 200.
  - واجهة بيانات مفتوحة موثقة `https://apiservices.balady.gov.sa/v1/momrah-services/open-data` (200 JSON 18,171 بايت) عبر نموذج طلب؛ **غير مستخدمة** من المكشطة. `https://apiservices.balady.gov.sa/robots.txt` أعاد 404 JSON. لا SharePoint `_api` ولا `_next/data` ولا Strapi ولا search proxies.
- **المجمّعات التي تغطي balady فعليًا (GLOBAL/SHARED):**
  - `bawadir.io` عبر `bawadir_probe.py`: `/en/regulators` ثم `/en/regulators/balady?from=2026-09-21&to=2026-12-22&sort=newest` (الطلب الحي 200 HTML 10,658 بايت، 18 مقالة، 131 أداة متتبعة؛ لقطة `_data/bawadir_window.json` تضم 18 عنصر `balady`: 17 Press Release و1 Unclassified كلها source على balady.gov.sa).
  - `rufof.com` عبر `watch_indexes.py`: `_data/watch_state.json` لا يضم balady ولا تدرجه `AGENCIES` (فقط sama, ia, moj, momah, hrsd).
  - `law.arbiter.sa`: لا توجد عناصر balady في `_data/arbiter_items.json` (0) ولا في تغطية arbiter.
- **الأرشيف وإعادة النشر:** `_data/circulars.json` (50) و`_data/manual_items.json` (29) و`_data/arbiter_items.json` (21) لا تحتوي أي عنصر لـ balady (`0`)، فلا توجد حاليًا إعادة استضافة علنية لملفات PDF أو لقطات HTML أو أخبار. `coverage_audit.py` لا يجلب balady.gov.sa؛ يقرأ `inspection_state` و`sweep_log` و`bawadir_window` فقط.

## Robots.txt

`https://balady.gov.sa/robots.txt` → HTTP 200 `text/plain` (688 bytes؛ `last-modified: Thu, 01 Oct 2026 08:55:50 GMT`):

```text
User-agent: *
# CSS, JS, Images
Allow: /core/*.css$
...
# Directories
Disallow: /core/
Disallow: /profiles/
# Files
Disallow: /sites/README.txt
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
```

- لا توجد قواعد `Disallow` على `/` أو `/ar` أو `/ar/about-balady/rules` أو `/ar/about-balady/news` أو `/ar/news` أو تفاصيل الأخبار `/ar/about-balady/news/<slug>` أو `/sites/default/files/...pdf` (الاستثناء الوحيد تحت `/sites` هو `/sites/README.txt`) أو `/en/rss.xml` أو `/sitemap.xml` أو صفحات السياسات. وفق RFC 9309 longest-match تُسمح كلها ضمن `User-agent: *`، وكلٌّ من `common.UA` (Chrome 122) و«Mozilla/5.0» (ترويسة البروفايل) يقع تحت `*`.
- **لا يوجد `Crawl-delay`.**
- الطلبات الحية: rules/news 200 HTML، `?page=17` و`?page=11` 200، والـPDF 200 `application/pdf` 9,945,358 bytes (`%PDF-1.7`) مع `ssl_verify_result=0` (بلا `-k`).
- **لا يوجد أي مسار مستخدم محظور في robots.txt.**
- `https://bawadir.io/robots.txt` → HTTP 200 `text/plain; charset=utf-8` 4,099 bytes: `User-agent: * / Allow: /` مع `Disallow` لـ `/api/`, `/en/signin`, `/en/verify`, `/en/settings`, `/en/digest`, `/en/browse?`, `/*?*partial=`, `/*?*count=`؛ مسار `/en/regulators/balady?...` مسموح وبلا Crawl-delay.

## Terms of Service

- **شروط الاستخدام** — `https://balady.gov.sa/ar/about-balady/policy/%D8%B4%D8%B1%D9%88%D8%B7-%D8%A7%D9%84%D8%A7%D8%B3%D8%AA%D8%AE%D8%AF%D8%A7%D9%85` (HTTP 200، HTML 72,559 bytes، آخر تحديث 2026/06/10 - 15:46) والنسخة الإنجليزية `https://balady.gov.sa/en/about-balady/policy/terms-use` (HTTP 200، HTML 71,334 bytes). لا يوجد بند يمنع الحصد/الزحف/الروبوتات أو النسخ أو إعادة النشر أو الاستخدام التجاري أو التعديل أو يطلب الإسناد؛ «القيود على الاستخدام» تمنع اعتراض التشغيل والحمل غير المعقول ورفع مواد غير مملوكة:

  > «باستخدامك لمنصة بلدي، تقر بالامتناع عمّا يلي: توفير أو تحميل ملفات تحتوي على برمجيات أو مواد أو بيانات أو معلومات أخرى ليست مملوكة لك أو لا تملك ترخيصًا أو موافقة بشأنها. ... استخدام أية وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لهذه المنصة. القيام بأي إجراء يفرض حملًا غير معقول أو كبير أو بصورة غير مناسبة على البنية التحتية للمنصة. القيام بأي نشاطات مخالفة للأنظمة والتشريعات ذات الصلة في المملكة العربية السعودية»

  > English: «Usage Restrictions By using the Balady platform, you agree to refrain from the following: ... Using any means, program, or procedure to intercept or attempt to intercept the proper operation of this platform. Taking any action that imposes an unreasonable, excessive, or inappropriate burden on the platform's infrastructure. Engaging in any activities that violate applicable laws and regulations in the Kingdom of Saudi Arabia.»

- **سياسة إخلاء المسؤولية** — `https://balady.gov.sa/ar/about-balady/policy/%D8%B4%D8%B1%D9%88%D8%B7-%D8%A7%D9%84%D8%A5%D8%B3%D8%AA%D8%AE%D8%AF%D8%A7%D9%85-%D9%88-%D8%A5%D8%AE%D9%84%D8%A7%D8%A1-%D8%A7%D9%84%D9%85%D8%B3%D8%A4%D9%88%D9%84%D9%8A%D8%A9` (HTTP 200، HTML 75,574 bytes، آخر تحديث 2026/12/15 - 14:46) تذكر «الاستخدام الشخصي» وتبرئ المنصة من مسؤولية جمع البيانات/نقلها، والفوتر «جميع الحقوق محفوظة لوزارة البلديات والإسكان © 2026»:

  > «إنك مسؤول بمفردك عن البيانات التي تشاركها من خلال المنصة وتمامها وصحتها وسلامتها ولا تتحمل المنصة أية مسؤولية عن استخدام البيانات أو المعلومات المنشورة , بما في ذلك وعلى سبيل المثال ال حصر ما يتعلق بدقة أو صحة أي معلومات أو بيانات واردة في المنصة، أو الصور ذات الصلة، أو جمع البيانات، أو تسجيلها، أو نقلها. هذه المنصة الإلكترونية متاحة لاستخدامك الشخصي، ويخضع دخولك واستخدامك لبنود وشروط الاستخدام ولأنظمة المملكة العربية السعودية...»

- **سياسة استخدام البيانات المفتوحة** — `https://balady.gov.sa/ar/about-balady/policy/%D8%B3%D9%8A%D8%A7%D8%B3%D8%A9-%D8%A7%D8%B3%D8%AA%D8%AE%D8%AF%D8%A7%D9%85-%D8%A7%D9%84%D8%A8%D9%8A%D8%A7%D9%86%D8%A7%D8%AA-%D8%A7%D9%84%D9%85%D9%81%D8%AA%D9%88%D8%AD%D8%A9` (HTTP 200، HTML 72,266 bytes، آخر تحديث 2026/09/17 - 14:44) و«البيانات المفتوحة» `https://balady.gov.sa/ar/about-balady/open-data` (HTTP 200، HTML 78,627 bytes) والنسخة الإنجليزية `/en/about-balady/open-data` (200): تتيح الاستخدام المجاني للبيانات المفتوحة مع اشتراط الإسناد برابط البوابة وعدم التحريف وعدم الإيحاء بالصفة الرسمية، وتذكر ترخيص المشاع الإبداعي للبيانات المفتوحة المنشورة على منصة البيانات المفتوحة السعودية؛ نطاقها البيانات المفتوحة الإحصائية وليس جداول الأنظمة/الأخبار أو PDFs:

  > «تتيح الوزارة لمستخدمي البوابة الاطلاع على البيانات المفتوحة، كما أن لهم الحق في استخدام هذه البيانات على مسؤوليتهم الشخصية، وهذا الحق مكفول لكافة المستفيدين مجانًـا. ... ينبغي الإشارة إلى مصدر المعلومات التي تم إعادة استخدامها عن طريق وضع رابط البوابة الإلكترونية الخاصة بوزارة البلديات والإسكان للمحافظة على الملكية الفكرية للبيانات ومصداقيتها وصحة مصادرها. ... ينبغي على المستخدم عدم تحريف البيانات المفتوحة والمنشورة على البوابة الإلكترونية الخاصة بوزارة البلديات والإسكان. ... لا يحق استخدام البيانات بطريقة توحي بأن المستخدم هو جهة رسمية، أو بأنه قد تم الترخيص له بنشر تلك البيانات بشكل خاص. ... الترخيص: البيانات المفتوحة والمصدرة من منصة بلدي والمنشورة على منصة البيانات المفتوحة السعودية مرخصة بموجب رخصة المشاع الإبداعي.»

- **سياسة الخصوصية** — `https://balady.gov.sa/ar/node/22490` (HTTP 200، يحوّل إلى `/ar/about-balady/policy/الخصوصية-وشروط-الاستخدام`، HTML 74,926 bytes): تعالج البيانات الشخصية وفق سياسة حماية البيانات الشخصية ولا تمنع قراءة الصفحات العامة.
- **سياسات أخرى مفحوصة (كلها 200):** سياسة المحتوى، أمن المعلومات، سياسة المشاركة الإلكترونية (`e-participation-controls`)، سياسة حق الحصول على المعلومة، اتفاقية مستوى الخدمة، المنافسات والمشتريات، أهداف التنمية المستدامة — لا تضيف منعًا للحصد الآلي أو تقييدًا صريحًا لإعادة التوزيع. البيانات المفتوحة تذكر واجهة موثقة `apiservices.balady.gov.sa/v1/momrah-services/open-data` عبر نموذج طلب (5 أيام عمل) غير مستخدمة من المكشطة.
- **شروط المجمّعات (GLOBAL/SHARED):**
  - `https://bawadir.io/en/terms` (HTTP 200، HTML 23,919 bytes، Effective 29 August 2026) — البند 8 Acceptable use:

    > «You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.»

    والبند 9: «The Service, its design, software, compilation, summaries, and classifications are owned by Bawadir or its licensors ... The underlying official documents remain the property of their respective sources.»

## Findings

1. **Robots متسامح:** كل مسارات balady.gov.sa المستخدمة مسموحة (`User-agent: *` بلا Disallow مطابق)، بلا `Crawl-delay`. لا يوجد مسار مستخدم محظور.
2. **الشروط صامتة/غامضة:** شروط الاستخدام لا تمنع الحصد الآلي صراحةً، لكنها تمنع الحمل غير المعقول؛ سياسة إخلاء المسؤولية تذكر «الاستخدام الشخصي» والفوتر «جميع الحقوق محفوظة»، ولا يوجد ترخيص صريح لإعادة نشر PDFs/الأخبار/HTML. سياسة البيانات المفتوحة تشترط الإسناد وعدم التحريف وعدم الإيحاء بالصفة الرسمية وتخص البيانات المفتوحة (مع ترخيص مشاع إبداعي للبيانات على منصة البيانات المفتوحة السعودية).
3. **السلوك المباشر متحفظ:** HTML عام فقط عبر البروفايل الرسمي (rules ثم news) وحتى صفحتين مكتشفتين (`/ar/news`)؛ لا SharePoint `_api` ولا `_next/data` ولا Strapi ولا search proxies؛ واجهة `apiservices.balady.gov.sa` الموثقة غير مستخدمة و`robots.txt` لديها 404 JSON.
4. **TLS وUser-Agent:** balady يتحقق TLS بنجاح حاليًا (`ssl_verify_result=0`) ولا يحتاج `-k`، لكن `common.fetch_page` يحتفظ بـ `insecure_fallback=True` الذي يسقط تلقائيًا إلى `curl -k` عند أي خطأ شهادة. البروفايل يرسل `User-Agent: Mozilla/5.0` و`common.UA` هو Chrome 122، وكلاهما مزيف/غير وصفي ولا يذكر t3meem.
5. **لا فحص برمجي لـ robots/Crawl-delay:** `common.fetch_page` و`inspect_websites.py` لا يقرآن `robots.txt`؛ السماح الحالي متوافق صدفةً. لا يوجد `Crawl-delay` لتطبيقه أصلًا.
6. **الوتيرة مهذبة:** نحو 2-3 طلبات HTML لكل دورة فحص لـ balady (rules وnews وصفحة مكتشفة)، كاش 900 ثانية، `retries=1`، timeout 20-35 ثانية، 12 خيطًا على مستوى جميع الجهات مع طلب متسلسل لكل جهة، و`EXCLUDE_EXT` يمنع تنزيل PDFs تلقائيًا. لا تجاوز TLS/WAF/CAPTCHA/login/paywall.
7. **لا إعادة استضافة حالية:** الأرشيف يحتوي 0 عنصر لـ balady، لذا لا توجد حاليًا إعادة نشر علنية لملفات PDF أو لقطات HTML أو أخبار. أي إضافة مستقبلية يجب أن تحمل `source` الرسمي وإسناد «منصة بلدي/وزارة البلديات والإسكان» وعدم الإيحاء بالصفة الرسمية، والأفضل الاكتفاء بالرابط/مقتطف أو طلب إذن كتابي قبل إعادة الاستضافة الكاملة (حذر حقوق نشر بسبب غموض الشروط).
8. **GLOBAL/SHARED — bawadir.io:** `bawadir_probe.py` يسحب bawadir.io لكل الجهات ومنها `balady` (18 عنصرًا في `_data/bawadir_window.json`: 17 Press Release و1 Unclassified؛ صفحة balady الحية 200 HTML 10,658 بايت و18 مقالة و131 أداة متتبعة) رغم أن البند 8(b) يمنع scrape/crawl/automated means والبند 8(a) يمنع النسخ/إعادة التوزيع خارج الاستخدام الداخلي. robots يسمح بالمسار. تُسجَّل كمخالفة مشتركة ولا تُستخدم وحدها لتحديد حكم balady لوجود مكشطة رسمية مباشرة.
9. **`coverage_audit.py`:** لا يجلب balady.gov.sa؛ يعتمد على الحالة واللقطات المحفوظة فقط. `monitor.py` يفحص balady عبر `inspect_websites.py` فقط، و`watch_indexes.py` لا يضم balady، و`_data/feeds.json` لا يضم balady.

## Verdict

**conditional** — لا يوجد خرق robots ولا منع صريح للحصد الآلي في شروط balady، والسلوك المباشر خفيف وعلى صفحات HTML رسمية فقط، والأرشيف لا يعيد استضافة أي ملف balady حاليًا. لكن المخاطر قائمة وقابلة للإدارة: User-Agent مزيف (`Mozilla/5.0`/Chrome 122)، عدم تطبيق robots/Crawl-delay برمجيًا، سقوط TLS `-k` التلقائي، غموض الشروط مع ذكر «الاستخدام الشخصي/جميع الحقوق محفوظة» (حذر حقوق نشر مستقبلي)، إضافةً إلى مخالفة GLOBAL/SHARED لشروط bawadir.io من `bawadir_probe.py` (لا تحدد حكم balady لوجود مكشطة رسمية مباشرة).

## Required changes / Mitigations

**تغييرات وقائية (مُوصى بها):**
- استبدال `common.UA` (Chrome 122) وترويسة البروفايل `User-Agent: Mozilla/5.0` بوكيل وصفي مثل `t3meem-archive/1.0 (+contact)` وعدم انتحال متصفح.
- إضافة فحص برمجي لـ `robots.txt` في `common.fetch_page` يطبّق RFC 9309 longest-match و`Crawl-delay` قبل الجلب، مع تسجيل/تخطي أي مسار محظور ومراقبة `robots.txt` دوريًا.
- تقييد `insecure_fallback` في `common.py` وتسجيل سبب أي استخدام لـ `curl -k` لكل مضيف؛ والإبقاء على تحقق TLS مفعّلًا لـ balady.gov.sa (ناجح حاليًا).
- الإبقاء على الحجم المنخفض والكاش (900s) و`retries=1` وعدم تنزيل PDFs آليًا أثناء الفحص، وعدم إضافة SharePoint `_api`/`_next/data`/Strapi/search proxies أو تجاوز WAF/CAPTCHA/login/paywall.
- عند إضافة أي سند balady مستقبلًا: حفظ `source` الرسمي ورابط الصفحة/PDF وإسناد «منصة بلدي (BALADY)/وزارة البلديات والإسكان»، وعدم الإيحاء بأن t3meem جهة رسمية أو أن النشر مصرّح به؛ والاكتفاء بالرابط/مقتطف قصير أو الحصول على إذن كتابي مسبق قبل إعادة استضافة PDF/HTML/أخبار كاملة.
- الالتزام بشروط البيانات المفتوحة عند استخدام ملفات `/ar/about-balady/open-data`: رابط المصدر، عدم التحريف، عدم الاستخدام السياسي/غير النظامي، وعدم الإيحاء بالصفة الرسمية؛ وعدم استخدام `apiservices.balady.gov.sa` دون مراجعة شروطها (robots.txt لديها 404).
- عدم توسيع الفهرسة إلى زحف شامل لـ rules (18 صفحة) وnews (12 صفحة) وكل PDFs (~10-19MB لكل ملف) دون حاجة.
- **GLOBAL/SHARED:** إيقاف `bawadir_probe.py` أو الحصول على إذن خطي من bawadir.io، وعدم نسخ/إعادة توزيع محتوى بوادر خارج الاستخدام الداخلي التزامًا بالبند 8(a)-(c).

**لا توجد تغييرات إلزامية على المكشطة الرسمية المباشرة لـ balady بموجب robots/الشروط الحالية؛** البنود أعلاه إجراءات وقائية ومشتركة.

## Evidence quotes

```text
# https://balady.gov.sa/robots.txt (HTTP 200, text/plain, 688 bytes, last-modified Thu, 01 Oct 2026 08:55:50 GMT)
User-agent: *
# CSS, JS, Images
Allow: /core/*.css$
...
# Directories
Disallow: /core/
Disallow: /profiles/
# Files
Disallow: /sites/README.txt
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
...
(no Disallow on /ar/about-balady/, /ar/news, /sites/default/files/*.pdf, /en/rss.xml, /sitemap.xml; no Crawl-delay)
```

```text
# https://balady.gov.sa/ar/about-balady/policy/شروط-الاستخدام (HTTP 200, 72,559 bytes, last updated 2026/06/10 - 15:46)
باستخدامك لمنصة بلدي، تقر بالامتناع عمّا يلي:
... استخدام أية وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لهذه المنصة.
القيام بأي إجراء يفرض حملًا غير معقول أو كبير أو بصورة غير مناسبة على البنية التحتية للمنصة.
القيام بأي نشاطات مخالفة للأنظمة والتشريعات ذات الصلة في المملكة العربية السعودية
```

```text
# https://balady.gov.sa/en/about-balady/policy/terms-use (HTTP 200, 71,334 bytes)
Usage Restrictions By using the Balady platform, you agree to refrain from the following: ... Using any means, program, or procedure to intercept or attempt to intercept the proper operation of this platform. Taking any action that imposes an unreasonable, excessive, or inappropriate burden on the platform's infrastructure. Engaging in any activities that violate applicable laws and regulations in the Kingdom of Saudi Arabia.
```

```text
# https://balady.gov.sa/ar/about-balady/policy/شروط-الإستخدام-و-إخلاء-المسؤولية (HTTP 200, 75,574 bytes, last updated 2026/12/15 - 14:46)
هذه المنصة الإلكترونية متاحة لاستخدامك الشخصي، ويخضع دخولك واستخدامك لبنود وشروط الاستخدام ولأنظمة المملكة العربية السعودية ...
ولا تتحمل المنصة أية مسؤولية عن استخدام البيانات أو المعلومات المنشورة , بما في ذلك وعلى سبيل المثال ال حصر ما يتعلق بدقة أو صحة أي معلومات أو بيانات واردة في المنصة، أو الصور ذات الصلة، أو جمع البيانات، أو تسجيلها، أو نقلها.
(all pages footer) جميع الحقوق محفوظة لوزارة البلديات والإسكان © 2026
```

```text
# https://balady.gov.sa/ar/about-balady/policy/سياسة-استخدام-البيانات-المفتوحة (HTTP 200, 72,266 bytes, last updated 2026/09/17 - 14:44)
تتيح الوزارة لمستخدمي البوابة الاطلاع على البيانات المفتوحة، كما أن لهم الحق في استخدام هذه البيانات على مسؤوليتهم الشخصية، وهذا الحق مكفول لكافة المستفيدين مجانًـا. ...
ينبغي الإشارة إلى مصدر المعلومات التي تم إعادة استخدامها عن طريق وضع رابط البوابة الإلكترونية الخاصة بوزارة البلديات والإسكان للمحافظة على الملكية الفكرية للبيانات ومصداقيتها وصحة مصادرها. ...
ينبغي على المستخدم عدم تحريف البيانات المفتوحة والمنشورة على البوابة الإلكترونية الخاصة بوزارة البلديات والإسكان. ...
لا يحق استخدام البيانات بطريقة توحي بأن المستخدم هو جهة رسمية، أو بأنه قد تم الترخيص له بنشر تلك البيانات بشكل خاص.

# https://balady.gov.sa/ar/about-balady/open-data (HTTP 200, 78,627 bytes)
الترخيص: البيانات المفتوحة والمصدرة من منصة بلدي والمنشورة على منصة البيانات المفتوحة السعودية مرخصة بموجب رخصة المشاع الإبداعي.
الواجهات البرمجية: apiservices.balady.gov.sa/v1/momrah-services/open-data (موثقة عبر نموذج طلب؛ غير مستخدمة من المكشطة)
```

```text
# https://balady.gov.sa/sites/default/files/2026-10/__dlyl%20lwhat%20amant%20tbwk_.pdf
HTTP 200 application/pdf 9,945,358 bytes, starts with %PDF-1.7, ssl_verify_result=0 (no -k)
```

```text
# https://balady.gov.sa/ar/about-balady/rules (HTTP 200, 246,159 bytes)
10 PDF anchors under /sites/default/files/YYYY-MM/ + guide; pagination ?page=0..17; ?page=17 HTTP 200
# https://balady.gov.sa/ar/about-balady/news (HTTP 200, 263,460 bytes)
12 news detail anchors /ar/about-balady/news/<slug>; pagination ?page=0..11; ?page=11 HTTP 200
```

```text
# https://bawadir.io/robots.txt (HTTP 200, text/plain; charset=utf-8, 4,099 bytes)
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
# https://bawadir.io/en/terms (HTTP 200, HTML 23,919 bytes, Effective 29 August 2026)
8. Acceptable use — You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.
```

```text
# https://bawadir.io/en/regulators/balady?from=2026-09-21&to=2026-12-22&sort=newest
HTTP 200 HTML 10,658 bytes; 18 articles; 131 instruments tracked; _data/bawadir_window.json has 18 items with regulator=balady (17 Press Release, 1 Unclassified), all source=balady.gov.sa
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id balady
```
