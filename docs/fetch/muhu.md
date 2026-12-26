# وزارة الحج والعمرة (`muhu`) — منهج متوافق: ربط-فقط + فحص يدوي (بلا انتحال متصفح)

> تحديث امتثال 2026-12-26 بعد التدقيق (`docs/tos/muhu.md`، الحكم `conditional`).

## الموقف الامتثالي الحالي

- المضيف الوحيد: `haj.gov.sa`. جميع المسارات المستخدمة مسموحة في `robots.txt` (HTTP 200، 614 bytes، `Allow: /`، `Disallow: /api/` و`/sitecore/` فقط، بلا Crawl-delay)، وفق RFC 9309 longest-match (`/s-core/` لا يطابق `/sitecore/` ولا `/api/`).
- **أُوقف تجاوز Cloudflare 403**: كانت الواجهة تثبّت `User-Agent: Mozilla/5.0` المختصرة للالتفاف على فلتر WAF (UA كروم الكامل والـ UA الوصفي كلاهما يعيد 403). هذا انتحال ترويسة متصفح ويخالف روح شروط البوابة («الامتناع عن الوصول غير المصرح به ... أو الانتحال»)؛ **ممنوع استخدامه الآن**.
- **ال-QA الصحيح**: الجلب الآلي (إن جرى) يمر عبر `common.fetch_page` بالـ UA الوصفي الصادق `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)` مع فحص robots.txt برمجيًا، والتأخير المهذب لكل مضيف، وTLS صارم (بلا `curl -k`؛ شهادة `haj.gov.sa` سليمة `ssl_verify_result=0`).
- **عند 403**: تُقبل النتيجة كإشارة عدم إذن؛ يُسجَّل الحجب في `_data/inspection_state.json` (الحالة الحالية `failed http_403`) ويُسكت الجلب الآلي لهذا الموقع، ويُعتمد **الفحص اليدوي المؤرخ** في `_data/sweep_log.json` (آخر فحص يدوي 2026-12-21: لا تعاميم داخل النافذة). مسار الحل الدائم: طلب إذن/قناة رسمية/API key من الوزارة.
- **واجهتا `/s-core/customApi` أُزيلتا مؤقتًا** من `fetch_urls` (`Document-Library/GetAll` و`News/GetAll`): اكتُشفتا من حزمة JavaScript وغير موثقتين كواجهة عامة، وتعليق robots يذكر «APIs and system paths excluded»، فلم يُتأكد إذن استخدامهما آليًا. لا يُعاد استخدامهما إلا بعد تأكيد/إذن رسمي من الوزارة.
- **الأرشيف رابط-فقط (link-only)**: لا تنزيل ولا إعادة استضافة لأي PDF أو لقطات HTML (الموقع يعلن «جميع الحقوق محفوظة لوزارة الحج والعمرة»). أي عنصر مستقبلي: رابط المصدر الرسمي + إسناد صريح لوزارة الحج والعمرة + رقم/تاريخ الوثيقة، دون تعديل العناوين/النصوص. عند إعادة استخدام بيانات مفتوحة: عدم التحريف + الإشارة إلى البوابة ورابطها (شروط سياسة البيانات المفتوحة).

## الطريقة الموصى بها (متوافقة)

1. **الفحص اليدوي الدوري** لصفحات الوثائق الرسمية (افتحها في متصفح، لا تنزّل ملفات):
   - <https://haj.gov.sa/ar/About-the-ministry/Regulations-and-Rules>
   - <https://haj.gov.sa/ar/About-the-ministry/Regulations-and-Rules/Procedures-of-the-Committee-for-Reviewing-Violations-of-Domestic-Hajj-Services>
   - <https://haj.gov.sa/ar/About-the-ministry/Regulations-and-Rules/Instruction-Manual-Regulating-Hajj-Affairs-for-the-Year-1443-AH>
   - <https://haj.gov.sa/ar/About-the-ministry/Regulations-and-Rules/Security-Clearance-for-Companies-and-Institutions-Operating-in-Services-Rajab-1437-AH>
2. **فهرس احتياطي للاكتشاف فقط**: `https://haj.gov.sa/sitemap.xml` (معلن في robots.txt؛ لا زحف شامل — 4,830 رابطًا).
3. **إن سُمح آليًا مستقبلًا** (إذن رسمي + زوال حجب Cloudflare للـ UA الصادق): الجلب عبر `common.fetch_page` فقط (فحص robots + تأخير + TLS صارم)، بأقل عدد طلبات، مع `Accept: application/json` عند اللزوم، وبلا أي ترويسة متصفح.

## أدلة المدقق (2026-12-26)

- `robots.txt`: HTTP 200 text/plain 614 bytes؛ ثلاث مجموعات (Googlebot/Bingbot/*) متطابقة؛ `Allow: /`؛ بلا Crawl-delay؛ `Sitemap: https://haj.gov.sa/sitemap.xml`.
- اختبار UA/Cloudflare: `Mozilla/5.0` → 200 (كان الالتفاف)، Chrome/122 الكامل → 403، `t3meem-archive/1.0` → 403. النتيجة: الحجب قائم للـ UA الصادق؛ القاعدة «لا انتحال + قبول 403 + فحص يدوي».
- روابط PDF: ملفا «إجراءات لجنة النظر في مخالفات خدمة حجاج الداخل» و«التصريح الأمني ... رجب 1437هـ» يعملان `application/pdf` تحت `https://haj.gov.sa/s-core/-/media/...`؛ أما رابط كتيب التعليمات 1443هـ تحت `/-/media/...` فيعيد soft-404 (HTML 200) وقد **أُزيل من `discovered`**، وصُحّ رابط الإجراءات إلى المسار `/s-core/-/media/...`. تحقق دائمًا من `content-type: application/pdf` قبل أي استخدام.
- الشروط: <https://haj.gov.sa/ar/policies-and-regulations> و<https://haj.gov.sa/en/policies-and-regulations> — لا منع صريح للحصد، لكن منع الاعتراض/تعطيل التشغيل/الوصول غير المصرح/الانتحال؛ التذييل «جميع الحقوق محفوظة».
- الأرشيف: لا توجد أي عناصر muhu معاد استضافتها (`circulars.json`/`manual_items.json` خالية)، ولا feeds، ولا ظهور في bawadir/arbiter/rufof — لا إجراء GLOBAL/SHARED.

## القيود

- حجب Cloudflare 403 ساري على الـ UA الصادق حاليًا؛ لا توسيع للجلب الآلي قبل حل مسألة UA/الإذن.
- الواجهتان `/s-core/customApi` معطلتان حتى إذن رسمي؛ قد تتغير مسارات/حقول الموقع دون إشعار.
- لا خلاصة RSS/Atom حقيقية؛ الصفحات القائمة تُرسم عبر JavaScript.
- `Category` في واجهة المكتبر (إن عادت بإذن) يتطلب GUID، و`Sortby=DATE_DESCENDING` على الأخبار يعيد 500 — معلومات تاريخية فقط.

## أمر الإثبات

إثبات بروفايل الجلب (بنيوي، دون طلبات حية لأن جدار Cloudflare يعيد 403 للـ UA الصادق حاليًا — القاعدة: لا جلب آلي عند الحجب):

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id muhu
# -> [OK ] muhu (وزارة الحج والعمرة) | PROFILES: total=1 passed=1 failed=0 live=False
```

وإثبات بروفايل شروط الاستخدام:

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id muhu
```

يُعاد تشغيل `verify_site_profile.py --repo . --id muhu --live` فقط بعد إذن رسمي/زوال حجب Cloudflare للـ UA الصادق `t3meem-archive/1.0`.
