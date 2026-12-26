# ToS & robots audit — hrsd (وزارة الموارد البشرية والتنمية الاجتماعية)

- **id:** `hrsd`
- **authority:** وزارة الموارد البشرية والتنمية الاجتماعية
- **listing:** https://www.hrsd.gov.sa/media-center/news
- **audited:** 2026-12-26
- **verdict:** **conditional** (robots allows all used paths; ToS has no express scraping ban but restricts reproduction/public distribution absent written consent; currently no HRSD items are re-hosted; residual risks: undocumented internal API, spoofed UA, no programmatic robots enforcement, global aggregator ToS violations)

## Approach

راجعنا `_data/fetch_profiles/hrsd.json`، `docs/fetch/hrsd.md`، مدخل `hrsd` في `_data/authorities.json`، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، و`_data/feeds.json` (خلاصة `hrsd_news`)، إضافةً إلى السكربتات ذات الصلة: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، `harvest_feeds.py`، و`watch_indexes.py` و`bawadir_probe.py` (المجمّعان المشتركان). لم يُعدَّل أي سكربت أو بروفايل.

**جرد المصادر والمسارات الحية على www.hrsd.gov.sa:**
- واجهة JSON الداخلية في البروفايل: `https://www.hrsd.gov.sa/api/proxy?path=/api/v1/stelios/view/decision/compiled&page=0..2&langcode=ar` (3 صفحات قرارات؛ HTTP 200 application/json بأحجام 153,842 / 155,799 / 122,707 bytes).
- واجهة الإعلانات: `https://www.hrsd.gov.sa/api/proxy?path=/api/v1/stelios/view/announcement/compiled&page=0&langcode=ar&view_args=all` (HTTP 200 application/json).
- صفحات HTML الرسمية: `/knowledge-centre/decisions-and-regulations/ministerial-decisions` (200 HTML 36,511 bytes)، `/media-center/announcements` (200 HTML 36,805 bytes)، `/media-center/news` (قائمة authorities.json؛ 200 HTML 39,421 bytes)، وصفحات مكتشفة عبر الفحص مثل `/knowledge-centre/decisions-and-regulations` و`/ministry/about-ministry/policies-strategies`.
- ملفات PDF المذكورة كمصادر للقرارات: مثال `/sites/default/files/2026-12/110550.pdf` (HTTP 200 application/pdf 281,368 bytes، `%PDF-1.6`).
- خلاصة RSS في `_data/feeds.json`: `https://www.hrsd.gov.sa/ar/rss.xml` يحوّل إلى `https://www.hrsd.gov.sa/rss.xml` (200 application/xml 42,363 bytes، RSS 2.0، 50 عنصرًا). روابط `<link>` تشير إلى المضيف الداخلي `backend-prod.backend.svc.cluster.local` بينما يحمل `<title>` رابط `media-center/news/...` الصحيح.
- خرائط الموقع: `sitemap.xml` فهرس 10 صفحات `urlset` (غير مستخدم في البروفايل/السكربتات).
- لا SharePoint `_api` مستخدم، ولا Strapi، ولا `_next/data`، ولا search proxy.
- مجمّعات مشتركة تخص hrsd: `bawadir.io` (30 عنصر `mhrsd` في `_data/bawadir_window.json`) عبر `bawadir_probe.py`، و`rufof.com` (79 تعميمًا في `_data/watch_state.json → rufof.hrsd`) عبر `watch_indexes.py`. `law.arbiter.sa` لا يحتوي أي عنصر hrsd.

جميع الاستدعاءات تمر عبر `common.fetch_page` مع TLS متحقق (ssl_verify_result=0) دون استخدام `-k`، وكاش 900 ثانية، وretries=1، وطلبات متسلسلة للجهة.

## Robots.txt

`https://www.hrsd.gov.sa/robots.txt` (و`https://hrsd.gov.sa/robots.txt` يحوّل إليه) → HTTP 200 `text/plain; charset=UTF-8` (77 bytes):

```text
User-agent: *
Allow: /

Sitemap: https://www.hrsd.gov.sa/sitemap.xml
```

