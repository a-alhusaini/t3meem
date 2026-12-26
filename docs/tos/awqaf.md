# ToS & robots audit — awqaf (الهيئة العامة للأوقاف)

- **id:** `awqaf`
- **authority:** الهيئة العامة للأوقاف (General Authority for Awqaf)
- **listing:** https://www.awqaf.gov.sa/ (HTTP 200 → https://awqaf.gov.sa/ar)
- **audited:** 2026-12-26
- **verdict:** **conditional** (robots allows every actively fetched path and has no Crawl-delay; ToS has no express automated-scraping ban but forbids reproducing/modifying/repurposing site information without written permission; legacy `web.awqaf.gov.sa` robots is `Disallow: /` while its RSS is listed only in `discovered.feeds` and not actively fetched; UA is spoofed and robots/Crawl-delay are not enforced programmatically; no current re-publication of awqaf content)

## Approach

راجعنا `_data/fetch_profiles/awqaf.json`، `docs/fetch/awqaf.md`، مدخل `awqaf` في `_data/authorities.json` (method=manual)، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، وكل السكربتات التي تلامس الموقع: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، إضافةً إلى `probe_authorities.py` و`_data/feeds.json` و`sources.py`/السكربتات المشتركة. تحققنا حيًا عبر `curl`/Python من robots.txt على `www.awqaf.gov.sa` و`awqaf.gov.sa` و`digitalcms.awqaf.gov.sa` و`web.awqaf.gov.sa`، ومن كل روابط البروفايل والإدراج وsitemap والخلاصة القديمة، ومن صفحات الشروط والخصوصية والبيانات المفتوحة واتفاقية مستوى الخدمة وصفحات المحتوى المرشحة مسبقًا، ومن شروط بوادر (GLOBAL/SHARED).

**جرد المصادر المستخدمة فعليًا:**
- **`digitalcms.awqaf.gov.sa` — JSON:API الرسمي (مصدرا fetch_urls الأولان):**
  - `https://digitalcms.awqaf.gov.sa/ar/jsonapi/node/rules_and_regulations?filter%5Blangcode%5D=ar&page%5Blimit%5D=50&sort=-created&include=field_pdf` — HTTP 200 `application/vnd.api+json` 171,650 bytes؛ 34 مستندًا و34 ملف PDF مرفقًا (أحدثها «دليل الالتزام للأوقاف»).
  - `https://digitalcms.awqaf.gov.sa/ar/jsonapi/node/media_communication?filter%5Blangcode%5D=ar&page%5Blimit%5D=50&sort=-created` — HTTP 200 `application/vnd.api+json` 1,036,014 bytes؛ 50 عنصرًا في الصفحة الأولى و`links.next` بـ `page[offset]=50` على نفس المسار.
  - 7 روابط PDF مكتشفة في `discovered.circular_urls` (نماذج حيّة أعادت HTTP 200 `application/pdf` بأحجام 371,137–5,313,221 bytes، مثل «دليل الالتزام للأوقاف» و«نظام الأوقاف» و«تنظيم أعمال النظارة»).
- **`awqaf.gov.sa` — صفحات HTML (مصدرا fetch_urls الآخران + أخبار مكتشفة):**
  - `https://awqaf.gov.sa/ar/rules-and-regulations` — HTTP 200 93,493 bytes؛ 8 روابط PDF فريدة على digitalcms.
  - `https://awqaf.gov.sa/ar/knowledge-center/guidelines` — HTTP 200 237,694 bytes؛ 25 رابط PDF فريد على digitalcms.
  - صفحتا أخبار مكتشفتان: `/ar/media-center/news/96e92dd6-8c23-4101-aa27-bbdc0a308ebd` (HTTP 200، 95,552 bytes) و`/ar/media-center/news/3c997bf9-c53d-42c6-803b-8482a0a675d1` (HTTP 200، 93,197 bytes).
