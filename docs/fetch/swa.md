# طريقة الحصد — الهيئة السعودية للمياه (`swa`)

## المنهج المختار

**الاستراتيجية:** `html-section` — صفحات HTML خادمية رسمية على `https://www.swa.gov.sa/` (تطبيق Angular مع Server-Side Rendering) تعيد المحتوى كاملًا عبر HTTP بلا JavaScript وبلا WAF، بالوكيل الوصفي الصادق `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)` (الموقع يعيد 200 لهذا الوكيل؛ لا يُستخدم أي ترويسة انتحال متصفح مثل `Mozilla/5.0` أو Chrome/122).

1. **الأنظمة واللوائح والقرارات:** `https://www.swa.gov.sa/ar/regulations-rules`
   - جدول HTML خادمي يعرض أول 10 مستندات من أصل 35، بأعمدة: العنوان، التصنيف (الأنظمة واللوائح / القرارات / الأدلة والقواعد والأطر التنظيمية / الأكواد والمعايير)، الإجراء («تنزيل»).
   - كل صف يحمل رابط PDF مباشر إما على `https://swa-cdn.swa.gov.sa/Reports/...` / `.../ServiceGuides/...` أو نسبيًا مثل `../../assets/regulationsRules/Regulations_Governing_the_Licensee’s_Compliance_in_Providing_Water_Services.pdf` (يُحسم إلى `https://www.swa.gov.sa/assets/regulationsRules/...`).
   - الترقيم يتم في المتصفح (client-side) ولا يتغير المحتوى مع `?page=2`؛ لكن **كتالوج المستندات الـ35 كاملًا** (العناوين العربية والإنجليزية والتصنيف ومسار PDF لكل لغة) مضمّن في حزمة JavaScript الرسمية `https://www.swa.gov.sa/ar/chunk-LBWOH2WW.js` (38 عنصر `TitleAr` منها 35 مستندًا)، فيمكن استخراجه برمجيًا عند الحاجة.
   - النسخة الإنجليزية `https://www.swa.gov.sa/en/regulations-rules` تعيد 200 وتعرض 10 صفوف إنجليزية بروابط PDF مختلفة (نسخ إنجليزية/عربية).

2. **أخبار وإعلانات الهيئة:** `https://www.swa.gov.sa/ar/news`
   - HTML خادمي (~138KB) فيه 9 بطاقات لكل صفحة من إجمالي 224 («إظهار 1 إلى 9 من 224»)، كل بطاقة بعنوان وتاريخ (مثل `Dec 23, 2026`) ورابط تفصيلي `/ar/news/<slug>`.
   - صفحة الخبر التفصيلية (مثل `https://www.swa.gov.sa/ar/news/Launches`) تعيد 200 وتحتوي التاريخ والنص الكامل.
   - الترقيم client-side ولا يعمل معه `?page=`؛ ولتعداد كل الأخبار (224) نستخدم `sitemap.xml`.

3. **خريطة الموقع:** `https://www.swa.gov.sa/sitemap.xml`
   - معلنة في `robots.txt` (`Disallow:` فارغ، `Sitemap: https://www.swa.gov.sa/sitemap.xml`).
   - تعيد 200 `application/xml` (~84KB) و**696 رابط `<loc>`** تشمل 224 رابط `/ar/news/<slug>` عربيًا والصفحات الثابتة، لكنها **لا تسرد** ملفات PDF للمستندات التنظيمية.

## الأدلة المكتشفة

- `robots.txt` (200): يسمح بالزحف ويعلن خريطة الموقع.
- `https://www.swa.gov.sa/ar/` (200، ~179KB): HTML خادمي كامل.
- `sitemap.xml` (200، ~84KB): 696 رابطًا؛ 224 رابط أخبار عربية منها `/ar/news/Launches` و`/ar/news/SWaIssues`.
- `/ar/regulations-rules` (200، ~151KB): 10 صفوف ظاهرة من 35 مستندًا. روابط PDF مكتشفة:
  - `https://swa-cdn.swa.gov.sa/Reports/Rules_and_conditions_for_a_non-network_water_services_management_license.pdf`
  - `https://swa-cdn.swa.gov.sa/Reports/tariff-261123-ar.pdf`
  - `https://swa-cdn.swa.gov.sa/Reports/Arabic_version_11_4%20original_2.pdf`
  - `https://swa-cdn.swa.gov.sa/Reports/WWSPG-1.5.1.pdf`
  - `https://swa-cdn.swa.gov.sa/Reports/Water_Meter_Inspection_Guide_2025.pdf`
  - `https://swa-cdn.swa.gov.sa/Reports/GIWSP-ar.pdf`
  - `https://swa-cdn.swa.gov.sa/ServiceGuides/ar/RPWWstSADDP.pdf`
  - `https://swa-cdn.swa.gov.sa/Reports/WSTG_V8.pdf`
  - `https://swa-cdn.swa.gov.sa/Reports/Water_Sector_Regulatory_Documents_2026_1447H.pdf`
  - `https://www.swa.gov.sa/assets/regulationsRules/Regulations_Governing_the_Licensee’s_Compliance_in_Providing_Water_Services.pdf` (رابط نسبي في الصفحة)
