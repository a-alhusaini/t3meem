# وزارة المالية (`mof`) — طريقة الحصد الرسمية

## الطريقة المعتمدة
- **الاستراتيجية:** `html-listing` (HTML رسمي مباشر، بدون ترويسات خاصة).
- **الرابط الرسمي:** <https://www.mof.gov.sa/ar/announcements-and-circulars>
- **الترقيم:** الصفحة تعرض 429 نتيجة على 27 صفحة (16 بطاقة لكل صفحة). الترقيم يتم من الخادم عبر:
  `https://www.mof.gov.sa/ar/announcements-and-circulars?page_number_d6352673-e973-9779-9b3a-aab003ab87d9=N` (حيث `N=1..27`).
- لا حاجة إلى ترويسات UA/Referer خاصة ولا إلى متصفح أو TLS خاص؛ الصفحة تُخدم `HTTP 200 text/html;charset=UTF-8` حتى بـ `curl` بدون ترويسة UA. حجمها ~448KB وتتضمن بطاقات HTML ثابتة (العنوان `h3.general-card-title`، التاريخ `p[data-lfr-editable-id="general-card-date"]` بصيغة `YYYY/MM/DD`، والرابط `a[href*="/w/"]`).

## الأدلة المكتشفة
- الصفحة 1: «عرض 1 - 16 من 429 نتائج» وفيها 16 بطاقة؛ الصفحة 2: «عرض 17 - 32 من 429»؛ الصفحة 27: «عرض 417 - 429 من 429».
- روابط تفصيلية نموذجية:
  - <https://www.mof.gov.sa/w/saudi-ministry-of-finance-announces-intent-to-lease-a-site-for-business-that-serves-tea-and-light-snacks>
  - <https://www.mof.gov.sa/w/saudi-ministry-of-finance-extends-deadline-for-submitting-bids-to-lease-mini-market-location>
  - تعميم ظهر في القائمة: «تعميم بشأن إجراءات التعامل مع الشيكات القديمة والشيكات المفقودة» (2015/12/27) — <https://www.mof.gov.sa/w/%D8%AA%D8%B9%D9%85%D9%8A%D9%85-%D8%A8%D8%B4%D8%A3%D9%86-%D8%A5%D8%AC%D8%B1%D8%A7%D8%A1%D8%A7%D8%AA-%D8%A7%D9%84%D8%AA%D8%B9%D8%A7%D9%85%D9%84-%D9%85%D8%B9-%D8%A7%D9%84%D8%B4%D9%8A%D9%83%D8%A7%D8%AA-%D8%A7%D9%84%D9%82%D8%AF%D9%8A%D9%85%D8%A9-%D9%88%D8%A7>
- صفحة رسمية بديلة لتعاميم نظام المنافسات والمشتريات الحكومية: <https://www.mof.gov.sa/ar/new-tenders-procurement-low/orders-decisions-circulars> وتحتوي رابط أرشيف RAR واحد: `/documents/d/group-328541/govtendandproclow-24-rar` («الأوامر والقرارات والتعاميم المرتبطة بنظام المنافسات والمشتريات الحكومية»).
- صفحة الأنظمة واللوائح <https://www.mof.gov.sa/ar/rules-and-regulation> تعرض مجلدات مكتبة المستندات (قرارات، مراسيم، تعليمات، تشريعات، تقارير، القواعد والإجراءات، الأنظمة، الأدلة) مع ملفات PDF، مثل «تعليمات تنفيذ الميزانية العامة للدولة للعام 2026م.pdf».
- خلاصات RSS/Atom: `rss.xml` و`rss` و`feed` تعيد 404.
- sitemap: `https://www.mof.gov.sa/sitemap.xml` فهرس بـ320 خريطة فرعية، وعند جلب أي خريطة فرعية تعيد `200` بجسم فارغ (0 بايت)، لذا غير مفيدة.
- JSON/API: `/api/jsonws` متاح (Liferay) لكن لم تُعثر على واجهة JSON عامة لقائمة الإعلانات/التعاميم؛ `/o/headless-delivery/v1.0/` و`/o/headless-object/v1.0/` تعيد 404.

## القيود
- معظم عناصر صفحة الإعلانات والتعاميم هي إعلانات تأجير/رجيع/مناقصات وليست تعاميم تنظيمية؛ يجب تصفية العناوين (تعميم/قرار/آلية/ضوابط/قواعد) واستبعاد الإعلانات العامة.
- الترقيم يعتمد على معرّف Liferay Collection ID `d6352673-e973-9779-9b3a-aab003ab87d9`؛ إن تغيّر القالب قد يتغيّر المعرّف. عدد الصفحات الحالي 27 (16 لكل صفحة) وقد يزيد.
- القائمة لا تحتوي PDF مباشرة؛ الملفات المرفقة تكون داخل صفحات `/w/` أو صفحات الأنظمة واللوائح. بعض الروابط مشفّرة أو تحمل محارف خفية/مسافات.
- التعاميم المالية المنشورة في أم القرى تُحصد من أم القرى ولا تظهر بالضرورة في هذه الصفحة.

## أمر الإثبات
```sh
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id mof --live
```

نتيجة التحقق الحي (2026-12-26): `[OK ] mof (وزارة المالية) | http=200 bytes=448296 candidates=2 kw=21` و`EXIT=0`.
