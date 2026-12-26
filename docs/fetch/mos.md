# وزارة الرياضة (`mos`) — جلب اللوائح والضوابط والإعلانات من واجهة GraphQL الرسمية

## المنهج المختار

**الاستراتيجية:** `api` عبر واجهة Sitecore GraphQL الرسمية العامة (بدون مصادقة):

- `POST https://www.mos.gov.sa/sitecore/api/graph/edge?sc_apikey=3E84E8D8-D72B-4A26-8758-5D7C19FDE9C7`
- المدخل الرسمي الظاهر: <https://www.mos.gov.sa/ar/about-us/rules-and-regulations> (**الأنظمة واللوائح**).
- الأخبار والإعلانات: <https://www.mos.gov.sa/ar/media/news>.
- `https://mos.gov.sa/` يحوّل 301 إلى `https://www.mos.gov.sa/`، والنطاق الداخلي `websitepublishing.mos.gov.sa` المذكور في حزمة JS لا يُحلّ في DNS، بينما نفس نقطة `/sitecore/api/graph/edge` تعمل عبر `www.mos.gov.sa`.

الموقع Next.js + Sitecore؛ صفحة «الأنظمة واللوائح» هيكل SSR فيه عنوان الصفحة وقائمة تنقل، أما اللوائح فتُحمّل عبر GraphQL (التبويبات تظهر بعدّاد 0 في HTML، ولا تظهر روابط الملفات في الـHTML). لذلك الحصد الصحيح هو استدعاء العملية الرسمية `RulesAndRegulationsWithFilters` بـ `POST` وإرجاع JSON كامل.

### الاستعلام الرسمي

```graphql
query RulesAndRegulationsWithFilters($where: ItemSearchPredicate!, $orderBy: ItemSearchOrderByInput, $first: Int, $after: String) {
  search(where: $where, orderBy: $orderBy, first: $first, after: $after) {
    total
    pageInfo { endCursor hasNext }
    results {
      id name language { name } parent { id name }
      title: field(name: "Title") { value }
      summary: field(name: "Summary") { value }
      about: field(name: "About") { value }
      date: field(name: "Date") { value }
      file: field(name: "File") { jsonValue }
      ctaTitle: field(name: "CTA Title") { value }
      cta: field(name: "CTA") { jsonValue }
      url { path }
    }
  }
}
```

المتغيرات:

```json
{
  "where": {
    "AND": [
      {"name": "_templates", "value": "{587D0BE0-6204-4FE1-926A-2C5F88FB787B}", "operator": "EQ"},
      {"name": "_language", "value": "ar"}
    ]
  },
  "orderBy": {"name": "Date", "direction": "DESC"},
  "first": 100
}
```

الرؤوس: `Content-Type: application/json` و`Accept: application/json` فقط. يُستخدم دائمًا معرّف t3meem الوصفي `User-Agent: t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)` عبر `common.fetch_page` — **يُمنع انتحال رؤوس المتصفح** (User-Agent/Origin/Referer/Accept-Language ترفضها طبقة الامتثال `_UNSAFE_HEADER_PREFIXES`). الطلب POST واحد `first=100` لكل دورة، وتباعد مهذب، وتوقف عند صفحات WAF.

## الأدلة والروابط المكتشفة

