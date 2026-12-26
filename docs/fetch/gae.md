# الهيئة العامة للترفيه (`gae`) — الجلب المتوافق: رابط-فقط بوكيل صادق وبدون انتحال

## الوضع الامتثالي الحالي
- **المضيف:** <https://www.gea.gov.sa/> (يحوّل `gea.gov.sa` إلى `www.gea.gov.sa`).
- **robots.txt:** HTTP 200 (2,776 بايت، آخر تعديل 24 يونيو 2026): `User-agent: *` / `Allow: /` مع `Sitemap` وكل `Disallow` معلّقة، بلا `Crawl-delay`. جميع المسارات المستخدمة (regulations/news/sitemap/api/News/GetNews/media/*.pdf) **مسموحة** وفق RFC 9309 longest-match.
- **شروط الاستخدام (القسم 9 — حقوق الملكية، آخر تعديل 10 سبتمبر 2026):** تقصر الاستفادة على الاستخدام الشخصي غير الربحي، وتمنع صراحةً البيع/الترخيص/التعديل/الإعادة العلنية دون موافقة. **لذلك الأرشيف رابط-فقط فقط.**
- **الوكيل:** `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)` عبر `common.fetch_page` فقط، مع فحص robots.txt برمجيًا (RFC 9309) وCrawl-delay إن وُجد وTLS صارم (لا `-k`، لا `insecure_fallback`).
- **ممنوع منعًا باتًا:** انتحال Googlebot أو أي متصفح (Chrome/122 أو `Mozilla/5.0 (compatible; Googlebot/2.1; ...)`) لتجاوز Cloudflare WAF. تاريخيًا كان WAF يعيد HTTP 403 «تعذر الوصول إلى الصفحة» (1,410 بايت، `data-rate-005-429`) للمتصفحات وcurl، وتُستخدم ترويسة منتحلة كانت تجتازه — **هذا لم يعد متبعًا ولا يجوز**. إذا أعاد الـ WAF 403 للوكيل الصادق: يُسجَّل الرفض (`robots_unavailable`/403) ويُكتفى بالروابط الرسمية، أو يُطلب إذن/قناة رسمية من الهيئة، أو يتحول البروفايل إلى `strategy="blocked"`.

## الطريقة المتوافقة
1. **الجلب الآلي (المصدران الإعلانيان):** يمر حصرًا عبر `common.fetch_page` في `.opencode/skills/t3meem-expand/scripts/common.py`:
   - `https://www.gea.gov.sa/ar/regulations/` — صفحة «الأنظمة واللوائح» (~113KB HTML خادمي) تسرد 6 بطاقات اللوائح/الضوابط.
   - `https://www.gea.gov.sa/ar/media-center/news/` — صفحة الأخبار (~150KB، 10 بطاقات HTML خادمي مع روابط وتواريخ).
   - `https://www.gea.gov.sa/sitemap-ar-sa.xml` — فهرس احتياطي (1,750 عنوانًا مع `lastmod`) للاكتشاف فقط.
   - قبل كل طلب: تقييم robots.txt للوكيل الصادق؛ أي مسار غير مسموح أو robots غير قابلة للقراءة = منع وتسجيل. الوتيرة منخفضة: 3 مصادر + حتى صفحتين مكتشفتين، كاش TTL=900 ثانية، retries=1، timeout 20-35 ثانية، معالجة تسلسلية، `EXCLUDE_EXT` يمنع تنزيل PDF. **لا تُوسَّع الزحف ولا تُزد الطلبات.**

2. **الأرشفة رابط-فقط ( إلزامي):** لكل عنصر تُحفظ بيانات وصفية/مقتطف قصير فقط مع:
   - رابط المصدر الرسمي (الصفحة أو PDF على gea.gov.sa)،
   - إسناد «الهيئة العامة للترفيه (GEA)» بدون إيحاء برعاية رسمية،
   - `link_only=true` و`pdf/html/img=null` — **لا تنزيل ولا إعادة استضافة لملفات PDF (/media/*.pdf) أو HTML كامل أو content كامل** (ويُعطَّل مسارا `sync_originals`/`auto_ingest`/`uqn_issue` لهذا المضيف). أي أرشفة كاملة تتطلب موافقة كتابية مسبقة من الهيئة وفق القسم 9.

3. **واجهة الأخبار `POST /api/News/GetNews`:** موصوفة للتوثيق فقط ولا تُستدعى آليًا في fetch_urls أو السكربتات. إن استُخدمت مستقبلًا: احترام robots (مسموحة حاليًا)، وتيرة منخفضة، كاش، عدم إعادة نشر `content` كاملًا، وتفضيل الصفحات HTML المعلنة إن كانت كافية. (GET يعيد HTML وليس JSON؛ حجم الصفحة 9 عناصر، `pageSize` غير قابل للتمرير عمليًا.)

## الأدلة والروابط المكتشفة (روابط فقط)
- **ملفات اللوائح/الضوابط الستة (روابط رسمية فقط، لا تُنزل):**
  - تنظيم الهيئة — <https://www.gea.gov.sa/media/xp4ha35n/authority-regulations.pdf>
  - لائحة التراخيص والإشراف على الأنشطة الترفيهية والمساندة — <https://www.gea.gov.sa/media/dfqnzbzu/licensing-and-supervision-regulations.pdf>
  - اشتراطات الأنشطة الترفيهية والمساندة — <https://www.gea.gov.sa/media/zufbdxgx/entertainment-and-supporting-activities-requirements.pdf>
  - ضوابط الأنشطة الترفيهية والمساندة — <https://www.gea.gov.sa/media/kisfso23/recreational-and-supportive-activities-regulations.pdf>
  - جدول المخالفات والعقوبات — <https://www.gea.gov.sa/media/srrjms2s/violations-and-sanctions.pdf>
  - اشتراطات الحفلات والمهرجانات الموسيقية والغنائية — <https://www.gea.gov.sa/media/f1yhtxp1/musical-concerts-and-festivals-requirements.pdf>
- **لا خلاصات RSS/Atom:** `/rss.xml` و`/ar/rss.xml` و`/feed` و`/ar/feed` تعيد 404.
- **لا قسم تعاميم:** `/ar/circulars` و`/ar/announcements` و`/ar/media-center/announcements` تعيد 404؛ الموقع ينشر الإعلانات ضمن الأخبار ويجمع اللوائح في `/ar/regulations/`.
- **`llms.txt` الرسمي:** <https://www.gea.gov.sa/llms.txt> (HTTP 200، 6,672 بايت) ولا يذكر قسم تعاميم.
- **الحالة الحالية:** الأرشيف لا يحوي أي عنصر أو أصل من gea.gov.sa/www.gea.gov.sa حاليًا؛ تُراجع بند حقوق الملكية قبل أي إضافة مستقبلية.

## القيود
- **جدار Cloudflare WAF:** قد يعيد HTTP 403 للوكيل الصادق؛ الحل الوحيد المشروع هو طلب إذن/قناة رسمية من الهيئة أو الاكتفاء بالروابط — **لا محاكاة هوية**.
- **TLS:** يعمل عاديًا دون `-k` (`ssl_verify_result=0`, `tls_insecure=false`)؛ لا يُفعَّل `insecure_fallback` لـ gae.
- **محتوى الأخبار مختلط:** لا يوجد تصنيف «تعاميم» جاهز؛ يلزم تصفية بالكلمات المفتاحية على الروابط/العناوين فقط.
- **صفحة اللوائح ثابتة:** 6 ملفات PDF فقط دون تواريخ نشر أو أرشيف تعاميم دورية.
- **sitemap ناقص:** لا يسرد `/ar/regulations/` ولا ملفات PDF.
- **مراجعة دورية:** robots.txt وشروط الاستخدام وسياسة البيانات المفتوحة (لا ترخص اللوائح/الأخبار/PDF)؛ تُسجَّل نتيجة الفحص في `_data/sweep_log.json` قبل أي توسيع.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id gae --live
```