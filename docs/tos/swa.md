# تدقيق شروط الاستخدام وrobots.txt — الهيئة السعودية للمياه (`swa`)

**الحكم: `conditional`** — جميع مسارات الموقع الرسمي المستخدمة على `www.swa.gov.sa` مسموحة في robots.txt (Disallow فارغ) وبلا Crawl-delay، و`swa-cdn.swa.gov.sa/robots.txt` يعيد HTTP 404 فلا قيود وفق RFC 9309. لا يوجد بند تعاقدي صريح يمنع scraping/crawling/bots، والأرشيف الحالي لا يعيد استضافة أي أصل من SWA (0 عناصر و0 ملفات assets). لكن الحكم ليس `compliant` لأن «سياسة الاستخدام وإخلاء المسؤولية» و«حقوق الملكية الفكرية» تحظران صراحةً إعادة إنتاج أو نشر أو توزيع أو تعديل أي محتوى من الموقع دون إذن كتابي مسبق وتقصران الاستخدام على الشخصي غير التجاري، كما أن الجالب يستخدم UA متصفح مزيفًا (`common.UA` = Chrome/122 وبروفايل `User-Agent: Mozilla/5.0`)، ولا يوجد فحص برمجي لـ robots/Crawl-delay، و`insecure_fallback` (`curl -k`) مفعّل افتراضيًا رغم سلامة TLS. كما أن `swa` يظهر فعليًا في لقطة بوادر (35 عنصرًا) وشروط `bawadir.io` البند 8(b) تحظر الوصول الآلي؛ هذه مخالفة **GLOBAL/SHARED** مسجلة في تدقيق `id=bawadir` ولا تحدد حكم `swa` لأنه يملك بروفايل رسميًا مباشرًا وليس `arbiter/bawadir/rufof` ولا يُفحص حصريًا عبر المجمّع. لا يوجد سبب `noncompliant` حاليًا: لا مسار Disallowed مستخدم، ولا منع صريح للزحف، ولا إعادة نشر فعلية لمحتوى SWA.

## Approach

