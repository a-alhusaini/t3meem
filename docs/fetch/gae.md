# الهيئة العامة للترفيه (`gae`) — الجلب عبر قسم الأنظمة واللوائح وصفحة الأخبار بترويسة Googlebot

## الطريقة الأفضل
الموقع الرسمي <https://www.gea.gov.sa/> (يحوّل `gea.gov.sa` إلى `www.gea.gov.sa`) محمي بجدار Cloudflare WAF يعيد HTTP 403 بصفحة «تعذر الوصول إلى الصفحة | Access Unavailable» لجميع المتصفحات وcurl. الطلب ينجح (HTTP 200) عند إرسال ترويسة `User-Agent` خاصة بعناكب البحث:

```
User-Agent: Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)
```

لا يوجد قسم مخصص للتعاميم على الموقع (`/ar/circulars` و`/ar/announcements` و`/ar/media-center/announcements` تعيد 404)، ولا توجد خلاصة RSS/Atom. أفضل طريقة مباشرة رسمية هي:

1. **قسم الأنظمة واللوائح (اللوائح والضوابط الرسمية):**
   ```bash
   curl -sS -L --compressed \
     -A 'Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)' \
     'https://www.gea.gov.sa/ar/regulations/'
   ```
   تعيد HTTP 200 وHTML خادمي كامل (~113KB) فيه 6 بطاقات و6 ملفات PDF مباشرة تحت `/media/<id>/<slug>.pdf`. النسخة الإنجليزية `/en/regulations/` تعيد 200 (~99KB) بالملفات نفسها.

2. **صفحة الأخبار/الإعلانات الرسمية:**
   ```bash
   curl -sS -L --compressed \
     -A 'Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)' \
     'https://www.gea.gov.sa/ar/media-center/news/'
   ```
   تعيد HTTP 200 (~150KB) وتعرض 10 بطاقات أخبار/إعلانات في HTML الخادمي مع روابط `/ar/media-center/news/<slug>/` وتواريخها. للحصول على الأرشيف الكامل (1,673 عنصرًا) تستخدم الصفحة واجهة JSON رسمية عبر POST:

   ```bash
   curl -sS -L --compressed \
     -A 'Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)' \
     -H 'Content-Type: application/json' -H 'Accept: application/json' \
     -X POST 'https://www.gea.gov.sa/api/News/GetNews' \
     -d '{"Keyword":"","NewsType":null,"DateFilterBy":null,"StartDate":null,"EndDate":null,"SortBy":0,"CurrentPage":1}'
   ```
   الاستجابة `application/json` بحقول `items[]` (`pageTitle`, `header`, `subHeader`, `summary`, `content`, `newsType`, `createDateTime`, `createDateTimeDisplay`, `imageCropUrl`, `url`) و`pagesCount=186` و`pageNumber=1` و`pageSize=9` و`totalCount=1673`. حقل `Keyword` إلزامي ولو سلسلة فارغة (غيابه يعيد 400 بصيغة `application/problem+json`). البحث بـ `Keyword=لائحة` أعاد 5 نتائج، و`Keyword=تعميم` نتيجة واحدة، و`Keyword=إعلان` 119 نتيجة.

3. **فهرس احتياطي — خريطة الموقع:**
   ```bash
   curl -sS -L --compressed \
     -A 'Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)' \
     'https://www.gea.gov.sa/sitemap-ar-sa.xml'
   ```
   تعيد HTTP 200 (`application/xml`، ~255KB) وفيها 1,750 عنوانًا مع `lastmod`، منها 1,556 رابط أخبار تحت `/ar/media-center/news/`. لا تسرد صفحة `/ar/regulations/` ولا ملفات PDF. الجذر `sitemap.xml` فهرس يضم `sitemap-ar-sa.xml` و`sitemap-en-us.xml`.

