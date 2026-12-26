# تدقيق شروط الاستخدام وrobots — الهيئة العامة للمعارض والمؤتمرات (`scega`)

## Approach

فُحص الموقع الرسمي `https://www.scega.gov.sa/` حيًا بتاريخ 2026-12-26 باستخدام `curl` وPython، وشمل:
- البروفايل `_data/fetch_profiles/scega.json` (استراتيجية `json-api`) و`docs/fetch/scega.md`.
- مدخل `scega` في `_data/authorities.json` (الإدراج `https://www.scega.gov.sa/` مع ملاحظة تصحيح المضيف القديم).
- السكربتات `common.py` و`inspect_websites.py` و`verify_site_profile.py` و`monitor.py` و`coverage_audit.py` و`probe_authorities.py` و`_data/feeds.json`.
- جرد المصادر الحية: `fetch_urls` الخمسة هي `/api/News` و`/api/News/GetActiveOrHomeShownServicesAsync?IsActive=true&IsHomeShow=true` و`/api/file-configuration` و`/instructions-for-services` و`/assets/i18n/ar.json`. وثّق البروفايل أيضًا `POST /api/News/GetWithPaging` و`/api/News/{id}` و`/api/open-data-libarary` و`/api/mainservice/GetAllMainServiceWithItsSubService` و`/api/about-us` و`/api/events` و`/api/faqs/GetActiveServicesAsync?isActive=true`، وروابط تنزيل PDF كاملة عبر `/api/fileupload/Download?AttachmentsId=...` (184,660 و703,669 و49,876,126 بايت)، وصفحات `/h-news-details/{id}` و`/instruction-details*`. جميعها على المضيف الوحيد `www.scega.gov.sa`. لا RSS/Atom/sitemap (`/api/rss` و`/api/feed` و`/api/atom` و`/api/sitemap.xml` تعيد 404؛ `/rss.xml` و`/feed` و`/sitemap.xml` تعيد قوقعة SPA)، ولا مدخل `scega` في `feeds.json`، ولا SharePoint `_api` ولا Next.js `_next/data` ولا Strapi ولا search proxy.
- التحقق من المضيف القديم `scega.gov.sa`: يفشل TLS (`curl (60) no alternative certificate subject name matches target hostname 'scega.gov.sa'`)، وحتى مع `-k` يفشل (`(56) OpenSSL SSL_read: unexpected eof while reading`). المضيف `eservices.scega.gov.sa` منفصل (200 HTML) وغير مستخدم.
- التحقق من المجمّعات: لا يظهر `scega` في `_data/bawadir_window.json` ولا `_data/arbiter_items.json` ولا `_data/watch_state.json`، ومدخل `authorities.scega` بلا `bawadir_id`؛ لا توجد مكوّنات aggregator ولا مسألة GLOBAL/SHARED.

## Robots.txt

`GET https://www.scega.gov.sa/robots.txt` يعيد **HTTP 200** لكن `Content-Type: text/html` والجسم المفكوك **30,743 بايت** (Content-Length 4,865 مضغوط، `Last-Modified: Sun, 20 Dec 2026 15:46:27 GMT`، sha256 `656e2f108b4469c52467f96dae3a4edf6a52e62679390a021f9c5f6c7edb0b70`) وهو قوقعة Angular SPA:

```html
<!DOCTYPE html>
<html lang="ar" dir="rtl" data-beasties-container>
<title>الهيئه العامه للمعارض و المؤتمرات</title>
```

النتيجة نفسها مع `common.UA` (Chrome/122) و`curl/8.0` و`t3meem-archive/1.0`؛ و`/en/robots.txt` و`/robots` و`/sitemap.xml` و`/rss.xml` و`/feed` تعيد القوقعة نفسها، بينما `/api/robots.txt` يعيد **HTTP 404** بجسم فارغ. لا يحتوي الملف أي قاعدة `Allow`/`Disallow` ولا `Crawl-delay`. وفق RFC 9309 لا توجد قاعدة تحظر أي مسار من المسارات المستخدمة؛ لكن `robots.txt` غير مهيأ أصلًا (يعيد HTML بدل نص robots)، وغيابه لا يلغي الشروط التعاقدية. لا يوجد مسار robots-disallowed.

## Terms of Service

