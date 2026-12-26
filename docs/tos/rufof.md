# تدقيق الشروط وrobots وحقوق النشر — رفوف (rufof)

- **id:** `rufof`
- **authority:** رفوف (rufof.com) — مجمّع فهارس الجهات
- **listing:** https://rufof.com/
- **audited:** 2026-12-26
- **verdict:** **noncompliant** — شروط رفوف تمنع صراحةً سحب المحتوى آليًا (Scraping)، وwatch_indexes.py يسحب فهارس الجهات الخمسة آليًا كل دورة.

## Approach

راجعنا `_data/tos_profiles/_template.json`، `docs/tos/README.md`، `_data/authorities.json`، `_data/feeds.json`، `_data/watch_state.json`، `docs/INBOX.md`، `ci.sh`، والسكربتات التي تلمس الموقع: `watch_indexes.py` (المكوّن الوحيد الذي يجلب rufof.com)، `monitor.py` (يستدعيه)، و`common.py` (طبقة HTTP). كما فحصنا `inspect_websites.py` و`verify_site_profile.py` و`coverage_audit.py` فلم نجد أي إشارة إلى rufof.com فيها.

**ملاحظة وجودية:** لا يوجد `_data/fetch_profiles/rufof.json` ولا `docs/fetch/rufof.md`، ولا مدخل مستقل `id=rufof` في `_data/authorities.json` (الذين يذكرون «رفوف» هم ملاحظات جهات أخرى)، ولا خلاصة rufof في `_data/feeds.json`. لذلك فإن المكوّنات المفحوصة هي `watch_indexes.py` و`monitor.py` و`common.py` فقط. المضيف الوحيد المستخدم هو `rufof.com` عبر HTTPS.

**جرد المسارات الحية المستخدمة فعليًا:**
- `https://rufof.com/التعاميم/الجهات/<الجهة>` لخمس جهات: `sama` (البنك المركزي السعودي)، `ia` (هيئة التأمين)، `moj` (وزارة العدل)، `momah` (وزارة البلديات والإسكان)، `hrsd` (وزارة الموارد البشرية والتنمية الاجتماعية). يبنيها `watch_indexes.py` بترميز `%20` للمسافات؛ الخادم يعيد 308 إلى الشكل بشرطة ثم 200 HTML.
- لا يستخدم أي سكربت RSS/Atom، ولا JSON API، ولا SharePoint `_api`، ولا Next.js `_next/data`، ولا Strapi، ولا search proxy، ولا PDFs من rufof.com. `sitemap.xml` معلن في robots وغير مستخدم.
- `_data/watch_state.json` يحفظ `rufof.sama` (count=682، keys=673)، `ia` (450/443)، `moj` (339/338)، `momah` (204/203)، `hrsd` (79/78)، `checked=2026-12-22`.

## Robots.txt

`https://rufof.com/robots.txt` → HTTP/2 200 `text/plain` 2071 بايت (`server: cloudflare`، `ssl_verify_result=0`):

```text
User-Agent: *
Allow: /
Disallow: /admin
Disallow: /admin/
Disallow: /account
Disallow: /account/
Disallow: /api/
Disallow: /login
Disallow: /register
Disallow: /two-factor
Disallow: /reset-password
Disallow: /complete-account
Disallow: /forgot-password
Disallow: /verify-email
Disallow: /search
Disallow: /documents
Disallow: /create
Disallow: /shelves
...
User-Agent: ClaudeBot
User-Agent: anthropic-ai
... (GPTBot, CCBot, Google-Extended, Applebot-Extended, Bytespider, Amazonbot, ...)
Disallow: /

Sitemap: https://rufof.com/sitemap.xml
```

