# ToS & robots audit — ecza (هيئة المدن والمناطق الاقتصادية الخاصة — ECZA)

- **id:** `ecza`
- **authority:** هيئة المدن والمناطق الاقتصادية الخاصة (ECZA)
- **listing:** https://www.ecza.gov.sa/ar/ (→ 308 `/ar` → 301 `https://ecza.gov.sa/ar`)
- **audited:** 2026-12-26
- **verdict:** **conditional** (robots.txt allows every actively used path and has no Crawl-delay; Terms of Use do not ban polite automated collection but restrict content reuse to personal/research/non-commercial purposes with attribution to ECZA and forbid identity impersonation / implying official endorsement; shared `common.UA` is a spoofed Chrome/122 string, no programmatic robots/Crawl-delay enforcement, and future full re-publishing needs copyright care; no ecza content is currently re-hosted; shared bawadir ToS violation recorded separately as GLOBAL/SHARED)

## Approach

راجعنا `_data/fetch_profiles/ecza.json`، `docs/fetch/ecza.md`، مدخل `ecza` في `_data/authorities.json` (method=manual، bawadir_id=ecza)، `_data/tos_profiles/_template.json`، `docs/tos/README.md`، `_data/feeds.json` (لا يوجد ecza)، إضافةً إلى السكربتات: `common.py`، `inspect_websites.py`، `verify_site_profile.py`، `monitor.py`، `coverage_audit.py`، `probe_authorities.py`، `bawadir_probe.py` (لأن ECZA تظهر كجهة في إدراج بوادر)، و`watch_indexes.py`/`harvest_arbiter.py` (لا يشملان ecza)، مع ملفات الحالة `_data/inspection_state.json`، `_data/authority_probe.json`، `_data/coverage.json`، `_data/sweep_log.json`، `_data/bawadir_window.json`. تم الجلب الحي بـ curl وPython، وتقييم robots وفق RFC 9309 (أطول تطابق، السماح عند التعادل). لم يُعدَّل أي سكربت أو بروفايل.

**جرد المصادر والـendpoints الحية المستخدمة (كلها على المضيف `ecza.gov.sa` و`www.ecza.gov.sa` المحوَّل إليه):**
- **البروفايل `_data/fetch_profiles/ecza.json` (strategy=html-section):**
  - `https://ecza.gov.sa/ar/regulations` — HTTP 200 HTML 156,178 بايت؛ و`?page=2` → 200 (155,791 بايت)، `?page=3` → 200 (151,665 بايت)، وصفحات التفاصيل مثل `/ar/regulations/marketing-naming-controls-ec-sez` (200، 144,951 بايت) و`/ar/regulations/customer-care-rules-in-ec` (200، 175,670 بايت).
  - `https://ecza.gov.sa/ar/media-center/announcements` — 200 HTML 126,244 بايت؛ وصفحات الإعلانات `/ar/media-center/announcements/system-maintenance-window` و`/new-service-catalog-launch` (200).
  - `https://ecza.gov.sa/ar/knowledge-centre` — 200 HTML 130,659 بايت؛ تحتوي رابط PDF `/api/media/sites/default/files/knowledge-documents/SEZ-Brochure.pdf` (200 `application/pdf`، 19,587,701 بايت).
  - `https://ecza.gov.sa/sitemap.xml` — 200 `application/xml` 100,049 بايت، 278 رابطًا (لا يسرد PDFs).
  - أصول PDF مذكورة في discovered/الملاحظات: `/api/media/sites/default/files/2026-10/customer-care-rules-economic-cities.pdf` (200 `application/pdf`، 16,349,269 بايت) و`SEZ-Brochure.pdf`. لا ينزّلها أي سكربت لـ ecza حاليًا.
