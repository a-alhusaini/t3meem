# ToS & robots audit — cst (هيئة الاتصالات والفضاء والتقنية)

- **id:** `cst`
- **authority:** هيئة الاتصالات والفضاء والتقنية
- **listing:** https://www.cst.gov.sa/regulations-and-licenses
- **audited:** 2026-12-26
- **verdict:** **conditional** (robots يسمح بكل المسارات المستخدمة والشروط لا تمنع الحصد الآلي صراحةً، لكن UA متصفح مزيف ولا فحص robots/Crawl-delay برمجيًا، و`insecure_fallback` عام قد يستخدم `-k`، وبند حقوق الملكية يحظر النسخ/النشر الكامل دون موافقة إلا للاقتباس البحثي بالإحالة)

## Approach

راجعنا `_data/fetch_profiles/cst.json`، و`docs/fetch/cst.md`، ومدخل `cst` في `_data/authorities.json` (method=manual، bawadir_id=citc)، و`_data/feeds.json` (لا خلاصة RSS/Atom لـ cst)، و`_data/tos_profiles/_template.json`، و`docs/tos/README.md`، و`_data/sweep_log.json` (`authorities.cst`)، و`_data/inspection_state.json` (`cst`)، و`_data/coverage.json` (`auth:cst`)، إضافةً إلى السكربتات: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، `sources.py`، وسكربتات الحصد/المجمّعات (`harvest_*.py`، `bawadir_probe.py`، `watch_indexes.py`) للتأكد من عدم وجود مكوّن آخر يخص cst. لم يُعدَّل أي سكربت أو بروفايل.

**جرد المصادر المستخدمة/الموثقة على المضيف الوحيد `www.cst.gov.sa` (و`cst.gov.sa` يحوّل إليه):**
- `GET https://www.cst.gov.sa/regulations-and-licenses` (صفحة الإدراج/القائمة في `_data/authorities.json`).
- `GET https://www.cst.gov.sa/_next/data/gIhWtOnZJB1TTZOrZdJH3/regulations-and-licenses/regulations.json` (JSON لـ Next.js، HTTP 200، 129,622 bytes، `TotalRecords=109`).
- `GET https://www.cst.gov.sa/_next/data/gIhWtOnZJB1TTZOrZdJH3/regulations-and-licenses/decisions.json` (HTTP 200، 122,378 bytes، `TotalRecords=151`).
- `GET https://www.cst.gov.sa/regulations-and-licenses/regulations` و`/decisions` (صفحتا HTML رسميتان، HTTP 200، ~179KB و~175KB).
- صفحات التفاصيل: `/regulations-and-licenses/regulations/<slug>` و`/regulations-and-licenses/decisions/<slug>` (HTTP 200؛ مثل `retail-telecom-services-tariff-regulations-1631` و`approval-of-update-retail-telecom-services-tariff-1574` و`Document-442` الذي يعيد 301 ثم 200).
- واجهات JSON العامة التي يستدعيها المتصفح (موثقة في البروفايل/الدليل، POST فقط): `POST /api/feature/DocumentsNewResult` (200، 152,677 bytes، 109 سجلات)، `POST /api/feature/DecisionsNewResult` (200، 101,722 bytes، 151 سجلًا)، `POST /api/feature/PublicConsultationsNewResult` (200 JSON)، `GET /api/feature/GetPdfUrl?documentId=<Id>&fileId=<FileId>&lang=ar` (200 JSON → `-/media/<hash>.pdf`)، و`GET /api/feature/Search/SearchResult` (200 JSON 39 bytes). `GET` على واجهات POST يعيد `{"error":"HTTP method is not allowed."}`.
- ملفات PDF الأصلية عبر `https://www.cst.gov.sa/-/media/<hash>.pdf` (مثال `59A8B09C51B1433485DA604C0CEB2284.pdf`: HTTP 200 `application/pdf`، 1,360,310 bytes، يبدأ بـ `%PDF-1.7`).
- `https://www.cst.gov.sa/sitemap.xml` (HTTP 200 `text/xml`، 1,909 bytes، فهرس من 13 صفحة) و`https://www.cst.gov.sa/about/sitemap` (HTTP 200 HTML). الخلاصات `/rss.xml` وغيرها 404.
- صفحات السياسات المفحوصة: `/about/terms-of-use`، `/en/about/terms-of-use`، `/about/privacy-policy`، `/knowledge-center/open-data`، `/en/knowledge-center/open-data`، `/about/freedom-of-information-policy`، `/about/accessibility-policy` (كلها HTTP 200). رابط التذييل `https://open.data.gov.sa/ar/home` (HTTP 200) ليس مستخدمًا في أي جلب لـ cst.
- لا يوجد SharePoint `_api` ولا Strapi ولا search proxy ولا سكربت `harvest_cst.py`؛ `_next/data` مسار بيانات Next.js العام الذي يخدمه الموقع لنفس الصفحات.

