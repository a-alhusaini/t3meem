# الهيئة السعودية للبيانات والذكاء الاصطناعي (sdaia) — جلب الأنظمة والسياسات ومبادئ الذكاء الاصطناعي

## الطريقة الأفضل (متوافقة مع الامتثال)
الموقع الرسمي لسدايا لا يحتوي قسمًا منفصلًا بعنوان «تعاميم»، وأفضل مصدر رسمي جامع لما يتعلق بحماية البيانات والذكاء الاصطناعي هو صفحة **«أنظمة ولوائح الهيئة السعودية للبيانات والذكاء الاصطناعي»**:

<https://sdaia.gov.sa/ar/SDAIA/about/Pages/RegulationsAndPolicies.aspx>

وهي صفحة SharePoint ثابتة (HTTP 200، ~92KB) تُعيد جميع الوثائق في طلب واحد دون JavaScript أو cookies أو ترقيم صفحات، وتحتوي **39 رابط PDF فريدًا** موزعة على 30 قسمًا/مرساة. يُستخدم معها مصدران مساندان:
- النسخة الإنجليزية المطابقة: <https://sdaia.gov.sa/en/SDAIA/about/Pages/RegulationsAndPolicies.aspx> (HTTP 200، ~90KB، 41 رابط PDF).
- مصدر بيانات صفحة «أرشيف الأنظمة واللوائح» (وثائق ملغاة/معدّلة): <https://sdaia.gov.sa/ar/SDAIA/about/DataSources/ArchivesRegulationsAndPolicies.aspx> (HTTP 200، ~12.5KB، 5 عناصر `<site Title="..." URL="..." />`).

الجلب يتم حصرًا عبر `common.fetch_page` بالوكيل الوصفي الصادق `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)` فقط:

```bash
# عبر common.fetch_page (المفضّل): يقرأ robots.txt ويطبقه وفق RFC 9309 longest-match
# مع Crawl-delay/التأخير المهذب، ويضيف ترويسة User-Agent الوصفية تلقائيًا.
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id sdaia --live
```

**ممنوع:** انتحال متصفح Chrome/Mozilla أو إرسال ترويسات محاكاة متصفح لتجاوز WAF (كانت بروفايلات قديمة تفعل ذلك وقد أُوقفت وفقًا للتدقيق)، و`curl -k`/`insecure_fallback` الصامت، واستدعاء `/sdaiaapi` أو SharePoint `_api`، وتنزيل ملفات PDF آليًا. إذا رفض WAF المضيف الوكيل الصادق، فلا يُنتحل هوية: يُسجَّل الرفض ويُكتفى بالروابط الرسمية أو يُطلب إذن/قناة رسمية من سدايا.

## الأرشيف: رابط-فقط (إلزامي)
بند حقوق الملكية الفكرية في شروط الاستخدام يمنع نسخ/استنساخ/تحميل/نقل/توزيع/نشر مواد الموقع أو إنشاء أعمال مشتقة منها للجمهور أو لأغراض تجارية دون موافقة خطية مسبقة من الجهة المشرفة، ويمنع التحميل غير المعقول وإنشاء روابط الموقع خارج الشروط. لذلك:
- أي سجل أرشيف لـ sdaia يكون **link-only**: رابط المصدر الرسمي + إسناد «الهيئة السعودية للبيانات والذكاء الاصطناعي (سدايا)» + عنوان/بيانات وصفية قصيرة، دون حقول `pdf`/`html`/`img`.
- لا إعادة استضافة علنية لملفات PDF أو لقطات HTML كاملة أو نصوص مستنسخة أو أعمال مشتقة دون إذن كتابي مسبق (قناة الطلب: سدايا نفسه)، مع خيار الاكتفاء بالروابط والبيانات الوصفية.
- لا تعديل للمحتوى ولا إيحاء برعاية رسمية ولا استخدام تجاري، ومراعاة بند الروابط (عدم عرض روابط الموقع في مواقع تتعارض أهدافها).
- خطوط الأنابيب التي تنزّل/تعيد الاستضافة (sync_originals، auto_ingest، uqn_issue...) لا تُطبَّق على هذا المضيف.

