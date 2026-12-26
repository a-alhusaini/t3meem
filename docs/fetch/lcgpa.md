# هيئة المحتوى المحلي والمشتريات الحكومية (lcgpa) — جلب رسمي عبر sitemap.xml مع حدود Mendix/TSPD

## الطريقة الأفضل
الموقع الرسمي <https://lcgpa.gov.sa/> هو تطبيق **Mendix أحادي الصفحة (SPA)** خلف **F5 WAF** مع تحدي JavaScript باسم **TSPD**. لا يوجد قسم تعاميم يُعرض HTML ثابتًا، ولا خلاصة RSS/Atom، ولا JSON API عام قابل للجلب بـ `curl`. أفضل مصدر رسمي مباشر وآليًا هو خريطة الموقع الرسمية:

```text
https://lcgpa.gov.sa/sitemap.xml
```

تُجلب بترويسة `User-Agent` متصفح كاملة (`Chrome/122`) مع `Accept: application/xml,text/xml,*/*;q=0.8` و`Accept-Language: ar,en;q=0.9` (الترويسات مثبتة في `fetch_urls[0].headers`). تعيد HTTP 200 بصيغة `application/xml` وحجم ~10.9KB وفيها **114 عنوان `<loc>`** (57 عربي `ar_SA` و57 إنجليزي `en_US`) تحت `/Link/<lang>/...`.

## الأدلة والمسارات المكتشفة
- `sitemap.xml` يعلن عنه `robots.txt`: `Sitemap: https://lcgpa.gov.sa/sitemap.xml`.
- مسارات الأقسام الرسمية ذات الصلة من الـ sitemap:
  - الأنظمة والتعليمات: <https://lcgpa.gov.sa/Link/ar_SA/Systems___Guidelines>
  - التشريعات: <https://lcgpa.gov.sa/Link/ar_SA/Legislation>
  - السياسات: <https://lcgpa.gov.sa/Link/ar_SA/Policy>
  - الوثائق والنماذج: <https://lcgpa.gov.sa/Link/ar_SA/DocumentAndForms>
  - الدليل الإرشادي: <https://lcgpa.gov.sa/Link/ar_SA/GuidenceManual>
  - القائمة الإلزامية للمنتجات الوطنية: <https://lcgpa.gov.sa/Link/ar_SA/MandatoryListNationalProducts>
  - مصادر القائمة الإلزامية: <https://lcgpa.gov.sa/Link/ar_SA/Factories_National_Sources_of_Mandatory_List_Products>
  - الأخبار والمقالات والإعلام: <https://lcgpa.gov.sa/Link/ar_SA/News_and_Articles> و<https://lcgpa.gov.sa/Link/ar_SA/Media_Center>
  - نسخة إنجليزية: <https://lcgpa.gov.sa/Link/en_US/Systems___Guidelines>
- مسار مرتبط ورد في إعلان رسمي عن نسب الحد الأدنى للقائمة الإلزامية: <https://lcgpa.gov.sa/p/ar_SA/MandatoryListNationalProducts/Documents> (مسار SPA لا يعيد محتوى في HTML).
- كل مسارات `/Link/...` تعيد `301` إلى `/p/<lang>/<page>` ثم إلى `/#/<lang>/<page>`، وتعيد نفس هيكل Mendix SPA (~20KB) مع سكربتات TSPD بدون أي روابط تعاميم أو PDF في المصدر.
- المسارات الداخلية `/mxclientsystem/mxui/mxui.js` و`/xas/` و`/filetransfer/` تعيد صفحة `Request Rejected` (HTTP 200 بحجم ~244 بايت) لـ `curl`؛ ومحتوى التعاميم/اللوائح يُحمَّل من واجهة Mendix الداخلية `/xas/` بعد حل تحدي TSPD.
- تحدي F5 TSPD يُحقن في صفحات HTML عبر `/TSPD/?type=18` و`/TSPD/<token>?type=17` و`/TSPD/?type=20` ويستخدم كوكيز `TSPD_101` و`TSPD_101_DID`.
- `robots.txt` يمنع `/api/` و`/mxapi/` و`/login`. لا توجد خلاصة RSS/Atom ولا واجهة JSON API عامة مكتشفة.
- منصة التدريب الرسمية <https://lcgpa.futurex.sa/mod/folder/view.php?id=1096> (Moodle) تستضيف مكتبة PDFs للقائمة الإلزامية واللوائح وآليات المحتوى المحلي، لكنها خلف Cloudflare (HTTP 403 لـ `curl`) وليست قائمة تعاميم دورية.

## القيود
1. **F5 WAF**: الطلبات بلا `User-Agent` متصفح كامل (بما فيها `curl` الافتراضي و`HEAD`) تُرفض بصفحة `Request Rejected` (HTTP 200، ~244 بايت). تكرار الطلبات السريع يحجب عنوان الشبكة مؤقتًا (~10 دقائق في الفحص).
2. **Mendix SPA + TSPD**: HTML الثابت لصفحات `/p/` و`/Link/` لا يحتوي التعاميم أو ملفات PDF (رابط HTML واحد فقط)، لذا لا يكفي للحصد. المحتوى التفصيلي يتطلب تنفيذ JavaScript (تحدي TSPD ثم واجهة `/xas/`) عبر متصفح فعلي مثل Playwright/Chromium أو جلسة بكوكيز TSPD سارية.
3. **sitemap فقط**: خريطة الموقع تعطي مسارات الأقسام الرسمية (57 عربي + 57 إنجليزي) ولا تتضمن روابط التعاميم التفصيلية، ولا يوجد RSS/Atom أو JSON API.
4. **TLS**: الشهادة صحيحة ولا حاجة إلى `-k`/`insecure_fallback`؛ المشكلة WAF/JavaScript وليست TLS.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id lcgpa --live
```
