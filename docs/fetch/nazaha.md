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
- **TLS**: سلسلة شهادة الموقع ناقصة (`curl: (60) SSL certificate problem: unable to get local issuer certificate`) لكل من `www.nazaha.gov.sa` و`nazaha.gov.sa`. المعالجة المتوافقة: **التحقق الصارم افتراضيًا** — لا `curl -k` صامت لهذا النطاق؛ يتعين تثبيت/تحديث CA موثوق أو تثبيت شهادة النطاق، وأي تجاوز يتطلب استثناءً صريحًا موثقًا عبر `T3MEEM_ALLOW_INSECURE_TLS=1` (يسجل `tls_insecure`) ولا يُعتمد عليه دائمًا. لا توجد ترويسات إلزامية، وممنوع محاكاة متصفح أو تكرار `User-Agent`.

## الامتثال والأرشفة (link-only)
- الجلب يراعي `robots.txt` برمجيًا وفق RFC 9309 (مطابقة UA + longest-match) قبل كل طلب في `common.fetch_page`، مع احترام `Crawl-delay`/فاصل مهذب لكل مضيف، ولا يُطلب `/api/` أبدًا (محظور في robots).
- وكيل الوصف فقط: `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)` — لا `User-Agent: Mozilla/5.0` ولا ترويسات خفية ولا CAPTCHA/login/paywall/WAF bypass؛ GET عام فقط.
- **الأرشفة link-only**: لا تُعاد استضافة أي PDF أو لقطات HTML كاملة أو نصوص مستخرجة منشورًا علنًا دون إذن كتابي صريح من هيئة الرقابة ومكافحة الفساد (نزاهة). أي عنصر مستقبلي يقتصر على البيانات الوصفية (العنوان/التاريخ/النوع) + رابط المصدر الرسمي `https://www.nazaha.gov.sa` مع الإسناد الواضح «هيئة الرقابة ومكافحة الفساد (نزاهة) — nazaha.gov.sa»، دون إيحاء برعاية أو استخدام تجاري. تُعطَّل خطوط تنزيل/إعادة الاستضافة (sync_originals/auto_ingest/uqn_issue) لهذا النطاق.
- **ترقيم `/News?PageNumber=`**: إن أُضيف الجلب الآلي فليكن تدريجيًا (صفحة أو صفحتان لكل دورة) بفاصل زمني مهذب وكاش أطول — لا جلب 30 صفحة في كل دورة، ولا تنزيل PDF/KB الكبيرة في الفحص الدوري.
- **الأذونات**: طلب توضيح/إذن من نزاهة بشأن الأرشفة الآلية وإعادة النشر قبل أي تخزين علني للمحتوى؛ ومراجعة شروط منصة البيانات المفتوحة يدويًا (محجوبة بـWAF) قبل استخدام أي ملف بيانات مفتوحة من open.data.gov.sa.
- **المراجعة الدورية**: مراجعة `/Terms` و`/Privacy` و`/PageDetails/service-level-agreement` وتوثيق أي تحديث، وإعادة التدقيق عند تغيّر robots.txt أو الشروط أو عند إضافة أرشفة/تنزيل فعلي.

## القيود
- لا يوجد قسم تعاميم/لوائح مستقل ولا ملفات PDF أو RSS/Atom أو JSON API؛ المحتوى الرسمي المتاح هو إعلانات/أخبار `/News` (~29 صفحة × 10 بطاقات) وصفحات تنظيمية قليلة تحت `/PageDetails`.
- يفضَّل الجلب التدريجي لصفحات `?PageNumber=0..29` (صفحة أو صفحتان لكل دورة بفاصل مهذب وكاش أطول) لاكتشاف الإعلانات الجديدة بدل جلب 30 صفحة دفعة واحدة؛ الترتيب تنازلي حسب الأحدث.
- بطاقات القائمة تعرض يومًا وشهرًا هجريين بلا سنة؛ السنة الميلادية تُستخرج من صفحة التفصيل أو من تسلسل المعرفات.
- لا تعتمد على `sitemap.xml` كبديل لأنها لا تحتوي روابط التعاميم/الملفات، ولا تستخدم `/api/`.
- لا تُرسل ترويسة `User-Agent` مرتين (مثل وضعها في `headers` العامة وفي `fetch_urls[].headers` معًا)؛ الخادم يرد HTTP 500 عند تكرارها. يُكتفى بترويسة عامة واحدة.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id nazaha --live
```
