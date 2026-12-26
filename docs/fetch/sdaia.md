# الهيئة السعودية للبيانات والذكاء الاصطناعي (sdaia) — جلب الأنظمة والسياسات ومبادئ الذكاء الاصطناعي

## الطريقة الأفضل
الموقع الرسمي لسدايا لا يحتوي قسمًا منفصلًا بعنوان «تعاميم»، وأفضل مصدر رسمي جامع لما يتعلق بحماية البيانات والذكاء الاصطناعي هو صفحة **«أنظمة ولوائح الهيئة السعودية للبيانات والذكاء الاصطناعي»**:

<https://sdaia.gov.sa/ar/SDAIA/about/Pages/RegulationsAndPolicies.aspx>

وهي صفحة SharePoint ثابتة (HTTP 200، ~92KB) تُعيد جميع الوثائق في طلب واحد دون JavaScript أو cookies أو ترقيم صفحات، وتحتوي **39 رابط PDF فريدًا** موزعة على 30 قسمًا/مرساة. الموقع خلف WAF يقطع الاتصال مع User-Agent الافتراضي لـ curl ويرفض User-Agent المختصر، لذا يلزم إرسال ترويسات متصفح Chrome كاملة:

```bash
curl -sSL --max-time 25 \
  -A 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36' \
  -H 'Accept: text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8' \
  -H 'Accept-Language: ar,en;q=0.9' \
  'https://sdaia.gov.sa/ar/SDAIA/about/Pages/RegulationsAndPolicies.aspx'
```

يُستخدم معها مصدران مساندان:
- النسخة الإنجليزية المطابقة: <https://sdaia.gov.sa/en/SDAIA/about/Pages/RegulationsAndPolicies.aspx> (HTTP 200، ~90KB، 41 رابط PDF).
- مصدر بيانات صفحة «أرشيف الأنظمة واللوائح» (وثائق ملغاة/معدّلة): <https://sdaia.gov.sa/ar/SDAIA/about/DataSources/ArchivesRegulationsAndPolicies.aspx> (HTTP 200، ~12.5KB، 5 عناصر `<site Title="..." URL="..." />`).

## الأدلة والروابط المكتشفة
- الصفحة العربية أعادت HTTP 200 بحجم **91,941 بايت**، و44 رابطًا مستخرجًا، و7 مرشحين حسب مستخرج المشروع، و**39 رابط PDF فريدًا** (بعضها مكرر بصيغة `#page=` لنفس الملف).
- الصفحة الإنجليزية أعادت HTTP 200 بحجم **89,939 بايت**، و46 رابطًا، و41 رابط PDF.
- مصدر الأرشيف أعاد HTTP 200 بحجم **12,588 بايت** و5 وثائق مؤرشفة.
- أمثلة على الوثائق المكتشفة:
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
- **JSON API**: لا توجد واجهة محتوى؛ `/sdaiaapi/api/home/getinternalpagenavdata` يعيد JSON لقائمة التنقل فقط (~32.6KB) ولا يسرد الوثائق. مسارات SharePoint REST مثل `/ar/_api/search/query` و`/_api/web/lists` يرفضها WAF بصفحة «Request Rejected» (246 بايت).
- **TLS**: الشهادة صالحة وتعمل بالتحقق العادي دون `-k`.

## القيود
- **ترويسات إلزامية**: curl بالـ User-Agent الافتراضي يفشل باتصال فارغ (HTTP 000 / `unexpected eof`)، وUser-Agent المختصر `Mozilla/5.0` يعيد HTTP 200 بصفحة WAF «Request Rejected» (244–247 بايت)؛ مع Chrome UA كامل تعيد الصفحة 200. يجب عدم إرسال ترويسات مكررة (`User-Agent` أو `Accept`) لأن WAF يرفض الطلب؛ لذلك `headers` العامة في الملف فارغة وتوضع الترويسات مرة واحدة لكل URL، بينما يضيف `common.fetch_page` ترويسة `Accept-Language` تلقائيًا.
- لا يوجد قسم «تعاميم» منفصل ولا تواريخ نشر على البطاقات ولا صفحات تفاصيل فردية؛ الوثائق ملفات PDF مباشرة يلزم تنزيلها واستخراج النص/التاريخ منها عند الحاجة.
- مصدر الأرشيف يعيد XML/HTML attributes (`<site Title URL>`) وليس `<a href>`، فيلزم تحليل يدوي للسمات.
- بعض الوثائق مكررة عبر أقسام متعددة باستخدام `#page=`، فيلزم إزالة التكرار حسب مسار PDF دون fragment.
- `robots.txt` (تحديث 2026-09-30) يمنع `/_layouts/` و`/Lists/` و`/*listform.aspx`؛ يجب الالتزام به وعدم طلب مسارات SharePoint الداخلية، والاعتماد على الصفحة الثابتة المصرح بها.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id sdaia --live
```