**المجمّعات:** لا تظهر cst/citc في `_data/bawadir_window.json` (1,478 عنصرًا لـ 45 جهة، و`citc`/`cst` غائب تمامًا رغم `bawadir_id=citc` في authorities)، ولا في `_data/arbiter_items.json`، ولا في rufof (`watch_indexes.py` يغطي sama/ia/moj/momah/hrsd فقط). لذلك لا يوجد مكوّن مجمّع لهذا الحكم ولا مسألة GLOBAL/SHARED مستندة إليه.

## Robots.txt

`https://www.cst.gov.sa/robots.txt` → HTTP 200 `text/plain` (118 bytes)، و`https://cst.gov.sa/robots.txt` يحوّل إلى نفس الملف:

```text
User-agent: *
    Disallow: /admin/
    Disallow: /login/
    Allow: /
    Sitemap: https://www.cst.gov.sa/sitemap.xml
```

- لا يوجد `Crawl-delay` (القيمة `null`).
- وفق RFC 9309 longest-match: مجموعة `User-agent: *` تطبق على `common.UA` (Chrome/122، لأن `headers` و`fetch_urls[].headers` فارغة في البروفايل) وعلى أي UA آخر. القاعدتان الوحيدتان `Disallow` هما `/admin/` و`/login/`، و`Allow: /` يسمح بكل ما عداهما.
- **لا يوجد أي مسار مستخدم أو موثق يطابق `/admin/` أو `/login/`.** جميع مسارات cst المذكورة أعلاه مسموحة: listing، `/_next/data/...json`، `/regulations-and-licenses/...`، `/api/feature/...`، `/-/media/...pdf`، `/sitemap.xml`، `/about/sitemap`، وصفحات السياسات.
- TLS يتحقق عاديًا دون `-k`: تشغيل `verify_site_profile.py --live` أعاد `[OK] cst ... http=200 bytes=129622 candidates=1 kw=6`، و`inspection_state.json` يسجل `tls_insecure=false`، والطلبات الحية بـ curl دون `-k` نجحت بـ HTTP 200.
- `https://open.data.gov.sa/robots.txt` → `User-agent: * / Allow: /` بلا `Crawl-delay`، لكن المضيف غير مستخدم في الجلب.

## Terms of Service

**سياسة الاستخدام / شروط الاستخدام** — `https://www.cst.gov.sa/about/terms-of-use` (HTTP 200، 196,340 bytes) والنسخة الإنجليزية `https://www.cst.gov.sa/en/about/terms-of-use` (HTTP 200، 176,384 bytes):

> «تعد جميع محتويات الموقع من خدمات ومعلومات ملكًا للهيئة، وهي محمية بالكامل طبقاً للأنظمة السعودية لحقوق النشر والعلامات التجارية وحقوق الملكية الفكرية. ما لم ينص على خلاف ذلك، لا يجوز بيع خدمات الموقع وموادها أو ترخيصها أو تأجيرها أو تعديلها أو نسخها أو استنساخها أو إعادة طبعها أو تحميلها أو الإعلان عنها أو نقلها أو توزيعها أو عرضها بصورة علنية أو تحريرها أو إنشاء أعمال مشتقة منها للجمهور أو لأغراض تجارية، دون الحصول على الموافقة المسبقة من الإدارة العامة لتقنية المعلومات بالهيئة إلا للأغراض العلمية والبحثية ونشر الوعي فيجوز الاقتباس بشرط الإحالة إلى الموقع. يمنع منعاً باتاً أي تعديل لأي من محتويات الموقع.»

