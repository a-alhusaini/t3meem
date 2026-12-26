# ToS & robots audit — cma (هيئة السوق المالية)

- **id:** `cma`
- **authority:** هيئة السوق المالية
- **listing:** https://cma.gov.sa/RulesRegulations/circulars/Pages/default.aspx
- **audited:** 2026-12-26
- **verdict:** **noncompliant** (public re-hosting of full CMA PDFs/HTML exceeds the CMA copyright licence limited to personal/internal use)

## Approach

راجعنا `_data/fetch_profiles/cma.json`، `docs/fetch/cma.md`، مدخل `cma` في `_data/authorities.json`، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، و`_data/feeds.json` (لا يوجد تغذية RSS/Atom لـ cma)، إضافةً إلى السكربتات ذات الصلة: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، `audit_gaps.py`، `sources.py` (`CMA_BASE`/`CMA_CIRC`/`CMA_PR`/`CMA_NEWS` وكاشفات CMA)، و`bawadir_probe.py` (المجمّع الذي يحتوي CMA في لقطته). لم يُعدَّل أي سكربت أو بروفايل.

**جرد المصادر المستخدمة فعليًا:**
- `cma.gov.sa` (HTML ثابت على SharePoint):
  - `/RulesRegulations/circulars/Pages/default.aspx` (صفحة التعاميم، 128 بطاقة/رابط PDF)
  - `/MediaCenter/PR/Pages/default.aspx` (البيانات الصحفية، 60 بطاقة)
  - `/MediaCenter/NEWS/Pages/default.aspx` (الأخبار، 30 بطاقة)
  - `/RulesRegulations/circulars/Documents/*.pdf` (ملفات PDF مثل `Circular152.pdf`)
- المسارات المذكورة في HTML مثل SharePoint `/_api/web` و`_vti_bin/owssvr.dll` و`listfeed.aspx` **غير مستخدمة** في السكربتات (WAF يحجبها)، ولا توجد RSS/Atom ولا `_next/data` ولا Strapi ولا search proxies.
- `bawadir.io` (مجمّع مشترك): `/en/regulators` و`/en/regulators/cma?...` عبر `bawadir_probe.py`؛ لقطة `_data/bawadir_window.json` (النافذة 2026-09-21..2026-12-22) تضم **54 عنصر CMA**. تُدرج كمكوّن GLOBAL/SHARED فقط ولا تحدد حكم cma.
- `law.arbiter.sa` / `rufof.com`: لا توجد عناصر cma في `_data/arbiter_items.json`، ولا تُستخدم لـ cma.

## Robots.txt

`https://cma.gov.sa/robots.txt` → HTTP 200 `text/plain` (173 bytes):

```text
User-agent: *


Sitemap: https://cma.gov.sa:443/sitemap.xml
```

- لا توجد أي قاعدة `Disallow` ولا `Crawl-delay`. وفق RFC 9309 (longest-match) فإن غياب `Disallow` يعني السماح بكل المسارات المستخدمة لكلٍّ من `common.UA` (Chrome 122) و`User-Agent: Mozilla/5.0` في البروفايل (كلاهما يقع تحت `User-agent: *`).
- الطلبات الحية: صفحة التعاميم HTTP 200 HTML (~682KB)، PR HTTP 200 83KB، NEWS HTTP 200 57KB، و`Circular152.pdf` HTTP 200 `application/pdf` 745,028 bytes يبدأ بـ `%PDF-1.6`، مع TLS متحقق دون `-k`.
- **لا يوجد مسار مستخدم محظور في robots.txt.**
- `https://bawadir.io/robots.txt` → HTTP 200 `text/plain` (283 bytes): `User-agent: * / Allow: /` مع `Disallow` لـ `/api/` و`/en/signin` و`/en/browse?` ومسارات مشابهة؛ مسار `/en/regulators/cma?...` مسموح في robots. لا `Crawl-delay`.

## Terms of Service

**شروط الاستخدام** — `https://cma.gov.sa/pages/terms.aspx` (HTTP 200، 40,806 bytes، آخر تعديل 11/02/2018)، والنسخة الإنجليزية `https://cma.gov.sa/en/pages/terms.aspx` (HTTP 200):

> حقوق النشر والملكية الفكرية: «تحتفظ الهيئة بحقوق النشر وحقوق الملكية الفكرية لمحتويات الموقع بما في ذلك شعار الهيئة. لا يحق لمستخدم الموقع نسخ أو طباعة أو تحميل أي من محتويات هذا الموقع، إلا للاستعمال الشخصي أو للاستعمال داخل الجهة أو المنظمة التي يكون المستخدم تابع لها، مع المحافظة على حقوق النشر والملكية الفكرية بذات الشكل والطريقة الموجودة في الأصل الذي نسخت أو طبعت أو حملت منه (هيئة السوق المالية ©)»

