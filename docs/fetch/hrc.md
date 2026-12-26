# هيئة حقوق الإنسان (hrc) — جلب HTML/RSS رسمي مع ترويسة F5 TSPD_101

## الطريقة الأفضل
الموقع الرسمي `https://hrc.gov.sa/` محمي بجدار **F5/TSPD** يفرض تحدي JavaScript على الطلبات المباشرة:
- طلب `curl` عادي (بما فيه وكيل Chrome الكامل) يعيد **HTTP 200** لكن المحتوى صفحة تحدٍّ بحجم **~6140 بايت** (`window.bobcmn` + `/TSPD/...`) بلا أي محتوى أو روابط.
- بعض الترويسات/المسارات (UA قصير مثل `Mozilla/5.0` أو `curl`، وHTTP/1.0) تعيد **245/1424 بايت** بعنوان «Request Rejected».

بعد حل تحدي JavaScript في متصفح حقيقي/بلا واجهة (Chromium/Playwright) مرة واحدة واستخراج كوكي الجلسة **`TSPD_101`**، تعمل الطلبات العادية بـ `curl` مباشرة إذا أُضيفت الترويسة:

```http
Accept-Language: ar,en;q=0.9
Cookie: TSPD_101=<session-cookie>
```

الكوكي موجودة حاليًا في `_data/fetch_profiles/hrc.json` ضمن `headers`. الطريقة المعتمدة هي **`html-with-headers`**، وأهم المصادر الرسمية:

1. **الأخبار/آخر المستجدات — `https://hrc.gov.sa/website/news?lang=ar`** (المصدر الأساسي)
   - **25 صفحة** عبر `?page=1..25` (9 عناصر لكل صفحة، الصفحة 1 هي الأحدث، ويمكن `?lang=ar&page=N`).
   - الصفحة server-rendered (~210KB) وتعرض بطاقات بالعنوان والتاريخ والتصنيف «أخبار الهيئة» ورابط `/website/news/<id>`.
   - أحدث الروابط المكتشفة: `/website/news/250`, `/247`, `/249`, `/248`, `/244`, `/237`, `/238`, `/236`, `/246`.
   - **لا يوجد قسم تعاميم منفصل** (`/website/circulars` غير موجود في خريطة الموقع، ولا توجد كلمة «تعميم» في الصفحات المفحوصة)؛ التعاميم/الإعلانات الرسمية المحتملة تُرصد ضمن هذا القسم مع تصفية الأخبار الصحفية والمبادرات.
2. **الخلاصة الرسمية RSS — `https://hrc.gov.sa/website/ar/rss`** (والنسخة الإنجليزية `/website/en/rss`)
   - تعيد `HTTP 200` بنوع `application/rss+xml; charset=UTF-8` وحجم ~25KB.
   - RSS 2.0 يحتوي **35 عنصر `<item>`** لكنها **قائمة صفحات تنقّل ثابتة** (الخدمات الإلكترونية، الأخبار، الفعاليات، البيانات المفتوحة، المكتبة القانونية، الاتصال...) وكلها بتاريخ `Wed, 22 May 2024 17:00:38 +0300` — ليست خلاصة مقالات/تعاميم. تُستخدم لاكتشاف الصفحات الرسمية وكإثبات حيّ سريع.
3. **الإستراتيجيات والسياسات والأنظمة — `https://hrc.gov.sa/website/Strategies-Policies`**
   - ~238KB وتحتوي بيانات **33 عنصرًا** مضمّنة داخل الصفحة (`let allItems = [...]`) لأنظمة وسياسات واتفاقيات دولية، مع روابط PDF تحت `/storage/Strategies/` و`/storage/RegionalInstruments/` مثل:
     - `https://hrc.gov.sa/storage/Strategies/TffEIW10GY370DMx2kXT6Xmpq5GCkxGW5ruynn8L.pdf`
     - عناوين أمثلة: نظام حقوق كبير السن ورعايته، النظام الأساسي للحكم، تنظيم هيئة حقوق الإنسان، نظام مكافحة جرائم الاتجار بالأشخاص، نظام حماية الطفل.