> «استخدام أية وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لموقع الهيئة. القيام بأي إجراء يفرض حملاً غير معقول أو كبير أو بصورة غير مناسبة على البنية التحتية لموقع الهيئة.»

> «يمنع إنشاء أية روابط إلكترونية خاصة بالموقع أو عرض أي منها في إطار أو وضع روابطها في أي موقع ما عدا وضع روابط خاصة بالخدمات في مواقع لا تتعارض في أهدافها وتوجهها العام مع أهداف وسياسات وأطر عمل الخدمات الإلكترونية التابعة للهيئة.»

- **لا يوجد بند يمنع الحصد/الزحف/الروبوتات/Data Mining صراحةً**، لكن الشروط تحظر اعتراض التشغيل والحمل غير المعقول، وتقصر النسخ/النشر/العرض العلني/الاستخدام التجاري على موافقة مسبقة أو اقتباس علمي/بحثي/توعوي مع الإحالة، وتمنع التعديل وتقيّد إنشاء الروابط.

**البيانات المفتوحة** — `https://www.cst.gov.sa/knowledge-center/open-data` (HTTP 200، 179,570 bytes) و`/en/knowledge-center/open-data`:

> «تعرف البيانات المفتوحة بأنها مجموعة محددة من المعلومات العامة يمكن قراءتها آلياً، تكون متاحة للعموم مجاناً ودون قيود، ويمكن لأي فرد أو جهة عامة أو خاصة استخدامها أو مشاركتها. ... يجب الإشارة إلى مصدر المعلومات التي تم إعادة استخدامها عن طريق وضع رابط البوابة الإلكترونية لهيئة الاتصالات والفضاء والتقنية للمحافظة على الملكية الفكرية للبيانات ومصداقيتها وصحة مصدرها.»

هذه الصفحة تخص مجموعات البيانات على بوابة البيانات السعودية المفتوحة وتشترط الإسناد وعدم التحريف وعدم الاستخدام السياسي/غير النظامي؛ وليست ترخيصًا لإعادة نشر ملفات الوثائق التنظيمية PDF كاملة.

**سياسة الخصوصية** — `https://www.cst.gov.sa/about/privacy-policy` (HTTP 200، 188,583 bytes، آخر تحديث 13 يوليو 2025): تعالج البيانات الشخصية ولا تتضمن منعًا للحصد الآلي. **سياسة حرية المعلومات** و**سياسة سهولة الوصول** (HTTP 200) لا تتضمنان منعًا للحصد كذلك.

## Findings

1. **Robots متسامح:** جميع مسارات cst المستخدمة/الموثقة مسموحة في robots.txt (`User-agent: *`، `Allow: /`، `Disallow` فقط لـ `/admin/` و`/login/`)، وبلا `Crawl-delay`. لا مسار محظور.
2. **لا منع صريح للحصد الآلي:** شروط الاستخدام (عربي/إنجليزي) لا تذكر الحصد أو الزحف أو الروبوتات أو Data Mining، لكنها تحظر اعتراض التشغيل وفرض حمل غير معقول، وتتضمن بند حقوق ملكية صارمًا وبند قيود على الروابط.
3. **حقوق النشر وإعادة النشر:** الشروط تمنع النسخ/الاستنساخ/إعادة الطبع/التحميل/النشر/التوزيع/العرض العلني/الاستخدام التجاري دون موافقة مسبقة إلا للاقتباس العلمي/البحثي/التوعوي بشرط الإحالة، وتمنع التعديل. الأرشيف الحالي **لا يحتوي أي عنصر cst/citc** في `_data/circulars.json` أو `_data/manual_items.json` ولا أي PDF/HTML محفوظ لـ cst تحت `assets/`، فلا توجد إعادة استضافة حالية. أي إضافة مستقبلية يجب أن تلتزم بالربط والإسناد وعدم حفظ/نشر الأصل الكامل دون إذن.
4. **السلوك الفعلي:** البروفايل يستخدم فقط صفحات/JSON عامة وواجهات POST عامة موثقة يستدعيها المتصفح؛ لا SharePoint `_api` ولا Strapi ولا search proxy ولا تجاوز CAPTCHA/تسجيل دخول/جدار دفع. الوتيرة منخفضة: نحو 4–6 طلبات لكل دورة، كاش افتراضي 900s، `retries=1`، طلب متسلسل لكل جهة، و`EXCLUDE_EXT` يمنع تنزيل PDF تلقائيًا، ولا زحف شامل لـ 12,784 رابط sitemap.
5. **UA وrobots وTLS:** `common.UA` متصفح Chrome 122 مزيف غير وصفي؛ لا يوجد فحص برمجي لـ robots/Crawl-delay في `common.fetch_page` أو `inspect_websites.py`؛ `insecure_fallback=True` عام قد يسقط إلى `curl -k` عند أي خطأ TLS رغم أن `www.cst.gov.sa` يتحقق TLS بنجاح دون `-k` (لم يُستخدم `-k` فعليًا في سجلات cst).
6. **الإسناد:** لا توجد عناصر مؤرشفة لـ cst حاليًا، و`sweep_log.authorities.cst` و`coverage.json (auth:cst)` يسجلان فحصًا يدويًا/آليًا بلا تعاميم داخل النافذة؛ عند إضافة أي سند لاحقًا يجب حفظ `source` الرسمي وإسناد «هيئة الاتصالات والفضاء والتقنية».

