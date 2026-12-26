# تدقيق شروط الاستخدام وrobots.txt — الهيئة السعودية للبحر الأحمر (SRSA) (`srsa`)

**تاريخ التدقيق:** 2026-12-26 · **الموقع:** https://redsea.gov.sa/ (يحوّل 301 إلى https://www.redsea.gov.sa/en) · **الحكم:** `conditional`

## Approach

فُحص الموقع الرسمي live عبر `curl` وPython في 2026-12-26، وشمل الجرد:
- `_data/fetch_profiles/srsa.json` (6 صفحات `html-section` + `discovered.circular_urls` + وصف sitemap/robots).
- `_data/authorities.json` (مدخل `srsa`، method=manual، listing=https://redsea.gov.sa/، bawadir_id=srsa).
- `_data/feeds.json` (لا يوجد أي مدخل لـ srsa).
- السكربتات المشتركة: `common.py`, `inspect_websites.py`, `verify_site_profile.py`, `monitor.py`, `coverage_audit.py`, `probe_authorities.py`، ومجمّع `bawadir_probe.py` (لأن srsa يظهر في قائمة 78 جهة الحية لدى بوادر).
- حالة الأرشيف: لا عناصر srsa في `_data/circulars.json` أو `_data/manual_items.json` أو `_data/arbiter_items.json`، ولا ملفات srsa/redsea في `assets`.

## Robots.txt

- `https://redsea.gov.sa/robots.txt` → HTTP 301 إلى `https://www.redsea.gov.sa/robots.txt` الذي يعيد **HTTP 200** (`text/plain`، 913 بايت). المضيفان يشتركان في نفس الملف.
- القواعد: `User-agent: *` مع `Allow` لامتدادات css/js/صور تحت `/core/` و`/profiles/` و`Disallow` لـ `/core/`، `/profiles/`، `/sites/README.txt`، `/themes/README.txt`، `/web.config`، `/admin/`، `/search/`، `/comment/reply/`، `/filter/tips`، `/node/add/`، `/user/register`، `/user/password`، `/user/login`، `/user/logout`، `/media/oembed`، `/*/media/oembed` و`/index.php/...`. **لا يوجد `Crawl-delay`** ولا توجيه `Sitemap`.
- وفق RFC 9309 (longest-match): جميع المسارات المستخدمة — الصفحات الست في البروفايل، الرئيسية إلى `/en`، `/en/regulations`، `/en/red-sea-media-center`، `/sitemap.xml`، `/ar/مقال/...` و`/en/article/...`، وملفات PDF تحت `/sites/default/files/YYYY-MM/` — **مسموحة**؛ لا يطابقها أي `Disallow` (`Disallow: /sites/README.txt` يخص ملف README فقط).
- المجموعة المنطبقة على `common.UA` (Chrome/122) وعلى ترويسة البروفايل (`Mozilla/5.0`) هي `User-agent: *`؛ لا توجد أي مسار مستخدم محظور. `crawl_delay_seconds = null`.

## Terms of Service

لا توجد صفحة شروط استخدام مستقلة. المرشحات التالية كلها **HTTP 404** بعنوان «404 Page Not Found / 404 صفحة غير موجودة»:
`/en/terms`، `/ar/terms`، `/en/terms-of-use`، `/ar/شروط-الاستخدام`، `/en/conditions-of-use`، `/en/terms-and-conditions`، `/ar/terms-and-conditions`، `/en/disclaimer`، `/en/copyright`، `/en/basic-page/safe-usage-policy`.

الوثيقة الحاكمة المتاحة:
- **سياسة الاستخدام الآمن (عربية):** `https://www.redsea.gov.sa/ar/سياسة-الاستخدام-الآمن` (HTTP 200، 14,183 بايت). تنص في «حقوق الملكية الفكرية»:
  > «تعد جميع حقوق الملكية الفكرية المتعلقة بالموقع، بما في ذلك النصوص والتصاميم والشعارات والعلامات التجارية والمحتوى المرئي والمكتوب، مملوكة للهيئة السعودية للبحر الأحمر أو مرخصة لها. ويحظر نسخ أو إعادة استخدام أو نشر أي من محتويات الموقع بأي وسيلة كانت دون الحصول على موافقة خطية مسبقة من الهيئة.»
  وفي «الاستخدامات غير المسموح بها»:
  > «إساءة استخدام محتوى الموقع أو انتحال صفة الهيئة أو الإيحاء بوجود اعتماد أو موافقة رسمية … إنشاء روابط أو محتوى يوحي بوجود علاقة أو شراكة أو اعتماد من الهيئة دون موافقة خطية»
  وتشمل أيضًا حظر «محاولة الوصول غير المصرح به إلى الموقع أو أنظمته أو قواعد البيانات» و«تعطيل أو التأثير سلباً على كفاءة أو توفر الموقع». لا يرد منع صريح للحصد/الزحف/الروبوتات/data mining.
- **سياسة الخصوصية:** `https://www.redsea.gov.sa/ar/السياسة-الخصوصية` و`https://www.redsea.gov.sa/en/privacy-policy` (HTTP 200، محتواها عربي) تخص البيانات الشخصية ولا تمنع الوصول الآلي.
- **سياسة استخدام البيانات المفتوحة:** `https://www.redsea.gov.sa/en/basic-page/open-data-usage-policy` و`.../ar/basic-page/syast-astkhdam-albyanat-almftwht` (HTTP 200) تخص البيانات المفتوحة وتشترط الإسناد برابط الموقع الرسمي وعدم التحريف وعدم الاستخدام السياسي/غير النظامي وعدم الإيحاء بالملكية؛ وليست رخصة عامة لملفات PDF.
- تذييل الصفحة: «© 2026 الهيئة السعودية للبحر الأحمر. جميع الحقوق محفوظة.» / «© 2026 Saudi Red Sea Authority. All rights reserved.»

## Findings

1. **جرد الـendpoints:** مضيفان فقط `redsea.gov.sa` (301 إلى www) و`www.redsea.gov.sa`. البروفايل يستخدم 6 صفحات HTML (اللوائح التنظيمية العربية، المتطلبات والاشتراطات، الأدلة، الأكواد، الضوابط والإجراءات، المركز الإعلامي العربي) ويعيد `inspect_websites.py` جلب `/en/regulations` و`/en/red-sea-media-center` (صفحتان مكتشفتان)؛ أي ~8 طلبات/دورة. الصفحات تعرض **16 رابط PDF فريدًا** (7 لوائح 2026-02، متطلبات 2026-10، دليلان 2026-10/11، 4 أكواد 2026-03، وملفا تذييل) و20 رابط مقال. `sitemap.xml` يعيد HTTP 200 بـ77 `<loc>` ولا يسرد PDF. `rss.xml` (و/ar/ و/en/) و`jsonapi` و`_api` و`api` كلها HTTP 404 HTML؛ لا SharePoint `_api` ولا `_next/data` ولا Strapi ولا search proxy. `_data/feeds.json` بلا srsa.
2. **TLS والحالة الحية:** الصفحات الست أعادت HTTP 200 بتحقق TLS صارم (`ssl_verify_result=0`، بلا `-k`) وأحجام 42,816 / 28,525 / 28,961 / 31,044 / 27,590 / 91,323 بايت، وروابط PDF عينة أعادت 200 `application/pdf`. لكن `inspection_state.srsa` و`authority_probe.json` سجلا `tls_insecure=true` بتاريخ 2026-12-22، و`common.fetch_page` فيه `insecure_fallback=True` يسقط تلقائيًا إلى `curl -k` عند أخطاء SSL.
3. **سلوك الحاصد:** `common.UA` متصفح Chrome/122 مزيف، وترويسة البروفايل `User-Agent: Mozilla/5.0` تستبدله فيُرسل سطر User-Agent واحد مقتضب (تحقق `curl -v`). لا قراءة برمجية لـ robots.txt أو Crawl-delay. لا توجد ترويسات خفية ولا تجاوز WAF/CAPTCHA/login/paywall ولا API غير موثق. المعدل منخفض (كاش 900 ثانية، retries=1، 12 خيطًا على مستوى الجهات)، و`EXCLUDE_EXT` يمنع تنزيل PDF، ومستخرج الروابط يتجاهل روابط PDF ذات `<a>` الفارغة (aria-label فقط) فلا يكتشفها تلقائيًا.
4. **حقوق النشر/إعادة النشر:** الأرشيف حاليًا **link-only** ولا يوجد أي عنصر أو ملف srsa مُعاد استضافته، لذلك لا يوجد خرق نشط لبند النسخ/النشر. لكن البند يمنع صراحةً نسخ أو إعادة استخدام أو نشر أي محتوى دون موافقة خطية مسبقة، فأي أرشفة أو إعادة نشر علنية لـ PDF/HTML كاملة مستقبلًا تتطلب إذنًا كتابيًا أو البقاء روابط مع إسناد.
5. **GLOBAL/SHARED (لا يحدد حكم srsa):** srsa يظهر في قائمة بوادر الحية (78 جهة؛ `/en/regulators/srsa` يعرض 11 أداة إجمالًا و0 داخل النافذة 2026-09-21..2026-12-22، و`_data/bawadir_window.json` بلا عناصر srsa) و`bawadir_probe.py` يزحف آليًا إلى صفحات المنظمين بـ 8 خيوط، بينما شروط bawadir.io البند 8(a)(b)(c) تحظر copy/republish/redistribute خارج الاستخدام الداخلي و«scrape, crawl, or use any robot or automated means to access the Service» واستخدام المحتوى لتدريب نماذج AI. robots.txt الخاص ببوادر يسمح بالمسارات لكن الشروط تمنع الوصول الآلي. تُسجَّل كمخالفة مشتركة ولا تُستخدم لتعيين حكم srsa (للجهة بروفايل رسمي مباشر وليست حصرًا على المجمّع). لا وجود لـ srsa في `arbiter_items.json` أو خط أساس rufof.

## Verdict

**`conditional`** — robots.txt يسمح بكل المسارات المستخدمة ولا يوجد Crawl-delay، والتحقق الصارم لـ TLS ينجح حاليًا، والأرشيف لا يعيد نشر أي محتوى srsa. لكن سياسة الاستخدام الآمن تمنع صراحةً نسخ/إعادة استخدام/نشر أي محتوى دون موافقة خطية مسبقة وتعلن جميع الحقوق محفوظة، وتوجد مخاطر إدارية/تقنية قابلة للمعالجة: UA مزيف، غياب فحص robots/Crawl-delay برمجيًا، سقوط `curl -k` الصامت المحتمل، وغياب رخصة إعادة نشر صريحة. لا يوجد مسار محظور في robots ولا حاليًا إعادة استضافة علنية تستوجب `noncompliant`.

## Required changes / Mitigations

**تغييرات مطلوبة:**
- استبدال `User-Agent: Mozilla/5.0` و`common.UA` بوكيل وصفي صادق (مثل `t3meem-archive/1.0 (+contact)`).
- إضافة قراءة robots.txt وتطبيق RFC 9309 وCrawl-delay برمجيًا في `common.fetch_page`.
- تقييد `insecure_fallback`/`curl -k` بمضيف محدد مع تسجيل صريح بدل السقوط الصامت العالمي.
- إبقاء srsa link-only وعدم إعادة نشر PDF/HTML كاملة أو المحتوى علنًا دون موافقة خطية مسبقة من الهيئة، وعدم الإيحاء بعلاقة أو اعتماد رسمي.
- إضافة حد معدل/مهلة مهذبة لكل مضيف وعدم توسيع الزحف.
- GLOBAL/SHARED: إيقاف `bawadir_probe.py` أو الحصول على إذن خطي من bawadir.io، وعدم نسخ/إعادة توزيع محتواه خارج الاستخدام الداخلي أو لتدريب نماذج AI.

**تخفيفات قائمة:**
- الإبقاء على الحجم المنخفض (6 صفحات بروفايل + حتى صفحتين مكتشفتين، كاش 900 ثانية، retries=1، بلا تنزيل PDF تلقائيًا).
- عدم استخدام أي API غير موثق وعدم محاولة تجاوز أي حجب/WAF.
- الإسناد الصريح «الهيئة السعودية للبحر الأحمر» ورابط المصدر الرسمي في أي سجل، وعدم استخدام الشعارات أو الإيحاء برعاية رسمية.
- في حال إعادة استخدام البيانات المفتوحة: الإشارة للمصدر برابط الموقع الرسمي وعدم التحريف أو الاستخدام السياسي/غير النظامي.

## Evidence quotes

- robots.txt (`https://www.redsea.gov.sa/robots.txt`, HTTP 200, 913 bytes):
  > `User-agent: *` … `Disallow: /sites/README.txt` … (لا Crawl-delay ولا Disallow يطابق مسارات المحتوى)
- سياسة الاستخدام الآمن (`/ar/سياسة-الاستخدام-الآمن`, HTTP 200):
  > «ويحظر نسخ أو إعادة استخدام أو نشر أي من محتويات الموقع بأي وسيلة كانت دون الحصول على موافقة خطية مسبقة من الهيئة.»
  > «إساءة استخدام محتوى الموقع أو انتحال صفة الهيئة أو الإيحاء بوجود اعتماد أو موافقة رسمية»
  > «© 2026 الهيئة السعودية للبحر الأحمر. جميع الحقوق محفوظة.»
- سياسة استخدام البيانات المفتوحة (`https://www.redsea.gov.sa/en/basic-page/open-data-usage-policy`, HTTP 200):
  > “When reusing the data, the source must be clearly acknowledged by including a link to the Authority’s website or the official source, in order to preserve intellectual property rights and ensure credibility.”
- شروط بوادر (`https://bawadir.io/en/terms`, HTTP 200, البند 8):
  > “You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model …”
- شهادة 404 لصفحة الشروط (`https://www.redsea.gov.sa/en/terms`):
  > `HTTP 404` — `404 Page Not Found | Red Sea Authority`
- قائمة بوادر لـ srsa (`https://bawadir.io/en/regulators/srsa?from=2026-09-21&to=2026-12-22&sort=newest`):
  > `Saudi Red Sea Authority (SRSA) … 11 instruments tracked … 0 results No issuances match these filters.`

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id srsa
```