- **لا يوجد `Crawl-delay`.**
- الوكيل المستخدم `common.UA` هو `Mozilla/5.0 ... Chrome/122.0 Safari/537.36`، ويطابق مجموعة `User-Agent: *` فقط (لا يطابق مجموعة بوتات الذكاء الاصطناعي التي تحظر `/`).
- وفق RFC 9309 (longest-match): مسارات الفهارس الخمسة `/التعاميم/الجهات/...` لا تطابق أي `Disallow`، وأطول قاعدة مطابقة هي `Allow: /`، لذلك كلها **Allowed**.
- الطلبات الحية للفهارس الخمسة أعادت 308 ثم HTTP 200 HTML: `sama` 770,994 بايت (682 عنصرًا في `idx-agency`)، `ia` 441,975 (450)، `moj` 269,054 (339)، `momah` 235,696 (204)، `hrsd` 150,034 (79)، وكلها `ssl_verify_result=0`. طلب بوكيل صادق `t3meem-archive/1.0` أعاد 200 أيضًا.
- **الاستنتاج:** لا يوجد مسار مستخدم `Disallowed` ولا `Crawl-delay`، لكن `common.fetch_page` و`watch_indexes.py` لا يقرآن robots.txt برمجيًا؛ السماح الحالي متوافق صدفةً.

## Terms of Service

- **الشروط والأحكام:** <https://rufof.com/الشروط-والأحكام> — HTTP 200 HTML 97,877 بايت، «آخر تحديث: 2026/10/02».
- **سياسة الخصوصية:** <https://rufof.com/سياسة-الخصوصية> — HTTP 200 HTML 96,039 بايت، «آخر تحديث: 2026/10/01».
- **الصفحة الرئيسية:** <https://rufof.com/> — HTTP 200 HTML 165,312 بايت؛ التذييل يربط سياسة الخصوصية والشروط والأحكام وتواصل معنا والباقات. `sitemap.xml` (200، 702 بايت) → `sitemaps/pages.xml` (200، 7,383 بايت) يسرد الصفحات القانونية وفهارس الجهات الخمسة.

أهم البنود الحرفية:

1. **البند 6 «ما لا يجوز»:**

   > «يلتزم المستخدم بعدم: سحب المحتوى آليًا (Scraping) أو نسخه بالجملة بأي وسيلة، أو إعادة نشره أو بيعه، أو بناء خدمة منافسة عليه، أو استعماله في تدريب نماذج الذكاء الاصطناعي. محاولة تجاوز حدود الاستعمال أو قيود الوصول، أو تعطيل الخدمة، أو اختبار ثغراتها دون إذن مكتوب...»

2. **البند 7 «الملكية الفكرية»:**

   > «نصوص الأنظمة واللوائح والتعاميم والأحكام القضائية وثائق رسمية غير محمية. أما ما أنشأته رُفوف القانون — من ترتيب المحتوى وفهرسته، وصيغ النصوص السارية، وبطاقات التعديل، وربط المواد والإحالة إلى بعضها، وعرض وتنسيق وترتيب السوابق القضائية وفق تصانيف وملخصات وطريقة عرض من إنشاءنا، والمعجم، وواجهة الموقع وتصميمه وشعاره وعلامته التجارية — فمحمي لصالح رُفوف القانون، ولا يجوز استعماله أو نسخه أو توزيعه إلا بإذن مكتوب.»

3. **البند 10 «الإيقاف والإنهاء»:**

   > «يجوز لنا إيقاف حسابك فورًا دون إمهال في حالات السحب الآلي للمحتوى، أو محاولة اختراق الخدمة، أو مشاركة الحساب، أو استعمال الخدمة في غرض مخالف للأنظمة.»

4. **سياسة الخصوصية:** تذكر ضمن أغراض المعالجة «حماية الخدمة من الاستعمال الآلي والاحتيال» بمسوغ «مصلحتنا المشروعة».

## Findings