## Verdict

**conditional** — لا يوجد تعارض مع robots.txt ولا بند صريح يمنع الحصد الآلي، والسلوك الحالي منخفض الوتيرة ولا يعيد نشر محتوى cst ولا يستخدم تجاوزات. لكن المخاطر قائمة وقابلة للمعالجة: User-Agent متصفح مزيف، غياب فحص robots/Crawl-delay برمجيًا، سقوط TLS العام إلى `-k`، وبند حقوق الملكية/الروابط الذي يقيّد أي إعادة نشر أو ربط مستقبلي. لا يوجد مسار محظور ولا إعادة استضافة حالية، لذا لا يُرقّى الحكم إلى noncompliant.

## Required changes / Mitigations

**مطلوب/موصى به:**
- استبدال `common.UA` (Chrome/122 المزيف) بوكيل وصفي صادق مثل `t3meem-archive/1.0 (+contact)` وعدم انتحال متصفح.
- إضافة قراءة وتطبيق `robots.txt` وفق RFC 9309 longest-match وفرض `Crawl-delay` إن وجد قبل الطلب في `common.fetch_page`، وتخطي/تسجيل أي مسار `Disallowed`.
- تقييد `insecure_fallback` في `common.py` أو قصره على مضيفين معروفين بسلسلة شهادة ناقصة مع تسجيل أي استخدام لـ `-k`؛ cst لا يحتاج `-k`.
- الإبقاء على الأرشيف الحالي بلا إعادة استضافة: روابط وبيانات وصفية وإسناد «هيئة الاتصالات والفضاء والتقنية» فقط، وعدم حفظ/نشر PDF/HTML كاملة علنًا دون موافقة كتابية مسبقة؛ عند الاقتباس الالتزام بالأغراض العلمية/البحثية/التوعوية مع الإحالة وعدم التعديل.
- مراجعة بند الروابط قبل نشر روابط مباشرة لموقع الهيئة على صفحات عامة، والاكتفاء بسياق متوافق الأهداف أو طلب إذن مسبق عند الحاجة، وعدم الإيحاء برعاية رسمية.
- عند استخدام أي بيانات من صفحة البيانات المفتوحة: عدم التحريف، الإشارة إلى رابط البوابة الإلكترونية للهيئة، وعدم الاستخدام السياسي/غير النظامي/المخالف للأنظمة.
- الإبقاء على الوتيرة المنخفضة والكاش (900s) و`retries=1`، وعدم زحف sitemap كامل أو تنزيل PDFs تلقائيًا، ومراقبة تغيّر `buildId` في `/_next/data/...` والاعتماد على صفحات HTML عند 404.
- لا إجراء GLOBAL/SHARED خاص بـ cst لأن الجهة غير موجودة في لقطات bawadir/arbiter/rufof الحالية؛ أي إضافة مستقبلية تُدقّق ضمن تدقيق المجمّع المخصص.

## Evidence quotes

```text
# https://www.cst.gov.sa/robots.txt (HTTP 200, text/plain, 118 bytes)
User-agent: *
    Disallow: /admin/
    Disallow: /login/
    Allow: /
    Sitemap: https://www.cst.gov.sa/sitemap.xml
```