- `/ar/media-library` (200): 24 عنصر وسائط.
- **واجهة JSON للبحث:** `https://www.swa.gov.sa/ar/api/search?term=<query>` (و`/api/search` يحوّل 301 إلى `/ar/api/search`) تعيد 200 `application/json` كمصفوفة عناصر بحقول `route`، `title`، `description`، `snippet`، `score`؛ مفيدة لاكتشاف روابط الأخبار/الصفحات لكنها ليست قائمة شاملة ولا تفهرس ملفات المستندات التنظيمية (`term=التعاميم` يعيد `[]`).
- **لا توجد خلاصات RSS/Atom:** `/ar/rss.xml` و`/rss.xml` و`/ar/feed` و`/feed` و`/sitemap_index.xml` كلها 404.
- TLS متحقق (HTTP/2 عبر Cloudflare، `ssl_verify_result=0`)، ولا ترويسات إلزامية ولا ملفات تعريف ارتباط مطلوبة.

### حقول الصفحات المهمة

- جدول اللوائح: العنوان + التصنيف + رابط `<a href="...pdf">` («تنزيل»).
- بطاقات الأخبار: العنوان + التاريخ النصي + رابط `/ar/news/<slug>`.
- `sitemap.xml`: عناصر `<loc>` فقط (دون `<lastmod>`).

## الحدود والقيود

- لا توجد صفحة تعاميم منفصلة ولا خلاصة RSS/Atom ولا واجهة JSON لقائمة المستندات أو الأخبار.
- `/ar/regulations-rules` تعرض خادميًا 10 من 35 مستندًا فقط والترقيم client-side (`?page=` مُتجاهَل)؛ الكتالوج الكامل مضمّن في `chunk-LBWOH2WW.js` الرسمي، **لكن لا يُعتمد على هذه الحزمة ولا على `/ar/api/search` مصدرًا للحصد أو تُستخدَمان برمجيًا دون مراجعة الشروط** — يُفضَّل الصفحات الرسمية HTML و`sitemap.xml` فقط.
- `/ar/news` تعرض 9 من 224 خبرًا خادميًا والترقيم client-side؛ يُستكمل التعداد عبر `sitemap.xml` ثم جلب صفحات الأخبار التفصيلية.
- `sitemap.xml` لا يسرد ملفات PDF للمستندات التنظيمية.
- بعض روابط PDF نسبية أو تحتوي مسافات/أقواس/نصوصًا عربية مشفّرة URL-encoding؛ يلزم حسم الروابط النسبية والحفاظ على النسبة المئوية عند الطلب.
- التصنيف يعتمد الكلمات المفتاحية (تعميم/قرار/لائحة/قواعد/ضوابط/دليل) لتمييز التعاميم عن الأدلة التشغيلية.
- لا حاجة لسقوط TLS غير المتحقق ولا لترويسات خاصة؛ يكفي الوكيل الوصفي `t3meem-archive/1.0`.

## الامتثال (أعلى أولوية — تدقيق 2026-12-26: conditional)

- **الوكيل:** الوكيل الوصفي الصادق `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)` فقط؛ لا انتحال متصفح (`Mozilla/5.0`/Chrome/122) ولا ترويسات `sec-ch-ua`/`sec-fetch-*`.
- **robots.txt:** يُفرض برمجيًا في `common.fetch_page` وفق RFC 9309 (مطابقة مجموعة UA + longest-match + Allow/Disallow) مع احترام `Crawl-delay`. لا يوجد حاليًا أي مسار محظور: `www.swa.gov.sa/robots.txt` (200) بـ`Disallow:` فارغ، و`swa-cdn.swa.gov.sa/robots.txt` (404) بلا قيود. يُعاد التدقيق عند أي تغيير في robots.txt أو السياسات.
- **TLS:** تحقق صارم دائمًا (بدون `curl -k`)؛ `ssl_verify_result=0` لـ swa.gov.sa وswa-cdn.swa.gov.sa، والسقوط غير المتحقق معطّل افتراضيًا (`T3MEEM_ALLOW_INSECURE_TLS=1` اختياري صريح مسجَّل السبب).
- **الأرشيف link-only فقط:** الصفحات وشرطَي «الاستخدام وإخلاء المسؤولية» و«حقوق الملكية الفكرية» للهيئة تمنعان إعادة الإنتاج/النشر/التوزيع دون إذن كتابي مسبق. لذلك **لا تُنزَّل ولا تُعاد استضافتها علنًا** ملفات PDF/HTML/صور/نصوص أخبار SWA (بما فيها حتى 30.8MB)؛ تُحفظ الوصفية (عنوان/تصنيف/رابط المصدر الرسمي مع الإسناد). سياسة البيانات المفتوحة لا تُفسَّر ترخيصًا عامًا لملفات اللوائح/الأخبار، ويُطلب إذن كتابي من الهيئة للاستخدام التعليمي/البحثي غير التجاري.
- **الأدب:** فاصل 1–2 ثانية وتزامن 1 لكل مضيف (swa.gov.sa / swa-cdn.swa.gov.sa)؛ احترام `Retry-After` عند 429/503؛ عدم تكرار `verify_site_profile --live` أو `inspect_websites`/`probe_authorities` بالتوازي على الموقع؛ عدم تنزيل PDF آليًا بلا حاجة.
- **بوادر:** تعتمد التغطية على المصدر الرسمي المباشر فقط؛ `bawadir_probe.py` معطّل الامتثالًا (bawadir.io ToS §8(b)) ولا تُنشر لقطة بوادر، ولا تُبنى تغطية `auth:swa` على لقطة بوادر.
- **أمر الإثبات الحي:** `verify_site_profile.py --live --id swa` يُشغَّل مرة واحدة وبوتيرة منخفضة (3 مصادر فقط: regulations-rules/news/sitemap، طلب إدراج واحد، حد discovery رابطان، كاش 900s، retries=1، timeout 25–35s).

## أمر الإثبات

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id swa --live
```