1. **خرق صريح للشروط (البند 6):** `watch_indexes.py` يجلب خمس صفحات فهرس من rufof.com آليًا في كل دورة، ويُشغّله `monitor.py` ضمن `ci.sh` اليومي (تعليق `ci.sh`: `monitor (incl. rufof title watch)`). هذا هو «سحب المحتوى آليًا (Scraping)» المحظور حرفيًا. وبما أن `id=rufof` هو الموقع المستهدف نفسه، فالمنع ينطبق مباشرةً ولا يُعد مسألة مشتركة لجهة أخرى.
2. **الفهرسة والنسخ (البند 7):** `watch_indexes.py` يخزن خط أساس من مفاتيح SHA-1 وعناوين/روابط مشتقة في `_data/watch_state.json`، وينتج تنبيهات عناوين/روابط جديدة تُكتب في `docs/INBOX.md` العام. البند 7 يحمي «ترتيب المحتوى وفهرسته» الذي أنشأته رفوف ولا يجيز استعماله أو نسخه أو توزيعه إلا بإذن مكتوب.
3. **لا إعادة استضافة PDF/HTML كامل:** لا يحتوي `_data/circulars.json` ولا `_data/manual_items.json` ولا `_data/arbiter_items.json` أي ذكر لـ rufof، والمخزن يحتفظ بتجزئات/مفاتيح وروابط وعناوين فقط. هذا يخفف خطر حقوق النشر لكنه لا يعالج منع الحصد الآلي.
4. **robots متسامح لكن غير مُطبّق برمجيًا:** جميع المسارات المستخدمة مسموحة (`User-Agent: *` / `Allow: /`) وبلا `Crawl-delay`، لكن `common.fetch_page` لا يقرأ robots.txt ولا يطبّق Crawl-delay. كما أن robots يحظر `/` لمجموعة بوتات الذكاء الاصطناعي (ClaudeBot/GPTBot/CCBot/Google-Extended وغيرها)؛ أي تغيير مستقبلي لـ UA إلى أحدها سيصبح مخالفًا لـ robots أيضًا.
5. **User-Agent وTLS:** `common.UA` متصفح Chrome/122 مزيف غير وصفي ولا يذكر t3meem. `common.fetch_page` يحتفظ بـ `insecure_fallback=True` الذي يسقط تلقائيًا إلى `curl -k` عند أخطاء شهادة TLS؛ التحقق الحي على rufof.com ناجح (`ssl_verify_result=0`) ولم يُستخدم `-k`.
6. **الوتيرة والسلوك:** طلبات متسلسلة (5 صفحات HTML لكل دورة، طلب واحد لكل جهة)، كاش 900 ثانية، `retries=1`، بلا تجاوز CAPTCHA/login/paywall/WAF وبلا endpoints داخلية غير موثقة. الوتيرة مهذبة لكنها لا تلغي المنع التعاقدي.
7. **السكربتات الأخرى:** `inspect_websites.py` و`verify_site_profile.py` و`coverage_audit.py` لا تجلب rufof.com (لا يوجد بروفايل rufof)؛ `selftest.py` يستخدم HTML اصطناعيًا فقط. لا توجد مكوّنات arbiter/bawadir إضافية لأن rufof ليس جهة في لقطاتهما.

## Verdict

**`noncompliant`** — يوجد منع صريح في شروط الاستخدام الرسمية لرفوف (البند 6) على «سحب المحتوى آليًا (Scraping) أو نسخه بالجملة بأي وسيلة»، و`watch_indexes.py` يمارس حصدًا آليًا نشطًا لخمس صفحات فهرس من rufof.com كل دورة عبر `monitor.py`/`ci.sh`. لا يوجد مسار محظور في robots.txt ولا Crawl-delay، والوتيرة منخفضة ولا توجد إعادة استضافة PDF/HTML كامل، لكن المنع الصريح للحصد الآلي كافٍ لتصنيف noncompliant وفق معايير التدقيق.

## Required changes / Mitigations