## الأدلة والروابط المكتشفة
- الصفحة العربية أعادت HTTP 200 بحجم **91,941 بايت**، و44 رابطًا مستخرجًا، و7 مرشحين حسب مستخرج المشروع، و**39 رابط PDF فريدًا** (بعضها مكرر بصيغة `#page=` لنفس الملف).
- الصفحة الإنجليزية أعادت HTTP 200 بحجم **89,939 بايت**، و46 رابطًا، و41 رابط PDF.
- مصدر الأرشيف أعاد HTTP 200 بحجم **12,588 بايت** و5 وثائق مؤرشفة.
- أمثلة على الوثائق المكتشفة (روابط رسمية فقط — بلا تنزيل):
  - <https://sdaia.gov.sa/ar/SDAIA/about/Documents/PersonalDataProtectionLawAr.pdf> — نظام حماية البيانات الشخصية (تحقق: 200، `application/pdf`، 772,297 بايت، 16 صفحة).
  - <https://sdaia.gov.sa/ar/SDAIA/about/Documents/ImplementingRegulationPersonalDataProtectionLawAr.pdf> — اللائحة التنفيذية لنظام حماية البيانات الشخصية.
  - <https://sdaia.gov.sa/ar/SDAIA/about/Documents/DataManagementPersonalDataProtectionStandardsAr.pdf> — ضوابط ومواصفات إدارة البيانات الوطنية وحوكمتها وحماية البيانات الشخصية.
  - <https://sdaia.gov.sa/ar/SDAIA/about/Documents/DataClassificationPolicyAr.pdf> — سياسة وضوابط تصنيف البيانات.
  - <https://sdaia.gov.sa/ar/SDAIA/about/Documents/DataSharingPolicyAR.pdf> — سياسة وضوابط مشاركة البيانات.
  - <https://sdaia.gov.sa/ar/SDAIA/about/Documents/FreedomOfInformationPolicyAr.pdf> — سياسة وضوابط حرية المعلومات.
  - <https://sdaia.gov.sa/ar/SDAIA/about/Documents/OpenDataPolicyAr.pdf> — سياسة وضوابط البيانات المفتوحة.
  - <https://sdaia.gov.sa/ar/SDAIA/about/Files/GenAIGuidelinesForGovernmentARCompressed.pdf> — مبادئ الذكاء الاصطناعي التوليدي للجهات الحكومية (تحقق: 200، `application/pdf`، 4,243,386 بايت، 30 صفحة).
  - <https://sdaia.gov.sa/ar/SDAIA/about/Files/GenerativeAIPublicAR.pdf> — مبادئ الذكاء الاصطناعي التوليدي للعموم.
  - <https://sdaia.gov.sa/ar/SDAIA/about/Files/File0001.pdf> — مبادئ التزييف العميق.
  - <https://sdaia.gov.sa/ar/SDAIA/about/Files/AIAdoptionFramework.pdf> — إطار تبنّي الذكاء الاصطناعي.
  - <https://sdaia.gov.sa/ar/SDAIA/about/ArchivesRegulationsAndPolicies/PersonalDataProtectionPolicy.pdf> — من الأرشيف (تحقق: 200، `application/pdf`، 250,515 بايت، 8 صفحات).
- صفحة مساندة: <https://sdaia.gov.sa/ar/Research/Pages/DataProtection.aspx> (200، ~57KB) تعرض نظام حماية البيانات الشخصية ولائحته التنفيذية ولائحة نقل البيانات.
- **sitemap**: المعلن في `robots.txt` هو <https://sdaia.gov.sa/sitemap.xml> (200، 226 رابطًا) ويضم صفحتي الأنظمة واللوائح والأرشيف فقط دون ملفات PDF؛ أما `sitemap_index.xml` فيعيد صفحة WAF «Request Rejected».
- **RSS/Atom**: غير متوفرة؛ `/ar/rss` و`/ar/rss.xml` و`/ar/feed.xml` و`/ar/atom.xml` تعيد 404، و`?RSS=1` يعيد نفس HTML.
- **JSON API**: لا توجد واجهة محتوى؛ `/sdaiaapi/api/home/getinternalpagenavdata` يعيد JSON لقائمة التنقل فقط ولا يسرد الوثائق — **لا يُستخدم** (واجهة غير موثقة). مسارات SharePoint REST مثل `/ar/_api/search/query` و`/_api/web/lists` يرفضها WAF ولا تُستخدم.
- **TLS**: الشهادة صالحة وتعمل بالتحقق الصارم العادي دون `-k` (ssl_verify_result=0)، ولا حاجة إلى `insecure_fallback`.

## القيود
- **الوكيل والترويسات**: الطلب بالوكيل الوصفي t3meem-archive/1.0 فقط عبر `common.fetch_page`؛ ترويسات البروفايل مقتصرة على `Accept` عادية وتوضع مرة واحدة لكل URL (تكرار الترويسات يعيد WAF صفحة «Request Rejected»). لا انتحال متصفح حتى لو رفض WAF الوكيل الصادق.
- **robots.txt** (تحديث 2026-09-30): مجموعة واحدة `User-agent: *`؛ جميع المسارات المستخدمة مسموحة وفق RFC 9309 longest-match (قواعد `/Document/` و`/Lists/` و`/_layouts/` و`/*listform.aspx` لا تنطبق على المسارات الفعلية بحالة أحرفها)، بلا Crawl-delay. يُطبَّق برمجيًا قبل كل طلب؛ وأي مسار يُمنع لاحقًا يُحذف فورًا.
- لا يوجد قسم «تعاميم» منفصل ولا تواريخ نشر على البطاقات ولا صفحات تفاصيل فردية؛ الوثائق روابط PDF رسمية تُربط فقط ولا تُنزَّل.
- مصدر الأرشيف يعيد XML/HTML attributes (`<site Title URL>`) وليس `<a href>`، فيلزم تحليل يدوي للسمات.
- بعض الوثائق مكررة عبر أقسام متعددة باستخدام `#page=`، فيلزم إزالة التكرار حسب مسار PDF دون fragment.
- **الوتيرة**: منخفضة وثابتة — 3 مصادر بروفايل + حد أقصى صفحتين مكتشفتين لكل دورة، كاش 900 ثانية، retries=1، تأخير مهذب/حد معدل لكل مضيف، بلا زحف شامل ولا تنزيل آلي.
- **مراجعة دورية**: `robots.txt` وصفحات TermsAndConditions/CopyrightPolicy تُراجع دوريًا وتُسجَّل النتيجة في `_data/sweep_log.json` قبل أي توسيع للمسارات أو إضافة مضيف؛ وأي تغيّر يفرض منعًا صريحًا للحصد الآلي يستوجب إيقافه فورًا.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id sdaia --live
```