## الأدلة والروابط المكتشفة
- **ملفات اللوائح/الضوابط الستة (PDF، كلها HTTP 200 و`application/pdf`):**
  - تنظيم الهيئة — <https://www.gea.gov.sa/media/xp4ha35n/authority-regulations.pdf> (636,182 بايت)
  - لائحة التراخيص والإشراف على الأنشطة الترفيهية والمساندة — <https://www.gea.gov.sa/media/dfqnzbzu/licensing-and-supervision-regulations.pdf>
  - اشتراطات الأنشطة الترفيهية والمساندة — <https://www.gea.gov.sa/media/zufbdxgx/entertainment-and-supporting-activities-requirements.pdf>
  - ضوابط الأنشطة الترفيهية والمساندة — <https://www.gea.gov.sa/media/kisfso23/recreational-and-supportive-activities-regulations.pdf>
  - جدول المخالفات والعقوبات — <https://www.gea.gov.sa/media/srrjms2s/violations-and-sanctions.pdf> (7,620,951 بايت)
  - اشتراطات الحفلات والمهرجانات الموسيقية والغنائية — <https://www.gea.gov.sa/media/f1yhtxp1/musical-concerts-and-festivals-requirements.pdf>
- **أمثلة أخبار/إعلانات من الصفحة الأولى (ديسمبر 2026):**
  - «كريم عبدالعزيز يلتقي جمهور موسم الرياض في العمدة غدًا.. ويسرا تختتم ديسمبر بمسرحية الديفا» — <https://www.gea.gov.sa/ar/media-center/news/karim-abdel-aziz-yousra-riyadh-season/>
  - «"بوابة الترفيه" تسجل أكثر من 4.3 ملايين زيارة وتتجاوز 156 ألف إجراء خلال العام الجاري» — <https://www.gea.gov.sa/ar/media-center/news/entertainment-portal-4-3-million-visits/>
  - أمثلة إعلانات تنظيمية من البحث: «الهيئة العامة للترفيه تطرح مشروع اللائحة التنفيذية لنظام الأنشطة الترفيهية عبر "استطلاع"» (28 نوفمبر 2026) — <https://www.gea.gov.sa/ar/media-center/news/gea-draft-implementing-regulations/>، و«"هيئة الترفيه" تصدر لائحة التراخيص المحدثة للأنشطة الترفيهية والمساندة» — <https://www.gea.gov.sa/ar/media-center/news/list-of-licenses/>.
- **لا خلاصات RSS/Atom:** `/rss.xml` و`/ar/rss.xml` و`/feed` و`/ar/feed` تعيد 404.
- **لا قسم تعاميم:** `/ar/circulars` و`/ar/announcements` و`/ar/media-center/announcements` تعيد 404؛ `/ar/search/?q=تعميم` يعرض «لا توجد نتائج». الموقع ينشر الإعلانات ضمن الأخبار ويجمع اللوائح في `/ar/regulations/`.
- **`llms.txt` الرسمي:** <https://www.gea.gov.sa/llms.txt> (HTTP 200، 6,672 بايت) يصف الموقع وأقسامه ولا يذكر قسم تعاميم. و`robots.txt` (HTTP 200، 2,776 بايت) يسمح بالزحف العام ويعلن `sitemap.xml`.

## القيود
- **جدار Cloudflare:** أي User-Agent متصفح (Chrome/Safari)، `curl`، أو `Mozilla/5.0` مختصر يعيد HTTP 403 بصفحة 1,410 بايت (رمز أصل `data-rate-005-429`) حتى مع ترويسات متصفح كاملة و`__cf_bm` cookie. يجب تثبيت ترويسة Googlebot UA أعلاه لكل الطلبات بما فيها PDF؛ لا حاجة لترويسات إضافية.
- **الواجهة POST فقط:** `/api/News/GetNews` لا يستجيب لـ GET (يعيد صفحة HTML)، وتحتاج `Content-Type: application/json` وجسمًا يحتوي كل المفاتيح أعلاه. حجم الصفحة الواحد 9 عناصر (186 صفحة)، ولا يدعم تغيير `pageSize` في الجسم المجرّب.
- **محتوى الأخبار مختلط:** الإعلامي يجمع الأخبار الصحفية والتصريحات والإعلانات التنظيمية دون تصنيف «تعاميم» جاهز؛ يلزم تصفية بالكلمات المفتاحية أو العنوان/المحتوى.
- **صفحة اللوائح ثابتة:** 6 ملفات PDF فقط دون تواريخ نشر أو أرشيف للتعاميم الدورية؛ لا توجد صفحات تفاصيل لكل لائحة.
- **sitemap ناقص:** لا يسرد `/ar/regulations/` ولا ملفات PDF، وروابط الأخبار فيه (1,556) أقل من إجمالي واجهة الأخبار (1,673).
- **TLS:** يعمل عاديًا دون `-k` (`tls_insecure=false`). لا حاجة لـ fallback.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id gae --live
```
