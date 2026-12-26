# وزارة الثقافة — `moc` (https://www.moc.gov.sa/)

## Approach (الطريقة الأفضل)

الموقع الرسمي لوزارة الثقافة مبني على **Next.js + Sitecore**، ولا يحتوي على قسم منفصل مخصص للتعاميم/البرقيات ولا على خلاصة RSS/Atom. التعاميم والإعلانات التنظيمية تُنشر ضمن **«المركز الإعلامي» (Newslist)** أو ضمن **«الأنظمة واللوائح» (LawsAndRegulations)**. صفحات القوائم HTML قوقعة تُملأ عبر JavaScript، لكن صفحات التفاصيل مُصيّرة بالكامل على الخادم.

أفضل طريقة رسمية مباشرة هي استخدام واجهتي JSON الرسميتين اللتين يستدعيهما الموقع نفسه (كلاهما **POST**):

1. **البحث في كامل محتوى الموقع**:
   `POST https://www.moc.gov.sa/s-core/api/Search/GetAll`
   بحمولة:
   ```json
   {"culture":"ar","PageNumber":0,"PageSize":15,"order":"","search":"تعميم"}
   ```
   ويُفضّل إضافة `Content-Type: application/json` و `Accept: application/json` مع الوكيل الصادق `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)` (لا يُستخدم أي UA متصفح مزيف؛ الفحص الحي أثبت قبول الوكلاء الصادقين بـ 200). يمكن تكرار البحث بعبارات: `تعاميم`، `برقية`، `آليات`، `ضوابط`، `توجيه`، `تعليمات`، ثم تصفية النتائج نصيًا لأن المطابقة فضفاضة/جذعية.

2. **جميع الأنظمة واللوائح**:
   `POST https://www.moc.gov.sa/s-core/api/LawAndRegulation/GetAll`
   بحمولة:
   ```json
   {"search":"","sector":[],"beneficiarie":[],"sort":"asc","language":"ar","pageNumber":0,"pageSize":100}
   ```
   ويمكن تمرير `search` أو `sector` أو `beneficiarie` للتصفية.

3. **اكتشاف الروابط بطلب GET** (بديل ثابت عند تعذّر POST):
   - `https://www.moc.gov.sa/sitemap.xml` — خريطة الموقع الرسمية (2058 رابطًا؛ 1425 عربيًا، منها 883 صفحة Newslist وتفاصيل الأنظمة).
   - `https://www.moc.gov.sa/Modules/Pages/Newslist` — صفحة المركز الإعلامي.
   - `https://www.moc.gov.sa/Modules/Pages/About-the-Ministry/LawsAndRegulations` — صفحة الأنظمة واللوائح.
   - صفحات التفاصيل مثل `https://www.moc.gov.sa/Modules/Pages/Newslist/<slug>` و`https://www.moc.gov.sa/Modules/Pages/About-the-Ministry/LawsAndRegulations/<slug>` تعيد HTML كاملًا (200) ويمكن استخراج النص/المرفقات منها.

## Evidence / Discovered

- **واجهة البحث `Search/GetAll`** تعيد HTTP 200 بحجم ~54KB للصفحة الأولى، والمفاتيح: `TotalItemsCount` و `AwardsMediaCenter[]`، وكل عنصر: `itemId`, `itemPath`, `tag`, `title`, `description`, `date`.
  - `search=تعميم` → `TotalItemsCount=195`؛ `تعاميم` → 244؛ `ضوابط` → 27؛ `برقية` → 41؛ `آليات` → 757؛ والبحث الفارغ → 2587.
  - **المطابقة فضفاضة**: من 195 نتيجة لـ«تعميم» لم يرد اللفظ في العنوان/الوصف إلا في 4 عناصر. أمثلة فعلية:
    - «وزارة الثقافة تصدر دليل "اقتناء الأعمال الفنية" للجهات الحكومية» — 2021-04-13 — `Modules/Pages/Newslist/moc ar - buying art` — https://www.moc.gov.sa/Modules/Pages/Newslist/moc%20ar%20-%20buying%20art (مُصيّرة بالكامل، 200، ~180KB، تذكر «إنفاذاً لتعميم المقام السامي»).
    - «سمو وزير الثقافة يثمن للقيادة الموافقة على تأسيس سجل وطني للأعمال الفنية» — 2019-07-16 — `Modules/Pages/Newslist/moc ar - National record` — https://www.moc.gov.sa/Modules/Pages/Newslist/moc%20ar%20-%20National%20record.
    - «وزارة الثقافة تكشف عن نظام الحِرف والصناعات اليدوية ولائحته التنفيذية» — 2026-02-24 — `Modules/Pages/Newslist/MOC - 36` — https://www.moc.gov.sa/Modules/Pages/Newslist/MOC%20-%2036 (وردت ضمن نتائج «ضوابط»).
