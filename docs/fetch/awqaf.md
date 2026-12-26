# طريقة الحصد — الهيئة العامة للأوقاف (`awqaf`)

## المنهج المختار

**الاستراتيجية:** `json-api` (JSON:API الرسمي لخلفية Drupal على `digitalcms.awqaf.gov.sa`).

الموقع الرسمي الجديد `https://www.awqaf.gov.sa/` واجهة Angular تعرض محتوى SSR، لكن المصدر الأكمل والأكثر بنية هو JSON:API الرسمي التابع للهيئة على `https://digitalcms.awqaf.gov.sa/jsonapi`:

1. **الأنظمة واللوائح والأدلة:**
   `GET https://digitalcms.awqaf.gov.sa/ar/jsonapi/node/rules_and_regulations?filter[langcode]=ar&page[limit]=50&sort=-created&include=field_pdf`
   يعيد 34 مستندًا عربيًا (أحدثها بتاريخ 2026-12-22) مع تاريخ الإنشاء والعنوان وملف PDF مرفق.
2. **الأخبار والإعلانات:**
   `GET https://digitalcms.awqaf.gov.sa/ar/jsonapi/node/media_communication?filter[langcode]=ar&page[limit]=50&sort=-created`
   يعيد الأخبار/الإعلانات العربية (161 عنصرًا على 4 صفحات عبر `links.next`).
3. **بدائل HTML رسمية للتحقق/الاحتياط:**
   `https://awqaf.gov.sa/ar/rules-and-regulations` و`https://awqaf.gov.sa/ar/knowledge-center/guidelines`.

لا حاجة إلى ترويسات خاصة أو مفاتيح API. TLS يتحقق بنجاح على نطاقات `awqaf.gov.sa` و`digitalcms.awqaf.gov.sa` (`ssl_verify_result=0`، و`tls_insecure=false` في الإثبات الحي)، فلا حاجة لسقوط TLS غير المتحقق (يبقى متاحًا احتياطيًا في `common.fetch_page`).

## الأدلة المكتشفة

- `https://www.awqaf.gov.sa/` يحوّل إلى `https://awqaf.gov.sa/ar` (HTTP 200، HTML بحجم ~115KB).
- `https://digitalcms.awqaf.gov.sa/jsonapi` متاح عامًا ويعرض أنواع المحتوى: `node--rules_and_regulations`، `node--media_communication`، `node--knowledge_center`، `node--alm_rft_alwqfyt`، `node--announcement_of_an_anonymous_end` وغيرها. **لا يوجد نوع محتوى للتعاميم.**
- صفحة «التعاميم» القديمة:
  `https://web.awqaf.gov.sa/ar/Regulations/%D8%A7%D9%84%D8%AA%D8%B9%D8%A7%D9%85%D9%8A%D9%85`
  تعمل (HTTP 200) لكنها **نص تعريفي فقط** بلا قائمة تعاميم أو ملفات PDF. وبالمثل صفحات `/ar/Regulations/اللوائح-التنظيمية` و`/الأدلة-الاسترشادية` و`/النماذج` و`/آراء-العموم`؛ بينما `/ar/Regulations` يعرض 19 مستندًا في فئتين (33 و35).
- الموقع الجديد: `/ar/rules-and-regulations` يعرض 8 ملفات PDF، و`/ar/knowledge-center/guidelines` يعرض بقية الأدلة، و`/ar/media-center/news` يعرض 12 خبرًا.
- `sitemap.xml` الجديد يحتوي 13 مسارًا ثابتًا فقط ولا يشمل المستندات؛ `sitemap.xml` القديم يحتوي 400 رابطًا.
- خلاصة `https://web.awqaf.gov.sa/ar/rss.xml` تعمل لكنها تعيد 4 عناصر «وقف نموذجي» فقط وليست خلاصة تعاميم. لا توجد RSS/Atom للأخبار أو التعاميم على الموقع الجديد (`rss.xml`/`feed` تعيد 404).
- `robots.txt` القديم يمنع الزحف (`Disallow: /`)؛ الجديد يسمح بالزحف ويشير إلى sitemap.

### حقول JSON:API المهمة

- `data[].attributes.title` — عنوان المستند/الخبر.
- `data[].attributes.created` — تاريخ الإنشاء بصيغة ISO 8601.
- `data[].attributes.langcode` — اللغة (`ar`/`en`)؛ استخدم `filter[langcode]=ar`.
- `data[].relationships.field_pdf.data.id` — معرّف ملف PDF، ويُطابق `included[].id` من نوع `file--file`.
- `included[].attributes.uri.url` — مسار PDF مثل `/sites/default/files/2026-12/....pdf`؛ أضف `https://digitalcms.awqaf.gov.sa`.
- `data[].attributes.body.value` — نص الخبر/الإعلان HTML (لمجموعة `media_communication`).
- `links.next.href` — رابط الصفحة التالية (حد الصفحة 50).

ملاحظة: JSON:API يرمّز النصوص العربية برموز `\uXXXX`، لذا يجب فك الترميز عبر `json.loads` وليس بالتعبيرات النصية الخام.

### روابط مستندات نموذجية مكتشفة