الشروط الرسمية متاحة رغم أن مسارات الصفحات قوقعة SPA:
- `/terms-condition` تعرض `GET https://www.scega.gov.sa/api/terms-and-conditions/GetActiveTermsAndCondition` → **HTTP 200** `application/json` **9,825 بايت**، 6 بنود (ids 7–12).
- `/secure-usage-policy` تعرض `SAFE_USAGE_POLICY` من `https://www.scega.gov.sa/assets/i18n/ar.json` (**HTTP 200** JSON **225,361 بايت**، 506 مفاتيح).
- `/privacy` تعرض `GET https://www.scega.gov.sa/api/privacy-policy/GetActiveAsync?isActive=true` (**HTTP 200** JSON **17,483 بايت**، 10 أقسام).
- `/data-usage-policy` تعرض `POLICY` (سياسة استخدام البيانات المفتوحة).
- النسخة الإنجليزية `/assets/i18n/en.json` (**HTTP 200** 174,277 بايت) تؤكد النصوص.

النصوص الحرفية ذات الصلة:

```text
# https://www.scega.gov.sa/terms-condition (البند 11: حقوق النشر والملكية الفكرية)
2- لا يحق لمستخدم الموقع نسخ أو طباعة أو تحميل أي من محتويات هذا الموقع إلا للاستعمال الشخصي
أو للاستعمال داخل الشركة أو الجهة التي يعمل فيها المستخدم، ويجب أن تحتفظ أي نسخ تتم لهذا الغرض
بجميع علامات وإشعارات حقوق النشر والملكية للهيئة.
3- يحظر على مستخدم الموقع نسخ أو حفظ أي جزء من هذا الموقع أو محتوياته في أي موقع آخر أو حفظه
في أي نظام إلكتروني عام أو خاص لاستخلاص البيانات دون موافقة خطية مسبقة من الهيئة العامة
للمعارض والمؤتمرات ... وتعد العلامات التجارية والشعارات المعروضة على هذا الموقع ملكًا للهيئة
العامة للمعارض والمؤتمرات، ولا يحق للمستخدم نسخ أو استخدام هذه العلامات بدون موافقة خطية
مسبقة من الهيئة.

# English
The site user is prohibited from copying or saving any part of this site or its contents on any
other site or saving it in any public or private electronic system to extract data without prior
written approval from the General Authority for Exhibitions and Conferences.

# https://www.scega.gov.sa/secure-usage-policy (SAFE_USAGE_POLICY)
الموقع الإلكتروني متاح لاستخدامك الشخصي ...
5.2.1 يجب على المستخدمين الامتناع عن: ... تعطيل أي جانب من جوانب الخدمة أو القيام بأي تصرف
يضع حملاً غير مناسب أو مفرط على الموقع. ... المساهمة في أو استخدام الموقع للوصول إلى أي خدمة
أو نظام أو البحث في نقاط الضعف فيه دون تصريح ...
5.3.1 يُمنع نسخ أو نقل محتويات الموقع.
5.3.2 يُسمح بوضع روابط للمواقع التابعة للهيئة بشرط عدم التعارض مع أهدافها ...
5.9.1 تُحظر أي تعديلات على محتويات الموقع دون الحصول على إذن خطي مسبق من الهيئة.

# https://www.scega.gov.sa/data-usage-policy (POLICY — البيانات المفتوحة فقط)
يجب على المستخدم عدم تحريف أو تعديل هذه البيانات أو مصدرها.
يجب ‌ألا تستخدم هذه البيانات في أغراض سياسية أو لدعم نشاط غير مشروع ...
يجب الإشارة للهيئة العامة للمعارض والمؤتمرات عند استخدام بياناتها في قسم المراجع أو بتضمين
رابط للمصدر، للمحافظة على الملكية الفكرية للهيئة.
```

لا يرد لفظ bots/crawling/scraping حرفيًا، لكن منع «نسخ أو حفظ أي جزء من هذا الموقع أو محتوياته في أي موقع آخر أو حفظه في أي نظام إلكتروني عام أو خاص لاستخلاص البيانات دون موافقة خطية مسبقة» (البند 11/3) ومنع «نسخ أو نقل محتويات الموقع» (5.3.1) يغطيان صراحةً استخلاص البيانات والحصد الآلي والتخزين دون إذن خطي مسبق. سياسة البيانات المفتوحة تخص البيانات المفتوحة فقط ولا ترخص الأخبار/القواعد/PDF.

