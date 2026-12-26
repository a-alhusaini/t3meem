# تدقيق الشروط وrobots.txt — هيئة الصحة العامة (وقاية) (`weqaya`)

**تاريخ التدقيق:** 2026-12-26  
**الحكم:** `conditional`

## Approach

فُحصت ملفات المصدر المباشرة لهذا الموقع: `_data/fetch_profiles/weqaya.json`، `_data/authorities.json` (الإدخال `weqaya`، method=manual)، `docs/fetch/weqaya.md`، و`_data/feeds.json` (لا يحتوي weqaya)، إضافة إلى السكربتات التي تجلب الموقع عبر البروفايل: `common.py` (دالة `fetch_page` / `UA`)، `inspect_websites.py` (`_profile_sources`)، و`verify_site_profile.py` (`live_proof`)، مع مراجعة `monitor.py` و`coverage_audit.py`. النطاق القديم `weqaya.gov.sa` لم يعد يُحلّ DNS (curl exit 6)، والموقع الرسمي هو `https://www.pha.gov.sa/` (يحوّل `https://pha.gov.sa/` 301 ثم 302 إلى `/ar-sa/Pages/default.aspx`). لا يوجد عنصر `weqaya` مؤرشف في `_data/circulars.json` ولا في `_data/arbiter_items.json` أو `_data/bawadir_window.json` (0 نتائج). أُجري فحص حي بـ curl في 2026-12-26 لكل المسارات والنيابات وصفحات السياسات المحتملة.

## Robots.txt

- `https://www.pha.gov.sa/robots.txt` → **HTTP 200** `text/plain`؛ و`https://pha.gov.sa/robots.txt` → 200 بعد التحويل لنفس الملف.
- المحتوى الحرفي:
  ```
  User-agent: *

  Disallow: /_layouts/
  Disallow: /_vti_bin/
  Disallow: /_catalogs/
  ```
- لا يوجد `Crawl-delay`.
- وفق RFC 9309 (longest-match، بادئة) لا يطابق أي من مسارات `fetch_urls` الفعلية الثلاثة (`/ar-sa/Media/News/Pages/News.aspx`، `/ar-sa/EvidenceAndProcedures/Pages/default.aspx`، `/ar-sa/Pages/sitemap.aspx`) أي قاعدة Disallow؛ كلها **allowed** لكلٍّ من `common.UA` (Chrome 122) وترويسة البروفايل `User-Agent: Mozilla/5.0`.
- الطلبات الحية: الثلاثة أعادت HTTP 200 (85,215 / 94,277 / 102,410 bytes) وTLS سليم (`ssl_verify_result=0`).
- **تنبيه:** البروفايل يدرج ضمن `discovered.feeds` الرابط `/ar-sa/Media/News/_layouts/15/listfeed.aspx?List=...` وهو **disallowed** تحت `Disallow: /_layouts/` (طلبه الحي أعاد 200 بحجم 992 bytes وRSS فارغ). لا يجلبـه أي سكربت حالي لأن `inspect_websites.py` و`verify_site_profile.py` يقرآن `fetch_urls` فقط، لكنه خطر توثيقي.
- مسارات أخرى: `/sitemap.xml` و`/_api/web` و`/_api/search/query` و`/_vti_bin/client.svc` و`/_vti_bin/ListData.svc` → 404؛ `/_catalogs/masterpage/` → 401.
- `https://weqaya.gov.sa/robots.txt` → غير قابل للوصول (DNS: `Could not resolve host: weqaya.gov.sa`).

## Terms of Service

لم تُعثر على صفحة `Terms.aspx`/`TermsOfUse.aspx`/`TermsAndConditions.aspx`/`Disclaimer.aspx`/`Copyright.aspx` (كلها 404). الصفحتان الرسميتان الموجودتان:

- **سياسة الاستخدام (شروط استخدام البوابة):** `https://www.pha.gov.sa/ar-sa/Pages/UsagePolicy.aspx` → HTTP 200 (106,198 bytes).
  - «عدم استخدام أي وسيلة أو برنامج أو إجراء قد يؤدي إلى تعطيل بوابة هيئة الصحة العامة.»
  - «الامتناع عن الوصول الغير مصرح به لبوابة الهيئة، وذلك باستخدام تعريف شخصي مزيفة أو محاولة انتحال شخصية أو سلطة القيام بأي إجراء نيابة عن شخص آخر.»
  - «أي محاولة لاختراق بوابة الهيئة يعتبر عملاً إجرامياً، ويقع تحت نظام مكافحة الجرائم المعلوماتية، ويشمل ذلك على سبيل المثال لا الحصر، محاولة فحص الشبكات أو العناوين المنطقية (IP)، أو عمليات الاستطلاع على الشبكة أو محاولة معرفة تفاصيل عن الأنظمة المستخدمة»
  - «استخدام أية وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لبوابة الهيئة.»
  - لا توجد عبارة صريحة تمنع الحصد/الزحف الآلي (crawling/scraping) ولا النسخ/إعادة النشر/الاستخدام التجاري، ولا بند حقوق ملكية أو ترخيص محتوى.
