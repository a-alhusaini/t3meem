# wera — هيئة تنظيم المياه والكهرباء / الهيئة السعودية لتنظيم الكهرباء (سيرا)

**Verdict: conditional** — robots.txt يسمح بكل المسارات ولا يوجد منع صريح للحصد الآلي، لكن سياسة الاستخدام تمنع التحميل غير المعقول وتقيّد نسخ/تحميل/نشر محتويات البوابة علنًا أو تجاريًا دون موافقة خطية مسبقة، والجالب يعتمد على واجهة Sitecore SSC غير الموثقة كـAPI عام وبـUA متصفح مزيف. الأرشيف الحالي لا يعيد نشر أي ملف من sera.gov.sa.

## Approach

- راجعت `_data/fetch_profiles/wera.json` و`docs/fetch/wera.md` (والبروفايل المكرر وظيفيًا `sera.json`)، ومدخل `wera` في `_data/authorities.json`، و`_data/tos_profiles/_template.json`، و`docs/tos/README.md`.
- السكربتات العامة المستخدمة: `common.py` و`inspect_websites.py` و`verify_site_profile.py` و`monitor.py` و`coverage_audit.py`؛ لا يوجد فيها كود خاص بـ wera/sera، وإنما تقرأ البروفايل. لا توجد خلاصة لـ wera/sera في `_data/feeds.json`.
- جردت كل المسارات الحية: 3 استعلامات JSON على `https://www.sera.gov.sa/sitecore/api/ssc/aggregate/content/Items` (Rule Item، Guideline Item، News Item) بمفتاح `sc_apikey` العام المضمّن في JS، والصفحة الرئيسية `https://www.sera.gov.sa/ar/`، و`sitemap.xml`، و8 روابط PDF مكتشفة على `/-/media/*.ashx`. لا توجد SharePoint `_api` أو `_next/data` أو Strapi أو search proxy.
- فحصت الشروط الحية: `usage-policy` (الشروط الفعلية)، `privacy-policy`، `channels-terms-and-conditions`، `access-policy...`، `open-data-policy`، `open-data`، `service-level-agreement`، وصفحة حقوق المستهلك. لا توجد صفحة مستقلة terms-of-use.
- تحققت من سلوك الجالب ومن الأرشيف: `verify_site_profile.py --id wera --live` نجح (HTTP 200، 17,265 bytes)، والأرشيف (`_data/circulars.json` و`_data/manual_items.json`) لا يحتوي أي عنصر أو ملف مصدره sera.gov.sa.

## Robots.txt

- `https://www.sera.gov.sa/robots.txt` (HTTP 200 text/plain) و`https://sera.gov.sa/robots.txt` (HTTP 200) يعيدان:

```
User-agent: *
Disallow:
Sitemap: https://www.sera.gov.sa/sitemap.xml
```

- `Disallow:` فارغ ⇒ السماح بكل المسارات لجميع الوكلاء وفق RFC 9309 longest-match. لا يوجد أي مسار مستخدم (أو Disallowed) ولا يوجد `Crawl-delay` (null).
- TLS صالح عادي دون `-k`؛ الطلبات الثلاثة للـAPI تعيد HTTP 200 application/json (8 و23 و67 عنصرًا)، وبدون `sc_apikey` تعيد HTTP 400. `sitemap.xml` يعيد HTTP 200 application/xml (34,197 bytes، 166 رابطًا). ملف PDF تجريبي أعاد HTTP 206 application/pdf ويبدأ بـ `%PDF-1.7`.

## Terms of Service

- **سياسة الإستخدام** (`.../office-policies-categories/usage-policy`، HTTP 200، آخر تعديل 2025-04-08) هي الشروط الفعلية. لا يوجد فيها منع صريح لـ scraping/crawling/bots/data mining، لكنها تقرّ بالامتناع عن:
  - «استخدام أي وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح للبوابة.»
  - «القيام بأي إجراء يفرض حملاً غير معقول أو كبير بصورة غير مناسبة على البنية التحتية للبوابة.»