- **الإدراج/الفحص الدوري (authorities.json + probe_authorities.py + inspect_websites.py):** `https://www.awqaf.gov.sa/` (HTTP 200 → `https://awqaf.gov.sa/ar`) و`https://awqaf.gov.sa/ar` و`https://awqaf.gov.sa/sitemap.xml` (HTTP 200 XML، 5,725 bytes) و`https://www.awqaf.gov.sa/ar/sitemap` (HTTP 200 HTML مكتشفة من الإدراج).
- **`web.awqaf.gov.sa` — الموقع القديم (discovered فقط، غير مستخدم):** `https://web.awqaf.gov.sa/ar/rss.xml` (HTTP 200 `application/rss+xml`، 60,327 bytes، 4 عناصر «وقف نموذجي») و`https://web.awqaf.gov.sa/ar/Regulations/%D8%A7%D9%84%D8%AA%D8%B9%D8%A7%D9%85%D9%8A%D9%85` (HTTP 200، 44,609 bytes، نص تعريفي فقط). الخلاصة مذكورة في `discovered.feeds` والصفحة في `docs/fetch/awqaf.md`؛ لا شيء منهما في `fetch_urls` أو `_data/feeds.json` أو أي سكربت.
- **الخلاصات/المجمّعات:** `_data/feeds.json` بلا awqaf؛ `_data/circulars.json` و`_data/manual_items.json` و`_data/arbiter_items.json` بلا عناصر awqaf؛ `_data/bawadir_window.json` و`_data/arbiter_items.json` و`_data/watch_state.json` بلا أي ذكر لـ awqaf؛ `auth:awqaf` تغطية يدوية.

## Robots.txt

**`awqaf.gov.sa` / `www.awqaf.gov.sa`** — `https://awqaf.gov.sa/robots.txt` يعيد **HTTP 200** `text/plain` (70 bytes)، و`https://www.awqaf.gov.sa/robots.txt` يعيد 301 إليه ثم 200 بنفس النص:

```text
User-agent: *
Allow: /

Sitemap: https://awqaf.gov.sa/sitemap.xml
```

**`digitalcms.awqaf.gov.sa`** — `https://digitalcms.awqaf.gov.sa/robots.txt` يعيد **HTTP 200** `text/plain` (2,027 bytes)، robots قياسي لـ Drupal: `User-agent: *` مع استثناءات CSS/JS/الصور تحت `/core/` و`/profiles/` ثم `Disallow` لـ `/core/` و`/profiles/` و`/README.md` و`/composer/...` و`/modules/README.txt` و`/sites/README.txt` و`/themes/README.txt` و`/web.config` و`/admin/` و`/comment/reply/` و`/filter/tips` و`/node/add/` و`/search/` و`/user/register|password|login|logout` و`/media/oembed` و`/*/media/oembed` وقواعد `/index.php/...`. لا `Crawl-delay`.

**`web.awqaf.gov.sa`** — `https://web.awqaf.gov.sa/robots.txt` يعيد **HTTP 200** `text/plain` (26 bytes):

```text
User-agent: *
Disallow: /
```

**تقييم RFC 9309 (longest-match):**
- مجموعات UA — `common.UA` (Chrome/122)، UA الافتراضي لـ curl، وUA التدقيق `t3meem-compliance-audit/1.0` (ولا ترويسات UA في البروفايل) — تطابق `User-agent: *` (لا مجموعة خاصة).
- **مسموح:** كل مسارات `awqaf.gov.sa` و`www.awqaf.gov.sa` (`/ar`، `/ar/rules-and-regulations`، `/ar/knowledge-center/guidelines`، `/sitemap.xml`، `/ar/sitemap`، وصفحات الأخبار) لأن أطول قاعدة مطابقة `Allow: /`.
- **مسموح على `digitalcms.awqaf.gov.sa`:** `/ar/jsonapi/node/rules_and_regulations`، `/ar/jsonapi/node/media_communication` (مع query string)، وكل `/sites/default/files/...pdf`. لا تطابق أي `Disallow` (الممنوع فقط `/core/` و`/profiles/` و`/admin/` و`/search/` و`/user/...` و`/node/add/` و`/media/oembed` و`/index.php/...`)، فالقاعدة الافتراضية سماح.
- **محظور على `web.awqaf.gov.sa`:** كل المسارات بما فيها `/ar/rss.xml` و`/ar/Regulations/التعاميم`؛ أطول قاعدة `Disallow: /` بلا Allow. الفحص الحي أعاد HTTP 200 لكليهما، لكن الاستجابة لا تلغي الحظر. **حالة هذا المكوّن: disallowed** (غير مستخدم في fetch_urls/السكربتات حاليًا).
- لا `Crawl-delay` على أي مضيف (null).

## Terms of Service

