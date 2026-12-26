# ToS & robots audit — ncosh (المجلس الوطني للسلامة والصحة المهنية)

- **id:** `ncosh`
- **authority:** المجلس الوطني للسلامة والصحة المهنية (NCOSH)
- **listing:** https://ncosh.gov.sa/ar
- **audited:** 2026-12-26
- **verdict:** **noncompliant** (aggregator ToS violation via bawadir.io; risk on official-site terms/TLS/UA)

## Approach

راجعنا `_data/fetch_profiles/ncosh.json`، `docs/fetch/ncosh.md`، مدخل الجهة في `_data/authorities.json`، `_data/feeds.json` (لا يوجد ncosh)، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، وجميع السكربتات ذات الصلة: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، و`bawadir_probe.py` (المجمّع الذي أُضيف ncosh من لقطته)، إضافة إلى فحص مرجعي لـ arbiter/rufof. فُحصت الحالة الحية عبر `curl -k`/Python لأن شهادة ncosh.gov.sa تنقصها سلسلة وسيطة.

**جرد المصادر المستخدمة فعليًا:**
- `ncosh.gov.sa` (HTML ثابت): `/ar` (الإدراج)، `/ar/knowledge-center/rules-regulations/administrative-systems/` (38 بطاقة و38 رابط PDF فريد)، `/ar/media-center/news/` و`?pageNo=1..4`، و`/sitemap.xml` (512 `<loc>`؛ 78 تحت administrative-systems و64 أخبار؛ لا يسرد PDFs). لا RSS/Atom ولا JSON/API ولا SharePoint `_api` ولا Next `_next/data` ولا Strapi.
- `ncosh.gov.sa/media/...pdf` (38 ملفًا مكتشفًا؛ عيّنة حية: HTTP 200 application/pdf 6,420,050 bytes).
- `webstg.ncosh.gov.sa` و`www.ncosh.gov.sa`: مضيفان مشار إليهما/مفحوصان فقط (robots 200) وغير مستخدمين في السكربتات.
- `bawadir.io`: `https://bawadir.io/en/regulators` و`/en/regulators/ncosh?from=...&to=...&sort=newest` عبر `bawadir_probe.py`، ولقطة `_data/bawadir_window.json` (7 إصدارات ncosh نوعها Press Release) التي يقرأها `coverage_audit.py`.
- `law.arbiter.sa` و`rufof.com`: لا يُستخدمان لـ ncosh (لا عناصر ncosh في arbiter_items/circulars؛ watch_indexes يغطي خمس جهات أخرى).

## Robots.txt

- `https://ncosh.gov.sa/robots.txt`: HTTP 200 `text/plain` بحجم 75 bytes (فقط مع `-k`؛ curl الافتراضي يفشل RC=60 بسبب سلسلة TLS ناقصة):

```text
User-agent: *
Allow: /
Sitemap: https://webstg.ncosh.gov.sa/sitemap.xml
```

- لا توجد أي قاعدة `Disallow` ولا `Crawl-delay`. وفق RFC 9309 (longest-match) فإن `Allow: /` يطابق كل مسارات ncosh المستخدمة (الصفحة الرئيسية، الأنظمة، الأخبار وترقيمها، sitemap.xml، PDFs) لكلٍّ من `common.UA` و`User-Agent: Mozilla/5.0` (مجموعة `*`). **لا يوجد مسار مستخدم محظور في robots.txt.**
- المضيفان `webstg.ncosh.gov.sa` و`www.ncosh.gov.sa` يعيدان نفس robots.txt (200، 75 bytes)؛ `webstg.ncosh.gov.sa/sitemap.xml` يعيد 200 application/xml بحجم 144,528 bytes. البروفايل يستخدم `ncosh.gov.sa/sitemap.xml` لا المضيف القديم.
- `https://bawadir.io/robots.txt`: HTTP 200 `text/plain` 4,099 bytes. مجموعة `User-agent: *` فيها `Allow: /` و`Disallow` لـ `/api/`، `/en/signin`، `/ar/signin`، `/en/browse?`، `/ar/browse?`، `/*?*partial=`، `/*?*count=`؛ لا `Crawl-delay`. مسار `/en/regulators/ncosh?from=...&to=...&sort=newest` **مسموح في robots.txt** لكنه محظور تعاقديًا في شروط الخدمة.

## Terms of Service

**ncosh.gov.sa — شروط الاستخدام** (`https://ncosh.gov.sa/ar/terms-of-use/`، HTTP 200، 156,235 bytes، آخر تعديل 03/12/2025؛ ونسخة إنجليزية `https://ncosh.gov.sa/en/terms-of-use/` HTTP 200):

