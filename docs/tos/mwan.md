# ToS & robots audit — mwan (المركز الوطني لإدارة النفايات / موان)

- **id:** `mwan`
- **authority:** المركز الوطني لإدارة النفايات (موان)
- **listing:** https://mwan.gov.sa/
- **audited:** 2026-12-26
- **verdict:** **noncompliant** (fetch_urls[0] يجلب خلاصة `/blog/30/feed` المحظورة صراحةً بـ `Disallow: */feed`، ويجلبها `inspect_websites.py` و`verify_site_profile.py` فعليًا؛ بقية المسارات مسموحة ولا توجد إعادة نشر حالية لمحتوى mwan)

## Approach

راجعنا `_data/fetch_profiles/mwan.json`، `docs/fetch/mwan.md`، مدخل `mwan` في `_data/authorities.json` (method=manual)، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، والسكربتات التي تلامس الموقع: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، إضافةً إلى `probe_authorities.py` و`_data/feeds.json` وسجلات الحالة/التغطية. تحققنا حيًا عبر `curl`/Python من robots.txt، ومن كل مسار في البروفايل والإدراج، ومن صفحات الشروط والخصوصية واتفاقية مستوى الخدمة والاشتراطات والمتطلبات، ومن لقطات المجمّعات.

**جرد المصادر المستخدمة فعليًا (المضيف الوحيد mwan.gov.sa):**
- **الخلاصة (fetch_urls[0] — محظورة):** `https://mwan.gov.sa/blog/30/feed` يعيد HTTP 200 `application/atom+xml` 12,699 bytes بعد تحويل إلى `https://mwan.gov.sa/blog/news-30/feed` (15 عنصرًا).
- **صفحة الأخبار HTML (fetch_urls[1]):** `https://mwan.gov.sa/blog/news-30` — HTTP 200 `text/html` 150,179 bytes.
- **الأنظمة والتشريعات (fetch_urls[2]):** `https://mwan.gov.sa/executive-regulations` — HTTP 200 `text/html` 100,575 bytes، وتحتوي روابط `/web/content/547838` و`/web/content/6591315` (كلاهما HTTP 200 `application/pdf`).
- **خريطة الموقع (fetch_urls[3]):** `https://mwan.gov.sa/sitemap.xml` — HTTP 200 `text/xml` 2,478 bytes، 36 رابطًا معلنًا في robots.txt.
- **الإدراج والتفاصيل المكتشفة:** `https://mwan.gov.sa/` (HTTP 200، 127,655 bytes)، وصفحات الأخبار `/blog/news-30/news-111`, `110`, `100`, `109` و`/blog/news-30/news-98`, `96`, `95` (كلها HTTP 200 بعد تحويل روابط `khbr-lmrkz-30` إلى `news-30`).
- **الخلاصات/السجلات:** `_data/feeds.json` لا يحوي mwan؛ `_data/circulars.json` و`_data/manual_items.json` و`_data/arbiter_items.json` و`_data/bawadir_window.json` و`_data/watch_state.json` لا تحوي mwan (ذكر «موان» في `arbiter_items` هو الهيئة العامة للموانئ)؛ لذلك لا مكوّن مجمّع.

## Robots.txt

`https://mwan.gov.sa/robots.txt` يعيد **HTTP 200** `text/plain` (319 bytes):

```text
User-agent: *
Sitemap: https://mwan.gov.sa/sitemap.xml
Disallow: /theme_scita/
Disallow: /requests/
Disallow: /knowledge/search
Disallow: /survey/print/
Disallow: /video/
Disallow: /livechat/
Disallow: /profile/
Disallow: */feed
Disallow: /initiative/partners
```

