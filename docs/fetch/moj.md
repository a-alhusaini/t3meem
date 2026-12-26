# وزارة العدل (moj) — جلب التعاميم من بوابة التعاميم الرسمية

## الطريقة الأفضل
رابط القائمة الرسمي هو بوابة التعاميم على المنفذ 444:

<https://www.moj.gov.sa:444/>

وهو المحتوى الذي يعرضه الإطار (iframe) داخل الصفحة الرسمية `https://www.moj.gov.sa/TameemPortal/Pages/default.aspx` (المذكورة في قائمة «الأنظمة و التعاميم» بالصفحة الرئيسية). يعيد الطلب `GET` عادي HTTP 200 بصفحة HTML ثابتة (~985KB، 339 صفًا) دون JavaScript ودون ترويسات خاصة (يعمل حتى بدون `User-Agent`)، وتحقّق TLS ينجح دون `-k`.

الجدول يحمل `id="datatable_responsive"` وكل صف يحتوي:

- `Label_TameemNo` — رقم التعميم (مثال: `13/ت/9244`)
- `Label_Hdate` — تاريخ التعميم هجري بصيغة أم القرى `YYYY/MM/DD` (مثال: `1445/10/13`)
- `Label_SubjectText` — موضوع التعميم
- `Label_Text` — نص مختصر مع `...`
- `Label_TameemID` — الرقم التسلسلي (من `25921` إلى `38726`)
- زر «عرض» يستدعي `WebForm_DoPostBackWithOptions` نحو
  `https://www.moj.gov.sa:444/TameemList.aspx?id=<الرقم التسلسلي>`
  (الطلب المباشر `GET` لهذا العنوان يعيد نفس جدول القائمة، لأن التفاصيل تعتمد على ASP.NET WebForms postback).

## الأدلة والروابط المكتشفة
- الصفحة الرئيسية `https://www.moj.gov.sa/ar/` (تحوّل إلى `/ar/Pages/default.aspx`، ~196KB) تحتوي على رابط «التعاميم»:
  `https://www.moj.gov.sa/TameemPortal/Pages/default.aspx` — وهي صفحة SharePoint (~15KB) لا تحتوي إلا على
  `<iframe id="TameemPortalIframe" src="https://www.moj.gov.sa:444/">`.
- الصفحة `https://www.moj.gov.sa:444/` أعادت **339 صفًا/تعميمًا** بعنوان «التعاميم»، مرتبة من الأقدم (`25921`) إلى الأحدث (`38726`). أمثلة على أحدث الصفوف:
  - `13/ت/9244` — `1445/10/13` — تنظيم — <https://www.moj.gov.sa:444/TameemList.aspx?id=38726>
  - `13/ت/9126` — `1445/03/04` — المحاكم — <https://www.moj.gov.sa:444/TameemList.aspx?id=38605>
  - `13/ت/9089` — `1445/01/13` — تنظيم — <https://www.moj.gov.sa:444/TameemList.aspx?id=38568>
  - `13/ت/9081` — `1445/01/01` — تنظيم — <https://www.moj.gov.sa:444/TameemList.aspx?id=38559>
  - `13/ت/9057` — `1444/11/24` — تنظيم تقارير طبية — <https://www.moj.gov.sa:444/TameemList.aspx?id=38535>
- `https://www.moj.gov.sa/robots.txt` يشير إلى `https://www.moj.gov.sa/sitemap.xml` ← `sitemap0.xml` (432 عنوانًا) ويسرد صفحة `TameemPortal` فقط دون أي تعاميم.
- صفحة الإعلانات `https://www.moj.gov.sa/ar/MediaCenter/Announcements/Pages/default.aspx` أعادت 200 (~181KB) ولا تحتوي تعاميم (15 ذكر «إعلان» فقط).
- لا توجد خلاصة RSS/Atom ولا واجهة JSON/API ظاهرة في HTML، والترقيم كله يتم في المتصفح عبر DataTables (`?page` غير مستخدم).

## القيود
- المنفذ **444** غير قياسي وهو مطلوب؛ العنوان القياسي `:443` لا يقدّم جدول التعاميم.
- الصفحة كبيرة (~1MB) وتعرض جميع الصفوف الـ339 دفعة واحدة؛ الأفضل طلب واحد مع تخزين مؤقت وفلترة من آخر الصفوف (الأحدث) للكشف التدريجي.
- القائمة تعرض نصًا مختصرًا فقط؛ النص الكامل والمرفقات تظهر عبر postback الخاص بـ WebForms (يتطلب `__VIEWSTATE`/`__EVENTVALIDATION` أو متصفحًا آليًا)، لذلك الطلب المباشر `TameemList.aspx?id=` يعيد القائمة نفسها.
- التواريخ هجرية (أم القرى) بصيغة `YYYY/MM/DD`.
- TLS يعمل دون `-k` ولا توجد ترويسات إلزامية.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id moj --live
```