## Findings

1. **مخالفة شروط صريحة (أساس الحكم):** البند 11/3 يمنع نسخ/حفظ أي جزء من الموقع أو محتوياته في موقع آخر أو نظام إلكتروني عام أو خاص **لاستخلاص البيانات** دون موافقة خطية مسبقة، وسياسة الاستخدام الآمن 5.3.1 تمنع نسخ أو نقل محتويات الموقع. لا يوجد أي دليل على موافقة خطية مسبقة من الهيئة.
2. **سلوك آلي قائم:** `inspect_websites.py` (يستدعيه `monitor.py` و`ci.sh`) يجلب المصادر الخمسة في `fetch_urls` كلها في كل دورة، ويحفظ أجسامها في الكاش المحلي (TTL=900s) ويستخلص الروابط/العناوين؛ `verify_site_profile.py --live` يجلب `sources[:6]` أي المصادر الخمسة كلها (`force=True`) — التحقق الحي 2026-12-26: `[OK ] scega ... http=200 bytes=11726`. هذا نسخ/حفظ/استخلاص آلي لمحتويات الموقع دون إذن كتابي مسبق.
3. **التوثيق يوجه إلى حصد أوسع:** البروفايل و`docs/fetch/scega.md` يوجهان إلى حصد الأخبار ومتابعة صفحات القواعد وتنزيل ملفات PDF كاملة (بما فيها التقرير السنوي 49,876,126 بايت) وقراءة `ar.json`/JS لاستخلاص النصوص؛ أي حفظ أو نشر علني لهذه المواد يخالف البندين 11/2 و11/3.
4. **لا فحص robots/Crawl-delay:** `common.fetch_page` لا يقرأ `robots.txt` ولا يطبق RFC 9309 longest-match ولا `Crawl-delay`، وكذلك `inspect_websites.py` و`verify_site_profile.py` و`probe_authorities.py`. عمليًا لا يوجد Disallow حالي لأن `robots.txt` قوقعة SPA (200 text/html)، لكن غياب التطبيق البرمجي خطر مستقبلي.
5. **User-Agent مزيف:** `common.UA` = Chrome/122 والبروفايل `headers=[]` و`docs/fetch` يوصي بـ«User-Agent متصفح عادي». الفحص الحي أثبت أن `t3meem-archive/1.0 (+compliance-audit)` يعيد 200 على `/api/News` و`/api/terms-and-conditions/GetActiveTermsAndCondition` و`/instructions-for-services` و`/robots.txt`، فلا حاجة لانتحال متصفح.
6. **TLS:** `www.scega.gov.sa` يتحقق دون `-k` (`ssl_verify_result=0`، HTTP 200) و`inspection_state`/`authority_probe` يسجلان `tls_insecure=false`، لكن `common.fetch_page` يحتفظ بـ `insecure_fallback=True` (سقوط صامت إلى `curl -k` عند أخطاء TLS). المضيف القديم `scega.gov.sa` غير مستخدم ويفشل TLS.
7. **واجهات داخلية غير موثقة:** كل `/api/*` هي واجهات تطبيق Angular داخلية (`ENVIRONMENTS_URLS='/api'` في `chunk-YYPD5NSQ.js`، وقائمة endpoints في `chunk-I4QZDVBU.js`) بلا شروط API عامة منشورة: `/api/News` (200 JSON 11,726 بايت، 3 أخبار ids 47/40/46)، `/api/News/{id}`، `/api/News/GetActiveOrHomeShownServicesAsync` (200 11,726)، `POST /api/News/GetWithPaging` (200 JSON 12,216، totalItems=3)، `/api/file-configuration` (200 1,872، 14 عنصرًا)، `/api/fileupload/Download` (200 application/pdf)، `/api/open-data-libarary` (200 364)، `/api/mainservice/GetAllMainServiceWithItsSubService` (200 28,330)، `/api/about-us` (200 5,338)، `/api/events` (200 88,640)، `/api/faqs/GetActiveServicesAsync` (200 11,772). هي مسموحة في robots (لا قواعد) لكنها خارج شروط API منشورة؛ لا يجوز توسيعها أو تجاوز أي حماية.
8. **الوتيرة:** منخفضة نسبيًا — كاش 900s، `retries=1`، timeout 20–35s، معالجة متسلسلة لكل جهة داخل thread pool 12 على مستوى الجهات، ومنع PDF آليًا. لا تجاوز CAPTCHA/login/paywall/WAF ولا ترويسات خفية.
9. **إعادة النشر:** الأرشيف الحالي لا يحوي أي عنصر أو أصل من `scega.gov.sa` (0 نتائج في `circulars.json`/`manual_items.json` ولا مجلد `assets`)، فلا توجد إعادة استضافة علنية قائمة الآن. لكن أي أرشفة كاملة لاحقة لـ PDF/HTML/نصوص مستنسخة أو نماذج علنًا/تجاريًا ستخالف البندين 11/2 و11/3 وسياسة الاستخدام الآمن 5.3.1.
10. **المجمّعات:** لا ظهور لـ `scega` في bawadir/arbiter/rufof ولا `feeds.json`؛ لا مسألة GLOBAL/SHARED.

