# الهيئة العامة للأمن الغذائي (sago / GFSA) — جلب الأخبار والإعلانات والأنظمة من gfsa.gov.sa

## الطريقة الأفضل
الموقع الرسمي الجديد هو `https://www.gfsa.gov.sa/` (منصة Odoo)، والنطاق القديم `sago.gov.sa` لم يعد يُحلّ (no DNS). لا يوجد على الموقع قسم مخصص باسم «التعاميم»، لكن أفضل طريقة آلية هي **خلاصة Atom الرسمية** لأخبار الهيئة وإعلاناتها:

```
GET https://www.gfsa.gov.sa/blog/khbr-lhyy-1/feed?limit=50
Accept-Language: ar,en;q=0.9
```

تعيد الخلاصة `HTTP 200` ونوع `application/atom+xml` دون JavaScript أو cookies. كل `<entry>` يحتوي:

- `<title>`: عنوان المنشور/الإعلان.
- `<link href="...">`: رابط المنشور على `/blog/khbr-lhyy-1/<slug>`.
- `<summary>`: ملخص نصي.
- `<updated>`: تاريخ النشر/التحديث بصيغة ISO 8601 (مثال `2026-12-14T07:52:25Z`).
- `<author><name>` و`<id>`.

بدون `limit` تعيد الخلاصة 15 عنصرًا فقط، ومع `limit=50` (أو 100/500/1000) تعيد **50 عنصرًا كحد أقصى** (الأحدث 2026-12-14 والأقدم في الدفعة 2026-01-15). يجب إرسال `Accept-Language: ar,en;q=0.9`؛ بدونه يعيد الخادم `303 See Other` إلى `/en/blog/khbr-lhyy-1/feed?limit=50` وتتحول روابط المنشورات إلى `/blog/our-blog-1/...` مع بقاء العناوين عربية.

تُستكمل الخلاصة بصفحتين رسميتين ثابتتين:

```
GET https://www.gfsa.gov.sa/regulations
GET https://www.gfsa.gov.sa/announcements
```

- `/regulations` (HTTP 200، نحو 199KB): ثلاثة تبويبات ثابتة هي **تنظيم الهيئة العامة للأمن الغذائي** (قرار مجلس الوزراء رقم 849 وتاريخ 29/11/1446هـ)، **نظام مطاحن إنتاج الدقيق**، **اللائحة التنفيذية لنظام مطاحن إنتاج الدقيق وملحقاتها**، مع رابط تحميل PDF للسياسات التنظيمية المتدرجة للتحكم في ملكية أسهم المساهمين الرئيسيين في شركات مطاحن إنتاج الدقيق المرخصة: `https://www.gfsa.gov.sa/web/content/10882` (`application/pdf`، 306,401 بايت، 8 صفحات).
- `/announcements` (HTTP 200، نحو 44KB): تعرض حاليًا إعلانًا واحدًا (استئجار غرف أو شقق سكنية لإقامة سكن عمال) برابط تفاصيل `https://www.gfsa.gov.sa/ln` وتاريخ آخر تعديل 05/04/2026.

للأرشيف الأقدم من 50 منشورًا تُستخدم صفحة الأخبار بالترقيم:

```
GET https://www.gfsa.gov.sa/blog/khbr-lhyy-1
GET https://www.gfsa.gov.sa/blog/khbr-lhyy-1/page/2
...
```

## الأدلة والروابط المكتشفة
- خلاصة Atom الرسمية: `https://www.gfsa.gov.sa/blog/khbr-lhyy-1/feed?limit=50` — 50 عنصرًا، `Content-Type: application/atom+xml`، حجم نحو 46.9KB. مثال أحدث عنصر: «الهيئة العامة للأمن الغذائي ترسي الدفعة الثامنة من القمح المستورد هذا العام» (2026-12-14) — <https://www.gfsa.gov.sa/blog/khbr-lhyy-1/lhyy-l-m-llmn-lgdhyy-trsy-ldf-lthmn-mn-lqmh-lmstwrd-hdh-l-m-926>.
- منشورات إعلانية/تنظيمية من الأرشيف (HTTP 200):
  - «تعلن الهيئة العامة للأمن الغذائي عن ايقاع عقوبة على شركة المطاحن الثانية لمخالفتها احكام نظام مطاحن انتاج الدقيق ولائحته التنفيذية» — <https://www.gfsa.gov.sa/blog/khbr-lhyy-1/t-ln-lhyy-l-m-llmn-lgdhyy-n-yq-qwb-l-shrk-lmthn-lthny-lmkhlfth-hkm-nzm-mthn-ntj-ldqyq-wlyhth-ltnfydhy-68>
  - «الهيئة العامة للأمن الغذائي تعلن العقوبة المقررة على شركة المطاحن الأولى لمخالفتها أحكام نظام مطاحن إنتاج الدقيق ولائحته التنفيذية» — <https://www.gfsa.gov.sa/blog/khbr-lhyy-1/t-ln-lhyy-l-m-llmn-lgdhyy-n-yq-qwb-l-shrk-lmthn-lwl-lmkhlfth-hkm-nzm-mthn-ntj-ldqyq-wlyhth-ltnfydhy-31>
