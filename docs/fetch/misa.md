# وزارة الاستثمار (`misa`) — جلب التعاميم من صفحة التعاميم الرسمية

## المنهج المختار

**الاستراتيجية:** `html-with-headers` من صفحة التعاميم الرسمية:

- الإنجليزية: <https://misa.gov.sa/circulars/>
- العربية: <https://misa.gov.sa/ar/circulars/>

الصفحة مبنية على WordPress (page ID `3666`، آخر تعديل 2026-09-18) وتُعيد HTML ثابتاً (HTTP 200، ~158KB) يحتوي قسم «المعايير الدولية والعقوبات المالية المتعلقة بتمويل الإرهاب وغسل الأموال» مع بطاقات ملفات (`class="dga-card__title"`) وروابط PDF مباشرة تحت `/app/uploads/`. لا تحتاج JavaScript ولا مفاتيح API، لكن الطلب بدون `User-Agent` متصفح يُرجع `403 Forbidden` (134 بايت)، لذا يجب إرسال ترويسة:

```
User-Agent: Mozilla/5.0
```

يُستخرج كل رابط `<a>` ينتهي بـ `.pdf` داخل قسم الملفات مع عنوانه الظاهر (Circulars/تعاميم، Guide/دليل).

## الأدلة والروابط المكتشفة

- صفحة `/circulars/` تعرض ملفين:
  - <https://misa.gov.sa/app/uploads/2026/01/5198.pdf> — «Circulars» (HTTP 200، `application/pdf`، 213,799 بايت، صفحة واحدة).
  - <https://misa.gov.sa/app/uploads/2026/01/%D8%AF%D9%84%D9%8A%D9%84-%D8%AA%D8%B7%D8%A8%D9%8A%D9%82-%D8%A7%D9%84%D8%A7%D9%84%D8%AA%D8%B2%D8%A7%D9%85-%D8%A8%D8%A7%D9%84%D8%B9%D9%82%D9%88%D8%A8%D8%A7%D8%AA-%D8%A7%D9%84%D9%85%D8%A7%D9%84%D9%8A%D8%A9-%D8%A7%D9%84%D9%85%D8%B3%D8%AA%D9%87%D8%AF%D9%81%D8%A9-%D8%A7%D9%84%D8%A3%D9%85%D9%85%D9%8A%D8%A9-%D9%88%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9-%D8%B0%D8%A7%D8%AA-%D8%A7%D9%84%D8%B5%D9%84%D8%A9-%D8%A8%D8%AC%D8%B1%D9%8A%D9%85%D8%A9-%D8%A7%D9%84%D8%A5%D8%B1%D9%87%D8%A7%D8%A8-%D9%88%D8%AA%D9%85%D9%88%D9%8A%D9%84%D9%87-%D8%AA%D8%AD%D8%AF%D9%8A%D8%AB-%D9%A8-%D9%8A%D9%86%D8%A7%D9%8A%D8%B1_-1.pdf> — «Guide» (HTTP 200، 450,233 بايت، 15 صفحة).
- النسخة العربية `/ar/circulars/` تعرض نفس الملفين بعنوانين «التعاميم» و«دليل».
- WordPress REST يعرض نفس المحتوى: `https://misa.gov.sa/wp-json/wp/v2/pages/3666` (وكذلك `?slug=circulars`)، لكنه يبدأ بـ UTF-8 BOM فيلزم `utf-8-sig` أو إزالة BOM قبل `json.loads`.
- `/media-center/announcements/` يقول «There are no announcements available»، و`/media-center/latest-news/` أخبار عادية بلا تعاميم.
- لا توجد خلاصة RSS/Atom للتعاميم: `https://misa.gov.sa/feed/` لأخبار الموقع فقط، و`https://misa.gov.sa/circulars/feed/` خلاصة تعليقات فارغة (675 بايت).
- `sitemap.xml` (post/page/category) يسرد الصفحات والأخبار فقط ولا يسرد ملفات PDF؛ صفحة التعاميم موجودة في `page-sitemap.xml`.
- `robots.txt` يطلب `Crawl-delay: 30`.
- TLS يتحقق بنجاح (TLS 1.3)، و`www.misa.gov.sa` يفشل في مصافحة TLS؛ استخدم النطاق `misa.gov.sa`.

## القيود

- القسم الرسمي بسيط: ملفا PDF فقط (تعميم مجمّع `5198.pdf` ودليل الإجراءات) بلا أرشيف تعاميم مؤرخ أو ترقيم صفحات أو خلاصة تعاميم.
- إلزامية `User-Agent` متصفح؛ بدونها `403`.
- احترام `Crawl-delay: 30` وعدم الإفراط في الطلبات.
- `5198.pdf` صفحة واحدة (على الأرجح مسح ضوئي/صورة) فلا يُعوّل على استخراج نصه دون OCR.
- لا تُستخدم واجهة `wp-json` مباشرةً في `fetch_urls` لتفادي مشكلة BOM؛ HTML أوضح وأكمل للروابط.

## أمر الإثبات

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id misa --live
```