- من حزمة التطبيق الرسمية `_app-*.js`: `sitecoreApiHost=https://websitepublishing.mos.gov.sa`، `graphQLEndpointPath=/sitecore/api/graph/edge`، و`sitecoreApiKey=3E84E8D8-D72B-4A26-8758-5D7C19FDE9C7`.
- استدعاء العملية أعلاه يعيد `total=46` بالعربية (`_language=en` يعيد 28). الحقول المتاحة: `id`, `name`, `language.name`, `parent.id/name`, `title.value`, `summary.value`, `about.value`, `date.value`, `file.jsonValue.value.href`, `ctaTitle.value`, `cta.jsonValue`, `url.path`.
- الأصناف تشمل لوائح وضوابط وأدلة ونظام الرياضة وقواعد الأندية والأكاديميات والمراكز والاتحادات؛ أمثلة:
  - «نظام الرياضة» — <https://www.mos.gov.sa/-/media/%D9%86%D8%B8%D8%A7%D9%85-%D8%A7%D9%84%D8%B1%D9%8A%D8%A7%D8%B6%D8%A9-2025/%D9%86%D8%B8%D9%80%D8%A7%D9%85-%D8%A7%D9%84%D8%B1%D9%8A%D8%A7%D8%B6%D9%80%D8%A9-v2025.pdf>
  - «ضوابط تنظيم بيع تذاكر المنافسات والفعاليات الرياضية بالمملكة» — <https://www.mos.gov.sa/-/media/project/mos/mos/external-site-regulations/%D8%B6%D9%88%D8%A7%D8%A8%D8%B7-%D8%AA%D9%86%D8%B8%D9%8A%D9%85-%D8%A8%D9%8A%D8%B9-%D9%88%D8%A7%D9%95%D8%B9%D8%A7%D8%AF%D8%A9-%D8%A8%D9%8A%D8%B9-%D8%AA%D8%B0%D8%A7%D9%83%D8%B1-%D8%A7%D9%84%D9%85%D9%86%D8%A7%D9%81%D8%B3%D8%A7%D8%AA-%D9%88%D8%A7%D9%84%D9%81%D8%B9%D8%A7%D9%84%D9%8A%D8%A7%D8%AA-%D8%A7%D9%84%D8%B1%D9%8A%D8%A7%D8%B6%D9%8A%D8%A9-vf.pdf>
  - «الضوابط التنظيمية والتشغيلية لاستخدام المنشآت الرياضية 2026» — <https://www.mos.gov.sa/-/media/%D8%A7%D9%84%D8%B6%D9%88%D8%A7%D8%A8%D8%B7-%D8%A7%D9%84%D8%AA%D9%86%D8%B8%D9%8A%D9%85%D9%8A%D8%A9-%D9%84%D9%85%D9%86%D8%B4%D8%A7%D8%AA-%D9%88%D8%B2%D8%A7%D8%B1%D8%A9-%D8%A7%D9%84%D8%B1%D9%8A%D8%A7%D8%B6%D8%A9-2026.pdf>
  - «اللائحة الأساسية للأندية الرياضية الخاصة» — <https://www.mos.gov.sa/-/media/files/%D8%A7%D9%84%D9%84%D8%A7%D9%8A%D9%94%D8%AD%D8%A9-%D8%A7%D9%84%D8%A7%D9%94%D8%B3%D8%A7%D8%B3%D9%8A%D8%A9-%D9%84%D9%84%D8%A7%D9%94%D9%86%D8%AF%D9%8A%D8%A9-%D8%A7%D9%84%D8%B1%D9%8A%D8%A7%D8%B6%D9%8A%D8%A9-%D8%A7%D9%84%D8%AE%D8%A7%D8%B5%D8%A9-%2823-12-2025%D9%85%29.pdf>
  - «لائحة استثمارات الأندية الرياضية» — <https://www.mos.gov.sa/-/media/rules-and-regulations2/%D9%84%D8%A7%D9%8A%D9%94%D8%AD%D9%87-%D8%A7%D8%B3%D8%AA%D8%AB%D9%85%D8%A7%D8%B1%D8%A7%D8%AA-%D8%A7%D9%84%D8%A7%D9%94%D9%86%D8%AF%D9%8A%D9%87-%D8%A7%D9%84%D8%B1%D9%8A%D8%A7%D8%B6%D9%8A%D9%87.pdf>
  - «لائحة الرخص والشهادات المهنية والاعتماد البرامجي» — <https://www.mos.gov.sa/-/media/rules-and-regulations2/%D9%84%D8%A7%D9%8A%D9%94%D8%AD%D8%A9-%D8%A7%D9%84%D8%B1%D8%AE%D8%B5-%D9%88%D8%A7%D9%84%D8%B4%D9%87%D8%A7%D8%AF%D8%A7%D8%AA-%D8%A7%D9%84%D9%85%D9%87%D9%86%D9%8A%D8%A9-%D9%88%D8%A7%D9%84%D8%A7%D8%B9%D8%AA%D9%85%D8%A7%D8%AF-%D8%A7%D9%84%D8%A8%D8%B1%D8%A7%D9%85%D8%AC%D9%8A.pdf>
- جميع عناصر الـ46 تملك حقل `File`؛ 45 منها رابط ملف مباشر PDF/DOCX وواحد رابط صفحة `/ar/federations-regulations-for-sport-clubs`. اختبار ملف «لائحة المعاهد الرياضية» أعاد HTTP 200/206 بنوع `application/pdf`، وملف «ضوابط تنظيم بيع التذاكر» أعاد HTTP 206 (`application/pdf`، 390,599 بايت). روابط المسارات العربية تحتاج ترميز UTF-8 للمسافات/المحارف.
- الأخبار/الإعلانات: صفحة `/ar/media/news` تعيد 6 عناصر حديثة داخل `__NEXT_DATA__` بروابط مثل:
  - <https://www.mos.gov.sa/ar/media/news/2026/12/09/football-ecosystem-uplift-program>
  - <https://www.mos.gov.sa/ar/media/news/2026/10/26/tickets-regulations>
- لا يوجد قسم «تعاميم» حرفي على الموقع؛ المحتوى التنظيمي الرسمي هو «الأنظمة واللوائح» والأخبار.
- محاولات الخلاصات/الخرائط: لا توجد وسوم RSS/Atom؛ `/rss` و`/feed` و`/rss.xml` تعيد صفحة WAF «Request Rejected» (245 بايت) أو «تعذّر الوصول»، و`robots.txt` و`sitemap.xml` تعيدان صفحة WAF «تعذّر الوصول» (30,468 بايت) بدل XML. كما أن إرسال استعلام GraphQL في GET عبر `?query=...` يُحجب بصفحة «تعذّر الوصول»، بينما `POST` JSON يعمل.