**تقييم RFC 9309 (longest-match):**
- كل الوكلاء (`common.UA` وهو Chrome/122 المزيف، أو أي UA آخر) يطابقون `User-agent: *` (لا مجموعة خاصة).
- **محظور:** `https://mwan.gov.sa/blog/30/feed` و`https://mwan.gov.sa/blog/news-30/feed` يطابقان `Disallow: */feed` (نمط يحتوي `*`) ولا توجد قاعدة `Allow` أطول؛ إذن مسار الخلاصة محظور لكل الوكلاء. الاستجابة HTTP 200 للخلاصة لا تلغي الحظر.
- **مسموح:** `/`، `/blog/news-30`، `/executive-regulations`، `/sitemap.xml`، وصفحات التفاصيل `/blog/news-30/news-*` و`/web/content/<id>` لا تطابق أي `Disallow`، فالقاعدة الافتراضية السماح.
- **Crawl-delay:** غير موجود (`null`).

**حالة المكوّنات:** خلاصة Atom = `disallowed` (severity high)؛ صفحات HTML وsitemap والإدراج = `allowed`؛ طبقة الجلب والفحص الدوري = `partial` لأنها تجلب المسار المحظور فعليًا.

## Terms of Service

صفحات الشروط الرسمية الحية:
- **سياسة استخدام البوابة:** `https://mwan.gov.sa/term-of-use-policy` — HTTP 200 `text/html` 116,969 bytes.
- **سياسة الخصوصية:** `https://mwan.gov.sa/privacy-policy` — HTTP 200 130,995 bytes.
- **اتفاقية مستوى الخدمة:** `https://mwan.gov.sa/service-level-agreement` — HTTP 200 107,106 bytes.
- **الاشتراطات والمتطلبات:** `https://mwan.gov.sa/conditions-and-requirements` — HTTP 200 123,673 bytes (محتوى ترخيص/تصاريح، ليس شروط استخدام).
- **منصة البيانات المفتوحة (رابط تذييل خارجي):** `https://data.gov.sa/ar` وشروطها `https://data.gov.sa/ar/policies/terms` — HTTP 200، ولا تتضمن محتوى mwan ولا تُستخدم في الجلب.

**النتائج:**
- لا يوجد بند صريح يمنع الزحف/الحصد/الروبوتات/data mining.
- «القيود على الاستخدام» تمنع: «القيام بأي إجراء يفرض حملاً غير معقول متكررًا بصورة كبيرة أو غير مناسبة على البنية التحتية لبوابة المركز الوطني لإدارة النفايات (موان).» و«استخدام أي وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لبوابة المركز الوطني لإدارة النفايات (موان)».
- تصف السياسة البوابة بأنها «متاحة للاستخدام الشخصي لزائر البوابة» وتنص أن «أي استخدام لتلك المعلومات يكون على مسؤولية المستخدم الشخصية»، وتشير إلى أن البنود «تتضمن حقوق الملكية الفكرية»، والتذييل: «جميع الحقوق محفوظة © 2026 المركز الوطني لإدارة النفايات».
- اتفاقية مستوى الخدمة: «يحظر على المستفيد إساءة استخدام البوابة أو الإضرار بها أو العبث بمحتواها.»
- سياسة الخصوصية تتناول البيانات الشخصية والكوكيز ولا تحظر الحصد الآلي.
- لا توجد شروط API منشورة؛ لا تُستخدم واجهات داخلية.

## Findings

