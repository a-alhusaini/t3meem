# ToS & robots audit — arbiter (فهرس آربيتر — مجمّع)

- **id:** `arbiter`
- **authority:** فهرس آربيتر (مجمّع)
- **listing:** https://law.arbiter.sa/circulars
- **audited:** 2026-12-26
- **verdict:** **noncompliant** (arbiter-specific `sync_originals.py` fetches robots-disallowed SAMA/Mawani paths, and the public archive republishes full Arbiter HTML snapshots and official PDFs against the company IP clause / limited embed model)

## Approach

راجعنا مدخل `arbiter` في `_data/authorities.json`، و`_data/tos_profiles/_template.json`، و`docs/tos/README.md`، و`_data/arbiter_items.json`، و`_data/coverage.json`/`_data/coverage_summary.json`، و`_data/inspection_state.json`، و`_data/authority_probe.json`، و`_data/feeds.json` (لا يوجد RSS/Atom لآربيتر)، و`_data/bawadir_window.json` (لا يظهر فيه arbiter). لا يوجد `_data/fetch_profiles/arbiter.json` ولا `docs/fetch/arbiter.md`، لذا `verify_site_profile.py` لا يفحص arbiter. فحصنا السكربتات المشتركة والمخصصة: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `probe_authorities.py`، `monitor.py`، `coverage_audit.py`، `audit_gaps.py`، `harvest_arbiter.py`، `sync_originals.py`، `update_arbiter_data.py`، `rebuild.py` و`.github/workflows/t3meem.yml` و`ops/cron.example`. لم يُعدَّل أي سكربت أو بروفايل.

**جرد المصادر المستخدمة فعليًا:**
- `law.arbiter.sa` (HTML مُخدَّم من الخادم، Zoho Catalyst):
  - `/circulars` و`/circulars?page=2..195` عبر `harvest_arbiter.py` (30 بندًا/صفحة، 195 صفحة، 5,843 بندًا في الفهرس).
  - `/circular/<slug>` عبر `sync_originals.py` (لقطة HTML لكل بند داخل النافذة) و`inspect_websites.py` (روابط داخلية مكتشفة مثل `/circulars?rank=1` و`/circular/mt-circulars-3686`).
  - `robots.txt` معلن فيه `sitemap.xml` و`sitemap-articles.xml` (8,331 و33,917 رابطًا) لكن السكربتات لا تستخدمهما؛ `/developers` يعلن MCP على `mcp.law.arbiter.sa/mcp` وREST على `/api/v1/{search,analyze,get}` ولا تستخدمهما المكشطة. `/api/` محظور في robots.
- مضيفات المصادر الرسمية التي يجلب منها `sync_originals.py` روابط «المصدر الرسمي/الملفّ»: `www.sfda.gov.sa`، `rulebook.sama.gov.sa`، `mawani.gov.sa`، `socpa.org.sa`، `mt.gov.sa`، `cdn.mt.gov.sa`، `laws-gateway.moj.gov.sa`، `www.jeddah.gov.sa`.
- لا SharePoint `_api`، لا `_next/data`، لا Strapi، لا search proxies، ولا RSS/Atom.
- `arbiter.sa` (موقع الشركة) يظهر في footer فقط ولا تجلبه المكشطة؛ فحصنا شروطه `/ar/terms` و`/en/terms` لأنه الجهة المشغّلة، و`law.arbiter.sa` نفسه بلا صفحة شروط.
- مجمّعات `bawadir`/`rufof` ليست جزءًا من arbiter ولا تظهر عناصر arbiter في لقطتهما؛ لها تدقيقات مستقلة.

## Robots.txt

`https://law.arbiter.sa/robots.txt` → HTTP 200 `text/plain` (125 bytes):

```text
User-agent: *
Allow: /
Disallow: /admin
Disallow: /account
Disallow: /api/
Sitemap: https://law.arbiter.sa/sitemap.xml
Sitemap: https://law.arbiter.sa/sitemap-articles.xml
```