- لا توجد أي قاعدة `Disallow` ولا `Crawl-delay`.
- وفق RFC 9309 (longest-match) فإن `/api/proxy?path=...` و`/knowledge-centre/...` و`/media-center/...` و`/ar/rss.xml` و`/rss.xml` و`/sites/default/files/...pdf` كلها مطابقة لقاعدة `Allow: /` ومسموحة لكلٍّ من `common.UA` (Chrome 122) وأي UA في البروفايل (كلاهما يقع تحت `User-agent: *`).
- **لا يوجد أي مسار مستخدم محظور في robots.txt لـ hrsd.**
- `https://bawadir.io/robots.txt` → 200 `text/plain` 283 bytes: `User-agent: * / Allow: /` مع `Disallow` لـ `/api/` و`/en/signin` و`/en/browse?` و`/*?*partial=` وغيرها؛ مسار `/en/regulators/mhrsd?...` مسموح في robots (لكنه ممنوع تعاقديًا في شروط bawadir).
- `https://rufof.com/robots.txt` → 200 `text/plain` 2,071 bytes: `User-Agent: * / Allow: /` مع `Disallow` لـ `/admin` و`/account/` و`/api/` و`/search` و`/documents` وغيرها، وكتلة حظر لزواحف الذكاء الاصطناعي (ClaudeBot، GPTBot، CCBot...)؛ مسار فهرس hrsd مسموح لوكيل common.UA (لكنه ممنوع تعاقديًا في شروط rufof).

## Terms of Service

**الشروط والأحكام / الاستخدام وإخلاء المسؤولية** — `https://www.hrsd.gov.sa/how-use` (HTTP 200، 33,654 bytes؛ تاريخ آخر تحديث 2026/08/11) والنسخة الإنجليزية `https://www.hrsd.gov.sa/en/how-use` (HTTP 200، 31,056 bytes). الصفحة لا تمنع الحصد/الزحف الآلي بعبارة صريحة، لكنها تتضمن:

- في قيود الاستخدام:

> «استخدام أية وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لبوابة وزارة الموارد البشرية والتنمية الاجتماعية. القيام بأي إجراء يفرض حملاً غير معقول أو كبير أو بصورة غير مناسبة على البنية التحتية لبوابة وزارة الموارد البشرية والتنمية الاجتماعية.»

- في الروابط وحقوق الاستخدام:

> «استخدام الروابط إلى بوابة وزارة الموارد البشرية والتنمية الاجتماعية؛ باستثناء ما هو وارد أدناه، يمنع نقل أو نسخ أي من محتويات بوابة وزارة الموارد البشرية والتنمية الاجتماعية أو إنشاء أية روابط إلكترونية خاصة بها أو عرض أي منها في إطار. يمكن وضع روابط خاصة ببوابة وزارة الموارد البشرية والتنمية الاجتماعية في أية مواقع أخرى لا تتعارض في أهدافها وتوجهها العام مع أهداف وسياسات وأطر عمل البوابة الإلكترونية.»

- في الملكية الفكرية:

> «فيسمح فقط للمستخدم الشخصي وللاستخدام غير الربحي بالاستفادة من محتوى البوابة وأية معلومات منشورة عليها مع ضرورة الإشارة إلى أن بوابة وزارة العمل والتنمية الاجتماعية هي مصدر ذلك المحتوى وتلك المعلومات. وعلى الجانب الآخر فلا يجوز بأي شكل من الأشكال بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو استنساخ أو إعادة طبع أو تحميل أو إعلان أو نقل أو توزيع أو العرض بصورة علنية أو تحرير أو إنشاء أعمال مشتقة من أي مواد أو محتويات من هذه البوابة للجمهور أو لأغراض تجارية دون الحصول على الموافقة الخطية المسبقة من وزارة الموارد البشرية والتنمية الاجتماعية بالمملكة العربية السعودية. ويمنع منعا باتا أي تعديل لأي من محتويات البوابة.»

English `/en/how-use`:

> "it is only allowed for personal and non-profit usage to benefit from the Portal’s content and any information published in it, meanwhile underscoring the fact that the Ministry of Social Affairs Portal is the source of that content and information. Furthermore, it is not allowed under any circumstances to sell, license, rent, modify, copy, imitate, re-print, download, advertise, transfer, distribute, publicly display, edit, or create works derived from any of this portal's materials or content for audience or commercial purposes without obtaining a previous written acceptance from the Ministry of Social Affairs in the Kingdom of Saudi Arabia."

