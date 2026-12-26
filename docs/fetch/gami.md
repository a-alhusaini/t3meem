# طريقة الحصد — الهيئة العامة للصناعات العسكرية (`gami`)

## المنهج المختار

**الاستراتيجية:** `html-section` (صفحات أقسام Drupal 11 مصيّرة على الخادم عبر GET).

الموقع الرسمي `https://www.gami.gov.sa/ar/` (يحوّل 301 إلى `/ar`) مبني على Drupal 11 ويعيد HTML كاملًا لكل الأقسام دون ترويسات خاصة، مع TLS متحقق (`ssl_verify_result=0`). لا يوجد قسم منفصل للتعاميم، ولا JSON:API، وخلاصة RSS الحالية تعرض «الممكنات» فقط. لذلك أفضل طريقة رسمية للحصد:

1. **السياسات واللوائح (الوثائق التنظيمية):**
   `https://www.gami.gov.sa/ar/policies-and-regulations`
   صفحة HTML (HTTP 200، ~149KB) تجمع **26 ملف PDF عربيًا** بعناوين `h2` مقترنة بروابط `/sites/default/files/YYYY-MM/...`، منها:
   - اللائحة المنظمة لمزاولة أنشطة الصناعات العسكرية في المملكة (`2024-07/GAMI_Licensing_Regulations_OP (1)_1_0_0_0.pdf`)
   - حوكمة الصناعات العسكرية (`2023-04/حوكمة الصناعات العسكرية.pdf`)
   - سياسة أمن البيانات لقطاع الصناعات العسكرية (`2026-11/...pdf`)
   - سياسة الاختبار والتقييم لقطاع الصناعات العسكرية (`2026-04/...pdf`)
   - دليل المستثمر لمزاولة أنشطة الصناعات العسكرية (`2026-02/Investor Guide_AR-2_0.pdf`)
   - سياسات الجودة والمعايير وحماية البيانات والتحكم بالصادرات والواردات والسلامة والصحة المهنية وأدلة استمرارية الأعمال وإدارة المخاطر.

2. **الأخبار والإعلانات:**
   `https://www.gami.gov.sa/ar/news`
   صفحة HTML (HTTP 200، ~138KB) تعرض 18 بطاقة في الصفحة مع ترقيم `?page=0..19` (177 خبرًا في sitemap) وتواريخ `datetime` بصيغة ISO 8601 (أحدثها 2026-12-13). تظهر فيها إعلانات تنظيمية مثل:
   `/ar/news/alhyyt-ttrh-mswdt-thdyth-allayht-almnzmt-lmzawlt-anshtt-alsnaat-alskryt-br-mnst-asttla`
   («الهيئة تطرح مسودة تحديث اللائحة المنظمة لمزاولة أنشطة الصناعات العسكرية عبر منصة استطلاع»).

3. **صفحة بديلة للسياسات:**
   `https://www.gami.gov.sa/ar/policies-regulations` (HTTP 200، ~219KB) تعرض نفس المستندات تقريبًا مع تبويب سياسة الخصوصية ورابط خارجي لسياسات حوكمة البيانات الوطنية على `sdaia.gov.sa`؛ تُستخدم للتحقق والاحتياط.

4. **خريطة الموقع لاكتشاف كل الروابط:**
   `https://www.gami.gov.sa/ar/sitemap.xml` (HTTP 200، 58,152 بايت، معلنة في `robots.txt`) وتحتوي 275 رابطًا: 177 `/ar/news/`، 24 `/ar/multimedia/`، 13 `/ar/achievements/`، 13 `/ar/conferences-and-events/` وصفحات ثابتة منها `/ar/policies-and-regulations` و`/ar/policies-regulations` و`/ar/enablers`. لا يوجد فيها أي مسار تعاميم/`circulars`.

## ما اكتُشف فعليًا (فحص حي 2026-12-26)

- `robots.txt`: يسمح بالزحف (`Allow: /`, `/ar/`, `/en/`) ويعلن `Sitemap: https://www.gami.gov.sa/ar/sitemap.xml` و`/en/sitemap.xml`؛ يمنع `/search/` و`/admin/` و`/node/add/` فقط.
- لا يوجد JSON:API: المسارات `/jsonapi` و`/ar/jsonapi` و`/ar/ar/jsonapi/node/news` تعيد 404.
- لا توجد صفحة تعاميم: `/circulars` و`/announcements` و`/regulations` تعيد 404.
- خلاصة RSS: `/ar/rss.xml` (HTTP 200، `application/rss+xml`، 74KB، 10 عناصر) و`/en/rss.xml` تعرض عناصر «الممكنات» فقط (المشاركة الفردية في المعارض الدولية، جدير، برنامج طموح، التصنيع المرن، منصة مزايا...) وليست أخبارًا أو تعاميم؛ `/ar/news/rss.xml` و`/ar/feed` تعيد 404.
- `/ar/news?page=1` و`page=2` و`/ar/node?type=news` تعيد 200 بمحتوى الأخبار (نفس عرض `view-news`)، والترقيم يعمل على الخادم.
- الخادم: `X-Generator: Drupal 11` و`Content-language: ar` و`X-Drupal-Cache`؛ TLS متحقق (curl rc=0، `ssl_verify_result=0`).

### حقول HTML المهمة

- بطاقات اللوائح: عنوان `h2` (اسم السياسة/اللائحة/الدليل) ثم رابط `a[href$=".pdf"]` بنص «تحميل الملف»؛ لذا اجمع العنوان من الحاوية/`h2` المحيطة لا من نص الرابط.
- روابط PDF نسبية مثل `/sites/default/files/2026-11/...pdf` — أضف الأصل `https://www.gami.gov.sa` وفك ترميز `%20`/العربية عند العرض.
- بطاقات الأخبار: رابط `/ar/news/<slug>` وعنوان عربي وتاريخ ISO داخل `datetime="..."`؛ الصفحات `/ar/news` و`/ar/media-center` تعرضان أحدث الأخبار.