- لا `Crawl-delay`. وفق RFC 9309 longest-match: `/circulars` و`/circulars?page=N` و`/circular/<slug>` تطابق `Allow: /` فقط (طول 1) ولا تطابق `/admin` أو `/account` أو `/api/`؛ فهي **مسموحة** لكلٍّ من UA المكشطة `Mozilla/5.0 (X11; Linux x86_64) t3meem-archive/1.0` و`common.UA` (Chrome 122) وUA `sync_originals.py` المزيف.
- الطلبات الحية: `/circulars` HTTP 200 HTML 64,832 bytes (30 بطاقة، أقصى صفحة 195)، `?page=2` HTTP 200 66,158 bytes (30 بطاقة)، `?page=195` HTTP 200 55,765 bytes (23 بطاقة)، `/circular/sfda-circulars-17281` HTTP 200 HTML 22,373 bytes؛ TLS متحقق دون `-k`.
- **لكن** `sync_originals.py` يجلب مضيفين آخرين بلا فحص robots:
  - `https://rulebook.sama.gov.sa/robots.txt` → HTTP 200 (116 bytes):
    ```text
    User-agent: GoogleBot
    User-agent: Googlebot-Image
    User-agent: AdsBot-Google
    Allow: /
    ...
    User-agent: *
    Disallow: /
    ```
    كل وكلاء t3meem يقعون تحت `*` → `Disallow: /`؛ لذا `/ar/node/11112` و`/sites/default/files/ar_net_file_store/SAMA_AR_11112_VER1.pdf` **محظوران** رغم أن الطلب الحي أعاد 200 (80,674 bytes HTML و263,279 bytes PDF).
  - `https://mawani.gov.sa/robots.txt` → HTTP 200 (1,253 bytes): `Disallow: /` افتراضيًا مع `Allow: /regulations/circulars$` وبعض الأصول، ولا `Allow` لـ `/uploads/`. لذا `https://mawani.gov.sa/uploads/temym41_aec3ff0c55.pdf` **محظور** رغم أنه يعيد 200 `application/pdf` 1,763,560 bytes.
  - المضيفات الأخرى المستخدمة: `www.sfda.gov.sa/robots.txt` (200، `Disallow:` فارغ → مسموح)، `mt.gov.sa/robots.txt` (200، يحظر `/sessions/` فقط → مسار الدليل مسموح)، `cdn.mt.gov.sa/robots.txt` (401 XML → 4xx بلا قيود وفق RFC 9309)، `socpa.org.sa/robots.txt` (404)، `laws-gateway.moj.gov.sa/robots.txt` (404 JSON)، `www.jeddah.gov.sa/robots.txt` (يمنع `/search/` و`/AmanaCP/` فقط) → مسموحة/غير مقيّدة، لكن بلا فحص برمجي. `https://arbiter.sa/robots.txt` (200، 81 bytes) يسمح `/` ويحظر `/api/` و`/__dev/`.
- **الخلاصة:** مسارات `law.arbiter.sa` المستخدمة مسموحة، لكن مكوّن `sync_originals.py` يحمل مسارات محظورة فعليًا على `rulebook.sama.gov.sa` و`mawani.gov.sa/uploads/*`.

## Terms of Service

**law.arbiter.sa — لا صفحة شروط استخدام:** `/terms` و`/ar/terms` و`/en/terms` و`/conditions` و`/usage` و`/copyright` أعادت HTTP 404 (~2,309 bytes). روابط footer هي `/about` و`/disclaimer` و`/privacy` و`/faq` و`/sources` و`/developers`.