- **الإدراج `_data/authorities.json#ecza`:** `https://www.ecza.gov.sa/ar/` يعيد 308 ثم 301 إلى `https://ecza.gov.sa/ar` (200، 197,545 بايت). `probe_authorities.py` يفحص الإدراج ويتحقق من `https://www.ecza.gov.sa/ar/sitemap-page` → 200 بعد 301 (147,410 بايت). `inspect_websites.py` يقرأ البروفايل فيجلب المصادر الأربعة صراحةً ثم يتبع حتى صفحتين داخليتين مكتشفتين (تفاصيل `/ar/regulations/...`). `verify_site_profile.py` يجلب المصادر الأربعة. `monitor.py` يشغّل `inspect_websites.run()` و`coverage_audit.py` يقرأ السجلات المحلية فقط.
- **لا feeds/RSS/Atom/API مستخدم:** `_data/feeds.json` لا يحوي أي خلاصة لـ ecza (0)؛ لا RSS/Atom معلن؛ لا SharePoint `_api`، ولا Next.js `_next/data`، ولا Strapi، ولا search proxy مستخدم؛ `/ar/search?q=تعميم` يعيد 200 (121,273 بايت) لكن لا يستخدمه أي سكربت.
- **مجمّع مشترك:** `bawadir.io` عبر `bawadir_probe.py` — `https://bawadir.io/en/regulators/ecza` (200، 32,051 بايت، 7 مقالات، كلها خارج النافذة) و`?from=2026-09-21&to=2026-12-22&sort=newest` (200، 23,511 بايت، صفر مقالات)؛ `_data/bawadir_window.json` يحوي 0 عنصر لـ ecza، و`_data/coverage.json` يسجل `auth:ecza` مستبعدًا واحدًا «لا تعاميم داخل النافذة». لا ذكر لـ ecza في `_data/arbiter_items.json` ولا `_data/watch_state.json`.

## Robots.txt

**`https://ecza.gov.sa/robots.txt`** → HTTP 200 `text/plain` (100 بايت):

```text
User-Agent: *
Allow: /
Allow: /api/media/
Disallow: /api/

Sitemap: https://ecza.gov.sa/sitemap.xml
```

- **`https://www.ecza.gov.sa/robots.txt`** → HTTP 301 إلى النطاق الرئيسي ثم 200؛ `diff` بين النسختين فارغ (متطابقتان).
- **لا `Crawl-delay`** (`null`).
- الوكيل الفعّال هو `common.UA` (Chrome/122) وأي وكيل آخر؛ لا توجد مجموعة `User-agent` خاصة، فتطبق مجموعة `User-Agent: *`.
- **تقييم RFC 9309 longest-match:**
  - كل مسارات `/ar/...` (بما فيها `/ar/regulations` و`?page=2/3` و`/ar/media-center/announcements` و`/ar/knowledge-centre` وصفحات التفاصيل `/ar/regulations/<slug>` و`/ar/media-center/announcements/<slug>`) و`/sitemap.xml` لا تطابق `Disallow: /api/`؛ أطول قاعدة مطابقة لها `Allow: /` (طول 1) ⇒ **Allowed**.
  - ملفات `/api/media/sites/default/files/...` تطابق `Allow: /api/media/` (طول 11) و`Disallow: /api/` (طول 5)؛ الأطول هو `Allow: /api/media/` ⇒ **Allowed**.
  - المسارات الأخرى تحت `/api/` (مثل `/api/assistant` و`/api/feedback`) محجوبة بـ `Disallow: /api/`، لكن لا يستخدمها أي سكربت أو بروفايل لـ ecza.
  - **لا يوجد أي مسار مستخدم Disallowed.**
- **bawadir.io (المكوّن المشترك):** `https://bawadir.io/robots.txt` → HTTP 200 (4,099 بايت) فيه `Allow: /` و`Disallow: /api/` ومسارات signin/verify/settings/digest/confirm/unsubscribe و`/en/browse?` و`/*?*partial=` و`/*?*count=`؛ `/en/regulators` و`/en/regulators/ecza?...` مسموحان، بلا `Crawl-delay`.

## Terms of Service

الروابط الرسمية الحية في تذييل الصفحة الرئيسية وخريطة الموقع:
- **شروط الاستخدام:** `https://ecza.gov.sa/ar/page/terms-of-use` (HTTP 200، 136,708 بايت، آخر تحديث 20 سبتمبر 2026) والنسخة الإنجليزية `https://ecza.gov.sa/en/page/terms-of-use` (HTTP 200، 117,746 بايت، Page last updated September 20, 2026).
- **سياسة الخصوصية:** `/ar/page/privacy-policy` (200، 140,616 بايت).
- **سياسة حماية البيانات الشخصية:** `/ar/page/personal-data-protection-policy` (200، 203,716 بايت).
- **البيانات المفتوحة:** `/ar/page/open-data` (200، 123,544 بايت) — تحيل إلى البوابة الوطنية `https://open.data.gov.sa/ar/publishers/329721ba-99f0-420a-99a7-3a914443348c`.
- **سياسة إخلاء المسؤولية:** `/ar/page/disclaimer-policy` (200، 129,114 بايت).
- **اتفاقية مستوى الخدمة:** `/ar/page/service-level-agreement` (200، 136,289 بايت).
- **ملفات تعريف الارتباط:** `/ar/page/cookie-policy` (200، 130,244 بايت).
- صفحة `information-security-policy` (200) فارغة المحتوى، و`e-participation/policy` (200) عن المشاركة الإلكترونية وليست شروط حصد. المسارات المقترحة `safe-use-policy` و`safe-usage-policy` و`/ar/page/terms` و`/terms` أعادت **404**. لا توجد صفحة شروط API منفصلة.