## Verdict

**noncompliant** — يوجد بند شروط صريح ينطبق على السلوك القائم: البند 11/3 «يحظر على مستخدم الموقع نسخ أو حفظ أي جزء من هذا الموقع أو محتوياته في أي موقع آخر أو حفظه في أي نظام إلكتروني عام أو خاص لاستخلاص البيانات دون موافقة خطية مسبقة»، وسياسة الاستخدام الآمن 5.3.1 «يُمنع نسخ أو نقل محتويات الموقع»، بينما `inspect_websites.py` (المستدعى من `monitor.py`) و`verify_site_profile.py --live` يجلبان المصادر الخمسة آليًا ويحفظانها في الكاش ويستخلصان بياناتها في كل دورة دون إذن خطي موثق. robots.txt غير مهيأ (قوقعة SPA بلا قواعد) ولا يوجد مسار robots-disallowed، والأرشيف حاليًا link-only بلا إعادة نشر فعلية، لكن وجود المنع التعاقدي الصريح للاستخلاص/الحفظ الآلي دون موافقة خطية مسبقة يوجب `noncompliant` مع تغييرات مطلوبة.

## Required changes / Mitigations

**تغييرات مطلوبة:**
- الحصول على موافقة خطية مسبقة من الهيئة العامة للمعارض والمتمرات (`info@scega.gov.sa`) قبل أي حصد/نسخ/حفظ آلي لمحتويات الموقع أو استخلاص بياناتها؛ وحتى الحصول عليها إيقاف الجلب الآلي لـ scega (تعطيل/تخطي المصادر الخمسة في `inspect_websites.py` و`verify_site_profile.py --live`، أو `strategy=blocked`/معالجة يدوية link-only بلا استخلاص محتوى).
- إبقاء الأرشيف link-only: عدم إعادة نشر/استضافة PDF (بما فيها التقرير 49.9MB والنماذج) أو لقطات HTML كاملة أو نصوص `ar.json`/JS مستنسخة أو أعمال مشتقة علنًا أو تجاريًا دون إذن خطي مسبق؛ الاكتفاء ببيانات وصفية قصيرة ورابط المصدر الرسمي والإسناد الصريح «الهيئة العامة للمعارض والمؤتمرات»، وعدم استخدام الشعارات/العلامات أو تعديل المحتوى، وعدم اعتبار سياسة البيانات المفتوحة ترخيصًا للأخبار/القواعد/PDF.
- إزالة توجيهات الحصد وتنزيل الملفات/قراءة `ar.json`/JS لاستخلاص النصوص من البروفايل و`docs/fetch/scega.md` دون إذن، وتحديث الوصف/الحدود لتسجيل المنع التعاقدي وحالة الموافقة المطلوبة، وتوحيد إدراج `/instruction-details3`.
- إضافة قراءة `robots.txt` وتطبيق RFC 9309 longest-match و`Crawl-delay` قبل كل طلب في `common.fetch_page` واستخدامه في `inspect_websites.py` و`verify_site_profile.py` و`probe_authorities.py`، مع تسجيل أن robots الحالي قوقعة SPA غير صالحة وتخطي أي Disallow مستقبلي.
- استبدال `common.UA` المزيف (Chrome/122) بوكيل وصفي صادق مثل `t3meem-archive/1.0 (+بريد/رابط تواصل)` وإزالة توصية «User-Agent متصفح عادي» من `docs/fetch/scega.md`.
- جعل `insecure_fallback`/`curl -k` قرارًا صريحًا اختياريًا مسجلًا لكل مضيف بدل السقوط الصامت، مع إبقاء التحقق الصارم (TLS الحالي ناجح دون `-k`).
- اعتبار `/api/*` واجهات تطبيق داخلية غير موثقة بلا شروط API عامة: عدم توسيع الحمولات/الوتيرة أو تجاوز الحماية، وتجنب `POST GetWithPaging` وتنزيل PDF غير الضروري، وطلب قناة/إذن رسمي قبل أي حصد موسّع.