الصفحات الرسمية الحية في التذييل/الرئيسية:
- **الشروط والأحكام:** `https://awqaf.gov.sa/ar/terms-and-conditions` — HTTP 200 (90,205 bytes). النسخة الإنجليزية `/en/terms-and-conditions` تعيد HTTP 200 لكنها تعرض نفس المحتوى العربي دون ترجمة.
- **سياسة استخدام البيانات المفتوحة:** `https://awqaf.gov.sa/ar/open-data` — HTTP 200 (96,420 bytes)، و`/ar/open-data/cards` HTTP 200 (مجموعات البيانات).
- **سياسة الخصوصية:** `https://awqaf.gov.sa/ar/privacy-policy` — HTTP 200 (130,418 bytes).
- **اتفاقية مستوى الخدمة:** `https://awqaf.gov.sa/ar/sla` — HTTP 200 (89,123 bytes).
- **صفحات ليست شروطًا:** `/ar/knowledge-center/endowment-terms` (المصطلحات الوقفية) و`/ar/knowledge-center/visual-library` (المحتوى المرئي) كلتاهما HTTP 200 لكنهما صفحات محتوى لا شروط استخدام. `https://digitalcms.awqaf.gov.sa/ar/terms-and-conditions` يعيد `application/json` بحجم 2 bytes (لا صفحة شروط هناك).

**النتائج:**
- **قيود الاستخدام (الشروط والأحكام):** «جميع المعلومات في هذا الموقع محمية بحقوق النشر، ولا يجوز إعادة انتاجها أو ملكيتها بأي صورة بدون إذن كتابي من الهيئة العامة للأوقاف, ويعتبر تعديل أي من المواد أو استخدامها لأغراض أخرى انتهاكاً لحقوق النشر الخاصة بالهيئة العامة للأوقاف». هذه حماية حقوق نشر صريحة ضد إعادة الإنتاج/التملك/التعديل/الاستخدام لأغراض أخرى دون إذن كتابي، لكنها **ليست** منعًا صريحًا للزحف/الحصد/الروبوتات/data mining.
- **إخلاء المسؤولية:** «يتم تقديم المادة المتوفرة في هذا الموقع كما هي وبدون أي ضمانات من أي نوع... تخلي الهيئة العامة للأوقاف مسؤوليتها عن أي ضمانات، صريحة أو ضمنية.»
- **التعديلات:** «يجوز للهيئة العامة للأوقاف تعديل أي جزء من هذا الموقع في أي وقت حسبما ترى وبدون إشعار مسبق. ويجوز للدائرة منع أي شخص من النفاذ لهذا الموقع في أي وقت».
- **تذييل كل الصفحات:** «جميع الحقوق محفوظة للهيئة العامة للأوقاف © 2026».
- **سياسة البيانات المفتوحة:** تتيح البيانات المفتوحة مجانًا للجميع وتسمح بإعادة الاستخدام، مقابل: عدم تحريف البيانات أو مصدرها، والاستخدام في الأنشطة المشروعة فقط، والإشارة إلى المصدر برابط البوابة، وذكر أن المعلومات المستنتجة اجتهاد شخصي، وعدم الإيحاء بأن المستخدم جهة رسمية أو مرخّص. لا تمنع الاستخدام التجاري صراحةً، لكنها تخص مجموعات البيانات المفتوحة (CSV/XLS/JSON/XML) وليست ترخيصًا تلقائيًا لكل PDF أو صفحة HTML.
- **الخصوصية وSLA:** لا بند يمنع الحصد الآلي؛ الخصوصية تتناول البيانات الشخصية والكوكيز، وSLA مستويات أداء الخدمات.
- **API:** لا توجد شروط API منشورة لواجهة JSON:API العامة؛ لا SharePoint `_api` ولا `_next/data` ولا Strapi ولا search proxy.

## Findings