### روابط نموذجية مكتشفة

- `https://www.gami.gov.sa/sites/default/files/2024-07/GAMI_Licensing_Regulations_OP%20%281%29_1_0_0_0.pdf` (اللائحة المنظمة لمزاولة أنشطة الصناعات العسكرية)
- `https://www.gami.gov.sa/sites/default/files/2026-11/%D8%B3%D9%8A%D8%A7%D8%B3%D8%A9%20%D8%A3%D9%85%D9%86%20%D8%A7%D9%84%D8%A8%D9%8A%D8%A7%D9%86%D8%A7%D8%AA%20%D9%84%D9%82%D8%B7%D8%A7%D8%B9%20%D8%A7%D9%84%D8%B5%D9%86%D8%A7%D8%B9%D8%A7%D8%AA%20%D8%A7%D9%84%D8%B9%D8%B3%D9%83%D8%B1%D9%8A%D8%A9.pdf` (سياسة أمن البيانات لقطاع الصناعات العسكرية)
- `https://www.gami.gov.sa/sites/default/files/2026-02/Investor%20Guide_AR-2_0.pdf` (دليل المستثمر لمزاولة أنشطة الصناعات العسكرية)
- `https://www.gami.gov.sa/ar/news/alhyyt-ttrh-mswdt-thdyth-allayht-almnzmt-lmzawlt-anshtt-alsnaat-alskryt-br-mnst-asttla` (إعلان طرح مسودة تحديث اللائحة المنظمة)

## الحدود والقيود

- لا يوجد قسم تعاميم رسمي منفصل ولا JSON:API ولا خلاصة RSS للأخبار/التعاميم؛ المحتوى المتاح رسميًا هو الوثائق التنظيمية (26 PDF) والأخبار/الإعلانات (177 عنصرًا عبر 20 صفحة ترقيم).
- نص رابط PDF عام («تحميل الملف») لذا يلزم استخراج العنوان من `h2`/البطاقة المحيطة، ودمج الروابط النسبية مع الأصل.
- لا تواريخ نشر لبطاقات السياسات في HTML (التاريخ في مسار الملف `YYYY-MM` فقط)؛ الأخبار تحمل `datetime`.
- صفحة `/ar/policies-regulations` مكررة جزئيًا لصفحة `/ar/policies-and-regulations` وتربط بملف خارجي على `sdaia.gov.sa`.
- الموقع لا يحتاج ترويسات خاصة، والتحقق من TLS يتم بشكل طبيعي (`ssl_verify_result=0`)؛ لا يُستخدم `curl -k` ولا `insecure_fallback` لـ gami — `common.fetch_page` يفرض TLS صارصًا بلا سقوط صامت.
- `common.fetch_page` يقرأ `robots.txt` ويطبقه برمجيًا وفق RFC 9309 (مطابقة User-Agent، longest-match) بوكيل وصفي صادق `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)`، مع احترام Crawl-delay/الوتيرة المؤدبة لكل مضيف.
- `robots.txt` يمنع `/search/` فلا يُعتمد على البحث الداخلي للاكتشاف؛ يُستخدم `sitemap.xml` بدلًا منه.

## الامتثال وحدود الحصد (بند 10 من شروط الاستخدام، آخر تحديث 7 أغسطس 2026)

- **الحصد link-only فقط:** كل عنصر future يُخزن كرابط مصدر رسمي + إسناد «الهيئة العامة للصناعات العسكرية (GAMI)» + عنوان/تاريخ وصفي، مع `pdf/html/img = null` و`link_only=true`. ** ممنوع** تنزيل أو إعادة استضافة علنية لملفات PDF أو لقطات HTML أو نصوص كاملة دون موافقة خطية مسبقة من الهيئة (يُطلب الإذن كتابيًا قبل أي إعادة استضافة مستقبلية).
- الاستخدام شخصي/غير ربحي مع الإشارة إلى أن بوابة الهيئة مصدر المحتوى؛ لا تعديل ولا بيع/ترخيص ولا إيحاء برعاية رسمية.
- لا نقاط داخلية/غير معلنة (JSON:API/SharePoint/`_next`/Strapi/search proxies) ولا تجاوز WAF/CAPTCHA/login/paywall؛ والاكتفاء بالمصادر المعلنة في البروفايل و`sitemap.xml` الرسمي والقائمة `/ar/`.
- الوتيرة منخفضة: 4 مصادر بروفايل + حد أقصى صفحتين مكتشفتين (`/ar/media-center` حاليًا) + طلب listing واحد، كاش 900s وretries=1 وtimeout 20–35s ومعالجة متسلسلة؛ لا زحف شامل لـ `?page=0..19` إلا عند الحاجة، و`EXCLUDE_EXT` يمنع تنزيل `.pdf` آليًا.
- مراجعة دورية لـ `robots.txt` والشروط/الخصوصية، وتسجيل نتيجة الفحص الرسمي المباشر في `_data/sweep_log.json` (لا الاعتماد على لقطة بوادر وحدها — جلب `bawadir_probe` معطل امتثاليًا و`bawadir.io` في blocklist).
- عند تغيّر الشروط أو إضافة منع صريح للحصد الآلي أو توسيع البروفايل إلى تنزيل PDFs/إعادة نشر كامل: إعادة التقييم فورًا وتحويل بروفايل gami إلى `strategy="blocked"` وإيقاف الجلب حتى الحصول على إذن.

## أمر الإثبات

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id gami --live
```