1. **انتهاك robots نشط:** `_data/fetch_profiles/mwan.json` يضع `https://mwan.gov.sa/blog/30/feed` أول `fetch_urls`، و`inspect_websites.py` يجلب كل `fetch_urls` و`verify_site_profile.py` يجلب أول 6 مصادر؛ كلاهما يطلب مسارًا يحظره `Disallow: */feed`.
2. **بدائل مسموحة متاحة:** صفحة `/blog/news-30` وخريطة `/sitemap.xml` تعيدان المحتوى وتُظهران أنه لا حاجة للخلاصة المحظورة.
3. **الشروط غير مانعة للزحف لكنها تقيد الحمل والحقوق:** تمنع الحمل غير المعقول واعتراض التشغيل وتحفظ الحقوق؛ لا توجد عناصر mwan مؤرشفة أو معاد نشرها حاليًا (0 في `circulars.json`/`manual_items.json`/`assets`).
4. **سلوك السكربتات:** `common.UA` متصفح Chrome/122 مزيف غير وصفي؛ لا فحص برمجي لـ robots/Crawl-delay؛ TLS يتحقق عاديًا (`tls_insecure=false`) فلا يُستخدم `curl -k` فعليًا؛ لا CAPTCHA/login/paywall/WAF bypass ولا endpoints داخلية؛ الحمل منخفض (4 مصادر، كاش 900s، retries=1، threads على مستوى الجهات 12).
5. **لا مجمّعات:** mwan غير ممثلة في أي لقطة مجمّع، فلا ينطبق أي حكم مشترك على هذه الجهة.

## Verdict

**noncompliant** — لاستخدام مسار محظور صراحةً في robots.txt (`Disallow: */feed` على `/blog/30/feed`) وجلبه فعليًا من البروفايل والفحص الدوري والإثبات الحي. بقية الموقع مسموح، والشروط لا تمنع الحصد صراحةً، ولا توجد إعادة نشر حالية، لكن وجود انتهاك robots نشط يمنع أي حكم compliant أو conditional دون إصلاح.

## Required changes / Mitigations

**مطلوب (required_changes):**
1. إزالة `https://mwan.gov.sa/blog/30/feed` من `fetch_urls` في `_data/fetch_profiles/mwan.json` والاعتماد على `/blog/news-30` و`sitemap.xml`.
2. تحديث `docs/fetch/mwan.md` ووصف البروفايل لعدم التوصية بالخلاصة كمصدر جلب نشط.
3. إضافة فحص robots.txt برمجي (RFC 9309 longest-match) قبل الجلب في `common.fetch_page` أو `inspect_websites.py`/`verify_site_profile.py`، وإيقاف أي مسار Disallowed.
4. استبدال `common.UA` المزيف بـ User-Agent وصفي يتضمن اسم t3meem ووسيلة تواصل.

**تخفيفات (mitigations):**
- إبقاء معدل الطلبات منخفضًا ومتسلسلًا مع الكاش وعدم الجلب التلقائي للمرفقات الثقيلة.
- الاكتفاء ببيانات وصفية/مقتطفات قصيرة مع رابط المصدر الرسمي وإسناد الجهة؛ عدم إعادة استضافة HTML/PDF كاملة دون إذن.
- مراجعة سياسة الاستخدام دوريًا والالتزام بعدم اعتراض تشغيل البوابة أو إحداث حمل غير معقول.

## Evidence quotes

- robots.txt (HTTP 200): `Disallow: */feed` و`Sitemap: https://mwan.gov.sa/sitemap.xml` — بلا `Crawl-delay`.
- `https://mwan.gov.sa/blog/30/feed`: HTTP 200 `application/atom+xml` → `https://mwan.gov.sa/blog/news-30/feed` (15 entries).
- سياسة استخدام البوابة (HTTP 200): «القيام بأي إجراء يفرض حملاً غير معقول متكررًا بصورة كبيرة أو غير مناسبة على البنية التحتية لبوابة المركز الوطني لإدارة النفايات (موان).»
- سياسة استخدام البوابة: «استخدام أي وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لبوابة المركز الوطني لإدارة النفايات (موان)».
- سياسة استخدام البوابة: «متاحة للاستخدام الشخصي لزائر البوابة» و«جميع الحقوق محفوظة © 2026».
- اتفاقية مستوى الخدمة: «يحظر على المستفيد إساءة استخدام البوابة أو الإضرار بها أو العبث بمحتواها.»
- `https://mwan.gov.sa/sitemap.xml`: HTTP 200 `text/xml` 2,478 bytes، 36 رابطًا.

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id mwan
```
