# الهيئة السعودية لتنظيم الكهرباء (sera) — جلب الأنظمة واللوائح والإعلانات عبر واجهة JSON الرسمية

## الطريقة المفضّلة (json-api)

الموقع الرسمي <https://www.sera.gov.sa/> مبني بـ Sitecore JSS. صفحات الأقسام مثل
`/ar/systems-and-regulations/systems-and-regulations` و
`/ar/systems-and-regulations/rules-guidelines-and-organizational-frameworks` و
`/ar/media-center/news` تعيد HTML من الخادم (HTTP 200) لكن القوائم فارغة أو لا تسرد العناصر،
لأن مكوّنات الواجهة في `/dist/wera/static/js/main.b4e44339.js` تجلب المحتوى عبر واجهة JSON الرسمية:

`GET https://www.sera.gov.sa/sitecore/api/ssc/aggregate/content/Items`

المعاملات المستخدمة (مفتاح `sc_apikey` عام ومضمّن في ملف JS الرسمي):

```
sc_apikey=2E30A104-B0E2-4337-94A2-0143D02F6B7A
language=ar
$expand=FieldValues
$filter=TemplateName eq 'Rule Item'        # الأنظمة واللوائح (8)
$filter=TemplateName eq 'Guideline Item'   # القواعد والأدلة والأطر التنظيمية (23)
$filter=TemplateName eq 'News Item'        # أخبار/إعلانات المركز الإعلامي (67)
$filter=TemplateName eq 'Standard Item'    # الأكواد والمعايير (5، اختياري)
$orderby=FieldValues/PublishDate desc
```

الاستجابة `application/json` بنمط OData (`@odata.context` + `value[]`)، ولا تحتاج إلى
`User-Agent` متصفح أو ملفات تعريف ارتباط أو `-k` (TLS صالح عادي). بدون `sc_apikey` تعيد HTTP 400.

مثال أمر مباشر:

```bash
curl -sS --compressed 'https://www.sera.gov.sa/sitecore/api/ssc/aggregate/content/Items?sc_apikey=2E30A104-B0E2-4337-94A2-0143D02F6B7A&language=ar&$filter=TemplateName%20eq%20%27Rule%20Item%27&$orderby=FieldValues/PublishDate%20desc&$expand=FieldValues'
```

## الأدلة والروابط المكتشفة

- `robots.txt` يسمح بالكل ويعلن `https://www.sera.gov.sa/sitemap.xml` (166 رابطًا ar/en).
  الـ sitemap يشمل `/ar/systems-and-regulations/systems-and-regulations` و
  `/rules-guidelines-and-organizational-frameworks` و`/codes-and-standards` و
  `/electric-tariff` و`/forms` و`/ar/media-center/news` فقط، ولا يوجد فيه أي مسار
  `circulars`/`تعاميم` أو ملفات PDF.
- `/rss`, `/ar/rss`, `/sitemap_index.xml` تعيد صفحة `Page not found`؛ لا توجد خلاصة RSS/Atom.
- لا توجد قوالب باسم Circular/Announcement/Decision: استعلامات
  `TemplateName eq 'Circular Item'` و`'Announcement Item'` و`'Decision Item'`
  و`contains(FieldValues/Title,'تعميم')` تعيد جميعها `value: []`.
- أمثلة ملفات PDF مستخرجة من `FieldValues.FileLink` (تُبنى على `https://www.sera.gov.sa`):
  - أحدث Rule Item: «لائحة الطاقة المتجددة للاستهلاك الذاتي» (`20261104T122400Z`) — `-/media/e1f0fefa39cb416da93e242053fe8137.ashx` (بحجم 6,066,724 بايت و`application/pdf`).
  - «لائحة ضبط مخالفات أحكام نظام الكهرباء والفصل فيها» — `-/media/702975b14f3c48ac846214944b2785b5.ashx`.
  - أحدث Guideline Item: «دليل تقديم خدمة تبريد المناطق» (`20261104T100000Z`) — `-/media/b9388de57065490191c0a6d673a08e8f.ashx`.
  - «قواعد ومعايير جودة الطاقة الكهربائية» (`20261006T074800Z`) — `-/media/0275b1e5066d464db88aacec997c739b.ashx`.
- ملفات PDF تعمل مع `Range` (HTTP 206) و`accept-ranges: bytes`.
- أحدث News Item: «الهيئة السعودية لتنظيم الكهرباء "سيرا" تشارك في المؤتمر السعودي للشبكات الذكية 2026» (`20261214T094400Z`)، ثم «الهيئة تصدر دليل تقديم خدمة تبريد المناطق…» (`20261114T142300Z`).

## الحقول المهمة