**مخففات:**
- الإبقاء على الوتيرة المنخفضة (كاش 900s، `retries=1`، timeout 20–35s، معالجة متسلسلة لكل جهة، ومنع جلب PDF/التقرير 49.9MB آليًا).
- الإبقاء على TLS المتحقق دون `-k` ومراقبة `tls_insecure`.
- الإسناد الصريح للهيئة ورابط المصدر الرسمي وعدم الإيحاء برعاية أو استخدام تجاري وعدم استخدام الشعارات.
- مراجعة robots والشروط وسياسة الاستخدام الآمن وسياسة البيانات المفتوحة دوريًا وتسجيل الفحص في `_data/sweep_log.json`.

## Evidence quotes

```text
# https://www.scega.gov.sa/robots.txt (HTTP 200 text/html, 30,743 bytes decompressed; Content-Length 4,865 gzip;
# Last-Modified Sun, 20 Dec 2026 15:46:27 GMT; sha256 656e2f108b4469c52467f96dae3a4edf6a52e62679390a021f9c5f6c7edb0b70)
<!DOCTYPE html>
<html lang="ar" dir="rtl" data-beasties-container>
<title>الهيئه العامه للمعارض و المؤتمرات</title>
# لا قواعد Allow/Disallow ولا Crawl-delay؛ /api/robots.txt -> HTTP 404 (0 bytes)
# نفس النتيجة مع common.UA (Chrome/122) وcurl/8.0 وt3meem-archive/1.0
```

```text
# https://www.scega.gov.sa/api/terms-and-conditions/GetActiveTermsAndCondition (HTTP 200 application/json 9,825 bytes; 6 clauses ids 7-12)
# https://www.scega.gov.sa/terms-condition (HTTP 200 text/html 30,743 bytes SPA shell)
2- لا يحق لمستخدم الموقع نسخ أو طباعة أو تحميل أي من محتويات هذا الموقع إلا للاستعمال الشخصي أو للاستعمال داخل الشركة أو الجهة التي يعمل فيها المستخدم، ويجب أن تحتفظ أي نسخ تتم لهذا الغرض بجميع علامات وإشعارات حقوق النشر والملكية للهيئة.
3- يحظر على مستخدم الموقع نسخ أو حفظ أي جزء من هذا الموقع أو محتوياته في أي موقع آخر أو حفظه في أي نظام إلكتروني عام أو خاص لاستخلاص البيانات دون موافقة خطية مسبقة من الهيئة العامة للمعارض والمؤتمرات ... ولا يحق للمستخدم نسخ أو استخدام هذه العلامات بدون موافقة خطية مسبقة من الهيئة.
# English: The site user is prohibited from copying or saving any part of this site or its contents on any other site or saving it in any public or private electronic system to extract data without prior written approval from the General Authority for Exhibitions and Conferences.
```

```text
# https://www.scega.gov.sa/secure-usage-policy (SAFE_USAGE_POLICY in /assets/i18n/ar.json HTTP 200 JSON 225,361 bytes)
الموقع الإلكتروني متاح لاستخدامك الشخصي ...
5.2.1 يجب على المستخدمين الامتناع عن: ... تعطيل أي جانب من جوانب الخدمة أو القيام بأي تصرف يضع حملاً غير مناسب أو مفرط على الموقع. ... المساهمة في أو استخدام الموقع للوصول إلى أي خدمة أو نظام أو البحث في نقاط الضعف فيه دون تصريح ...
5.3.1 يُمنع نسخ أو نقل محتويات الموقع.
5.3.2 يُسمح بوضع روابط للمواقع التابعة للهيئة بشرط عدم التعارض مع أهدافها ...
5.9.1 تُحظر أي تعديلات على محتويات الموقع دون الحصول على إذن خطي مسبق من الهيئة.
```