- **إخلاء المسؤولية** — `https://law.arbiter.sa/disclaimer` (HTTP 200): «هذه المنصّة ليست مصدرًا رسميًّا للأنظمة واللوائح. النصّ المعتمد هو ما ينشره المصدر الرسمي: هيئة الخبراء بمجلس الوزراء، والبوابة القانونية بوزارة العدل، ومواقع الجهات المصدرة — ورابط المصدر مرفق في كل صفحة.» لا بند يمنع الحصد أو الزحف.
- **سياسة الخصوصية** — `https://law.arbiter.sa/privacy` (HTTP 200): «التصفّح الفهرس والبحث والصفحات التعريفية تُتصفَّح بلا تسجيل، ونصوص الأنظمة والاتفاقيات يقرأ الزائر منها 3 صفحات في اليوم ثم يُطلب التسجيل.» لا بند يمنع الروبوتات/الحصد.
- **الأسئلة الشائعة** — `https://law.arbiter.sa/faq` (HTTP 200): «كيف أضمّن مادة في موقعي أو مدونتي؟ من زرّ «مشاركة» عند المادة اختر «نسخ كود التضمين» ... يظهر في موقعك بطاقةٌ فيها عنوان المادة ونظامها وحالته ومقتطفٌ من نصّها، ورابطٌ إلى المادة كاملةً على البوابة ... والمقتطف محدود الطول، والنص الكامل على البوابة.» أي أن المشاركة المعلنة هي تضمين بمقتطف محدود + رابط، لا نسخ كامل.
- **شروط موقع الشركة** — `https://arbiter.sa/ar/terms` (HTTP 200، 8,988 bytes، آخر تحديث أكتوبر 2026) و`https://arbiter.sa/en/terms` (HTTP 200، 6,849 bytes): تعرّف Platform بأنها `arbiter.sa` وبوابة العملاء «وما يرتبط بهما من خدمات رقمية»، وتنص في **الملكية الفكرية**: «جميع حقوق الملكية الفكرية المتعلقة بالمنصة — بما في ذلك الاسم التجاري والشعار والتصميم والمحتوى والبرمجيات — مملوكة للشركة أو مرخصة لها، ولا يجوز نسخها أو إعادة إنتاجها أو استخدامها دون إذن كتابي مسبق.» الإنجليزي: «All intellectual property rights relating to the Platform — including the trade name, logo, design, content and software — are owned by or licensed to the Company and may not be copied, reproduced or used without prior written permission.» لا بند صريح ضد الحصد الآلي؛ تمنع «محاولة الوصول غير المصرح به ... أو التحايل على أدوات الحماية» و«إعادة نشر أو بيع الاستشارات». انطباقها على `law.arbiter.sa` غير محسوم لعدم وجود شروط خاصة بالبوابة، لكنها مخاطرة حقوق نشر قائمة.
- **واجهات المطورين** — `https://law.arbiter.sa/developers` (HTTP 200): MCP `https://mcp.law.arbiter.sa/mcp` (OAuth 2.1 بحدود شهرية/يومية) وREST للشركاء `/api/v1/search` و`/api/v1/analyze` و`/api/v1/get`؛ المكشطة لا تستخدمها، و`/api/` محظور في robots أصلًا.

## Findings

1. **Robots لـ law.arbiter.sa متسامح:** كل مسارات الفهرس والتفاصيل المستخدمة مسموحة (`Allow: /` بلا قاعدة أطول معارضة) وبلا `Crawl-delay`.
2. **خرق robots في مكوّن arbiter المخصص (أساس noncompliant):** `sync_originals.py` ينزّل `rulebook.sama.gov.sa/ar/node/11112` وPDF الخاص به (robots: `User-agent: * / Disallow: /`) و`mawani.gov.sa/uploads/temym41_aec3ff0c55.pdf` (robots: `Disallow: /` بلا Allow لـ `/uploads/`)، والطلبات الحية أعادت 200. لا يوجد فحص robots في `sync_originals.py` ولا `harvest_arbiter.py` ولا `common.py`.
3. **إعادة نشر علنية كاملة:** `_data/arbiter_items.json` فيه 21 بندًا كلها تشير إلى html/pdf محليين (17 لقطة HTML فريدة و17 ملف PDF/صورة فريد) منشورة علنًا عبر GitHub Pages (`_config.yml`: `https://a-alhusaini.github.io/t3meem`). لقطة `assets/html/sfda-circulars-17281.html` (28,643 bytes في git) صفحة law.arbiter.sa كاملة، و`assets/pdf/sfda-circulars-17281.pdf` (1,253,784 bytes) ملف رسمي كامل. نموذج المشاركة الرسمي هو تضمين بمقتطف محدود + رابط، وبند الملكية الفكرية في `arbiter.sa/ar/terms` يمنع نسخ/إعادة إنتاج المحتوى دون إذن كتابي.
4. **غموض الشروط:** لا صفحة شروط لـ `law.arbiter.sa` (404)، و`disclaimer`/`privacy`/`faq` لا تمنع الحصد الآلي صراحةً، وشروط الشركة `arbiter.sa/ar/terms` تقيّد النسخ/إعادة الإنتاج. يلزم توضيح/إذن.
5. **User-Agent غير وصفي:** `sync_originals.py` يرسل `Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/536.36` (بلا t3meem)، و`common.UA` يرسل Chrome 122 على Windows؛ `harvest_arbiter.py` يرسل `Mozilla/5.0 (X11; Linux x86_64) t3meem-archive/1.0` (شبه وصفي).
6. **TLS/حماية:** law.arbiter.sa يتحقق TLS دون `-k` (`tls_insecure=false`)، لكن `common.fetch_page` لديه `insecure_fallback=True` يسقط إلى `curl -k` عند أي خطأ TLS. لا تجاوز CAPTCHA/تسجيل/جدار دفع، ولا استخدام `/api/` المحظور أو SharePoint/Next.js/Strapi/search proxies.
7. **الوتيرة:** `harvest_arbiter.py --refresh` يوميًا (GitHub Actions/cron) يطلب ~195 صفحة فهرس بـ8 خيوط، و`sync_originals.py` بـ6 خيوط للتفاصيل والملفات بلا تأخير. لا Crawl-delay معلن؛ الكاش موجود لكن `--refresh` يتجاوزه.
8. **مستهلكات الكاش:** `update_arbiter_data.py` و`monitor.py` و`audit_gaps.py` و`coverage_audit.py` لا تجري طلبات HTTP إلى law.arbiter.sa؛ تقرأ `/tmp/t3meem-harvest/items.jsonl` وتُنتج روابط `/circular/<slug>`. لا بروفايل fetch ولا `docs/fetch/arbiter.md`؛ `verify_site_profile.py` لا يفحص arbiter.
9. **لا GLOBAL/SHARED:** arbiter غير موجود في `_data/bawadir_window.json` ولا في `_data/feeds.json`؛ تدقيقات bawadir/rufof مستقلة.

