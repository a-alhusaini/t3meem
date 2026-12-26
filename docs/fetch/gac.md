# الهيئة العامة للمنافسة (gac) — جلب من الموقع الرسمي

## الطريقة الأفضل
الموقع الرسمي <https://gac.gov.sa/> تطبيق Angular مع **تصيير خادمي (SSR)** لصفحات الأقسام والتفاصيل، لذا الطريقة الأفضل المتوافقة مع الجلب المباشر عبر GET هي حصد صفحات الأقسام الرسمية التالية مباشرةً:

- <https://gac.gov.sa/ar/page/board-decisions> — قرارات مجلس الإدارة (تعاميم/قرارات المنافسة) — 37 عنصرًا.
- <https://gac.gov.sa/ar/page/violations> — سجل المخالفين لأحكام النظام وقرارات العقوبات والإعلانات — 133 عنصرًا.
- <https://gac.gov.sa/ar/page/regulation> — اللائحة التنفيذية لنظام المنافسة (نص كامل + PDF).
- <https://gac.gov.sa/ar/page/rules> — الأنظمة واللوائح والأدلة (روابط PDF).
- <https://gac.gov.sa/ar/page/compliance> — الامتثال لنظام المنافسة وبرامجه وخدماته.
- <https://gac.gov.sa/ar/page/news> — أخبار الهيئة والإعلانات — 141 عنصرًا.
- <https://gac.gov.sa/ar/page/guides-and-procedures> — الأدلة والإجراءات (10 ملفات PDF).

هذه الصفحات تعيد HTTP 200 بمحتوى عربي كامل (عناوين وتواريخ ووصف وروابط `/details/<uuid>` وملفات PDF) **دون أي ترويسات خاصة**. يمكن أيضًا استخدام خريطة الموقع الرسمية <https://gac.gov.sa/sitemap.xml> (المعلنة في `robots.txt`) لاكتشاف روابط كل صفحات التفاصيل ثم جلب صفحة التفصيل المصيّرة خادميًا لاستخراج النص الكامل.

## الأدلة والاكتشاف الحي (2026-12-26)
- الصفحة الرئيسية <https://gac.gov.sa/>: HTTP 200 لكنها قشرة SPA صغيرة (~34.5KB) بلا محتوى؛ المحتوى في صفحات الأقسام المصيّرة خادميًا.
- أحجام صفحات الأقسام (HTTP 200): `board-decisions` 374,756 بايت؛ `violations` 367,810؛ `regulation` 511,818؛ `rules` 209,415؛ `compliance` 319,059؛ `news` 325,403؛ `guides-and-procedures` 244,342.
- أمثلة روابط تعاميم/قرارات وتفاصيل مكتشفة:
  - `/ar/page/board-decisions/details/9da178bf-fe49-42c1-8588-7a74a0188e49` — «مجلس إدارة الهيئة العامة للمنافسة يعقد اجتماعه الدوري الثالث (التاسع والتسعون) لعام 2026م» (04 أكتوبر 2026).
  - `/ar/page/board-decisions/details/ec1377e3-d785-4169-8aa2-8c8a78a264f1` — «مجلس إدارة الهيئة العامة للمنافسة يعقد اجتماعه الرابع والثمانين ويصدر عدداً من القرارات» (07 أبريل 2026).
  - `/ar/page/board-decisions/details/2c424e68-35ac-4ccb-a4d7-9af6c58f7d15` — اجتماع المجلس الخامس والتسعين (30 أكتوبر 2025).
  - `/ar/page/violations/details/1cdd47ea-db96-4a88-846f-aef45085fbe0` — إعلان عقوبات ضد 14 منشأة في قطاع المقاولات (02 أكتوبر 2024).
  - `/ar/page/violations/details/f84e2d8b-0689-4c85-a05c-b8f6906551d6` — إعلان عقوبة التواطؤ في المشاريع الحكومية (22 أغسطس 2024).
- ملفات PDF رسمية مستخرجة: <https://gacbep.gac.gov.sa/cms/025da83c-1efb-4bae-8047-bd4f0d6c76dd.pdf> (اللائحة التنفيذية)، <https://gacbep.gac.gov.sa/cms/78a50852-c494-4862-8925-842a1c4ae1a2.pdf> (أنظمة/لوائح)، وعشرة ملفات PDF في صفحة الأدلة والإجراءات.
- خريطة الموقع <https://gac.gov.sa/sitemap.xml>: HTTP 200 بحجم 1,703,473 بايت و2,834 رابطًا فريدًا، وتشمل 37 تفصيل `board-decisions` و133 `violations` و140 `news` و11 `guides-and-procedures` و26 `publications` و17 `annual-reports` و975 `economic-concentrations`.
- لا توجد خلاصة RSS/Atom: لا يوجد `<link rel="alternate">` للخلاصات، و`/rss.xml` و`/feed` و`/atom.xml` تعيد قشرة SPA بصيغة HTML (HTTP 200) وليست XML.