```text
# https://www.scega.gov.sa/data-usage-policy (POLICY — open data only)
يجب على المستخدم عدم تحريف أو تعديل هذه البيانات أو مصدرها.
يجب ‌ألا تستخدم هذه البيانات في أغراض سياسية أو لدعم نشاط غير مشروع أو إجرامي ...
يجب الإشارة للهيئة العامة للمعارض والمؤتمرات عند استخدام بياناتها في قسم المراجع أو بتضمين رابط للمصدر، للمحافظة على الملكية الفكرية للهيئة.
```

```text
# Live endpoints (2026-12-26, no -k, ssl_verify_result=0; honest UA also 200)
https://www.scega.gov.sa/                        200 text/html 30,743 bytes
https://www.scega.gov.sa/api/News               200 application/json 11,726 bytes (ids 47,40,46)
https://www.scega.gov.sa/api/News/GetActiveOrHomeShownServicesAsync?IsActive=true&IsHomeShow=true  200 application/json 11,726 bytes
https://www.scega.gov.sa/api/News/47            200 application/json 3,174 bytes
https://www.scega.gov.sa/api/News/40            200 application/json 2,893 bytes
https://www.scega.gov.sa/api/News/46            200 application/json 5,739 bytes
POST https://www.scega.gov.sa/api/News/GetWithPaging?pageNumber=1&pageSize=100&orderBy=NewsDate&sortDir=DESC  200 application/json 12,216 bytes (totalItems=3)
https://www.scega.gov.sa/api/file-configuration 200 application/json 1,872 bytes (14 entries)
https://www.scega.gov.sa/api/fileupload/Download?AttachmentsId=OWRmMTEyNTktYWE2Yi00YWM2LWFjNGEtOTYzZDNmMmExMWM4LnBkZg==  200 application/pdf 184,660 bytes
https://www.scega.gov.sa/api/fileupload/Download?AttachmentsId=NTBjZDQ4ZmUtODU2ZC00YWJlLWEwZjctYjI4YjE5YjYxMDcxLnBkZg==  200 application/pdf 703,669 bytes
https://www.scega.gov.sa/api/fileupload/Download?AttachmentsId=ZWY1OWY0M2QtZmRjYi00NGI1LWJjMGQtZmZjMzI4MWE0NTZmLnBkZg==  200 application/pdf 49,876,126 bytes
https://www.scega.gov.sa/instructions-for-services  200 text/html 30,743 bytes (SPA shell)
https://www.scega.gov.sa/h-news-details/47          200 text/html 30,743 bytes (SPA shell)
https://www.scega.gov.sa/instruction-details3       200 text/html 30,743 bytes (SPA shell)
https://www.scega.gov.sa/assets/i18n/ar.json        200 application/json 225,361 bytes
https://www.scega.gov.sa/api/open-data-libarary   200 application/json 364 bytes
https://www.scega.gov.sa/api/mainservice/GetAllMainServiceWithItsSubService  200 application/json 28,330 bytes
https://www.scega.gov.sa/api/about-us             200 application/json 5,338 bytes
https://www.scega.gov.sa/api/events               200 application/json 88,640 bytes
https://www.scega.gov.sa/api/faqs/GetActiveServicesAsync?isActive=true  200 application/json 11,772 bytes
https://www.scega.gov.sa/api/terms-and-conditions/GetActiveTermsAndCondition  200 application/json 9,825 bytes
https://www.scega.gov.sa/api/privacy-policy/GetActiveAsync?isActive=true       200 application/json 17,483 bytes
# RSS/Atom/sitemap: /api/rss 404, /api/feed 404, /api/atom 404, /api/sitemap.xml 404; /rss.xml, /feed, /sitemap.xml, /sitemap_index.xml -> 200 text/html SPA shell
# Legacy host: https://scega.gov.sa/ -> curl (60) no alternative certificate subject name; with -k -> curl (56) OpenSSL SSL_read unexpected eof
# Archive: 0 mentions of scega.gov.sa / المعارض والمؤتمرات in _data/circulars.json and _data/manual_items.json; no assets directory
# verify_site_profile.py --live: [OK ] scega (الهيئة العامة للمعارض والمؤتمرات) | http=200 bytes=11726 candidates=0 kw=1
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id scega
```