## القيود

- WAF قد يحجب الطلبات السريعة أو غير المتوقعة؛ **لا تُستخدم رؤوس انتحال متصفح** (تُرفض برمجيًا عبر `_UNSAFE_HEADER_PREFIXES`)؛ يكفي المعرّف الوصفي `t3meem-archive/1.0` مع تباعد مهذب وتوقف فوري عند أي صفحة WAF «تعذّر الوصول | Access Unavailable» (تُكتشف الآن بأي حجم عبر عنوان الصفحة في `common.is_blocked_page`).
- GraphQL يجب أن يكون `POST` JSON، ومحرّك الجلب المشترك (`common.fetch_page`) يدعم GET فقط؛ لذلك **يتخطى `inspect_websites.py` و`verify_site_profile.py` مصدر `kind=api` صراحةً** (بدل تسجيل فشل WAF زائف) ويثبتان صفحتي القسم/الأخبار، بينما يوثق هذا الصفحة استدعاء POST اليدوي أدناه (طلب واحد `first=100` لكل دورة).
- لا توجد خلاصة RSS/Atom ولا `sitemap.xml` صالح، وGraphQL introspection معطّل.
- مسارات تفاصيل اللوائح الراجعة من `url.path` (`/ar/data/rules-and-regulations-folder/...`) تعيد 404، فيجب الاعتماد على `file.jsonValue.value.href` من GraphQL.
- بعض العناصر ملفات DOCX (مثل لائحة رعايات الأندية)، وعنصر واحد يشير إلى صفحة الاتحادات بدل PDF، وعنصر واحد بتاريخ `$date`. النصوص العربية قد تحتوي محارف تحكم/تشكيل؛ يُطبّع العنوان عند الحصد.
- الموقع لا ينشر «تعاميم» تحت هذا المسمى؛ العدد الحالي 46 لائحة/ضابط/دليل بالعربية (28 بالإنجليزية) و6 أخبار حديثة.

## أمر الإثبات

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id mos --live
```

ولإثبات استدعاء GraphQL نصيًا:

```bash
curl -sS -X POST 'https://www.mos.gov.sa/sitecore/api/graph/edge?sc_apikey=3E84E8D8-D72B-4A26-8758-5D7C19FDE9C7' \
  -H 'User-Agent: t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)' \
  -H 'Content-Type: application/json' -H 'Accept: application/json' \
  --data '{"operationName":"RulesAndRegulationsWithFilters","variables":{"where":{"AND":[{"name":"_templates","value":"{587D0BE0-6204-4FE1-926A-2C5F88FB787B}","operator":"EQ"},{"name":"_language","value":"ar"}]},"orderBy":{"name":"Date","direction":"DESC"},"first":100},"query":"query RulesAndRegulationsWithFilters($where:ItemSearchPredicate!,$orderBy:ItemSearchOrderByInput,$first:Int){search(where:$where,orderBy:$orderBy,first:$first){total results{id name title:field(name:\"Title\"){value} date:field(name:\"Date\"){value} file:field(name:\"File\"){jsonValue}}}}"}'
```

## سياسة الامتثال (أرشيف روابط فقط — تدقيق 2026-12-26)

- **لا إعادة نشر/استضافة علنية** لأي PDF/DOCX/HTML كامل من www.mos.gov.sa؛ الأرشيف **روابط فقط** (metadata: العنوان/التاريخ/النوع + الرابط الرسمي canonical) دون حقول pdf/html/img، ودون تنزيل تلقائي للملفات.
- تمنع صفحة حقوق الملكية الفكرية نسخ/إعادة توزيع/نشر أي جزء من البيانات لأي **استخدام تجاري** إلا بموافقة خطية صريحة؛ أي بطاقة مستقبلية تحمل الإسناد الصريح لـ«وزارة الرياضة» دون تعديل أو شطب الشعارات ودون الإيحاء برعاية رسمية.
- سياسة البيانات المفتوحة في opendata.mos.gov.sa **ليست ترخيصًا عامًا** لكل ملفات/أخبار www.mos.gov.sa (روابط تذييل مرجعية فقط؛ لا يجلبها أي سكربت).
- الحجم المتعمد منخفض: 3 مصادر بروفايل، كاش 900 ثانية، retries=1، بلا تنزيل PDF؛ يُمنع استدعاء SharePoint `_api` أو `_next/data` أو Strapi أو search proxies.
- TLS صارم دائمًا (بدون `-k`)، وrobots.txt يقيَّم برمجيًا عبر `common.fetch_page` (صفحة WAF HTML تُسجَّل `robots_unavailable` ولا يُزحف أعمى)، مع مراجعة دورية لـrobots/الشروط/الملكية الفكرية/البيانات المفتوحة قبل أي تغيير بالمسارات أو إضافة حاصد ينزّل PDFs.