1. **Robots متسامح على المضيفين النشطين:** `awqaf.gov.sa`/`www.awqaf.gov.sa` → HTTP 200 `Allow: /` بلا Disallow وبلا Crawl-delay؛ `digitalcms.awqaf.gov.sa` → HTTP 200 مع قواعد Drupal لا تطابق `/ar/jsonapi/...` ولا `/sites/default/files/...`؛ كل المسارات النشطة مسموحة وفق RFC 9309.
2. **Robots صارم على المضيف القديم:** `https://web.awqaf.gov.sa/robots.txt` → HTTP 200 «User-agent: * / Disallow: /» بلا Allow وبلا Crawl-delay؛ `/ar/rss.xml` و`/ar/Regulations/التعاميم` محظورتان لكل الوكلاء رغم إعادة 200.
3. **المضيف القديم مذكور لكن غير مستخدم:** الخلاصة في `discovered.feeds` والصفحة القديمة في `docs/fetch/awqaf.md`؛ `fetch_urls` الأربعة كلها على `digitalcms.awqaf.gov.sa` و`awqaf.gov.sa`، و`_data/feeds.json` لا يحوي awqaf، و`inspect_websites.py`/`verify_site_profile.py` لا يقرآن `discovered`. يجب إزالة الخلاصة القديمة من discovered/التوثيق وعدم إضافة أي مسار على `web.awqaf.gov.sa`.
4. **الشروط لا تمنع الحصد صراحةً لكنها تمنع إعادة الإنتاج:** بند «قيود الاستخدام» يمنع إعادة إنتاج/تملك/تعديل/استخدام المعلومات لأغراض أخرى دون إذن كتابي؛ لا بند scrape/crawl/automated/data mining. لا توجد إعادة نشر حالية لمحتوى awqaf: 0 عناصر في `_data/circulars.json` و`_data/manual_items.json` و`_data/arbiter_items.json` و`_data/feeds.json`، ولا ملفات awqaf في `assets/` (git ls-tree يحوي 81 ملف assets ولا يحوي awqaf).
5. **سلوك السكربتات:** `common.UA` متصفح Chrome/122 مزيف غير وصفي ولا يذكر t3meem؛ لا قراءة برمجية لـ robots.txt أو Crawl-delay في `common.py`/`inspect_websites.py`/`verify_site_profile.py`/`probe_authorities.py`؛ TLS يتحقق بنجاح على awqaf.gov.sa وdigitalcms.awqaf.gov.sa (`tls_insecure=false`) ولا يُستخدم `curl -k` عمليًا؛ لا WAF/CAPTCHA/login/paywall bypass ولا ترويسات خفية؛ لا `Crawl-delay`. الحجم مهذب: 4 مصادر بروفايل لكل دورة، كاش 900s، retries=1، تسلسل داخل الجهة مع thread pool 12 على مستوى الجهات، وبلا تنزيل PDF تلقائي (`EXCLUDE_EXT` يتضمن `.pdf`).
6. **JSON:API رسمي عام:** الواجهتان الرسميتان لخلفية Drupal بدون ترويسات أو مفاتيح؛ `include=field_pdf` يعيد 34 PDF على `/sites/default/files/`؛ لا endpoints داخلية/غير موثقة ولا search proxies.
7. **إعادة النشر:** `index.html` يعرض رابط «المصدر الرسمي» ورابط PDF/HTML المحفوظ عند وجوده؛ لا محتوى awqaf مؤرشف حاليًا. أي أرشفة مستقبلية لـ PDF/HTML كاملة علنًا قد تخالف حظر إعادة الإنتاج بدون إذن كتابي، لذا يبقى الحكم conditional لا compliant.
8. **GLOBAL/SHARED (لا يحدد الحكم):** شروط bawadir.io البند 8(b) تمنع «scrape, crawl, or use any robot or automated means to access the Service» والبند 8(a) تمنع النسخ/إعادة النشر/التوزيع خارج الاستخدام الداخلي؛ ينطبق على `bawadir_probe.py` كمسألة مشتركة. awqaf غير موجود في `_data/bawadir_window.json` أو `_data/arbiter_items.json` أو `_data/watch_state.json` (0 ذكر)، لذلك لم يُدرج أي مكوّن مجمّع ولم يُستخدم ذلك لتحديد حكم awqaf.

## Verdict

**conditional** — لا توجد مخالفة robots نشطة ولا منع صريح للحصد أو الزحف في الشروط، ولا توجد إعادة نشر حالية لمحتوى awqaf. لكن توجد مخاطر قابلة للإدارة: `web.awqaf.gov.sa` يعيد `Disallow: /` بينما البروفايل يدرج خلاصته في `discovered.feeds`، وUA متصفح مزيف، وغياب فحص robots/Crawl-delay برمجيًا، وبند «لا يجوز إعادة انتاجها ... بدون إذن كتابي» يمنع إعادة استضافة PDF/HTML كاملة أو التعديل أو الاستخدام لأغراض أخرى دون إذن. المطلوب إزالة/تقييد مسارات web.awqaf.gov.sa وتصحيح UA وإضافة احترام robots والاكتفاء بالبيانات الوصفية/المقتطفات القصيرة مع رابط المصدر والإسناد.

