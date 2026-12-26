# ToS & robots audit — sama (البنك المركزي السعودي)

- **id:** `sama`
- **authority:** البنك المركزي السعودي
- **listing:** https://rulebook.sama.gov.sa/ar/تعاميم-البنك-المركزي
- **audited:** 2026-12-26
- **verdict:** **noncompliant** (active fetch of robots-disallowed paths for our User-Agent; plus copyright/rehosting and shared-aggregator risks)

## Approach

راجعنا `_data/fetch_profiles/sama.json`، `docs/fetch/sama.md`، مدخل الجهة في `_data/authorities.json`، `_data/feeds.json` (لا يوجد مدخل SAMA)، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، وجميع السكربتات التي تلمس الموقع: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، `sources.py` (`SAMA_URL` + `parse_sama`)، `audit_gaps.py`، `probe_authorities.py`، إضافة إلى `harvest_feeds.py` (لا تغذية لـ SAMA) والمجمّعات المشتركة `bawadir_probe.py`، `watch_indexes.py`، `harvest_arbiter.py` لأن SAMA يظهر فعلًا في لقطاتها/فهارسها. فُحصت الحالة الحية عبر `curl`/Python مع جلب robots.txt وصفحات الشروط والروابط المستخدمة.

**جرد المصادر المستخدمة فعليًا:**
- `rulebook.sama.gov.sa` (Drupal 10، HTML ثابت): صفحة القائمة `/ar/تعاميم-البنك-المركزي` (المُرمَّزة والخام كلتاهما HTTP 200، 493,652 بايت، 689 رابط `/ar/node/<id>` فريدًا)، وصفحات `/ar/node/<id>` (أمثلة حية: `/ar/node/11136` → 301 ثم 200، 76,555 بايت؛ وفي `inspection_state` جُلبت `/ar/node/5866` و`/ar/node/2875`)، وملفات PDF تحت `/sites/default/files/ar_net_file_store/SAMA_AR_<node>_VER1.pdf` (عيّنة: `SAMA_AR_11136_VER1.pdf` HTTP 200 application/pdf 767,030 بايت).
- نقاط مكتشفة غير مستخدمة للحصد: `/ar/rss.xml` و`/en/rss.xml` (HTTP 200، 317 بايت، بلا `<item>`)، `/sitemap.xml` و`/ar/sitemap.xml` و`/jsonapi` و`/ar/jsonapi` (404)، والنسخة الإنجليزية `/en/sama-circulars` (200). لا SharePoint `_api` ولا Next `_next/data` ولا Strapi ولا search proxy.
- `www.sama.gov.sa`: صفحات الشروط والخصوصية (`/ar-sa/pages/termsofuse.aspx`، `/en-US/pages/termsofuse.aspx`، `/ar-sa/pages/privacy_policy.aspx`، `/en-US/pages/privacy_policy.aspx`) جُلبت يدويًا للتدقيق فقط؛ لا سكربت حصد يجلب هذا المضيف. `/robots.txt` عليه يعيد HTML 200 وليس robots.txt صالحًا.
- `bawadir.io`: `bawadir_probe.py` يسحب `/en/regulators` و`/en/regulators/sama?from=2026-09-21&to=2026-12-22&sort=newest` (200، 12 عنصرًا)؛ `_data/bawadir_window.json` يضم 12 عنصرًا لـ `regulator=sama`.
- `rufof.com`: `watch_indexes.py` يسحب فهرس البنك المركزي السعودي (200، 770,994 بايت، 731 `<li>`)؛ `_data/watch_state.json` يحفظ `rufof/sama` بـ 673 مفتاحًا/682 عنوانًا.
- `law.arbiter.sa`: `harvest_arbiter.py` يسحب `/circulars` (200، 64,832 بايت)؛ `_data/arbiter_items.json` و`_data/circulars.json` يضمان `sama-circulars-11111` و`sama-circulars-11112`.

## Robots.txt