- **حقوق الملكية** في السياسة نفسها: «جميع محتويات البوابة من برامج ومعلومات تعد محمية بالكامل طبقا للأنظمة السعودية لحقوق النشر والعلامات التجارية وحقوق الملكية المختلفة... لا يجوز لك بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو استنساخ أو إعادة طبع أو تحميل أو إعلان أو نقل أو توزيع أو العرض بصورة علنية أو تحرير أو إنشاء أعمال مشتقة من أي مواد أو محتويات من هذه البوابة للجمهور أو لأغراض تجارية، دون الحصول على الموافقة الخطية المسبقة من إدارة البوابة. يمنع منعاً باتاً أي تعديل لأي من محتويات البوابة.»
- **سياسة الوصول** (آخر تعديل 2026-06-08): «الامتناع عن إساءة استخدام القنوات الرقمية أو محاولة الوصول غير المصرح به لأي جزء من النظام.»
- **سياسة البيانات المفتوحة** تخص مجموعات البيانات المفتوحة القابلة للقراءة آليًا وترخيصها عبر البوابة الوطنية للبيانات المفتوحة؛ لا تمنح ترخيصًا علنيًا لملفات اللوائح/الأدلة PDF. سياسة الخصوصية ودليل شروط القنوات الإلكترونية واتفاقية مستوى الخدمة لا تمنع الحصد.

## Findings

1. المسارات المستخدمة كلها مسموحة في robots.txt بلا Crawl-delay.
2. لا منع صريح للحصد الآلي في الشروط، لكن يحظر التحميل غير المعقول والاعتراض.
3. بند حقوق الملكية يقيد النسخ/التحميل/النشر العلني أو التجاري دون موافقة كتابية؛ الأرشيف الحالي لا يحتوي أي عنصر من sera.gov.sa فلا إعادة استضافة قائمة.
4. واجهة `/sitecore/api/ssc/aggregate/content/Items` داخلية لـSitecore SSC ويستدعيها JS الرسمي بمفتاح مضمّن؛ ليست API عامة موثقة بشروط، ويجب الاكتفاء بطلبات GET قليلة.
5. `common.UA` متصفح Chrome/122 مزيف، و`common.fetch_page` لا يطبق robots/Crawl-delay برمجيًا ويملك fallback إلى `curl -k` (لم يُستخدم مع sera.gov.sa).
6. _data/bawadir_window.json يضم 3 عناصر regulator=sera (وليست wera)؛ أي مخالفة لشروط bawadir تسجّل تحت تدقيق المجمّع bawadir ولا تحدد حكم wera.

## Verdict

**conditional** — لا يوجد تعارض مع robots.txt ولا منع صريح للحصد، لكن مخاطر حقوق النشر (إعادة نشر PDF/HTML كامل علنًا)، واعتماد واجهة Sitecore غير الموثقة، والـUA المزيف/عدم تطبيق robots برمجيًا تستلزم معالجات موثقة. لا توجد حالات `required_changes` عاجلة على الأرشيف الحالي لأنه لا يعيد استضافة أي ملف من الموقع.

## Required changes / Mitigations

- الاكتفاء بالبيانات الوصفية والروابط الرسمية مع إسناد الهيئة؛ عدم إعادة استضافة PDF/HTML كامل علنًا أو استخدام تجاري/تعديل دون موافقة خطية مسبقة.
- إبقاء استدعاءات واجهة Sitecore على 3 طلبات GET قليلة ومتسلسلة مع كاش، وعدم زيادتها أو استخدامها خارج الفهرسة.
- إضافة فحص robots.txt برمجيًا وفق RFC 9309 واحترام Crawl-delay مستقبلًا، واستخدام UA وصفي بدل Chrome/122، وجعل `-k` صريحًا أو معطّلًا افتراضيًا.
- مراجعة سياسة الاستخدام وسياسة الوصول دوريًا.

## Evidence quotes

- robots.txt: `User-agent: *` / `Disallow:` / `Sitemap: https://www.sera.gov.sa/sitemap.xml`.
- سياسة الاستخدام: «القيام بأي إجراء يفرض حملاً غير معقول أو كبير بصورة غير مناسبة على البنية التحتية للبوابة.»
- سياسة الاستخدام: «لا يجوز لك بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو استنساخ أو إعادة طبع أو تحميل ... أو توزيع أو العرض بصورة علنية ... للجمهور أو لأغراض تجارية، دون الحصول على الموافقة الخطية المسبقة من إدارة البوابة.»
- استجابة API: `application/json`، 8 Rule Item و23 Guideline Item و67 News Item؛ بدون المفتاح HTTP 400.
- PDF تجريبي: HTTP 206، `application/pdf`، `%PDF-1.7`.

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id wera
```