- لا يوجد نص يمنع الحصد/الزحف الآلي صراحةً.
- «قيود الاستخدام» تمنع:
  - «استخدام أي وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح للموقع»
  - «القيام بأي إجراء يفرض تحميلاً غير معقول أو يكون حجم التحميل كبيراً أو يستخدم بصورة غير مناسبة على البنية التحتية للموقع»
  - «إنشاء أي روابط إلكترونية خاصة بموقع المجلس أو عرضها أو وضعها في أي موقع، ما عدا وضع الروابط الخاصة بالخدمات في مواقع لا تتعارض في أهدافها وتوجهها العام مع أهداف وسياسات وأطر عمل الخدمات الإلكترونية التابعة للمجلس»
- «حقوق الملكية» تمنع صراحةً: «لا يجوز للمستخدم بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو استنساخ أو تحميل أو إعلان أو نقل أو توزيع أو تحرير أو إنشاء أعمال مشتقة من أي مواد أو محتويات من الموقع للجمهور أو لأغراض تجارية دون الحصول على الموافقة الخطية المسبقة من المجلس.»
- النسخة الإنجليزية تؤكد: "The user may not sell, license, rent, modify, copy, reproduce, upload, display, transmit, distribute, edit, or create derivative works from any materials or content on the Website for public or commercial purposes without obtaining prior written approval from the Council."
- **سياسة الخصوصية** (`https://ncosh.gov.sa/ar/privacy-and-policy/`، HTTP 200، آخر تعديل 04/08/2026): تخص البيانات الشخصية والكوكيز، ولا تتضمن حظر حصد آلي.

**bawadir.io — Terms of Service** (`https://bawadir.io/en/terms`، HTTP 200، 23,919 bytes، Effective 29 August 2026):

> 8. Acceptable use — You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.

**arbiter / rufof:** `https://law.arbiter.sa/terms` و`/ar/terms` أعادا 404 (الخصوصية 200، بلا بند حصد واضح في الفحص المرجعي)؛ `https://rufof.com/terms` يعيد 301 و`/privacy` 404. لا يُستخدم أي منهما لـ ncosh.

## Findings

1. **Robots الرسمي متسامح:** كل مسارات ncosh المستخدمة مسموحة (`Allow: /`)، بلا `Crawl-delay`، وrobots/sitemap/الصفحات كلها 200.
2. **TLS غير متحقق:** `common.fetch_page` يسقط تلقائيًا إلى `curl -k` لأن سلسلة الشهادة ناقصة؛ هذا تعطيل دائم للتحقق TLS في كل طلبات ncosh (و`inspection_state` يسجل `tls_insecure: true`).
3. **User-Agent غير وصفي:** البروفايل يرسل `User-Agent: Mozilla/5.0` (يتغلب على `common.UA` الذي هو Chrome 122)، أي متصفح مزيف بدل معرّف وصفي مثل `t3meem-archive/1.0`.
4. **لا احترام برمجي لـ robots/Crawl-delay:** لا `common.py` ولا `inspect_websites.py` يقرآن robots.txt؛ السماح الحالي صدفةً متوافق، لكن غياب الفحص مخاطرة مستقبلية.
5. **سلوك رسمي خفيف:** `inspect_websites.py`/`monitor.py` (threads=12 على مستوى الجهات، طلب متسلسل لكل جهة، follow=2) يزور ~3-6 صفحات HTML لكل دورة ncosh مع كاش 900 ثانية وretries=1؛ `EXCLUDE_EXT` يمنع تنزيل PDF تلقائيًا. لا WAF/CAPTCHA/login bypass ولا endpoints داخلية غير موثقة.
6. **حقوق النشر الرسمية:** لا يوجد ترخيص إعادة نشر؛ شرط حقوق الملكية يمنع نسخ/تحميل/نشر المحتوى للجمهور أو تجاريًا دون موافقة خطية مسبقة. المشروع حاليًا لم يؤرشف أي عنصر ncosh (`_data/circulars.json` و`manual_items.json` بلا ncosh، ولا ملفات ncosh في `assets/`)، لكن البروفايل يوسم 38 PDF و`manual_items` قد تضيف أصولًا كاملة لاحقًا.
7. **مخالفة شروط المجمّع (السبب المباشر للحكم):** `bawadir_probe.py` يسحب `bawadir.io/en/regulators` و`/en/regulators/<id>` آليًا عبر `common.fetch` و`ThreadPoolExecutor(8)` — بما فيه `regulator=ncosh` — بينما البند 8(b) من شروط بوادر يمنع صراحةً «scrape, crawl, or use any robot or automated means». كذلك لقطة `_data/bawadir_window.json` (7 إصدارات ncosh) تُستخدم في `coverage_audit.py`، والبند 8(a) يمنع النسخ/إعادة النشر/التوزيع خارج الاستخدام الداخلي.
8. **لا إعادة استضافة حالية لـ ncosh:** لا محتوى ncosh منشور في الأرشيف/الأصول؛ المخالفة القائمة هي استمرار زحف بوادر.

