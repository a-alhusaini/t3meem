# جريدة أم القرى (uqn) — محظور آليًا: link-only فقط

## الحالة
**Blocked — لا يجوز أي وصول آلي.** شروط الاستخدام في
<https://www.uqn.gov.sa/terms-and-conditions> تحظر صراحةً «استخدام عملية آلية
لمعالجة، مراقبة، نسخ، استخراج أي صفحات… دون الحصول على الموافقة الخطية المسبقة»،
ومنع robots.txt في <https://www.uqn.gov.sa/robots.txt> المسارين
`/pdf-download/` و`/cdn/?url=uploads/pdf/...pdf`. لذلك:

- البروفايل `_data/fetch_profiles/uqn.json`: `strategy=blocked`,
  `fetch_urls=[]`, `automated_disabled=true`, `compliance_blocked=true`.
- المضيفان `uqn.gov.sa` و`www.uqn.gov.sa` (ومضيفات فرعية تابعة لها، مثل `portal.uqn.gov.sa`)
  مدرجان في `_data/compliance_blocklist.json`؛ أي طلب عبر `common.fetch_page`
  أو `check_url_compliance` يُحجب.
- `uqn_issue.py` و`inspect_websites.py` و`verify_site_profile.py` لا تجلب
  `/pdf-download/` ولا `/digital` ولا RSS anymore؛ أي مسار جلب فعلي محجوب.
- `bawadir_probe.py` معطّل (bawadir.io ToS §8(b)) و`_data/bawadir_window.json`
  لا يعتمد على uqn.

## الطريقة الممتثلة (المعتمدة حاليًا)
1. **بدون جلب**: تُدرج أعداد أم القرى كسجلات **link-only** في
   `_data/manual_items.json` / `_data/arbiter_items.json`:
   `pdf=null`, `html=null`, `img=null`, مع `link_only=true` ورابط المصدر الرسمي
   (مثل `https://www.uqn.gov.sa/decisions-and-regulations/<id>` أو
   `https://portal.uqn.gov.sa/digital?date=YYYY-MM-DD`).
2. **إسناد إلزامي**: ذكر «جريدة أم القرى (الجريدة الرسمية)» كمصدر في كل سند،
   مع عدم الإيحاء برعاية رسمية وعدم تعديل المحتوى.
3. **لا إعادة استضافة**: ممنوع تنزيل أو إعادة نشر ملفات PDF أو لقطات HTML
   لأعداد الجريدة في `assets/` دون إذن خطي مسبق.
4. **استخدام غير تجاري** فقط.

## في حال الحصول على إذن خطي
عند استلام موافقة خطية مسبقة من جريدة أم القرى: يُسجَّل نص الإذن وتاريخه في
ملف التدقيق `_data/tos_profiles/uqn.md`-المرفق بالقرار، ويُحدَّث البروفايل
(`strategy`، `fetch_urls`) والحكم، مع بقاء الالتزامات: robots.txt، معرّف
`UA=t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)`، TLS صارم،
تأخير مهذب، طلبات متسلسلة، TTL=900s وretries=1.

## ملاحظة التقييم
- `Crawl-delay: 25` في robots.txt يخص `Twitterbot` فقط ولا ينطبق على معرّفنا
  الصريح؛ لا توجد عقوبة تأخير لمجموعة `User-agent: *`.
- تم تعطيل السقوط الصامت إلى `curl -k` (insecure_fallback) لهذا الموقع؛
  التثبيت يتم بسلسلة شهادات صارمة.

## أمر الإثبات (يدوي/بموافقة خطية فقط)
```bash
# لا يُنفَّذ حاليًا: أي فحص حي لـ uqn.gov.sa محظور آليًا
# python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id uqn --live
```
