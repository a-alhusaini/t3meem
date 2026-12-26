# ToS & robots audit — mc (وزارة التجارة)

- **id:** `mc`
- **authority:** وزارة التجارة
- **listing:** https://mc.gov.sa/
- **audited:** 2026-12-26
- **verdict:** **noncompliant** (in-use SharePoint search-proxy URL under `/_layouts/` is Disallowed by robots.txt)

## Approach

راجعنا `_data/fetch_profiles/mc.json`، `docs/fetch/mc.md`، مدخل `mc` في `_data/authorities.json`، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، `_data/feeds.json`، و`_data/authority_probe.json` / `_data/inspection_state.json`، إضافةً إلى السكربتات ذات الصلة: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، `harvest_feeds.py`، `probe_authorities.py`، ومكوّنات المجمّعات (`bawadir_probe.py`، `harvest_arbiter.py`، `watch_indexes.py`). أُجري الفحص الحي عبر `curl -k` وPython على robots.txt والصفحات والـ JSON API وsitemap وصفحات الشروط. لم يُعدَّل أي سكربت أو بروفايل أو ملف مصدر.

**جرد المصادر المستخدمة فعليًا (المضيف الوحيد المباشر: `mc.gov.sa`):**

- **الإدراج الرسمي:** `https://mc.gov.sa/` → يحوّل إلى `https://mc.gov.sa/ar/pages/default.aspx` (HTTP 200، 146,812 bytes).
- **`_data/fetch_profiles/mc.json` — fetch_urls:**
  - `https://mc.gov.sa/ar/Pages/RSSFeed.aspx` (`kind: rss`) — HTTP 200، `application/xml`، 15,886 bytes، 10 عناصر RSS.
  - `https://mc.gov.sa/ar/mediacenter/Ads/pages/default.aspx` (`kind: section`) — HTTP 200 HTML، 139,755 bytes.
  - `https://mc.gov.sa/ar/Regulations/pages/default.aspx` (`kind: section`) — HTTP 200 HTML، 161,958 bytes.
  - `https://mc.gov.sa/ar/mediacenter/News/pages/default.aspx` (`kind: section`) — HTTP 200 HTML، 2,215,071 bytes.
  - `https://mc.gov.sa/_layouts/15/MCSearch/mc-search-proxy.ashx?b64=1&lang=ar&start=0&rows=20&q=2KrYudmF2YrZhQ` (`kind: api`، ترويسة `Accept: application/json`) — HTTP 200 `application/json`، 7,705 bytes (`ok=true`, `total=11`). **هذا المسار تحت `/_layouts/` ومحظور في robots.txt.**
- **روابط مكتشفة في البروفايل (غير مستخدمة في fetch_urls النشطة):** خمس صفحات أخبار/إعلانات/أنظمة تعيد HTTP 200 (`22-12-26-02.aspx`، `Elan7.aspx`، `Elan5.aspx`، `mci34.aspx`، `details.aspx?lawId=...`)، وصفحة `/ar/mediacenter/Pages/cert.aspx` (HTTP 200، 131,911 bytes) التي ظهرت ضمن صفحات `inspection_state` المكتشفة.
- **sitemap رسمي:** `https://mc.gov.sa/sitemap.xml` (HTTP 200 `text/xml`، 876,836 bytes، 6,232 `<loc>`) معلن في robots.txt، لكنه غير مستخدم في `fetch_urls` أو أي سكربت نشط؛ لا يحتوي مسارات `/_layouts/`.
- **السكربتات العامة:** `inspect_websites.py` يبني `sources` من كل `fetch_urls` ويجلب جميع المصادر (السطور 462–482، 534–545)، و`verify_site_profile.py --live` يجلب جميع مصادر البروفايل (`sources[:6]`)، و`monitor.py`/`ci.sh` يشغّلان `inspect_websites.py` دوريًا؛ لذلك `mc-search-proxy.ashx` يُجلب فعليًا في كل فحص. `probe_authorities.py` يجلب الإدراج ويختبر خلاصة RSS المكتشفة (المسار المسموح). `common.py` هو طبقة curl/cache المشتركة.
- **`_data/feeds.json`:** لا يوجد أي مدخل لـ `mc` (المدخلات فقط hrsd وzatca وmisa وhrc وrcrc)، لذا `harvest_feeds.py` لا يجلب الموقع، و`coverage_audit.py` يعامل `mc` كفحص يدوي `auth:mc` بلا طلب شبكي.
- **المجمّعات:** `_data/authorities.json` يذكر `bawadir_id: moci`، لكن لقطة `_data/bawadir_window.json` تضم 45 جهة ولا تضم `moci`/`mc` (صفر عناصر `mc.gov.sa`)، ولا توجد عناصر mc في `_data/arbiter_items.json` أو `watch_state` (rufof). لذلك لم يُدرج أي مكوّن مجمّع ضمن هذه الجهة وفق قاعدة النطاق.
- **الأرشيف:** لا توجد عناصر مصدرها المباشر `mc.gov.sa` في `_data/circulars.json` أو `_data/manual_items.json` ولا أصول PDF/HTML لها في المستودع؛ يوجد سند واحد `entity` له «وزارة التجارة — عبر غرفة الشرقية» مصدره غرفة الشرقية وليس موقع الوزارة.

