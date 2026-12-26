# الهيئة السعودية للمدن الصناعية ومناطق التقنية (modon) — جلب من الموقع الرسمي

## الطريقة الأفضل
استخدام خلاصة **RSS الرسمية** المنشورة على النطاق الرسمي نفسه:

- العربية (الأساسية): <https://www.modon.gov.sa/ar-SA/api/Rss/RSSNews?language=ar-SA>
- الإنجليزية (بديلة): <https://www.modon.gov.sa/en/api/Rss/RSSNews?language=en>

الخلاصة تعيد HTTP 200 بنوع `application/xml; charset=utf-8` وبصيغة RSS 2.0، وتحتوي على كل أخبار/إعلانات «مدن» المنشورة (105 عناصر عربية حتى 2026-11-15، و101 عنصر إنجليزي). لا تحتاج أي ترويسات خاصة أو مفتاح API. هذا هو الخيار الرسمي المباشر الأفضل لأن صفحات الموقع الجديد (Next.js) لا تعرض قائمة الأخبار في HTML، ولعدم وجود قسم مخصص للتعاميم.

> ملاحظة TLS: شهادة `*.modon.gov.sa` تُرسل دون الشهادة الوسيطة (DigiCert Global G2)، لذلك يفشل التحقق العادي (`curl` يعيد خطأ 60). الطلب ينجح مع `curl -k`، و`common.py` في المستخرجات يتكفّل بإعادة المحاولة مع `insecure_fallback` تلقائيًا. لا توجد حاجة لأي `User-Agent` أو `Accept` خاص.

## الأدلة والاكتشاف
- الصفحة الرئيسية <https://www.modon.gov.sa/>: HTTP 200 (~287KB)، قائمة تنقل تشير إلى «المركز الإعلامي ← الأخبار» على `/News`.
- `robots.txt` يعلن sitemap الرسمي: <https://www.modon.gov.sa/sitemap.xml> (503KB، 999 رابطًا) ويشمل `/News`، `/News/News1` … `/News/News101`، `/RSS-News`، `/Organization-and-Executive-Regulations`، `/Reports`. لا يوجد أي مسار لتعاميم/إعلانات/لوائح دورية.
- صفحة <https://www.modon.gov.sa/RSS-News> (و`/ar-SA/RSS-News`) هي قوقعة HTML (~102KB) تعرض رابط الخلاصة فقط؛ كود JavaScript الخاص بها يبني المسار `/api/Rss/RSSNews?language=<locale>` مع بادئة اللغة.
- المسار الفعّال: `https://www.modon.gov.sa/ar-SA/api/Rss/RSSNews?language=ar-SA` يعيد RSS 2.0 (~452KB، 105 `<item>`). بدون بادئة اللغة `/api/Rss/RSSNews` يعيد 404، و`/api/rss/RSSNews` بحروف صغيرة يعيد 500 (`Failed to generate RSS feed.`).
- بنية الخلاصة: `<rss><channel><title>أخبار الموقع</title><language>ar-SA</language><item>` وكل عنصر يحتوي:
  - `<title>` عنوان الخبر/الإعلان
  - `<link>` رابط الخبر على الموقع مثل `https://www.modon.gov.sa/ar-SA/News/News0226`
  - `<description>` وصف الخبر بصيغة CDATA/HTML
  - `<pubDate>` تاريخ النشر بصيغة RFC 822 (أحدث عنصر: `Sun, 15 Nov 2026 12:34:03 GMT`، وأقدم عنصر: `Tue, 09 Jun 2026 16:21:04 GMT`)
  - `<enclosure>` رابط صورة الخبر
- عيّنة روابط مكتشفة من الخلاصة:
  - <https://www.modon.gov.sa/ar-SA/News/News0226> — «"مدن" تحصد جائزة محافظة المجمعة لريادة الأعمال في نسختها الخامسة عن مسار التمكين» (2026-11-15)
  - <https://www.modon.gov.sa/ar-SA/News/News0326> — «سمو وزير الطاقة وزير الصناعة والثروة المعدنية يفتتح أعمال مؤتمر البترول العالمي الخامس والعشرين في الرياض» (2026-11-15)
  - <https://www.modon.gov.sa/ar-SA/News/News0426> — «وزارة الطاقة توقّع مذكرة تفاهم مع الهيئة السعودية للمدن الصناعية ومناطق التقنية…» (2026-11-15)
  - <https://www.modon.gov.sa/ar-SA/News/News0126> — «"مدن" تستقطب استثمارات بـ 3 مليارات ريال…» (2026-11-09)
  - <https://www.modon.gov.sa/ar-SA/News/News59> — «"مدن" تكرم الفائزين في جائزة "المسكن المثالي" في المدن الصناعية» (2026-06-10)
  - <https://www.modon.gov.sa/ar-SA/News/News100> — «"مدن" تحتضن 610 مبان ومجمعات سكنية…» (2026-06-09)
- صفحة قائمة الأخبار <https://www.modon.gov.sa/ar-SA/News> (HTTP 200، ~82KB) قوقعة Next.js بلا عناصر أخبار في HTML؛ تعتمد على JavaScript وGraphQL داخلي عبر `/api/proxy` (`/graphql/search`). استدعاء `/api/proxy` عبر POST أعاد صفحة WAF «Request Rejected»، واستدعاء `/sitecore/api/graph/edge` المباشر أعاد 400 Bad Request، لذا لا يُعتمد عليهما.
- قسم «التنظيم واللائحة التنفيذية» (<https://www.modon.gov.sa/ar-SA/Organization-and-Executive-Regulations>) لا يحتوي سوى وثيقتي PDF (تنظيم الهيئة واللائحة الداخلية) وليس به تعاميم دورية؛ لا توجد خلاصة RSS/Atom أخرى ولا sitemap للتعاميم.

## القيود
- لا يوجد قسم مخصص للتعاميم في موقع مدن؛ التعاميم/الإعلانات تُنشر ضمن قسم الأخبار، لذا تُحصد من الخلاصة ثم تُصفّى العناوين/الأوصاف بالكلمات الدلالية (تعميم، إعلان، ضوابط، لائحة، اشتراطات…).
- الخلاصة تعيد أحدث 105 عناصر عربية فقط بلا ترقيم صفحات، وقد لا تشمل الأرشيف القديم بالكامل (sitemap يذكر عناوين حتى `News101`).
- يجب إبقاء بادئة اللغة في مسار الخلاصة (`/ar-SA/api/Rss/RSSNews?language=ar-SA` أو `/en/api/Rss/RSSNews?language=en`)؛ حذف البادئة يعيد 404.
- يلزم التعامل مع نقص سلسلة TLS عبر `-k`/`insecure_fallback`؛ لا توجد ترويسات مطلوبة.
- استدعاءات `/api/proxy` الداخلية قد تُرفض بواسطة WAF، والاعتماد على خلاصة RSS الرسمية أسلم وأثبت.

## آخر إثبات حي
تم التحقق الحي بتاريخ 2026-12-26 عبر `verify_site_profile.py --live` (exit 0): خلاصة RSS العربية أعادت HTTP 200 بحجم ~452KB و105 عناصر/روابط، والخلاصة الإنجليزية أعادت HTTP 200 بحجم ~331KB و101 عنصر.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id modon --live
```