English:

> "The user doesn't have the right to copy, print or download any of the content from this website other than for personal use or for use within your company or organization. Any copies made for this purpose must retain all copyright and other proprietary notices in the same form and manner as displayed on the original (i.e. © The Capital Market Authority)."

- لا يوجد بند يمنع الحصد/الزحف الآلي أو bots صراحةً في صفحة الشروط.
- **سياسة الاستخدام والخصوصية** — `https://cma.gov.sa/pages/privacy.aspx` (HTTP 200، 46,364 bytes، آخر تعديل 29/11/2026): تمنع «الوصول إلى أي خدمة أو نظام أو التحقيق فيه دون تصريح»، و«تعطيل أي جانب من جوانب الخدمة أو التدخل فيه أو التحايل عليه»، ولا تتضمن حظرًا صريحًا لحصد الصفحات العامة.
- **شروط استخدام البيانات المفتوحة** — `https://cma.gov.sa/pages/opendata.aspx` (HTTP 200، 40,555 bytes، آخر تعديل 03/01/2023): تخص تصدير الملفات والتقارير الإحصائية (XLSx/XLS/XML) وتسمح بالاطلاع والتحميل والاحتفاظ مع حفظ حقوق النشر؛ لا ترخص إعادة نشر ملفات التعاميم PDF.
- **الشروط والأحكام للمساعد الافتراضي** — `https://cma.gov.sa/AboutCMA/Pages/terms_and_conditions_va.aspx` (HTTP 200): تخص خدمة المساعد الافتراضي ولا علاقة لها بالحصد.
- **bawadir.io Terms** — `https://bawadir.io/en/terms` (HTTP 200، 7,742 bytes): البند 8 Acceptable use:

> "You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation."

## Findings

1. **Robots متسامح:** كل مسارات cma.gov.sa المستخدمة مسموحة (`User-agent: *` بلا `Disallow`)، بلا `Crawl-delay`.
2. **تعارض حقوق النشر (أساس الحكم):** شروط CMA تقصر النسخ/الطباعة/التحميل على الاستعمال الشخصي أو داخل الجهة مع حفظ إشعار حقوق النشر. الأرشيف العام المنشور على GitHub Pages (`_config.yml` → `https://a-alhusaini.github.io/t3meem`) يحفظ ويعيد نشر نسخ كاملة: `_data/circulars.json` يشير إلى `/assets/pdf/cma-2613974.pdf` و`/assets/pdf/cma-2613524.pdf` و`/assets/pdf/cma-2613583.pdf` و`/assets/pdf/cma-2613523.pdf` و`/assets/pdf/cma-securities-lending.pdf` ولقطات `/assets/html/cma-mdna-disclosure.html` و`/assets/html/cma-results-meetings.html`. هذا يتجاوز الترخيص الشخصي/الداخلي.
3. **إسناد المصدر موجود لكنه غير كافٍ:** كل سند يحمل `source` الرسمي و`entity` = هيئة السوق المالية، لكن الإسناد لا يحول إعادة النشر الكاملة إلى استخدام مرخّص.
4. **User-Agent غير وصفي:** البروفايل يرسل `User-Agent: Mozilla/5.0`، و`common.UA` متصفح Chrome 122 مزيف؛ لا يوجد معرّف t3meem.
5. **لا احترام برمجي لـ robots/Crawl-delay:** `common.fetch_page` و`inspect_websites.py` لا يقرآن `robots.txt`؛ السماح الحالي صدفةً متوافق.
6. **TLS:** cma.gov.sa يتحقق دون `-k`، لكن `common.fetch_page` لديه سقوط تلقائي إلى `curl -k` عند أي خطأ شهادة (مخاطرة عامة).
7. **سلوك خفيف وبلا تجاوزات:** 3 طلبات HTML لكل دورة، كاش 900 ثانية، retries=1، threads=12 على مستوى الجهات (طلب متسلسل لكل جهة)، `EXCLUDE_EXT` يمنع تنزيل PDF تلقائيًا. لا SharePoint `_api`، لا WAF/TLS/CAPTCHA/login bypass، ولا endpoints داخلية.
8. **GLOBAL/SHARED:** `bawadir_probe.py` يسحب bawadir.io آليًا رغم أن البند 8(b) من شروطه يمنع scrape/crawl/automated means؛ تظهر 54 عنصر CMA في اللقطة. تسجَّل كمسألة مشتركة ولا تُستخدم وحدها لتحديد حكم cma (للموقع مكشطة رسمية مباشرة).

