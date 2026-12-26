# هيئة المدن والمناطق الاقتصادية الخاصة (ecza) — جلب من صفحات HTML الرسمية

## الطريقة الأفضل
الموقع الرسمي `https://ecza.gov.sa/ar` (بعد تحويل `www.ecza.gov.sa/ar/` بـ 308 ثم 301) مبني على Next.js لكن جميع القوائم وصفحات التفاصيل مُصيَّرة على الخادم في HTML الأولي. **لا يوجد قسم مخصص للتعاميم/البرقيات، ولا خلاصة RSS/Atom، ولا واجهة JSON/API للقوائم**، ولذلك الاستراتيجية الأنسب هي `html-section` عبر صفحات HTML الرسمية الثابتة:

1. **الأنظمة واللوائح:** <https://ecza.gov.sa/ar/regulations>
   - تعرض 6 بطاقات في الصفحة الأولى، مع ترقيم عبر `?page=2` (6 بطاقات) و`?page=3` (5 بطاقات).
   - الإجمالي المعلن 17 عنصرًا (16 slug فريدًا لأن `cloud-computing-sez-regulations` مكرر).
   - تشمل «ضوابط» و«قواعد» و«لوائح» تنظيمية، مع تصنيفات (تنظيم / لوائح / قواعد) والجهة المعتمدة (مجلس الوزراء / مجلس إدارة الهيئة).
2. **الإعلانات:** <https://ecza.gov.sa/ar/media-center/announcements>
   - إعلانان مؤرخان حاليًا مع روابط التفاصيل `/ar/media-center/announcements/<slug>`.
3. **مركز المعرفة:** <https://ecza.gov.sa/ar/knowledge-centre>
   - المنشورات وإفصاحات المستثمرين؛ المنشور الوحيد حاليًا «كتيّب المناطق الاقتصادية الخاصة» (2026-07-25) مع رابط PDF مباشر، وثلاثة مستندات إفصاحات إرشادية بدون ملفات.
4. **خريطة الموقع:** <https://ecza.gov.sa/sitemap.xml>
   - 278 رابطًا (تعلنها `robots.txt`) وتسرد جميع روابط الأنظمة واللوائح والإعلانات والأخبار؛ لا تسرد ملفات PDF.

## الأدلة والروابط المكتشفة
- `https://ecza.gov.sa/ar/regulations` → HTTP 200 بحجم ~156KB و6 روابط تفاصيل:
  - <https://ecza.gov.sa/ar/regulations/ecza-statute>
  - <https://ecza.gov.sa/ar/regulations/jazan-special-economic-zone-regulatory-bylaws>
  - <https://ecza.gov.sa/ar/regulations/ras-al-khair-special-economic-zone-regulatory-bylaws>
  - <https://ecza.gov.sa/ar/regulations/jazan-special-economic-zone-regulations>
  - <https://ecza.gov.sa/ar/regulations/ras-al-khair-special-economic-zone-regulations>
  - <https://ecza.gov.sa/ar/regulations/sez-in-kaec-regulations>
- `?page=2` → 200 و6 روابط: `cloud-computing-sez-regulations`، `marketing-naming-controls-ec-sez`، `customer-care-rules-in-ec`، `guide-controls-conditions-exemptions-incentives-sez`، `economic-substance-requirements-regulations-sez`، `detailed-procedural-guide-tax-customs-operations-sez`.
- `?page=3` → 200 و5 روابط: `kaec-sez-regulations`، `cloud-computing-sez-regulations` (مكرر)، `trade-name-rules`، `companies-rules`، `companies-registry-rules`.
- أمثلة على صفحات تفاصيل فيها ضوابط/قواعد مؤرخة (النص الكامل HTML):
  - <https://ecza.gov.sa/ar/regulations/marketing-naming-controls-ec-sez> — «ضوابط التسميات التسويقية للمدن الاقتصادية والمناطق الاقتصادية الخاصة»، 1448-2-10 الموافق 2026-07-24.
  - <https://ecza.gov.sa/ar/regulations/trade-name-rules> و<https://ecza.gov.sa/ar/regulations/companies-rules> و<https://ecza.gov.sa/ar/regulations/companies-registry-rules> — 1448-1-25 الموافق 2026-07-10.
  - <https://ecza.gov.sa/ar/regulations/customer-care-rules-in-ec> — «قواعد العناية بالعملاء في المدن الاقتصادية» مع PDF مباشر: <https://ecza.gov.sa/api/media/sites/default/files/2026-10/customer-care-rules-economic-cities.pdf>.
- `https://ecza.gov.sa/ar/media-center/announcements` → 200 بحجم ~126KB:
  - <https://ecza.gov.sa/ar/media-center/announcements/system-maintenance-window> — «إشعار صيانة مجدولة للمنصة الرقمية» (2026-07-01).
  - <https://ecza.gov.sa/ar/media-center/announcements/new-service-catalog-launch> — «إطلاق دليل الخدمات الإلكترونية المحدث» (2026-06-20).