`https://rulebook.sama.gov.sa/robots.txt` → HTTP 200 `text/plain` بحجم 116 بايت، بلا `Crawl-delay`:

```text
User-agent: GoogleBot
User-agent: Googlebot-Image
User-agent: AdsBot-Google
Allow: /
 
 
 
User-agent: *
Disallow: /
```

وفق RFC 9309 (longest-match): مجموعة `GoogleBot`/`Googlebot-Image`/`AdsBot-Google` فقط مسموحة بـ `Allow: /`. وكيل المشروع `common.UA` هو:

```text
Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36
```

وهو لا يطابق أي من أسماء GoogleBot، فيسري عليه `User-agent: * / Disallow: /`. لا توجد قاعدة `Allow` في مجموعة `*`، لذا فإن **كل** مسارات `rulebook.sama.gov.sa` المستخدمة محظورة: صفحة القائمة (الخام والمُرمَّزة)، وصفحات `/ar/node/<id>`، وملفات PDF تحت `/sites/default/files/`، وكذلك مسارات RSS/الشروط على نفس المضيف. البروفايل لا يضع `headers` فلا يوجد وكيل بديل.

`https://www.sama.gov.sa/robots.txt` → HTTP 200 `text/html` بحجم 32,400 بايت بعنوان «البنك المركزي السعودي | Saudi Central Bank»؛ أي أنه صفحة HTML رئيسية وليس robots.txt صالحًا (لا `User-agent` ولا `Disallow`). لا سكربت يجلب هذا المضيف آليًا.

المجمّعات: `https://bawadir.io/robots.txt` (200، 4,099 بايت، `Allow: /` مع Disallow لمسارات محددة؛ مسار `/en/regulators/sama?...` مسموح)، `https://rufof.com/robots.txt` (200، 2,071 بايت، `Allow: /` مع Disallow لـ `/admin` و`/account` و`/api/` و`/search` و`/documents` وغيرها؛ صفحة الجهة مسموحة)، `https://law.arbiter.sa/robots.txt` (200، 172 بايت، `Allow: /` مع Disallow لـ `/admin` و`/account` و`/api/`؛ `/circulars` مسموح). لا `Crawl-delay` في أي منها.

## Terms of Service

**كتيب القواعد — الشروط والأحكام** (`https://rulebook.sama.gov.sa/ar/الشروط-والأحكام`، HTTP 200، 64,171 بايت؛ والإنجليزية `https://rulebook.sama.gov.sa/en/terms-and-conditions`، HTTP 200، 58,365 بايت):

> مع عدم الإخلال بشروط استخدام موقع البنك المركزي السعودي، فإنك تقر بأن أي استخدام غير قانوني أو غير مصرح به و/أو أي خرق لأي من هذه الأحكام قد يؤدي إلى اتخاذ إجراءات قانونية ضدك.

> Without prejudice to the terms of use of SAMA's website, you hereby acknowledge that any illegal or unauthorized use and/or any breach of these provisions may result in legal action against you.

**شروط استخدام موقع البنك المركزي السعودي** (`https://www.sama.gov.sa/ar-sa/pages/termsofuse.aspx`، HTTP 200، 77,992 بايت؛ والإنجليزية `https://www.sama.gov.sa/en-US/pages/termsofuse.aspx`، HTTP 200، 73,395 بايت):

> حقوق النشر: يحتفظ البنك المركزي بجميع حقوق النشر وحقوق الملكية الفكرية لمحتويات هذا الموقع – بما فيها التصاميم والشعارات والرسوم – وهي حقوق محفوظة ومحمية؛ لذا لا يجوز استخدام محتويات الموقع إلا في حدود ما يلي: الإشارة إلى الموقع الإلكتروني الخاص بالبنك المركزي: www.sama.gov.sa؛ عمل ترجمة ملخصات موجزة بشرط أن يذكر فيها المصدر؛ نسخ أو تحميل أي من محتويات الموقع أو طبع نسخ ورقية منه للاستعمال الشخصي أو للاستعمال في حدود المنشأة التابع لها المستخدم؛ شريطة ألاَّ يكون ذلك بغرض الحصول على كسب شخصي أو تجاري، وأن يتم الحفاظ على حقوق النشر وحقوق الملكية الفكرية بذات الشكل والمحتوى الأصلي.