- **سياسة الخصوصية:** `https://www.pha.gov.sa/ar-sa/Pages/PrivacyPolicy.aspx` → HTTP 200 (127,751 bytes)؛ تخص البيانات الشخصية وGoogle Analytics ولا تحظر الحصد.
- **البيانات المفتوحة:** `https://www.pha.gov.sa/ar-sa/OpenData/Pages/default.aspx` → HTTP 200؛ تعرّف المنصة وتشجع المشاركة دون نص ترخيص ظاهر.
- **عن الهيئة:** `https://www.pha.gov.sa/ar-sa/Pages/AboutTheAuthority.aspx` → HTTP 200.

## Findings

- المسارات الفعلية الثلاثة مسموحة في robots.txt وبلا Crawl-delay.
- البروفايل يوثّق رابط خلاصة `/.../_layouts/15/listfeed.aspx` المحظور في `discovered.feeds` رغم أنه غير مستخدم فعلياً.
- السكربتات لا تفحص robots.txt أو Crawl-delay برمجياً؛ `common.py` يرسل `UA` متصفح Chrome مزيفاً، والبروفايل يضيف ترويسة `User-Agent: Mozilla/5.0` عامة/مكررة (غير وصفية).
- `common.py` يفعّل سقوط TLS غير آمن (`curl -k`) تلقائياً عند فشل الشهادة، لكنه لم يُستخدم هنا لأن الشهادة سليمة.
- معدل الطلبات متحفظ: 3 صفحات لكل فحص، cache 900 ثانية، retry واحد؛ لا اجتياز CAPTCHA/WAF أو نقاط داخلية (REST/_api/_vti_bin كلها 404/401).
- الشروط لا تمنع الحصد الآلي لكنها تمنع تعطيل البوابة أو اعتراض التشغيل أو الاستطلاع؛ الزحف المهذب للصفحات العامة متوافق معها.
- لا توجد إعادة استضافة حالية لأي عنصر weqaya (0 عناصر مؤرشفة)؛ يجب الإبقاء على رابط المصدر والإسناد عند أي أرشفة مستقبلية.
- لا تظهر weqaya في لقطات المجمّعات (arbiter/bawadir)، فلا مخالفة مشتركة ذات صلة.

## Verdict

**`conditional`** — لا يوجد استخدام فعلي لمسار محظور في robots.txt ولا بند شروط يمنع الحصد الآلي، والسلوك الحالي مهذب ولا يعيد نشر محتوى. لكن توجد مخاطر إدارية قابلة للمعالجة: UA متصفح عام/مزيف، غياب فرض robots/Crawl-delay برمجياً، ووجود مسار `_layouts` محظور موثّق في `discovered.feeds`، مع غياب بند صريح يرخّص إعادة النشر.

## Required changes / Mitigations

**Required changes:**
1. عدم جلب `/ar-sa/Media/News/_layouts/15/listfeed.aspx` أو أي مسار `/ _layouts/` أو `/_vti_bin/` أو `/_catalogs/`؛ وسمه disallowed/disabled أو إزالته من `discovered.feeds`.
2. إضافة فحص robots.txt واحترام Disallow وCrawl-delay برمجياً قبل الطلبات في `inspect_websites.py` / `verify_site_profile.py` / `common.py`.
3. استبدال ترويسة UA العامة/المتخفية بـ User-Agent وصفي للجهة مع جهة اتصال وتجنّب الترويسة المكررة.

**Mitigations:**
- الإبقاء على الصفحات العامة الثلاث فقط بمعدل منخفض وعدم تحويل `sitemap.aspx` إلى زحف شامل.
- تعطيل/تسجيل سقوط TLS `-k` لنطاق weqaya لأن الشهادة سليمة.
- عند أرشفة أي عنصر لاحقاً: تخزين الرابط الرسمي والإسناد لهيئة الصحة العامة (وقاية) وعدم إعادة استضافة HTML/PDF كاملاً.

## Evidence quotes

- robots.txt (HTTP 200): `User-agent: *` / `Disallow: /_layouts/` / `Disallow: /_vti_bin/` / `Disallow: /_catalogs/` (بلا Crawl-delay).
- UsagePolicy: «عدم استخدام أي وسيلة أو برنامج أو إجراء قد يؤدي إلى تعطيل بوابة هيئة الصحة العامة.»
- UsagePolicy: «استخدام أية وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لبوابة الهيئة.»
- UsagePolicy: «أي محاولة لاختراق بوابة الهيئة يعتبر عملاً إجرامياً ... محاولة فحص الشبكات أو العناوين المنطقية (IP)، أو عمليات الاستطلاع على الشبكة»
- PrivacyPolicy: «تضع هيئة الصحة العامة سرية معلومات مستخدمي وزوار بوابتها الإلكترونية على رأس أولوياتها ... تعتمد هيئة الصحة العامة على برنامج Google analytics»
- listfeed: طلب حي 200 (992 bytes) RSS 2.0 فارغ؛ محظور تحت `/_layouts/`.
- TLS: `ssl_verify_result=0` على `www.pha.gov.sa`.

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id weqaya
```