**الاقتباسات الحرفية المهمة (شروط الاستخدام):**
- البند 3 «الاستخدام المقبول»: «عند استخدام الموقع، يلتزم المستخدم بعدم القيام بأي من الآتي: ... استخدام وسائل آلية لجمع المعلومات من الموقع بصورة تؤثر على تشغيله أو تخالف الأنظمة المعمول بها.» (الإنجليزية: “Use automated methods to collect information where such activity affects website operation or violates applicable requirements.”)
- البند 3 أيضًا: «محاولة الوصول غير المصرح به إلى الموقع أو أنظمته أو قواعد بياناته.» و«انتحال صفة شخص أو جهة أخرى أو تقديم بيانات مضللة عن الهوية.» و«استخدام محتوى الموقع بطريقة تنتهك حقوق الملكية الفكرية أو حقوق الآخرين.»
- البند 5 «الملكية الفكرية»: «ما لم يذكر خلاف ذلك، تعود حقوق المحتوى المنشور في الموقع، بما في ذلك النصوص والهوية البصرية والتصاميم والرسومات والمواد الرقمية، إلى الهيئة أو تستخدم بموجب حقوق أو تراخيص نظامية.»
- البند 5: «يجوز الاستفادة من المحتوى للأغراض الشخصية أو البحثية أو غير التجارية، مع الإشارة إلى هيئة المدن والمناطق الاقتصادية الخاصة كمصدر، ما لم تنص شروط خاصة على خلاف ذلك.» (الإنجليزية: “Content may be used for personal, research or non-commercial purposes with appropriate acknowledgement of the Economic Cities and Special Zones Authority as the source, unless specific terms provide otherwise.”)
- البند 5: «ولا يجوز استخدام شعار الهيئة أو هويتها أو أي من علاماتها بطريقة توحي بوجود اعتماد أو شراكة أو ارتباط رسمي دون موافقة مسبقة من الهيئة.»
- مقدمة البند 1: «يخضع استخدام هذا الموقع للشروط والأحكام المبينة أدناه. ويعد دخول المستخدم إلى الموقع أو استخدام أي من محتوياته أو خدماته موافقة على هذه الشروط والأحكام.»
- سياسة إخلاء المسؤولية: «لا تحل المعلومات المنشورة في الموقع محل الأنظمة أو اللوائح أو القرارات أو الوثائق الرسمية المعتمدة ... وفي حال وجود اختلاف بين محتوى الموقع وأي نص نظامي أو قرار رسمي نافذ، تكون الأولوية للنص النظامي أو القرار الرسمي.»

**النتيجة:** لا يوجد بند يمنع الحصد/الزحف الآلي أو bots/data mining منعًا مطلقًا؛ القيد على «الوسائل الآلية» في البند 3 مشروط بأن يؤثر ذلك على تشغيل الموقع أو يخالف الأنظمة. يوجد شرط استخدام المحتوى للأغراض الشخصية/البحثية/غير التجارية مع الإسناد للهيئة، ومنع صريح لانتحال الصفة/البيانات المضللة واستخدام الشعار بما يوحي باعتماد رسمي. توجد إشارة للبيانات المفتوحة لكنها عبر البوابة الوطنية وليست ترخيصًا لموقع الهيئة.

**شروط بوادر (GLOBAL/SHARED):** `https://bawadir.io/en/terms` (HTTP 200، 23,919 بايت، Effective 29 August 2026)، البند 8 Acceptable use:

> "You agree not to: (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model; (d) circumvent any access, security, or rate-limiting measure; or (e) use the Service unlawfully or in a way that harms its operation."

## Findings