**مطلوب:**
1. إيقاف `watch_indexes.py` عن جلب rufof.com في `monitor.py`/`ci.sh` (أو جعل `--skip-watch` افتراضيًا لرفوف) ما لم يتم الحصول على إذن كتابي صريح من رُفوف القانون يسمح بالحصد الآلي، التزامًا بالبند 6 من <https://rufof.com/الشروط-والأحكام>.
2. إزالة/حصر خط الأساس والعناوين والروابط المشتقة من رفوف في `_data/watch_state.json` و`docs/INBOX.md` والمخرجات العامة، أو توثيق إذن كتابي يغطي الفهرسة والنسخ وفق البند 7.
3. استبدال `common.UA` المزيف (Chrome/122) بوكيل وصفي مثل `t3meem-archive/1.0 (+URL/contact)`، وإضافة فحص `robots.txt` وفق RFC 9309 واحترام `Crawl-delay` برمجيًا قبل أي جلب مستقبلي.
4. تعطيل `insecure_fallback` (`curl -k`) في `common.fetch_page` أو جعله صريحًا ومسجلًا لكل مضيف؛ تحقق TLS على rufof.com ناجح حاليًا.
5. إعادة التدقيق عند أي تغيير في شروط رفوف أو `robots.txt` أو عند الحصول على إذن/ترخيص كتابي.

**تخفيفات قائمة:**
- الوتيرة الحالية منخفضة (5 طلبات HTML متسلسلة لكل دورة، كاش 900 ثانية، `retries=1`) ولا توجد إعادة استضافة PDF/HTML كامل من رفوف.
- `robots.txt` يسمح حاليًا بالمسارات المستخدمة وبلا Crawl-delay، لكن ذلك لا يلغي منع الشروط الصريح.
- تجنّب تغيير UA إلى بوت ذكاء اصطناعي (ClaudeBot/GPTBot/CCBot/Google-Extended) لأن robots يحظر `/` لتلك المجموعة.
- الاعتماد على روابط المصادر الرسمية للجهات (sama/ia/moj/momah/hrsd) وعدم جعل فهارس رفوف مصدرًا وحيدًا.

## Evidence quotes

- **robots.txt:** `User-Agent: *` / `Allow: /` / `Disallow: /admin` … `/shelves` / `Sitemap: https://rufof.com/sitemap.xml` — HTTP 200 `text/plain` 2071 بايت، بلا `Crawl-delay`.
- **الشروط والأحكام — البند 6:** «يلتزم المستخدم بعدم: سحب المحتوى آليًا (Scraping) أو نسخه بالجملة بأي وسيلة، أو إعادة نشره أو بيعه، أو بناء خدمة منافسة عليه، أو استعماله في تدريب نماذج الذكاء الاصطناعي.»
- **الشروط والأحكام — البند 7:** «أما ما أنشأته رُفوف القانون — من ترتيب المحتوى وفهرسته … فمحمي لصالح رُفوف القانون، ولا يجوز استعماله أو نسخه أو توزيعه إلا بإذن مكتوب.»
- **الشروط والأحكام — البند 10:** «يجوز لنا إيقاف حسابك فورًا دون إمهال في حالات السحب الآلي للمحتوى…»
- **سياسة الخصوصية:** «حماية الخدمة من الاستعمال الآلي والاحتيال — مصلحتنا المشروعة» (HTTP 200 HTML 96,039 بايت، آخر تحديث 2026/10/01).
- **طلب حي لمسار watch_indexes.py:** `https://rufof.com/التعاميم/الجهات/وزارة العدل` أعاد 308 ثم HTTP 200 HTML 269,054 بايت و339 عنصرًا في `idx-agency`؛ الفهارس الأخرى 200: sama 770,994 (682)، ia 441,975 (450)، momah 235,696 (204)، hrsd 150,034 (79)، وكلها `ssl_verify_result=0`.
- **watch_state.json:** `rufof.sama count=682 keys=673`، `ia 450/443`، `moj 339/338`، `momah 204/203`، `hrsd 79/78`، `checked=2026-12-22`.
- **الصفحة الرئيسية:** HTTP 200 HTML 165,312 بايت؛ التذييل: «© 2026 رفوف القانون · rufof.com».

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id rufof
```