> شروط الاستخدام: ... عدم إساءة استخدام موقع البنك المركزي بأي صورة كانت، وعدم القيام بأي تصرف قد يُعرّض الموقع لأي خلل.

> The copying, downloading or printing of hard copy of the website contents is permitted only for personal use or within the limits of the user’s facility. ... Any use for obtaining personal or commercial gain is prohibited.

لا يوجد نص صريح بكلمة scraping/crawling، لكن بند حقوق النشر يقيّد النسخ/التحميل/النشر خارج الاستعمال الشخصي/داخل المنشأة وبلا كسب تجاري، ويشترط الإسناد والحفاظ على حقوق النشر. رابط «الشروط والأحكام» في تذييل rulebook يشير إلى `/ar-sa/pages/privacypolicy.aspx` الذي يعيد 404؛ الصفحة الصالحة هي `/ar-sa/pages/termsofuse.aspx`.

**سياسة الخصوصية** (`https://www.sama.gov.sa/ar-sa/pages/privacy_policy.aspx`، HTTP 200، 83,727 بايت): تخص البيانات الشخصية والكوكيز ولا تتضمن حظر حصد آلي.

**المجمّعات (GLOBAL/SHARED):**
- **بوادر** (`https://bawadir.io/en/terms`، HTTP 200، 23,919 بايت، Effective 29 August 2026): البند 8 «Acceptable use»: «You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.»
- **رفوف** (`https://rufof.com/الشروط-والأحكام`، HTTP 200، 98,068 بايت، آخر تحديث 1 أكتوبر 2026): البند 6 «ما لا يجوز»: «يلتزم المستخدم بعدم: سحب المحتوى آليًا (Scraping) أو نسخه بالجملة بأي وسيلة، أو إعادة نشره أو بيعه، أو بناء خدمة منافسة عليه، أو استعماله في تدريب نماذج الذكاء الاصطناعي.»
- **آربيتر**: `https://law.arbiter.sa/terms` و`/ar/terms` يعيدان 404؛ `https://law.arbiter.sa/disclaimer` (200) يقرّ بأن المنصة «ليست مصدرًا رسميًا» وأن «النصوص تُستخرج آليًا من صفحات المصادر وملفاتها» و«رابط المصدر مرفق في كل صفحة»؛ لا بند صريح يمنع الحصد في الصفحات المتاحة.

## Findings