4. **السياسات واللوائح والتشريعات — `https://hrc.gov.sa/website/knowledge-center/200`**
   - صفحة المعرفة المؤسسية الحالية (~198KB)؛ رابط `/website/legal-library` القديم يعيد **404**.

## الأدلة والفحص الحي
- `https://hrc.gov.sa/` و`https://www.hrc.gov.sa/` و`https://e-services.hrc.gov.sa/` كلها خلف F5: بدون الكوكي تعيد تحدي TSPD (~6140 بايت) أو «Request Rejected».
- مع `Cookie: TSPD_101=...`:
  - `https://hrc.gov.sa/website/ar/rss` → `200 application/rss+xml`، 35 عنصرًا، 35 رابطًا.
  - `https://hrc.gov.sa/website/news?lang=ar` → `200 text/html`، ~210KB، 112 رابطًا مستخرجًا ومنها أحدث 9 أخبار.
  - `https://hrc.gov.sa/website/Strategies-Policies` → `200 text/html`، ~238KB، 17 إشارة PDF و33 عنصر لوائح/أنظمة.
  - `https://hrc.gov.sa/website/site-map` → `200`، 59 مسار `/website/`؛ لا يحتوي circulars/regulations مستقلة.
  - `https://hrc.gov.sa/website/knowledge-center/200` → `200` (~198KB).
- مسارات غير فعّالة: `/website/news/rss` يعيد 404؛ `/website/ar/atom` و`/website/ar/feed` و`/website/feed` تعيد «Request Rejected»؛ `/website/legal-library` يعيد 404.
- `/website/search?query=...` يعمل مع الكوكي لكنه لا يعيد تعاميم بهذا الاسم.
- النطاقات الفرعية: `awarenesscs.hrc.gov.sa` (تطبيق SCORM) و`phrc.hrc.gov.sa` (واجهة PhishX) لا تحتوي أخبارًا/تعاميم.
- DNS: `hrc.gov.sa` → `66.9.141.193` (وأيضًا AAAA لكن الشبكة الحالية لا تدعم IPv6). شهادة TLS صحيحة (`*.hrc.gov.sa` من GoDaddy حتى 2027-06-17)، فلا حاجة إلى `-k`.

## القيود
- **الكوكي `TSPD_101` كوكي جلسة** قد تنتهي/تُبطل؛ عندها يعيد الموقع صفحة التحدي بدل المحتوى. يجب تحديثها عند الحاجة بتشغيل Chromium/Playwright (أو متصفح حقيقي) على `https://hrc.gov.sa/website/news?lang=ar` وانتظار تجاوز التحدي ثم استخراج `TSPD_101` من الكوكيز ووضعها في `headers` داخل `_data/fetch_profiles/hrc.json`. لا توجد طريقة ثابتة بدون كوكي لأن التحدي JavaScript على مستوى WAF.
- لا يوجد قسم تعاميم مخصص ولا خلاصة أخبار؛ RSS قائمة صفحات ثابتة بتاريخ 2024، والتعاميم/الإعلانات المحتملة مختلطة مع الأخبار في `/website/news` ويلزم تصفيتها.
- الترقيم `?page=1..25` (9 عناصر/صفحة)؛ الصفحات تعمل server-rendered بعد الحصول على الكوكي فلا حاجة لمتصفح لكل طلب.
- الصفحات الرسمية للأنظمة/السياسات تعرض لوائح واتفاقيات وأنظمة وليست تعاميم إدارية دورية؛ روابط PDF تحت `/storage/Strategies/` و`/storage/RegionalInstruments/`.
- جدار F5 يرفض بعض الترويسات/المسارات فورًا بصفحة «Request Rejected»؛ التزم بوكيل المتصفح الافتراضي في `cm.fetch_page` مع ترويسة الكوكي و`Accept-Language`.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id hrc --live
```
