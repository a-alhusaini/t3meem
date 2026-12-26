# طريقة الحصد — الهيئة السعودية للمقيمين المعتمدين (`taqeem`)

## المنهج المختار

**الاستراتيجية:** `html-section` عبر صفحة قسم «تعاميم» الرسمية داخل الأنظمة واللوائح:

`GET https://taqeem.gov.sa/rules/category/t-mym-8`

الموقع مبني على Odoo (Cloudflare أمامه)، والصفحة تعيد HTML ثابتًا (SSR) بحجم ~86KB يتضمن جميع بطاقات التعاميم مباشرة، دون الحاجة إلى JavaScript أو ترويسات خاصة. لكل بطاقة عنوان عربي ورابط تحميل مباشر بصيغة:

`https://taqeem.gov.sa/web/content/portal.rules/<id>/attachment_ar?download=false`

والذي يعيد ملف PDF فعلي (`Content-Type: application/pdf`) رغم أن الرابط لا ينتهي بـ `.pdf`.

المسار الإنجليزي الرسمي لنفس القسم:
`https://taqeem.gov.sa/en/rules/category/generalization-8`
(و`/rules/category/generalization-8` يحوّل إلى `/rules/category/t-mym-8`).

## الأدلة المكتشفة

- `https://taqeem.gov.sa/rules/category/t-mym-8` أعادت HTTP 200 بحجم ~86KB (`Content-Type: text/html; charset=utf-8`، `Server: cloudflare`، `ssl_verify_result=0`)، وفيها تصنيف «تعاميم» (`data-id="8"`، `data-url="/rules/detail"`) وأربع بطاقات:

  | العنوان | رابط المرفق |
  |---|---|
  | تعميم اختيار أساليب التقييم | `/web/content/portal.rules/78/attachment_ar?download=false` |
  | تعميم تقارير التقييم لمنتج تمويل البناء الذاتي | `/web/content/portal.rules/79/attachment_ar?download=false` |
  | تعميم موثوقية المعلومات | `/web/content/portal.rules/77/attachment_ar?download=false` |
  | تعميم متطلبات التقرير وملف العمل | `/web/content/portal.rules/75/attachment_ar?download=false` |

- التحقق من المرفق الأول: `https://taqeem.gov.sa/web/content/portal.rules/78/attachment_ar?download=false` أعاد HTTP 200، `Content-Type: application/pdf`، `Content-Disposition: inline; filename=attachment_ar.pdf`، `Content-Length: 9319148`، `Last-Modified: Sun, 20 Dec 2026 08:36:31 GMT`، وهو PDF من 3 صفحات. المسار الإنجليزي يعرض نفس المعرفات (75/77/78/79).

- تصنيفات `/rules` الأخرى (عبر `sitemap.xml`) هي: `nzm-lmqywmyn-lm-tmdyn-3` (نظام المقيّمين المعتمدين)، `llyh-ltnfydhy-wlqw-d-4` (اللائحة التنفيذية والقواعد)، `lmttlbt-lmhny-wlnzmy-5` (المتطلبات المهنية والنظامية)، `lm-yyr-lm-tmd-6` (المعايير المعتمدة)، `lsyst-7` (السياسات)، و`t-mym-8` (تعاميم). القسم المخصص للتعاميم هو `t-mym-8` فقط.

- `robots.txt` (HTTP 200) يسمح بالزحف ويشير إلى `Sitemap: http://taqeem.gov.sa/sitemap.xml`. خريطة الموقع (HTTP 200، ~10KB) تسرد الصفحات والتصنيفات ومنها `/rules/category/t-mym-8` (بصيغة `http://` قديمة) لكنها لا تسرد ملفات المرفقات.

- لا توجد خلاصة RSS/Atom أو واجهة JSON: `/rss.xml`، `/feed`، `/atom.xml`، `/sitemap_index.xml` كلها 404. لا يوجد `<link rel="alternate">` للخلاصات في رأس الصفحة. المسار `/rules/detail` يعيد HTTP 400 بدون معاملات صحيحة ولا يظهر أنه واجهة API عامة؛ الصفحة الثابتة `t-mym-8` هي المصدر الكامل.

## الحدود والقيود

- القسم الحالي يحتوي **4 تعاميم فقط** ولا يوجد ترقيم صفحات في الصفحة (لا روابط `/page/N`).
- لا تظهر تواريخ التعاميم على البطاقات؛ التاريخ متاح من ترويسة `Last-Modified` للمرفق أو من نص PDF أو من «تاريخ آخر تعديل» أسفل الصفحة.
- أسماء الملفات المرفقة عامة (`attachment_ar.pdf`) وقيمة `Content-Disposition` لا تحمل العنوان، لذا يجب ربط العنوان بمعرّف `portal.rules/<id>`.
- روابط التحميل لا تحتوي امتداد `.pdf`؛ يلزم الاعتماد على `Content-Type: application/pdf`.
- حجم أحد المرفقات كبير (~9.3MB) وقد يستغرق تنزيله وقتًا أطول من الصفحة.
- TLS يتحقق بنجاح على `taqeem.gov.sa` (لا حاجة إلى `-k`) وCloudflare لا يعترض الطلبات العادية؛ لا تُطلب ترويسات مخصصة.
- `/rules` يعرض قائمة التصنيفات وبطاقة واحدة فقط (اللائحة التنفيذية)؛ يجب استعمال رابط التصنيف `t-mym-8` للحصول على بطاقات التعاميم كاملة.

## أمر الإثبات

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id taqeem --live
```