## Required changes / Mitigations

**Required changes:**
- إزالة `https://web.awqaf.gov.sa/ar/rss.xml` من `discovered.feeds` (أو وسمه صراحةً بأنه محظور ولا يُجلب) وتوضيح في `docs/fetch/awqaf.md` أن كل مسارات `web.awqaf.gov.sa` محظورة بـ `Disallow: /`؛ عدم إضافة أي مسار على `web.awqaf.gov.sa` إلى `fetch_urls` أو أي سكربت.
- استبدال `common.UA` المزيف (Chrome/122) بمعرّف وصفي يذكر t3meem والغرض ورابط المشروع/جهة اتصال.
- إضافة قراءة robots.txt وتطبيق RFC 9309 (مطابقة UA + longest-match + wildcards) وCrawl-delay برمجيًا قبل الطلبات في `common.fetch_page` (أو طبقة مشتركة)، مع تخطي/تسجيل أي مسار Disallowed، واستخدامه في `inspect_websites.py` و`verify_site_profile.py` و`probe_authorities.py`.
- عدم إعادة نشر أو استضافة PDF كاملة أو لقطات HTML كاملة لمحتوى awqaf علنًا دون إذن كتابي من الهيئة («لا يجوز إعادة انتاجها أو ملكيتها بأي صورة بدون إذن كتابي»)؛ الاكتفاء بالبيانات الوصفية والمقتطفات القصيرة والروابط الرسمية مع الإسناد وعدم التعديل أو الإيحاء برعاية رسمية.
- GLOBAL/SHARED: إيقاف `bawadir_probe.py` أو الحصول على إذن من bawadir.io، وعدم نسخ/إعادة توزيع محتوى بوادر خارج الاستخدام الداخلي.

**Mitigations:**
- الإبقاء على الحجم الحالي المنخفض (4 مصادر بروفايل فقط لكل دورة/إثبات، كاش 900 ثانية، retries=1، بلا تنزيل PDF تلقائي) وعدم توسيع الزحف.
- الإبقاء على الإسناد الرسمي «الهيئة العامة للأوقاف» ورابط المصدر على awqaf.gov.sa/digitalcms.awqaf.gov.sa في أي عرض، وربط كل عنصر بمصدره الرسمي، وعدم الإيحاء بأن الأرشيف جهة رسمية أو مرخّص.
- الاعتماد على JSON:API الرسمي وصفحات HTML الرسمية المذكورة فقط، وعدم استدعاء واجهات SharePoint `_api` أو `_next/data` أو Strapi أو search proxies.
- إبقاء التحقق من TLS مفعّلًا (يعمل دون `-k` على النطاقين) وتقييد أي `insecure_fallback` مستقبلي بدل السقوط الصامت إلى `curl -k`.
- مراجعة robots.txt والشروط والأحكام وسياسة البيانات المفتوحة دوريًا (تاريخ التدقيق 2026-12-26) قبل أي تغيير في المسارات أو إضافة مضيف، خصوصًا `web.awqaf.gov.sa`.
- الامتناع عن أي استخدام تجاري أو تعديل للمحتوى وعدم إعادة نشر PDF/HTML كاملة دون موافقة كتابية؛ الاكتفاء بمقتطفات قصيرة مع رابط المصدر.

## Evidence quotes

```text
# https://awqaf.gov.sa/robots.txt (HTTP 200 text/plain, 70 bytes; www redirects 301 → same 200)
User-agent: *
Allow: /

Sitemap: https://awqaf.gov.sa/sitemap.xml
```

```text
# https://digitalcms.awqaf.gov.sa/robots.txt (HTTP 200 text/plain, 2027 bytes — excerpt)
User-agent: *
...
Disallow: /core/
Disallow: /profiles/
...
Disallow: /admin/
Disallow: /search/
Disallow: /user/login
...
# No Crawl-delay; /ar/jsonapi/... and /sites/default/files/... match no Disallow rule
```

