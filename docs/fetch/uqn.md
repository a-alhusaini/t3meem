# جريدة أم القرى (uqn) — أعداد الجمعة PDF عبر RSS الرسمية

## الطريقة
التعاميم والبرقيات التعميمية والأوامر الملكية التعميمية والآليات تُنشر في أعداد الجمعة من الجريدة الرسمية. الطريقة الرسمية المباشرة:

1. اقرأ خلاصة RSS الرسمية لأعداد الجريدة: `https://www.uqn.gov.sa/rssFeed/pdf` (آخر 20 عددًا، كل عنصر برابط `https://www.uqn.gov.sa/digital?date=YYYY-MM-DD`).
2. اجلب صفحة العدد `https://portal.uqn.gov.sa/digital?date=YYYY-MM-DD` واستخرج رابط التحميل الرسمي `/pdf-download/<id>` (أو رابط CDN `uploads/pdf/.../ummalqura_pdf-YYYYMMDD-1.pdf`).
3. نزّل ملف PDF الرسمي، مثال العدد 5203 بتاريخ 2026-12-25:
   - صفحة العدد: `https://www.uqn.gov.sa/digital?date=2026-12-25`
   - رابط التحميل: `https://www.uqn.gov.sa/pdf-download/163`
   - النوع: `application/pdf`، الحجم 5,614,982 بايت، يبدأ بـ `%PDF`.
4. لمتابعة القرارات والتعاميم الفردية: خلاصة RSS الرسمية `https://www.uqn.gov.sa/rssFeed/21` (آخر 50 عنصرًا، روابط `/decisions-and-regulations/...`) وصفحة `https://www.uqn.gov.sa/decisions`.

## الأدلة وما اكتُشف
- `rssFeed/pdf`: عناصر مثل «العدد 5203» (`https://www.uqn.gov.sa/digital?date=2026-12-25`).
- صفحة العدد 5203 تضم `pdf-download/163` ورابط CDN:
  `https://www.uqn.gov.sa/cdn/?url=uploads/pdf/2026/12/25/ummalqura_pdf-20261225-1.pdf&ts=122312`
- `rssFeed/21`: عناوين مثل «تعديلات وثيقة دليل تقديم الخدمة الكهربائية» (`https://www.uqn.gov.sa/decisions-and-regulations/rules-and-regulations/4002698`) و«آلية معالجة أوضاع التراخيص السياحية...» (`https://www.uqn.gov.sa/decisions-and-regulations/rules-and-regulations/4002687`).
- خلاصات أخرى: `rssFeed/19` (إعلانات)، `rssFeed/20` (أخبار)، `rssFeed/23` (إنفوجرافيك).
- `robots.txt` يشير إلى `https://www.uqn.gov.sa/sitemap_0.xml`.

## القيود
- معرّف `/pdf-download/<id>` يتغير لكل عدد، لذا يلزم اكتشافه من صفحة `/digital?date=...` أو خلاصة `rssFeed/pdf`.
- `robots.txt` يستثني مؤقتًا `/pdf-download/` من الفهرسة (ديسمبر 2026).
- ملفات PDF كبيرة (نحو 5.6MB) وتحتاج قراءة بصرية للصفحات لاستخراج التعاميم.
- خلاصة `rssFeed/21` تعرض آخر 50 عنصرًا فقط.
- يلزم `User-Agent` عادي، والموقع يحوّل `portal.uqn.gov.sa` إلى `www.uqn.gov.sa`.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id uqn --live
```