1. **Robots متسامح:** `ecza.gov.sa/robots.txt` (HTTP 200، 100 بايت) يسمح بـ `/` و`/api/media/` ويمنع `/api/` فقط، بلا Crawl-delay؛ `www` يحيل 301 إلى نسخة مطابقة. جميع المسارات المستخدمة فعليًا مسموحة وفق RFC 9309؛ `/api/media/*.pdf` مسموح لأن `Allow: /api/media/` أطول من `Disallow: /api/`. لا يوجد مسار Disallowed مستخدم.
2. **لا مخالفة شروط صريحة للحصد:** البند 3 يحظر الوسائل الآلية فقط إذا «تؤثر على تشغيله أو تخالف الأنظمة المعمول بها». الحجم الحالي مهذب (4 مصادر بروفايل + حتى صفحتين مكتشفتين لكل دورة، كاش 900 ثانية، retries=1، بلا تنزيل PDF آلي وبلا ترقيم واسع).
3. **قيود حقوق النشر والإسناد:** البند 5 يجيز الاستخدام الشخصي/البحثي/غير التجاري مع الإشارة إلى الهيئة كمصدر، ويمنع استخدام الشعار/الهوية بما يوحي باعتماد أو شراكة دون موافقة. أي أرشفة مستقبلية يجب أن تحمل الإسناد الصريح «هيئة المدن والمناطق الاقتصادية الخاصة (ECZA)» ورابط المصدر الرسمي.
4. **لا إعادة نشر حالية لمحتوى ecza:** `_data/circulars.json` و`_data/manual_items.json` و`_data/arbiter_items.json` لا تذكر ecza، ولا ملفات ecza تحت `assets/` (لم يُعثر على أصول متتبعة)؛ `_data/coverage.json` يسجل `auth:ecza` مستبعدًا واحدًا «لا تعاميم داخل النافذة» و0 مؤرشف، و`_data/bawadir_window.json` يحوي 0 عنصر لـ ecza. `inspect_websites.py` يخزن هاشات/بيانات وصفية/مرشحات فقط. لذا لا توجد مخالفة نشر نشطة.
5. **سلوك الجلب:** `common.UA` سلسلة متصفح Chrome/122 مموّهة (`Mozilla/5.0 (Windows NT 10.0; Win64; x64) ... Chrome/122.0 Safari/537.36`) وليست وصفية؛ البروفايل `headers=[]` ولا ترويسات خاصة، فقط `Accept-Language` و`Upgrade-Insecure-Requests` المشتركة. `common.fetch_page` لا يجلب robots.txt ولا يطبق RFC 9309 أو Crawl-delay. TLS يتحقق طبيعيًا لـ ecza.gov.sa دون `-k` (`tls_insecure=false`؛ curl العادي أعاد 200) رغم وجود fallback `-k` افتراضي في `common.py`. لا تجاوز WAF/CAPTCHA/login/paywall.
6. **لا feeds/RSS/API غير موثق لـ ecza:** لا خلاصة في `_data/feeds.json`؛ لا RSS/Atom معلن؛ لا SharePoint `_api` ولا `_next/data` ولا Strapi ولا search proxy. الاعتماد كله HTML رسمي + `sitemap.xml` + PDFs معلنة تحت `/api/media/` المسموح.
7. **GLOBAL/SHARED (لا يحدد الحكم):** ECZA تظهر كـ regulator حي على `https://bawadir.io/en/regulators/ecza` (HTTP 200، 7 مقالات خارج النافذة؛ 0 عنصر داخل نافذة 2026-09-21..2026-12-22) و`bawadir_probe.py` يسحبها ضمن 78 جهة؛ شروط بوادر البند 8(a)(b)(c) تمنع صراحةً الحصد الآلي وإعادة النشر واستخدام المحتوى لتدريب النماذج. تُسجَّل كمخالفة مشتركة يجب حلها على مستوى المشروع ولا تُستخدم لحكم ecza لأن للجهة بروفايلًا رسميًا مباشرًا.
8. **اتساق الحالة المحفوظة:** `_data/inspection_state.json` (ecza، 2026-12-22، status=ok، HTTP 200، final_url=https://ecza.gov.sa/ar، tls_insecure=false، new=[]) و`_data/authority_probe.json` (ok=true، HTTP 200، 198,331 بايت، capability=page-no-circ، feeds=[sitemap-page]) و`_data/sweep_log.json` (found=[]) متسقة مع التحقق الحي. أُضيف البروفايل في 2026-12-26 لذا الدورة القادمة ستجلب مصادر البروفايل الأربعة صراحةً.

## Verdict

**`conditional`** — لا يوجد مسار robots محظور مستخدم، ولا منع صريح للحصد الآلي في شروط ECZA، ولا محتوى ecza معاد نشره حاليًا. لكن المخاطر قابلة للإدارة وتستوجب معالجة: UA متصفح مزيّف (مع بند يمنع انتحال الصفة/البيانات المضللة)، غياب فحص robots/Crawl-delay برمجيًا، وشروط الملكية الفكرية التي تجيز الاستخدام الشخصي/البحثي/غير التجاري فقط مع الإسناد وتمنع الإيحاء بالاعتماد الرسمي (مهم لأي أرشفة مستقبلية). كما تُسجَّل مخالفة شروط بوادر كمسألة GLOBAL/SHARED منفصلة.

## Required changes / Mitigations

**Required changes:**
- استبدال `common.UA` المزيّف (Chrome/122) بوكيل وصفي صادق يذكر t3meem والغرض ورابط المشروع، أو تعيين `User-Agent` وصفي لطلبات `ecza.gov.sa` (تفاديًا للبند 3 «انتحال صفة شخص أو جهة أخرى أو تقديم بيانات مضللة عن الهوية»).
- إضافة فحص `robots.txt` وتطبيق RFC 9309 (مطابقة UA + longest-match + wildcards) و`Crawl-delay` برمجيًا في `common.fetch_page` قبل أي طلب، ورفض أي مسار محجوب تلقائيًا (خصوصًا `/api/` غير `/api/media/`).
- ضمان الإسناد الصريح «هيئة المدن والمناطق الاقتصادية الخاصة (ECZA)» ورابط المصدر الرسمي في أي عرض مستقبلي لمحتوى ecza، والاقتصار على الاستخدام غير التجاري/البحثي، وعدم استخدام شعار الهيئة أو الإيحاء باعتماد/شراكة (البند 5).
- تجنّب إعادة استضافة PDF/HTML كامل لـ ecza علنًا ما لم يُتحقق من توافق ذلك مع البند 5؛ الاكتفاء حاليًا بالبيانات الوصفية والمقتطفات القصيرة والروابط الرسمية.
- GLOBAL/SHARED: إيقاف `bawadir_probe.py` أو الحصول على إذن كتابي من bawadir.io، وعدم إعادة توزيع لقطة بوادر أو استخدامها لتدريب النماذج (البند 8(a)(b)(c)).

**Mitigations:**
- الإبقاء على حجم الطلبات المنخفض (4 مصادر بروفايل + حتى صفحتين مكتشفتين، كاش 900 ثانية، retries=1، بلا تنزيل PDF آلي وبلا ترقيم واسع) لتفادي أي تأثير على تشغيل الموقع (البند 3).
- إبقاء تحقق TLS العادي دون `-k` لمضيف `ecza.gov.sa` وعدم إضافة ترويسات منتحلة أو محاولات تجاوز CAPTCHA/WAF/مصادقة.
- الاعتماد على المسارات العامة المعلنة (`/ar/regulations`، الإعلانات، مركز المعرفة، `sitemap.xml`) والامتناع عن `/api/` غير `/api/media/`.
- مراجعة robots.txt والشروط دوريًا (آخر تدقيق 2026-12-26) قبل أي تعديل على البروفايل أو إضافة مضيف/مسار، والتحقق من عدم تغيّر البند 3 أو البند 5.
- الإبقاء على عدم أرشفة/إعادة نشر أي محتوى ecza حاليًا (0 عنصر مؤرشف) وعدم إضافة عنصر إلا بعد تقييم حقوق النشر والإسناد.

## Evidence quotes

- **robots.txt** (`https://ecza.gov.sa/robots.txt`, HTTP 200, 100 bytes): `User-Agent: *` / `Allow: /` / `Allow: /api/media/` / `Disallow: /api/` / `Sitemap: https://ecza.gov.sa/sitemap.xml` — بلا `Crawl-delay`. `www.ecza.gov.sa/robots.txt` → 301 ثم 200 بمحتوى مطابق (`diff` فارغ).
- **Longest-match RFC 9309:** `/ar/...` و`/sitemap.xml` تطابق `Allow: /` (1) ⇒ مسموحة؛ `/api/media/...` يطابق `Allow: /api/media/` (11) مقابل `Disallow: /api/` (5) ⇒ مسموح؛ `/api/` الأخرى محجوبة وغير مستخدمة.
- **sitemap.xml** (`https://ecza.gov.sa/sitemap.xml`, HTTP 200 `application/xml`, 100,049 bytes): 278 رابطًا، يتضمن جميع صفحات السياسات السبع وصفحات الأنظمة والإعلانات.
- **Live sources:** `/ar/regulations` 200 (156,178 bytes)، `?page=2` 200 (155,791)، `?page=3` 200 (151,665)، `/ar/media-center/announcements` 200 (126,244)، `/ar/knowledge-centre` 200 (130,659)، صفحات التفاصيل 200، و`https://www.ecza.gov.sa/ar/` → 308 ثم 301 ثم 200 (197,545 bytes).
- **PDFs:** `https://ecza.gov.sa/api/media/sites/default/files/knowledge-documents/SEZ-Brochure.pdf` → 200 `application/pdf` (19,587,701 bytes)؛ `.../2026-10/customer-care-rules-economic-cities.pdf` → 200 `application/pdf` (16,349,269 bytes)؛ مسموحة بـ `Allow: /api/media/` وغير معاد استضافتها.
- **Terms of Use (Arabic)** (`https://ecza.gov.sa/ar/page/terms-of-use`, HTTP 200, 136,708 bytes, آخر تحديث 20 سبتمبر 2026): البند 3: «استخدام وسائل آلية لجمع المعلومات من الموقع بصورة تؤثر على تشغيله أو تخالف الأنظمة المعمول بها»، «محاولة الوصول غير المصرح به إلى الموقع أو أنظمته أو قواعد بياناته»، «انتحال صفة شخص أو جهة أخرى أو تقديم بيانات مضللة عن الهوية». البند 5: «يجوز الاستفادة من المحتوى للأغراض الشخصية أو البحثية أو غير التجارية، مع الإشارة إلى هيئة المدن والمناطق الاقتصادية الخاصة كمصدر، ما لم تنص شروط خاصة على خلاف ذلك»، «ولا يجوز استخدام شعار الهيئة أو هويتها أو أي من علاماتها بطريقة توحي بوجود اعتماد أو شراكة أو ارتباط رسمي دون موافقة مسبقة من الهيئة».
- **Terms of Use (English)** (`https://ecza.gov.sa/en/page/terms-of-use`, HTTP 200, 117,746 bytes): “Use automated methods to collect information where such activity affects website operation or violates applicable requirements.” / “Content may be used for personal, research or non-commercial purposes with appropriate acknowledgement of the Economic Cities and Special Zones Authority as the source, unless specific terms provide otherwise.”
- **Open Data** (`https://ecza.gov.sa/ar/page/open-data`, HTTP 200): «البيانات المفتوحة هي تلك البيانات التي يُمكن لأي فرد استخدامها بحرية ودون قيود تقنية أو مالية أو قانونية، وأيضًا إعادة استخدامها ونشرها مع مراعاة متطلبات الرخصة القانونية...» مع رابط خارجي `https://open.data.gov.sa/ar/publishers/329721ba-99f0-420a-99a7-3a914443348c`؛ لا شروط API منفصلة.
- **Disclaimer / Privacy / PDP / SLA / Cookies / InfoSec / e-participation** all HTTP 200؛ `/ar/page/safe-use-policy` و`/ar/page/safe-usage-policy` و`/ar/terms` و`/ar/page/terms` → 404.
- **Bawadir robots** (`https://bawadir.io/robots.txt`, HTTP 200, 4,099 bytes): `User-agent: *` / `Allow: /` / `Disallow: /api/` … `Disallow: /en/browse?` / `Disallow: /*?*partial=` / `Disallow: /*?*count=` — بلا Crawl-delay؛ مسارات ecza مسموحة.
- **Bawadir coverage** (`https://bawadir.io/en/regulators/ecza`, HTTP 200, 32,051 bytes, 7 articles, `data-pages="1"`؛ النسخة المفلترة 200، 23,511 bytes، 0 articles داخل النافذة): ECZA من 78 جهة في إدراج بوادر لكن 0 عنصر في `_data/bawadir_window.json`.
- **Bawadir Terms** (`https://bawadir.io/en/terms`, HTTP 200, 23,919 bytes, Effective 29 August 2026): “You agree not to: ... (a) copy, republish, redistribute, sell, or sub-license the content other than for your own internal use; (b) scrape, crawl, or use any robot or automated means to access the Service; (c) use the Service or its content to train any machine-learning or AI model ...” — GLOBAL/SHARED.
- **السلوك:** `common.UA` = `Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36` (مموّه)؛ `common.fetch_page` بلا فحص robots/Crawl-delay؛ TLS متحقق (`tls_insecure=false`)؛ لا تجاوز CAPTCHA/WAF؛ كاش 900s، retries=1.

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id ecza
```
