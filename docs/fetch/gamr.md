# الهيئة العامة لتنظيم الإعلام (`gamr`) — جلب الأنظمة والإعلانات من واجهة JSON الرسمية

## المنهج المختار

**الاستراتيجية:** `json-api` من واجهة الموقع الرسمي العامة (بدون مصادقة) على النطاق الجديد:

- <https://gmedia.gov.sa/api/public/pages/executive-regulations?lang=ar> — صفحة **«الأنظمة واللوائح»** الرسمية (3 ملفات PDF مباشرة).
- <https://gmedia.gov.sa/api/public/news?lang=ar&pageSize=500> — **الأخبار والإعلانات الرسمية** (137 عنصراً حالياً في طلب واحد).

الموقع `gmedia.gov.sa` تطبيق SPA مبني بـ Vue؛ صفحة HTML لا تحتوي البيانات بل تُحمّلها من واجهة `baseURL: "/api"` الموجودة في الحزمة الرسمية `/assets/index-BHsMhoxR.js`. النطاق القديم `gamr.gov.sa` لم يعد يُحلّ في DNS (خطأ curl 6)، والبوابة الرسمية انتقلت إلى `gmedia.gov.sa`.

الواجهة تعمل دون أي ترويسات خاصة أو `User-Agent` متصفح، وTLS يتحقق بنجاح دون fallback. اللغة تُحدد بـ `?lang=ar` أو `?lang=en` (و`Accept-Language` اختياري).

## الأدلة والروابط المكتشفة

نقاط API العامة المكتشفة من حزمة JS الرسمية:

```
/api/public/layout
/api/public/home
/api/public/pages/{slug}
/api/public/news
/api/public/news/categories
/api/public/news/{slug}
/api/public/events
/api/public/services
/api/public/search?q=...
```

### صفحة «الأنظمة واللوائح»

`GET https://gmedia.gov.sa/api/public/pages/executive-regulations?lang=ar` يعيد HTTP 200 (`application/json; charset=utf-8`، ~3.6KB) بالبنية:

- `id`, `slug="executive-regulations"`, `title="الأنظمة واللوائح"`, `sections[]`, `lastModified`.
- القسم من النوع `DocumentList` بخصائص `settings.source="cms"` و`settings.categorySlug="regulations"` ويحتوي `data[]` بالحقول: `id`, `title`, `description`, `fileUrl`, `fileType`, `fileSizeBytes`, `year`, `publishedAt`.

الملفات المكتشفة (كلها HTTP 200 بنوع `application/pdf`):

1. «اللائحة التنفيذية لنظام الإعلام المرئي والمسموع» — 13,337,744 بايت — <https://gmedia.gov.sa/media/gmedia-portal/Gamr_Assets/%D8%A7%D9%84%D9%84%D8%A7%D9%8A%D9%94%D8%AD%D8%A9.pdf>
2. «نظام الإعلام المرئي والمسموع» — 4,319,134 بايت — <https://gmedia.gov.sa/media/gmedia-portal/Gamr_Assets/%D9%86%D8%B8%D8%A7%D9%85-%D8%A7%D9%84%D8%A7%D9%95%D8%B9%D9%84%D8%A7%D9%85-%D8%A7%D9%84%D9%85%D8%B1%D9%8A%D9%94%D9%8A-%D9%88%D8%A7%D9%84%D9%85%D8%B3%D9%85%D9%88%D8%B9.pdf>
3. «تنظيم الهيئة العامة لتنظيم الإعلام» — 3,526,631 بايت — <https://gmedia.gov.sa/media/gmedia-portal/Gamr_Assets/%D8%AA%D9%86%D8%B8%D9%8A%D9%85-%D8%A7%D9%84%D9%87%D9%8A%D9%8A%D9%94%D8%A9-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D9%84%D8%AA%D9%86%D8%B8%D9%8A%D9%85-%D8%A7%D9%84%D8%A7%D9%95%D8%B9%D9%84%D8%A7%D9%85.pdf>

النسخة الإنجليزية تعمل بنفس المسار مع `?lang=en` (العنوان `Laws and Regulations` ونفس الملفات الثلاثة).

### واجهة الأخبار والإعلانات

`GET https://gmedia.gov.sa/api/public/news?lang=ar&pageSize=500` يعيد HTTP 200 (`application/json`، ~122KB) بالبنية:

- `items[]`, `page`, `pageSize`, `totalCount=137`, `totalPages=1` (مع `pageSize=500`).
- كل عنصر يحتوي: `id`, `slug`, `title`, `summary`, `imageUrl`, `imageAlt`, `publishedAt` (ISO)، `categories[]` (أسماء عربية).
- الترقيم: `?page=1&pageSize=12` (الافتراضي في الواجهة)، والتصنيفات عبر `?category=`؛ القيم متاحة من `/api/public/news/categories`: `the-authority` (الهيئة)، `media` (الإعلام)، `licenses` (الرخص، 5 عناصر)، `ministry` (الوزارة).
- التفاصيل: `/api/public/news/{slug}` يعيد إضافة `body` (HTML) و`tags` و`lastModified` و`related`.
- `?lang=en` يعيد 43 عنصراً إنجليزياً.
- رابط صفحة الخبر في الموقع: `https://gmedia.gov.sa/ar/news/{slug}`.