```text
# https://web.awqaf.gov.sa/robots.txt (HTTP 200 text/plain, 26 bytes)
User-agent: *
Disallow: /
```

```text
# https://awqaf.gov.sa/ar/terms-and-conditions (HTTP 200, 90205 bytes; «قيود الاستخدام»)
جميع المعلومات في هذا الموقع محمية بحقوق النشر، ولا يجوز إعادة انتاجها أو ملكيتها بأي صورة بدون إذن كتابي من الهيئة العامة للأوقاف, ويعتبر تعديل أي من المواد أو استخدامها لأغراض أخرى انتهاكاً لحقوق النشر الخاصة بالهيئة العامة للأوقاف
...
# «إخلاء المسؤولية» / «التعديلات» / footer
يتم تقديم المادة المتوفرة في هذا الموقع كما هي وبدون أي ضمانات من أي نوع.
يجوز للهيئة العامة للأوقاف تعديل أي جزء من هذا الموقع في أي وقت حسبما ترى وبدون إشعار مسبق. ويجوز للدائرة منع أي شخص من النفاذ لهذا الموقع في أي وقت
جميع الحقوق محفوظة للهيئة العامة للأوقاف © 2026
```

```text
# https://awqaf.gov.sa/ar/open-data (HTTP 200, 96420 bytes; «سياسة استخدام البيانات المفتوحة»)
يجب على المستخدم عدم تحريف هذه البيانات أو مصدرها ومراعاة حقوق الهيئة العامة للأوقاف.
يجب الإشارة إلى مصدر المعلومات التي تم إعادة استخدامها عن طريق وضع رابط البوابة الإلكترونية للهيئة العامة للأوقاف للمحافظة على الملكية الفكرية للبيانات ومصداقيتها وصحة مصدرها.
لا يحق استخدام البيانات بطريقة توحي بأن المستخدم هو جهة رسمية، أو بأنه قد تم الترخيص بنشر تلك البيانات بشكل خاص.
```

```text
# https://awqaf.gov.sa/ar/privacy-policy (HTTP 200, 130418 bytes)
ملفات تعريف الارتباط ( Cookies ) ... البيانات التقنية: تتضمن على سبيل المثال-لا الحصر- عنوان بروتوكول الإنترنت ( IP ) ... ونوع المتصفح وإعداداته
# لا بند يمنع الزحف/الوصول الآلي

# https://awqaf.gov.sa/ar/sla (HTTP 200, 89123 bytes)
تبيّن اتفاقية مستوى الخدمة مستويات الأداء المتوقعة للخدمات المقدمة من الهيئة العامة للأوقاف، والالتزامات المرتبطة بها، ومدة إنجازها، وقنوات الدعم والمتابعة
```

```text
# Live profile endpoints (HTTP 200)
https://digitalcms.awqaf.gov.sa/ar/jsonapi/node/rules_and_regulations?... → application/vnd.api+json 171650 bytes; 34 rules items + 34 PDFs
https://digitalcms.awqaf.gov.sa/ar/jsonapi/node/media_communication?... → application/vnd.api+json 1036014 bytes; 50 items; next: ...page[offset]=50...
https://digitalcms.awqaf.gov.sa/sites/default/files/2026-12/دليل الالتزام للأوقاف.pdf → application/pdf 5313221 bytes
https://awqaf.gov.sa/ar/rules-and-regulations → text/html 93493 bytes (8 unique PDF links)
https://awqaf.gov.sa/ar/knowledge-center/guidelines → text/html 237694 bytes (25 unique PDF links)
https://www.awqaf.gov.sa/ → HTTP 200 → https://awqaf.gov.sa/ar (114847 bytes)
https://awqaf.gov.sa/sitemap.xml → application/xml 5725 bytes
```

```text
# Legacy host (HTTP 200 but robots disallowed; discovered/docs only, not fetched by scripts)
https://web.awqaf.gov.sa/ar/rss.xml → application/rss+xml 60327 bytes; 4 items («وقف نموذجي»)
https://web.awqaf.gov.sa/ar/Regulations/التعاميم → text/html 44609 bytes (intro only, no list)
```

```text
# https://bawadir.io/en/terms (HTTP 200, 23919 bytes) — GLOBAL/SHARED only, not used for awqaf verdict
8. Acceptable use You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id awqaf
```
