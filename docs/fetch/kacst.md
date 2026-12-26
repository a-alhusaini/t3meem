# طريقة الحصد — مدينة الملك عبدالعزيز للعلوم والتقنية (`kacst`)

## المنهج المختار

**الاستراتيجية:** `json-api` — قراءة ملفات JSON الثابتة الرسمية المنشورة تحت `https://kacst.gov.sa/assets/data/1/`.

الموقع الرسمي `https://kacst.gov.sa/` واجهة Angular (SPA): جميع مسارات HTML تعيد قوقعة `index.html` بحجم 1725 بايت فيها `<app-root></app-root>` دون أي محتوى، لذلك لا يفيد جلب صفحة `laws-regulations` أو `latest-news` مباشرة. بدلًا من ذلك يعتمد الموقع على ملفات JSON ثابتة عامة تُجلب بـ GET دون ترويسات ولا مفاتيح:

1. **`https://kacst.gov.sa/assets/data/1/app_pages.json`** (200، `application/json`، 3,512,432 بايت، 59 صفحة) — المصدر الأكمل لكل الصفحات:
   - الصفحة `id=160948` (`laws-regulations` — «اللوائح والأنظمة») تحتوي `cards_list` بـ 7 بطاقات، كل بطاقة فيها `name_ar`/`name_en` و`content_ar` و`card_external_link` (وروابط PDF مباشرة تحت `/docs/`).
   - الصفحة `id=161116` (`transport-platform` — «منصة المنقولات») تحتوي `articles_list[0]` (`id=160848`) بنص التعميم: «تعميم إلى جميع الدوائر والمؤسسات الحكومية والمعاهد المهنية والصناعية…» (إعلان بيع أصناف مرجعة) مع نسخة إنجليزية `content_en`.
   - بقية الصفحات (أخبار، إصدارات، خدمات…) بنفس البنية.
2. **`https://kacst.gov.sa/assets/data/1/news_events.json`** (200، `application/json`، 1,153,412 بايت، 124 عنصرًا) — الأخبار/الإعلانات الرسمية بحقول `name_ar` و`content_ar` و`publish_date` و`publish_date_greg_ar` و`publish_date_hijri_ar` و`external_link`/`internal_link` و`file_link`. لا تحتوي تعاميم حالياً لكنها القناة المحتملة لأي إعلان جديد.
3. **`https://kacst.gov.sa/assets/data/1/app_pages_routes.json`** (200، `application/json`، 59 عنصرًا) — خريطة `id`/`internal_name`/`name_ar`/`name_en` تربط أسماء الصفحات بمعرّفاتها داخل `app_pages.json`.
4. **`https://kacst.gov.sa/sitemap.xml`** (200، `text/xml`، ~42KB) — يسرد صفحات `/ar/internal/*` و`/en/internal/*` ومسارات `techLicense` فقط، ولا يسرد ملفات PDF ولا خلاصات. `robots.txt` يعلنه ويمنع `/api/` و`/backend/` و`/cms/`.

لا حاجة إلى ترويسات خاصة ولا إلى كسر TLS (HSTS مفعّل والشهادة تتحقق بنجاح). يجب استخدام **GET فقط** لأن طلب `HEAD` على الملفات الثابتة يعيد 404 فارغ بينما GET يعيد 200.

## الأدلة المكتشفة

- `https://kacst.gov.sa/` → 200 `text/html` بحجم 1725 بايت؛ وكل من `/ar/internal/laws-regulations` و`/ar/internal/latest-news` و`/ar/internal/media-center` يعيد نفس القوقعة (1725 بايت) دون محتوى.
- لا توجد خلاصة RSS/Atom ولا API حقيقي: `/feed` و`/rss.xml` و`/ar/rss.xml` و`/en/rss.xml` و`/sitemap_index.xml` و`/api` كلها تعيد 200 `text/html` بحجم 1725 (قوقعة SPA).
- ملفات PDF في صفحة اللوائح (كلها 200 `application/pdf` بلا ترويسات):
  - `https://kacst.gov.sa/docs/KACST_Regulations.pdf` — تنظيم مدينة الملك عبدالعزيز للعلوم والتقنية (2.45MB)
  - `https://kacst.gov.sa/docs/LivingOrganisms_ResearchEthics.pdf` — نظام أخلاقيات البحث على المخلوقات الحية (3.75MB)
  - `https://kacst.gov.sa/docs/ResearchEthics_ImplementingRegulations.pdf` — اللائحة التنفيذية لنظام أخلاقيات البحث (972KB)
  - `https://kacst.gov.sa/docs/StemCellResearch_2026.pdf` — الضوابط المنظمة للأبحاث على الخلايا الجذعية (321KB)
  - `https://kacst.gov.sa/docs/SamplesAbroad_2026.pdf` — ضوابط إرسال العينات للخارج (327KB)
  - `https://kacst.gov.sa/docs/LivingOrganisms_EmergencyResearch_2026.pdf` — ضوابط الأبحاث في أوقات الجوائح والأوبئة (379KB)
  - `https://kacst.gov.sa/docs/LunarMonths_FirstDay.pdf` — لائحة تحري رؤية هلال أوائل الشهور القمرية (739KB)