1. **مخالفة robots.txt قائمة (السبب المباشر للحكم):** `rulebook.sama.gov.sa/robots.txt` يمنع `User-agent: *` بالكامل (`Disallow: /`) ولا يسمح إلا لمجموعات GoogleBot. وكيل `common.UA` (Chrome 122) لا يطابق GoogleBot، وكل مسارات القائمة و`/ar/node/<id>` وملفات PDF محظورة. البروفايل و`inspect_websites.py` و`verify_site_profile.py` و`monitor.py` و`coverage_audit.py` و`audit_gaps.py` و`probe_authorities.py` تجلب هذه المسارات فعليًا. `_data/inspection_state.json` يسجل 3 صفحات SAMA ناجحة (listing + `/ar/node/5866` + `/ar/node/2875`) بحالة 200.
2. **لا احترام برمجي لـ robots/Crawl-delay:** لا `common.py` ولا `inspect_websites.py` يقرآن robots.txt؛ لا يوجد `Crawl-delay` أصلًا في الملف، لكن غياب الفحص أدى إلى جلب مسارات محظورة.
3. **User-Agent مزيف:** `common.UA` متصفح Chrome غير وصفي؛ البروفايل لا يضع ترويسة بديلة. لا يوجد معرّف `t3meem` أو جهة اتصال.
4. **TLS:** curl العادي يعمل على `rulebook.sama.gov.sa` دون `-k` (`tls_insecure=false` في الحالة). `common.fetch_page` يملك سقوطًا تلقائيًا إلى `curl -k` عند أخطاء الشهادات لكنه لم يُفعّل لـ SAMA؛ يبقى خطرًا عامًا يجب تقييده.
5. **المعدل والحجم:** `inspect_websites.py` يعمل بـ `threads=12` على مستوى الجهات و`follow=2` وطلب متسلسل لكل جهة، مع كاش 900 ثانية و`retries=1` واستبعاد `.pdf` من التتبع (`EXCLUDE_EXT`). الحجم لـ SAMA = 3 صفحات HTML/دورة، منخفض لكنه على مسارات محظورة. لا WAF/CAPTCHA/login bypass ولا endpoints داخلية غير موثقة.
6. **لا RSS/API مفيد:** `/ar/rss.xml` و`/en/rss.xml` يعيدان 200 بحجم 317 بايت بلا عناصر؛ sitemap/jsonapi 404؛ لا مدخل SAMA في `_data/feeds.json`.
7. **حقوق النشر وإعادة الاستضافة:** الأرشيف يعيد نشر نسخ كاملة: `_data/circulars.json` و`_data/arbiter_items.json` يضمان `sama-circulars-11111` و`sama-circulars-11112` مع `pdf=/assets/pdf/...` و`html=/assets/html/...` و`source=https://rulebook.sama.gov.sa/ar/node/...`؛ الملفات متتبعة في git (مثل `assets/html/sama-circulars-11112.html` 15,561 بايت و`assets/pdf/sama-circulars-11112.pdf` 263,279 بايت). لقطة HTML تحمل `canonical=https://law.arbiter.sa/circular/sama-circulars-11112` و`isBasedOn=https://rulebook.sama.gov.sa/ar/node/11112` وتُظهر «المصدر الرسمي» ورابط rulebook، فالإسناد موجود لكن إعادة النشر الكاملة للجمهور قد تخالف بند حقوق النشر.
8. **GLOBAL/SHARED — بوادر:** `bawadir_probe.py` يسحب `bawadir.io/en/regulators` و`/en/regulators/sama` آليًا بينما البند 8(b) يمنع scrape/crawl/robot/automated means والبند 8(a) يمنع النسخ/إعادة النشر خارج الاستخدام الداخلي؛ `_data/bawadir_window.json` يضم 12 عنصرًا لـ `sama`.
9. **GLOBAL/SHARED — رفوف:** `watch_indexes.py` يسحب فهرس البنك المركزي السعودي آليًا بينما البند 6 يمنع «سحب المحتوى آليًا (Scraping)»؛ `_data/watch_state.json` يحفظ 673 مفتاحًا/682 عنوانًا تحت `rufof/sama`.
10. **آربيتر:** `harvest_arbiter.py` يسحب `law.arbiter.sa/circulars` (مسموح في robots.txt) ويضم عنصرين لـ SAMA؛ لا صفحة شروط (/terms 404) وإخلاء المسؤولية يقرّ بالاستخراج الآلي مع رابط المصدر؛ لا منع صريح للحصد لكن إعادة استضافة HTML/PDF من آربيتر تبقى مخاطرة إسناد/حقوق نشر.

## Verdict

**noncompliant** — الحكم مبني على مخالفة robots.txt القائمة للموقع الرسمي نفسه: `rulebook.sama.gov.sa/robots.txt` يعلن `User-agent: * / Disallow: /`، ووكيل المشروع `common.UA` (Chrome 122) لا يطابق مجموعة GoogleBot المسموحة، لذا فإن كل مسارات القائمة و`/ar/node/<id>` وملفات PDF المستخدمة فعليًا محظورة وفق RFC 9309 longest-match. البروفايل وكل السكربتات المدرجة تجلبها دون فحص robots.txt. تُضاف مخاطر حقوق النشر (إعادة استضافة PDF/HTML كاملين مع إسناد ورابط مصدر) ومخالفات المجمّعات المشتركة (بوادر 8(b)، رفوف 6) كمسائل GLOBAL/SHARED لا تُستخدم وحدها لتحديد حكم هذا الموقع لأن له سكربتًا رسميًا مباشرًا، لكنها تتطلب معالجة أيضًا.

