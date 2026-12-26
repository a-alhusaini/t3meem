# هيئة الرقابة ومكافحة الفساد (نزاهة) (`nazaha`) — جلب الإعلانات والأنظمة من HTML الرسمي

## الطريقة الأفضل
الموقع الرسمي الجديد `https://www.nazaha.gov.sa/` (ASP.NET Core) **لا يحتوي قسم تعاميم منفصل** ولا واجهة JSON/RSS ولا ملفات PDF للتعاميم. أفضل طريقة رسمية متاحة:

1. **صفحة الأخبار/الإعلانات** <https://www.nazaha.gov.sa/News> — HTML ثابت (HTTP 200) يعرض 10 بطاقات `dga-news-card` في كل صفحة، مع:
   - رابط الخبر `/News/<slug>` داخل `h3.dga-news-card__title a` و`a.dga-news-card__media`.
   - التاريخ الهجري في `p.dga-news-card__date` (اليوم + اسم الشهر بلا سنة، مثل `02 جمادى الآخرة`).
   - ترقيم الصفحات عبر `?PageNumber=N`: الصفحة الأولى `/News` (أو `?PageNumber=0`) ثم `?PageNumber=1` … `?PageNumber=29`.
2. **صفحتا الأنظمة/القواعد** <https://www.nazaha.gov.sa/PageDetails/rules> («قواعد السلوك الوظيفي») و<https://www.nazaha.gov.sa/PageDetails/financial-settlement-rules> («قواعد إجراء التسويات المالية») — نص HTML ثابت لكل منهما.

## الأدلة والروابط المكتشفة
- `/News` أعاد HTTP 200 بحجم ~82KB و63 رابطًا، منها 10 بطاقات أخبار وروابط ترقيم 1..29. أمثلة روابط:
  - <https://www.nazaha.gov.sa/News/new-8636> — شاركت المملكة ممثلة بهيئة الرقابة ومكافحة الفساد بوفد يرأسه المعالي في منتدى دوشنبه الدولي الثاني…
  - <https://www.nazaha.gov.sa/News/news-8626> — رئيس «نزاهة» ينوّه بمضامين الخطاب الملكي أمام مجلس الشورى
  - <https://www.nazaha.gov.sa/News/president-of-the-oversight-and-anti-corruption-authority-2>
  - <https://www.nazaha.gov.sa/News/saudi-arabia-kazakhstan-sign-mou-on-preventing-corruption>
  - آخر صفحة (`?PageNumber=29`) تعرض عناصر أقدم مثل <https://www.nazaha.gov.sa/News/news-1008> و<https://www.nazaha.gov.sa/News/news-1009>.
- صفحة التفصيل <https://www.nazaha.gov.sa/News/new-8636> أعادت HTTP 200 (~83KB) وتحتوي التاريخ الميلادي في سطر «تاريخ آخر تحديث لمحتوى الصفحة: 2026/11/12 15:43:01».
- `/PageDetails/rules` أعادت HTTP 200 (~59KB) و`/PageDetails/financial-settlement-rules` أعادت HTTP 200 (~64KB) بنصوص تنظيمية ثابتة.
- `robots.txt`:
  ```
  User-agent: *
  Allow: /
  Disallow: /api/
  Sitemap: https://www.nazaha.gov.sa/sitemap.xml
  ```
- `sitemap.xml` أعاد HTTP 200 (~149KB) وفيه 283 عنوانًا لصفحات `/PageDetails/...` وأخبار `/News/...` فقط، ولا يسرد أي تعاميم أو ملفات PDF.
- **لا توجد خلاصة RSS/Atom ولا API عام**: المسارات `/rss` و`/feed` و`/News/rss` و`/api/news` و`/api/PageDetails/rules` و`/Circulars` و`/Regulations` و`/Decisions` و`/MediaCenter` و`/RulesRegulations` كلها **404**، و`/api/` محظور في `robots.txt`.
- **TLS**: الشهادة لا تُتحقق مع مخزن النظام (`curl: (60) SSL certificate problem: unable to get local issuer certificate`) لكل من `www.nazaha.gov.sa` و`nazaha.gov.sa`؛ يعمل `curl -k`، و`common.fetch_page` في سكربتات المشروع يستخدم fallback TLS غير متحقق تلقائيًا. لا توجد ترويسات إلزامية غير `User-Agent: Mozilla/5.0`.

## القيود
- لا يوجد قسم تعاميم/لوائح مستقل ولا ملفات PDF أو RSS/Atom أو JSON API؛ المحتوى الرسمي المتاح هو إعلانات/أخبار `/News` (~29 صفحة × 10 بطاقات) وصفحات تنظيمية قليلة تحت `/PageDetails`.
- يجب جلب جميع صفحات `?PageNumber=0..29` لاكتشاف الإعلانات الجديدة؛ الترتيب تنازلي حسب الأحدث.
- بطاقات القائمة تعرض يومًا وشهرًا هجريين بلا سنة؛ السنة الميلادية تُستخرج من صفحة التفصيل أو من تسلسل المعرفات.
- لا تعتمد على `sitemap.xml` كبديل لأنها لا تحتوي روابط التعاميم/الملفات، ولا تستخدم `/api/`.
- لا تُرسل ترويسة `User-Agent` مرتين (مثل وضعها في `headers` العامة وفي `fetch_urls[].headers` معًا)؛ الخادم يرد HTTP 500 عند تكرارها. يُكتفى بترويسة عامة واحدة.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id nazaha --live
```
