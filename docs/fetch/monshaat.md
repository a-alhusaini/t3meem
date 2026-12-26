# الهيئة العامة للمنشآت الصغيرة والمتوسطة (monshaat)

## الامتثال (2026-12-26 — verdict: conditional/mitigated)
- الجلب عبر `common.fetch_page` فقط: وكيل صادق `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)` (لا انتحال متصفح)، وفحص `robots.txt` برمجياً وفق RFC 9309 longest-match مع تخطي أي Disallowed وتسجيله، وحد معدل مهذب لكل مضيف، وتحقق TLS صارم بلا `-k`/`insecure_fallback` (الشهادة سليمة `ssl_verify_result=0`).
- المضيف `monshaat.gov.sa`/`www.monshaat.gov.sa` غير مدرج في `_data/compliance_blocklist.json`؛ كل مسارات `fetch_urls` مسموحة وفق robots.txt (الحظر يقتصر على `/core/`, `/profiles/`, `/search/`, `/user/login`, والمسارات الإدارية).
- **الأرشيف link-only**: 0 عناصر و0 أصول محلية. لا تنزيل آلي لملفات PDF (`EXCLUDE_EXT`) ولا إعادة استضافة علنية لـ PDF/HTML كاملة أو لقطات أو صور/رسومات دون إذن خطي مسبق من الهيئة (Info@monshaat.gov.sa). أي إضافة مستقبلية: بيانات وصفية/مقتطف قصير + رابط المصدر الرسمي + إسناد «الهيئة العامة للمنشآت الصغيرة والمتوسطة (منشآت)» + استخدام شخصي غير تجاري، دون تعديل المحتوى ودون إيحاء برعاية رسمية.
- أخف استخدام ممكن من JSON:API: طلب واحد لكل endpoint، واتباع `links.next` ضمن النافذة فقط عند الحاجة، وعدم الزحف الكامل لـ `sitemap.xml` (1,145 رابطاً). واجهة `pservices.monshaat.gov.sa` Real Time API غير مستخدمة ولا تعتمد عليها إلا وفق ترخيص البيانات المفتوحة. لا اعتماد على arbiter/bawadir/rufof لهذه الجهة.
- مراجعة دورية لشروط الاستخدام (آخر تحديث 9 أكتوبر 2026) وسياسة إخلاء المسؤولية (27 أكتوبر 2026) وسياسة البيانات المفتوحة وتسجيل التاريخ في `_data/sweep_log.json`.

## الطريقة الأفضل
الموقع الرسمي <https://monshaat.gov.sa/> مبني على **Drupal** ويكشف واجهة **JSON:API** الرسمية على:

<https://monshaat.gov.sa/jsonapi>

(ملاحظة تصحيحية: الفحص الحي الأحدث أظهر أن `/jsonapi` يعيد HTTP 200 `application/vnd.api+json` مع `data=[]` بعد التحويل إلى `/ar/jsonapi`؛ لا تعتمد على وصف «1013 نوع مورد». الواجهتان المستخدمتان فعلياً هما التاليتان، وتعتبران واجهتين عامتين للقراءة بلا شروط API مستقلة فيُطبق عليهما أخف استخدام ممكن):

1. **الأنظمة واللوائح** (18 عنصرًا):
   <https://monshaat.gov.sa/jsonapi/node/regulate?sort=-created&page%5Blimit%5D=50>
   - الحقول: `attributes.title`، `attributes.created`، `attributes.field_regulate_link.uri` (رابط PDF مباشر أو صفحة نظام خارجية)، `attributes.drupal_internal__nid`، `attributes.body`.
   - الصفحة العامة المقابلة: <https://monshaat.gov.sa/ar/regulations> (HTML ثابت، HTTP 200، نحو 139KB، الترقيم `?page=0/1`).
2. **أخبار منشآت / الإعلانات** (545+ عنصرًا):
   <https://monshaat.gov.sa/jsonapi/node/content_type_news?sort=-created&page%5Blimit%5D=50>
   - الحقول: `attributes.title`، `attributes.field_date` (YYYY-MM-DD)، `attributes.created`، `attributes.body.value`، `attributes.drupal_internal__nid`، مع `links.next` للترقيم.
   - الصفحة العامة المقابلة: <https://monshaat.gov.sa/ar/news-posts-list> (HTML ثابت، HTTP 200، نحو 135KB، 6 أخبار/صفحة، الترقيم `?page=0..90`).

خريطة الموقع الرسمية <https://monshaat.gov.sa/sitemap.xml> (HTTP 200، نحو 255KB، 1,145 رابطًا منها 1,117 رابط `/ar/node`) تصلح كفهرس احتياطي لاكتشاف الصفحات الجديدة.

