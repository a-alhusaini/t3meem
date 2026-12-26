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

## واجهة JSON الخلفية المكتشفة (بديل تقني موثّق)
يوجد خادم خلفي منفصل على `https://gacbep.gac.gov.sa` تستدعيه الواجهة عبر POST:

```bash
curl -sS -k -X POST 'https://gacbep.gac.gov.sa/api/Page/GetPublishedBySlogan' \
  -H 'Content-Type: application/json' \
  -H 'Origin: https://gac.gov.sa' \
  -H 'Referer: https://gac.gov.sa/' \
  -d '{"slogan":"board-decisions","page":1,"take":50,"skip":0}'
```

- بدون ترويستي `Origin` و`Referer` يعيد الخادم HTTP 403 `Request rejected.`.
- الحقول: `data.name`, `data.slogan`, `data.setting`, `data.totalRequests`, و`data.items[]` حيث لكل عنصر `id` (UUID لرابط `/details/`), `workFlowRequestId`, `createdOn`, و`sections[].fields[].values[].value` (نص JSON يحتوي HTML الوصف وروابط PDF).
- يدعم `take` و`skip` لاسترجاع الكل: `board-decisions` 37 عنصرًا، `violations` 133، `news` 141.
- توجد أيضًا واجهات GET مثل `/api/PageDetails/GetPageContentById?id=<uuid>` و`/api/PageSetting/Get?slogan=board-decisions` تعيد JSON.
- **لكن** GET على مسار القائمة يعيد 405، و`robots.txt` يتضمن `Disallow: /api/`، وأداة التحقق/Jelb تعمل عبر GET؛ لذلك لا تُعتمد هذه الواجهة كطريقة الحصد الأساسية في البروفايل.

## القيود
- صفحات القوائم المصيّرة خادميًا تعرض أول 9 عناصر فقط، والترقيم يتم داخل المتصفح عبر POST API؛ لاكتشاف بقية العناصر استخدم `sitemap.xml` ثم جلب صفحات `/details/`، أو استخدم API يدويًا مع مراعاة `robots.txt`.
- سلسلة شهادة TLS غير مكتملة: `curl` بدون `-k` يفشل بالرمز 60 (`unable to get local issuer certificate`)، والموقع يعمل مع `-k`/fallback غير متحقق (البروفايل يعتمد على fallback التلقائي في `common.fetch_page`). لا تحتاج صفحات `gac.gov.sa` إلى ترويسات خاصة.
- بعض المسارات غير الموجودة (مثل `/rss.xml`) تعيد HTTP 200 بقشرة SPA بدل 404، لذا لا تُعتبر خلاصات.
- `http://gac.gov.sa/` يعيد التوجيه إلى `https://gac.gov.sa:443/`.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id gac --live
```