## Robots.txt

`https://mc.gov.sa/robots.txt` → **HTTP 200** (`text/plain`، 225 bytes، `last-modified: Mon, 10 Nov 2025 09:56:08 GMT`):

```text
User-agent: *
Disallow: /_layouts/
Disallow: /_catalogs/
Disallow: /_controltemplates/
Disallow: /_vti_bin/
Disallow: /_private/
Disallow: /_app_bin/
Disallow: /_wpresources/
Sitemap: https://mc.gov.sa/sitemap.xml
```

- **Crawl-delay:** لا يوجد (`null`).
- **تقييم RFC 9309 (longest-match، حساسية حالة المسار):**
  - **مسموح:** جميع مسارات `/ar/...` المستخدمة (`RSSFeed.aspx`، `Ads/pages/default.aspx`، `Regulations/pages/default.aspx`، `News/pages/default.aspx`، `/ar/pages/default.aspx`، `/ar/mediacenter/Pages/cert.aspx`) والإدراج `/` و`sitemap.xml`. لا تطابق أي بادئة `Disallow`، والافتراضي مسموح. تنطبق النتيجة على كلٍّ من `common.UA` (Chrome/122) و`User-Agent: Mozilla/5.0` (كلاهما يطابق `User-agent: *`).
  - **محظور:** `https://mc.gov.sa/_layouts/15/MCSearch/mc-search-proxy.ashx?...` — المسار يبدأ بـ `/_layouts/`، وأطول قاعدة مطابقة هي `Disallow: /_layouts/` (لا توجد `Allow` أطول)؛ لذلك هو **Disallowed** لكل UA مطابق لـ `*`.
- **TLS:** `curl` بدون `-k` يفشل بـ exit 60 `unable to get local issuer certificate` (سلسلة شهادة غير مكتملة عبر حزمة CA المحلية)؛ القراءة عبر `curl -k` ناجحة، و`common.fetch_page` يسقط تلقائيًا إلى `-k` ويسجل `inspection_state` أن `tls_insecure=true`.

## Terms of Service

صفحات الشروط الرسمية حية في تذييل الصفحة الرئيسية وتظهر أيضًا في نتائج البحث الرسمي:

- **`https://mc.gov.sa/ar/About/Pages/Terms-Conditions.aspx`** — HTTP 200، `text/html`، 166,280 bytes، العنوان **«الشروط والأحكام وإخلاء المسؤولية»**، آخر تعديل **16/12/2026**.
- **`https://mc.gov.sa/en/About/Pages/Terms-Conditions.aspx`** — HTTP 200، 150,472 bytes، **Terms and Conditions and Disclaimer**، Last modified **16/12/2026**.
- **`https://mc.gov.sa/ar/OpenData/Pages/default.aspx`** — HTTP 200، 207,833 bytes، صفحة **البيانات المفتوحة** (شروط إعادة استخدام البيانات المفتوحة CSV/XLS/JSON/XML).
- **`https://mc.gov.sa/ar/About/Pages/UseandDisclaimer.aspx`** — HTTP 200، 152,013 bytes، عنوانها **«سياسة الخصوصية»** (بيانات شخصية وحقوق أصحاب البيانات؛ لا تحظر الحصد الآلي).
- **`https://mc.gov.sa/ar/About/Pages/Privacyandconfidentialityof-theinformation.aspx`** — HTTP 200، 150,724 bytes، سياسة حماية البيانات الشخصية ومشاركتها؛ تنص على أن الخصوصية جزء من شروط استخدام البوابة وأحكامها.
- الصفحات المرشحة في الفحص المسبق **ليست شروطًا**: `PSSLA.aspx` (HTTP 200، 133,339 bytes) صفحة تجميع سياسات، و`OpenData/pages/default.aspx` صفحة بيانات مفتوحة، و`newslettes.aspx`/`newsletterc.aspx` (HTTP 200) نشرات ربعية. رابط التذييل «الشروط والأحكام وإخلاء المسؤولية» هو الذي يقود إلى `Terms-Conditions.aspx`.