## Verdict

**noncompliant** — مسارات ncosh.gov.sa الرسمية مسموحة في robots.txt والسلوك الحالي خفيف ومُسنَد، **لكن** المشروع يستخدم `bawadir_probe.py` للزحف الآلي إلى `bawadir.io` (بما فيه ncosh) ويحفظ لقطته، بينما شروط خدمة بوادر (المادة 8(b)) تمنع الحصد الآلي صراحةً و(المادة 8(a)) تقيّد النسخ وإعادة التوزيع. وجود تعارض صريح مع شروط مجمّع مستخدم يوجب `noncompliant` وفق قواعد التصنيف. تُضاف مخاطر رسمية قائمة (UA مزيف، TLS `-k`، حظر النسخ/النشر دون موافقة، غياب فحص robots برمجيًا) تحتاج معالجة.

## Required changes / Mitigations

**مطلوب (لإزالة عدم الامتثال):**
1. إيقاف `bawadir_probe.py` وعدم أي سحب/زحف آلي لـ `bawadir.io`؛ إن لزم استخدام بوادر مستقبلًا فيجب موافقة خطية/اتفاقية من `hello@bawadir.io` تسمح بذلك.
2. إزالة الاعتماد على `_data/bawadir_window.json` في `coverage_audit.py` لصالح المصدر الرسمي `ncosh.gov.sa` والسجل اليدوي `_data/sweep_log.json`، وعدم نسخ/إعادة نشر/توزيع محتوى بوادر (المادة 8(a)).
3. قبل أي أرشفة/إعادة استضافة لـ PDF أو لقطات HTML من ncosh: الاكتفاء بالرابط الرسمي والوصف والإسناد، أو الحصول على موافقة خطية مسبقة من `OSHcare@ncosh.gov.sa` (بند حقوق الملكية).

**تخفيفات مطلوبة للسلوك الرسمي (تُنفّذ في مراجعة لاحقة؛ لم تُعدّل في هذه المهمة):**
- استبدال `User-Agent: Mozilla/5.0` بمعرّف وصفي مع جهة اتصال، وإضافة احترام `robots.txt`/`Crawl-delay` في `common.fetch_page`.
- تقييد سقوط TLS `-k` وتوثيقه/تثبيت السلسلة الوسيطة بدل تعطيل التحقق صامتًا.
- الإبقاء على المعدل المنخفض (~3-6 طلبات HTML/دورة، كاش 900s، retries=1، بلا PDF تلقائي) وإضافة تأخير مهذب وحد لعدد الصفحات المكتشفة.
- إبقاء الإسناد الرسمي ورابط المصدر وعدم التعديل أو الإيحاء برعاية رسمية، والامتناع عن أي استخدام تجاري.

## Evidence quotes

```text
# https://ncosh.gov.sa/robots.txt (HTTP 200, 75 bytes, via curl -k; curl default RC=60)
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
The user may not sell, license, rent, modify, copy, reproduce, upload, display, transmit, distribute, edit, or create derivative works from any materials or content on the Website for public or commercial purposes without obtaining prior written approval from the Council.
```

```text
# https://bawadir.io/en/terms (HTTP 200, 23,919 bytes, Effective 29 August 2026)
8. Acceptable use — You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.
```

```text
# https://ncosh.gov.sa/ar/knowledge-center/rules-regulations/administrative-systems/ (HTTP 200, 224,897 bytes)
38 unique PDF links; sample PDF HTTP 200 application/pdf 6,420,050 bytes, starts with %PDF-
# https://ncosh.gov.sa/sitemap.xml (HTTP 200, 159,813 bytes)
512 <loc> entries (78 administrative-systems, 64 news); no PDFs listed
# https://bawadir.io/robots.txt (HTTP 200, 4,099 bytes)
User-agent: *
Allow: /
Disallow: /api/
Disallow: /en/signin
Disallow: /ar/signin
Disallow: /en/browse?
Disallow: /*?*partial=
Disallow: /*?*count=
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id ncosh
```