## Required changes / Mitigations

**مطلوب (لإزالة عدم الامتثال):**
1. إيقاف جلب `rulebook.sama.gov.sa` آليًا من جميع المسارات الحالية (القائمة، `/ar/node/<id>`، ملفات PDF) لأنها محظورة في robots.txt لوكيلنا؛ لا يُستأنف إلا بتغيير robots.txt أو إذن كتابي صريح من البنك المركزي السعودي.
2. إضافة فحص robots.txt برمجيًا (RFC 9309 longest-match) واحترام Disallow/Crawl-delay في `common.fetch_page` قبل أي طلب، مع تخطي المصادر المحظورة تلقائيًا.
3. استبدال `common.UA` المزيف بمعرّف وصفي مثل `t3meem-archive/1.0 (+رابط/بريد)` وعدم انتحال متصفح.
4. إيقاف `bawadir_probe.py` و`watch_indexes.py` أو الحصول على موافقة خطية من بوادر (`hello@bawadir.io`) ورفوف تسمح بالحصد/الاستخدام الداخلي؛ وإزالة الاعتماد على `_data/bawadir_window.json` و`_data/watch_state.json` (rufof) لصالح المصادر الرسمية أو السجل اليدوي (GLOBAL/SHARED).
5. قبل أي إعادة استضافة/نشر عام لملفات PDF أو لقطات HTML كاملة من SAMA: الاكتفاء بالرابط الرسمي والبيانات الوصفية والإسناد، أو الحصول على موافقة خطية مسبقة وفق بند حقوق النشر في شروط استخدام موقع البنك المركزي.
6. تقييد سقوط TLS `-k` في `common.fetch_page` وتوثيقه بدل اعتماده الافتراضي الصامت، وتفضيل تثبيت السلسلة الوسيطة.

**تخفيفات:**
- الإبقاء على حجم الطلب منخفضًا عند أي مصدر مسموح مستقبلًا (طلب واحد للقائمة، كاش 900 ثانية، `retries=1`، بلا تتبع 689 رابط node أو تنزيل PDF تلقائي).
- إضافة تأخير مهذب وحد أقصى للصفحات المكتشفة، وعدم تشغيل `inspect_websites.py` بـ `follow>0` على مضيف محظور.
- الإبقاء على رابط المصدر الرسمي وإسناد «البنك المركزي السعودي» في كل بطاقة/بيان، وعدم التعديل أو الإيحاء برعاية رسمية.
- الامتناع عن أي استخدام تجاري أو إعادة توزيع للجمهور دون إذن كتابي، ومراجعة العنصرين المؤرشفين `sama-circulars-11111/11112` لتقليص النسخ الكاملة إلى رابط/ملخص إن لم يوجد إذن.
- تسجيل فحص SAMA اليدوي في `_data/sweep_log.json` والاعتماد على القنوات الرسمية المسموحة مستقبلًا.

## Evidence quotes

```text
# https://rulebook.sama.gov.sa/robots.txt (HTTP 200 text/plain 116 bytes, no Crawl-delay)
User-agent: GoogleBot
User-agent: Googlebot-Image
User-agent: AdsBot-Google
Allow: /
 
 
 
User-agent: *
Disallow: /
```

```text
# https://www.sama.gov.sa/robots.txt (HTTP 200 text/html 32,400 bytes — homepage, not valid robots.txt)
<title>البنك المركزي السعودي | Saudi Central Bank</title>
```