**النتائج:** لا يوجد نص صريح يمنع الحصد/الزحف/الروبوتات/data mining أو يذكر scraping/crawling/bots في صفحة الشروط. لكن:

- **قيود الاستخدام** تمنع «القيام بأي إجراء يفرض حملاً كبيراً على البنية التحتية للقنوات الإلكترونية…» و«استخدام أي وسيلة، أو برنامج، أو إجراء لاعتراض، أو محاولة اعتراض التشغيل الصحيح للقنوات الإلكترونية».
- **حقوق الملكية** تمنع «بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو استنساخ أو إعادة طبع أو تحميل أو الإعلان عن أو نقل أو توزيع أو العرض بصورة علنية أو تحرير أو إنشاء أعمال مشتقة … للجمهور أو لأغراض تجارية دون الحصول على الموافقة الخطية المسبقة»، و«يُمنع منعاً باتاً أي تعديل».
- **شروط الاستخدام** تقصر القنوات على الاستخدام الشخصي.
- **شروط البيانات المفتوحة** تخص مجموعات البيانات المفتوحة وتشترط عدم التحريف والإشارة إلى المصدر ورابط البوابة؛ لا ترخص أخبار الوزارة أو تعاميمها.
- لا توجد شروط API منشورة لواجهة `mc-search-proxy.ashx` غير الموثقة، وهي أصلًا تحت `/_layouts/` المحظور في robots.txt.

## Findings

1. **مخالفة robots قائمة (أساس الحكم):** البروفايل يستخدم `https://mc.gov.sa/_layouts/15/MCSearch/mc-search-proxy.ashx?...` ضمن `fetch_urls[kind=api]`، ومساره يطابق `Disallow: /_layouts/` وفق RFC 9309 longest-match. الجلب الحي أعاد HTTP 200 JSON (7,705 bytes) لكنه طلب على مسار محظور.
2. **استخدام متكرر آلي:** `inspect_websites.py` يجلب كل `fetch_urls` بلا فلترة robots، و`verify_site_profile.py --live` يجلب كل مصادر البروفايل، و`ci.sh`/الجدول اليومي يشغّل `monitor.py` و`inspect_websites.py`؛ لذلك الطلب المحظور يتكرر دون أي فحص robots.
3. **بقية المسارات مسموحة:** RSS والإعلانات والأنظمة والأخبار والإدراج و`cert.aspx` تحت `/ar/` أو `/` ولا تطابق أي `Disallow`؛ لا `Crawl-delay`.
4. **الشروط لا تمنع الحصد بعبارة صريحة لكنها تقيد النسخ والحمل وإعادة النشر:** الاستخدام شخصي، ويمنع الحمل الكبير/اعتراض التشغيل، ويمنع النسخ/التحميل/التوزيع/العرض العلني أو التجاري دون موافقة خطية مسبقة. لا يوجد حاليًا إعادة استضافة PDF/HTML لـ mc.gov.sa في الأرشيف؛ إن أضيفت سندات مستقبلية فيجب الاكتفاء بالبيانات الوصفية/الرابط أو الحصول على إذن.
5. **سلوك الجالب:** `common.UA` متصفح Chrome 122 مزيف غير وصفي، ولا يوجد وكيل `t3meem`؛ لا يوجد تجاوز WAF/CAPTCHA/تسجيل دخول/paywall ولا ترويسات خفية؛ الوتيرة منخفضة (كاش 900s، `retries=1`، timeout 20–35s، معالجة متسلسلة لكل جهة، `EXCLUDE_EXT` يمنع تنزيل PDF تلقائيًا). في المقابل `insecure_fallback=True` يسقط تلقائيًا إلى `curl -k` بسبب خلل سلسلة شهادة mc.gov.sa.
6. **`sitemap.xml`:** HTTP 200 `text/xml` 876,836 bytes و6,232 رابطًا، معلن في robots.txt ولا يحتوي `/_layouts/`، لكنه غير مستخدم في الجلب النشط.
7. **عدم وجود مجمّع لهذه الجهة:** رغم `bawadir_id: moci` في `authorities.json`، لقطة `bawadir_window.json` لا تضم `moci`/`mc` ولا عناصر `mc.gov.sa` (وليس rcmc)، ولا عناصر mc في arbiter أو rufof؛ لذلك لا يوجد مكوّن مجمّع في هذا التدقيق.
8. **خلاصة `feeds.json`:** لا يوجد مدخل mc، لذلك `harvest_feeds.py` لا يلمس الموقع.