## الأدلة والروابط المكتشفة
- **واجهة regulate**: أعادت 18 عنصرًا. أحدثها:
  - 2026-11-26 — «اللوائح الجديدة لمبادرة استرداد الرسوم الحكومية المدفوعة للمنشآت الصغيرة والمتوسطة للأعوام المالية (2024–2028م)» (nid 427326) — PDF مباشر: <https://www.monshaat.gov.sa/sites/default/files/2026-01/Regulation%20of%20the%20Initiative%20for%20Refunding%20Government%20Fees_Revised_Revised_Version%202.0_0.pdf>
  - 2026-11-26 — «نظام الهيئة العامة للمنشآت الصغيرة والمتوسطة» (nid 8985) — PDF مباشر: <https://www.monshaat.gov.sa/sites/default/files/2022-01/SMEs-reg.pdf>
  - بقية العناصر (بتاريخ 2021-04-27 غالبًا) تحيل إلى `laws.boe.gov.sa` أو `ncar.gov.sa` أو `mc.gov.sa`، مثل «نظام العمل ولائحته التنفيذية» و«نظام مكافحة التستر» و«نظام البيانات التجارية».
- **واجهة news**: أعادت 545+ عنصرًا (نحو 11 صفحة بحد 50). أحدث الأمثلة:
  - 2026-12-22 — «مراكز دعم المنشآت تقدم خدماتها لأكثر من 4,800 مستفيد خلال نوفمبر» — <https://monshaat.gov.sa/ar/node/536384>
  - 2026-12-03 — «"منشآت" تختتم أسبوع الصحة بمشاركة أكثر من 50 جهة حكومية وخاصة» — <https://monshaat.gov.sa/ar/node/533682>
  - 2026-11-29 — «انطلاق فعاليات "أسبوع الصحة" اليوم بمشاركة أكثر من 30 جهة حكومية وخاصة» — <https://monshaat.gov.sa/ar/node/533007>
  - 2026-11-26 — «"منشآت" تختتم جولة الابتكار التجاري بـ50 فرصة ابتكارية» — <https://monshaat.gov.sa/ar/node/532813>
  - 2026-11-21 — «"منشآت" تختتم فعالية "مجتمع المركبات" بالرياض» — <https://monshaat.gov.sa/ar/node/532050>
- **لا يوجد قسم تعاميم**: المسار `/ar/circulars` يعيد 404، وفلترة JSON:API بالعنوان أو المتن (`filter[title][operator]=CONTAINS` و`filter[body.value][operator]=CONTAINS`) عن «تعميم» أو «تعاميم» في `node/regulate` و`node/content_type_news` أعادت **0 نتائج**. `node/release_content_type` يعيد بيانات فارغة (غير منشور) و`media/document` يعيد 15 مستندًا (تقارير رضا/وثائق) وليست تعاميم.
- **الخلاصات**: `rss.xml` و`/ar/rss.xml` يعيدان HTTP 500، و`/feed` و`/atom.xml` و`/ar/feed` و`/api` ترجع 404، ولا توجد `<link rel="alternate">` للخلاصات في الصفحات.
- **الترويسات وTLS**: TLS يتحقق طبيعيًا (`tls_insecure=false`)، ولا حاجة إلى `-k`. المضيف يعيد 200 للوكيل الصادق `t3meem-archive/1.0` (المستخدم في كل الجلب) ولـ `curl`، و`Accept: application/vnd.api+json` مستحسن للواجهات. لا يوجد WAF. `robots.txt` يمنع `/core/` و`/profiles/` و`/search/` والمسارات الإدارية فقط ولا يحجب `/jsonapi` أو صفحات الأنظمة/الأخبار؛ يُفحص برمجياً في `common.fetch_page` قبل كل طلب.

## القيود
- **لا يوجد على موقع منشآت قسم تعاميم مستقل** ولا كلمة «تعميم/تعاميم» في المحتوى المنشور ضمن الأنظمة/الأخبار؛ المتاح رسميًا هو «الأنظمة واللوائح» (18 عنصرًا فقط) و«أخبار منشآت» (545+ عنصرًا تخلط الأخبار الصحفية بالإعلانات والاستبيانات).
- واجهة JSON:API للقراءة فقط وتكشف الموارد المنشورة فقط؛ `node/release_content_type` يعيد `data: []` مع تحذير صلاحيات للمحتوى غير المنشور.
- مستخرج الروابط العام في المشروع (`_extract_json_links`) لا يلتقط `field_regulate_link.uri` لأن اسم الحقل `uri` وليس `url`، لذا يلزم تحليل JSON مخصص يعتمد على `attributes.title` و`field_regulate_link.uri` و`field_date` و`drupal_internal__nid`. لذلك يمر الإثبات الحي أيضًا عبر صفحتي HTML `/ar/regulations` و`/ar/news-posts-list` (إشارة الروابط المتعددة).
- ترقيم `node/content_type_news` غير مستقر عند استخدام `page[offset]` اليدوي (أحجام صفحات متغيرة قرب النهاية)؛ اتبع `links.next` وأزل التكرار بالاعتماد على `drupal_internal__nid`.
- `/ar/regulations` يعرض 18 عنصرًا على صفحتين (`?page=0,1`)، وروابط PDF النسبية/المطلقة تحت `https://www.monshaat.gov.sa/sites/default/files/...`.
- لا توجد خلاصة RSS/Atom صالحة ولا حاجة إلى TLS fallback غير آمن أو ترويسات خاصة.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id monshaat --live
```