- `https://ecza.gov.sa/ar/knowledge-centre` → 200 بحجم ~130KB، ويحتوي على PDF: <https://ecza.gov.sa/api/media/sites/default/files/knowledge-documents/SEZ-Brochure.pdf>.
- `https://ecza.gov.sa/ar/media-center/news` → 200، 5 أخبار (أحدثها 2026-09-10) وليست تعاميم.
- `https://ecza.gov.sa/ar/search?q=تعميم` → 200 لكن عدد النتائج 0 حاليًا.
- لا خلاصات: `rss.xml` و`ar/rss.xml` و`feed` و`ar/feed` → 404.
- لا JSON API: `jsonapi` و`api/node/article` و`api/pages` → 404؛ الموقع يستخدم فقط `/api/assistant` و`/api/feedback`، و`robots.txt` يحجب `/api/` باستثناء `/api/media/`.
- TLS يتحقق عاديًا (`tls_insecure=false`) ولا يلزم أي ترويسة خاصة (يعمل GET حتى بوكيل curl الافتراضي). الموقع خلف وكيل F5 (كوكيز `TS`/`INGRESSCOOKIE`) لكن لم يظهر حجب WAF.

## القيود
- لا يوجد قسم مخصص للتعاميم/البرقيات ولا RSS/Atom ولا API/JSON للقوائم؛ التعاميم التنظيمية تُنشر ضمن «الأنظمة واللوائح» (ضوابط/قواعد/لوائح) و«الإعلانات» و«مركز المعرفة».
- يجب جلب صفحات قائمة الأنظمة الثلاث (`?page=1..3`) لأن الصفحة الأولى لا تسرد كل العناصر، ولا تحمل بطاقات القائمة تواريخ؛ التاريخ يُستخرج من صفحة التفاصيل (هجري/ميلادي عربي أو أرقام).
- معظم صفحات التفاصيل نص HTML وليس PDF، وبعضها فقط يرفق PDF تحت `/api/media/sites/default/files/`؛ خريطة الموقع لا تسرد ملفات PDF.
- مركز المعرفة شبه فارغ حاليًا (منشور واحد + إفصاحات إرشادية بدون ملفات).
- لا يوجد عنوان يحمل لفظ «تعميم» والبحث عن «تعميم» يعيد 0 نتائج؛ يلزم متابعة دورية وتصفية العناوين (ضوابط/قواعد/لائحة/إعلان) واستبعاد الأنظمة الأساسية والأخبار.
- احترام `robots.txt`: تجنب `/api/` غير `/api/media/`.

## الامتثال (تدقيق ToS/robots — 2026-12-26، verdict=conditional)

راجع `_data/tos_profiles/ecza.json` و`docs/tos/ecza.md` (للقراءة فقط) قبل أي تعديل على هذا البروفايل أو إضافة مضيف/مسار جديد.

- **robots.txt:** `https://ecza.gov.sa/robots.txt` (200) — `Allow: /` و`Allow: /api/media/` و`Disallow: /api/` بلا Crawl-delay. يُطبَّقRFC 9309 longest-match برمجيًا في `common.fetch_page` (مطابقة الوكيل + wildcards + Crawl-delay/`POLITE_DELAY`) قبل كل طلب، ويُرفض أي مسار محجوب تلقائيًا (خصوصًا `/api/` غير `/api/media/`). لا تستخدم `/api/assistant` أو `/api/feedback`.
- **الوكيل:** وكيل وصفي صادق `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)` في `common.UA` — لا انتحال متصفح (البند 3: «انتحال صفة شخص أو جهة أخرى أو تقديم بيانات مضللة عن الهوية»).
- **TLS:** تحقق عادي دائمًا؛ لا `-k` ولا `insecure_fallback` لـ `ecza.gov.sa` (يتحقق طبيعيًا، `tls_insecure=false`).
- **السياسة الآمنة حاليًا (link-only/بيانات وصفية):** الأرشيف لا يعيد نشر أي محتوى ecza (0 عنصر مؤرشف). الاكتفاء بالبيانات الوصفية (عناوين/تواريخ/هاشات) والمقتطفات القصيرة والروابط الرسمية. **لا تُضف حقول pdf/html/img ولا تنزّل PDFs تحت `/api/media/` آليًا ولا تعِد استضافتها علنًا** ما لم يُتحقق كتابيًا من توافق ذلك مع البند 5؛ البند 5 يجيز الاستخدام الشخصي/البحثي/غير التجارية «مع الإشارة إلى هيئة المدن والمناطق الاقتصادية الخاصة كمصدر» ويمنع استخدام الشعار/الهوية بما يوحي باعتماد أو شراكة دون موافقة.
- **أي عنصر مؤرشف مستقبلي:** يجب أن يحمل الإسناد الصريح «هيئة المدن والمناطق الاقتصادية الخاصة (ECZA)» + رابط المصدر الرسمي (مثل صفحة التفاصيل على `ecza.gov.sa`)، ويُبقي `pdf/html/img = null` و`link_only=true` في `_data/manual_items.json`.
- **الحجم المهذب (يبقى كما هو):** 4 مصادر بروفايل + حتى صفحتين مكتشفتين لكل دورة، كاش 900 ثانية، retries=1، بلا ترقيم واسع ولا تنزيل PDF آلي — تفاديًا لأي تأثير على تشغيل الموقع (البند 3).
- **المجمّعات:** `bawadir.io` محجوب (شروطه §8(a)(b)(c) تمنع الحصد الآلي وإعادة النشر والتدريب)؛ `ecza` تظهر كـ regulator في إدراج بوادر لكن لا تُجلب أي بيانات منها بعد الآن — الاعتماد على الموقع الرسمي فقط.
- **مراجعة دورية:** راجع robots.txt وشروط الاستخدام (آخر تحديث للشروط 20 سبتمبر 2026؛ آخر تدقيق 2026-12-26) قبل أي تعديل على البروفايل أو إضافة مسار جديد، وتحقق من عدم تغيّر البند 3 أو البند 5.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id ecza --live
```