```text
# https://www.cst.gov.sa/about/terms-of-use (HTTP 200, 196,340 bytes)
تعد جميع محتويات الموقع من خدمات ومعلومات ملكًا للهيئة، وهي محمية بالكامل طبقاً للأنظمة السعودية لحقوق النشر والعلامات التجارية وحقوق الملكية الفكرية. ما لم ينص على خلاف ذلك، لا يجوز بيع خدمات الموقع وموادها أو ترخيصها أو تأجيرها أو تعديلها أو نسخها أو استنساخها أو إعادة طبعها أو تحميلها أو الإعلان عنها أو نقلها أو توزيعها أو عرضها بصورة علنية أو تحريرها أو إنشاء أعمال مشتقة منها للجمهور أو لأغراض تجارية، دون الحصول على الموافقة المسبقة من الإدارة العامة لتقنية المعلومات بالهيئة إلا للأغراض العلمية والبحثية ونشر الوعي فيجوز الاقتباس بشرط الإحالة إلى الموقع. يمنع منعاً باتاً أي تعديل لأي من محتويات الموقع.
```

```text
# https://www.cst.gov.sa/en/about/terms-of-use (HTTP 200, 176,384 bytes)
Unless otherwise specified, the website's services and materials may not be sold, licensed, rented, modified, copied, reproduced, reprinted, downloaded, advertised, transferred, distributed, displayed in public, edited, or used to produce works for public or commercial purposes, without obtaining the prior approval of CST General Administration of Information Technology, except for scientific, research and awareness-raising purposes, wherein quoting the website is permissible on condition that its name is provided as a reference. Under no circumstances shall any of the website's contents be modified.
```

```text
# https://www.cst.gov.sa/about/terms-of-use — القيود على الاستخدام
استخدام أية وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لموقع الهيئة.
القيام بأي إجراء يفرض حملاً غير معقول أو كبير أو بصورة غير مناسبة على البنية التحتية لموقع الهيئة.
```

```text
# https://www.cst.gov.sa/about/terms-of-use — استخدام الروابط إلى موقع الهيئة
يمنع إنشاء أية روابط إلكترونية خاصة بالموقع أو عرض أي منها في إطار أو وضع روابطها في أي موقع ما عدا وضع روابط خاصة بالخدمات في مواقع لا تتعارض في أهدافها وتوجهها العام مع أهداف وسياسات وأطر عمل الخدمات الإلكترونية التابعة للهيئة.
```

```text
# https://www.cst.gov.sa/knowledge-center/open-data (HTTP 200, 179,570 bytes)
تعرف البيانات المفتوحة بأنها مجموعة محددة من المعلومات العامة يمكن قراءتها آلياً، تكون متاحة للعموم مجاناً ودون قيود، ويمكن لأي فرد أو جهة عامة أو خاصة استخدامها أو مشاركتها. ... يجب الإشارة إلى مصدر المعلومات التي تم إعادة استخدامها عن طريق وضع رابط البوابة الإلكترونية لهيئة الاتصالات والفضاء والتقنية للمحافظة على الملكية الفكرية للبيانات ومصداقيتها وصحة مصدرها.
```

```text
# https://www.cst.gov.sa/_next/data/gIhWtOnZJB1TTZOrZdJH3/regulations-and-licenses/regulations.json
HTTP 200 application/json 129,622 bytes — TotalRecords=109
# https://www.cst.gov.sa/api/feature/DocumentsNewResult (POST)
HTTP 200 application/json 152,677 bytes — TotalRecords=109; GET => {"error":"HTTP method is not allowed."}
# https://www.cst.gov.sa/api/feature/DecisionsNewResult (POST)
HTTP 200 application/json 101,722 bytes — TotalRecords=151
# https://www.cst.gov.sa/api/feature/GetPdfUrl?documentId=1631&fileId=32c3dcd7-339c-40fa-9877-ec070deb7e2e&lang=ar
{"Success":true,"FileId":"32c3dcd7-339c-40fa-9877-ec070deb7e2e","FileUrl":"-/media/59A8B09C51B1433485DA604C0CEB2284.pdf","Message":null}
# https://www.cst.gov.sa/-/media/59A8B09C51B1433485DA604C0CEB2284.pdf
HTTP 200 application/pdf 1,360,310 bytes — starts with %PDF-1.7
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id cst
```
