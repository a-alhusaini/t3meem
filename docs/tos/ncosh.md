# ToS & robots audit — ncosh (المجلس الوطني للسلامة والصحة المهنية)

- **id:** `ncosh`
- **authority:** المجلس الوطني للسلامة والصحة المهنية (NCOSH)
- **listing:** https://ncosh.gov.sa/ar
- **audited:** 2026-12-26
- **verdict:** **conditional** (official-site risks manageable/documented; shared bawadir ToS violation recorded as GLOBAL/SHARED and not used to set this site's verdict because a direct official-site scraper exists)

## Approach

راجعنا `_data/fetch_profiles/ncosh.json`، `docs/fetch/ncosh.md`، مدخل الجهة في `_data/authorities.json` (method=manual، listing=https://ncosh.gov.sa/ar)، `_data/feeds.json` (لا يوجد أي مدخل لـ ncosh)، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، وجميع السكربتات ذات الصلة: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، و`bawadir_probe.py` (المجمّع الذي أُضيف ncosh من لقطته)، مع فحص `harvest_feeds.py`/`watch_indexes.py`/`_data/arbiter_items.json` للتأكد من عدم استخدام مصادر أخرى. جرى التحقق الحي عبر `curl -k` وPython (بما فيه `urllib.robotparser` وتشغيل `inspect_websites.run--only ncosh, write=False`) لأن شهادة ncosh.gov.sa تنقصها سلسلة وسيطة (curl الافتراضي يفشل RC=60).

**جرد المصادر المستخدمة فعليًا:**
- `ncosh.gov.sa` (HTML/XML ثابت): `/ar` (الإدراج)، `/ar/knowledge-center/rules-regulations/administrative-systems/` (38 بطاقة و38 رابط PDF فريد)، `/ar/media-center/news/` و`?pageNo=1..4`، و`/sitemap.xml` (512 `<loc>`؛ 39 تفاصيل أنظمة عربية + 36 خبرًا عربيًا + 28 إنجليزيًا؛ لا يسرد PDFs). الصفحات المكتشفة عبر follow=2: `/ar/knowledge-center/rules-regulations/` و`/ar/media-center/`. لا RSS/Atom ولا JSON/API ولا SharePoint `_api` ولا Next `_next/data` ولا Strapi ولا search proxy.
- `ncosh.gov.sa/media/...pdf`: 38 ملف PDF فريدًا مكتشفًا في صفحة الأنظمة (نسبية ومطلقة بأسماء عربية مُرمّزة؛ عيّنة حية HTTP 200 application/pdf بحجم 6,420,050 bytes تبدأ بـ `%PDF-1.7`).
- `webstg.ncosh.gov.sa` و`www.ncosh.gov.sa`: مضيفان مشار إليهما/مفحوصان فقط (robots 200) وغير مستخدمين في السكربتات؛ `robots.txt` يشير Sitemap إلى `webstg.ncosh.gov.sa/sitemap.xml` (200، 144,528 bytes) بينما البروفايل يستخدم `ncosh.gov.sa/sitemap.xml`.
- `bawadir.io`: `https://bawadir.io/en/regulators` و`/en/regulators/ncosh?from=...&to=...&sort=newest` عبر `bawadir_probe.py`، ولقطة `_data/bawadir_window.json` (7 إصدارات ncosh نوعها Press Release) التي يقرأها `coverage_audit.py`؛ ncosh يظهر فعلًا في لقطة/تغطية بوادر.
- `law.arbiter.sa` و`rufof.com`: لا يُستخدمان لـ ncosh (لا عناصر ncosh في `arbiter_items.json`/`circulars.json`؛ `watch_indexes.py` يغطي sama/ia/moj/momah/hrsd فقط).

## Robots.txt

- `https://ncosh.gov.sa/robots.txt`: HTTP 200 `text/plain` بحجم 75 bytes (فقط مع `-k`؛ curl الافتراضي يفشل RC=60 بسبب سلسلة TLS ناقصة):

```text
User-agent: *
Allow: /
Sitemap: https://webstg.ncosh.gov.sa/sitemap.xml
```

- لا توجد أي قاعدة `Disallow` ولا `Crawl-delay` (`crawl_delay=None`, `request_rate=None`). وفق RFC 9309 (longest-match) فإن `Allow: /` يطابق كل مسارات ncosh المستخدمة (الصفحة الرئيسية، الأنظمة، الأخبار وترقيمها، sitemap.xml، PDFs) لكلٍّ من `common.UA` (Chrome 122) و`User-Agent: Mozilla/5.0` (مجموعة `*`). **لا يوجد مسار مستخدم محظور في robots.txt.**
- `www.ncosh.gov.sa` و`webstg.ncosh.gov.sa` يعيدان نفس robots.txt (200، 75 bytes)؛ `webstg.ncosh.gov.sa/sitemap.xml` يعيد 200 `application/xml` بحجم 144,528 bytes. لا تُستخدم في السكربتات.
- `https://bawadir.io/robots.txt`: HTTP 200 `text/plain` 4,099 bytes. مجموعة `User-agent: *` فيها `Allow: /` و`Disallow` لـ `/api/`، `/en/signin`، `/ar/signin`، `/en/verify`، `/ar/verify`، `/en/settings`، `/ar/settings`، `/en/digest`، `/ar/digest`، `/en/confirm`، `/ar/confirm`، `/en/unsubscribe`، `/ar/unsubscribe`، `/en/browse?`، `/ar/browse?`، `/*?*partial=`، `/*?*count=`؛ لا `Crawl-delay`. مسار `/en/regulators/ncosh?from=...&to=...&sort=newest` **مسموح في robots.txt** لكنه محظور تعاقديًا في شروط الخدمة.

## Terms of Service

**ncosh.gov.sa — شروط الاستخدام / Terms, Conditions, and Policies** (`https://ncosh.gov.sa/ar/terms-of-use/` HTTP 200، 156,235 bytes، آخر تعديل 03/12/2025؛ النسخة الإنجليزية `https://ncosh.gov.sa/en/terms-of-use/` HTTP 200، 129,668 bytes):

- لا يوجد نص يمنع الحصد/الزحف الآلي بعبارة صريحة.
- «قيود الاستخدام» تمنع:
  - «استخدام أي وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح للموقع»
  - «القيام بأي إجراء يفرض تحميلاً غير معقول أو يكون حجم التحميل كبيراً أو يستخدم بصورة غير مناسبة على البنية التحتية للموقع»
  - «إنشاء أي روابط إلكترونية خاصة بموقع المجلس أو عرضها أو وضعها في أي موقع، ما عدا وضع الروابط الخاصة بالخدمات في مواقع لا تتعارض في أهدافها وتوجهها العام مع أهداف وسياسات وأطر عمل الخدمات الإلكترونية التابعة للمجلس»
- «حقوق الملكية» تنص صراحةً: «لا يجوز للمستخدم بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو استنساخ أو تحميل أو إعلان أو نقل أو توزيع أو تحرير أو إنشاء أعمال مشتقة من أي مواد أو محتويات من الموقع للجمهور أو لأغراض تجارية دون الحصول على الموافقة الخطية المسبقة من المجلس.»
- النسخة الإنجليزية تؤكد: "The user may not sell, license, rent, modify, copy, reproduce, upload, display, transmit, distribute, edit, or create derivative works from any materials or content on the Website for public or commercial purposes without obtaining prior written approval from the Council."
- **سياسة الخصوصية** (`https://ncosh.gov.sa/ar/privacy-and-policy/` HTTP 200، 156,481 bytes، آخر تعديل 04/08/2026؛ الإنجليزية 200): تخص البيانات الشخصية والكوكيز، ولا تتضمن حظر حصد آلي.
- الصفحة المرشحة `.../ar/services/service-for-submitting-a-request-to-terminate-the-relationship-with-an-investigator/` (HTTP 200، 143,264 bytes) هي صفحة خدمة لا شروط؛ الفوتر يحوي فقط رابطي `terms-of-use` و`privacy-and-policy`. لا توجد صفحة مفتوحة البيانات/API أو ترخيص إعادة نشر منفصل في الموقع أو `sitemap.xml`.

**bawadir.io — Terms of Service** (`https://bawadir.io/en/terms` HTTP 200، 23,919 bytes، Effective 29 August 2026):

> 8. Acceptable use — You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.

## Findings

1. **Robots الرسمي متسامح:** كل مسارات ncosh المستخدمة مسموحة (`Allow: /`)، بلا `Crawl-delay`، وrobots/sitemap/الصفحات كلها 200. لا يوجد مسار محظور.
2. **TLS غير متحقق:** `common.fetch_page` يسقط تلقائيًا إلى `curl -k` (`insecure_fallback=True`) لأن سلسلة الشهادة ناقصة؛ تشغيل `inspect_websites` الحي سجّل `tls_insecure: true` لكل الصفحات الخمس.
3. **User-Agent غير وصفي:** البروفايل يرسل `User-Agent: Mozilla/5.0` (يتغلب على `common.UA` الذي هو Chrome 122)، أي متصفح مزيف بدل معرّف وصفي مثل `t3meem-archive/1.0`. الصفحات المكتشفة عبر follow تُجلب بدون ترويسات البروفايل فتستخدم `common.UA`.
4. **لا احترام برمجي لـ robots/Crawl-delay:** لا `common.py` ولا `inspect_websites.py` يقرآن robots.txt؛ السماح الحالي صدفةً متوافق، لكن غياب الفحص مخاطرة مستقبلية.
5. **سلوك رسمي خفيف:** التشغيل الحي جلب 5 صفحات HTML/XML (الأنظمة، الأخبار، sitemap، وصفحتين داخليتين مكتشفتين) كلها 200؛ `verify_site_profile --live` نجح (http=200، bytes=224897، candidates=1). الكاش 900 ثانية، retries=1، threads=12 على مستوى الجهات مع طلب متسلسل لكل جهة، `EXCLUDE_EXT` يمنع تنزيل PDF تلقائيًا. لا WAF/CAPTCHA/login/paywall bypass ولا endpoints داخلية غير موثقة.
6. **حقوق النشر الرسمية:** لا يوجد ترخيص إعادة نشر؛ شرط حقوق الملكية يمنع بيع/نسخ/استنساخ/تحميل/نشر/توزيع المحتوى للجمهور أو تجاريًا دون موافقة خطية مسبقة. المشروع حاليًا لم يؤرشف أي عنصر ncosh (`_data/circulars.json` و`manual_items.json` بلا ncosh، ولا مجلد `assets/`)، ولا يعيد استضافة PDF/HTML لـ ncosh؛ لكن البروفايل يوثّق 38 PDF ويجب الحذر من أي أرشفة/إعادة استضافة مستقبلية.
7. **GLOBAL/SHARED — مخالفة شروط بوادر:** `bawadir_probe.py` يسحب `bawadir.io/en/regulators` و`/en/regulators/<id>` آليًا عبر `common.fetch` و`ThreadPoolExecutor(8)` — بما فيه `regulator=ncosh` — بينما البند 8(b) من شروط بوادر يمنع صراحةً «scrape, crawl, or use any robot or automated means». كذلك لقطة `_data/bawadir_window.json` (7 إصدارات ncosh) تُستخدم في `coverage_audit.py`/ملاحظات `sweep_log`، والبند 8(a) يمنع النسخ/إعادة النشر/التوزيع خارج الاستخدام الداخلي. **هذه مشكلة مجمّع مشترك تُسجّل تحت findings ولا تُستخدم لتحديد حكم ncosh** لأن للجهة حاصدًا رسميًا مباشرًا عبر بروفايلها (تُعالج في تدقيق `bawadir`).
8. **لا إعادة استضافة حالية لـ ncosh:** لا محتوى ncosh منشور في الأرشيف/الأصول؛ الخطر الحالي هو شروط حقوق الملكية عند أي إعادة نشر مستقبلية + مخاطر UA/TLS/robots.

## Verdict

**conditional** — مسارات ncosh.gov.sa الرسمية مسموحة في robots.txt (بلا Disallow/Crawl-delay)، الموقع HTML ثابت بلا API/RSS، السلوك الرسمي الحالي خفيف ومُسنَد (~5 صفحات HTML/XML لكل دورة، بلا تنزيل PDF تلقائي)، ولا يوجد محتوى ncosh معاد نشره. لا يوجد منع صريح للزحف الآلي في شروط ncosh، ولا إعادة استضافة قائمة تخالف بند حقوق الملكية. تبقى مخاطر قابلة للإدارة/التوثيق: UA متصفح مزيف، TLS `-k` غير متحقق، غياب فحص robots/Crawl-delay برمجيًا، وحظر النسخ/النشر للجمهور أو تجاريًا دون موافقة خطية مسبقة. بالإضافة إلى ذلك، مخالفة شروط بوادر مسجّلة كـ **GLOBAL/SHARED** ولا تحدد حكم ncosh وفق نطاق التدقيق.

## Required changes / Mitigations

**تغييرات مطلوبة (مخاطر متوسطة/منخفضة قابلة للمعالجة):**
1. استبدال `User-Agent: Mozilla/5.0` في `_data/fetch_profiles/ncosh.json` (و`common.UA` الافتراضي Chrome) بمعرّف وصفي مع جهة اتصال.
2. إضافة قراءة `robots.txt` وتطبيق القواعد و`Crawl-delay` برمجيًا في `common.fetch_page`/`inspect_websites.py` قبل الطلبات.
3. تقييد/توثيق سقوط TLS `-k` وتفضيل تثبيت السلسلة الوسيطة أو حزمة CA الصحيحة بدل تعطيل التحقق صامتًا.
4. قبل أي أرشفة/إعادة استضافة لـ PDF أو لقطات HTML من ncosh للجمهور أو تجاريًا: الاكتفاء بالرابط الرسمي والوصف والإسناد، أو الحصول على موافقة خطية مسبقة من `OSHcare@ncosh.gov.sa`.
5. **GLOBAL/SHARED (ليس أساس حكم ncosh):** إيقاف `bawadir_probe.py` وعدم السحب الآلي لـ `bawadir.io` حتى موافقة خطية من `hello@bawadir.io`، وإزالة الاعتماد على `_data/bawadir_window.json` في `coverage_audit.py`، وعدم نسخ/إعادة توزيع محتوى بوادر (المادة 8(a)/(b)).

**تخفيفات:**
- الإبقاء على المعدل المنخفض (~5 طلبات HTML/XML/دورة، كاش 900s، retries=1، طلب متسلسل لكل جهة، بلا PDF تلقائي) وإضافة تأخير مهذب وحد للصفحات المكتشفة.
- إبقاء رابط المصدر الرسمي وإسناد المجلس وعدم التعديل أو الإيحاء برعاية رسمية، والامتناع عن أي استخدام تجاري.
- مراجعة شروط ncosh دوريًا (آخر تعديل 03/12/2025) وإعادة التدقيق عند تغيّرها، والاعتماد على المصدر الرسمي بدل مجمّع بوادر.

## Evidence quotes

```text
# https://ncosh.gov.sa/robots.txt (HTTP 200, 75 bytes, via curl -k; curl default RC=60 unable to get local issuer certificate)
User-agent: *
Allow: /
Sitemap: https://webstg.ncosh.gov.sa/sitemap.xml
```

```text
# https://ncosh.gov.sa/ar/terms-of-use/ (HTTP 200, 156,235 bytes, last modified 03/12/2025)
استخدام أي وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح للموقع
القيام بأي إجراء يفرض تحميلاً غير معقول أو يكون حجم التحميل كبيراً أو يستخدم بصورة غير مناسبة على البنية التحتية للموقع

لا يجوز للمستخدم بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو استنساخ أو تحميل أو إعلان أو نقل أو توزيع أو تحرير أو إنشاء أعمال مشتقة من أي مواد أو محتويات من الموقع للجمهور أو لأغراض تجارية دون الحصول على الموافقة الخطية المسبقة من المجلس.
```

```text
# https://ncosh.gov.sa/en/terms-of-use/ (HTTP 200, 129,668 bytes)
Using any device, software, or procedure to intercept or attempt to intercept the proper functioning of the Website.
Performing any action that imposes an unreasonable or excessive load or uses the Website's infrastructure in an inappropriate manner.
The user may not sell, license, rent, modify, copy, reproduce, upload, display, transmit, distribute, edit, or create derivative works from any materials or content on the Website for public or commercial purposes without obtaining prior written approval from the Council.
```

```text
# https://ncosh.gov.sa/ar/privacy-and-policy/ (HTTP 200, 156,481 bytes, last modified 04/08/2026)
يحرص المجلس الوطني للسلامة والصحة المهنية على حماية سرية معلوماتك وبياناتك الشخصية عند استخدامك لمنصة المجلس أو أي من خدماته الرقمية.
```

```text
# https://bawadir.io/en/terms (HTTP 200, 23,919 bytes, Effective 29 August 2026) — GLOBAL/SHARED
8. Acceptable use — You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.
```

```text
# https://ncosh.gov.sa/ar/knowledge-center/rules-regulations/administrative-systems/ (HTTP 200, 224,897 bytes)
38 unique PDF links; sample PDF HTTP 200 application/pdf 6,420,050 bytes, starts with %PDF-1.7
# https://ncosh.gov.sa/sitemap.xml (HTTP 200, 159,813 bytes)
512 <loc> entries (39 Arabic administrative-systems details, 36 Arabic news, 28 English news; 0 PDFs)
# inspect_websites.run(--only ncosh, write=False) live: 5 pages HTTP 200, tls_insecure=true; 0 PDFs
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id ncosh
```