## Verdict

**noncompliant** — رغم أن robots.txt لـ `law.arbiter.sa` يسمح بالمسارات المستخدمة ولا توجد شروط خاصة بالبوابة تمنع الحصد صراحةً، فإن السكربت المخصص `sync_originals.py` يجلب مسارات محظورة في robots.txt لـ `rulebook.sama.gov.sa` (`Disallow: /` لوكيلنا) و`mawani.gov.sa/uploads/*`، والأرشيف العام يعيد نشر 17 لقطة HTML كاملة لصفحات law.arbiter.sa و17 ملف PDF/صورة فريد علنًا بما يتعارض مع نموذج التضمين المحدود وبند الملكية الفكرية في شروط شركة آربيتر. يلزم إيقاف الجلب من المضيفات المحظورة وإزالة إعادة النشر الكاملة أو الحصول على إذن كتابي.

## Required changes / Mitigations

**مطلوب:**
- إيقاف `sync_originals.py` عن جلب `rulebook.sama.gov.sa/ar/node/*` و`/sites/default/files/*` و`mawani.gov.sa/uploads/*` لأي UA من t3meem (أو استخدام مسار مسموح صراحةً/الحصول على إذن كتابي)، وإضافة فحص robots/Crawl-delay إلزاميًا لكل مضيف قبل أي تنزيل.
- إزالة/تقييد إعادة النشر العلنية الكاملة للقطات HTML لصفحات `law.arbiter.sa` والملفات الرسمية الكاملة من `assets/html` و`assets/pdf` و`assets/img` (أو إبقاؤها غير منشورة/داخلية)، والاكتفاء ببطاقة/مقتطف محدود + روابط `law.arbiter.sa` والمصدر الرسمي على نمط التضمين الرسمي، أو الحصول على إذن كتابي مسبق من آربيتر والجهات المصدرة.
- مراجعة بنود `_data/arbiter_items.json` الـ21 (17 أصلًا فريدًا لكل نوع) واستبدال الأصول المحلية بروابط أو ترخيص، مع إبقاء الإسناد ورابط المصدر.
- التواصل مع آربيتر (`info@arbiter.sa`) لتوضيح انطباق شروط `arbiter.sa/ar/terms` على `law.arbiter.sa` وطلب إذن/وتيرة مناسبة.

**تحسينات وقائية:**
- توحيد User-Agent وصفي مثل `t3meem-archive/1.0 (+contact)` في `sync_originals.py` و`common.py` و`harvest_arbiter.py`.
- إضافة قراءة robots.txt وتطبيق RFC 9309 longest-match وCrawl-delay برمجيًا في `common.fetch_page` وكل السكربتات، مع فشل آمن عند تعذّر robots.
- تقليل التوازي (بدل 8/6 خيوط) وإضافة تأخير/تسلسل والتحديث التدريجي بدل جلب 195 صفحة يوميًا.
- تقييد `insecure_fallback` أو إلغاؤه افتراضيًا وتسجيل أي `curl -k`.
- البقاء على الصفحات العامة فقط وعدم استخدام `/api/` المحظور أو MCP/REST المحمي أو SharePoint/Next.js/Strapi/search proxies أو تجاوز أي حماية.