**سياسة الخصوصية** — `https://www.hrsd.gov.sa/ministry/about-ministry/policies-strategies/policies/privacy-policy` (HTTP 200، 32,999 bytes): تشرح جمع البيانات الشخصية والكوكيز ولا تمنع الحصد الآلي ولا تمنح رخصة إعادة نشر.

**سياسة استخدام البيانات المفتوحة** — `https://www.hrsd.gov.sa/knowledge-centre/data-and-statistics/open-data/69741` (HTTP 200، 28,739 bytes):

> «ينبغي الإشارة إلى مصدر المعلومات التي تم إعادة استخدامها عن طريق وضع رابط البوابة الخاص بالوزارة للمحافظة على الملكية الفكرية للبيانات ومصداقيتها وصحة مصدرها. ... لا يحق استخدام البيانات بطريقة توحي بأن المستخدم هو جهة رسمية، أو بأنه قد تم الترخيص بنشر تلك البيانات بشكل خاص.»

وهذه السياسة تخص البيانات المفتوحة/الإحصائية ولا ترخص إعادة نشر القرارات/التعاميم PDF.

**صفحات أخرى:** صفحة أمن المعلومات `https://www.hrsd.gov.sa/729863` (HTTP 200، 27,728 bytes) توجيهية عامة بلا منع حصد؛ `/service-level-agreement` (200) لا يتعلق بالحصد؛ `/information-security-policy` أعاد 404. المرشحات المسبقة (policies-strategies، e-participation/763067، open-data، rbic، data-and-statistics، freedom-information-policy، functional-data-quality-index، requestforshare) فُحصت حيًا وليست هي الشروط؛ الصفحة الفعلية للشروط هي `/how-use` كما في تذييل الموقع. تذييل الصفحة يحمل «جميع الحقوق محفوظة لموقع وزارة الموارد البشرية والتنمية الاجتماعية © 2026».

**bawadir.io Terms** — `https://bawadir.io/en/terms` (HTTP 200، 7,775 bytes): البند 8 Acceptable use:

> "You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation."

**rufof.com الشروط والأحكام** — `https://rufof.com/الشروط-والأحكام` (HTTP 200، 15,740 bytes، آخر تحديث 2026/10/02) البند 6:

> «يلتزم المستخدم بعدم: سحب المحتوى آليًا (Scraping) أو نسخه بالجملة بأي وسيلة، أو إعادة نشره أو بيعه، أو بناء خدمة منافسة عليه، أو استعماله في تدريب نماذج الذكاء الاصطناعي.»

## Findings