- التعميم المنشور نصًّا: صفحة `transport-platform` (`id=161116`) ضمن `app_pages.json`، العنصر `id=160848`، يبدأ بـ «تعميم إلى جميع الدوائر والمؤسسات الحكومية والمعاهد المهنية والصناعية» ويعلن بيع أصناف مرجعة وفق المادة (19) من قواعد وإجراءات المستودعات الحكومية. لا يوجد له تاريخ نشر صريح في الحقل.
- اتفاقية الاستخدام (`terms-and-conditions`) تذكر «ما تعتمد المدينة نشره من قرارات وتعاميم على الموقع الإلكتروني»، لكن لا يوجد في `app_pages_routes.json` أي مسار باسم تعاميم/circulars.

### حقول JSON المهمة

- `app_pages.json[].id` / `internal_name` — معرّف الصفحة واسمها الداخلي (`laws-regulations`, `transport-platform`, `latest-news`…).
- `cards_list[].name_ar` / `name_en` / `content_ar` / `card_external_link` — بطاقات اللوائح وروابط PDF (لاحظ أن الرابط في `card_external_link` وليس `url`).
- `articles_list[].name_ar` / `content_ar` / `content_en` / `file_link` — مقالات الصفحات مثل نص التعميم.
- `news_events_list[]` وحقول `news_events.json`: `publish_date`، `publish_date_greg_ar`، `publish_date_hijri_ar`، `name_ar`، `content_ar`، `external_link`/`internal_link`، `file_link`.

## الحدود والقيود

- لا يوجد قسم تعاميم رسمي ولا أرشيف مؤرخ للتعاميم، ولا خلاصة RSS/Atom، ولا واجهة API حقيقية؛ المحتوى متاح فقط كملفات JSON ثابتة.
- `app_pages.json` كبير (~3.5MB) ويضم جميع الصفحات؛ يجب اختيار الصفحات بالمعرّف (`160948` للوائح، `161116` للمنقولات) أو عبر `app_pages_routes.json`.
- ملفات PDF السبعة في صفحة اللوائح هي أنظمة/لوائح/ضوابط غير مؤرخة على الصفحة، وليست تعاميم وفق معيار المشروع (تُستبعد إلا ما كان ضوابط/آليات تنفيذية قابلة للإدراج).
- التعميم الوحيد المكتشف (منصة المنقولات) بلا تاريخ نشر صريح، و`news_events.json` أخبار فقط وليست تعاميم.
- طلب `HEAD` يعيد 404؛ استخدم GET. لا حاجة لترويسات متصفح ولا لسقوط TLS، ولا يوجد WAF/حجب.

## الالتزام (Compliance)

- **المصادر المسموح جلبها فقط** هي `fetch_urls` الأربعة (ملفات JSON الثابتة العامة و`sitemap.xml`). تُحترم قواعد `robots.txt` برمجيًا في `common.fetch_page` وفق RFC 9309 مع الوكيل الصادق `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)` — لا انتحال متصفح ولا `-k`/`insecure_fallback` (الشهادة صحيحة أصلًا).
- **لا تُجلب الروابط السبعة تحت `/docs/` تلقائيًا**؛ هي للاقتباس والربط الرسمي فقط (link-only).كذلك لا تُتبع أي روابط PDF من `discovered.circular_urls` أثناء الفحص.
- **لا تُستخدم** المسارات الممنوعة في `robots.txt`: `/api/` و`/backend/` و`/cms/` و`/search-result` و`/admin/` و`/login` و`/auth/` وأخطاء `/404`/`/500` — ولا تُضاف endpoints داخلية غير معلنة.
- **الوتيرة منخفضة**: كاش 900 ثانية، `retries=1`، احترام Crawl-delay/التأخير المهذب لكل مضيف، وعدم متابعة 429/403.
- **عند أرشفة أي تعميم KACST مستقبلًا**: السجل يبقى link-only (رابط المصدر الرسمي + إسناد «مدينة الملك عبدالعزيز للعلوم والتقنية» + `link_only=true` بلا حقول pdf/html/img)، ويُفضَّل الاقتباس/الربط الرسمي على إعادة نشر PDF/HTML كاملًا — لأن شروط الاستخدام تمنع النسخ/التحميل/النشر العام دون موافقة خطية مسبقة، باستثناء الأغراض العلمية/البحثية بشرط الاقتباس والإحالة ودون تعديل المحتوى. ويُشترط الحصول على إذن كتابي مسبق قبل أي إعادة استضافة.

## أمر الإثبات

```sh
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id kacst --live
```