## Verdict

**noncompliant** — لا خرق لـ robots.txt ولا منع صريح للحصد الآلي، لكن بند حقوق النشر في شروط CMA يمنع النسخ/التحميل خارج الاستعمال الشخصي أو الداخلي، والأرشيف العام يعيد نشر PDFs ولقطات HTML كاملة لسندات CMA. يلزم إيقاف إعادة الاستضافة العلنية الكاملة أو الحصول على إذن كتابي مسبق.

## Required changes / Mitigations

**مطلوب:**
- إزالة/إيقاف إعادة الاستضافة العلنية الكاملة لملفات PDF ولقطات HTML الخاصة بـ CMA من `assets/` (أو إبقاؤها غير منشورة للاستعمال الداخلي)، والاكتفاء بروابط المصدر الرسمية مع الإسناد وحفظ إشعار حقوق النشر، أو الحصول على إذن كتابي مسبق من الهيئة.
- مراجعة السندات السبعة المدرجة لـ CMA واستبدال الأصول المحلية بروابط المصدر الرسمية.
- إيقاف سحب bawadir.io عبر `bawadir_probe.py` التزامًا بالبند 8(b) من شروطه (مسألة مشتركة).

**تحسينات وقائية:**
- استخدام User-Agent وصفي مثل `t3meem-archive/1.0 (+contact)` بدل متصفح مزيف.
- إضافة فحص برمجي لـ robots.txt وCrawl-delay قبل الطلبات.
- تقييد `insecure_fallback` وتسجيل أي استخدام لـ `curl -k`.
- البقاء على صفحات HTML الرسمية وعدم استخدام SharePoint API المحجوب.

## Evidence quotes

```text
# https://cma.gov.sa/robots.txt (HTTP 200, text/plain, 173 bytes)
User-agent: *


Sitemap: https://cma.gov.sa:443/sitemap.xml
```

```text
# https://cma.gov.sa/pages/terms.aspx (HTTP 200, 40,806 bytes, last modified 11/02/2018)
لا يحق لمستخدم الموقع نسخ أو طباعة أو تحميل أي من محتويات هذا الموقع، إلا للاستعمال الشخصي أو للاستعمال داخل الجهة أو المنظمة التي يكون المستخدم تابع لها، مع المحافظة على حقوق النشر والملكية الفكرية بذات الشكل والطريقة الموجودة في الأصل الذي نسخت أو طبعت أو حملت منه (هيئة السوق المالية ©)
```

```text
# https://cma.gov.sa/en/pages/terms.aspx (HTTP 200)
The user doesn't have the right to copy, print or download any of the content from this website other than for personal use or for use within your company or organization. Any copies made for this purpose must retain all copyright and other proprietary notices in the same form and manner as displayed on the original (i.e. © The Capital Market Authority).
```

```text
# https://cma.gov.sa/pages/privacy.aspx (HTTP 200, 46,364 bytes, last modified 29/11/2026)
يوافق المستخدم على عدم استخدام أو تشجيع أو تعزيز أو تسهيل أو إرشاد الآخرين لاستخدام الخدمات على النحو التالي:
... الوصول إلى أي خدمة أو نظام أو التحقيق فيه دون تصريح ...
تعطيل أي جانب من جوانب الخدمة أو التدخل فيه أو التحايل عليه
```

```text
# https://cma.gov.sa/pages/opendata.aspx (HTTP 200, 40,555 bytes, last modified 03/01/2023)
يمكن استعراضها والاطلاع عليها وتحميلها والاحتفاظ بها بذات الشكل والطريقة الموجودة في الأصل الذي نسخت أو طبعت أو حملت منه، مع مراعاة المحافظة على حقوق النشر والملكية الفكرية في جميع الأحوال.(هيئة السوق المالية ©)
```

```text
# https://cma.gov.sa/RulesRegulations/circulars/Documents/Circular152.pdf
HTTP 200 application/pdf 745,028 bytes, starts with %PDF-1.6
```

```text
# https://bawadir.io/en/terms (HTTP 200, 7,742 bytes)
8. Acceptable use — You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation.
```

```text
# https://bawadir.io/robots.txt (HTTP 200, text/plain, 283 bytes)
User-agent: *
Allow: /
Disallow: /api/
...
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id cma
```
