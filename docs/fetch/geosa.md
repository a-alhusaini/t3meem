# الهيئة العامة للمساحة والمعلومات الجيومكانية (`geosa`) — واجهة JSON الرسمية للأخبار/الإعلانات وصفحة التنظيمات

## الطريقة الأفضل
الموقع الرسمي `https://geosa.gov.sa/` مبني على **SharePoint 2019** ولا يحتوي قسمًا مستقلًا للتعاميم ولا خلاصة RSS/Atom. أفضل طريقة رسمية معتمدة:

1. **واجهة JSON الرسمية للأخبار/الإعلانات** (المصدر الأساسي) — مكتشفة من الحزمة الرسمية `/_layouts/15/GEOSA/assets/js/custom.js`:
   ```
   https://geosa.gov.sa/_layouts/GEOSA/MediaCenterHandlers/HomepageHandler.handler?mediasection=getallnews&act=fltr&weburl=/ar/mediacenter/news&itemscount=500&pagenumber=1&defaultimageurl=/&sortorder=Descending&search=
   ```
   تعيد `HTTP 200 application/json; charset=utf-8` بحجم ~58KB بالبنية:
   ```json
   {"Data":[{"ID":0,"Title":"...","ImageURL":"...","Description":"...",
             "LastModifiedDate":"10/21/2026 2:55:01 PM","CreatedOn":"...",
             "ReadmoreLink":"/ar/mediacenter/news/Pages/Newas0912025.aspx",
             "SortOrder":"","IsSpotLight":"0",
             "ArticleStartDate":"2/8/2025 12:00:00 AM"}],
    "Message":"","Pages":1}
   ```
   - 89 عنصرًا حتى 2026-12-26 (`Pages=1`، وتواريخ `ArticleStartDate` من 2025-02-08 إلى 2026-12-17).
   - `ReadmoreLink` نسبي ويُبنى على `https://geosa.gov.sa` وصفحات التفصيل مُصيّرة على الخادم (مثال `Newas0912025.aspx` أعادت 200 ~200KB).
   - معامل `search=` يفلتر رسميًا (النتائج الفعلية أدناه).
2. **صفحة «التنظيمات» الرسمية** — للضوابط واللوائح والأدلة المنشورة كملفات PDF مباشرة:
   ```
   https://geosa.gov.sa/ar/controlAndcompliance/Pages/organisation.aspx
   ```
   `HTTP 200` HTML ثابت (~206KB) وتعرض 9 ملفات PDF تحت `/ar/controlAndcompliance/guidelines/`، ونصها يذكر أن الهيئة تتولى «وضع الضوابط والشروط … وتعميمها على الجهات ذات العلاقة».
3. **صفحة الأخبار الرسمية** (واجهة بشرية/تحقق) <https://geosa.gov.sa/ar/mediacenter/news/Pages/default.aspx> — HTML ~180KB لكن الحاوية `#newsGridPage` فارغة وتُملأ عبر JavaScript من الواجهة أعلاه.
4. **خريطة الموقع** <https://geosa.gov.sa/sitemap.xml> — `text/xml` ~28KB و162 رابطًا للاكتشاف فقط (لا تسرد الأخبار العربية ولا ملفات PDF).