## Evidence quotes

```text
# https://law.arbiter.sa/robots.txt (HTTP 200, text/plain, 125 bytes)
User-agent: *
Allow: /
Disallow: /admin
Disallow: /account
Disallow: /api/
Sitemap: https://law.arbiter.sa/sitemap.xml
Sitemap: https://law.arbiter.sa/sitemap-articles.xml
```

```text
# https://rulebook.sama.gov.sa/robots.txt (HTTP 200, text/plain, 116 bytes)
User-agent: GoogleBot
User-agent: Googlebot-Image
User-agent: AdsBot-Google
Allow: /
 
 
 
User-agent: *
Disallow: /
```

```text
# https://mawani.gov.sa/robots.txt (HTTP 200, text/plain, 1,253 bytes) — مقتطف
User-agent: *
Disallow: /
...
Allow: /regulations/circulars$
...
# لا Allow لـ /uploads/ => /uploads/temym41_aec3ff0c55.pdf محظور
```

```text
# https://law.arbiter.sa/terms => HTTP 404 text/html 2,309 bytes ("غير موجود")
# وكذلك /ar/terms و/en/terms و/conditions و/usage و/copyright => 404
```

```text
# https://law.arbiter.sa/disclaimer (HTTP 200)
هذه المنصّة ليست مصدرًا رسميًّا للأنظمة واللوائح. النصّ المعتمد هو ما ينشره المصدر الرسمي: هيئة الخبراء بمجلس الوزراء، والبوابة القانونية بوزارة العدل، ومواقع الجهات المصدرة — ورابط المصدر مرفق في كل صفحة.
```

```text
# https://law.arbiter.sa/privacy (HTTP 200)
التصفّح الفهرس والبحث والصفحات التعريفية تُتصفَّح بلا تسجيل، ونصوص الأنظمة والاتفاقيات يقرأ الزائر منها 3 صفحات في اليوم ثم يُطلب التسجيل.
```

```text
# https://law.arbiter.sa/faq (HTTP 200)
من زرّ «مشاركة» عند المادة اختر «نسخ كود التضمين» ... يظهر في موقعك بطاقةٌ فيها عنوان المادة ونظامها وحالته ومقتطفٌ من نصّها، ورابطٌ إلى المادة كاملةً على البوابة ... والمقتطف محدود الطول، والنص الكامل على البوابة.
```

```text
# https://arbiter.sa/ar/terms (HTTP 200, 8,988 bytes)
الملكية الفكرية: جميع حقوق الملكية الفكرية المتعلقة بالمنصة — بما في ذلك الاسم التجاري والشعار والتصميم والمحتوى والبرمجيات — مملوكة للشركة أو مرخصة لها، ولا يجوز نسخها أو إعادة إنتاجها أو استخدامها دون إذن كتابي مسبق.
```

```text
# https://arbiter.sa/en/terms (HTTP 200, 6,849 bytes)
All intellectual property rights relating to the Platform — including the trade name, logo, design, content and software — are owned by or licensed to the Company and may not be copied, reproduced or used without prior written permission.
```

```text
# https://law.arbiter.sa/developers (HTTP 200)
خادم MCP للبوابة: https://mcp.law.arbiter.sa/mcp ... واجهة REST للشركاء (عقد المعرفة v1.1) ... /api/v1/search و /api/v1/analyze و /api/v1/get
```

```text
# https://rulebook.sama.gov.sa/ar/node/11112 => HTTP 200 text/html 80,674 bytes (محظور robots)
# https://rulebook.sama.gov.sa/sites/default/files/ar_net_file_store/SAMA_AR_11112_VER1.pdf => 200 application/pdf 263,279 bytes (محظور robots)
# https://mawani.gov.sa/uploads/temym41_aec3ff0c55.pdf => 200 application/pdf 1,763,560 bytes (محظور robots)
```

```text
# إعادة النشر من git HEAD:
assets/html/sfda-circulars-17281.html (28,643 bytes) — صفحة law.arbiter.sa كاملة
assets/pdf/sfda-circulars-17281.pdf (1,253,784 bytes) — ملف رسمي كامل
_data/arbiter_items.json: 21 بندًا، كلها بـ html/pdf محليين (17 لقطة HTML فريدة و17 أصلًا فريدًا لـ PDF/صورة)
```

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id arbiter
```