### ما لا يعمل / غير موجود

- **لا يوجد قسم تعاميم حرفي** على الموقع الحالي، والبحث `/api/public/search?q=تعميم` يعيد `[]`.
- **لا توجد خلاصة RSS/Atom**: `/feed` و`/rss` و`/rss.xml` تحوّل 301 إلى `/ar/feed`، و`/ar/feed` و`/ar/rss` تعيد 404. لا توجد وسوم `<link rel="alternate">` في HTML.
- **sitemap:** `https://gmedia.gov.sa/sitemap.xml` (HTTP 200، ~250KB) يسرد 427 رابطاً (أخبار وفعاليات وخدمات وصفحات ثابتة فقط) ولا يسرد ملفات PDF ولا التعاميم.
- `robots.txt` يسمح بالزحف لكل الموقع (`Allow: /` باستثناء `/admin`) ويشير إلى خريطة الموقع.

## الامتثال والالتثال (Compliance)

- **الهوية والوكيل:** تُستخدم طبقة `common.py` بوكيل وصفي صادق `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)` دون أي محاكاة متصفح أو ترويسات `BROWSER_HEADERS`؛ الموقع يستجيب لـ curl/UA الوصفي بـ HTTP 200.
- **robots.txt:** يُجلب ويقيَّم برمجيًا في `common.fetch_page` وفق RFC 9309 (مطابقة UA + longest-match) مع احترام Crawl-delay وسياسة مهذبة لكل مضيف قبل أي طلب. robots.txt الحالي (`User-agent: *`, `Allow: /`, `Disallow: /admin`) يسمح بكلا العنوانين المستخدمين فقط؛ `/admin` غير مستخدم.
- **TLS:** تحقق صارم بلا `-k`؛ `insecure_fallback` معطّل افتراضيًا ولا يُفعّل إلا صراحةً عبر `T3MEEM_ALLOW_INSECURE_TLS=1`، وشهادة gmedia.gov.sa سليمة فلا حاجة له.
- **الوتيرة:** طلبان فقط لكل فحص (executive-regulations وnews) مع كاش 900s وretries=1 وtimeout 20 ثانية؛ لا تُستخدم نقاط `/api/public/*` أخرى ولا صفحات PDF داخل الفحص الدوري.
- **طبيعة الواجهة:** `/api/public/*` هي واجهة التطبيق الأمامي (SPA) العامة وليست API منشورة بشروط استخدام معلنة (صفحة terms-of-use تعيد 404، وسياسة الخصوصية تحيل مرة واحدة إلى شروط غير منشورة). يُكتفى بالعنوانين المستخدمين فعليًا مع متابعة الهيئة لطلب توضيح شروط الاستخدام/الـAPI عند الحاجة.
- **لا إعادة استضافة:** يُمنع نشر ملفات PDF الكاملة أو لقطات HTML أو محتوى مستخرج من gmedia.gov.sa في المستودع العلني دون إذن/ترخيص صريح (إشعار التذييل «جميع الحقوق محفوظة»؛ صفحة البيانات المفتوحة لا تغطي ملفات اللوائح). السجل future لأي عنصر gamr يبقى **link-only**: بيانات وصفية + رابط المصدر الرسمي + إسناد واضح للهيئة العامة لتنظيم الإعلام (gmedia.gov.sa) وإشعار الحقوق، دون الإيحاء برعاية أو استخدام تجاري. روابط PDF الثلاثة أعلاه روابط رسمية مرجعية فقط ولا تُنزَّل ولا تُستضاف.
- **مراجعة دورية:** تُراجع robots.txt وصفحات الخصوصية/البيانات المفتوحة/شروط الاستخدام الجديدة دوريًا، ويُحدَّث هذا البروفايل عند صدور شروط API أو صفحة ToS.

## القيود

- المحتوى الرسمي المتعلق بالأنظمة محدود بثلاثة ملفات PDF فقط بلا أرشيف مؤرخ أو ترقيم صفحات؛ أما الإعلانات والأخبار فتُجلب من واجهة الأخبار (137 عنصراً حالياً).
- عناصر الأخبار لا تحمل رابط URL جاهزاً، بل `slug` يُبنى منه رابط الصفحة.
- الصفحات HTML ديناميكية (SPA) فلا جدوى من استخراج الروابط من HTML مباشرة؛ استخدم نقاط API في `fetch_urls`.
- لا توجد خلاصة RSS/Atom، وsitemap.xml لا يغطي ملفات PDF.
- ملفات PDF كبيرة (حتى ~13MB) وقد تحتاج OCR إذا كانت ممسوحة ضوئياً.
- احترام حدود الزحف؛ يُفضّل طلب `pageSize=500` مرة واحدة بدل جلب 137 طلباً منفصلاً.

## أمر الإثبات

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id gamr --live
```