## الأدلة والروابط المكتشفة
- **الروابط التنظيمية/الضوابط (PDF مباشر، HTTP 200)**:
  - <https://geosa.gov.sa/ar/controlAndcompliance/guidelines/surveying-compliance.pdf> — قواعد وإجراءات الرقابة والامتثال (اختُبر: `application/pdf` ~1.38MB)
  - <https://geosa.gov.sa/ar/controlAndcompliance/guidelines/permits-activities-tnc.pdf> — مزاولة أنشطة المساحة والمعلومات الجيومكانية
  - <https://geosa.gov.sa/ar/controlAndcompliance/guidelines/permits-panoramic-tnc.pdf> — تصريح أعمال التصوير البانورامي والتقنيات المماثلة
  - <https://geosa.gov.sa/ar/controlAndcompliance/guidelines/permits-hydro-tnc.pdf> — تصريح أعمال المسح البحري الهيدروغرافي
  - <https://geosa.gov.sa/ar/controlAndcompliance/guidelines/permits-aerial-tnc.pdf> — تصريح أعمال التصوير والمسح الجوي
  - <https://geosa.gov.sa/ar/controlAndcompliance/guidelines/licenses-guidelines.pdf> — دليل خدمة تراخيص الأنشطة الجيومكانية
  - <https://geosa.gov.sa/ar/controlAndcompliance/guidelines/aerial-guidelines.pdf> — الدليل الاسترشادي لمنح تصريح أعمال التصوير والمسح الجوي
  - <https://geosa.gov.sa/ar/controlAndcompliance/guidelines/hydrographic-guidelines.pdf> — الدليل الاسترشادي لمنح تصريح أعمال المسح البحري الهيدروغرافي
  - <https://geosa.gov.sa/ar/controlAndcompliance/guidelines/panoramic-guidelines.pdf> — الدليل الاسترشادي لمنح تصريح أعمال التصوير البانورامي والتقنيات المماثلة
  - إضافة: صفحة <https://geosa.gov.sa/ar/controlAndcompliance/Pages/Governance.aspx> تعرض «سياسة الجودة المعتمدة» كملف PDF.
- **روابط الأخبار/الإعلانات المكتشفة من الواجهة**:
  - <https://geosa.gov.sa/ar/mediacenter/news/Pages/News227026.aspx> — «الجيومكانية تدشن وِرش عمل تنظيم المسح الأرضي وأنشطته بالمملكة…» (2026-12-17)
  - <https://geosa.gov.sa/ar/mediacenter/news/Pages/News17007026.aspx> — «الجيومكانية تحقق جائزة زايري…» (2026-12-17)
  - <https://geosa.gov.sa/ar/mediacenter/news/Pages/Newas0912025.aspx> — «الجيومكانية و NHC Innovation توقّعان مذكرة تعاون…» (2025-02-08)
  - <https://geosa.gov.sa/ar/mediacenter/news/Pages/News2382026.aspx> — «…تصدر دليل المجالات المهنية الجيومكانية الثمانية»
  - <https://geosa.gov.sa/ar/mediacenter/news/Pages/News80902026.aspx> — «…تصدر دليل البرامج التعليمية والتدريبية للأكاديمية الجيومكانية الوطنية»
- **البحث الرسمي عبر `search=`**: `تعميم`=0، `تعاميم`=0، `ضوابط`=0، `لائحة`=0، `قرار`=0، `تنظيم`=2 (عنصران إخباريان). أي لا توجد تعاميم معنونة بهذه الكلمات في الواجهة.
- **لا توجد خلاصات**: لا `<link rel="alternate">` في الصفحات، و`/rss` أعاد 404، و`listfeed.aspx` لقائمة الأخبار أعاد صفحة خطأ SharePoint.
- **واجهة SharePoint REST غير متاحة**: `/_api` على الجذر وعلى `/ar/mediacenter/news` أعادت 404.
- **أقسام الإعلانات/المنافسات**: `/ar/mediacenter/announcements/` و`Pages/default.aspx` و`/ar/mediacenter/tenders/Pages/default.aspx` كلها 404، ورابط الإعلان الوحيد في `sitemap.xml` (`/ar/mediacenter/announcements/Pages/24092024-01.aspx`) يعيد 404 أيضًا.
- **robots.txt**: يسمح بـ `/` ويعلن `Sitemap: https://www.geosa.gov.sa/sitemap.xml` (حظر `/_vti_bin/` و`/Lists/` و`Forms/` وما شابه، و`/_layouts/` معلّق كتعليق فقط).
- **TLS والترويسات**: الشهادة تتحقق طبيعيًا (`ssl_verify_result=0`) بدون `-k`، ولا WAF ولا API keys. يُستخدم الحصر في `common.py` وكيلًا وصفيًا صادقًا `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)` — **لا** محاكاة متصفح؛ الموقع يستجيب HTTP 200 للوكيل الوصفي ولا يشترط UA متصفح.

