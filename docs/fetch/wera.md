# wera — هيئة تنظيم المياه والكهرباء (SERA)

## الامتثال (audited 2026-12-26 — verdict: conditional)

- **Link-only**: الأرشيف بيانات وصفية + رابط المصدر الرسمي (`sera.gov.sa`) مع إسناد
  «الهيئة السعودية لتنظيم الكهرباء (سيرا)». لا تُعاد استضافة ملفات PDF ولا لقطات HTML
  كاملة من sera.gov.sa علنًا دون موافقة خطية مسبقة من إدارة البوابة (سياسة الاستخدام
  تحصر النسخ/التحميل/التوزيع/العرض العلني أو التجاري بذلك، آخر تعديل 2025-04-08).
  أي تنزيل `.ashx` للتأكد من وجود الملف فقط يُحظر ضمن التشغيل الآلي؛ يُكتفى بعدّ
  روابط `FileLink` من JSON.
- **وتيرة منخفضة**: 3 طلبات GET فقط لكل دورة فحص (Rule Item / Guideline Item /
  News Item)، معالجة متسلسلة، كاش 900 ثانية، `retries=1`، timeout 20–30 ثانية.
  واجهة Sitecore SSC **غير موثقة كـAPI عام** واستخدامها مقصور على القراءة لأغراض
  الفهرسة فقط؛ تُراقب تغيّرات `sc_apikey` أو الواجهة ويُستخرج المفتاح من
  `main.<hash>.js` عند الحاجة دون زيادته أو إساءة استخدامه.
- **الشبكة**: `robots.txt` يُفحص برمجيًا وفق RFC 9309 (longest-match) داخل
  `common.fetch_page` مع احترام أي Crawl-delay مستقبلي، والوكيل الوصفي
  `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)` بدل تزييف متصفح،
  وTLS متحقق عادي (`insecure_fallback=-k` معطّل/صريح فقط). لا تجاوز لـWAF/CAPTCHA
  ولا تسجيل دخول.
- **الدوري**: مراجعة سياسة الاستخدام وسياسة الوصول وسياسة البيانات المفتوحة دوريًا
  لرصد أي شرط جديد يمنع الحصد الآلي أو يغيّر ترخيص إعادة الاستخدام. التحقق من
  الروابط عبر `sitemap.xml` الرسمي والصفحات الرسمية.

## الطريقة المفضّلة (json-api)

الموقع الرسمي `https://www.sera.gov.sa/ar/` مبني بـ Sitecore JSS. صفحات الأقسام مثل
`/ar/systems-and-regulations/systems-and-regulations` و
`/ar/systems-and-regulations/rules-guidelines-and-organizational-frameworks`
تعيد HTML من الخادم لكن قوائمها فارغة (`اجمالي عدد النتائج : 0`) لأن مكوّنات
`RulesListing`/`GuidelinesListing` في `main.b4e44339.js` تجلب المحتوى عبر واجهة
JSON الرسمية:

`GET https://www.sera.gov.sa/sitecore/api/ssc/aggregate/content/Items`

المعاملات المستخدمة (مفتاح `sc_apikey` عام ومضمّن في ملف JS الرسمي):

```
sc_apikey=2E30A104-B0E2-4337-94A2-0143D02F6B7A
language=ar
$expand=FieldValues
$filter=TemplateName eq 'Rule Item'        # الأنظمة واللوائح (8)
$filter=TemplateName eq 'Guideline Item'   # القواعد والأدلة والأطر (23)
$filter=TemplateName eq 'News Item'        # أخبار/إعلانات المركز الإعلامي (67)
$orderby=FieldValues/PublishDate desc
```

الاستجابة `application/json` بنمط OData (`@odata.context` + `value[]`) ولا تحتاج
إلى `User-Agent` متصفح أو ملفات تعريف ارتباط أو `-k` (TLS صالح عادي). بدون
`sc_apikey` تعيد HTTP 400.

## الأدلة والروابط المكتشفة

- `sitemap.xml` الرسمي (166 رابطًا ar/en، معلن في `robots.txt`) يشمل قسمي
  الأنظمة/اللوائح والأدلة والمركز الإعلامي فقط، ولا يوجد فيه أي مسار
  `circulars`/`تعاميم`.
- `/rss`, `/ar/rss`, `/sitemap_index.xml` تعيد صفحة `Page not found`.
- لا توجد قوالب باسم Circular/Announcement؛ استعلامات `TemplateName eq 'Circular Item'`
  و`'Announcement Item'` و`'Circular'` تعيد `value: []`.
- أمثلة ملفات PDF من `FieldValues.FileLink` (تُبنى على `https://www.sera.gov.sa`):
  - أحدث Rule Item: «لائحة الطاقة المتجددة للاستهلاك الذاتي» (`20261104T122400Z`) — `-/media/e1f0fefa39cb416da93e242053fe8137.ashx`
  - «لائحة ضبط مخالفات أحكام نظام الكهرباء والفصل فيها» — `-/media/702975b14f3c48ac846214944b2785b5.ashx`
  - أحدث Guideline Item: «دليل تقديم خدمة تبريد المناطق» (`20261104T100000Z`) — `-/media/b9388de57065490191c0a6d673a08e8f.ashx`
  - «قواعد ومعايير جودة الطاقة الكهربائية» — `-/media/0275b1e5066d464db88aacec997c739b.ashx`
- اختبار `Range: bytes=0-500` لأحدث ملف PDF أعاد HTTP 206 و`application/pdf` وبداية `%PDF-1.7`.

## الحقول المهمة

`value[].{Name, Path, Language, TemplateName, Created, Updated, Id, ParentId, Url, FieldValues}`
وحقول `FieldValues`: `Title`, `PublishDate` (بصيغة `YYYYMMDDThhmmssZ`)،
`ShortDescription`, `FileLink` (XML يحتوي `src="-/media/<hash>.ashx"`)،
`FileLinkText`, `TargetedAudience`، و`GuidelineType`/`Type`.

## القيود

- لا يوجد قسم «تعاميم» منفصل؛ يجب حصد الأنظمة واللوائح والأدلة (وأخبار/إعلانات
  المركز الإعلامي عند الحاجة) ثم تصفية ما يخص الهيئة.
- HTML الأقسام لا يسرد العناصر دون تنفيذ JavaScript، لذلك الواجهة هي المصدر
  المباشر الصحيح.
- `sc_apikey` عام وقد يتغير عند إعادة نشر الموقع (يُستخرج من
  `/dist/wera/static/js/main.<hash>.js`).
- لا توجد خلاصة RSS/Atom، و`sitemap.xml` لا يفصّل الوثائق أو ملفات PDF.

## أمر الإثبات

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id wera --live
```
