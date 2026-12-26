# هيئة تطوير بوابة الدرعية (`dgda`) — blocked / link-only (لا جلب آلي)

## الحالة الحالية: محظور آليًا

**الاستراتيجية:** `blocked` — `automated_disabled=true`، `compliance_blocked=true`، `fetch_urls=[]`

رغم أن robots.txt على `www.dgda.gov.sa` يسمح بالزحف (Allow: /)، فإن «الشروط والأحكام» الرسمية
(<https://www.dgda.gov.sa/ar/terms-and-conditions> و<https://www.dgda.gov.sa/en/terms-and-conditions>)
تمنع صراحةً في «إجراءات محظورة» البند (أ): «الدخول إلى موقعنا الإلكتروني أو استخدامه عن طريق أي
برنامج آلي أو نظام خبير أو وكيل إلكتروني أو "روبوت"»، وتمنع إعادة النشر/التوزيع/العرض العلني/
التعديل/إنشاء أعمال مشتقة دون إذن، وتقصر الاستخدام على الاستخدام المحلي والخاص.

وبناءً عليه:

- **ممنوع** أي جلب آلي (بما فيه واجهة `/api/news-articles` وصفحات المركز الإعلامي) حتى صدور
  إذن كتابي صريح من الهيئة يسمح بالوصول الآلي والأرشفة/النشر.
- المضيفان `dgda.gov.sa` و`www.dgda.gov.sa` مدرجان في `_data/compliance_blocklist.json`؛
  `common.fetch_page` يرفضهما برمجيًا (blocklist + robots) ولا يمكن任何 script绕过.
- `dgda` خارج دورة الفحص الآلي (`inspect_websites.py` / `monitor.py` / `verify_site_profile.py --live`
  / `probe_authorities.py`)؛ الفحص اليدوي الموثق فقط (انظر `_data/sweep_log.json`).
- لا يُنزل ولا يُؤرشف أي HTML/PDF/صور من الموقع، ولا تُنشأ نسخ محلية قابلة لإعادة التوزيع.
  أي إشارة تبقى **رابط المصدر الرسمي فقط** مع إسناد «هيئة تطوير بوابة الدرعية (DGDA)»
  وبيانات وصفية/مقتطف قصير عند الإذن، مع منع التأطير (framing) أو التعديل أو الاستخدام التجاري.
- صفحة البيانات المفتوحة `/ar/open-data` **ليست** ترخيصًا لأخبار/صفحات الموقع؛ البيانات المفتوحة
  منصة منفصلة عبر البوابة الوطنية للبيانات المفتوحة بشروط ترخيص خاصة بها.
- لا يُعتمد على `/api/news-articles` غير الموثقة؛ في حال الحاجة لخدمة عامة يُنسّق مع الهيئة
  لواجهة/إذن رسمي موثق بشروط API مكتوبة.

## ما يلزم قبل أي تشغيل آلية مستقبلًا

1. مخاطبة الهيئة رسميًا (عبر قنوات الاتصال في صفحة الشروط) لطلب إذن كتابي مسبق للوصول الآلي
   (المركز الإعلامي/الأخبار) ولأي إعادة نشر/توزيع/عرض علني؛ توثيق الإذن أو الرفض في
   `_data/fetch_profiles/dgda.json` و`_data/tos_profiles/dgda.json`.
2. عند منح الإذن: وكيل وصفي `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)`
   بدل انتحال متصفح، وفحص robots.txt وفق RFC 9309 واحترام Crawl-delay، TLS صارم بلا `curl -k`،
   وإبقاء السجلات link-only (رابط المصدر + الإسناد).

## روابط المصدر الرسمية (للاستشهاد فقط — دون تنزيل)

- الموقع الرسمي: <https://www.dgda.gov.sa/ar/>
- المركز الإعلامي: <https://www.dgda.gov.sa/ar/media-room>
- الشروط والأحكام: <https://www.dgda.gov.sa/ar/terms-and-conditions>
- أمر ملكي بتعديل المسمى (2026-11-29): <https://www.dgda.gov.sa/ar/media-room/ro-renames-dgda-to-dda-2026>
- إعلان تأجيل إخلاء العقارات (2024-04-03): <https://www.dgda.gov.sa/ar/media-room/an-important-announcement-regarding-the-postponement-of-the-expropriation>
- بدء إجراءات نزع الملكية — الخزامى/النخيل/عرقة (2021-06-25): <https://www.dgda.gov.sa/ar/media-room/announcement-on-the-start-of-expropriation-of-areas-within-the-districts-of-khozama-nakheel-irqah>
- بدء إجراءات نزع الملكية — حي الفيصلية (2020-04-07): <https://www.dgda.gov.sa/ar/media-room/announcement-on-the-start-of-expropriation-within-alfaisaliyah-districts-in-diriyah-area>

## أمر الإثبات

لا يُشغَّل `verify_site_profile.py --live` لـ dgda (محجوب). التحقق من الحالة محليًا:

```bash
python3 -c "import json; p=json.load(open('_data/fetch_profiles/dgda.json')); assert p['strategy']=='blocked' and p['automated_disabled'] and p['compliance_blocked'] and p['fetch_urls']==[]; print('dgda blocked OK')"
```