## الامتثال والالتزامات (geosa)
- **robots.txt**: يُفحص برمجيًا في `common.fetch_page` وفق RFC 9309 (مطابقة UA + longest-match) مع احترام Crawl-delay، وكل المسارات المستخدمة مسموحة حاليًا. **ملاحظة**: `/_layouts/` معلّق حاليًا في robots وقد يُحظر مستقبلًا؛ إن تغيّر ذلك يجب إيقاف استخدام `HomepageHandler.handler` فورًا والانتقال إلى المصادر الستاتيكية (organisation.aspx وsitemap.xml وصفحات الأخبار).
- **link-only فقط**: شروط الاستخدام تمنع نسخ/استنساخ/إعادة طبع/نشر/توزيع/عرض المحتوى علنًا دون موافقة؛ لذلك لا تُعاد استضافة ملفات PDF/HTML كاملة ولا تُنشر مقتطفات كاملة. أي عنصر geosa في الأرشيف يكون بيانات وصفية + رابط مباشر للمصدر الرسمي مع إسناد واضح، بدون حقول pdf/html/img وبدون pipelines تنزيل/إعادة استضافة (sync_originals/auto_ingest/uqn_issue).
- **معدل الطلبات**: منخفض (~4-6 طلبات لكل تشغيل) مع كاش 900s وretries=1؛ لا harvester متزامن/ضخم على geosa.gov.sa (بند البنية التحتية في الشروط يمنع الأحمال غير المعقولة).
- **HomepageHandler.handler** واجهة عرض عامة تستخدمها custom.js ولا تتجاوز أي جدار/Paywall؛ يُفضَّل مراقبة استقرارها والاعتماد على الصفحات الستاتيكية عند غيابها أو تغيرها.
- يُحتفظ بالإسناد ورابط المصدر الرسمي، ولا تُعدَّل محتوى الهيئة أو يُعاد توزيعه تجاريًا؛ تراجع الترخيص/الإشعار عند استخدام أي مجموعة بيانات مفتوحة فعلية، ومراجعة قسم «الروابط من وإلى بوابتنا» قبل إنشاء روابط دائمة.
- يُعاد تدقيق هذا الملف عند أي تغيير في robots.txt أو شروط الاستخدام أو عند إضافة عناصر geosa إلى الأرشيف العام.

## القيود
- لا يوجد قسم تعاميم مستقل ولا خلاصة RSS/Atom ولا REST API قياسي؛ المحتوى الرسمي المتاح هو 89 خبرًا/إعلانًا في واجهة `HomepageHandler` و9 أدلة/ضوابط PDF في صفحة التنظيمات.
- عناوين الأخبار غالبًا صحفية؛ يلزم تصفية الكلمات (دليل/تنظيم/ضوابط/سياسة/معيار) واستبعاد الأخبار العامة، ومراجعة ملفات PDF يدويًا لأنها ليست تعاميم دورية.
- ترتيب `Data` ليس زمنيًا صرفًا؛ افرز حسب `ArticleStartDate` مع الانتباه لصيغة التواريخ الأمريكية `M/D/YYYY h:mm:ss AM/PM` (أو استخدم `LastModifiedDate` للرصد).
- مستخرج JSON العام في المشروع لا يتعرف على الحقل `ReadmoreLink` (لأنه ليس `url/link/href`)، لذا يلزم تحليل JSON مخصص لاستخراج روابط الأخبار؛ الإثبات الحي يمر أيضًا عبر صفحة `organisation.aspx` التي فيها روابط PDF وكلمة «تعميم».
- لا تعتمد على `sitemap.xml` لاكتشاف التعاميم لأنها لا تسرد صفحات الأخبار العربية ولا ملفات PDF.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id geosa --live
```