`value[].{Name, Path, Language, TemplateName, Created, Updated, Id, ParentId, Url, FieldValues}`
وحقول `FieldValues`: `Title`, `PublishDate` (بصيغة `YYYYMMDDThhmmssZ`)،
`ShortDescription`, `FileLink` (XML يحتوي `src="-/media/<hash>.ashx"` عند استخراجه بـ regex)،
`FileLinkText`, `TargetedAudience`، و`GuidelineType`/`Type`، وللـ News:
`FullDescription` و`ListBrief` و`Image__Url`.

## القيود

- لا يوجد قسم «تعاميم» منفصل؛ يجب حصد الأنظمة واللوائح والأدلة (وأخبار/إعلانات المركز
  الإعلامي والأكواد والمعايير عند الحاجة) ثم تصفية ما يخص الهيئة. قالب `Decision Item` موجود
  في كود الواجهة لكنه فارغ حاليًا.
- HTML الأقسام لا يسرد العناصر دون تنفيذ JavaScript، لذلك واجهة `aggregate/content/Items`
  هي المصدر المباشر الصحيح.
- `sc_apikey` عام وقد يتغير عند إعادة نشر الموقع (يُستخرج من
  `/dist/wera/static/js/main.<hash>.js`).
- لا توجد خلاصة RSS/Atom، و`sitemap.xml` لا يفصّل الوثائق أو ملفات PDF.
- تاريخ النشر في الواجهة بصيغة مضغوطة `YYYYMMDDThhmmssZ` ويجب تحويله في مرحلة التحليل.
- TLS صالح عادي دون `-k` ولا توجد ترويسات إلزامية.

## أمر الإثبات

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id sera --live
```

## الامتثال (التدقيق 2026-12-26 — حكم مشروط)

- **الوتيرة**: 4 طلبات GET متسلسلة فقط لواجهة `/sitecore/api/ssc/aggregate/content/Items`
  لكل دورة فحص (وهي قائمة `fetch_urls` الحالية كاملة)، مع كاش 900 ثانية (`T3MEEM_HTTP_TTL`)،
  و`retries=1`، وtimeout بين 20 و30 ثانية. لا تُزاد الاستدعاءات ولا تُستخدم الواجهة خارج الفهرسة،
  ولا يُنَزَّل أي ملف PDF آليًا (يُحلَّل JSON وتُعَدّ الروابط فقط).
- **الهوية والأمان**: يُستخدم وكيل وصفي `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)`
  بدل تزييف متصفح Chrome، مع فحص robots.txt برمجيًا وفق RFC 9309 واحترام Crawl-delay إن أُعلن مستقبلًا،
  وTLS متحقق عادي (`tls_insecure=false`، بلا `-k`؛ `insecure_fallback` معطّل افتراضيًا ويتطلب
  `T3MEEM_ALLOW_INSECURE_TLS=1` صراحة). لا تجاوز لـWAF/CAPTCHA/تسجيل دخول ولا ترويسات تمويه.
- **بيانات وصفية فقط (link-only)**: يُكتفى بالبيانات الوصفية والروابط الرسمية مع إسناد
  «الهيئة السعودية لتنظيم الكهرباء (SERA)» ورابط المصدر الرسمي في أي عنصر. ** ممنوع** إعادة نشر
  PDF/HTML كامل (أو لقطات) من sera.gov.sa علنًا — بما فيه الأرشيف المحلي — دون موافقة خطية مسبقة
  من إدارة البوابة، وممنوع أي استخدام تجاري أو تعديل وفق بند حقوق الملكية في سياسة الاستخدام.
  الأرشيف الحالي لا يحتوي أي عنصر أو PDF من sera.gov.sa.
- **الواجهة غير موثقة**: واجهة Sitecore SSC aggregate غير موثقة كـAPI عام؛ استخدامها مقصور على
  القراءة المنخفضة أعلاه، مع مراقبة تغيّر `sc_apikey` أو بنية الواجهة (يُستخرج من
  `/dist/wera/static/js/main.<hash>.js` عند الحاجة).
- **تصفية الروابط الداخلية**: لا تُتبع ولا تُسجَّل عناوين حقل `Url`/`@odata.context` على المضيف
  الداخلي `wera-prod-ex.sera.gov.sa` (DNS غير محلول)؛ يقتصر التتبع على المضيف العام
  `www.sera.gov.sa` أو الروابط النسبية، كما يطبّق `inspect_websites.py` هذه القاعدة برمجيًا.
- **التحقق من الروابط**: يعتمد على `sitemap.xml` والصفحات الرسمية؛ ومراجعة سياسة الاستخدام وسياسة
  الوصول وسياسة البيانات المفتوحة دوريًا (آخر مراجعة 2026-12-26).
- **مجمع بوادر (bawadir)**: أي مخالفة تخص مجمّع بوادر تُعالج ضمن تدقيقه المستقل (id=bawadir؛
  `bawadir_probe.py` متوقف الامتثالًا) ولا تُستخدم لتغيير حكم sera المباشر.