- **واجهة الأنظمة واللوائح `LawAndRegulation/GetAll`** تعيد HTTP 200 و`TotalItemsCount=30` ومصفوفة `GetLawAndRegulation[]` بالحقول: `ItemId`, `ItemPath`, `Title`, `PublishedDate`, `Beneficiarie[{Id,Value}]`, `Sector[{Id,Value}]`. أمثلة: «اللائحة التنفيذية لنظام الحرف والصناعات اليدوية» (20260208T210000Z)، «نظام الحرف والصناعات اليدوية» (20260210T210000Z)، «اللائحة المالية للنشاطات الثقافية» (20260404T210000Z)، «نظام الاثار والمتاحف والتراث العمراني» (20260622T210000Z). لا يوجد فيها عنوان يطابق تعميم/تعاميم/برقية/آليات/ضوابط.
  - أمثلة تفاصيل: https://www.moc.gov.sa/Modules/Pages/About-the-Ministry/LawsAndRegulations/Regulations%20Handicrafts و https://www.moc.gov.sa/Modules/Pages/About-the-Ministry/LawsAndRegulations/Financial%20Regulations (كلتاهما 200).
- **GraphQL**: `POST https://www.moc.gov.sa/api/graphql` يعمل للاستعلام البسيط (`{ __typename }`) لكن الاستعلامات الاستباقية/بعض الطلبات رفضتها WAF F5 بصفحة «Request Rejected»؛ كما رفضت WAF طلبات POST لـ `/s-core/api/AwardsMediaCenter/GetAll`. لذلك لا يُعتمد عليه.
- **RSS/Atom غير موجودة**: `/rss.xml` و`/feed` و`/ar/rss.xml` و`/en/rss.xml` كلها 404.
- **sitemap.xml**: `https://www.moc.gov.sa/sitemap.xml` يعيد 200 `application/xml` (~1.4MB) و2058 رابطًا (1425 عربيًا؛ 883 صفحة Newslist؛ أحدث `lastmod` 2026-12-22). `robots.txt` يسمح بـ `/` ويحجب `/modules/pages/search-results` ويعلن sitemap.
- **TLS/Headers**: شهادة TLS سليمة والتحقق صارم (`ssl_verify_result=0`، بلا `-k` ولا `insecure_fallback`)؛ لا تلزم ترويسات خاصة؛ يكفي `Content-Type: application/json` مع الوكيل الصادق `t3meem-archive/1.0` لطلبات POST.

## Compliance / الامتثال