- `https://digitalcms.awqaf.gov.sa/sites/default/files/2026-12/%D8%AF%D9%84%D9%8A%D9%84%20%D8%A7%D9%84%D8%A7%D9%84%D8%AA%D8%B2%D8%A7%D9%85%20%D9%84%D9%84%D8%A7%D9%94%D9%88%D9%82%D8%A7%D9%81.pdf` (دليل الالتزام للأوقاف، 2026-12-22)
- `https://digitalcms.awqaf.gov.sa/sites/default/files/2026-11/%D9%82%D9%88%D8%A7%D8%B9%D8%AF%20%D8%A7%D9%84%D8%B1%D9%82%D8%A7%D8%A8%D8%A9%20%D8%A7%D9%84%D9%85%D8%A7%D9%84%D9%8A%D8%A9%20%D8%B9%D9%84%D9%89%20%D8%AD%D8%B3%D8%A7%D8%A8%D8%A7%D8%AA%20%D8%A7%D9%84%D8%A7%D9%94%D9%88%D9%82%D8%A7%D9%81_1.pdf` (قواعد الرقابة المالية على حسابات الأوقاف، 2026-11-13)
- `https://digitalcms.awqaf.gov.sa/sites/default/files/2026-04/%D8%AA%D9%86%D8%B8%D9%8A%D9%85%20%D8%A3%D8%B9%D9%85%D8%A7%D9%84%20%D8%A7%D9%84%D9%86%D8%B8%D8%A7%D8%B1%D8%A9.pdf` (لائحة تنظيم أعمال النظارة)
- `https://awqaf.gov.sa/ar/media-center/news/96e92dd6-8c23-4101-aa27-bbdc0a308ebd` (إعلان إصدار لائحة إحياء الأوقاف المجهولة والمعطلة)

## الحدود والقيود

- لا توجد حاليًا صفحة تعاميم رسمية تحتوي قائمة تعاميم قابلة للحصد؛ صفحة «التعاميم» القديمة مقدمة نصية فقط، ولا يوجد نوع محتوى `circular` في Drupal. المحتوى التنظيمي الرسمي متاح ضمن الأنظمة واللوائح والأدلة (34 PDF) والأخبار/الإعلانات (161 عنصرًا).
- يلزم تصفية العناوين/النصوص بالكلمات المفتاحية (تعميم/قرار/لائحة/قواعد/ضوابط/دليل) وتمييز التعاميم عن الأدلة التشغيلية.
- الحد الأقصى لصفحة JSON:API هو 50 عنصرًا؛ تتبع `links.next` لبقية الأخبار. الاستعلام غير المفلتر يخلط اللغتين لذا يُفضّل `filter[langcode]=ar`.
- TLS متحقق بنجاح على النطاقين الرئيسيين؛ و`web.awqaf.gov.sa` يمنع الزحف في robots.txt.
- الموقع الجديد SPA/SSR ويعرض عناصر أقل (8 أنظمة و12 خبرًا) من JSON:API الكامل.

## الامتثال (تدقيق ToS/robots 2026-12-26)

- **المضيف القديم `web.awqaf.gov.sa` محظور ولا يُجلب**: `robots.txt` يعيد `User-agent: * / Disallow: /`، وأُزيلت خلاصته `https://web.awqaf.gov.sa/ar/rss.xml` من `discovered.feeds` (أصبح فارغًا)، والمضيف مُضاف إلى `_data/compliance_blocklist.json` فيُحجب آليًا في `common.fetch_page`. لا يُضاف أي مسار على `web.awqaf.gov.sa` إلى `fetch_urls` أو أي سكربت.
- **احترام robots برمجيًا**: كل الطلبات تمر عبر `common.fetch_page` الذي يقرأ `robots.txt` ويطبق RFC 9309 (مطابقة UA + longest-match + wildcards) مع Crawl-delay/تأخير مهذب لكل مضيف، والمعرّف الوصفي `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)` — لا انتحال متصفح ولا ترويسات مقلدة.
- **TLS صارم**: التحقق مفعّل بنجاح على `awqaf.gov.sa` و`digitalcms.awqaf.gov.sa`؛ لا استخدام لـ `curl -k`، والسقوط غير المتحقق مستحيل دون ضبط `T3MEEM_ALLOW_INSECURE_TLS=1` صراحةً.
- **Link-only فقط**: الأرشيف بيانات وصفية (عنوان/تاريخ/رابط المصدر الرسمي) مع الإسناد لـ«الهيئة العامة للأوقاف»؛ لا إعادة استضافة ولا نشر علني لـ PDF كاملة أو لقطات HTML كاملة دون إذن كتابي من الهيئة («لا يجوز إعادة انتاجها أو ملكيتها بأي صورة بدون إذن كتابي»). الاكتفاء بمقتطفات قصيرة مع رابط المصدر الرسمي، دون تعديل المحتوى أو الإيحاء برعاية رسمية أو استخدام تجاري.
- **وتيرة منخفضة**: 4 مصادر فقط في البروفايل، كاش 900 ثانية، retries=1، بلا تنزيل PDF تلقائي، وعدم توسيع الزحف أو إضافة مضيفات (خصوصًا `web.awqaf.gov.sa`) دون مراجعة دورية لـ robots.txt والشروط وسياسة البيانات المفتوحة.

## أمر الإثبات

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id awqaf --live
```