1. **Robots متسامح:** robots.txt يعيد 200 بسياسة `User-agent: * / Allow: /` بلا `Disallow` ولا `Crawl-delay`؛ كل المسارات المستخدمة (بما فيها `/api/proxy`) مسموحة وفق RFC 9309.
2. **الشروط لا تمنع الحصد الآلي صراحةً لكنها تقيد إعادة النشر:** `/how-use` تحظر العبث بالتشغيل والحمل غير المعقول، وتقصر الاستفادة على الاستعمال الشخصي/غير الربحي مع الإسناد، وتمنع النسخ/النقل/إعادة الطبع/التحميل/التوزيع/العرض العلني للجمهور أو للأغراض التجارية دون موافقة خطية مسبقة. لذلك أي حصد مستقبلي مع حفظ نسخ PDF/HTML كاملة ونشرها علنًا قد يخالف الشروط؛ الحالة الحالية روابط/بيانات وصفية فقط.
3. **لا توجد إعادة استضافة حالية لـ hrsd:** `_data/circulars.json` (50 سندًا) و`_data/manual_items.json` (29 سندًا) لا يحتويان أي ذكر لـ hrsd.gov.sa؛ `_data/feeds_window.json` يحفظ 50 عنوانًا/رابطًا من RSS بلا أصول منسوخة. هذا يمنع تصنيف الحكم noncompliant الآن.
4. **واجهة داخلية غير موثقة:** البروفايل يستخدم `/api/proxy?path=/api/v1/stelios/view/decision/compiled` و`announcement/compiled`، وهي استدعاءات Stelios AJAX داخلية يستخدمها ترقيم الموقع وليست API عامة موثقة. هي مسموحة في robots.txt والطلبات خفيفة (5-6 مسارات)، لكنها عرضة للتغير والاعتماد عليها أقل تحفظًا من صفحات HTML/خلاصة RSS.
5. **RSS رسمي لكن روابطه الداخلية معطوبة:** `/ar/rss.xml` يحوّل إلى `/rss.xml` (50 عنصرًا)؛ `<link>` يشير إلى `http://backend-prod.backend.svc.cluster.local` و`<title>` يحمل رابط الموقع الصحيح الذي يلتقطه `harvest_feeds.py`.
6. **User-Agent مزيف وغياب فحص robots:** `common.UA` متصفح Chrome 122 غير وصفي، والبروفايل بلا UA خاص؛ `common.fetch_page` و`inspect_websites.py` و`harvest_feeds.py` لا تفحص robots.txt أو Crawl-delay برمجيًا (السماح الحالي صدفةً).
7. **TLS:** hrsd يتحقق دون `-k` (ssl_verify_result=0)، لكن `insecure_fallback=True` في common.py يسمح بالسقوط الصامت إلى `curl -k` عند أي خطأ شهادة (مخاطرة عامة).
8. **سلوك مهذب وبلا تجاوزات:** 5-6 مصادر في البروفايل، طلبات متسلسلة للجهة، كاش 900 ثانية، retries=1، timeout 20-35 ثانية، `EXCLUDE_EXT` يمنع تنزيل PDF تلقائيًا؛ لا CAPTCHA/login/WAF bypass ولا SharePoint `_api` ولا Strapi ولا search proxy.
9. **GLOBAL/SHARED:** `bawadir_probe.py` يسحب bawadir.io رغم البند 8(b) الذي يمنع scrape/crawl/automated means (30 عنصر `mhrsd` في اللقطة)، و`watch_indexes.py` يسحب rufof.com رغم البند 6 الذي يمنع السحب الآلي (79 تعميمًا في `watch_state`). تُسجَّلان كمسألتين مشتركتين ولا تُستخدمان وحدهما لتحديد حكم hrsd لوجود مكشطة رسمية مباشرة.

## Verdict

**conditional** — لا يوجد مسار محظور في robots.txt ولا بند شروط يمنع الحصد الآلي صراحةً، والأرشيف الحالي لا يعيد نشر أي محتوى لـ hrsd. لكن المخاطر قائمة وتحتاج ضبطًا: واجهة `/api/proxy` الداخلية غير الموثقة، User-Agent مزيف، عدم فحص robots/Crawl-delay برمجيًا، سقوط TLS غير آمن محتمل، وقيد الشروط على النسخ/إعادة النشر العلني دون موافقة خطية مسبقة. يجب إبقاء أي إضافة مستقبلية روابط وإسنادًا فقط دون إعادة استضافة PDF/HTML علنًا، وتصحيح المخالفتين المشتركتين للمجمّعين.

## Required changes / Mitigations

**مطلوب:**
- الإبقاء على الأرشيف خاليًا من إعادة نشر PDF/HTML الكامل لـ hrsd، والاكتفاء بالروابط الرسمية والإسناد وحفظ حقل `source` لكل عنصر مستقبلي؛ أي إعادة نشر علنية تتطلب موافقة خطية مسبقة من الوزارة.
- استبدال User-Agent المزيف في `common.py`/البروفايل بوكيل وصفي مثل `t3meem-archive/1.0 (+contact)`.
- إضافة فحص برمجي لـ robots.txt واحترام Crawl-delay/تأخير مهذب قبل الطلبات.
- تقييد `insecure_fallback` بحيث لا يُسمح بـ `curl -k` تلقائيًا إلا باستثناء موثق.
- تخفيض الاعتماد على `/api/proxy` غير الموثق وتفضيل صفحات HTML الرسمية و/أو خلاصة RSS كمصدر أساسي، وعدم توسيع الترقيم دون سقف وتأخير.
- إيقاف/تعديل سحب bawadir.io وrufof.com الآلي في `bawadir_probe.py` و`watch_indexes.py` التزامًا بشروطهما (GLOBAL/SHARED).