## واجهة JSON الخلفية على gacbep.gac.gov.sa — ⛔ مسار محظور (robots: Disallow: /api/)
> **محظور صريحًا: لا يجوز استدعاؤه ولا إضافته إلى `fetch_urls` ولا إلى أي قائمة حصد.**
> يكتفي هذا القسم بالتوثيق الوصفي فقط، ولا يتضمن أي أمر `curl` قابل للتنفيذ؛ تم حذف أمر
> `curl -k -X POST` القديم (كان يستخدم `-k` وترويسات `Origin`/`Referer` انتحارًا لموقع الهيئة).
> المسارات المحظورة على gacbep.gac.gov.sa:
> - `https://gacbep.gac.gov.sa/api/Page/GetPublishedBySlogan` (POST)
> - `https://gacbep.gac.gov.sa/api/PageDetails/GetPageContentById?id=<uuid>`
> - `https://gacbep.gac.gov.sa/api/PageSetting/Get?slogan=board-decisions`

- يتطلب `Origin`/`Referer` انتحار متصفح، وهذا ممنوع كذلك (فحص الحصة في `common.py` يرفض ترويسات الانتحال).
- الحقول: `data.name`, `data.slogan`, `data.setting`, `data.totalRequests`, و`data.items[]` حيث لكل عنصر `id` (UUID لرابط `/details/`), `workFlowRequestId`, `createdOn`, و`sections[].fields[].values[].value` (نص JSON يحتوي HTML الوصف وروابط PDF).
- يدعم `take` و`skip` لاسترجاع الكل: `board-decisions` 37 عنصرًا، `violations` 133، `news` 141.
- توجد أيضًا واجهات GET مثل `/api/PageDetails/GetPageContentById?id=<uuid>` و`/api/PageSetting/Get?slogan=board-decisions` تعيد JSON.
- `robots.txt` على gacbep.gac.gov.sa يتضمن `Disallow: /api/`؛ لذلك **لا تُستدعى هذه المسارات إطلاقًا**
  (RFC 9309 في `common.fetch_page` يتخطاها ويسجلها تلقائيًا)، وتُستبدل بالكامل بحصد صفحات
  الأقسام المصيّرة خادميًا على gac.gov.sa وخريطة الموقع `sitemap.xml`.

## القيود
- صفحات القوائم المصيّرة خادميًا تعرض أول 9 عناصر فقط؛ لاكتشاف بقية العناصر استخدم `sitemap.xml`
  ثم جلب صفحات `/details/` (كلاهما ضمن المسارات المسموحة في robots.txt).
- TLS: التحقق صارم افتراضيًا في `common.fetch_page` (لا يوجد `curl -k` تلقائي صامت). إن فشل
  تحقق الشهادة لسلسلة ناقصة، يُسجَّل الفشل ولا يُعاد المحاولة إلا بموافقة صريحة من المشغّل
  عبر الوسيط `insecure_fallback=True` **و** متغير البيئة `T3MEEM_ALLOW_INSECURE_TLS=1` معًا
  (مع تسجيل `tls_insecure=true` في نتيجة الفحص). لا يُعتمد `-k` ضمن أي أمر موثق في هذا المستند.
- بعض المسارات غير الموجودة (مثل `/rss.xml`) تعيد HTTP 200 بقشرة SPA بدل 404، لذا لا تُعتبر خلاصات.
- `http://gac.gov.sa/` يعيد التوجيه إلى `https://gac.gov.sa:443/`.

## سياسة الامتثال والأرشفة (الإلزامية)
- **Link-only**: تُحفظ سجلات الأرشيف لهذا الموقع كبيانات وصفية (عنوان/تاريخ/رابط المصدر الرسمي
  على gac.gov.sa مع إسناد «الهيئة العامة للمنافسة») فقط — `pdf`/`html`/`img` = null و`link_only=true`.
- ** ممنوع** تنزيل ملفات PDF أو إعادة استضافة صفحات HTML كاملة أو لقطات علنًا من
  gac.gov.sa / gacbep.gac.gov.sa دون إذن كتابي مسبق من الهيئة؛ سياسة حقوق الملكية والنشر الرسمية
  تمنع النسخ أو إعادة الإنتاج أو التوزيع أو الأعمال المشتقة بدون إذن كتابي مسبق.
- الملفات المستخرجة سابقًا (روابط `/cms/*.pdf` في `discovered`) تُحتفظ كروابط مرجعية فقط ولا تُنزل.
- الوتيرة منخفضة: كاش 900s، retries=1، timeout 20–35s، معالجة متسلسلة، واحترام Crawl-delay
  (لا يوجد حاليًا على gac.gov.sa؛ robots يسمح بالمسارات النشطة كافة مع استثناءات login/userProfile/
  forgotPassword/preview/search و/api/).
- لا استخدام لترويسات Origin/Referer لمحاكاة الموقع، ولا تجاوز لـCAPTCHA/تسجيل الدخول/WAF.
- أي إضافة مستقبلية تخضع لمراجعة بند حقوق الملكية في `docs/tos/gac.md` قبل النشر العلني.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id gac --live
```