- تدقيق حيّ بتاريخ 2026-12-26 على المضيفين الرسميين `www.swa.gov.sa` (و`swa.gov.sa` يحوّل 301/200 إلى www) و`swa-cdn.swa.gov.sa`، وعلى `bawadir.io` كمكوّن مشترك لأن `swa` يظهر في لقطة بوادر وتغطية `auth:swa`.
- فُحصت: `_data/fetch_profiles/swa.json`، `docs/fetch/swa.md`، مدخل `swa` في `_data/authorities.json` (method=manual، listing=https://www.swa.gov.sa/ar/، bawadir_id=swa)، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، والسكربتات: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، `probe_authorities.py`، و`_data/feeds.json` (لا مدخل لـ swa)، و`_data/inspection_state.json`، `_data/authority_probe.json`، `_data/sweep_log.json`، `_data/coverage.json`، `_data/bawadir_window.json`.
- جُردت كل الـendpoints الحية: البروفايل (`strategy=html-section`) يستخدم ثلاثة مصادر GET: `https://www.swa.gov.sa/ar/regulations-rules` (HTTP 200 HTML 150,673 بايت)، `https://www.swa.gov.sa/ar/news` (200 HTML 138,474 بايت)، `https://www.swa.gov.sa/sitemap.xml` (200 application/xml 83,676 بايت، 696 رابط `<loc>`). الإدراج `https://www.swa.gov.sa/ar/` (200 HTML 178,967 بايت). `discovered.circular_urls` يضم 9 ملفات PDF على `swa-cdn.swa.gov.sa` (كلها 200 `application/pdf`، أحجام 454,406–30,828,957 بايت) وخبرين `/ar/news/Launches` و`/ar/news/SWaIssues` (200 HTML). الفحص الحي لصفحة اللوائح وجد أيضًا روابط PDF حية إضافية غير مدرجة في `discovered`: `SWA_Brand_Guideline_V2.pdf` (200 PDF 47,432,536 بايت) و`The_Guidance_Manual_for_Disclosure_of_Sustainability_Practices(ESG).pdf` (200 PDF 4,756,400 بايت) والرابط النسبي `/assets/regulationsRules/Regulations_Governing_the_Licensee%E2%80%99s_Compliance_in_Providing_Water_Services.pdf` (200 PDF 1,220,549 بايت). يذكر البروفايل أيضًا `/ar/chunk-LBWOH2WW.js` (200 JS 64,129 بايت، 38 `TitleAr`) و`/ar/api/search?term=...` (200 JSON 26,614 بايت، 38 عنصرًا) و`/en/regulations-rules` (200 HTML 147,476 بايت) و`/ar/media-library` (200 HTML 128,042 بايت) كملاحظات/خيارات غير مستدعاة في `fetch_urls`. لا RSS/Atom: `/ar/rss.xml` و`/rss.xml` و`/ar/feed` و`/feed` و`/sitemap_index.xml` كلها 404. لا SharePoint `_api` ولا Next.js `_next/data` ولا Strapi ولا search proxy. السكربتات العامة لا تحتوي كودًا خاصًا بـ swa؛ `coverage_audit.py` يقرأ الحالة المحلية ولا يجري طلب HTTP للموقع.
- التحقق الحي عبر `curl` بوكيل `Mozilla/5.0` وبوكيل Chrome/122 (common.UA) و`python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id swa --live --json` (نجح: `PROFILES: total=1 passed=1 failed=0 live=True`، المصادر الثلاثة 200، `tls_insecure=false`). لم تُعدّل أي سكربتات أو بروفايلات أو ملفات بيانات.

## Robots.txt

`https://www.swa.gov.sa/robots.txt` و`https://swa.gov.sa/robots.txt` (يحوّل إلى www) → **HTTP 200** `text/plain; charset=utf-8`، **67 بايت**:

```
User-agent: *
Disallow:
Sitemap: https://www.swa.gov.sa/sitemap.xml
```

`https://swa-cdn.swa.gov.sa/robots.txt` → **HTTP 404** `application/xml` (362 بايت):

```
<?xml version="1.0" encoding="UTF-8"?>
<Error>
  <Code>NoSuchKey</Code>
  <Message>The specified key does not exist.</Message>
  ...
</Error>
```

- **Crawl-delay: لا يوجد (null) على أي من المضيفين.**
- وفق RFC 9309: `Disallow:` فارغ على www لا يمنع أي مسار؛ ومضيف CDN يعيد 404 (4xx) أي لا توجد قواعد robots والوصول غير مقيّد. لا توجد مجموعة بوت خاصة تنطبق على `common.UA` (Chrome/122 المزيف) ولا على `User-Agent: Mozilla/5.0` ولا على وكيل وصفي، فتسري `User-agent: *`.
- المسارات المستخدمة كلها **Allowed** ولا يوجد أي مسار Disallowed:
  - `/ar/`، `/ar/regulations-rules`، `/ar/news`، `/sitemap.xml` (200)
  - `/ar/news/Launches`، `/ar/news/SWaIssues`، `/en/regulations-rules`، `/ar/media-library` (200)
  - `/Reports/*.pdf` و`/ServiceGuides/ar/*.pdf` على `swa-cdn.swa.gov.sa` (200 `application/pdf`)
  - `/assets/regulationsRules/...pdf`، `/ar/chunk-LBWOH2WW.js`، `/ar/api/search?term=...` (200)
  - `/robots.txt` وكل صفحات السياسات (200)
- **لا يوجد فحص برمجي** لـ robots.txt أو Crawl-delay في `common.py` أو أي سكربت مفحوص (بحث نصي: لا `RobotFileParser` ولا `robots`/`Crawl-delay`).

## Terms of Service

- **الشروط الفعلية:** «سياسة الاستخدام وإخلاء المسؤولية» `https://www.swa.gov.sa/ar/use-and-disclaimer` (HTTP 200 HTML 104,837 بايت) و`https://www.swa.gov.sa/en/use-and-disclaimer` (200 HTML 101,610 بايت)، بالإضافة إلى «حقوق الملكية الفكرية» `https://www.swa.gov.sa/ar/intellectual-property-rights` (200 HTML 105,204 بايت) و`/en/intellectual-property-rights` (200).
  - قسم **حدود الاستخدام** (AR):
    > «يُمنع إعادة إنتاج، أو نشر أيّ محتوى من الموقع دون إذن كتابي مسبق. يجب استخدام المعلومات المتاحة على الموقع بشكل شخصي وغير تجاري، ولا يُسمح بتوزيع أو تعديل المحتوى لأغراض تجارية. أيّ محاولة للاختراق، أو التلاعب ببيانات الموقع ستُعد مخالفة قانونية، وستتعامل الهيئة معها بحزم.»
  - قسم **Usage Limits** (EN):
    > «Reproduction or redistribution of any content from the site without prior written consent is prohibited. Information available on the site should be used for personal and non-commercial purposes, and content cannot be distributed or modified for commercial purposes.»
  - **سياسة الاستخدام**: «أيّ استخدام غير مصرح به للمحتويات؛ أو الخدمات المعروضة قد يعرض المستخدم للمساءلة القانونية.»
  - **حقوق الملكية الفكرية**:
    > «تعد جميع المحتويات المتاحة على موقع الهيئة السعودية للمياه، بما في ذلك النصوص، الصور، الرسومات، التصاميم، والشعارات، ملكًا للهيئة ومحميّة بموجب قوانين حقوق الملكية الفكرية المحلية والدولية. يُحظر إعادة إنتاج، توزيع، أو تعديل أي من هذه المحتويات دون إذن كتابي مسبق من الهيئة. أي استخدام غير مصرح به قد يؤدي إلى اتخاذ إجراءات قانونية ضد المخالفين.»
    > «قد تسمح الهيئة السعودية للمياه باستخدام بعض المحتويات المتاحة على موقعها لأغراض غير تجارية، بشرط الحصول على إذن كتابي مسبق، والالتزام بسياسة الاستخدام العادل. هذا الاستخدام يجب أن يكون لأغراض تعليمية، أو بحثية...»
- **سياسة الاستخدام الآمن** `https://www.swa.gov.sa/ar/safe-usage-policy` (200 HTML 118,472 بايت): لا تحظر scraping/crawling/bots صراحةً، لكنها تمنع:
  > «القيام بأي إجراء يفرض حملًا غير معقول متكررًا بصورة كبيرة أو غير مناسبة على البنية التحتية لبوابة الهيئة.»
  > «استخدام أي وسيلة تعترض الطريقة الصحيحة التي تستخدمها الهيئة في عرض بياناتها وأعمالها.»
  > «استخدام البيانات التي تحتويها بشكل مسيء بحقوق الملكية الفكرية، أو الحقوق العامة والخاصة بالمالكين للبيانات.»
- **سياسة البيانات المفتوحة** `https://www.swa.gov.sa/ar/open-data-policy` (200 HTML 107,677 بايت): تخص البيانات المفتوحة على المنصة («توعوية وغير ربحية») وتشترط:
  > «يجب على المستفيد عدم تحريف هذه البيانات أو مصدرها. ... يجب الإشارة إلى مصدر المعلومات التي تم إعادة استخدامها عن طريق وضع رابط البوابة الإلكترونية للهيئة السعودية للمياه للمحافظة على الملكية الفكرية للبيانات ومصداقيتها وصحة مصدرها.»
  ليست ترخيصًا عامًا لملفات اللوائح أو الأخبار.
- **صفحة «الأحكام والسياسات»** `https://www.swa.gov.sa/ar/terms-and-policies` (200 HTML 105,178 بايت) لا تحوي شروط استخدام بل سياسات الجودة والأمن والسلامة والشفافية والترشيد.
- **سياسة الخصوصية** `https://www.swa.gov.sa/ar/privacy-policy` (200 HTML 132,655 بايت) لا تحظر الحصد الآلي.
- **تذييل الموقع** في `https://www.swa.gov.sa/ar/`: «جميع الحقوق محفوظة للهيئة السعودية للمياه © 2026».
- **الخلاصة:** لا يوجد منع صريح لـ automated access/scraping، لكن يوجد منع صريح وقوي لإعادة إنتاج/نشر/توزيع/تعديل المحتوى دون إذن كتابي مسبق مع قصر الاستخدام على الشخصي غير التجاري. لا توجد صفحة شروط API مستقلة.

## Findings

1. **الجرد:** المضيفان الرسميان `www.swa.gov.sa` (و`swa.gov.sa` المحوّل) و`swa-cdn.swa.gov.sa`، والبروفايل يجلب ثلاث صفحات رسمية فقط ويوثّق PDFs/أخبارًا/JS/بحث JSON. `_data/feeds.json` بلا swa، والخلاصات 404. لا SharePoint `_api` ولا `_next/data` ولا Strapi ولا search proxy. `/ar/chunk-LBWOH2WW.js` و`/ar/api/search` موثقان في ملاحظات البروفايل لكنهما غير مستخدمين في `fetch_urls` ولا يستدعيهما أي سكربت. السكربتات المشتركة تتعامل مع swa عبر البروفايل/الإدراج فقط؛ `inspect_websites.py` يجلب المصادر الثلاثة ثم حتى رابطَي discovery، و`probe_authorities.py` يجلب الإدراج، و`monitor.py` يشغّل `inspect_websites` يوميًا، و`coverage_audit.py` لا يجري طلب HTTP.
2. **robots/Crawl-delay:** جميع المسارات المستخدمة Allowed وفق RFC 9309 (www Disallow فارغ؛ CDN 404 = لا قيود)، ولا Crawl-delay، ولا مسار Disallowed مستخدم. لكن `common.py` والسكربتات لا تقرأ robots.txt ولا تطبق Crawl-delay برمجيًا.
3. **الشروط وحقوق النشر:** منع صريح لإعادة إنتاج/نشر/توزيع/تعديل أي محتوى دون إذن كتابي مسبق، واستخدام شخصي غير تجاري فقط، مع مساءلة قانونية لأي استخدام غير مصرح. سياسة البيانات المفتوحة تخص منصة البيانات المفتوحة وتشترط الإسناد وعدم التحريف وعدم الاستخدام السياسي/غير المشروع/الربحي.
4. **السلوك:** `common.UA` = Chrome/122 على Windows (مزيف) وكل مصدر في البروفايل يضيف `User-Agent: Mozilla/5.0`؛ لا وكيل وصفي. الموقع يعيد 200 لكلا الوكيلين ولوكيل وصفي، TLS متحقق (`ssl_verify_result=0`، Cloudflare) بلا `-k` فعليًا، لكن `insecure_fallback=True` افتراضي في `common.fetch_page`. لا CAPTCHA/login/paywall/WAF bypass ولا POST/auth/ترويسات سرية. الوتيرة منخفضة: 3 مصادر + حتى 2 discovery لكل inspect/verify، طلب إدراج واحد للـprobe، كاش 900s، retries=1، timeout 25–35s، تعدد خيوط مشترك بين كل الجهات، ولا فحص/احترام لـ Retry-After أو حد معدل لكل مضيف.
5. **إعادة الاستضافة الحالية:** الأرشيف الحالي **لا يعيد استضافة أي أصل من SWA**: 0 عناصر swa في `_data/circulars.json` و`_data/manual_items.json` و`_data/arbiter_items.json`؛ `git ls-files assets` يسرد 81 ملفًا بلا أي ملف SWA؛ `_data/coverage.json` يسجل `auth:swa` بمرشح excluded واحد («35 إصدارًا — other×34، regulation×1؛ لا تعاميم/Circular») و0 archived؛ `_data/inspection_state.json` (2026-12-22، status=ok) يحفظ 3 صفحات كعناوين/بصمات/أعداد روابط فقط بلا PDFs. الاستثناء ميتاداتا 35 عنصرًا في `_data/bawadir_window.json` مع `source` رسمي إلى `www.swa.gov.sa/ar/news/<slug>`. أي إضافة مستقبلية تنزّل أو تنشر PDF/HTML/صور/أخبار SWA كاملة علنًا ستخالف الشروط؛ الصواب حاليًا الاكتفاء بالربط/الميتاداتا والإسناد أو الحصول على إذن كتابي.
6. **GLOBAL/SHARED — بوادر:** `swa` مدرج فعلًا في `_data/bawadir_window.json` بـ**35 عنصرًا** `regulator=swa` داخل نافذة 2026-09-21..2026-12-22 وفي `_data/coverage.json` و`docs/COVERAGE.md`. الصفحة الحية `https://bawadir.io/en/regulators/swa?from=2026-09-21&to=2026-12-22&sort=newest` أعادت HTTP 200 HTML 63,017 بايت مع `data-pages="1"` و35 مقالًا و35 رابط `/en/instruments/swa-*` ومصادر `www.swa.gov.sa`. `bawadir.io/robots.txt` (200) يسمح بالمسارات وبلا Crawl-delay، لكن شروط `https://bawadir.io/en/terms` البند 8(b) تحظر «scrape, crawl, or use any robot or automated means to access the Service» و8(a) تحظر النسخ/إعادة النشر/التوزيع خارج الاستخدام الداخلي؛ `bawadir_probe.py` يخالفها. هذه مخالفة **GLOBAL/SHARED** مسجلة في تدقيق `id=bawadir` ولا تحدد حكم `swa` لأن له بروفايلًا رسميًا مباشرًا وليس `arbiter/bawadir/rufof` ولا يُفحص حصريًا عبر المجمّع.
7. **اتساق البروفايل:** الفحص الحي لـ `/ar/regulations-rules` يعرض 12 رابط PDF فريدًا (منها `SWA_Brand_Guideline_V2.pdf` وESG manual والرابط النسبي `/assets/regulationsRules/...`) بينما `discovered.circular_urls` يسرد 9 CDN + 2 خبرًا؛ `verify_site_profile.py --id swa --live --json` نجح (`total=1 passed=1 failed=0 live=True`، `tls_insecure=false`). `inspection_state` المحفوظ يسبق البروفايل الحالي ويحفظ `/ar/news` كـdiscovered.
8. **Pre-scan:** كل الصفحات المرشحة أُعيدت 200 وهي حقيقية: `/ar/local-content` (محتوى محلي، لا شروط)، `/ar/open-data-overview` و`/ar/open-data-library` و`/ar/open-data-policy` و`/ar/open-data-request` و`/ar/public-data-request` (بيانات مفتوحة/نماذج)، `/ar/terms-and-policies` (سياسات مؤسسية أخرى)، `/ar/use-and-disclaimer` (الشروط الفعلية). كما فُحصت `/ar/intellectual-property-rights` (200) و`/ar/privacy-policy` (200) و`/ar/safe-usage-policy` (200)، و`/ar/right-to-access-information` أعادت 404.

## Verdict

**`conditional`** — robots.txt يسمح بكل المسارات المستخدمة (www Disallow فارغ، CDN 404) بلا Crawl-delay ولا مسار Disallowed، ولا منع صريح للزحف الآلي، والأرشيف الحالي لا يعيد نشر محتوى SWA. لكن الحكم ليس `compliant` بسبب المنع الصريح لإعادة إنتاج/نشر/توزيع/تعديل المحتوى دون إذن كتابي مسبق وقصر الاستخدام على الشخصي غير التجاري، وخطر أي أرشفة مستقبلية لـPDF/HTML/أخبار كاملة، واستخدام UA مزيف (`Chrome/122` و`Mozilla/5.0`) رغم قبول وكيل وصفي، وغياب فحص robots/Crawl-delay برمجيًا، و`insecure_fallback` (`curl -k`) الافتراضي رغم سلامة TLS، وغياب حد معدل لكل مضيف. لا يوجد سبب `noncompliant` حاليًا لأن لا مسار Disallowed مستخدم ولا إعادة نشر فعلية لمحتوى SWA. مخالفة شروط بوادر GLOBAL/SHARED لا تحدد حكم `swa`.

## Required changes / Mitigations

**تغييرات مطلوبة:**

- استبدال `common.UA` المزيف (Chrome/122) و`BROWSER_HEADERS` بوكيل وصفي صادق مثل `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)`، وإزالة/استبدال ترويسة البروفايل `User-Agent: Mozilla/5.0`؛ `www.swa.gov.sa` يقبل الوكيل الوصفي ويعيد 200.
- إضافة فحص robots.txt وفق RFC 9309 (مطابقة UA + longest-match + Allow/Disallow) واحترام Crawl-delay برمجيًا في `common.fetch_page` أو طبقة تُستدعى قبل `inspect_websites.py`/`verify_site_profile.py`/`probe_authorities.py`/`monitor.py`/`coverage_audit.py`.
- تعطيل `insecure_fallback` (`curl -k`) افتراضيًا أو جعله اختياريًا صريحًا مع تسجيل السبب؛ TLS لـ SWA يتحقق سليمًا (`ssl_verify_result=0`) فلا حاجة لـ`-k`.
- إبقاء أرشيف SWA على الميتاداتا/الروابط فقط مع إسناد ظاهر ورابط المصدر الرسمي، وعدم تنزيل/نشر PDF/HTML/صور/نصوص أخبار SWA كاملة علنًا دون موافقة كتابية مسبقة من الهيئة؛ عدم تفسير سياسة البيانات المفتوحة كترخيص عام لملفات اللوائح/الأخبار، وطلب إذن كتابي للاستخدام التعليمي/البحثي غير التجاري وفق صفحة حقوق الملكية الفكرية.
- إضافة حد معدل/فاصل 1–2 ثانية وتزامن 1 لكل مضيف لـ swa وعدم تشغيل `verify_site_profile --live` و`inspect_websites`/`probe_authorities` بالتوازي على الموقع؛ احترام `Retry-After` عند 429/503 وتخفيف تنزيلات PDF الكبيرة (حتى 30.8MB) وعدم تنزيلها آليًا بلا حاجة.
- عدم تحويل `/ar/chunk-LBWOH2WW.js` أو `/ar/api/search` إلى مصدر حصد/واجهة غير معلنة أو الاعتماد عليها برمجيًا دون مراجعة الشروط؛ تفضيل الصفحات الرسمية HTML و`sitemap.xml` فقط، وتوثيق أن لا SharePoint `_api` ولا `_next/data` ولا Strapi مستخدم.
- معالجة خرق شروط بوادر GLOBAL/SHARED (البند 8(b)/(a)) في تدقيق `id=bawadir` عبر إيقاف `bawadir_probe.py`/الوصول الآلي أو الحصول على إذن كتابي من `hello@bawadir.io`، وإزالة/عدم نشر لقطة بوادر أو العناصر المشتقة في المستودع العام، وعدم جعل لقطة بوادر أساس تغطية `auth:swa` بل تفضيل الفحص الرسمي المباشر وتحديث `sweep_log`.
- تحديث `discovered.circular_urls`/`docs/fetch/swa.md` ليشمل روابط PDF الحية الإضافية (`SWA_Brand_Guideline_V2.pdf` وESG manual والرابط النسبي `/assets/regulationsRules/...`) عند الحاجة، وإعادة التدقيق عند تغيير robots.txt أو السياسات أو إضافة أي أصل SWA إلى الأرشيف العام أو استخدام API/خلاصة/وكيل/TLS جديد.

**تخفيفات قائمة:**

- الوتيرة منخفضة: 3 مصادر فقط للبروفايل (regulations-rules/news/sitemap) لكل inspect/verify، طلب إدراج واحد في probe، حد أقصى رابطا discovery، كاش 900s، retries=1، timeout 25–35s، ولا تنزيل PDFs/صفحات تفاصيل بواسطة أي سكربت.
- جميع المسارات المستخدمة مسموحة في robots.txt (www HTTP 200، CDN 404) وبلا Crawl-delay، ولا مسار Disallowed مستخدم.
- TLS متحقق فعليًا بلا `-k` (`tls_insecure=false`)؛ لا CAPTCHA/login/paywall/WAF bypass ولا POST/auth/ترويسات سرية ولا API داخلي/غير موثق.
- الأرشيف الحالي لا يعيد استضافة أي PDF/HTML/صور من SWA (0 عناصر و0 ملفات assets)؛ `inspection_state.json` يحفظ بصمات/روابط فقط، ولقطة بوادر الوصفية (35 عنوانًا/رابطًا) تحمل `source` رسميًا إلى `www.swa.gov.sa/ar/news/<slug>`.
- سياسة البيانات المفتوحة تسمح بإعادة استخدام البيانات المفتوحة مع الإسناد وعدم التحريف ولأغراض غير ربحية؛ لا تُستخدم كترخيص لملفات اللوائح/الأخبار العامة.
- مخالفة شروط بوادر GLOBAL/SHARED مسجلة في تدقيق `id=bawadir` ولا تحدد حكم `swa`؛ يمكن تقليل أثرها بحصر الاعتماد على المصدر الرسمي المباشر وإزالة عناصر بوادر من التغطية.

## Evidence quotes

- **robots.txt** (`https://www.swa.gov.sa/robots.txt` و`https://swa.gov.sa/robots.txt`، HTTP 200، `text/plain`، 67 بايت، بلا Crawl-delay):
  ```
  User-agent: *
  Disallow:
  Sitemap: https://www.swa.gov.sa/sitemap.xml
  ```
- **robots CDN** (`https://swa-cdn.swa.gov.sa/robots.txt`، HTTP 404 `application/xml` 362 بايت): `<Code>NoSuchKey</Code><Message>The specified key does not exist.</Message>`؛ RFC 9309 4xx = لا قيود.
- **سياسة الاستخدام وإخلاء المسؤولية** (`https://www.swa.gov.sa/ar/use-and-disclaimer`، HTTP 200، HTML 104,837 بايت):
  > «يُمنع إعادة إنتاج، أو نشر أيّ محتوى من الموقع دون إذن كتابي مسبق. يجب استخدام المعلومات المتاحة على الموقع بشكل شخصي وغير تجاري، ولا يُسمح بتوزيع أو تعديل المحتوى لأغراض تجارية. أيّ محاولة للاختراق، أو التلاعب ببيانات الموقع ستُعد مخالفة قانونية، وستتعامل الهيئة معها بحزم.»
- **النسخة الإنجليزية** (`https://www.swa.gov.sa/en/use-and-disclaimer`، HTTP 200، HTML 101,610 بايت):
  > «Reproduction or redistribution of any content from the site without prior written consent is prohibited. Information available on the site should be used for personal and non-commercial purposes, and content cannot be distributed or modified for commercial purposes.»
- **حقوق الملكية الفكرية** (`https://www.swa.gov.sa/ar/intellectual-property-rights`، HTTP 200، HTML 105,204 بايت):
  > «يُحظر إعادة إنتاج، توزيع، أو تعديل أي من هذه المحتويات دون إذن كتابي مسبق من الهيئة. أي استخدام غير مصرح به قد يؤدي إلى اتخاذ إجراءات قانونية ضد المخالفين.»
  > «قد تسمح الهيئة السعودية للمياه باستخدام بعض المحتويات المتاحة على موقعها لأغراض غير تجارية، بشرط الحصول على إذن كتابي مسبق، والالتزام بسياسة الاستخدام العادل.»
- **سياسة الاستخدام الآمن** (`https://www.swa.gov.sa/ar/safe-usage-policy`، HTTP 200، HTML 118,472 بايت):
  > «القيام بأي إجراء يفرض حملًا غير معقول متكررًا بصورة كبيرة أو غير مناسبة على البنية التحتية لبوابة الهيئة. ... استخدام أي وسيلة تعترض الطريقة الصحيحة التي تستخدمها الهيئة في عرض بياناتها وأعمالها.»
- **سياسة البيانات المفتوحة** (`https://www.swa.gov.sa/ar/open-data-policy`، HTTP 200، HTML 107,677 بايت):
  > «يجب على المستفيد عدم تحريف هذه البيانات أو مصدرها. ... يجب الإشارة إلى مصدر المعلومات التي تم إعادة استخدامها عن طريق وضع رابط البوابة الإلكترونية للهيئة السعودية للمياه للمحافظة على الملكية الفكرية للبيانات ومصداقيتها وصحة مصدرها.»
- **الأحكام والسياسات** (`https://www.swa.gov.sa/ar/terms-and-policies`، HTTP 200، HTML 105,178 بايت): «سياسة الجودة ... سياسة الأمن والسلامة ... سياسة الشفافية ... سياسة الترشيد» (ليست شروط استخدام).
- **تذييل الموقع** (`https://www.swa.gov.sa/ar/`، HTTP 200، HTML 178,967 بايت): «جميع الحقوق محفوظة للهيئة السعودية للمياه © 2026».
- **صفحات البروفايل:** `/ar/regulations-rules` 200 HTML 150,673 بايت (12 رابط PDF فريدًا حيًا)؛ `/ar/news` 200 HTML 138,474 بايت (9 بطاقات من 224)؛ `/sitemap.xml` 200 `application/xml` 83,676 بايت (696 `<loc>`، لا PDFs)؛ `/ar/news/Launches` و`/ar/news/SWaIssues` 200 HTML.
- **PDF CDN عينة:** `https://swa-cdn.swa.gov.sa/Reports/Rules_and_conditions_for_a_non-network_water_services_management_license.pdf` → HTTP 200 `application/pdf` 499,306 بايت؛ بقية الروابط التسعة 200 بأحجام 454,406–30,828,957 بايت؛ و`SWA_Brand_Guideline_V2.pdf` 200 PDF 47,432,536 بايت.
- **بحث/JS موثقان غير مستخدمين:** `/ar/api/search?term=نظام` → 200 `application/json` 26,614 بايت (38 عنصرًا)؛ `/ar/chunk-LBWOH2WW.js` → 200 JS 64,129 بايت (38 `TitleAr`).
- **خلاصات مفقودة:** `/ar/rss.xml` و`/rss.xml` و`/ar/feed` و`/feed` و`/sitemap_index.xml` → HTTP 404 HTML 74,512 بايت؛ `_data/feeds.json` بلا swa.
- **بوادر robots/شروط** (`https://bawadir.io/robots.txt` HTTP 200؛ `https://bawadir.io/en/terms` HTTP 200 HTML 23,919 بايت؛ `/ar/terms` 200 HTML 30,508 بايت):
  > «8. Acceptable use You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.»
  > «توافق على ألّا: (أ) تنسخ المحتوى أو تعيد نشره أو توزيعه أو بيعه أو ترخيصه لغير استخدامك الداخلي؛ (ب) تستخرج البيانات آلياً أو تستخدم أي روبوت أو وسيلة آلية للوصول إلى الخدمة...»
- **بوادر صفحة swa** (`https://bawadir.io/en/regulators/swa?from=2026-09-21&to=2026-12-22&sort=newest`، HTTP 200، HTML 63,017 بايت): `data-pages="1"`، 35 مقالًا و35 رابط `/en/instruments/swa-*` ومصادر `www.swa.gov.sa/ar/news/...`؛ `_data/bawadir_window.json` يضم 35 عنصرًا `regulator=swa`.
- **UA والتوافق:** الموقع أعاد HTTP 200 لكل من وكيل Chrome/122 (common.UA) و`Mozilla/5.0` (البروفايل) والوكيل الوصفي `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)` على `/ar/` و`/ar/use-and-disclaimer` و`/robots.txt`، وعلى PDF عينة على CDN (454,406 بايت)، مع `ssl_verify_result=0` و`server: cloudflare`.
- **التحقق الحي للبروفايل:** `verify_site_profile.py --repo . --id swa --live --json` → `PROFILES: total=1 passed=1 failed=0 live=True`، المصادر الثلاثة HTTP 200، `tls_insecure=false`.

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id swa
```

يجب أن يطبع `OK   swa` ويخرج بالرمز 0.

وللتحقق من البروفايل الرسمي حيًا (اختياري، 3 مصادر):

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id swa --live
```