- صفحة الأنظمة واللوائح: <https://www.gfsa.gov.sa/regulations> (فيها 8 إشارات «ضوابط» و«آلية» و«تعليمات»).
- ملف PDF تنظيمي: <https://www.gfsa.gov.sa/web/content/10882> (`application/pdf`، 8 صفحات).
- صفحة الإعلانات: <https://www.gfsa.gov.sa/announcements> ورابط الإعلان <https://www.gfsa.gov.sa/ln>.
- خريطة الموقع: `robots.txt` يعلن `https://www.gfsa.gov.sa/sitemap.xml` (HTTP 200، `application/xml`، 967 عنوانًا) وتشمل جميع منشورات `/blog/khbr-lhyy-1` مع `lastmod`، لكنها بلا عناوين ولا تصنيف؛ تصلح للاسترجاع التاريخي فقط.
- لا توجد خلاصة RSS: `/rss` و`/rss.xml` و`/feed` و`/atom.xml` تعيد 404 حقيقية.
- واجهة Odoo JSON-RPC: `POST /web/dataset/call_kw` على `model=blog.post` تعيد `{"error": {"message": "Odoo Session Expired"}}` وتحتاج جلسة/CSRF، فلا تصلح كواجهة عامة.
- TLS سليم: `curl` الصارم دون `-k` يعيد HTTP 200؛ لا حاجة لبديل TLS غير آمن ولا لترويسات خاصة غير `Accept-Language`.

## القيود
- الخلاصة تعيد أحدث 50 منشورًا فقط (15 بدون `limit`، وسقف `limit=50` فعليًا)؛ للأقدم استخدم ترقيم `/blog/khbr-lhyy-1/page/N` أو `sitemap.xml`.
- معظم عناصر الخلاصة أخبار وتناقصات قمح وإعلانات إدارية وليست تعاميم تنظيمية بالمعنى الضيق؛ لا يوجد قسم تعاميم مخصص على الموقع.
- `/regulations` صفحة ثابتة بثلاثة تبويبات وملف PDF واحد، و`/announcements` صفحة ثابتة بإعلان واحد حاليًا؛ يلزم فحصهما دوريًا/يدويًا لالتقاط التحديثات.
- بدون `Accept-Language: ar,en;q=0.9` يعيد الخادم 303 إلى `/en/blog/...` وتتغير روابط المنشورات إلى `/blog/our-blog-1/...` (المحتوى العربي نفسه).
- `sitemap.xml` كبير (967 عنوانًا) وبلا عناوين أو تصنيف، ومستخرج الخلاصات لا يقرأ `<urlset>` مباشرة.
- النطاق القديم `sago.gov.sa` و`www.sago.gov.sa` لا يُحلّان (DNS)، لذا لا يوجد مسار قديم للاعتماد عليه.

## الامتثال (ToS/robots) — إلزامي
- **رابط فقط (link-only):** يُحفظ من gfsa.gov.sa كبيانات وصفية ورابط مصدر رسمي فقط؛ لا تُنسخ ملفات PDF (بما فيها `/web/content/10882`) ولا لقطات HTML كاملة ولا صور إلى المستودع، ولا تُعاد استضافتها علنًا (لا حقول pdf/html/img). أي سند sago مستقبلي يجب أن يحمل الإسناد «الهيئة العامة للأمن الغذائي ©» مع رابط المصدر الرسمي.
- **ممنوع إعادة النشر الكامل** لمحتوى الموقع (نسخ/نشر/استغلال لمصلحة شخصية) دون إذن خطي مسبق من الهيئة، وفق سياسة الخصوصية وسياسة الاستخدام الآمن؛ تُراجعان دوريًا لأن صفحة `/terms` الحالية قالب Odoo غير مستكمل.
- **الجلب الآلي المتوافق:** عبر طبقة `common.fetch_page` فقط — User-Agent وصفي `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)`، فحص robots.txt وفق RFC 9309 قبل كل طلب، احترام Crawl-delay، وتيرة منخفضة مع كاش 900 ثانية وretries=1، TLS صارم بلا `curl -k`، ولا تنزيل تلقائي لـ PDFs أثناء الفحص. لا تُستخدم متصفحات مزيفة ولا JSON-RPC الداخلي (`/web/dataset/call_kw`) ولا أي API غير معلن.
- **الاعتماد على** خلاصة Atom الرسمية وصفحات HTML الثابتة (`/regulations`، `/announcements`، `/blog/khbr-lhyy-1` وصفحات ترقيمها) فقط — جميعها مسموحة وفق robots.txt الحالي (`User-agent: *`, `Allow: /`، بلا Disallow ولا Crawl-delay).

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id sago --live
```