- **robots.txt**: `User-agent: *` / `Allow: /` / `Disallow: /modules/pages/search-results` (بلا Crawl-delay). يُطبَّق robots.txt برمجيًا في `common.fetch_page` وفق RFC 9309 longest-match مع الوكيل الصادق، وتُحترم حالة الأحرف بحذر (المسار المحظور يعامل بنفس الحالة/بلا حساسية). **لا يُطلب `/Modules/Pages/Search-Results` بأي حالة أحرف** — أُزيل من `fetch_urls` وأُدرج في `disabled_urls`، ويُكتفى بـ Newslist وLawsAndRegulations و`sitemap.xml` وواجهتي POST الرسميتين.
- **الواجهتان الداخليتان**: `/s-core/api/Search/GetAll` و`/s-core/api/LawAndRegulation/GetAll` واجهتا تطبيق داخلتان غير موثقتين بلا شروط API عامة: لا توسيع للحمولات/الوتيرة ولا محاولة تجاوز WAF؛ تفضيل `sitemap.xml` والصفحات الرسمية للاكتشاف، وطلب إذن/قناة رسمية قبل أي حصد موسّع؛ لا استخدام لـ `/api/graphql` أو `/s-core/api/AwardsMediaCenter/GetAll`.
- **الأرشيف link-only**: لا إعادة نشر علنًا/تجاريًا لملفات PDF أو لقطات HTML كاملة أو نصوص مستنسخة أو أعمال مشتقة دون موافقة خطية مسبقة من الوزارة؛ الاكتفاء بالبيانات الوصفية والمقتطف القصير ورابط المصدر الرسمي مع الإسناد الصريح لـ«وزارة الثقافة»، وعدم تعديل المحتوى أو استخدام الشعارات/الصور، وعدم اعتبار صفحة البيانات المفتوحة ترخيصًا للأخبار/التعاميم.
- **الوتيرة والسياسة**: مصادر قليلة + حتى صفحتين مكتشفتين، كاش 900 ثانية، `retries=1`، timeout 20–35s، معالجة متسلسلة، ومنع تنزيل PDF آليًا عبر `EXCLUDE_EXT`. TLS صارم دائمًا؛ يُسجَّل أي انخفاض مستقبلي في السلسلة بدل تجاوزه صامتًا. تُراجع robots.txt وصفحات الشروط/الخصوصية دوريًا (آخر تعديل robots 2026-09-22) ويُسجَّل الفحص في `_data/sweep_log.json` قبل توسيع الحصد.

## Limits

- **لا يوجد قسم تعاميم مخصص ولا RSS/Atom ولا واجهة GET للقوائم**. الواجهتان `Search/GetAll` و`LawAndRegulation/GetAll` ترفضان GET بخطأ 405 `{"Message":"The requested resource does not support http method 'GET'."}` — لذا لا تصلحان كـ`fetch_url` مباشر لأداة `verify_site_profile.py`/`inspect_websites.py` المكتفية بـGET. للتحقق الحي يُستخدم `sitemap.xml` وصفحات HTML الرسمية (GET)، أما الحصد الكامل فيحتاج هارفيستر مخصص يرسل POST بالحمولات أعلاه.
- صفحتا القوائم HTML قوقعتان (Next.js) ولا تسردان العناصر في HTML الأولي؛ مسارات `/_next/data/<buildId>/...` غير متاحة (500/404).
- نتائج البحث في `Search/GetAll` فضفاضة/جذعية وتحتوي ضوضاء كثيرة؛ يجب تصفية `title` و`description` بالكلمات المفتاحية (تعميم/تعاميم/برقية/آلية/آليات/ضوابط/توجيه/تعليمات) واستبعاد الأخبار العامة والخدمات والفعاليات.
- الروابط تُبنى من `itemPath` (ينقصه الشرطة المبدئة) على `https://www.moc.gov.sa/` مع ترميز المسافات `%20`؛ صفحات التفاصيل تُجلب بطلب GET عادي.
- التواريخ بصيغة ISO مضغوطة (`YYYYMMDDTHHMMSSZ` أو `YYYYMMDDT000000Z` مع إزاحة يوم أحيانًا)، وبعض الوثائق القديمة تحمل تواريخ ترحيل موحّدة.
- التعاميم على موقع الوزارة نادرة وتُنشر كأخبار/أدلة إرشادية أو ضمن الأنظمة، فلا تفترض وتيرة شهرية ثابتة.
- WAF F5 قد يحجب بعض طلبات POST/الاستعلامات غير المعتادة بصفحة «Request Rejected»؛ التزم بالحمولات الموثقة أعلاه.

## Exact proof command

```sh
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id moc --live
```