## Verdict

**noncompliant** — يوجد مسار مستخدم فعليًا ومحظور صراحةً في robots.txt: `/_layouts/15/MCSearch/mc-search-proxy.ashx` يطابق `Disallow: /_layouts/` ويُجلب تلقائيًا عبر البروفايل و`inspect_websites.py`/`verify_site_profile.py` دون فحص robots. لا تعتمد النتيجة على المجمّعات، ولا يوجد حاليًا إعادة نشر PDF/HTML لـ mc.gov.sa في الأرشيف، لكن الشروط تقيّد النسخ/التحميل/العرض العلني أو التجاري دون موافقة خطية مسبقة.

## Required changes / Mitigations

**مطلوب لإزالة عدم الامتثال:**

1. إزالة رابط `https://mc.gov.sa/_layouts/15/MCSearch/mc-search-proxy.ashx?...` من `fetch_urls` في `_data/fetch_profiles/mc.json` (وتحديث `docs/fetch/mc.md` الذي يوصي به) أو إيقاف جلبه؛ عدم إرسال أي طلب إلى مسار يبدأ `/_layouts/` أو أي بادئة `Disallow`.
2. إضافة فحص `robots.txt` برمجيًا وفق RFC 9309 (مطابقة UA + longest-match) في `common.fetch_page` قبل الطلب، وتخطي/تسجيل المسارات المحظورة، واحترام `Crawl-delay` إن وجد، واستخدامه في `inspect_websites.py` و`verify_site_profile.py` و`probe_authorities.py`.
3. استبدال `common.UA` (Chrome 122 المزيف) بوكيل وصفي مثل `t3meem-archive/1.0 (+contact/URL)` وعدم انتحال متصفح.
4. جعل `insecure_fallback` صريحًا ومسجلًا لكل مضيف (أو إصلاح سلسلة الشهادة) بدل السقوط الصامت إلى `curl -k` في `common.fetch_page`.
5. إذا أُضيفت مستقبلًا سندات مباشرة من mc.gov.sa فلا تُعد نشر PDF/HTML كامل علنًا دون موافقة خطية مسبقة من الوزارة؛ الاكتفاء ببيانات وصفية/مقتطف قصير مع رابط المصدر الرسمي والإسناد، أو الحصول على إذن كتابي مسبق.

**تخفيفات (لم تُعدّل أي ملفات في هذه المهمة):**

- الإبقاء على الوتيرة المنخفضة: 4 مصادر مسموحة بعد إزالة API (RSS/إعلانات/أنظمة/أخبار) + حتى صفحتين مكتشفتين لكل دورة، كاش 900s، `retries=1`، timeout 20–35s.
- عدم تجاوز CAPTCHA/تسجيل الدخول/WAF أو استخدام كوكيز/ترويسات خفية، وعدم تنزيل PDF آليًا أثناء الفحص.
- الحفاظ على رابط المصدر الرسمي وإسناد «وزارة التجارة» لأي سند مستقبلي، وعدم اعتبار رخصة البيانات المفتوحة غطاءً للأخبار/التعاميم.
- توثيق أن سند أذون المواد الكيميائية مصدره غرفة الشرقية وليس نسخًا مباشرًا من mc.gov.sa.

