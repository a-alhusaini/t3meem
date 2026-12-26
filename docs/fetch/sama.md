# البنك المركزي السعودي (sama) — موقوف آليًا لأسباب امتثال (link-only)

## الحالة: BLOCKED — لا جلب آلي
`rulebook.sama.gov.sa` مدرج في `_data/compliance_blocklist.json`، والبروفايل
`_data/fetch_profiles/sama.json` مضبوط على `strategy="blocked"` مع
`fetch_urls=[]` و`automated_disabled=true` و`compliance_blocked=true`،
والجهة `sama` في `_data/authorities.json` مضبوطة على `automated=false`.

**السبب:** `robots.txt` يعيد HTTP 200 بـ «User-agent: * / Disallow: /»
(مع Allow فقط لمجموعات GoogleBot)، ووكيلنا الوصفي `t3meem-archive/1.0`
لا يطابق GoogleBot، لذا جميع المسارات المستخدمة في البروفايل محظورة وفق
RFC 9309 longest-match:

- `https://rulebook.sama.gov.sa/ar/تعاميم-البنك-المركزي` (صفحة القائمة)
- `https://rulebook.sama.gov.sa/ar/node/<id>` (صفحات التعاميم)
- `https://rulebook.sama.gov.sa/sites/default/files/...` (ملفات PDF)
- `https://rulebook.sama.gov.sa/{ar,en}/rss.xml` و`sitemap.xml` و`jsonapi`

إضافة إلى ذلك تقيّد شروط استخدام موقع البنك المركزي النسخ/التحميل
والإعادة النشر بالنطاق الشخصي/المنشأة وبلا كسب تجاري.

## الطريقة المتفقدة
1. **لا يُجلب أي مسار آليًا.** `common.fetch_page` يفحص الـ blocklist وrobots.txt
   قبل أي طلبشبكي، وأي محاولة لجلب rulebook.sama.gov.sa تُرفض بـ
   `compliance_blocked`. السكربتات (monitor/coverage_audit/audit_gaps)
   لا تحاول الجلب أصلًا وتسجّل «موقوف امتثالًا».
2. **الفحص يدوي** وأُسجل في `_data/sweep_log.json` مع الاعتماد على
   القنوات الرسمية المسموحة مستقبلًا (أي API/خلاصة رسمية獲得 إذن) —
   لا زحف إلى مسارات Disallowed.
3. **الأرشيف link-only فقط:** بيانات وصفية + رابط المصدر الرسمي
   `https://rulebook.sama.gov.sa/ar/node/<id>` + إسناد «البنك المركزي
   السعودي». العنصران المؤرشفان `sama-circulars-11111/11112` في
   `_data/arbiter_items.json` مُجزّآن إلى رابط/ملخص (pdf/html/img = null).
   لا إعادة استضافة عامة لـ PDF أو لقطات HTML كاملة دون موافقة خطية
   مسبقة وفق بند حقوق النشر في شروط الاستخدام.
4. **لا استخدام تجاري ولا إعادة توزيع للجمهور** دون إذن كتابي.

## الاستئناف (بعد إذن فقط)
لا يُستأنف الجلب إلا بعد تغيير robots.txt لدى البنك المركزي أو الحصول على
إذن كتابي صريح. عندها: طلب واحد للقائمة مع كاش 900 ثانية وretries=1،
تأخير مهذب بين الطلبات، وحد أقصى للصفحات المكتشفة، ولا تتبع 689 رابط
node ولا تنزيل PDF تلقائيًا.

## أمر الإثبات (يدوي، غير آلي)
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id sama
```
بدون `--live` (أي فحص حي لمسارات محظورة ممنوع).

## مرجع التدقيق
`docs/tos/sama.md` و`_data/tos_profiles/sama.json` (للقراءة فقط — أدلة الحكم noncompliant).