**تحسينات وقائية:**
- الالتزام بحدود سياسة البيانات المفتوحة للبيانات الإحصائية فقط (الإسناد، عدم التحريف، عدم الإيحاء بالصفة الرسمية) وعدم اعتبارها ترخيصًا لإعادة نشر القرارات/التعاميم.
- إبقاء الوتيرة المنخفضة (كاش 900 ثانية، retries=1، طلبات متسلسلة) وعدم تنزيل PDFs آليًا أثناء الفحص.
- مراجعة دورية لـ `/how-use` وrobots.txt وتسجيل النتيجة في `_data/sweep_log.json`.

## Evidence quotes

```text
# https://www.hrsd.gov.sa/robots.txt (HTTP 200, text/plain, 77 bytes)
User-agent: *
Allow: /

Sitemap: https://www.hrsd.gov.sa/sitemap.xml
```

```text
# https://www.hrsd.gov.sa/how-use (HTTP 200, 33,654 bytes)
استخدام أية وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لبوابة وزارة الموارد البشرية والتنمية الاجتماعية.
القيام بأي إجراء يفرض حملاً غير معقول أو كبير أو بصورة غير مناسبة على البنية التحتية لبوابة وزارة الموارد البشرية والتنمية الاجتماعية.
```

```text
# https://www.hrsd.gov.sa/how-use (HTTP 200, 33,654 bytes)
فيسمح فقط للمستخدم الشخصي وللاستخدام غير الربحي بالاستفادة من محتوى البوابة وأية معلومات منشورة عليها مع ضرورة الإشارة إلى أن بوابة وزارة العمل والتنمية الاجتماعية هي مصدر ذلك المحتوى وتلك المعلومات. وعلى الجانب الآخر فلا يجوز بأي شكل من الأشكال بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو استنساخ أو إعادة طبع أو تحميل أو إعلان أو نقل أو توزيع أو العرض بصورة علنية ... للجمهور أو لأغراض تجارية دون الحصول على الموافقة الخطية المسبقة
```

```text
# https://www.hrsd.gov.sa/en/how-use (HTTP 200, 31,056 bytes)
it is only allowed for personal and non-profit usage to benefit from the Portal’s content and any information published in it, meanwhile underscoring the fact that the Ministry of Social Affairs Portal is the source of that content and information. Furthermore, it is not allowed under any circumstances to sell, license, rent, modify, copy, imitate, re-print, download, advertise, transfer, distribute, publicly display, edit, or create works derived from any of this portal's materials or content for audience or commercial purposes without obtaining a previous written acceptance
```

```text
# https://www.hrsd.gov.sa/knowledge-centre/data-and-statistics/open-data/69741 (HTTP 200, 28,739 bytes)
ينبغي الإشارة إلى مصدر المعلومات التي تم إعادة استخدامها عن طريق وضع رابط البوابة الخاص بالوزارة للمحافظة على الملكية الفكرية للبيانات ومصداقيتها وصحة مصدرها. ... لا يحق استخدام البيانات بطريقة توحي بأن المستخدم هو جهة رسمية
```

```text
# https://www.hrsd.gov.sa/api/proxy?path=/api/v1/stelios/view/decision/compiled&page=0&langcode=ar (HTTP 200, application/json, body 153,842 bytes)
{"stelios_ajax_response":true,"commands":[{"command":"update
```

```text
# https://www.hrsd.gov.sa/ar/rss.xml -> https://www.hrsd.gov.sa/rss.xml (HTTP 200, application/xml, 42,363 bytes)
<?xml version="1.0" encoding="utf-8"?>
<rss xmlns:dc="http://purl.org/dc/elements/1.1/" version="2.0" xml:base="http://backend-prod.backend.svc.cluster.local/">
```

```text
# https://bawadir.io/en/terms (HTTP 200, 7,775 bytes)
8. Acceptable use You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.
```

```text
# https://rufof.com/الشروط-والأحكام (HTTP 200, 15,740 bytes)
6 . ما لا يجوز يلتزم المستخدم بعدم: سحب المحتوى آليًا (Scraping) أو نسخه بالجملة بأي وسيلة، أو إعادة نشره أو بيعه، أو بناء خدمة منافسة عليه، أو استعماله في تدريب نماذج الذكاء الاصطناعي.
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id hrsd
```