```text
# https://rulebook.sama.gov.sa/ar/الشروط-والأحكام (HTTP 200 text/html 64,171 bytes)
مع عدم الإخلال بشروط استخدام موقع البنك المركزي السعودي، فإنك تقر بأن أي استخدام غير قانوني أو غير مصرح به و/أو أي خرق لأي من هذه الأحكام قد يؤدي إلى اتخاذ إجراءات قانونية ضدك.
```

```text
# https://www.sama.gov.sa/ar-sa/pages/termsofuse.aspx (HTTP 200 text/html 77,992 bytes)
حقوق النشر: يحتفظ البنك المركزي بجميع حقوق النشر وحقوق الملكية الفكرية لمحتويات هذا الموقع ... نسخ أو تحميل أي من محتويات الموقع أو طبع نسخ ورقية منه للاستعمال الشخصي أو للاستعمال في حدود المنشأة التابع لها المستخدم؛ شريطة ألاَّ يكون ذلك بغرض الحصول على كسب شخصي أو تجاري، وأن يتم الحفاظ على حقوق النشر وحقوق الملكية الفكرية بذات الشكل والمحتوى الأصلي.
شروط الاستخدام: ... عدم إساءة استخدام موقع البنك المركزي بأي صورة كانت، وعدم القيام بأي تصرف قد يُعرّض الموقع لأي خلل.
```

```text
# https://www.sama.gov.sa/en-US/pages/termsofuse.aspx (HTTP 200 text/html 73,395 bytes)
The copying, downloading or printing of hard copy of the website contents is permitted only for personal use or within the limits of the user’s facility. ... Any use for obtaining personal or commercial gain is prohibited.
```

```text
# https://rulebook.sama.gov.sa/ar/تعاميم-البنك-المركزي (HTTP 200 text/html 493,652 bytes; 689 unique /ar/node/<id> links)
# https://rulebook.sama.gov.sa/ar/node/11136 (301 -> 200 text/html 76,555 bytes)
href="/sites/default/files/ar_net_file_store/SAMA_AR_11136_VER1.pdf"
# https://rulebook.sama.gov.sa/sites/default/files/ar_net_file_store/SAMA_AR_11136_VER1.pdf (HTTP 200 application/pdf 767,030 bytes, %PDF-1.7)
```

```text
# https://rulebook.sama.gov.sa/ar/rss.xml (HTTP 200 application/rss+xml 317 bytes, no <item>)
# https://rulebook.sama.gov.sa/sitemap.xml (HTTP 404), /ar/sitemap.xml (404), /jsonapi (404), /ar/jsonapi (404)
```

```text
# assets/html/sama-circulars-11112.html (tracked in git, 15,561 bytes)
canonical=https://law.arbiter.sa/circular/sama-circulars-11112
isBasedOn=https://rulebook.sama.gov.sa/ar/node/11112
المصدر الرسمي ↗ rulebook.sama.gov.sa/ar/node/11112
# assets/pdf/sama-circulars-11112.pdf (tracked in git, 263,279 bytes, %PDF-1.6)
```

```text
# https://bawadir.io/en/terms (HTTP 200 text/html 23,919 bytes, Effective 29 August 2026)
8. Acceptable use — You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.
```

```text
# https://rufof.com/الشروط-والأحكام (HTTP 200 text/html 98,068 bytes, last updated 1 October 2026)
يلتزم المستخدم بعدم: سحب المحتوى آليًا (Scraping) أو نسخه بالجملة بأي وسيلة، أو إعادة نشره أو بيعه، أو بناء خدمة منافسة عليه، أو استعماله في تدريب نماذج الذكاء الاصطناعي.
```

```text
# https://law.arbiter.sa/terms (HTTP 404); https://law.arbiter.sa/disclaimer (HTTP 200 text/html 9,610 bytes)
هذه المنصّة ليست مصدرًا رسميًّا للأنظمة واللوائح. ... ورابط المصدر مرفق في كل صفحة. ... تُستخرج النصوص آليًّا من صفحات المصادر وملفاتها
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id sama
```