## Evidence quotes

```text
# https://mc.gov.sa/robots.txt (HTTP 200, text/plain, 225 bytes)
User-agent: *
Disallow: /_layouts/
Disallow: /_catalogs/
Disallow: /_controltemplates/
Disallow: /_vti_bin/
Disallow: /_private/
Disallow: /_app_bin/
Disallow: /_wpresources/
Sitemap: https://mc.gov.sa/sitemap.xml
```

```text
# https://mc.gov.sa/_layouts/15/MCSearch/mc-search-proxy.ashx?b64=1&lang=ar&start=0&rows=20&q=2KrYudmF2YrZhQ
HTTP 200 application/json 7,705 bytes
{"ok":true,"total":11,"rows":[{"Title":"منصة تصحيح أوضاع مخالفي نظام مكافحة التستر ...
# Path /_layouts/15/MCSearch/mc-search-proxy.ashx matches Disallow: /_layouts/ -> Disallowed
```

```text
# https://mc.gov.sa/ar/Pages/RSSFeed.aspx (HTTP 200, application/xml, 15,886 bytes, 10 items)
<item><title>التجارة: نموذج موحد لعقود الشركات يُسهل ممارسة الأعمال</title><link>https://mc.gov.sa/ar/mediacenter/News/Pages/22-12-26-05.aspx</link>
```

```text
# https://mc.gov.sa/ar/About/Pages/Terms-Conditions.aspx (HTTP 200, 166,280 bytes, آخر تعديل 16/12/2026)
ولا يجوز لك بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو استنساخ أو إعادة طبع أو تحميل أو الإعلان عن أو نقل أو توزيع أو العرض بصورة علنية أو تحرير أو إنشاء أعمال مشتقة من أي مواد أو محتويات من هذه القنوات الإلكترونية للجمهور أو لأغراض تجارية دون الحصول على الموافقة الخطية المسبقة من أصحاب الصلاحية في الوزارة. ويُمنع منعاً باتاً أي تعديل لأي من محتويات القنوات الإلكترونية.
```

```text
# https://mc.gov.sa/ar/About/Pages/Terms-Conditions.aspx — قيود الاستخدام
القيام بأي إجراء يفرض حملاً كبيراً على البنية التحتية للقنوات الإلكترونية أو القيام بكل ما من شأنه التأثير على سلامة المعلومات في القنوات الإلكترونية أو موثوقيتها أو استمرار توفرها.
استخدام أي وسيلة، أو برنامج، أو إجراء لاعتراض، أو محاولة اعتراض التشغيل الصحيح للقنوات الإلكترونية.
```

```text
# https://mc.gov.sa/en/About/Pages/Terms-Conditions.aspx (HTTP 200, 150,472 bytes, Last modified 16/12/2026)
You are prohibited from selling, licensing, renting, modifying, copying, reproducing, reprinting, downloading, publishing, transmitting, distributing, publicly displaying, editing, or creating derivative works from any materials or content on these digital channels for public or commercial purposes without prior written consent from the authorized personnel within the Ministry. Any modification of the content within these digital channels is strictly prohibited.
```

```text
# https://mc.gov.sa/ar/OpenData/Pages/default.aspx (HTTP 200, 207,833 bytes)
شروط إعادة الاستخدام يجب على المستخدم عدم تحريف هذه البيانات أو مصدرها. يجب ألا تستخدم هذه البيانات في أغراض سياسية أو لدعم نشاط غير مشروع أو إجرامي أو في تعليقات عنصرية أو تمييزية. يجب عند استخدام هذه البيانات الإشارة إلى مصدرها. يجب الإشارة إلى مصدر المعلومات التي تم إعادة استخدامها عن طريق وضع رابط البوابة الإلكترونية لوزارة التجارة.
```

```text
# https://mc.gov.sa/sitemap.xml (HTTP 200, text/xml, 876,836 bytes)
6,232 <loc> entries; no /_layouts/ paths; declared in robots.txt but not fetched by the active profile/scripts.
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id mc
```
