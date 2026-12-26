# ToS & scraping compliance audit — t3meem site scrapers

Audited **97** site scrapers (94 authority fetch profiles + 3 aggregator scrapers: `arbiter`, `bawadir`, `rufof`) by independent OpenCode subsessions using `openrouter/deepseek/deepseek-v4.1-flash-1214`.

Per-site structured results: `_data/tos_profiles/<id>.json` · Individual evidence: [`docs/tos/<id>.md`](tos/) · Validator: `.opencode/skills/t3meem-expand/scripts/verify_tos_profile.py`.

## Summary

| Verdict | Count |
|---|---:|
| noncompliant | 24 |
| conditional | 73 |
| unknown | 0 |
| compliant | 0 |

**Definitions:** **compliant** = no conflict found; **conditional** = risk exists and mitigations/changes are listed; **noncompliant** = active robots.txt or ToS violation requiring changes; **unknown** = site/terms unreachable.

## All verdicts

| id | Authority | Verdict | Summary |
|---|---|---|---|
| [`arbiter`](tos/arbiter.md) | فهرس آربيتر (مجمّع) | **noncompliant** | فُحصت منصة law.arbiter.sa (لا يوجد لها fetch profile ولا docs/fetch/arbiter.md) وسكربتاتها المخصصة: harvest_arbiter.py وsync_originals.py وupdate_arbiter_data.py وinspect_websites.py/probe_authorities.py وcommon.py ومستهلكات الكاش (monit… |
| [`bawadir`](tos/bawadir.md) | مجمّع بوادر (78 جهة — مقارنة) | **noncompliant** | فُحصت هوية مجمّع بوادر نفسها (id=bawadir، authority=مجمّع بوادر، method=aggregator، listing=https://bawadir.io/en/regulators). لا يوجد بروفايل _data/fetch_profiles/bawadir.json ولا docs/fetch/bawadir.md (verify_site_profile.py --id bawad… |
| [`cma`](tos/cma.md) | هيئة السوق المالية | **noncompliant** | فُحصت مواقع هيئة السوق المالية (cma.gov.sa) المستخدمة في البروفايل والسكربتات: robots.txt يعيد 200 بسياسة User-agent: * بلا أي Disallow أو Crawl-delay، وكل المسارات الرسمية (صفحتا التعاميم وPR وNEWS وملفات PDF) مسموحة ولا تستخدم واجهات S… |
| [`dgda`](tos/dgda.md) | هيئة تطوير بوابة الدرعية (DGDA) | **noncompliant** | فُحصت هيئة تطوير بوابة الدرعية (id=dgda، listing=https://www.dgda.gov.sa/ar/) live عبر curl/Python. robots.txt على المضيف المستخدم www.dgda.gov.sa يعيد HTTP 200 وينص على «User-agent: * / Allow: /» بلا Crawl-delay (وSitemap معطوب: undefin… |
| [`gso`](tos/gso.md) | هيئة التقييس لدول مجلس التعاون لدول الخليج العربية (GSO) | **noncompliant** | فُحصت هيئة التقييس لدول مجلس التعاون لدول الخليج العربية (id=gso، listing=https://www.gso.org.sa/ar/) live عبر curl/Python. robots.txt على www.gso.org.sa (وgso.org.sa الذي يحوّل 301 إلى www.gso.org.sa:443) يعيد HTTP 200 (125 بايت، User-a… |
| [`ia`](tos/ia.md) | هيئة التأمين | **noncompliant** | مسارات www.ia.gov.sa المستخدمة مسموحة في robots.txt (Allow: /، بلا Crawl-delay)، لكن شروط الاستخدام الرسمية على https://www.ia.gov.sa/ar/terms و/en/terms تمنع صراحةً أي تنقيب عن النصوص/البيانات أو استخراج ويب (text or data mining or web … |
| [`mawani`](tos/mawani.md) | الهيئة العامة للموانئ | **noncompliant** | تدقيق حي لموقع الهيئة العامة للموانئ (mawani.gov.sa) أظهر أن robots.txt (HTTP 200، 6714 بايت، متطابق على mawani.gov.sa وwww.mawani.gov.sa) يبدأ بـ User-agent: * ثم Disallow: / ويسمح بمسارات محددة فقط، كما يمنع صراحةً /api/ و/mawani-api/.… |
| [`mc`](tos/mc.md) | وزارة التجارة | **noncompliant** | فُحصت جميع مصادر وزارة التجارة المستخدمة: البروفايل _data/fetch_profiles/mc.json (خلاصة RSS وصفحات الإعلانات والأنظمة والأخبار + واجهة بحث SharePoint)، الإدراج https://mc.gov.sa/ في authorities.json، والسكربتات common.py وinspect_website… |
| [`mewa`](tos/mewa.md) | وزارة البيئة والمياه والزراعة | **noncompliant** | الموقع الرسمي https://www.mewa.gov.sa/ يعمل عبر HTTPS صالح (HTTP 200، tls_verify=0) وrobots.txt يعيد 200 ويعلن sitemap.xml، لكنه ينص صراحة على «Disallow: *feed.aspx*». بروفايل mewa يستخدم كخلاصة رئيسية رابط خلاصة SharePoint feed.aspx الم… |
| [`moc`](tos/moc.md) | وزارة الثقافة | **noncompliant** | فُحصت جميع مصادر وزارة الثقافة الحية: البروفايل _data/fetch_profiles/moc.json (استراتيجية json-api؛ صفحتا المركز الإعلامي والأنظمة واللوائح وخريطة الموقع وواجهتا POST /s-core/api/Search/GetAll و/s-core/api/LawAndRegulation/GetAll)، والإد… |
| [`moh`](tos/moh.md) | وزارة الصحة | **noncompliant** | فُحصت مصادر وزارة الصحة (moh) في _data/fetch_profiles/moh.json و_sweep/inspection و_sweep_log وcoverage/snapshot، مع فحص حي لكل المسارات. robots.txt على www.moh.gov.sa يعيد HTTP 200 (815 bytes) بمجموعة User-agent: * ويحظر صراحةً /_layout… |
| [`moj`](tos/moj.md) | وزارة العدل (MOJ) | **noncompliant** | فُحصت جهة وزارة العدل (id=moj، method=manual، listing=https://www.moj.gov.sa/ar/) ومكوّناتها المباشرة: بروفايل الجلب _data/fetch_profiles/moj.json (بوابة التعاميم العامة على https://www.moj.gov.sa:444/، 339 تعميمًا)، وصفحة الإدراج الرسمي… |
| [`mot`](tos/mot.md) | وزارة النقل والخدمات اللوجستية | **noncompliant** | بروفايل mot.gov.sa وروابطه الصريحة (/، /ar/news، /ar/regulations-rules-and-guides، /sitemap.xml، وروابط /ar/w/...) مسموحة في robots.txt ولا يوجد Crawl-delay، والشروط المنشورة (الخصوصية والمشاركة المجتمعية والبيانات المفتوحة والوصول للمعل… |
| [`mt`](tos/mt.md) | وزارة السياحة | **noncompliant** | فُحصت حيًا جميع واجهات ومضيفات وزارة السياحة المستخدمة: mt.gov.sa (صفحة الأطر التنظيمية وrobots.txt)، cms.tourism.sa (واجهة Strapi الرسمية /api/tourism-regulations بصفحتين 100+29=129 تعميمًا)، وcdn.mt.gov.sa (مرفقات PDF/PNG/WEBP). robots… |
| [`mwan`](tos/mwan.md) | المركز الوطني لإدارة النفايات (موان) | **noncompliant** | تدقيق حي لموقع mwan.gov.sa أظهر أن fetch_urls[0] في _data/fetch_profiles/mwan.json يستخدم خلاصة Atom على https://mwan.gov.sa/blog/30/feed (تحوّل إلى /blog/news-30/feed) بينما robots.txt يعيد HTTP 200 مع القاعدة «Disallow: */feed» التي تح… |
| [`rufof`](tos/rufof.md) | رفوف (rufof.com) — مجمّع فهارس الجهات | **noncompliant** | فُحص موقع رفوف القانون (rufof.com) بوصفه مجمّع فهارس الجهات، والمكوّن الوحيد الذي يجلب موقعه هو watch_indexes.py (يُشغّله monitor.py ضمن ci.sh الدوري) عبر common.fetch. لا يوجد _data/fetch_profiles/rufof.json ولا docs/fetch/rufof.md ولا … |
| [`saip`](tos/saip.md) | الهيئة السعودية للملكية الفكرية | **noncompliant** | فُحصت جميع مصادر الهيئة السعودية للملكية الفكرية المستخدمة مباشرة: البروفايل _data/fetch_profiles/saip.json (قسما الأنظمة واللوائح والمركز الإعلامي مع روابط PDF عبر /api/proxy-file)، ومدخل saip في _data/authorities.json، و_data/feeds.jso… |
| [`sama`](tos/sama.md) | البنك المركزي السعودي | **noncompliant** | فُحصت جميع مسارات موقع rulebook.sama.gov.sa المستخدمة في البروفايل والسكربتات: robots.txt يعيد HTTP 200 بنص «User-agent: * / Disallow: /» (مع Allow: / فقط لمجموعات GoogleBot)، ووكيل common.UA هو متصفح Chrome مزيف لا يطابق GoogleBot، لذا … |
| [`scega`](tos/scega.md) | الهيئة العامة للمعارض والمؤتمرات | **noncompliant** | فُحص الموقع الرسمي https://www.scega.gov.sa/ حيًا بتاريخ 2026-12-26: البروفايل _data/fetch_profiles/scega.json (استراتيجية json-api؛ خمسة مصادر fetch_urls: /api/News و/api/News/GetActiveOrHomeShownServicesAsync و/api/file-configuration و… |
| [`sfda`](tos/sfda.md) | الهيئة العامة للغذاء والدواء | **noncompliant** | فُحصت جميع مسارات sfda.gov.sa المستخدمة في البروفايل والسكربتات: robots.txt يعيد HTTP 200 (66 بايت) بسياسة «User-agent: * / Disallow:» بلا أي Disallow فعلي ولا Crawl-delay، وكل مسارات /ar/circulars و/ar/circulars/<id> و/sites/default/fil… |
| [`sgs`](tos/sgs.md) | هيئة المساحة الجيولوجية السعودية (SGS) | **noncompliant** | فُحصت مصادر هيئة المساحة الجيولوجية السعودية (sgs) الرسمية والحيّة في 2026-12-26: البروفايل _data/fetch_profiles/sgs.json (استراتيجية blocked بسبب Barracuda WAF)، docs/fetch/sgs.md، الإدراج _data/authorities.json (method=manual، listing=… |
| [`ssa`](tos/ssa.md) | الهيئة السعودية للفضاء | **noncompliant** | فُحص بروفايل ssa (الهيئة السعودية للفضاء / وكالة الفضاء السعودية) على المضيف الرسمي ssa.gov.sa مع docs/fetch/ssa.md ومدخل authorities.json و_data/feeds.json (لا خلاصة RSS/Atom) والسكربتات common.py وinspect_websites.py وverify_site_profi… |
| [`uqn`](tos/uqn.md) | جريدة أم القرى (الجريدة الرسمية) | **noncompliant** | فُحصت مصادر جريدة أم القرى المستخدمة في البروفايل والسكربتات. robots.txt على www.uqn.gov.sa (وportal يعيد 301 إليه) يعيد 200 ويحظر صراحةً /pdf-download/ و/cdn/*url=uploads/pdf/*.pdf ضمن مجموعة User-agent: *، ومع ذلك يحمّل البروفايل وuqn_… |
| [`zatca`](tos/zatca.md) | هيئة الزكاة والضريبة والجمارك | **noncompliant** | فُحصت جميع مسارات موقع zatca.gov.sa المستخدمة في البروفايل (_data/fetch_profiles/zatca.json)، والإدراج في _data/authorities.json، وسكربتات common/inspect_websites/verify_site_profile/monitor/coverage_audit، وخلاصة RSS في _data/feeds.json… |
| [`awqaf`](tos/awqaf.md) | الهيئة العامة للأوقاف | **conditional** | جميع المسارات النشطة فعليًا على awqaf.gov.sa وdigitalcms.awqaf.gov.sa (JSON:API الرسمي، صفحتا الأنظمة/الأدلة، وروابط PDF) مسموحة في robots.txt بلا Crawl-delay، والشروط والأحكام لا تمنع الزحف أو الوصول الآلي صراحةً لكنها تقيد إعادة إنتاج … |
| [`balady`](tos/balady.md) | منصة بلدي (BALADY) | **conditional** | فُحصت منصة بلدي (balady.gov.sa) ومكوّناتها المباشرة: البروفايل الرسمي (الأنظمة واللوائح + الأخبار + PDFs)، وinspect_websites.py/monitor.py، وverify_site_profile.py، وprobe_authorities.py، وcommon.py، إضافةً إلى مكوّن المجمّع المشترك bawa… |
| [`bkc`](tos/bkc.md) | لجنة الإفلاس (BKC) | **conditional** | فُحصت مواقع لجنة الإفلاس (bankruptcy.gov.sa) المستخدمة في البروفايل والإدراج والسكربتات المشتركة. robots.txt يعيد HTTP 200 وكل المسارات المستخدمة مسموحة وفق RFC 9309 (قاعدة Disallow: /_api/ من الجذر لا تطابق مسارات المواقع الفرعية مثل /a… |
| [`boe`](tos/boe.md) | هيئة الخبراء بمجلس الوزراء (BOE) | **conditional** | فُحصت مصادر هيئة الخبراء بمجلس الوزراء (boe) الرسمية عبر www.boe.gov.sa وlaws.boe.gov.sa: البروفايل _data/fetch_profiles/boe.json وdocs/fetch/boe.md، مدخل boe في _data/authorities.json، و_data/feeds.json (لا خلاصة لـ boe)، والسكربتات com… |
| [`bog`](tos/bog.md) | ديوان المظالم | **conditional** | فُحص موقع ديوان المظالم (www.bog.gov.sa، SharePoint) وبروفايله _data/fetch_profiles/bog.json (استراتيجية json-api: واجهة SharePoint REST لمكتبة «الصفحات» + خمس صفحات HTML رسمية + 13 رابطًا موثقًا في discovered.circular_urls منها ملف PDF … |
| [`chambers`](tos/chambers.md) | الغرف التجارية (تعاميم منقولة) | **conditional** | فُحصت المصادر الرسمية المستخدمة لجهة chambers على www.chamber.org.sa (قائمة تعاميم غرفة الشرقية HTML مع ترقيم ?page=N، صفحات التعاميم، ملفات PDF تحت /documents/، وsitemap.xml). robots.txt يعيد HTTP 200 (163 bytes) ويحظر فقط /admin/ و/dja… |
| [`chi`](tos/chi.md) | مجلس الضمان الصحي | **conditional** | جميع المسارات المستخدمة على www.chi.gov.sa (صفحة القرارات والتعاميم وواجهة SharePoint REST وملفات PDF) مسموحة في robots.txt ولا يوجد Crawl-delay، والشروط لا تمنع الحصد الآلي صراحةً لكنها تقيد النسخ/إعادة النشر العلني أو التجاري دون موافق… |
| [`cst`](tos/cst.md) | هيئة الاتصالات والفضاء والتقنية | **conditional** | فُحصت مصادر هيئة الاتصالات والفضاء والتقنية (cst) على المضيف الرسمي www.cst.gov.sa: البروفايل _data/fetch_profiles/cst.json وdocs/fetch/cst.md، ومدخل cst في _data/authorities.json، وفحص _data/feeds.json (لا خلاصة)، والسكربتات common.py و… |
| [`dga`](tos/dga.md) | هيئة الحكومة الرقمية | **conditional** | فُحصت جميع مصادر هيئة الحكومة الرقمية الحية: البروفايل _data/fetch_profiles/dga.json (4 مصادر: regulatory_framework، news، rss.xml، sitemap.xml)، ومدخل dga في _data/authorities.json (https://dga.gov.sa/)، وملفات _data/feeds.json (لا خلاص… |
| [`ecza`](tos/ecza.md) | هيئة المدن والمناطق الاقتصادية الخاصة (ECZA) | **conditional** | فُحص موقع هيئة المدن والمناطق الاقتصادية الخاصة (ecza.gov.sa) عبر البروفايل الرسمي والإدراج والسكربتات المشتركة. robots.txt يعيد HTTP 200 (100 بايت) بقاعدة User-agent: * وAllow: / وAllow: /api/media/ وDisallow: /api/ بلا Crawl-delay؛ كل … |
| [`edaa`](tos/edaa.md) | مركز إيداع الأوراق المالية وتداول السعودية | **conditional** | الموقع الرسمي https://www.saudiexchange.sa/ محجوب بالكامل من بيئة الفحص عبر Akamai WAF (HTTP 403 Access Denied) لكل المسارات والمضيفات، بما فيها robots.txt وصفحات الشروط؛ لذلك لا يمكن تقييم Disallow/Crawl-delay حيًا ولا يوجد أي مسار محظو… |
| [`expro`](tos/expro.md) | هيئة كفاءة الإنفاق والمشروعات الحكومية (EXPRO) | **conditional** | فُحص بروفايل expro.json وdocs/fetch/expro.md ومدخل authorities.json (manual) والسكربتات المشتركة. المضيف الحي الوحيد هو expro.gov.sa؛ robots.txt يعيد HTTP 200 «User-agent: * / Allow: /» بلا Crawl-delay وكل مسارات البروفايل (مركز المعرفة،… |
| [`gac`](tos/gac.md) | الهيئة العامة للمنافسة | **conditional** | فُحصت جميع مصادر الهيئة العامة للمنافسة المستخدمة: البروفايل _data/fetch_profiles/gac.json (سبع صفحات أقسام SSR وروابط تفاصيل وملفات PDF)، الإدراج https://gac.gov.sa/ في _data/authorities.json، وفحوص _data/authority_probe.json و_data/ins… |
| [`gaca`](tos/gaca.md) | الهيئة العامة للطيران المدني | **conditional** | جميع المسارات المستخدمة على gaca.gov.sa (صفحة التعاميم الرسمية، الإعلانات الهامة، صفحات التفاصيل، وملفات PDF تحت /-/media/Files/PDF/) مسموحة في robots.txt وفق RFC 9309 ولا يوجد Crawl-delay. لا توجد صفحة شروط استخدام مستقلة (/terms و/term… |
| [`gae`](tos/gae.md) | الهيئة العامة للترفيه | **conditional** | فُحص موقع الهيئة العامة للترفيه (gea.gov.sa → www.gea.gov.sa) عبر بروفايل gae.json، ومدخل authorities.json، وdocs/fetch/gae.md، والسكربتات المشتركة common.py وinspect_websites.py وverify_site_profile.py وmonitor.py وcoverage_audit.py وpr… |
| [`gaft`](tos/gaft.md) | الهيئة العامة للتجارة الخارجية (GAFT) | **conditional** | فُحصت الهيئة العامة للتجارة الخارجية (gaft) عبر gaft.gov.sa: البروفايل _data/fetch_profiles/gaft.json وdocs/fetch/gaft.md، مدخل authorities (method=manual, bawadir_id=gaft)، _data/feeds.json (لا خلاصة لـ gaft)، والسكربتات common.py وinsp… |
| [`gami`](tos/gami.md) | الهيئة العامة للصناعات العسكرية (GAMI) | **conditional** | فُحصت الهيئة العامة للصناعات العسكرية (id=gami، listing=https://www.gami.gov.sa/ar/) live عبر curl/Python. robots.txt على www.gami.gov.sa يعيد HTTP 200 (776 بايت، بلا Crawl-delay) ويسمح بـ Allow: / و/ar/ و/en/ مع Disallow لمسارات الإدارة… |
| [`gamr`](tos/gamr.md) | الهيئة العامة لتنظيم الإعلام | **conditional** | الموقع الرسمي gmedia.gov.sa (بدل gamr.gov.sa غير المُحلّ في DNS) تطبيق SPA يعتمد واجهة JSON عامة تحت /api/public/ دون مصادقة. robots.txt يعيد HTTP 200 ويسمح بكل المسارات عدا /admin مع عدم وجود Crawl-delay، وكل المسارات المستخدمة مسموحة و… |
| [`gastat`](tos/gastat.md) | الهيئة العامة للإحصاء | **conditional** | فُحصت جميع مصادر الهيئة العامة للإحصاء (gastat) المستخدمة: البروفايل _data/fetch_profiles/gastat.json (ستة fetch_urls: صفحتا الأنظمة واللوائح AR/EN، صفحتا الأخبار delta=60&start=1..2، منصة المنقولات، وsitemap.xml) والإدراج https://www.st… |
| [`gca`](tos/gca.md) | الديوان العام للمحاسبة (GCA) | **conditional** | فُحصت جميع مصادر الديوان العام للمحاسبة: البروفايل _data/fetch_profiles/gca.json (أربع واجهات SharePoint REST JSON على gca.gov.sa فقط)، الإدراج https://gca.gov.sa/ في _data/authorities.json (method=manual، bawadir_id=gca)، وسكربتات commo… |
| [`gdcd`](tos/gdcd.md) | المديرية العامة للدفاع المدني (GDCD) | **conditional** | فُحص الموقع الرسمي للمديرية العامة للدفاع المدني (998.gov.sa) عبر البروفايل _data/fetch_profiles/gdcd.json (3 أقسام HTML + sitemap + روابط مكتشفة)، ومدخل gdcd في _data/authorities.json، و_data/feeds.json (لا خلاصة gdcd)، والسكربتات commo… |
| [`geosa`](tos/geosa.md) | الهيئة العامة للمساحة والمعلومات الجيومكانية (GEOSA) | **conditional** | فُحص موقع الهيئة العامة للمساحة والمعلومات الجيومكانية (geosa.gov.sa) عبر بروفايل الجلب الرسمي والإدراج والسكربتات المشتركة، مع التحقق الحي (2026-12-26). robots.txt يعيد HTTP 200 (980 بايت) على النطاقين geosa.gov.sa وwww.geosa.gov.sa بقا… |
| [`gosi`](tos/gosi.md) | المؤسسة العامة للتأمينات الاجتماعية | **conditional** | فُحصت مصادر المؤسسة العامة للتأمينات الاجتماعية (gosi) في _data/fetch_profiles/gosi.json وdocs/fetch/gosi.md ومدخل gosi في _data/authorities.json (_data/feeds.json بلا خلاصة لـ gosi)، مع السكربتات المشتركة common.py وinspect_websites.py … |
| [`hasi`](tos/hasi.md) | الهيئة العليا للأمن الصناعي (HASI) | **conditional** | فُحص الموقع الرسمي الوحيد المستخدم https://sais.gov.sa/ عبر الجلب الحي (curl) بتاريخ 2026-12-26: البروفايل _data/fetch_profiles/hasi.json (استراتيجية html-section لصفحتي اللوائح /ar/regulations-ar.html والأخبار /ar/news-main-ar.html)، ال… |
| [`hrc`](tos/hrc.md) | هيئة حقوق الإنسان | **conditional** | فُحصت المصادر الرسمية لهيئة حقوق الإنسان (hrc) على hrc.gov.sa: بروفايل fetch_profiles/hrc.json (أخبار HTML وRSS وإستراتيجيات وسياسات ومركز المعرفة مع ترويسة Cookie: TSPD_101)، ومدخل hrc في authorities.json، وخلاصة hrc_rss في feeds.json، … |
| [`hrsd`](tos/hrsd.md) | وزارة الموارد البشرية والتنمية الاجتماعية | **conditional** | فُحصت مصادر وزارة الموارد البشرية والتنمية الاجتماعية (hrsd) على www.hrsd.gov.sa: بروفايل JSON عبر /api/proxy غير الموثق، وصفحتا HTML للقرارات والإعلانات، وخلاصة RSS في feeds.json، وقائمة الأخبار في authorities.json، إضافةً إلى مكوّني ال… |
| [`infath`](tos/infath.md) | مركز الإسناد والتصفية (إنفاذ) | **conditional** | robots.txt على infath.gov.sa يعيد HTTP 200 بقاعدة User-agent: * / Allow: / وبلا Disallow أو Crawl-delay، وجميع المسارات المستخدمة (صفحات الأخبار والأنظمة واللوائح وsitemap.xml وملفات PDF المكتشفة) مسموحة وفق RFC 9309 longest-match. لا تم… |
| [`kacst`](tos/kacst.md) | مدينة الملك عبدالعزيز للعلوم والتقنية (KACST) | **conditional** | فُحصت المكشطة الرسمية لموقع مدينة الملك عبدالعزيز للعلوم والتقنية (kacst.gov.sa): البروفايل يستخدم استراتيجية json-api عبر أربعة مصادر ثابتة عامة (app_pages.json وnews_events.json وapp_pages_routes.json وsitemap.xml)، مع 7 روابط PDF مكتش… |
| [`lcgpa`](tos/lcgpa.md) | هيئة المحتوى المحلي والمشتريات الحكومية | **conditional** | lcgpa.gov.sa خلف F5 WAF وتطبيق Mendix SPA مع تحدي TSPD؛ البروفايل الرسمي يجلب فقط https://lcgpa.gov.sa/sitemap.xml (HTTP 200 application/xml، 10,899 bytes، 114 مسارًا) وهو مسموح في robots.txt وفق RFC 9309 ولا يوجد Crawl-delay. robots.txt… |
| [`mcit`](tos/mcit.md) | وزارة الاتصالات وتقنية المعلومات (MCIT) | **conditional** | فُحص موقع وزارة الاتصالات وتقنية المعلومات (mcit.gov.sa) عبر البروفايل الرسمي html-section والإدراج والسكربتات المشتركة، مع تحقق حي في 2026-12-26. robots.txt على mcit.gov.sa يعيد HTTP 200 text/plain ويسمح بجميع المسارات المستخدمة (صفحات … |
| [`mda`](tos/mda.md) | هيئة تطوير منطقة المدينة المنورة (MDA) | **conditional** | تدقيق حي لموقع هيئة تطوير منطقة المدينة المنورة (mda.gov.sa / www.mda.gov.sa) أظهر أن robots.txt (HTTP 308 من mda.gov.sa إلى www.mda.gov.sa ثم HTTP 200، 111 بايت) يحجب فقط /api/ و/Error/ و/search ولا يوجد Crawl-delay؛ جميع المسارات المست… |
| [`mim`](tos/mim.md) | وزارة الصناعة والثروة المعدنية | **conditional** | جميع المسارات النشطة على www.mim.gov.sa (واجهة /api/news، صفحة اللوائح والتقارير وصفحاتها، صفحة الأخبار، وsitemap.xml) مسموحة في robots.txt (Allow: / بلا Crawl-delay)، ولا تمنع سياسة الاستخدام وإخلاء المسؤولية الحصد الآلي صراحةً لكنها تح… |
| [`misa`](tos/misa.md) | وزارة الاستثمار | **conditional** | فُحصت جميع مصادر وزارة الاستثمار المستخدمة: البروفايل _data/fetch_profiles/misa.json (صفحتا /circulars/ و/ar/circulars/ وروابط PDF المكتشفة)، مدخل misa في _data/authorities.json (https://misa.gov.sa/circulars/)، خلاصتا _data/feeds.json (… |
| [`modon`](tos/modon.md) | الهيئة السعودية للمدن الصناعية ومناطق التقنية (مدن) | **conditional** | فُحصت جميع مسارات مدن الحية: البروفايل _data/fetch_profiles/modon.json (خلاصتا RSS العربية والإنجليزية)، ومدخل modon في _data/authorities.json (https://www.modon.gov.sa/)، وملفات _data/feeds.json (لا خلاصة modon)، والسكربتات common.py وi… |
| [`moe`](tos/moe.md) | وزارة التعليم | **conditional** | فُحصت المصادر المباشرة لجهة moe على الموقع الرسمي moe.gov.sa: البروفايل _data/fetch_profiles/moe.json (قائمة المركز الإعلامي /ar/updates-and-media/updates، البحث ?q=تعميم، وsitemap.xml)، وسجل _data/authorities.json، والسكربتات المشتركة ا… |
| [`mof`](tos/mof.md) | وزارة المالية | **conditional** | فُحصت مصادر وزارة المالية (mof) في _data/fetch_profiles/mof.json وdocs/fetch/mof.md ومدخل mof في _data/authorities.json (_data/feeds.json بلا خلاصة لـ mof) مع السكربتات المشتركة common.py وinspect_websites.py وverify_site_profile.py وmon… |
| [`mofa`](tos/mofa.md) | وزارة الخارجية | **conditional** | حكم خاص بسكربتات الموقع الرسمي لوزارة الخارجية (mofa): conditional. robots.txt على www.mofa.gov.sa وعلى securitycouncil.mofa.gov.sa يعيد HTTP 200 بنوع text/html (صفحة «الموقع المطلوب غير متاح / Page not found») بلا أي قواعد User-agent/Al… |
| [`moi`](tos/moi.md) | وزارة الداخلية | **conditional** | فُحصت مكشطة موقع وزارة الداخلية (moi) الرسمية على المضيفين www.moi.gov.sa وmoi.gov.sa (يحوّل www إلى apex): البروفايل _data/fetch_profiles/moi.json وdocs/fetch/moi.md، ومدخل moi في _data/authorities.json، و_data/feeds.json (لا خلاصة RSS/… |
| [`momah`](tos/momah.md) | وزارة البلديات والإسكان | **conditional** | فُحص موقع وزارة البلديات والإسكان (momah.gov.sa) والمكوّنات التي تلمسه: البروفايل الرسمي (الأنظمة واللوائح والإعلانات)، وinspect_websites.py/monitor.py، وverify_site_profile.py، وcommon.py، ومكوّنات المجمّعات التي تغطي momah (rufof.com ع… |
| [`monshaat`](tos/monshaat.md) | الهيئة العامة للمنشآت الصغيرة والمتوسطة (منشآت) | **conditional** | فُحص موقع الهيئة العامة للمنشآت الصغيرة والمتوسطة (monshaat.gov.sa وwww.monshaat.gov.sa) عبر _data/fetch_profiles/monshaat.json و_data/authorities.json (method=manual) وdocs/fetch/monshaat.md والسكربتات المشتركة common.py وinspect_websit… |
| [`mos`](tos/mos.md) | وزارة الرياضة | **conditional** | فُحصت حيًا جميع مسارات وزارة الرياضة المستخدمة في البروفايل والسكربتات: الموقع www.mos.gov.sa (Next.js + Sitecore) وواجهة GraphQL الرسمية العامة على /sitecore/api/graph/edge بمفتاح sc_apikey المضمّن في حزمة الموقع، وصفحتا «الأنظمة واللوا… |
| [`muhu`](tos/muhu.md) | وزارة الحج والعمرة | **conditional** | فُحصت جميع مصادر وزارة الحج والعمرة (muhu) على المضيف الوحيد haj.gov.sa: البروفايل _data/fetch_profiles/muhu.json (واجهتا Sitecore /s-core/customApi لمكتبة الوثائق والأخبار + 3 صفحات وثائق HTML + sitemap.xml)، والإدراج في _data/authoriti… |
| [`nazaha`](tos/nazaha.md) | هيئة الرقابة ومكافحة الفساد (نزاهة) | **conditional** | فُحص موقع هيئة الرقابة ومكافحة الفساد (نزاهة) nazaha.gov.sa: البروفايل html-listing يستخدم الإدراج https://www.nazaha.gov.sa/ وصفحة /News (مع ترقيم ?PageNumber=N) وصفحتي /PageDetails/rules و/PageDetails/financial-settlement-rules، ولا تو… |
| [`nca`](tos/nca.md) | الهيئة الوطنية للأمن السيبراني | **conditional** | فُحصت جميع مصادر الهيئة الوطنية للأمن السيبراني الحية: البروفايل _data/fetch_profiles/nca.json (خمسة مسارات JSON عامة على backend.nca.gov.sa + صفحة /ar/regulatory-documents/)، ومدخل nca في _data/authorities.json (https://nca.gov.sa/)، وم… |
| [`ncosh`](tos/ncosh.md) | المجلس الوطني للسلامة والصحة المهنية (NCOSH) | **conditional** | الحكم conditional لموقع ncosh.gov.sa: robots.txt يعيد 200 بسياسة «User-agent: * / Allow: /» بلا Disallow أو Crawl-delay وكل المسارات المستخدمة مسموحة، والموقع HTML/XML ثابت بلا API/RSS، والطلب الرسمي خفيف (~5 صفحات/دورة، كاش 900s، بلا تن… |
| [`nhic`](tos/nhic.md) | المركز الوطني للتأمين الصحي (NHIC) | **conditional** | فُحص موقع المركز الوطني للتأمين الصحي (www.cnhi.gov.sa) عبر البروفايل الرسمي html-section والإدراج والسكربتات المشتركة، مع تحقق حي في 2026-12-26. robots.txt يعيد HTTP 200 (154 بايت) بـ User-agent: * و Disallow: /_layouts/ و/_vti_bin/ و/_… |
| [`nrrc`](tos/nrrc.md) | هيئة الرقابة النووية والإشعاعية (NRRC) | **conditional** | تدقيق حي لموقع هيئة الرقابة النووية والإشعاعية (nrrc.gov.sa) أظهر أن robots.txt يعيد HTTP 200 (369 بايت، User-agent: *، Allow:/، Disallow لمسارات Umbraco الإدارية /umbraco و/umbracobackoffice و/App_Plugins و/bin و/Config/Views/umbraco_cl… |
| [`pp`](tos/pp.md) | النيابة العامة | **conditional** | pp.gov.sa يُخدَم حاليًا كموقع Drupal ثابت/مصدّر: الصفحة الرئيسية https://www.pp.gov.sa/ فقط (HTTP 200، 50,218 bytes، TLS متحقق ssl_verify_result=0) هي المسار الرسمي الوحيد الذي يجلبْه البروفايل والسكربتات، ولا توجد خلاصات RSS/Atom ولا si… |
| [`rcjy`](tos/rcjy.md) | الهيئة الملكية للجبيل وينبع (RCJY) | **conditional** | فُحصت مصادر الهيئة الملكية للجبيل وينبع (rcjy) الرسمية: البروفايل _data/fetch_profiles/rcjy.json (صفحتا HTML /ar/rules-and-regulations و/ar/news)، الإدراج https://www.rcjy.gov.sa/ar/ في authorities.json، وسكربتات common.py وinspect_websi… |
| [`rcmc`](tos/rcmc.md) | الهيئة الملكية لمدينة مكة المكرمة والمشاعر المقدسة (RCMC) | **conditional** | الحكم conditional لموقع rcmc.gov.sa: robots.txt يعيد HTTP 200 («User-agent: * / Allow: /» مع Disallow لـ /search و/en-us/search و/en-us/developed-districts-program وبلا Crawl-delay)، وكل المسارات المستخدمة فعليًا (/news وترقيمها و/الأخبا… |
| [`rcrc`](tos/rcrc.md) | الهيئة الملكية لمدينة الرياض (RCRC) | **conditional** | تدقيق حي لموقع الهيئة الملكية لمدينة الرياض (www.rcrc.gov.sa) أظهر أن robots.txt يعيد HTTP 200 (143 بايت مفكوكة، Content-Length مضغوط 111) ويحوي User-agent: * مع Disallow: /wp-admin/ وAllow: /ajax.php وإعلان sitemap.xml وsitemap.rss، وبل… |
| [`rcu`](tos/rcu.md) | الهيئة الملكية لمحافظة العلا (RCU) | **conditional** | فُحص موقع الهيئة الملكية لمحافظة العلا (www.rcu.gov.sa) المستخدم مباشرة عبر البروفايل وسكربتات الفحص: robots.txt يعيد HTTP 200 (120 بايت: User-agent: * مع Disallow لـ /admin/ و/login/ و/checkout/ وبلا Crawl-delay)، وكل المسارات المستخدمة… |
| [`rdia`](tos/rdia.md) | هيئة تنمية البحث والتطوير والابتكار (RDIA) | **conditional** | فُحص الموقع الرسمي https://rdia.gov.sa/ وسكربتات الجلب المباشرة المرتبطة به (بروفايل html-section، authorities.json، inspect_websites.py، verify_site_profile.py، monitor.py، coverage_audit.py، common.py). robots.txt يعيد HTTP 200 بقاعدة … |
| [`rega`](tos/rega.md) | الهيئة العامة للعقار | **conditional** | فُحصت جميع مصادر الهيئة العامة للعقار (rega) المستخدمة: البروفايل _data/fetch_profiles/rega.json (صفحة التعاميم HTML مع ترويسة User-Agent متصفح، 5 روابط PDF مكتشفة، وخلاصة /rss وخريطة /sitemap)، ومدخل rega في _data/authorities.json، وdoc… |
| [`saac`](tos/saac.md) | المركز السعودي للاعتماد (SAAC) | **conditional** | فُحص موقع المركز السعودي للاعتماد (saac.gov.sa) حيًا في 2026-12-26 عبر البروفايل الرسمي html-section والإدراج والسكربتات المشتركة. robots.txt يعيد HTTP 200 (271 بايت) لـ User-agent: * مع Disallow لـ /umbraco/ و/install/ و/config/ و/App_D… |
| [`sago`](tos/sago.md) | الهيئة العامة للأمن الغذائي | **conditional** | فُحص الموقع الرسمي الجديد gfsa.gov.sa (الهيئة العامة للأمن الغذائي / GFSA، النطاق القديم sago.gov.sa لم يعد يُحلّ DNS) عبر البروفايل _data/fetch_profiles/sago.json وطبقة common.py/Scripts الفحص. robots.txt يعيد HTTP 200 بسياسة User-agent… |
| [`saso`](tos/saso.md) | الهيئة السعودية للمواصفات والمقاييس والجودة | **conditional** | الموقع الرسمي https://www.saso.gov.sa/ يعمل عبر HTTPS صالح (HTTP 200) لكنه في وضع صيانة/نموذج أولي: لا robots.txt (404) ولا قواعد Disallow/Crawl-delay، ولا توجد شروط استخدام متاحة (روابط الشروط والخصوصية وسياسة المشاركة الإلكترونية والبي… |
| [`sba`](tos/sba.md) | الهيئة السعودية للمحامين | **conditional** | فُحصت واجهة API الرسمية api.sba.gov.sa وموقع sba.gov.sa المستخدمان في بروفايل sba: robots.txt على sba.gov.sa يعيد 200 بقاعدة User-agent: * / Allow: / بلا Disallow أو Crawl-delay، وrobots.txt على api.sba.gov.sa يعيد 404 (لا قيود وفق RFC 9… |
| [`sce`](tos/sce.md) | الهيئة السعودية للمهندسين (SCE) | **conditional** | فُحصت جهة الهيئة السعودية للمهندسين (id=sce، method=manual، listing=https://www.saudieng.sa/Arabic/) ومكوّناتها المباشرة: بروفايل الجلب _data/fetch_profiles/sce.json (واجهتا SharePoint REST JSON لأخبار/إعلانات الهيئة + صفحة الأخبار HTML … |
| [`scfhs`](tos/scfhs.md) | الهيئة السعودية للتخصصات الصحية | **conditional** | فُحصت جميع مصادر الهيئة السعودية للتخصصات الصحية (scfhs): البروفايل _data/fetch_profiles/scfhs.json (صفحات /ar/ClassGuide و/ar/news و/ar/general/instructions وخريطة /ar/sitemap.xml مع روابط PDF مكتشفة)، ومدخل scfhs في _data/authorities.j… |
| [`sdaia`](tos/sdaia.md) | الهيئة السعودية للبيانات والذكاء الاصطناعي (سدايا) | **conditional** | فُحص بروفايل sdaia الحي على المضيف الوحيد sdaia.gov.sa: robots.txt (HTTP 200، تحديث 2026-09-30) يسمح بجميع المسارات المستخدمة وفق RFC 9309 ولا يوجد Crawl-delay، وTLS صالح ومتحقق دون -k. لكن الموقع خلف WAF يرفض UA curl الافتراضي وUA المخت… |
| [`sera`](tos/sera.md) | الهيئة السعودية لتنظيم الكهرباء (SERA) | **conditional** | الموقع الرسمي https://www.sera.gov.sa/ (Sitecore JSS، ومكرر وظيفيًا مع wera) يسمح بكل المسارات في robots.txt بلا Crawl-delay، ولا يوجد في سياسة الاستخدام أو صفحات السياسات منع صريح للحصد/الزحف الآلي. لكن سياسة الاستخدام تحظر الاعتراض وال… |
| [`sjc`](tos/sjc.md) | المجلس الأعلى للقضاء (SJC) | **conditional** | فُحصت جهة المجلس الأعلى للقضاء (id=sjc، method=manual، listing=https://www.scj.gov.sa/، bawadir_id=sjc) ومكوّناتها المباشرة: بروفايل الجلب _data/fetch_profiles/sjc.json (الصفحة الرئيسية، أرشيف الأخبار /home/newsarchive، ترقيم /Home/NewsA… |
| [`socpa`](tos/socpa.md) | الهيئة السعودية للمراجعين والمحاسبين (SOCPA) | **conditional** | فُحص الموقع الرسمي socpa.org.sa وكل السكربتات التي تلمسه: robots.txt غير موجود ويعيد HTTP 404 بصفحة HTML (وفق RFC 9309 فإن 4xx تعني السماح بكل المسارات)، ولا توجد أي قاعدة Disallow ولا Crawl-delay، وكل المسارات المستخدمة (صفحة «تعاميم لم… |
| [`spga`](tos/spga.md) | الهيئة العامة لعقارات الدولة | **conditional** | فُحص جالب الهيئة العامة لعقارات الدولة (spga.gov.sa / www.spga.gov.sa): robots.txt يسمح بجميع المسارات المستخدمة عدا /error و/en/error غير المستخدمين ولا يوجد Crawl-delay؛ واجهات ApiGateway عامة ويستدعيها المتصفح ولا توجد endpoints داخلي… |
| [`srca`](tos/srca.md) | هيئة الهلال الأحمر السعودي | **conditional** | فُحصت مصادر هيئة الهلال الأحمر السعودي (srca) المباشرة في _data/fetch_profiles/srca.json و_data/authorities.json وdocs/fetch/srca.md مع فحص حي في 2026-12-26. الموقع الرسمي العامل هو www.srca.gov.sa (WordPress، HTTP 200) بينما إدراج autho… |
| [`srsa`](tos/srsa.md) | الهيئة السعودية للبحر الأحمر (SRSA) | **conditional** | جميع مسارات الموقع الرسمي المستخدمة على redsea.gov.sa وwww.redsea.gov.sa مسموحة في robots.txt (HTTP 200، User-agent: *، بلا Crawl-delay وبلا Disallow مطابق)، والفحص الحي 2026-12-26 نجح بتحقق TLS صارم (ssl_verify_result=0) على الصفحات الس… |
| [`swa`](tos/swa.md) | الهيئة السعودية للمياه (SWA) | **conditional** | فُحص موقع الهيئة السعودية للمياه (swa.gov.sa) حيًا في 2026-12-26 عبر البروفايل الرسمي html-section والإدراج والسكربتات المشتركة. robots.txt على www.swa.gov.sa وswa.gov.sa (يحوّل إلى www) يعيد HTTP 200 بجسم «User-agent: * / Disallow: / Si… |
| [`taqeem`](tos/taqeem.md) | الهيئة السعودية للمقيمين المعتمدين | **conditional** | فُحص موقع الهيئة السعودية للمقيمين المعتمدين (taqeem.gov.sa): البروفايل html-section يستخدم صفحتي قسم «تعاميم» العربية والإنجليزية فقط، ويسجل أربعة روابط مرفقات Odoo عامة (/web/content/portal.rules/<id>/attachment_ar?download=false) دون … |
| [`tga`](tos/tga.md) | الهيئة العامة للنقل | **conditional** | فُحصت جميع مصادر الهيئة العامة للنقل المستخدمة: البروفايل _data/fetch_profiles/tga.json (طلب AJAX الرسمي /ar/MediaCenter/MediaContent?recordId=27 مع ترويسة X-Requested-With وصفحة القسم maritime-circulars)، ومدخل tga في _data/authorities.… |
| [`tvtc`](tos/tvtc.md) | المؤسسة العامة للتدريب التقني والمهني (TVTC) | **conditional** | فُحص الموقع الرسمي https://tvtc.gov.sa (id=tvtc، method=manual، bawadir_id=tvtc، listing=https://tvtc.gov.sa/ar) وبروفايل الجلب _data/fetch_profiles/tvtc.json وdocs/fetch/tvtc.md ومدخل _data/authorities.json والسكربتات المشتركة (common.p… |
| [`weqaya`](tos/weqaya.md) | هيئة الصحة العامة (وقاية) | **conditional** | فُحصت مصادر هيئة الصحة العامة (وقاية) المباشرة في _data/fetch_profiles/weqaya.json و_data/authorities.json وdocs/fetch/weqaya.md، مع فحص حي لكل المسارات في 2026-12-26. robots.txt على www.pha.gov.sa (وpha.gov.sa المحوّل إليه) يعيد HTTP 20… |
| [`wera`](tos/wera.md) | هيئة تنظيم المياه والكهرباء (الهيئة السعودية لتنظيم الكهرباء — سيرا / SERA) | **conditional** | الموقع الرسمي www.sera.gov.sa (Sitecore JSS لدى الهيئة السعودية لتنظيم الكهرباء، ومكرر وظيفيًا مع sera) يسمح بكل المسارات في robots.txt بلا Crawl-delay، ولا يوجد في سياسة الاستخدام أو صفحات السياسات منع صريح للحصد/الزحف الآلي. لكن سياسة … |

## Noncompliant — required changes (24)

### `arbiter` — فهرس آربيتر (مجمّع)

فُحصت منصة law.arbiter.sa (لا يوجد لها fetch profile ولا docs/fetch/arbiter.md) وسكربتاتها المخصصة: harvest_arbiter.py وsync_originals.py وupdate_arbiter_data.py وinspect_websites.py/probe_authorities.py وcommon.py ومستهلكات الكاش (monitor.py وaudit_gaps.py وcoverage_audit.py). robots.txt لـ law.arbiter.sa يعيد 200 ويسمح بكل مسارات الفهرس /circulars?page=N وصفحات /circular/<slug> المستخدمة (Disallow فقط على /admin و/account و/api/ وهي غير مستخدمة) ولا يوجد Crawl-delay، ولا توجد تغذية RSS/Atom لآربيتر في feeds.json. لا توجد صفحة شروط استخدام لـ law.arbiter.sa (/terms و/ar/terms و/en/terms و/conditions و/usage أعادت 404)، وصفحات footer (disclaimer/privacy/faq/about) لا تمنع الحصد الآلي صراحةً، لكن موقع الشركة arbiter.sa/ar/terms (و/en/terms) يحمل بند ملكية فكرية يمنع نسخ أو إعادة إنتاج محتوى المنصة دون إذن كتابي مسبق. الحكم noncompliant لأن: (1) السكربت المخصص sync_originals.py يجلب فعليًا مسارات محظورة في robots.txt لمضيفي المصادر — rulebook.sama.gov.sa (User-agent: * / Disallow: /) وmawani.gov.sa/uploads/* (سياسة Disallow: / بلا Allow لـ /uploads/)؛ (2) الأرشيف العام يعيد نشر لقطات HTML كاملة لصفحات law.arbiter.sa وملفات PDF رسمية (21 بندًا، 17 أصلًا فريدًا لكل من HTML/PDF) في assets/ رغم بند الملكية الفكرية، بينما عرض آربيتر الرسمي للمشاركة هو كود تضمين بمقتطف محدود مع رابط للنص الكامل. يلزم إيقاف التنزيل من المضيفات المحظورة، وإزالة/تقييد إعادة النشر الكاملة أو الحصول على إذن كتابي، وإصلاح User-Agent وفحص robots وتخفيف الوتيرة.

**Required changes:**
- إيقاف جلب المسارات المحظورة في sync_originals.py: لا تُطلب rulebook.sama.gov.sa/ar/node/* أو /sites/default/files/* (robots: User-agent: * / Disallow: /) ولا mawani.gov.sa/uploads/* (Disallow: / افتراضيًا) لأي User-Agent من t3meem؛ اكتفِ بالربط إلى المصدر/الملف أو استخدم مسارًا مسموحًا صراحةً (مثل mawani.gov.sa/regulations/circulars) أو احصل على إذن كتابي، وأضف فحص robots.txt وCrawl-delay إلزاميًا لكل مضيف قبل أي تنزيل.
- إزالة إعادة النشر العلنية الكاملة للقطات HTML لصفحات law.arbiter.sa والملفّات الرسمية الكاملة من assets/html وassets/pdf وassets/img (أو جعلها غير منشورة/داخلية)، والاكتفاء ببطاقة/مقتطف محدود + رابط إلى law.arbiter.sa ورابط المصدر الرسمي (على نمط «كود التضمين» الذي يعلنه آربيتر)، أو الحصول على إذن كتابي مسبق من شركة آربيتر ومن الجهات المصدرة.
- مراجعة بنود _data/arbiter_items.json الـ21 التي تحمل html/pdf محليين (17 أصلًا فريدًا لكل نوع) واستبدال مسارات /assets/html و/assets/pdf و/assets/img بروابط المصدر/آربيتر أو الحصول على ترخيص، مع إبقاء الإسناد ورابط المصدر الرسمي.
- توضيح/التواصل مع آربيتر (info@arbiter.sa) حول انطباق شروط arbiter.sa/ar/terms على law.arbiter.sa وطلب إذن/وتيرة مناسبة قبل مواصلة الأرشفة الكاملة، خصوصًا مع غياب صفحة شروط خاصة بـ law.arbiter.sa (/terms يعيد 404).

**Mitigations:**
- توحيد User-Agent وصفي في كل السكربتات مثل t3meem-archive/1.0 (+contact) بدل Mozilla/5.0/Chrome/120/122 المزيفة في sync_originals.py وcommon.py.
- إضافة طبقة برمجية لقراءة robots.txt وتطبيق RFC 9309 longest-match وCrawl-delay قبل كل طلب في common.fetch_page وharvest_arbiter.py وsync_originals.py وinspect_websites.py وprobe_authorities.py، مع فشل آمن عند تعذّر robots (عدم الجلب أو التحقق اليدوي).
- تقليل التوازي (بدل 8/6 خيوط) وإضافة تأخير/تسلسل بين طلبات الفهرس وصفحات التفاصيل والملفات، والاعتماد على الكاش والتحديث التدريجي بدل إعادة جلب 195 صفحة يوميًا.
- تقييد insecure_fallback في common.fetch_page أو إلغاؤه افتراضيًا وتسجيل أي استخدام لـ curl -k لكل مضيف بدل السقوط الصامت.
- الاستمرار في عدم استخدام /api/ المحظور أو واجهات MCP/REST المحمية أو SharePoint/Next.js/Strapi/search proxies أو تجاوز أي CAPTCHA/تسجيل/جدار دفع؛ قراءة الصفحات العامة فقط.
- الإبقاء على رابط المصدر الرسمي وإسناد الجهة وجهة آربيتر في كل بطاقة، وتفضيل روابط law.arbiter.sa والمصدر الرسمي بدل النسخ المحلية الكاملة.

Details: [`docs/tos/arbiter.md`](tos/arbiter.md)

### `bawadir` — مجمّع بوادر (78 جهة — مقارنة)

فُحصت هوية مجمّع بوادر نفسها (id=bawadir، authority=مجمّع بوادر، method=aggregator، listing=https://bawadir.io/en/regulators). لا يوجد بروفايل _data/fetch_profiles/bawadir.json ولا docs/fetch/bawadir.md (verify_site_profile.py --id bawadir يفشل لغياب البروفايل و--all يستبعد method=aggregator)، ولا توجد خلاصة في _data/feeds.json. المضيف الوحيد المستخدم هو bawadir.io. الجلب الحي النشط يتم عبر bawadir_probe.py الذي يجلب /en/regulators ثم 78 صفحة جهة (‎/en/regulators/<rid>?from=...&to=...&sort=newest مع ترقيم حتى page=4، عبر ThreadPoolExecutor(8) وcommon.fetch)، بينما يجلب inspect_websites.py (ضمن monitor.py وci.sh اليومي) وprobe_authorities.py صفحة الإدراج وأحيانًا /en/topics و/en/roundup. coverage_audit.py يقرأ اللقطة المحلية _data/bawadir_window.json (1,478 عنصرًا لـ45 جهة داخل النافذة) ويعيد نشر عناوين وروابط 209 مرشحًا في docs/COVERAGE.md داخل مستودع GitHub العام. robots.txt يعيد HTTP 200 (4,099 بايت) بقاعدة User-agent: * / Allow: / مع Disallow لمسارات /api/ وsignin/verify/settings/digest/confirm/unsubscribe و/en/browse? و/*?*partial= و/*?*count=؛ جميع المسارات المستخدمة فعليًا مسموحة وفق RFC 9309 longest-match ولا يوجد Crawl-delay. لكن شروط خدمة بوادر https://bawadir.io/en/terms (و/ar/terms، سارية 29 أغسطس 2026) البند 8 «Acceptable use» تحظر صراحةً: «(b) scrape, crawl, or use any robot or automated means to access the Service» وتحظر في 8(a) نسخ/إعادة نشر/توزيع/بيع/ترخيص المحتوى لغير الاستخدام الداخلي، وفي 8(c) استخدام الخدمة أو محتواها لتدريب نموذج ذكاء اصطناعي. الجلب الآلي نشط ومجدول (bawadir_probe.py في cycle_runner.py وفحص inspect_websites اليومي)، واللقطة منشورة في مستودع عام؛ لذلك الحكم noncompliant مع تغييرات إلزامية بإيقاف الوصول الآلي أو الحصول على إذن كتابي من hello@bawadir.io، وحصر/إزالة اللقطة والمخرجات المشتقة من المستودع العام، واستبدال UA المزيف وفرض robots/Crawl-delay برمجيًا.

**Required changes:**
- إيقاف bawadir_probe.py فورًا (وإزالة job=bawadir من cycle_runner.py والمهام المجدولة) ووقف أي جلب آلي لـ bawadir.io عبر inspect_websites.py/monitor.py/probe_authorities.py لمدخل id=bawadir، لأن البند 8(b) من https://bawadir.io/en/terms (و/ar/terms) يحظر صراحةً scrape/crawl/robot/automated means to access the Service. لا يُستأنف أي وصول آلي إلا بإذن كتابي صريح من hello@bawadir.io يحدد النطاق والمعدل، ويُوثّق في هذا الملف.
- معالجة البند 8(a): إزالة _data/bawadir_window.json من المستودع العام (ومع تاريخ git إن لزم) وإخراج بيانات بوادر (العناوين/التصنيفات/action/الروابط المجمعة) من المخرجات العامة مثل docs/COVERAGE.md و_data/coverage.json، أو حصرها في استخدام داخلي خاص غير منشور بعد إذن كتابي؛ وعدم الاعتماد على لقطة بوادر كمصدر وحيد بل استخراج البيانات من المصادر الرسمية للجهات مع الإسناد.
- الامتناع عن أي استخدام لمحتوى بوادر أو لقطته في تدريب نموذج تعلّم آلي أو ذكاء اصطناعي التزامًا بالبند 8(c)، وعن أي محاولة لتجاوز الوصول/الأمان/تحديد المعدل التزامًا بالبند 8(d).
- استبدال common.UA المزيف (Chrome/122) وترويسات BROWSER_HEADERS بوكيل وصفي مثل «t3meem-archive/1.0 (+URL/contact)» وإزالة محاكاة المتصفح؛ فبوادر لا تحجب curl/الوكلاء الوصفيين (استجابت HTTP 200 لوكيل t3meem-tos-audit/1.0).
- تعطيل insecure_fallback (curl -k) لبوادر أو جعله صريحًا اختياريًا فقط بعد تسجيل الخطأ؛ الاختبار الحي يثبت أن TLS سليم (tls_insecure=false) فلا حاجة لأي -k.
- إضافة فحص robots.txt وفق RFC 9309 (مطابقة UA + longest-match) واحترام Crawl-delay برمجيًا قبل أي جلب في common.fetch_page وكل المستدعين، مع منع المسارات المحظورة /api/ و/en/browse? و/*?*partial= و/*?*count=؛ لا يوجد Crawl-delay حاليًا لكن يجب ألا يعتمد ذلك على فحص يدوي.
- تقليل الحجم/الوتيرة إن مُنح إذن مستقبلي: إلغاء ThreadPoolExecutor(8) على 78 صفحة، إضافة تأخير/حد معدل لكل مضيف وretry/backoff مهذب، وتقييد الصفحات بالحد الأدنى؛ والاكتفاء بالمصادر الرسمية للمقارنة بدل المجمّع.
- إعادة تدقيق هذا الملف فورًا عند أي تغيير في شروط بوادر أو robots.txt أو عند الحصول على إذن/ترخيص؛ وتحديث مكوّنات inspect_websites/probe_authorities لاستثناء method=aggregator من الجلب الآلي أو إخضاعها لسياسة الإذن.

**Mitigations:**
- المسارات المستخدمة فعليًا مسموحة في robots.txt (User-agent: * / Allow: /) ولا يوجد Crawl-delay؛ لا توجد مخالفة robots مباشرة، والمخالفة الأساسية هي شروط الخدمة البند 8(b) والبند 8(a).
- اللقطة لا تعيد استضافة نص كامل أو PDF أو HTML من بوادر: 1,478 عنصرًا وصفية فقط وكل عنصر يحمل رابط مصدر رسمي إلى الجهة، والأرشيف الحالي لا يحوي ملفات بوادر في assets/.
- TLS متحقق فعليًا (tls_insecure=false) ولا يُستخدم curl -k حاليًا؛ لا CAPTCHA/login/paywall/WAF bypass ولا API داخلي/SharePoint/_next/data/Strapi/search proxy، و/api/ غير موجود (404).
- coverage_audit.py يقرأ اللقطة محليًا ولا يجري طلب HTTP إضافيًا إلى بوادر؛ أوقف/قلّل الجلب الآلي وأزل اللقطة من العلن لتقليل المخالفة فورًا.

Details: [`docs/tos/bawadir.md`](tos/bawadir.md)

### `cma` — هيئة السوق المالية

فُحصت مواقع هيئة السوق المالية (cma.gov.sa) المستخدمة في البروفايل والسكربتات: robots.txt يعيد 200 بسياسة User-agent: * بلا أي Disallow أو Crawl-delay، وكل المسارات الرسمية (صفحتا التعاميم وPR وNEWS وملفات PDF) مسموحة ولا تستخدم واجهات SharePoint الداخلية المحجوبة. لا توجد في شروط الاستخدام أو سياسة الاستخدام والخصوصية عبارة تمنع الحصد الآلي صراحةً، لكن بند حقوق النشر والملكية الفكرية يمنع نسخ/طباعة/تحميل محتوى الموقع إلا للاستعمال الشخصي أو داخل الجهة التابع لها المستخدم مع حفظ إشعار حقوق النشر. الأرشيف العام (GitHub Pages) يعيد استضافة ملفات PDF كاملة ولقطات HTML لسندات CMA المحفوظة في assets/، وهذا يتجاوز الاستعمال الشخصي/الداخلي المسموح به، لذا الحكم noncompliant مع وجوب إزالة إعادة الاستضافة العامة أو الحصول على إذن. كما يُسجّل خرق شروط bawadir.io (البند 8(b)) كمسألة GLOBAL/SHARED لا تستند إليها نتيجة هذا الموقع لأن له مكشطة رسمية مباشرة.

**Required changes:**
- إزالة إعادة الاستضافة العلنية الكاملة لملفات PDF ولقطات HTML الخاصة بـ CMA من assets/ (أو جعلها داخلية غير منشورة)، والاكتفاء بالربط المباشر إلى المصدر الرسمي مع الإسناد وحفظ إشعار حقوق النشر، أو الحصول على إذن كتابي مسبق من الهيئة.
- مراجعة السندات السبع المدرجة لـ CMA (ومنها cma-2613974 وcma-2613524 وcma-mdna-disclosure) واستبدال نسخ PDF/HTML المحلية بروابط المصدر الرسمية أو الحصول على ترخيص.
- إزالة/توقيف استخدام bawadir_probe.py لسحب bawadir.io (أو إيقاف مصادره المشتركة) التزامًا بالبند 8(b) من شروط bawadir.io.

**Mitigations:**
- تغيير User-Agent إلى وكيل وصفي مثل t3meem-archive/1.0 (+contact) بدل Mozilla/5.0/Chrome.
- إضافة فحص برمجي لـ robots.txt وCrawl-delay قبل الطلبات في common.fetch_page واحترام CSP/4xx.
- تقييد insecure_fallback أو تسجيل سبب استخدام curl -k لكل مضيف بدل السقوط التلقائي.
- الاستمرار في الاعتماد على صفحات HTML الرسمية فقط وعدم استدعاء SharePoint _api/owssvr المحجوب.
- الإبقاء على وتيرة الطلبات المنخفضة والكاش (900 ثانية) وعدم تنزيل PDFs آليًا أثناء الفحص.

Details: [`docs/tos/cma.md`](tos/cma.md)

### `dgda` — هيئة تطوير بوابة الدرعية (DGDA)

فُحصت هيئة تطوير بوابة الدرعية (id=dgda، listing=https://www.dgda.gov.sa/ar/) live عبر curl/Python. robots.txt على المضيف المستخدم www.dgda.gov.sa يعيد HTTP 200 وينص على «User-agent: * / Allow: /» بلا Crawl-delay (وSitemap معطوب: undefined/sitemap.xml)، وجميع المسارات المستخدمة في البروفايل والـAPI مسموحة وفق RFC 9309؛ مضيف apex dgda.gov.sa يعيد 525 SSL handshake failed وغير مستخدم. لكن «الشروط والأحكام» الرسمية /ar/terms-and-conditions (و/en/terms-and-conditions) تمنع صراحةً في «إجراءات محظورة» البند (أ): «الدخول إلى موقعنا الإلكتروني أو استخدامه عن طريق أي برنامج آلي أو نظام خبير أو وكيل إلكتروني أو "روبوت"» (وبالإنجليزية: «access or use the Website by means of any automated program, expert system, electronic agent or "bot"»)، وتمنع إعادة النشر/التوزيع/العرض العلني/التعديل/إنشاء أعمال مشتقة دون إذن، وتقصر الاستخدام على الاستخدام المحلي والخاص. الجلب الآلي نشط عبر _data/fetch_profiles/dgda.json (واجهة JSON العامة /api/news-articles وصفحتا /ar/media-room و/ar) وinspect_websites.py/monitor.py/verify_site_profile.py/probe_authorities.py عبر common.fetch_page بـ UA متصفح مزيف Chrome/122 ودون فحص robots/Crawl-delay برمجيًا؛ هذا تعارض مباشر مع بند الشروط الصريح => noncompliant. لا توجد حاليًا عناصر أو ملفات dgda في الأرشيف أو assets/ (لا إعادة استضافة حالية)، لكن يجب إيقاف الجلب الآلي أو الحصول على إذن كتابي قبل أي حصد. كما أن dgda يظهر في لقطة مجمّع بوادر (_data/bawadir_window.json، 6 عناصر) ويُغطى بمكوّن مجمّع مشترك مخالف لشروط بوادر (GLOBAL/SHARED، مغطى بتدقيق id=bawadir ولا يُستخدم وحده لتحديد حكم dgda).

**Required changes:**
- إيقاف الجلب الآلي الافتراضي لـ www.dgda.gov.sa فورًا (استبعاد dgda من inspect_websites.py/monitor.py الدوري أو جعل بروفايله blocked/manual مؤقتًا) وعدم تشغيل verify_site_profile.py --live أو probe_authorities.py أو أي طلب آلي ضده حتى الحصول على إذن كتابي صريح من هيئة تطوير الدرعية يسمح بالوصول الآلي والأرشفة/النشر.
- مخاطبة الهيئة رسميًا (قنوات الاتصال الواردة في صفحة الشروط) لطلب إذن كتابي مسبق للوصول الآلي (API/news-articles والمركز الإعلامي) ولأي إعادة نشر/توزيع/عرض علني للمحتوى؛ توثيق الإذن أو الرفض في البروفايل قبل أي تشغيل.
- إذا مُنح الإذن لاحقًا: استبدال UA المتصفح المزيف في common.py (Chrome/122) بوكيل وصفي مثل t3meem-archive/1.0 (+contact/URL)، وإضافة فحص robots.txt وفق RFC 9309 واحترام Crawl-delay برمجيًا، وتعطيل السقوط الصامت إلى curl -k أو تسجيله صريحًا لكل مضيف.
- عدم كشط أو نسخ أو إعادة نشر أو توزيع أو عرض علني أو تخزين لمحتوى dgda دون موافقة خطية مسبقة؛ الاكتفاء بروابط المصدر الرسمية وإسناد «هيئة تطوير بوابة الدرعية (DGDA)» وبيانات وصفية/مقتطف قصير عند الإذن، ومنع التأطير (framing) أو التعديل أو الاستخدام التجاري/الربحي.
- الامتناع عن اعتبار صفحة البيانات المفتوحة (/ar/open-data) ترخيصًا لأخبار/صفحات الموقع؛ البيانات المفتوحة منصة منفصلة عبر البوابة الوطنية للبيانات المفتوحة بشروط ترخيص خاصة بها.
- إصلاح المكوّن المشترك لبوادر ضمن تدقيق id=bawadir: إيقاف bawadir_probe.py الآلي أو الحصول على إذن من hello@bawadir.io (شروط بوادر §8(b))، وحصر/إزالة اللقطات والمخرجات المشتقة من المستودع العام حفاظًا على §8(a)، بما يشمل عناصر dgda الستة في _data/bawadir_window.json وdocs/COVERAGE.md.

**Mitigations:**
- حتى صدور إذن: إزالة dgda من قائمة الفحص الآلي وdocs/WEBSITE_INSPECTIONS.md الدورية والاعتماد على الفحص اليدوي الموثق في _data/sweep_log.json دون تنزيل أو أرشفة محتوى.
- توثيق تاريخ كل فحص يدوي ورابط الصفحة الرسمية دون نسخ محتوى محمي، وعدم حفظ HTML/PDF/صور من الموقع في المستودع.
- الإبقاء على إسناد الهيئة ورابط المصدر الرسمي لأي إشارة مسموح بها فقط، وعدم إنشاء نسخ محلية قابلة لإعادة التوزيع.
- مراجعة الشروط والأحكام وسياسة الخصوصية وسياسة ملفات الارتباط دوريًا لرصد أي تحديث يعدل بند الوصول الآلي أو الاستخدام.
- في حال كان الوصول ضروريًا لخدمة عامة، التنسيق مع الهيئة للحصول على واجهة/إذن رسمي موثق بشروط API مكتوبة بدل الاعتماد على /api/news-articles غير الموثقة.

Details: [`docs/tos/dgda.md`](tos/dgda.md)

### `gso` — هيئة التقييس لدول مجلس التعاون لدول الخليج العربية (GSO)

فُحصت هيئة التقييس لدول مجلس التعاون لدول الخليج العربية (id=gso، listing=https://www.gso.org.sa/ar/) live عبر curl/Python. robots.txt على www.gso.org.sa (وgso.org.sa الذي يحوّل 301 إلى www.gso.org.sa:443) يعيد HTTP 200 (125 بايت، User-agent: * ثم Disallow: فارغ = سماح للكل، بلا Crawl-delay)؛ جميع المسارات المستخدمة في _data/fetch_profiles/gso.json و_scripts والسكربتات المشتركة مسموحة وفق RFC 9309 longest-match ولا يوجد مسار Disallowed. لكن شروط الاستخدام الرسمية https://www.gso.org.sa/ar/contact-gso/terms-of-use/ (و/en/contact-gso/terms-of-use/، HTTP 200) تحظر صراحةً: «يحظر على المستخدم نسخ أو حفظ أي جزء من هذا الموقع أو محتوياته في أي موقع آخر أو حفظه في أي نظام إلكتروني لاستخراج البيانات العامة أو الخاصة دون موافقة خطية مسبقة من GSO» (The user is prohibited from copying or saving any portion of this site or its contents in any other site or saving it in any electronic system for public or private data extraction without the prior written consent of GSO). والاتفاق القانوني /ar/contact-gso/legal-agreement/ (و/en، HTTP 200) يضيف: «ولا يحق لك نقله أو تخزينه في أي موقع إلكتروني آخر أو أي شكل آخر من نظام الاسترجاع الإلكتروني» دون إذن كتابي صريح، ووثيقة حقوق الملكية الفكرية الرسمية (PDF، HTTP 200) تمنع نسخ/إعادة إنتاج/نشر المواد لأي غرض دون إذن كتابي. البروفايل النشط يجلب عبر واجهة WordPress REST العامة /wp-json/wp/v2/posts?categories=221 (3 صفحات، 241 منشورًا) و/content الكامل لصفحة لوائح وسياسات و/ar/feed/ ويخزن الاستجابات/الحالة الإلكترونية، والسكربتات المشتركة تفعل ذلك تلقائيًا دون فحص robots/Crawl-delay وبهوية UA متصفح مزيف Chrome/122 وسقوط TLS تلقائي إلى curl -k؛ أي أن الحصد/الحفظ الإلكتروني الجاري للاستخراج يخالف بنداً صريحاً في شروط GSO. لا يوجد حاليًا أي عنصر GSO مؤرشف أو إعادة استضافة PDF/HTML علنية في circulars.json/manual_items.json/assets، لكن وجود البروفايل وخطة الحصد النشطة كافٍ لعدم الامتثال. كما يظهر gso في كتالوج بوادر المشترك (22 أداة متتبعة، 0 نتائج داخل النافذة) وفي تغطية auth:gso اليدوية؛ مخالفة شروط bawadir.io §8(a)-(b) مسجلة كـ GLOBAL/SHARED لتدقيق id=bawadir ولا تُستخدم لتحديد حكم gso لأن له بروفايل رسمي مباشر.

**Required changes:**
- إيقاف/تعطيل الحصد الآلي لموقع GSO فورًا (تعطيل fetch_urls في _data/fetch_profiles/gso.json أو تحويل البروفايل إلى blocked/manual، ومنع inspect_websites.py/monitor.py/verify_site_profile.py/probe_authorities.py من جلب gso) إلى أن يُحصل على موافقة خطية مسبقة من GSO عبر csc@gso.org.sa تسمح صراحةً بالنسخ/الحفظ الإلكتروني للاستخراج.
- عدم نسخ أو حفظ أي جزء من محتوى موقع GSO في أي موقع أو نظام إلكتروني (بما في ذلك كاش /tmp/t3meem-harvest/http و_data/inspection_state.json وسجلات/لقطات/عيّنات) دون موافقة كتابية مسبقة من GSO؛ إزالة أي محتوى GSO محفوظ آليًا والاكتفاء بروابط رسمية يدوية.
- الامتناع عن تنزيل أو إعادة استضافة PDFs/صفحات HTML/نصوص GSO (بما فيها سياسات الجودة/المعرفة/الملكية الفكرية/استمرارية الأعمال والمواصفات واللوائح الفنية) لأن وثيقة حقوق الملكية الفكرية تمنع النسخ/إعادة الإنتاج/النشر لأي غرض دون إذن كتابي وتقصر الاستخدام المجاني على هيئات التقييس والجهات الحكومية في الدول الأعضاء، والاتفاق القانوني يمنع النقل/التخزين في نظام استرجاع إلكتروني آخر دون إذن كتابي.
- إذا مُنح إذن كتابي لاحقًا: توثيق نص الإذن في البروفايل/التدقيق، وحصر الطلبات في النطاق المصرح به، واستخدام User-Agent وصفي صادق يحتوي اسم t3meem ووسيلة تواصل، وفحص robots.txt واحترام Crawl-delay برمجيًا وفق RFC 9309، وتعطيل insecure_fallback/curl -k لمضيف GSO، وإبقاء المعدل منخفضًا وإسناد GSO ورابط المصدر الرسمي في أي عرض مسموح.
- GLOBAL/SHARED (يُعالج في تدقيق id=bawadir): إيقاف الحصد الآلي لـ bawadir.io (bawadir_probe.py) وإزالة/تقييد إعادة نشر بياناته بما يوافق شروط بوادر §8(a)-(b).

**Mitigations:**
- إبقاء gso يدويًا بالكامل (روابط رسمية فقط إلى https://www.gso.org.sa/ar/ وصفحات الشروط/اللوائح) مع عدم تشغيل أي طلب آلي أو كاش محتوى إلى أن تُستلم موافقة كتابية من GSO.
- تسجيل طلب الإذن الكتابي/المراسلة مع csc@gso.org.sa وتخزين الرد في سجل التدقيق قبل أي استئناف برمجي.
- مراجعة سكربتات الفحص المشتركة لإضافة احترام robots.txt/Crawl-delay ووكيل UA وصفي وإيقاف السقوط الصامت إلى curl -k كتحسين عام لكل الجهات.
- عدم إضافة gso إلى _data/circulars.json/manual_items.json أو assets/ كملفات/نصوص كاملة؛ عند السماح لاحقًا الاكتفاء ببيانات وصفية قصيرة مع إسناد ورابط رسمي وفق حدود الإذن.
- معالجة مخالفة بوادر المشتركة في تدقيق id=bawadir وعدم الاعتماد على لقطة بوادر لتحديد حكم gso.

Details: [`docs/tos/gso.md`](tos/gso.md)

### `ia` — هيئة التأمين

مسارات www.ia.gov.sa المستخدمة مسموحة في robots.txt (Allow: /، بلا Crawl-delay)، لكن شروط الاستخدام الرسمية على https://www.ia.gov.sa/ar/terms و/en/terms تمنع صراحةً أي تنقيب عن النصوص/البيانات أو استخراج ويب (text or data mining or web scraping) فيما يتعلق بالموقع، وسكربت harvest_ia.py وطبقة common.py/البروفايل تزحف إليه آليًا (GET + POST postback + 33 صفحة) — مخالفة صريحة ونشطة للشروط. كما يُسجّل انتهاك شروط مجمّعَي رفوف وبوادر (GLOBAL/SHARED) دون أن يكون أساس الحكم.

**Required changes:**
- إيقاف الحصد الآلي لـ ia.gov.sa ما لم يُحصل على إذن كتابي صريح/ترخيص من هيئة التأمين يسمح بذلك، لأن شروط الاستخدام الرسمية (/ar/terms و/en/terms) تمنع صراحةً «أي تنقيب عن النصوص أو البيانات أو استخراج الويب» / «any text or data mining or web scraping»؛ يشمل ذلك harvest_ia.py وكل استدعاءات monitor.py (الخطوة 7) وauto_ingest.py --source ia، أو تعطيلهما لجهة ia.
- إضافة فحص robots.txt برمجيًا في common.fetch_page (RFC 9309) لتطبيق Disallow وCrawl-delay إن وجدا، حتى لو كان ia.gov.sa حاليًا يسمح بكل المسارات؛ وتوثيق سبب عدم استخدام أي مسار محظور.
- استبدال User-Agent المزيف (Chrome/122 في common.UA وharvest_ia.py وترويسات البروفايل) بمعرّف وصفي يذكر t3meem والغرض وجهة اتصال، وتقييد/تسجيل أي سقوط TLS -k بدل تفعيله الصامت.
- تجنب أي زحف آلي إضافي (مثل POST postback للترقيم أو فحص دوري لكل الصفحات) واحترام قيود الشروط؛ عند توفر API رسمية أو إذن، الاكتفاء بأقل عدد طلبات وبفواصل زمنية واضحة وبدون كسر جلسات/حقول ASP.NET بشكل آلي إلا في حدود إذن الهيئة.
- معالجة العنصر المؤرشف ia-reinsurance-cession: عدم إعادة نشر نسخة HTML الكاملة (~548KB) المأخوذة من أرقام دون إذن، وتصحيح الإسناد/المصدر أو استبدالها بمقتطف قصير ورابط رسمي؛ والامتناع عن محاولة تجاوز حجب tداول (robots 403) أو أي مصدر يحجب الوصول الآلي.
- GLOBAL/SHARED: إيقاف bawadir_probe.py أو الحصول على إذن خطي من bawadir.io، وعدم نسخ/إعادة توزيع محتوى بوادر خارج الاستخدام الداخلي، وإعادة النظر في الاعتماد على _data/bawadir_window.json في coverage_audit.py.
- GLOBAL/SHARED: إيقاف watch_indexes.py (أو إزالة سحب rufof.com) والحصول على إذن مكتوب من رفوف قبل أي سحب آلي/نسخ بالجملة، لأن شروط رفوف تمنع scraping وتجيز الإيقاف الفوري.

**Mitigations:**
- الاكتفاء حاليًا بالروابط الرسمية والإسناد (entity «هيئة التأمين» + source إلى ia.gov.sa) وعدم إعادة استضافة ملفات PDF الأصلية للهيئة.
- تقليل أي طلب حي إلى أدنى حد (صفحة واحدة فقط) وإضافة تأخير زمني بين الطلبات، مع بقاء الكاش 900s وretries=1 وعدم تنزيل PDFs تلقائيًا (EXCLUDE_EXT).
- مراقبة robots.txt والشروط دوريًا؛ وأي مسار مستقبلي يجب تقييمه وفق RFC 9309 قبل الجلب.
- تقييد/توثيق سقوط TLS -k وتفضيل التحقق الطبيعي (TLS ناجح لـ ia حاليًا، tls_insecure=false).
- تجنب تجاوز أي حجب/WAF/robots 403 (مثل tداول السعودية) وعدم أتمتة الوصول إليه.
- معالجة مخالفات المجمّعات (رفوف/بوادر) بشكل منفصل في تدقيق المجمّعات المخصصة دون تعليق حكم ia عليها.

Details: [`docs/tos/ia.md`](tos/ia.md)

### `mawani` — الهيئة العامة للموانئ

تدقيق حي لموقع الهيئة العامة للموانئ (mawani.gov.sa) أظهر أن robots.txt (HTTP 200، 6714 بايت، متطابق على mawani.gov.sa وwww.mawani.gov.sa) يبدأ بـ User-agent: * ثم Disallow: / ويسمح بمسارات محددة فقط، كما يمنع صراحةً /api/ و/mawani-api/. واجهة Strapi المستخدمة فعليًا في البروفايل وharvest_mawani.py وinspect_websites.py وverify_site_profile.py وmonitor.py وcoverage_audit.py على المسار /api/circulars محجوبة بـ Disallow: /api/ وفق أطول تطابق في RFC 9309، وملفات PDF تحت /uploads/ محجوبة أيضًا لأنها لا تطابق أي Allow وتبقى تحت Disallow: /. لا يوجد Crawl-delay. شروط الاستخدام (/terms) وسياسة الاستخدام الآمن والخصوصية (/privacy-policy) بلا بند صريح يمنع الحصد الآلي، لكنهما يمنعان إعادة إنتاج المواد المملوكة/المرخصة (البند 3) والاستخدام غير المصرح به (البند 5)، ويشترطان موافقة خطية مسبقة لعمل وصلة إلى الموقع من موقع آخر (البند 7)؛ والأرشيف يعيد استضافة 6 ملفات PDF كاملة و6 لقطات HTML علنًا مع إسناد رابط المصدر. الحكم noncompliant بسبب الاستخدام النشط لمسارات robots-disallowed، مع تسجيل مكوّن آربيتر المشترك (GLOBAL/SHARED) لأنه يغطي الموانئ دون أن يحدد الحكم.

**Required changes:**
- إيقاف استخدام واجهة Strapi المحجوبة https://mawani.gov.sa/api/circulars (وكل مسارات /api/ و/mawani-api/) في fetch_profile وharvest_mawani.py وinspect_websites.py وverify_site_profile.py وmonitor.py وcoverage_audit.py فورًا؛ إما الاعتماد على مسار مسموح أو الحصول على إذن/تفويض كتابي رسمي من الهيئة للـ API وتوثيقه.
- إيقاف تنزيل ملفات /uploads/*.pdf المحجوبة في auto_ingest.py والبروفايل (media_url)؛ وعدم طلب أي مسار غير مسموح في robots.txt.
- مراجعة وإزالة/تعليق إعادة الاستضافة العلنية الكاملة لملفات PDF والـ HTML الخاصة بموانئ (assets/pdf/mawani-circulars-*.pdf وassets/html/mawani-circulars-*.html) حتى الحصول على موافقة كتابية؛ والتحول إلى نموذج link-only/metadata مع رابط رسمي وإسناد واضح، والامتثال للبند 7 (موافقة خطية مسبقة للوصلات) والبند 3 (حظر إعادة الإنتاج).
- إضافة بوابة فحص robots.txt وفق RFC 9309 (أطول تطابق) في common.fetch_page قبل أي طلب، مع احترام Crawl-delay إن وجد، ورفض/تخطي مصادر البروفايل المحجوبة تلقائيًا.
- تعديل UA المشترك أو توفير UA وصفي صادق لحاصد موانئ (مثل t3meem-archive/1.0 مع رابط المشروع) بدل انتحال متصفح Chrome، ومنع fallback -k لمضيفات تتحقق شهاداتها مثل mawani.gov.sa.
- تحديث _data/fetch_profiles/mawani.json وdocs/fetch/mawani.md ليعكسا عدم قانونية/حجب المسارات الحالية وإزالة توثيق الاعتماد على /api/circulars و/uploads كطريقة حصد.

**Mitigations:**
- تعليق monitor.py وcoverage_audit.py وauto_ingest.py --source mawani مؤقتًا إلى أن يُعتمد مصدر مسموح أو يُمنح إذن كتابي من الهيئة.
- الإبقاء على رابط المصدر الرسمي والإسناد الظاهر في كل عنصر، وإضافة إشعار حقوق/مصدر صريح، وتجنب إعادة استضافة PDF الأصلي (ربط رسمي بدل نسخة محلية).
- إبطاء الطلبات (فاصل زمني ≥ ثانية بين الصفحات) والإبقاء على الكاش (TTL 900 ثانية) وتقليل التكرار الدوري.
- إبقاء التحقق من TLS مفعّلًا لـ mawani.gov.sa وعدم استخدام -k إلا باستثناء موثق لجهة أخرى.
- إضافة اختبارات تحقق robots لـ common.fetch_page وverify_tos_profile/CI تضمن عدم إضافة مسارات محجوبة مستقبلًا.

Details: [`docs/tos/mawani.md`](tos/mawani.md)

### `mc` — وزارة التجارة

فُحصت جميع مصادر وزارة التجارة المستخدمة: البروفايل _data/fetch_profiles/mc.json (خلاصة RSS وصفحات الإعلانات والأنظمة والأخبار + واجهة بحث SharePoint)، الإدراج https://mc.gov.sa/ في authorities.json، والسكربتات common.py وinspect_websites.py وverify_site_profile.py وmonitor.py وcoverage_audit.py وharvest_feeds.py وprobe_authorities.py. robots.txt يعيد HTTP 200 (225 bytes) ويحظر /_layouts/، لكن البروفايل يستخدم فعليًا https://mc.gov.sa/_layouts/15/MCSearch/mc-search-proxy.ashx?... (JSON بحث SharePoint) الذي يطابق Disallow: /_layouts/، ويجلبه inspect_websites.py وverify_site_profile.py بلا فحص robots — مخالفة robots قائمة توجب noncompliant. الصفحات وRSS والمصادر الأخرى تحت /ar/ مسموحة ولا يوجد Crawl-delay. شروط الاستخدام الرسمية (/ar/About/Pages/Terms-Conditions.aspx و/en/About/Pages/Terms-Conditions.aspx، آخر تعديل 16/12/2026) لا تمنع الحصد الآلي بعبارة صريحة لكنها تقصر الاستخدام على الاستخدام الشخصي وتمنع الحمل الكبير/اعتراض التشغيل، وتمنع نسخ/تحميل/توزيع/عرض المحتوى علنًا أو تجاريًا دون موافقة خطية مسبقة؛ الأرشيف حاليًا لا يحوي عناصر مباشرة من mc.gov.sa ولا يعيد استضافة PDF/HTML لها (يوجد سند واحد منقول عبر غرفة الشرقية). يوجد أيضًا UA متصفح مزيف وسقوط TLS تلقائي إلى curl -k بسبب سلسلة شهادة غير مكتملة.

**Required changes:**
- إزالة الرابط https://mc.gov.sa/_layouts/15/MCSearch/mc-search-proxy.ashx?... من fetch_urls في _data/fetch_profiles/mc.json (وكذلك توصيفه في docs/fetch/mc.md) أو إيقاف جلبه؛ عدم إرسال أي طلب إلى مسار يبدأ /_layouts/ (أو أي بادئة Disallow في robots.txt).
- إضافة فحص robots.txt برمجيًا وفق RFC 9309 (تطابق UA مع longest-match) قبل الطلبات في common.fetch_page، وتخطي/تسجيل أي مسار محظور، مع دعم Crawl-delay وذاكرة robots مؤقتة؛ واستخدامه في inspect_websites.py وverify_site_profile.py وprobe_authorities.py.
- استبدال User-Agent المزيف Chrome/122 بوكيل وصفي مثل t3meem-archive/1.0 (+contact/URL) في common.py/profile بدل انتحال متصفح.
- عدم الإسقاط الصامت إلى curl -k: إصلاح/تثبيت سلسلة الشهادة أو جعل insecure_fallback قرارًا صريحًا مسجلًا لكل مضيف مع تنبيه في السجلات، بدل fallback تلقائي عام.
- إذا أُضيفت لاحقًا سندات مباشرة من mc.gov.sa فلا تُعد نشر PDF/HTML الكامل علنًا دون موافقة خطية مسبقة من الوزارة؛ الاكتفاء بالبيانات الوصفية/المقتطف القصير ورابط المصدر الرسمي والإسناد، أو الحصول على إذن كتابي قبل النشر العلني/التجاري.

**Mitigations:**
- إبقاء الوتيرة منخفضة بعد إزالة API: 4 مصادر مسموحة (RSS/إعلانات/أنظمة/أخبار) + حتى صفحتين مكتشفتين لكل دورة، كاش 900s، retries=1، timeout 20-35s، ومعالجة متسلسلة لكل جهة.
- عدم تجاوز CAPTCHA/تسجيل الدخول/WAF أو استخدام كوكيز/ترويسات خفية؛ الاكتفاء بالطلبات العامة GET والترويسة Accept: application/json فقط حيث يلزم للـ API غير المستخدم لاحقًا.
- الاعتماد على الصفحات الرسمية المسموحة والخلاصة RSS فقط للاكتشاف، وعدم تنزيل ملفات PDF آليًا أثناء الفحص (EXCLUDE_EXT).
- الحفاظ على رابط المصدر الرسمي وإسناد «وزارة التجارة» في أي سند مستقبلي، والامتناع عن الإيحاء برعاية رسمية أو الاستخدام التجاري، وعدم اعتبار رخصة البيانات المفتوحة غطاءً للأخبار/التعاميم.
- توثيق أن سند «نقل اختصاص أذون المواد الكيميائية» مصدره غرفة الشرقية وليس نسخًا مباشرًا من mc.gov.sa، وإبقاء الأرشيف بلا إعادة استضافة لملفات الوزارة إلا بإذن كتابي.

Details: [`docs/tos/mc.md`](tos/mc.md)

### `mewa` — وزارة البيئة والمياه والزراعة

الموقع الرسمي https://www.mewa.gov.sa/ يعمل عبر HTTPS صالح (HTTP 200، tls_verify=0) وrobots.txt يعيد 200 ويعلن sitemap.xml، لكنه ينص صراحة على «Disallow: *feed.aspx*». بروفايل mewa يستخدم كخلاصة رئيسية رابط خلاصة SharePoint feed.aspx المحظور (HTTP 200، text/xml، 15 عنصرًا)، وinspect_websites.py يجلب كل مصادر البروفايل وverify_site_profile.py --live يجلبها بـ force=True، أي استخدام فعلي لمسار محظور بـ robots.txt. كما تنص شروط الاستخدام على «يمنع نسخ أو إعادة نشر محتوى البوابة دون تصريح» و«يسمح بمشاركة الروابط الرسمية بشرط عدم إساءة استخدامها»؛ الأرشيف الحالي لا يضم أي عنصر mewa (0 إعادة استضافة) لكن أي أرشفة مستقبلية يجب أن تكتفي بالبيانات الوصفية والرابط الرسمي والإسناد. يوجد أيضًا خرق مشترك لشروط bawadir.io (البند 8(b)) لأن لقطة بوادر تضم 52 عنصر mewa، ولا يؤثر ذلك على حكم mewa. الحكم noncompliant ويجب إزالة/تعطيل رابط feed.aspx واستبداله بصفحة الإعلانات HTML + sitemap وإضافة فحص robots برمجي.

**Required changes:**
- إزالة رابط feed.aspx من _data/fetch_profiles/mewa.json (أو تعطيله/وسمه محظورًا) وتغيير الاستراتيجية من rss إلى html-listing مع جعل https://www.mewa.gov.sa/ar/MediaCenter/Ads/Pages/default.aspx وsitemap.xml هما المصدر الرئيسي؛ يجب ألا يجلب أي سكربت feed.aspx.
- إضافة فحص برمجي لـ robots.txt وفق RFC 9309 (اختيار مجموعة User-agent المطابقة، longest-match، احترام Crawl-delay، معالجة 403/404 كـ unavailable وتسجيل النتيجة) قبل الطلبات في common.fetch_page أو inspect_websites.py/verify_site_profile.py، ورفض أي مسار Disallowed مع log واضح.
- استبدال common.UA المزيف (Chrome/122) بوكيل وصفي يذكر t3meem والغرض وجهة اتصال مثل t3meem-archive/1.0 (+contact) وإزالة ترويسات المتصفح غير الضرورية.
- تقييد insecure_fallback في common.py كي لا يسقط صامتًا إلى curl -k؛ الإبقاء على تحقق TLS السليم لـ mewa (ssl_verify_result=0) وعدم تجاوز أي حظر/WAF/TLS.
- الالتزام ببند الشروط «يمنع نسخ أو إعادة نشر محتوى البوابة دون تصريح»: الاكتفاء في الأرشيف بالعنوان والتاريخ ورابط المصدر الرسمي والإسناد الصريح لوزارة البيئة والمياه والزراعة، وعدم نشر HTML snapshots أو PDFs كاملة لـ mewa علنًا دون إذن كتابي؛ مشاركة الروابط الرسمية مسموحة «بشرط عدم إساءة استخدامها».
- إضافة حد معدل لكل مضيف (تسلسل/فاصل زمني) وعدم جلب sitemap.xml الكبير في كل دورة إلا عند الحاجة مع كاش أطول، وتفادي تكرار جلب نفس الصفحات عبر inspect_websites وprobe_authorities.
- GLOBAL/SHARED: إيقاف bawadir_probe.py أو الحصول على إذن خطي من bawadir.io التزامًا بالبند 8(b) (وملامس 8(a)) من شروط https://bawadir.io/en/terms؛ يُعالج في تدقيق المجمّعات المخصص ولا يحدد حكم mewa.

**Mitigations:**
- الوتيرة الحالية منخفضة نسبيًا: ~4 طلبات في البروفايل + حتى رابطي اكتشاف لكل دورة، كاش 900s، retries=1، بلا تنزيل PDF/صور تلقائي.
- TLS متحقق فعليًا مع mewa دون -k (ssl_verify_result=0، tls_insecure=false)؛ لا ترويسات سرية ولا تجاوز CAPTCHA/تسجيل دخول/WAF.
- لا يوجد حاليًا أي عنصر mewa في الأرشيف ولا إعادة استضافة PDF/HTML؛ الإسناد الرسمي ورابط المصدر مطلوبان لأي سند مستقبلي والامتناع عن الاستخدام التجاري والتعديل.
- استخدام صفحتي الإعلانات والأخبار HTML وsitemap.xml بدلًا من الخلاصة المحظورة يلغي مخالفة robots فورًا؛ الصفحات الثلاث مسموحة وفق RFC 9309.
- عدم استخدام SharePoint _api أو _next/data أو Strapi أو PDFs أو search proxies؛ لا مدخل mewa في feeds.json ولا تغطية arbiter/rufof.
- مراقبة robots.txt والشروط دوريًا وإعادة التدقيق عند أي تغيير في robots أو صفحات الشروط أو عند إضافة أرشفة/مرفقات لـ mewa.

Details: [`docs/tos/mewa.md`](tos/mewa.md)

### `moc` — وزارة الثقافة

فُحصت جميع مصادر وزارة الثقافة الحية: البروفايل _data/fetch_profiles/moc.json (استراتيجية json-api؛ صفحتا المركز الإعلامي والأنظمة واللوائح وخريطة الموقع وواجهتا POST /s-core/api/Search/GetAll و/s-core/api/LawAndRegulation/GetAll)، والإدراج https://www.moc.gov.sa/ في _data/authorities.json، وdocs/fetch/moc.md، والسكربتات common.py وinspect_websites.py وverify_site_profile.py وmonitor.py وcoverage_audit.py وprobe_authorities.py. robots.txt يعيد HTTP 200 (111 bytes) بقاعدة User-agent: * وAllow: / وDisallow: /modules/pages/search-results وبلا Crawl-delay. البروفايل يدرج فعليًا رابط نتائج البحث https://www.moc.gov.sa/Modules/Pages/Search-Results?search=تعميم ضمن fetch_urls، والخادم يعامل المسار دون حساسية لحالة الأحرف (النسخ الصغيرة والمختلطة والكبيرة تعيد نفس الصفحة 163,749 bytes)، والبروفايل نفسه يقر أن robots يحجب /modules/pages/search-results، ومع ذلك يجلبه inspect_websites.py وverify_site_profile.py آليًا بلا فحص robots؛ لذلك المكوّن Disallowed والحكم noncompliant. بقية المسارات (Newslist، LawsAndRegulations، sitemap.xml، صفحات التفاصيل، وواجهتا POST و/api/graphql غير المستخدمة) مسموحة. شروط الاستخدام الرسمية (العربية والإنجليزية) لا تمنع scraping/crawling صراحةً لكنها تقصر الاستخدام على الاستخدام الشخصي وتمنع اعتراض التشغيل والحمل الكبير، وتمنع النسخ/الاستنساخ/النشر العلني أو التجاري دون موافقة خطية مسبقة؛ الأرشيف حاليًا لا يحتوي أي عنصر أو أصل من moc.gov.sa فلا توجد إعادة استضافة فعلية. البروفايل يستخدم common.UA المزيف (Chrome/122) وdocs/fetch يوصي بمتصفح عادي، مع أن UA صادق مثل curl/8.0 أو t3meem-archive/1.0 يعمل 200؛ وTLS يتحقق حاليًا دون -k رغم تسجيل tls_insecure سابقًا. لا توجد مكوّنات مجمّعة (bawadir/arbiter/rufof) لهذه الجهة.

**Required changes:**
- إزالة https://www.moc.gov.sa/Modules/Pages/Search-Results?search=... من fetch_urls في _data/fetch_profiles/moc.json (وتحديث docs/fetch/moc.md وملاحظة الحظر) وعدم طلب أي مسار يطابق /modules/pages/search-results بأي حالة أحرف؛ الاكتفاء بصفحتي Newslist وLawsAndRegulations وsitemap.xml وواجهتي POST الرسميتين.
- إضافة قراءة robots.txt وتخزينه مؤقتًا وتطبيق RFC 9309 longest-match قبل كل طلب في common.fetch_page (مع اعتبار متحفظ لحالة الأحرف للمسارات على خوادم غير حساسة للحالة أو normalization للحروف الصغيرة)، وتخطي/تسجيل المسارات المحظورة، ودعم Crawl-delay؛ واستدعاؤه في inspect_websites.py وverify_site_profile.py وprobe_authorities.py.
- استبدال User-Agent المزيف Chrome/122 في common.UA بوكيل وصفي صادق مثل t3meem-archive/1.0 (+رابط/بريد تواصل)، وإزالة توصية «User-Agent متصفح عادي» من docs/fetch/moc.md؛ الفحص الحي أثبت قبول الوكلاء الصادقين بـ 200.
- جعل insecure_fallback/curl -k قرارًا صريحًا اختياريًا مسجلًا لكل مضيف بدل الإسقاط الصامت عند أخطاء TLS، مع إبقاء التحقق الصارم (TLS الحالي لـ moc ناجح دون -k) ومراقبة tls_insecure في inspection_state.
- إبقاء الأرشيف link-only لوزارة الثقافة: عدم إعادة نشر ملفات PDF أو لقطات HTML كاملة أو نصوص مستنسخة أو أعمال مشتقة علنًا/تجاريًا دون موافقة خطية مسبقة من الوزارة؛ الاكتفاء بالبيانات الوصفية والمقتطف القصير ورابط المصدر الرسمي والإسناد الصريح لوزارة الثقافة، وعدم تعديل المحتوى أو استخدام الشعارات/الصور، وعدم اعتبار صفحة البيانات المفتوحة ترخيصًا للأخبار/التعاميم.
- اعتبار واجهتي /s-core/api/Search/GetAll و/s-core/api/LawAndRegulation/GetAll واجهات تطبيق داخلية غير موثقة بلا شروط API عامة: عدم توسيع الحمولات/الوتيرة أو محاولة تجاوز WAF، وتفضيل الصفحات الرسمية وsitemap.xml للاكتشاف، وطلب إذن/قناة رسمية قبل أي حصد موسّع، وعدم استخدام /api/graphql أو /s-core/api/AwardsMediaCenter/GetAll غير النشطين.

**Mitigations:**
- الإبقاء على الوتيرة المنخفضة الحالية: مصادر قليلة + حتى صفحتين مكتشفتين، كاش 900 ثانية، retries=1، timeout 20–35s، ومعالجة متسلسلة لكل جهة، مع منع تنزيل PDF آليًا عبر EXCLUDE_EXT.
- الاحتفاظ بالتحقق الصارم من TLS (ssl_verify_result=0 دون -k) وعدم تفعيل -k لموقع الوزارة، وتسجيل أي انخفاض مستقبلي في السلسلة بدل تجاوزه صامتًا.
- الإسناد الصريح لـ«وزارة الثقافة» ورابط المصدر الرسمي في أي عرض مستقبلي، وعدم الإيحاء برعاية رسمية أو استخدام تجاري، وعدم استخدام شعارات/صور الوزارة.
- مراجعة robots.txt (آخر تعديل 2026-09-22) وصفحات الشروط/الخصوصية/البيانات المفتوحة دوريًا وتسجيل الفحص في _data/sweep_log.json قبل توسيع الحصد.
- التأكد قبل إضافة أي سند مستقبلي من عدم نسخ/إعادة استضافة محتوى الوزارة علنًا، أو الحصول على موافقة كتابية مسبقة من الوزارة عند الحاجة للأرشفة الكاملة.

Details: [`docs/tos/moc.md`](tos/moc.md)

### `moh` — وزارة الصحة

فُحصت مصادر وزارة الصحة (moh) في _data/fetch_profiles/moh.json و_sweep/inspection و_sweep_log وcoverage/snapshot، مع فحص حي لكل المسارات. robots.txt على www.moh.gov.sa يعيد HTTP 200 (815 bytes) بمجموعة User-agent: * ويحظر صراحةً /_layouts/15/moh/RssGenerator.aspx و/*?PageIndex= (وصيغ الأحرف المختلفة) مع Allow أطول فقط لمسارات _layouts/15/ الأخرى؛ ومع ذلك البروفايل يستخدم خلاصتي RSS الرسميتين لـ RssGenerator.aspx في fetch_urls، وinspect_websites.py وverify_site_profile.py يجلبانهما فعلياً بلا فحص robots.txt. كما أن البروفايل/التوثيق يعتمد ترقيم إعلانات الوزارة عبر ?PageIndex=2..64 وهو محظور أيضاً (لم تُنفَّذ حلقة الترقيم في سكربت حالي). شروط الاستخدام تسمح بالاستخدام الشخصي غير الربحي مع الإشارة للمصدر وتمنع النسخ/الاستنساخ/إعادة الطبع/التحميل/النشر/التوزيع للجمهور أو لأغراض تجارية دون موافقة خطية مسبقة، وتمنع اعتراض التشغيل أو التحميل غير المعقول. لا يوجد حالياً أي عنصر moh مؤرشف/معاد استضافته في circulars/manual_items/assets، لذا الخطر الحالي هو مخالفة robots الصريحة (RSS وPageIndex) وUA متصفح مزيف وسقوط TLS -k الصامت وغياب فرض robots/Crawl-delay، إضافة إلى مخالفة عامة/مشتركة من bawadir_probe.py لشروط bawadir.io (43 عنصر moh في اللقطة) لا تُستخدم وحدها لتحديد حكم هذا الموقع لأن له حاصداً رسمياً مباشراً. الحكم noncompliant بسبب استخدام مسارات محظورة فعلياً في robots.txt.

**Required changes:**
- إزالة/إيقاف استخدام رابطي /_layouts/15/moh/RssGenerator.aspx (الإعلانات والأخبار) من _data/fetch_profiles/moh.json وأي جلب آلي؛ هما محظوران صراحةً في robots.txt. البديل المسموح: SiteMap/sitemap.xml للاكتشاف + صفحة الإعلانات الأساسية وصفحات العناصر المسموحة، أو الحصول على إذن خطي/استثناء من الوزارة قبل جلب RSS.
- إزالة الاعتماد على ?PageIndex=2..64 من البروفايل وdocs/fetch/moh.md (محظور بـ Disallow: /*?PageIndex=)، وعدم تنفيذ أي زحف ترقيم لهذه الصفحات؛ استخدام sitemap.xml (622 رابط إعلان) لاكتشاف الأرشيف المسموح.
- إضافة فحص robots.txt وفق RFC 9309 (longest-match للـ UA الفعلي) وفرض Crawl-delay في common.py أو قبل الجلب في inspect_websites.py وverify_site_profile.py، وتخطي أي مصدر Disallowed مع تسجيل واضح بدلاً من جلبه.
- استبدال «User-Agent: Mozilla/5.0» (وتعديل common.UA) بمعرّف وصفي صادق مثل t3meem-archive/1.0 مع رابط/بريد تواصل، وتجنب انتحال متصفح.
- تقصير/تعطيل السقوط الصامت إلى curl -k في common.py (أو توثيقه وقصره على مضيفين بشهادة ناقصة معروفة)؛ www.moh.gov.sa يتحقق TLS بنجاح (ssl_verify_result=0) ولا يحتاج -k.
- عدم إعادة استضافة PDF/HTML كاملة لوزارة الصحة علناً دون موافقة خطية مسبقة وفق بند حقوق الملكية؛ الاكتفاء حياً برابط المصدر الرسمي والإسناد الواضح لوزارة الصحة وعدم التعديل أو الإيحاء بالرعاية، وإن أُرشفت لقطات لاحقاً فتبقى للاستخدام الشخصي غير الربحي أو بإذن كتابي.
- GLOBAL/SHARED: إيقاف/تعليق bawadir_probe.py والامتناع عن أي سحب آلي لـ bawadir.io حتى الحصول على إذن كتابي من hello@bawadir.io؛ وعدم نسخ/إعادة توزيع محتوى بوادر (بما فيه 43 عنصر moh في اللقطة) وإزالة اعتماد coverage_audit على _data/bawadir_window.json لصالح المصدر الرسمي moh.gov.sa.

**Mitigations:**
- حجم الطلبات الحالي منخفض: 6 مصادر للبروفايل فقط لكل دورة (اثنان محظوران يجب إزالتهما)، مع كاش افتراضي 900 ثانية وretries=1 وطلب متسلسل لكل جهة؛ لا تنزيل تلقائي لملفات PDF في inspect/verify (EXCLUDE_EXT).
- عدم توسيع تتبع sitemap.xml (15,428 رابطاً) إلى زحف كامل متكرر؛ الاكتفاء بطلبه مرة واحدة/دورة وبتصفية مسارات الإعلانات/الأخبار والتواريخ داخل النافذة.
- الإبقاء على رابط المصدر الرسمي وإسناد وزارة الصحة في كل بطاقة/بيان، وعدم استخدام المحتوى تجارياً أو إعادة نشره للجمهور دون موافقة خطية.
- الاعتماد على الشهادة الصحيحة والتحقق الافتراضي TLS؛ توثيق أي استثناء مستقبلي بدلاً من -k الصامت.
- عدم استخدام _api/_vti_bin/owssvr أو أي واجهات داخلية/غير معلنة؛ المسارات المجربة حالياً تعيد التحويل للجذر أو WAF ولا تُستخدم في السكربتات.
- الإبقاء على الملكية الفكرية للوزارة وعدم تعديل العناوين/النصوص؛ عند إعادة استخدام بيانات مفتوحة الالتزام بعدم التحريف والإشارة إلى البوابة ورابطها وفق سياسة الاستخدام.
- تسجيل فحص moh اليدوي في _data/sweep_log.json والاعتماد على المصدر الرسمي المباشر المسموح بدلاً من مجمّع بوادر.

Details: [`docs/tos/moh.md`](tos/moh.md)

### `moj` — وزارة العدل (MOJ)

فُحصت جهة وزارة العدل (id=moj، method=manual، listing=https://www.moj.gov.sa/ar/) ومكوّناتها المباشرة: بروفايل الجلب _data/fetch_profiles/moj.json (بوابة التعاميم العامة على https://www.moj.gov.sa:444/، 339 تعميمًا)، وصفحة الإدراج الرسمية www.moj.gov.sa، وواجهة PDF على laws-gateway.moj.gov.sa المستخدمة في sync_originals.py. robots.txt على www.moj.gov.sa يعيد 200 بقاعدة User-agent: * وSitemap فقط (مسموح بالكامل، بلا Crawl-delay)؛ robots.txt على :444 يعيد صفحة خطأ HTML بلا توجيهات؛ وعلى laws-gateway يعيد 404 JSON (لا قيود وفق RFC 9309). لا يوجد مسار مستخدم محظور في robots.txt ولا Crawl-delay معلن، والجلب المباشر مهذب نسبيًا (طلب واحد ~1MB، كاش 900s، retries=1) وTLS متحقق بلا -k. لكن شروط الاستخدام الرسمية (https://www.moj.gov.sa/ar/Ministry/Pages/TermsOfUse.aspx و/English/Ministry/Pages/TermsofUse.aspx) تنص صراحةً في المادة 4 على منع بيع/ترخيص/نسخ/إعادة طبع/تحميل/نقل/توزيع/عرض علني/إنشاء أعمال مشتقة من أي مواد البوابة للجمهور أو لأغراض تجارية دون موافقة خطية مسبقة، وتشترط تقديم طلب وموافقة قبل إنشاء روابط إلى البوابة (قسم الروابط). والأرشيف العام الحقيقي (مستودع GitHub عام a-alhusaini/t3meem) يعيد استضافة PDF كامل لوزارة العدل (assets/pdf/moj-monthly-report-91.pdf، 731,095 بايت) ولقطة HTML (assets/html/moj-monthly-report-91.html، 13,430 بايت) ويظهران HTTP 200 علنًا، مع خمسة تعاميم مصدرها laws-gateway. لذلك الحكم noncompliant لوجود منع صريح من إعادة النسخ/النشر العلني المنطبق على محتوى فعليًا معاد نشره علنًا، ولارتباطه بروابط مصدر دون موافقة مسبقة؛ كما أن watch_indexes.py يجلب فهرس رفوف تلقائيًا خلافًا للبند 6 من شروط رفوف (مسألة GLOBAL/SHARED لا تُستخدم أساسًا لحكم moj).

**Required changes:**
- إزالة إعادة الاستضافة العلنية لمحتوى وزارة العدل فورًا: احذف assets/pdf/moj-monthly-report-91.pdf وassets/html/moj-monthly-report-91.html من المستودع العام/الموقع (ومن تاريخ git إن لزم) واستبدل العناصر ببيانات وصفية مختصرة (الرقم/التاريخ/الموضوع) مع رابط المصدر الرسمي فقط، أو احصل على موافقة خطية مسبقة صريحة من وزارة العدل (عبر قنوات الاتصال الرسمية/DATA-SEC@moj.gov.sa) تسمح بالنسخ والتحميل والتوزيع والعرض العلني وفق المادة 4 من شروط الاستخدام.
- الامتثال لقسم «الروابط من وإلى بوابتنا»: لا تُدرج روابط/إطارات إلى بوابة وزارة العدل أو محتوياتها إلا بعد «تقديم طلب محدد والحصول على موافقة وزارة العدل» وفق النص الرسمي؛ وثّق أي موافقة كتابية في المستودع، أو أزل الروابط المباشرة حتى الحصول عليها.
- أوقف استخدام endpoint laws-gateway.moj.gov.sa/apis/legislations/v1/ExportDocument/pdf ما لم يكن موثقًا/مصرحًا به من وزارة العدل؛ لا يوجد له قسم API terms أو ترخيص بيانات مفتوحة، وهو غير موثّق (ProxyName LawsReg). إن مُنح إذن فاستخدمه بحد أدنى من الطلبات وكاش، مع عدم إعادة توزيع الملف.
- تعديل sync_originals.py ليستخدم UA وصفيًا مثل t3meem-archive/1.0 (+URL/contact) بدل Chrome/120، وعدم حفظ/نشر PDF/HTML من moj.gov.sa إلى assets العامة؛ وتطبيق سياسة إسناد لا تكتفي بالرابط بل تحترم منع التوزيع العلني.
- تقوية common.py والمستدعين: إضافة فحص robots.txt وفق RFC 9309 (مطابقة UA + longest-match) واحترام Crawl-delay برمجيًا، تعطيل insecure_fallback (curl -k) أو قصره على إذن صريح مع تسجيل الخطأ، واستبدال common.UA المزيف وترويسات المتصفح بوكيل وصفي. الإبقاء على طلب واحد مخزّن مؤقتًا لـ :444 وتقليل التوازي/إضافة تأخير لكل مضيف إن أُجري فحص دوري.
- GLOBAL/SHARED (لا يغيّر أساس حكم moj لكنه مطلوب): أوقف watch_indexes.py عن جلب rufof.com (فهرس وزارة العدل وغيره) في monitor.py/ci.sh لأن البند 6 من شروط رفوف يحظر سحب المحتوى آليًا/نسخه بالجملة، أو احصل على إذن كتابي من رفوف؛ وأزل/احصر خط الأساس والعناوين المشتقة من رفوف في المخرجات العامة.
- GLOBAL/SHARED: راجع مكوّن arbiter المشترك (harvest_arbiter.py/sync_originals.py) في تدقيق arbiter المستقل؛ خفّض التوازي/أضف احترام robots وتأخير، ولا تُعد نشر ملفات الوزارة من خلاله.
- أعد تدقيق moj فور أي تغيير في شروط الاستخدام أو robots.txt أو عند الحصول على إذن/ترخيص، وحدّث هذا الملف والأدلة حينها.

**Mitigations:**
- المسارات المستخدمة فعليًا غير محظورة في robots.txt على المضيفات الثلاثة وفق RFC 9309 (www: Allow ضمني مع User-agent: * فقط؛ :444: صفحة HTML بلا قواعد؛ laws-gateway: 404 JSON أي لا قيود)، ولا يوجد Crawl-delay معلن.
- TLS متحقق فعليًا (ssl_verify_result=0، tls_insecure=false) على www.moj.gov.sa و:444 وlaws-gateway؛ لا يُستخدم curl -k حاليًا رغم وجود insecure_fallback=True في common.py.
- الجلب المباشر لبوابة :444 مهذب: صفحة واحدة ~1MB تضم كل الـ339 تعميمًا، مع كاش 900s وretries=1 وtimeout مهذب؛ لا CAPTCHA/login/paywall/WAF bypass ولا SharePoint _api/_next/data/Strapi/search proxy؛ لا توجد صفحات تفاصيل متعددة للتعاميم.
- الإسناد موجود: كل عناصر moj في _data/circulars.json تحمل source الرسمي إلى laws-gateway وملاحظة المصدر؛ لكنه لا يعالج شرط الموافقة الخطية المسبقة ولا منع التوزيع العلني، لذا يلزم إزالة/ترخيص إعادة النشر.
- يمكن تقليل المخاطرة فورًا بإزالة PDF/HTML العامين والاكتفاء بالبيانات الوصفية ورابط المصدر بعد موافقة الوزارة، وتغيير UA إلى وصفي وتعطيل insecure_fallback وإضافة فحص robots/Crawl-delay.
- مسألة رفوف المشتركة (GLOBAL/SHARED) منفصلة عن سبب حكم moj وغير مستخدمة في تحديده؛ إيقاف watch_indexes أو ترخيصه يعالج المخالفة المشتركة.

Details: [`docs/tos/moj.md`](tos/moj.md)

### `mot` — وزارة النقل والخدمات اللوجستية

بروفايل mot.gov.sa وروابطه الصريحة (/، /ar/news، /ar/regulations-rules-and-guides، /sitemap.xml، وروابط /ar/w/...) مسموحة في robots.txt ولا يوجد Crawl-delay، والشروط المنشورة (الخصوصية والمشاركة المجتمعية والبيانات المفتوحة والوصول للمعلومات وSLA) لا تحظر الحصد الآلي صراحةً رغم وجود «جميع الحقوق محفوظة» وشروط إسناد للبيانات المفتوحة. لكن الفحص الآلي inspect_websites.py يختار من صفحة /ar/news الحية رابط الترقيم /ar/news?delta=4 (نص «4 الإدخالات لكل صفحة») ويجلبه عند follow=2، وهذا المسار محجوب صراحةً بـ Disallow: /ar/news? في robots.txt، ما يجعل السلوك الحالي مخالفًا. يلزم فلترة robots قبل الجلب ومنع اكتشاف روابط /ar/news?، مع تحسين UA وإلغاء fallback TLS غير الآمن لهذا المضيف.

**Required changes:**
- منع جلب أي مسار يطابق Disallow في robots.txt: إضافة فحص robots.txt/RFC 9309 قبل fetch_page، أو على الأقل استبعاد روابط /ar/news?... (و/ar/en/news? و/web/guest/ و/c/ و/login/signin) في select_discovery_links قبل الجلب.
- تعديل select_discovery_links أو EXCLUDE_PATH_RE بحيث لا تُختار روابط الترقيم ذات الاستعلام (/ar/news?delta=...) كروابط اكتشاف؛ الاكتفاء بـ /ar/news و/ar/regulations-rules-and-guides و/sitemap.xml كما يوثق البروفايل.
- استبدال common.UA (Chrome/122 المزيف) بـ User-Agent وصفي يذكر t3meem ورابط المشروع/جهة اتصال، وعدم إرسال ترويسات انتحال متصفح غير ضرورية.
- تقييد insecure_fallback/-k: تعطيله لمضيف mot.gov.sa أو اشتراط تسجيل صريح عند استخدامه، لأن شهادة TLS تعمل بدون -k.
- عند أي أرشفة مستقبلية لمحتوى mot (أخبار أو ملفات xlsx)، حفظ الرابط الرسمي والإسناد وعدم إعادة نشر النص/الملف كاملًا دون مراجعة شروط «جميع الحقوق محفوظة» وشروط إعادة استخدام البيانات المفتوحة (عدم التحريف + رابط البوابة).

**Mitigations:**
- الاكتفاء بالصفحة الأولى من /ar/news وsitemap.xml وعدم اتباع أي رابط /ar/news? (وهو ما يذكره البروفايل في limits لكن لا يطبقه الكود).
- إضافة كاش أطول/فاصل زمني بين الطلبات إن زاد التردد، والاحتفاظ بـ retries=1 وعدم رفع threads لهذا المضيف.
- إبقاء الأرشيف على الروابط والإسناد فقط وعدم استضافة HTML/PDF/XLSX من mot محليًا دون ترخيص واضح.

Details: [`docs/tos/mot.md`](tos/mot.md)

### `mt` — وزارة السياحة

فُحصت حيًا جميع واجهات ومضيفات وزارة السياحة المستخدمة: mt.gov.sa (صفحة الأطر التنظيمية وrobots.txt)، cms.tourism.sa (واجهة Strapi الرسمية /api/tourism-regulations بصفحتين 100+29=129 تعميمًا)، وcdn.mt.gov.sa (مرفقات PDF/PNG/WEBP). robots.txt على mt.gov.sa يعيد HTTP 200 ويحظر /sessions/ فقط؛ صفحة الأطر التنظيمية وكل المسارات المستخدمة على mt.gov.sa مسموحة ولا Crawl-delay. robots على cms.tourism.sa يعيد HTTP 403 من Cloudflare وعلى cdn.mt.gov.sa يعيد HTTP 401 من Azure بلا قواعد قابلة للتحليل (unreachable)، ولا يوجد مسار مستخدم محظور صراحةً. لكن شروط استخدام وزارة السياحة (شروط الاستخدام، آخر تعديل 2026-12-24) تحظر صراحةً «نسخ أو حفظ أي جزء منه، أو أي من محتوياته في أي موقع آخر أو حفظها في أي نظام إلكتروني عام أو خاص لاستخلاص البيانات دون موافقة خطية مسبقة من الوزارة»، ولا تجيز النسخ/الطباعة/التحميل إلا للاستعمال الشخصي أو الداخلي. والأرشيف الحالي يعيد نشر 7 ملفات PDF و3 صور رسمية كاملة محليًا في assets/pdf وassets/img ويقدمها علنًا (مع 4 لقطات HTML لصفحات arbiter)، وبأحجام مطابقة تمامًا للملفات الرسمية (مثل PDF 10,722,329 بايت وPNG 6,672,965 بايت)، وauto_ingest.py --source mt المستخدم في دورة mt ما زال ينزّل المرفقات ويحفظها محليًا، كما أن harvest_mt.py يستخدم UA متصفح Chrome/122 مزيفًا وترويسات متصفح كاملة لتجاوز WAF 403. لذلك الحكم noncompliant لوجود بند شروط صريح يمنع النسخ/الحفظ/إعادة النشر دون إذن خطي مع إعادة نشر فعلي علني؛ وتلزم إزالة الأصول المعاد استضافتها وتحويل mt إلى link-only واستبدال UA المزيف وإضافة احترام robots/Crawl-delay. مكوّن arbiter المجمّع مُدرج لأن mt تظهر في لقطة _data/arbiter_items.json (4 عناصر)، وrobots على law.arbiter.sa يسمح /circulars ولا توجد صفحة شروط (/terms 404).

**Required changes:**
- إزالة جميع الأصول المعاد استضافتها لوزارة السياحة من الأرشيف العام: حذف 7 ملفات PDF و3 صور (PNG/WebP) من assets/pdf وassets/img، وحذف/إيقاف لقطات HTML الأربع المرتبطة (assets/html/mt-circulars-*.html)، وتحويل سجلات mt في _data/circulars.json و_data/manual_items.json و_data/arbiter_items.json إلى link-only: رابط المصدر الرسمي ورابط الملف على cdn.mt.gov.sa دون نسخة محلية، ثم إعادة بناء الموقع.
- تعديل auto_ingest.py (مسار --source mt) بحيث لا ينزّل المرفقات إلى assets/pdf|img ولا يضيف pdf/img محليًا؛ يكتفي بالبيانات الوصفية (العنوان/التاريخ/الجهة) ورابط المصدر الرسمي، أو يتوقف عن العمل لـ mt إلى أن تُحصل موافقة كتابية مسبقة من الوزارة. وتعديل sync_originals.py بحيث لا ينزّل ملفات cdn.mt.gov.sa الخاصة بـ mt ولا يخزن لقطات HTML لتعاميمها.
- إزالة ترويسات تمثيل المتصفح المستخدمة لتجاوز WAF (sec-ch-ua وsec-fetch-* وAccept المزيف في harvest_mt.py وprofile listing) واستبدال common.UA بـ User-Agent وصفي يتضمن اسم t3meem ووسيلة تواصل؛ والتعامل مع HTTP 403 كعدم إذن بدل محاولة تجاوزه بترويسات متصفح.
- إضافة فحص برمجي لـ robots.txt وفق RFC 9309 (longest-match) وCrawl-delay قبل كل طلب في common.fetch_page أو في inspect_websites.py/verify_site_profile.py/auto_ingest.py، ومعالجة robots 401/403 على cms.tourism.sa وcdn.mt.gov.sa بحذر: عدم اعتبارها إذنًا تلقائياً للاستخلاص، والامتناع عن واجهة Strapi غير الموثقة أو طلب شروط API/إذن كتابي من الوزارة.
- زيادة طلب موافقة خطية مسبقة من وزارة السياحة لأي أرشفة أو إعادة نشر لمحتوياتها (بما فيها PDF/الصور/لقطات HTML) وحفظها كمرجع؛ والإبقاء على الإسناد ورابط المصدر الرسمي في كل بطاقة، وإضافة إخلاء مسؤولية واضح بأن الأرشيف ليس المصدر الرسمي.

**Mitigations:**
- إلى حين إزالة الأصول: الاكتفاء بعرض العنوان والتاريخ ورابط المصدر الرسمي ورابط الملف على cdn.mt.gov.sa (link-only) وعدم تقديم أي PDF/صورة/لقطة HTML محلية للعامة.
- الإبقاء على معدل الطلبات منخفضًا: طلب واحد لصفحة القائمة، كاش 900s، retries=1، عدم الجلب التلقائي للمرفقات الثقيلة، وتجنب أي استدعاء دوري إضافي لـ cms.tourism.sa.
- مراجعة شروط الاستخدام وسياسة البيانات المفتوحة دوريًا (آخر تعديل 2026-12-24) قبل أي تغيير في طريقة الجلب أو النشر، وتوحيد إشعار حقوق النشر/الإسناد في الموقع.
- توثيق قرار إعادة الاستضافة أو الاكتفاء بالروابط في سجل الامتثال، والاحتفاظ بأي موافقة كتابية من الوزارة إن مُنحت قبل إعادة نشر أي ملف.

Details: [`docs/tos/mt.md`](tos/mt.md)

### `mwan` — المركز الوطني لإدارة النفايات (موان)

تدقيق حي لموقع mwan.gov.sa أظهر أن fetch_urls[0] في _data/fetch_profiles/mwan.json يستخدم خلاصة Atom على https://mwan.gov.sa/blog/30/feed (تحوّل إلى /blog/news-30/feed) بينما robots.txt يعيد HTTP 200 مع القاعدة «Disallow: */feed» التي تحظر هذا المسار لكل الوكلاء بما فيهم common.UA وفق RFC 9309؛ ويجلب inspect_websites.py وverify_site_profile.py هذه الخلاصة فعليًا في كل فحص رغم وجود بديل HTML مسموح (/blog/news-30) وsitemap.xml. الشروط لا تمنع الحصد الآلي صراحةً لكنها تمنع إرباك تشغيل البوابة وفرض حمل غير معقول وتحفظ الحقوق؛ لا توجد عناصر mwan مؤرشفة أو معاد نشرها حاليًا. المطلوب إزالة الخلاصة المحظورة من البروفايل والوثائق، وإضافة احترام robots.txt برمجيًا، واستخدام UA وصفي.

**Required changes:**
- إزالة الخلاصة https://mwan.gov.sa/blog/30/feed من fetch_urls في _data/fetch_profiles/mwan.json (ونقلها إلى discovered/ملاحظة تاريخية فقط دون جلب)، والاعتماد على https://mwan.gov.sa/blog/news-30 وsitemap.xml المسموحين لاكتشاف الأخبار والإعلانات.
- تحديث docs/fetch/mwan.md ووصف البروفايل بحيث لا يوصي باستخدام الخلاصة كمصدر جلب نشط ويوضح حظر */feed.
- إضافة فحص robots.txt برمجيًا (RFC 9309 longest-match) قبل الجلب في common.fetch_page أو في inspect_websites.py/verify_site_profile.py، وإيقاف أي طلب لمسار Disallowed، مع دعم اختياري لـ Crawl-delay إن وُجد.
- استبدال common.UA المزيف بـ User-Agent وصفي يتضمن اسم t3meem ووسيلة تواصل.

**Mitigations:**
- الإبقاء على طلبات منخفضة ومتسلسلة للجهة الواحدة والاعتماد على الكاش (TTL 900s) وعدم إضافة جلب تلقائي للمرفقات الثقيلة
- الاكتفاء ببيانات وصفية/مقتطفات قصيرة مع رابط المصدر الرسمي وإسناد الجهة في أي أرشفة مستقبلية؛ عدم إعادة استضافة HTML/PDF كاملة علنًا دون إذن
- مراجعة سياسة الاستخدام دوريًا لأنها قابلة للتحديث، والالتزام بعدم اعتراض تشغيل البوابة أو إحداث حمل غير معقول

Details: [`docs/tos/mwan.md`](tos/mwan.md)

### `rufof` — رفوف (rufof.com) — مجمّع فهارس الجهات

فُحص موقع رفوف القانون (rufof.com) بوصفه مجمّع فهارس الجهات، والمكوّن الوحيد الذي يجلب موقعه هو watch_indexes.py (يُشغّله monitor.py ضمن ci.sh الدوري) عبر common.fetch. لا يوجد _data/fetch_profiles/rufof.json ولا docs/fetch/rufof.md ولا مدخل مستقل id=rufof في _data/authorities.json ولا خلاصة في _data/feeds.json. robots.txt على rufof.com يعيد HTTP 200 (2071 بايت) بقاعدة User-Agent: * وAllow: / مع Disallow لمسارات إدارية/حساب/بحث/مستندات، وجميع مسارات الفهارس الخمسة المستخدمة (/التعاميم/الجهات/<الجهة>) مسموحة وفق RFC 9309 وبلا Crawl-delay. لكن صفحة الشروط والأحكام الرسمية (https://rufof.com/الشروط-والأحكام، HTTP 200، آخر تحديث 2026/10/02) تنص صراحةً في البند 6 على أن المستخدم يلتزم بعدم «سحب المحتوى آليًا (Scraping) أو نسخه بالجملة بأي وسيلة، أو إعادة نشره أو بيعه، أو بناء خدمة منافسة عليه، أو استعماله في تدريب نماذج الذكاء الاصطناعي»، والبند 10 يجيز إيقاف الحساب فورًا في حالات السحب الآلي، والبند 7 يحمي ترتيب المحتوى وفهرسته. watch_indexes.py يسحب خمس صفحات فهرس آليًا كل دورة ويخزن مفاتيح/عناوين/روابط مشتقة في _data/watch_state.json وينتج تنبيهات عناوين جديدة، وهذا خرق صريح للبند 6 ينطبق مباشرة لأن rufof هو الموقع المستهدف نفسه (id=rufof). كما أن common.UA متصفح Chrome/122 مزيف، ولا يوجد فحص برمجي لـ robots/Crawl-delay، وcommon.fetch_page يسقط تلقائيًا إلى curl -k عند أخطاء TLS (تحقق TLS الحي ناجح ssl_verify_result=0). لا يعيد المستودع نشر PDF/HTML كامل من rufof؛ يخزن فقط تجزئات ومفاتيح وروابط/عناوين تنبيهات. الحكم noncompliant لوجود منع صريح للحصد الآلي في الشروط مع حصد آلي نشط.

**Required changes:**
- أوقف watch_indexes.py عن جلب rufof.com في monitor.py/ci.sh (أو اجعل --skip-watch افتراضيًا لرفوف) ما لم تحصل على إذن كتابي صريح من رُفوف القانون يسمح بالحصد الآلي، التزامًا بالبند 6 من شروط https://rufof.com/الشروط-والأحكام.
- أزل/احصر خط الأساس والعناوين والروابط المشتقة من رفوف في _data/watch_state.json وdocs/INBOX.md والمخرجات العامة، أو وثّق إذنًا كتابيًا يغطي الفهرسة والنسخ وفق البند 7.
- استبدل common.UA المزيف (Chrome/122) بوكيل وصفي مثل t3meem-archive/1.0 (+URL/contact) وأضف فحص robots.txt وفق RFC 9309 واحترام Crawl-delay برمجيًا قبل أي جلب مستقبلي.
- عطّل insecure_fallback (curl -k) في common.fetch_page أو اجعله صريحًا ومسجلًا لكل مضيف؛ تحقق TLS على rufof.com ناجح حاليًا (ssl_verify_result=0).
- أعد التدقيق عند أي تغيير في شروط رفوف أو robots.txt أو عند الحصول على إذن/ترخيص كتابي.

**Mitigations:**
- الوتيرة الحالية منخفضة (5 طلبات HTML متسلسلة لكل دورة، كاش 900 ثانية، retries=1) ولا توجد إعادة استضافة PDF/HTML كامل من رفوف.
- robots.txt يسمح حاليًا بالمسارات المستخدمة وبلا Crawl-delay، لكن ذلك لا يلغي منع الشروط الصريح للحصد الآلي.
- تجنّب أي تغيير لـ UA إلى بوت ذكاء اصطناعي (ClaudeBot/GPTBot/CCBot/Google-Extended) لأن robots يحظر / لتلك المجموعة.
- الاكتفاء بروابط المصدر الرسمية للجهات (sama/ia/moj/momah/hrsd) وعدم الاعتماد على فهارس رفوف كمصدر وحيد.

Details: [`docs/tos/rufof.md`](tos/rufof.md)

### `saip` — الهيئة السعودية للملكية الفكرية

فُحصت جميع مصادر الهيئة السعودية للملكية الفكرية المستخدمة مباشرة: البروفايل _data/fetch_profiles/saip.json (قسما الأنظمة واللوائح والمركز الإعلامي مع روابط PDF عبر /api/proxy-file)، ومدخل saip في _data/authorities.json، و_data/feeds.json (لا خلاصة)، والسكربتات common.py وinspect_websites.py وverify_site_profile.py وmonitor.py وcoverage_audit.py وprobe_authorities.py، إضافة إلى مكوّن المجمّع bawadir_probe.py لأن saip يظهر في لقطة _data/bawadir_window.json بثلاثة عناصر. robots.txt على saip.gov.sa وwww.saip.gov.sa يعيد HTTP 200 ويسمح بكل المسارات (Allow: / بلا Disallow وبلا Crawl-delay)، لذا لا يوجد مسار محظور. لكن صفحة الشروط والأحكام الرسمية الإنجليزية https://saip.gov.sa/en/terms-conditions (HTTP 200، مربوطة من تذييل النسخة الإنجليزية /en وفي sitemap.xml) تنص صراحة في البند 5(c) على أن المستخدم يوافق على عدم «use automated systems to access the site»، وتقصر البند 4 المحتوى على الاستخدام الشخصي غير التجاري؛ بينما النسخة العربية /ar/terms-conditions تمنع النسخ/الاستنساخ/التحميل/النشر/التوزيع/العرض العلني أو التجاري دون موافقة خطية مسبقة، وتمنع فرض حمل غير معقول، وتشترط الاستخدام الآمن. الجالب الرسمي يعمل آليًا عبر curl بوكيل متصفح Chrome/122 منتحل، ولا يفحص robots/Crawl-delay برمجيًا، ويستدعي endpoint الملفات العام /api/proxy-file والبحث /api/search. لا توجد حاليًا أي عناصر saip مؤرشفة في circulars.json أو manual_items.json ولا إعادة استضافة PDF/HTML، لكن وجود منع صريح للوصول الآلي في الشروط السارية يجعل الاستمرار في الجلب الآلي غير ممتثل. كما أن المجمّع المشترك bawadir ToS §8(b) يمنع الحصد/الزحف الآلي و§8(a) يمنع إعادة النشر؛ وهو مخالفة GLOBAL/SHARED لا تُستخدم لتحديد حكم saip لأنه يملك جالبًا رسميًا مباشرًا. الحكم noncompliant مع تغييرات مطلوبة: إيقاف الجلب الآلي لموقع saip حتى الحصول على إذن كتابي/ترخيص من الهيئة أو تحديث الشروط، واستبدال UA الوصفي، وفرض robots/Crawl-delay، ومنع -k، وعدم إعادة نشر PDF/HTML كاملًا دون إذن.

**Required changes:**
- إيقاف جميع عمليات الجلب الآلي لموقع saip.gov.sa (البروفايل، inspect_websites.py، verify_site_profile.py --live، probe_authorities.py، وأي مهمة monitor/ci تشغّلها) فورًا حتى الحصول على إذن كتابي/ترخيص من الهيئة السعودية للملكية الفكرية (legal@saip.gov.sa) أو تحديث الشروط والأحكام بما يسمح صراحة بالوصول الآلي؛ إلى ذلك الحين يُدار saip كفحص يدوي موثق فقط.
- تحديث _data/fetch_profiles/saip.json (أو تعطيله) ليعكس حالة blocked/manual بسبب منع الشروط الإنجليزية للأنظمة الآلية، وعدم استخدامه في أي طلب شبكي آلي.
- استبدال User-Agent المزيف Chrome/122 في common.py أو في البروفايل بوكيل وصفي مثل t3meem-archive/1.0 (+contact/URL) وعدم انتحال متصفح.
- إضافة فحص robots.txt وفق RFC 9309 (مطابقة UA + longest-match) واحترام Crawl-delay برمجيًا قبل الطلبات في common.fetch_page واستخدامه في inspect_websites.py وverify_site_profile.py وprobe_authorities.py.
- جعل insecure_fallback صريحًا ومسجلًا لكل مضيف أو تعطيله افتراضيًا بدل السقوط الصامت إلى curl -k؛ saip.gov.sa يعمل بشهادة صالحة دون -k.
- عدم إعادة نشر ملفات PDF أو لقطات HTML كاملة من saip.gov.sa علنًا دون موافقة خطية مسبقة؛ الاكتفاء بالبيانات الوصفية/مقتطف قصير مع رابط المصدر الرسمي وإسناد «الهيئة السعودية للملكية الفكرية» وحفظ إشعار حقوق النشر، وعدم الاستخدام التجاري.
- GLOBAL/SHARED (مجمّع bawadir): إيقاف bawadir_probe.py أو الحصول على إذن كتابي من Bawadir قبل أي جلب آلي، والامتناع عن إعادة نشر محتوى bawadir خارج الاستخدام الداخلي، واستبدال UA المزيف وفرض robots/Crawl-delay. هذا بند لمجمّع bawadir المستقل ولا يُستخدم وحده لتحديد حكم saip.

**Mitigations:**
- إبقاء saip ضمن الفحص اليدوي فقط (كما يسجله coverage_audit.py كـ auth:saip) وتعطيل/استثناء saip من inspect_websites.py وverify_site_profile.py --live وprobe_authorities.py إلى حين الإذن الكتابي.
- مراسلة الهيئة عبر legal@saip.gov.sa أو إدارة البوابة لطلب إذن/ترخيص مكتوب للوصول الآلي والأرشفة غير التجارية مع الإسناد، وحفظ الرد ضمن سجل التدقيق.
- إن مُنح إذن: الإبقاء على وتيرة منخفضة (مصدران + صفحات قليلة، كاش 900s، retries=1، timeout 20-35s، معالجة متسلسلة)، وعدم تجاوز CAPTCHA/تسجيل الدخول/WAF، وعدم تنزيل PDF آليًا أثناء الفحص (EXCLUDE_EXT)، واحترام robots/Crawl-delay.
- في أي سند مستقبلي: رابط المصدر الرسمي saip.gov.sa وإسناد الهيئة وحفظ إشعار «جميع الحقوق محفوظة للهيئة السعودية للملكية الفكرية»، وعدم الإيحاء برعاية رسمية، وعدم النشر العلني الكامل أو الاستخدام التجاري.
- اعتبار شروط البيانات المفتوحة غير قابلة للتطبيق على ملفات الأنظمة/الأخبار PDF، ومراجعة /en/terms-conditions و/ar/terms-conditions دوريًا لرصد أي تحديث يضيف أو يرفع قيد الأنظمة الآلية.
- GLOBAL/SHARED: التعامل مع bawadir كمصدر خارجي غير مسموح حاليًا بحصد آلي؛ الاكتفاء بالمراجعة اليدوية أو الحصول على إذن من hello@bawadir.io وتسجيل ذلك في تدقيق bawadir المستقل.

Details: [`docs/tos/saip.md`](tos/saip.md)

### `sama` — البنك المركزي السعودي

فُحصت جميع مسارات موقع rulebook.sama.gov.sa المستخدمة في البروفايل والسكربتات: robots.txt يعيد HTTP 200 بنص «User-agent: * / Disallow: /» (مع Allow: / فقط لمجموعات GoogleBot)، ووكيل common.UA هو متصفح Chrome مزيف لا يطابق GoogleBot، لذا فإن كل مسارات التعاميم المستخدمة (صفحة القائمة /ar/تعاميم-البنك-المركزي، وصفحات /ar/node/<id>، وملفات PDF تحت /sites/default/files/) محظورة وفق RFC 9309 longest-match. البروفايل والسكربتات تجلب هذه المسارات فعليًا دون فحص robots.txt، والحكم noncompliant. إضافة إلى ذلك: شروط موقع البنك المركزي تقيّد النسخ/التحميل وإعادة النشر، والأرشيف يعيد استضافة PDF/HTML كاملين لعنصرين من SAMA (مصدرهما لقطة arbiter) مع رابط المصدر الرسمي؛ كما أن بوادر ورفوف (مجمّعان مشتركان يظهر فيهما SAMA) تمنعان الحصد الآلي صراحةً (GLOBAL/SHARED).

**Required changes:**
- إيقاف جلب rulebook.sama.gov.sa آليًا من جميع المسارات الحالية (القائمة /ar/تعاميم-البنك-المركزي، و/ar/node/<id>، وملفات PDF تحت /sites/default/files/) لأنها محظورة في robots.txt لوكيل common.UA وفق «User-agent: * / Disallow: /»؛ لا يُستأنف الجلب إلا بعد تغيير robots.txt أو الحصول على إذن كتابي صريح من البنك المركزي السعودي.
- إضافة فحص robots.txt برمجيًا (RFC 9309 longest-match) واحترام Disallow/Crawl-delay في common.fetch_page قبل أي طلب، مع إيقاف/تخطي المصادر المحظورة تلقائيًا وتسجيل ذلك في التقارير.
- استبدال User-Agent المتصفح المزيف (common.UA) بمعرّف وصفي مثل «t3meem-archive/1.0 (+رابط/بريد تواصل)» في كل الطلبات، وعدم استخدام ترويسات انتحال متصفح.
- إيقاف bawadir_probe.py وwatch_indexes.py أو الحصول على موافقة خطية من بوادر (hello@bawadir.io) ورفوف تسمح بالحصد الآلي/الاستخدام الداخلي؛ وإزالة الاعتماد على _data/bawadir_window.json و_data/watch_state.json (rufof) في coverage_audit.py/monitor.py لصالح المصادر الرسمية أو السجل اليدوي (GLOBAL/SHARED).
- قبل أي إعادة استضافة/نشر عام لملفات PDF أو لقطات HTML كاملة من SAMA: الاكتفاء بالرابط الرسمي والبيانات الوصفية والإسناد، أو الحصول على موافقة خطية مسبقة وفق بند حقوق النشر في شروط استخدام موقع البنك المركزي (الذي يقيّد النسخ/التحميل بالنطاق الشخصي/المنشأة وبلا كسب تجاري).
- تقييد سقوط TLS -k في common.fetch_page وتوثيقه بدل اعتماده الافتراضي الصامت، مع تفضيل تثبيت السلسلة الوسيطة إن لزم؛ وعدم استخدام -k مع أي مضيف لا يعاني مشكلة شهادة.

**Mitigations:**
- الإبقاء على حجم الطلب منخفضًا عند أي مصدر مسموح مستقبلًا: طلب واحد للقائمة مع كاش 900 ثانية وretries=1، وعدم تتبع 689 رابط node أو تنزيل PDF تلقائيًا.
- إضافة تأخير مهذب بين الطلبات وحد أقصى للصفحات المكتشفة، وعدم تشغيل inspect_websites.py بـ follow>0 على مضيف محظور.
- الإبقاء على رابط المصدر الرسمي (https://rulebook.sama.gov.sa/ar/node/<id>) وإسناد «البنك المركزي السعودي» في كل بطاقة/بيان، وعدم التعديل أو الإيحاء برعاية رسمية.
- الامتناع عن أي استخدام تجاري أو إعادة توزيع للجمهور دون إذن كتابي، ومراجعة العنصرين المؤرشفين sama-circulars-11111/11112 لتقليص النسخ الكاملة إلى رابط/ملخص إن لم يوجد إذن.
- تسجيل فحص SAMA اليدوي في _data/sweep_log.json والاعتماد على القنوات الرسمية المسموحة (مثل أي API/خلاصة رسمية مستقبلية) بدل الزحف إلى مسارات Disallow.
- توثيق سبب أي استثناء TLS (بصمة/سلسلة ناقصة) وعدم استخدام curl -k كافتراضي صامت.

Details: [`docs/tos/sama.md`](tos/sama.md)

### `scega` — الهيئة العامة للمعارض والمؤتمرات

فُحص الموقع الرسمي https://www.scega.gov.sa/ حيًا بتاريخ 2026-12-26: البروفايل _data/fetch_profiles/scega.json (استراتيجية json-api؛ خمسة مصادر fetch_urls: /api/News و/api/News/GetActiveOrHomeShownServicesAsync و/api/file-configuration و/instructions-for-services و/assets/i18n/ar.json)، والإدراج https://www.scega.gov.sa/ في _data/authorities.json، وdocs/fetch/scega.md، والسكربتات common.py وinspect_websites.py وverify_site_profile.py وmonitor.py وcoverage_audit.py وprobe_authorities.py، وملف feeds.json. robots.txt غير مهيأ: يعيد HTTP 200 text/html بحجم 30,743 بايت (قوقعة Angular SPA، Content-Length مضغوط 4,865، آخر تعديل 2026-12-20) لكل الوكلاء (common.UA وcurl/8.0 وt3meem-archive/1.0) ولا يحتوي أي قواعد Allow/Disallow ولا Crawl-delay، و/api/robots.txt يعيد 404؛ لذلك لا يوجد مسار مستخدم محظور في robots وفق RFC 9309. لكن الموقع ينشر شروطًا رسمية صريحة: صفحة /terms-condition تعرض بيانات GET /api/terms-and-conditions/GetActiveTermsAndCondition (HTTP 200 JSON 9,825 بايت، 6 بنود) والبند «حقوق النشر والملكية الفكرية» (11) ينص: «يحظر على مستخدم الموقع نسخ أو حفظ أي جزء من هذا الموقع أو محتوياته في أي موقع آخر أو حفظه في أي نظام إلكتروني عام أو خاص لاستخلاص البيانات دون موافقة خطية مسبقة من الهيئة العامة للمعارض والمؤتمرات»، والبند 11/2 يقصر النسخ/الطباعة/التحميل على الاستعمال الشخصي أو داخل جهة المستخدم مع حفظ إشعارات حقوق النشر؛ كما تنص «سياسة الاستخدام الآمن» (SAFE_USAGE_POLICY في /assets/i18n/ar.json المعروضة في /secure-usage-policy) في 5.3.1 على «يُمنع نسخ أو نقل محتويات الموقع» وفي 5.2.1/ب4 على منع «أي تصرف يضع حملاً غير مناسب أو مفرط على الموقع». هذا منع صريح لاستخلاص البيانات/حفظ المحتوى في نظام إلكتروني دون إذن كتابي مسبق، بينما يقوم inspect_websites.py (ويستدعيه monitor.py) وverify_site_profile.py --live بجلب المصادر الخمسة آليًا وحفظ أجسامها في الكاش المحلي واستخلاص روابط/عناوين منها في كل دورة دون إذن موثق، ويستخدم common.UA وكيل متصفح مزيف Chrome/122 مع أن وكيلًا صادقًا t3meem-archive/1.0 يعمل 200، ولا يوجد فحص برمجي لـ robots/Crawl-delay. الأرشيف الحالي لا يحتوي أي عنصر أو أصل من scega.gov.sa (صفر نتائج في circulars.json/manual_items.json ولا مجلد assets)، فلا توجد إعادة استضافة علنية حالية، لكن البروفايل وdocs/fetch يوجهان إلى حصد الأخبار وتتبّع الصفحات وتنزيل PDF رسمي (منها تقرير 49.9MB) مما يخالف بند حقوق النشر إذا أُعيد نشره. لا توجد مكوّنات مجمّعة (bawadir/arbiter/rufof) لهذه الجهة. الحكم noncompliant لوجود بند شروط صريح يحظر نسخ/حفظ/استخلاص البيانات دون موافقة خطية مسبقة ينطبق على السلوك الآلي القائم، مع وجوب إيقاف الحصد الآلي أو الحصول على إذن كتابي مسبق وإبقاء الأرشيف link-only.

**Required changes:**
- الحصول على موافقة خطية مسبقة من الهيئة العامة للمعارض والمؤتمرات (info@scega.gov.sa) قبل أي حصد/نسخ/حفظ آلي لمحتويات الموقع أو استخلاص بياناتها، تماشيًا مع بند حقوق النشر 11/3 وسياسة الاستخدام الآمن 5.3.1؛ وحتى الحصول عليها يجب إيقاف الجلب الآلي لـ scega (تعطيل/تخطي المصادر الخمسة في inspect_websites.py وverify_site_profile.py --live ومعالجة الإدراج يدويًا link-only أو profile strategy=blocked بلا استخلاص محتوى).
- إبقاء الأرشيف link-only لـ scega: عدم إعادة نشر أو استضافة ملفات PDF (بما فيها التقرير 49.9MB والنماذج) أو لقطات HTML كاملة أو نصوص ar.json/JS مستنسخة أو أعمال مشتقة علنًا أو تجاريًا دون إذن خطي مسبق؛ الاكتفاء بالبيانات الوصفية القصيرة ورابط المصدر الرسمي والإسناد الصريح «الهيئة العامة للمعارض والمتمرات» وعدم استخدام الشعارات/العلامات أو تعديل المحتوى، وعدم اعتبار سياسة البيانات المفتوحة ترخيصًا للأخبار/القواعد/PDF.
- إزالة التوجيهات في البروفايل وdocs/fetch التي تدعو إلى حصد الأخبار وتنزيل الملفات/قراءة ar.json وJS لاستخلاص النصوص دون إذن؛ وتحديث الوصف/الحدود لتسجيل المنع التعاقدي وحالة الموافقة المطلوبة، وإزالة /instruction-details3 من التفاوت التوثيقي أو توحيد القائمة.
- إضافة قراءة robots.txt وتخزينه مؤقتًا وتطبيق RFC 9309 longest-match وCrawl-delay قبل كل طلب في common.fetch_page واستخدامه في inspect_websites.py وverify_site_profile.py وprobe_authorities.py، مع تسجيل أن robots.txt لـ scega يعيد قوقعة SPA (200 text/html) فلا قواعد صالحة، وتخطي أي مسار Disallow مستقبلًا.
- استبدال common.UA المزيف (Chrome/122) بوكيل وصفي صادق مثل t3meem-archive/1.0 (+بريد/رابط تواصل)، وإزالة توصية «User-Agent متصفح عادي» من docs/fetch/scega.md؛ الفحص الحي أثبت أن الوكيل الصادق يعيد 200.
- جعل insecure_fallback/curl -k قرارًا صريحًا اختياريًا مسجلًا لكل مضيف بدل السقوط الصامت عند أخطاء TLS، مع إبقاء التحقق الصارم (www.scega.gov.sa يتحقق حاليًا دون -k) ومراقبة tls_insecure.
- اعتبار واجهات /api/* (News وNews/GetWithPaging وfile-configuration وfileupload/Download وterms-and-conditions وprivacy-policy وغيرها) واجهات تطبيق Angular داخلية غير موثقة بلا شروط API عامة: عدم توسيع الحمولات/الوتيرة أو محاولة تجاوز الحماية، وتجنب POST GetWithPaging وتنزيل PDF غير الضروري، وطلب قناة/إذن رسمي قبل أي حصد موسّع.

**Mitigations:**
- الإبقاء على الوتيرة المنخفضة الحالية إن سُمح بالوصول: كاش 900 ثانية، retries=1، timeout 20–35s، معالجة متسلسلة لكل جهة، وعدم جلب ملف التقرير الكبير 49,876,126 بايت أو ملفات PDF آليًا.
- الاحتفاظ بالتحقق الصارم من TLS (ssl_verify_result=0 دون -k) وعدم تفعيل -k لموقع scega، ومراقبة tls_insecure في inspection_state.
- الإسناد الصريح لـ«الهيئة العامة للمعارض والمؤتمرات» ورابط المصدر الرسمي في أي عرض مستقبلي، وعدم الإيحاء برعاية رسمية أو استخدام تجاري، وعدم استخدام الشعارات/العلامات أو تعديل المحتوى.
- الاكتفاء بالروابط للمصدر الرسمي (link-only) وعدم حفظ نسخ كاملة من الاستجابات/الملفات في الأرشيف العام؛ عند الحصول على إذن كتابي، الالتزام بنطاقه وشروطه وحفظ إشعارات حقوق النشر.
- مراجعة robots.txt والشروط (/terms-condition و/api/terms-and-conditions/GetActiveTermsAndCondition) وسياسة الاستخدام الآمن (/secure-usage-policy) وسياسة البيانات المفتوحة (/data-usage-policy) دوريًا وتسجيل الفحص في _data/sweep_log.json قبل أي توسيع.

Details: [`docs/tos/scega.md`](tos/scega.md)

### `sfda` — الهيئة العامة للغذاء والدواء

فُحصت جميع مسارات sfda.gov.sa المستخدمة في البروفايل والسكربتات: robots.txt يعيد HTTP 200 (66 بايت) بسياسة «User-agent: * / Disallow:» بلا أي Disallow فعلي ولا Crawl-delay، وكل مسارات /ar/circulars و/ar/circulars/<id> و/sites/default/files/...pdf و/ar/rss.xml مسموحة وفق RFC 9309. لكن سياسة الاستخدام الرسمية تمنع صراحةً «نقل أو نسخ أو إنشاء روابط إلكترونية ببوابة الهيئة العامة للغذاء والدواء أو أي من محتوياتها»، وتجعل البوابة «متاحة لاستخدامك الشخصي»، وتشترط «موافقة الهيئة … قبل إنشاء روابط إلكترونية»، والنسخة الإنجليزية من ضوابط الاستخدام تمنع النسخ/التوزيع بدون إذن كتابي مسبق. المشروع يعيد نشر 4 ملفات PDF كاملة (3.79MB) و3 لقطات HTML محفوظة علنًا في assets/ ويربطها من index.html، وهذا تعارض صريح مع منع النسخ/النشر. كما أن البروفايل يزوّر User-Agent (Chrome 126) وcommon.UA (Chrome 122)، ولا يفحص robots/config تأخير برمجيًا، مع سقوط TLS -k تلقائي غير مُفعّل حاليًا للموقع.

**Required changes:**
- إزالة إعادة النشر العامة لمحتوى sfda (4 ملفات PDF و3 لقطات HTML في assets/pdf وassets/html ومدخلاتها في _data/circulars.json/_data/manual_items.json/_data/arbiter_items.json) والاكتفاء بالبيانات الوصفية ورابط المصدر الرسمي، أو الحصول على موافقة كتابية مسبقة من الهيئة العامة للغذاء والدواء قبل النسخ/النشر.
- الحصول على موافقة الهيئة المسبقة قبل إنشاء روابط إلكترونية لبوابتها/محتوياتها كما تشترط سياسة الاستخدام؛ وتوثيق أي إذن كتابي (قناة التواصل 19999@sfda.gov.sa) قبل الإبقاء على الروابط أو الأصول.
- إزالة User-Agent المزوّر من البروفايل (Chrome 126) ومن common.py (Chrome 122) واستخدام معرّف وصفي مثل t3meem-archive/1.0 مع جهة اتصال، وعدم إرسال ترويسات مخصصة لتجاوز WAF.
- إضافة احترام robots.txt وCrawl-delay برمجيًا في common.fetch_page وتأخير مهذب بين صفحات ?page=0..39، وتعطيل/تقييد السقوط التلقائي إلى curl -k (أو تسجيله واشتراط موافقة صريحة).

**Mitigations:**
- الإبقاء على الإسناد الكامل (اسم الهيئة + رابط المصدر الرسمي) على كل عنصر، وتصحيح sfda-ban-mechanism ليشير إلى رابط العقدة بدل صفحة القائمة.
- الحد من الطلبات إلى الحد الأدنى (صفحة القائمة فقط في الفحوص الدورية، كاش 900s، retries=1) وعدم جلب PDF تلقائيًا في inspect_websites.py.
- استعمال UA وصفي وإيقاف الترويسات الانتحالية؛ UA t3meem-archive/1.0 أثبت عمله (HTTP 200 81,297 بايت).
- مراقبة جدار F5/WAF والتراجع مع backoff عند أخطاء الاتصال/الرفض بدل تكرار الطلبات بسرعة.
- إبقاء تصفية محتوى الجهة: إدراج «تعميم/آلية» واستبعاد قرارات الحظر، والامتناع عن أي استخدام تجاري.
- أخذ تدقيق arbiter المستقل بالحسبان لمكوّن المجمّع، ومعالجة مخالفة بوادر المشتركة ضمن تدقيق id=bawadir.

Details: [`docs/tos/sfda.md`](tos/sfda.md)

### `sgs` — هيئة المساحة الجيولوجية السعودية (SGS)

فُحصت مصادر هيئة المساحة الجيولوجية السعودية (sgs) الرسمية والحيّة في 2026-12-26: البروفايل _data/fetch_profiles/sgs.json (استراتيجية blocked بسبب Barracuda WAF)، docs/fetch/sgs.md، الإدراج _data/authorities.json (method=manual، listing=https://sgs.gov.sa/، bawadir_id=sgs)، وسكربتات common.py وinspect_websites.py وverify_site_profile.py وmonitor.py وcoverage_audit.py وprobe_authorities.py، إضافة إلى لقطة بوادر التي تضم regulator=sgs (7 عناصر). لا يوجد مدخل sgs في _data/feeds.json ولا عناصر/ملفات sgs مُعادة الاستضافة في الأرشيف. robots.txt يعيد HTTP 200 (430 بايت) وفيه «Disallow: /*?*page=» ضمن User-agent: * بلا Crawl-delay؛ مسارات الأساس /الاخبار/ و/الإعلانات/ و/ والتفاصيل /الاخبار/<slug>/ وsitemap.xml مسموحة، لكن البروفايل وdocs/fetch/sgs.md يوثّقان ويعتمدون ترقيم الخادم «?page=1..13» للأخبار و«?page=1..5» للإعلانات، وكل هذه الروابط محظورة وفق RFC 9309 longest-match لأن النمط /*?*page= أطول من Allow: /. كما أن «سياسة المحتوى» الرسمية (قسم سياسة الاستخدام الآمن) تمنع زيادة الحمل على الموقع وتقييد الوصول عند الانتهاك، وتنص على عدم نشر أدوات أُنشئت عبر استخراج/تنقيب/تجميع/تحليل بيانات لم يُقصد الكشف عنها، وتؤكد أن جميع المواد ملك للهيئة وحقوقها محفوظة. البروفايل يستخدم ترويسة منتحلة «Mozilla/5.0» وcommon.UA متصفح مزيف Chrome/122 بلا فحص robots/Crawl-delay برمجيًا. لذلك الحكم noncompliant بسبب مسارات الترقيم المحظورة الموصوفة كطريقة الجلب في البروفايل/الدليل (حتى مع كون الجلب الحالي محجوبًا مؤقتًا بـWAF)، مع تغييرات إلزامية بإزالة/منع ?page=، وإصلاح UA، وإضافة فرض robots، وعدم إعادة نشر المحتوى. مخالفة شروط بوادر المبلَّغ عنها هي GLOBAL/SHARED ولا تُستخدم وحدها لتعيين حكم sgs (يوجد بروفايل/فحص رسمي مباشر لـsgs).

**Required changes:**
- إزالة/منع كل جلب للمسارات التي تطابق Disallow: /*?*page= (مثل /الاخبار/?page=1..13 و/الإعلانات/?page=1..5) وتصحيح _data/fetch_profiles/sgs.json وdocs/fetch/sgs.md لعدم وصف الترقيم كطريقة جلب مسموحة؛ الاكتفاء بالصفحة الأولى المسموحة أو طلب إذن كتابي من الهيئة للوصول إلى الصفحات المؤرشفة، ووسم روابط ?page= بأنها robots-disallowed.
- إضافة قراءة robots.txt وتطبيق RFC 9309 (اختيار مجموعة UA، wildcards، longest-match) واحترام Crawl-delay (حاليًا null) برمجيًا في common.fetch_page أو قبل الجلب في inspect_websites.py وverify_site_profile.py وprobe_authorities.py، مع رفض/تسجيل أي مسار Disallowed وعدم تجاوز التحدي WAF/CAPTCHA.
- استبدال ترويسة البروفايل «Mozilla/5.0» وcommon.UA (Chrome/122) بوكيل User-Agent وصفي صادق يذكر t3meem والغرض وجهة اتصال/رابط المشروع، وقبول نتيجة الحجب (blocked_waf) بدل تعليمات تجاوز/تبسيط الترويسة.
- الالتزام بسياسة الاستخدام الآمن وسياسة المحتوى: عدم إثقال الموقع أو إجراء طلبات متكررة/متوازية، عدم استخراج/تنقيب/تجميع/نشر بيانات أو أدوات لم يُقصد الكشف عنها، وعدم إعادة نشر أو استضافة PDF/HTML كامل من sgs.gov.sa علنًا دون إذن كتابي؛ الاكتفاء بالعنوان/المقتطف القصير ورابط المصدر الرسمي والإسناد الصريح للهيئة وعدم التعديل.
- تقصير/تعطيل السقوط الصامت إلى curl -k عبر insecure_fallback=True (أو قصره على مضيفين موثقين بشهادة ناقصة)؛ sgs.gov.sa يتحقق TLS عاديًا (ssl_verify_result=0) ولا يحتاجه.
- GLOBAL/SHARED: إيقاف bawadir_probe.py أو الحصول على إذن كتابي من bawadir.io (hello@bawadir.io) قبل أي زحف آلي وفق البند 8(b)، وحصر لقطة _data/bawadir_window.json والمخرجات المشتقة في الاستخدام الداخلي/إزالتها من المستودع العام وفق 8(a)، وفرض robots/Crawl-delay وUA وصفي.

**Mitigations:**
- استراتيجية sgs الحالية blocked والجلب الآلي محجوب فعليًا بـBarracuda WAF (blocked_waf)، فلا يحدث زحف فعلي لمسارات ?page= المحظورة الآن؛ يجب إبقاء ذلك ومنع أي تنفيذ مستقبلي للترقيم إلى حين إذن/قاعدة robots تسمح.
- المسارات الفعلية التي تلمسها السكربتات حاليًا هي https://sgs.gov.sa/ (listing) فقط في inspect/probe/verify وrobots.txt في التدقيق، وكلها مسموحة في robots.txt ولا يوجد Crawl-delay.
- حجم الطلبات الحالي مهذب: طلب واحد للصفحة الرئيسية لكل دورة مع كاش 900s وretries=1 وtimeout 20-35s، ولا تنزيل PDF/HTML ولا واجهات داخلية ولا تجاوز CAPTCHA أو تسجيل دخول، وTLS متحقق دون -k.
- الأرشيف الحالي لا يحتوي أي عنصر أو أصل مُعاد استضافته لـsgs؛ الإبقاء على الروابط والبيانات الوصفية والإسناد فقط يزيل مخاطر إعادة النشر الحالية.
- تحديث _data/sweep_log.json وdocs/fetch/sgs.md ليعكسا تحذير robots ?page= وسلوك WAF وعدم استخدام UA منتحل، والاعتماد على الفحص اليدوي المؤرخ إلى أن يُمنح إذن رسمي.
- فصل مخالفة بوادر المشتركة (GLOBAL/SHARED) عن حكم sgs الرسمي مع تنفيذ تغييراتها في تدقيق id=bawadir.

Details: [`docs/tos/sgs.md`](tos/sgs.md)

### `ssa` — الهيئة السعودية للفضاء

فُحص بروفايل ssa (الهيئة السعودية للفضاء / وكالة الفضاء السعودية) على المضيف الرسمي ssa.gov.sa مع docs/fetch/ssa.md ومدخل authorities.json و_data/feeds.json (لا خلاصة RSS/Atom) والسكربتات common.py وinspect_websites.py وverify_site_profile.py وmonitor.py وcoverage_audit.py وprobe_authorities.py. robots.txt يعيد HTTP 200 (299 byte، User-agent: * / Allow: /) مع Disallow لـ /umbraco/ و/App_Plugins/ و/bin/ و/api/ و/internalapi/ و/ar/ErrorPage/ و/en/ErrorPage/ وبلا Crawl-delay؛ جميع المسارات المستخدمة (APIGW، صفحة الأنظمة، sitemap، PDF) مسموحة وفق RFC 9309 لأن /api/ لا يطابق /APIGW/ar/api/. لكن شروط الاستخدام الرسمية (العربية والإنجليزية، HTTP 200) تنص صراحةً على حظر «نسخ أو حفظ أو إعادة استخدام أي جزء من هذا الموقع أو محتوياته أو خدماته أو مواده في أي موقع آخر أو في أي نظام إلكتروني عام أو خاص لاستخلاص البيانات أو إعادة نشرها، دون موافقة خطية مسبقة من الوكالة» / «The user is prohibited from copying, storing, or reusing any part of this website, its content, services, or materials on any other website or within any public or private electronic system for data extraction or republication purposes without prior written consent from the Agency». وهذا حظر صريح لاستخلاص البيانات/حفظها آليًا ينطبق على الجالب النشط الذي يجلب واجهات APIGW ويخزّن استجاباتها في الإطار/الكاش؛ كما أن common.UA متصفح Chrome/122 مزيف، وfetch_page يسقط صامتًا إلى curl -k (وهو مستخدم فعليًا لأن سلسلة شهادة ssa ناقصة: curl exit 60/verify code 21)، ولا توجد قراءة برمجية لـ robots/Crawl-delay. الأرشيف الحالي لا يحوي أي عنصر أو أصل من ssa (لا إعادة نشر عامة حاليًا) ولا تظهر ssa في لقطات المجمّعات arbiter/bawadir/rufof، لكن الجلب والاستخلاص الآليين نشطان الآن رغم الحظر الصريح => الحكم noncompliant.

**Required changes:**
- إيقاف الجلب الآلي لموقع ssa.gov.sa فورًا (إيقاف/تعطيل fetch_urls في _data/fetch_profiles/ssa.json، وجلب inspect_websites.py/monitor.py/verify_site_profile.py --live/probe_authorities.py لمصادر ssa، وأي POST إلى APIGW) حتى الحصول على موافقة خطية مسبقة من الهيئة السعودية للفضاء أو رأي قانوني يسمح بالاستخلاص/الأرشفة، التزامًا بالبند الصريح: «يحظر على مستخدم الموقع نسخ أو حفظ أو إعادة استخدام أي جزء من هذا الموقع أو محتوياته أو خدماته أو مواده في أي موقع آخر أو في أي نظام إلكتروني عام أو خاص لاستخلاص البيانات أو إعادة نشرها، دون موافقة خطية مسبقة من الوكالة».
- بعد أي موافقة/إذن، إبقاء ssa link-only/بيانات وصفية فقط: عدم إعادة نشر PDF كامل (مثل ssa-training-programs-guide-ar.pdf) أو لقطات HTML أو وصف الأخبار الكامل علنًا دون إذن، وربط كل عنصر بمصدره الرسمي ssa.gov.sa وإسناد «الهيئة السعودية للفضاء/وكالة الفضاء السعودية» دون تعديل أو إيحاء برعاية، وعدم استخدام تجاري.
- إصلاح تعارض البروفايل مع الأدوات: إما إزالة واجهات POST فقط (GetNews/Search/SpaceGovernance) من fetch_urls إن لم تكن الأدوات تدعم POST، أو تنفيذ هارفيستر مستقل يرسل POST بالحمولات الموثقة فقط بعد الإذن؛ تجنّب 405 المتكررة وعدم طلب مسارات لا يحتاجها الفحص.
- استبدال User-Agent المزيف Chrome/122 في common.py بوكيل وصفي صادق مثل t3meem-archive/1.0 (+رابط/بريد تواصل) — ثبت حيًا أن الموقع يقبل UA الوصفي بـ 200 — وعدم انتحال متصفح أو إرسال ترويسات تضليل.
- إضافة قراءة robots.txt وفق RFC 9309 (مطابقة UA + longest-match، ومعالجة 4xx) وتطبيق Crawl-delay إن وجد قبل كل طلب في common.fetch_page، واستدعاؤها في inspect_websites.py/verify_site_profile.py/probe_authorities.py (robots سسا الحالي بلا Crawl-delay لكن الفحص البرمجي مطلوب للمستقبل).
- جعل insecure_fallback/curl -k قرارًا صريحًا اختياريًا مسجلًا لكل مضيف بدل السقوط الصامت عند أخطاء TLS، مع حل سلسلة شهادة ssa.gov.sa (DigiCert G5) أو توثيق الاستثناء؛ ومراقبة tls_insecure في inspection_state/authority_probe.
- عدم الاعتماد على صفحة «سياسة البيانات المفتوحة» كترخيص لأخبار/إعلانات/تعاميم/PDF الموقع؛ إن استُخدمت مجموعات بيانات مفتوحة (CSV/XLS/JSON/XML) لاحقًا فالالتزام بترخيص البيانات المفتوحة المعلن وبشروط النسبة/عدم التحريف، والتحقق من شروط API/الاستخدام المنشورة قبل أي جلب.
- GLOBAL/SHARED: إيقاف bawadir_probe.py أو الحصول على إذن خطي من bawadir.io لالتزام البند 8(a)-(d) في https://bawadir.io/en/terms (لا يؤثر في حكم ssa لأن ssa غير موجود في لقطة bawadir).

**Mitigations:**
- الإبقاء على حجم الطلبات منخفضًا حاليًا (6 مصادر بروفايل/دورة، verify لقطة واحدة، كاش 900s، retries=1، بلا تنزيل PDF تلقائي في inspect عبر EXCLUDE_EXT) وتقليلها إلى صفر لحين الإذن.
- عدم إضافة أي عنصر ssa إلى الأرشيف أو assets ما لم يوجد إذن كتابي؛ الاكتفاء برابط المصدر الرسمي وإسناد الجهة إن وُجدت موافقة.
- استخدام وكيل وصفي مع جهة اتصال (مقبول حيًا بـ 200) وإيقاف الترويسات الشبيهة بالمتصفح قدر الإمكان.
- توثيق استثناء TLS -k في إعدادات المشروع بدل السقوط الصامت، ومراقبة انتهاء/اكتمال سلسلة شهادة الموقع.
- مراجعة robots.txt والشروط والأحكام وسياسة البيانات المفتوحة دوريًا (الشروط قابلة للتعديل دون إشعار حسب نصها) وتسجيل نتيجة الفحص اليدوي في sweep_log.
- عدم استخدام واجهات APIGW بوتيرة أعلى أو حمولات غير موثقة وعدم محاولة تجاوز WAF/CAPTCHA/تسجيل الدخول، والاعتماد على القنوات الرسمية للاستفسار/طلب الإذن.
- إبقاء تغطية auth:ssa يدوية في coverage_audit.py بلا جلب شبكي حتى معالجة الإذن، وتوثيق أن تذبذب/405 للواجهات POST ليس فشلًا في البيانات.

Details: [`docs/tos/ssa.md`](tos/ssa.md)

### `uqn` — جريدة أم القرى (الجريدة الرسمية)

فُحصت مصادر جريدة أم القرى المستخدمة في البروفايل والسكربتات. robots.txt على www.uqn.gov.sa (وportal يعيد 301 إليه) يعيد 200 ويحظر صراحةً /pdf-download/ و/cdn/*url=uploads/pdf/*.pdf ضمن مجموعة User-agent: *، ومع ذلك يحمّل البروفايل وuqn_issue.py وinspect_websites.py/verify_site_profile.py الرابط /pdf-download/163 مباشرةً (HTTP 200 application/pdf 5,614,982 bytes). كما أن الشروط والأحكام (https://www.uqn.gov.sa/terms-and-conditions) تمنع صراحةً «استخدام عملية آلية لمعالجة، مراقبة، نسخ، استخراج أي صفحات... دون الحصول على الموافقة الخطية المسبقة» وتمنع النسخ/التحميل/إعادة النشر/العرض العام إلا للاستخدامات الشخصية غير التجارية، وسياسة الخصوصية تحظر النسخ/النشر دون إذن خطي. البروفايل يستخدم UA متصفح مزيفًا وcommon.py يسقط إلى TLS غير متحقق (-k). كما يستخدم bawadir_probe.py مجمّع bawadir.io (الذي يمنع الحصد الآلي في البند 8(b)) وفيه 116 عنصرًا مصدرها uqn. لذلك الحكم noncompliant مع تغييرات إلزامية.

**Required changes:**
- إزالة /pdf-download/<id> (و/cdn/?url=uploads/pdf/...) من البروفايل وجميع مسارات الجلب الفعلية (uqn_issue.py، inspect_websites.py، verify_site_profile.py) أو الحصول على موافقة خطية مسبقة من جريدة أم القرى؛ لا يجوز الاستمرار في جلب مسار محظور بـ robots.txt.
- إيقاف أي عملية آلية لمعالجة/مراقبة/نسخ/استخراج صفحات أو بيانات uqn.gov.sa (RSS، /digital، /decisions، فحص HTML) حتى الحصول على موافقة خطية مسبقة من الجريدة وفق «الاستخدام الغير المشروع»، أو إزالة هذا المصدر من الحصة الآلية والاعتماد على مصدر مسموح/اتفاق موقّع.
- إيقاف إعادة الاستضافة العامة الكاملة لملفات PDF/لقطات HTML الخاصة بأعداد أم القرى في assets/pdf/uqn-issue-*.pdf وassets/html/uqn-*.html (المشار إليها في circulars/manual_items) ما لم يوجد إذن خطي؛ في حال الاستمرار بالاكتفاء بالبيانات الوصفية ورابط المصدر الرسمي مع إسناد «جريدة أم القرى» وعدم الاستخدام التجاري.
- إيقاف bawadir_probe.py عن الزحف الآلي لـ bawadir.io (أو إزالة regulator=uqn وعدم الاعتماد على _data/bawadir_window.json لـ uqn) التزاماً بالبند 8(b) و8(a) من شروط bawadir.io.
- استبدال UA المزيف (Mozilla/5.0/Chrome 122) بمعرّف وصفي مثل t3meem-archive/1.0 مع جهة اتصال، وإضافة فحص robots.txt والتزام Crawl-delay/تأخير مهذب في common.fetch_page قبل أي طلب مستقبلي.

**Mitigations:**
- توثيق أن Crawl-delay: 25 خاص بـ Twitterbot فقط (لا ينطبق على UA المشروع) وعدم افتراض عقوبة تأخير غير موجودة لمجموعة *.
- تعطيل السقوط الصامت إلى curl -k (insecure_fallback) لموقع uqn، وتثبيت سلسلة الشهادات بدل تعطيل التحقق.
- الإبقاء على الكاش TTL=900s وretries=1 وطلب متسلسل لكل جهة لتقليل الحمل عند أي إذن مستقبلي، مع حد أقصى لعدد الصفحات.
- الإبقاء على رابط المصدر الرسمي وإسناد الجهة في كل سند وعدم الإيحاء برعاية رسمية أو تعديل المحتوى؛ الامتناع عن أي استخدام تجاري.
- في حال الحصول على إذن خطي من جريدة أم القرى، تسجيل نص الإذن وتاريخه في ملف التدقيق وتحديث هذا البروفايل والحكم.

Details: [`docs/tos/uqn.md`](tos/uqn.md)

### `zatca` — هيئة الزكاة والضريبة والجمارك

فُحصت جميع مسارات موقع zatca.gov.sa المستخدمة في البروفايل (_data/fetch_profiles/zatca.json)، والإدراج في _data/authorities.json، وسكربتات common/inspect_websites/verify_site_profile/monitor/coverage_audit، وخلاصة RSS في _data/feeds.json. robots.txt على zatca.gov.sa يعيد HTTP 200 ويحظر /_layouts/ و/_vti_bin/ و/_catalogs/ بلا Crawl-delay؛ وخلاصة RSS في feeds.json تستخدم المسار https://zatca.gov.sa/_layouts/15/feed.aspx... المحظور صراحةً، وharvest_feeds.py (الذي يستدعيه monitor.py وci.sh تلقائيًا) يجلبه دون فحص robots — مخالفة robots قائمة. كذلك شروط الاستخدام الرسمية (/ar/Pages/Terms.aspx و/en/Pages/Terms.aspx) لا تمنع الحصد الآلي بعبارة صريحة لكنها تحظر اعتراض التشغيل/التحميل غير المعقول، وتقصر الاستفادة على الاستخدام الشخصي وغير الربحي مع الإسناد، وتمنع نسخ/توزيع/عرض المحتوى علنًا دون موافقة خطية مسبقة؛ والمشروع يعيد نشر نسختين HTML كاملتين من الموقع علنًا في assets/html. سُجلت كذلك مخالفة شروط bawadir.io (المادة 8) كمسألة GLOBAL/SHARED لأن لقطة بوادر تضم 18 عنصر zatca، لكن الحكم noncompliant قائم أصلًا على مسار robots المحظور في الموقع الرسمي.

**Required changes:**
- إزالة مدخل zatca_rss من _data/feeds.json أو استبداله بمصدر غير محظور، والتوقف عن أي طلب إلى https://zatca.gov.sa/_layouts/15/feed.aspx... لأن مسار /_layouts/ محظور صراحةً في robots.txt (Disallow: /_layouts/) — يجب تنفيذ ذلك قبل أي تشغيل لـ monitor.py/ci.sh.
- إضافة فحص robots.txt برمجيًا في common.fetch_page (أو طبقة قبل الطلبات) يحترم RFC 9309 ويطبق Disallow وCrawl-delay قبل الجلب، مع تسجيل/تخطي أي مسار محظور بدل جلبه.
- معالجة إعادة الاستضافة العلنية للمحتوى: حذف نسختي assets/html/zatca-topup-tax.html وzatca-1118.html الكاملتين أو تقليصهما إلى بيانات وصفية/مقتطف قصير مع رابط المصدر الرسمي والإسناد، أو الحصول على موافقة خطية مسبقة من هيئة الزكاة والضريبة والجمارك قبل النشر/النسخ العلني وفق بند حقوق الملكية في /ar/Pages/Terms.aspx.
- استبدال User-Agent المزيف («Mozilla/5.0» في البروفايل وChrome/122 في common.UA) بمعرّف وصفي يذكر t3meem والغرض وجهة اتصال، وتقييد/تسجيل سقوط TLS -k بدل تفعيله الصامت.
- توثيق/تقليل الاعتماد على واجهة PortalHandler.ashx غير الموثقة تحت /ar/_LAYOUTS/15/GAZTInternet/ (مثلًا الاكتفاء بصفحات HTML الثابتة أو طلب توضيح/إذن من الهيئة)، والبقاء على معدل منخفض وكاش وعدم تنزيل PDF تلقائيًا.
- GLOBAL/SHARED: إيقاف bawadir_probe.py أو الحصول على إذن خطي من bawadir.io، وعدم نسخ/إعادة توزيع محتوى بوادر خارج الاستخدام الداخلي؛ إزالة الاعتماد على _data/bawadir_window.json في coverage_audit.py إن أمكن.

**Mitigations:**
- الإبقاء على الحجم الحالي المنخفض للطلبات الرسمية (~7 مصادر بروفايل + حتى صفحتين مكتشفتين لكل دورة، كاش 900s، retries=1، بلا تنزيل PDF تلقائي) وعدم توسيع الفهرسة إلى زحف كامل عبر PortalHandler.
- إبقاء الإسناد الرسمي ورابط المصدر في كل عنصر (entity «هيئة الزكاة والضريبة والجمارك» وsource إلى zatca.gov.sa) وعدم تعديل المحتوى أو الإيحاء برعاية رسمية.
- طلب موافقة كتابية من الهيئة قبل أي إعادة نشر علني كامل لأي صفحة/PDF، والامتناع عن أي استخدام تجاري.
- مراقبة robots.txt دوريًا (خصوصًا /_layouts/ و/_catalogs/ و/_vti_bin/) وعدم إضافة مضيف/مسار جديد دون تقييم RFC 9309.
- توثيق سبب أي استثناء TLS مستقبلًا وتفضيل تثبيت سلسلة الشهادة بدل curl -k، مع إبقاء التحقق TLS مفعّلًا لـ zatca (ناجح حاليًا).
- معالجة GLOBAL/SHARED الخاصة ببوادر بشكل منفصل ضمن تدقيق المجمّعات (arbiter/bawadir/rufof) دون تعليق حكم zatca عليها.

Details: [`docs/tos/zatca.md`](tos/zatca.md)

## Conditional — mitigations / changes (73)

### `awqaf` — الهيئة العامة للأوقاف

جميع المسارات النشطة فعليًا على awqaf.gov.sa وdigitalcms.awqaf.gov.sa (JSON:API الرسمي، صفحتا الأنظمة/الأدلة، وروابط PDF) مسموحة في robots.txt بلا Crawl-delay، والشروط والأحكام لا تمنع الزحف أو الوصول الآلي صراحةً لكنها تقيد إعادة إنتاج المحتوى أو استخدامه لأغراض أخرى دون إذن كتابي؛ لا توجد عناصر awqaf مؤرشفة أو معاد نشرها حاليًا. المخاطر قابلة للإدارة: مضيف web.awqaf.gov.sa القديم يعيد robots.txt نصه Disallow: / بينما البروفايل يدرج خلاصته في discovered.feeds والتوثيق يذكر صفحته القديمة (غير مستخدمة في fetch_urls ولا السكربتات)، وcommon.UA متصفح مزيف، ولا يوجد فحص برمجي لـ robots/Crawl-delay. الحكم conditional بشرط عدم جلب web.awqaf.gov.sa وتصحيح UA وإضافة احترام robots والامتناع عن إعادة استضافة PDF/HTML كاملة دون إذن كتابي.

**Required changes:**
- إزالة https://web.awqaf.gov.sa/ar/rss.xml من discovered.feeds (أو وسمه صراحةً بأنه محظور ولا يُجلب) وعدم إضافة أي مسار على web.awqaf.gov.sa إلى fetch_urls أو أي سكربت؛robots هناك «Disallow: /».
- استبدال common.UA المزيف (Chrome/122) بمعرّف وصفي يذكر t3meem والغرض ورابط المشروع/جهة اتصال.
- إضافة قراءة robots.txt وتطبيق RFC 9309 (مطابقة UA + longest-match + wildcards) وCrawl-delay برمجيًا قبل الطلبات في common.fetch_page (أو طبقة مشتركة)، مع تخطي/تسجيل أي مسار Disallowed، واستخدامه في inspect_websites.py وverify_site_profile.py وprobe_authorities.py.
- عدم إعادة نشر أو استضافة PDF كاملة أو لقطات HTML كاملة لمحتوى awqaf علنًا دون إذن كتابي من الهيئة (الشروط: «لا يجوز إعادة انتاجها أو ملكيتها بأي صورة بدون إذن كتابي»)؛ الاكتفاء بالبيانات الوصفية والمقتطفات القصيرة والروابط الرسمية مع الإسناد وعدم التعديل أو الإيحاء برعاية رسمية.
- GLOBAL/SHARED: إيقاف bawadir_probe.py أو الحصول على إذن من bawadir.io، وعدم نسخ/إعادة توزيع محتوى بوادر خارج الاستخدام الداخلي.

**Mitigations:**
- الإبقاء على الحجم الحالي المنخفض (4 مصادر بروفايل فقط لكل دورة/إثبات، كاش 900 ثانية، retries=1، بلا تنزيل PDF تلقائي) وعدم توسيع الزحف.
- الإبقاء على الإسناد الرسمي «الهيئة العامة للأوقاف» ورابط المصدر على awqaf.gov.sa/digitalcms.awqaf.gov.sa في أي عرض، وربط كل عنصر بمصدره الرسمي، وعدم الإيحاء بأن الأرشيف جهة رسمية أو مرخّص.
- الاعتماد على JSON:API الرسمي وصفحات HTML الرسمية المذكورة فقط، وعدم استدعاء واجهات SharePoint _api أو _next/data أو Strapi أو search proxies.
- إبقاء التحقق من TLS مفعّلًا (يعمل دون -k على awqaf.gov.sa وdigitalcms.awqaf.gov.sa) وتقييد أي insecure_fallback مستقبلي بدل السقوط الصامت إلى curl -k.
- مراجعة robots.txt والشروط والأحكام وسياسة البيانات المفتوحة دوريًا (تاريخ التدقيق 2026-12-26) قبل أي تغيير في المسارات أو إضافة مضيف، خصوصًا web.awqaf.gov.sa.
- الامتناع عن أي استخدام تجاري أو تعديل للمحتوى وعدم إعادة نشر PDF/HTML كاملة دون موافقة كتابية؛ الاكتفاء بمقتطفات قصيرة مع رابط المصدر.

Details: [`docs/tos/awqaf.md`](tos/awqaf.md)

### `balady` — منصة بلدي (BALADY)

فُحصت منصة بلدي (balady.gov.sa) ومكوّناتها المباشرة: البروفايل الرسمي (الأنظمة واللوائح + الأخبار + PDFs)، وinspect_websites.py/monitor.py، وverify_site_profile.py، وprobe_authorities.py، وcommon.py، إضافةً إلى مكوّن المجمّع المشترك bawadir_probe.py لأن regulator=balady يظهر في لقطة بوادر (18 عنصرًا). robots.txt يعيد HTTP 200 بسياسة User-agent: * وكل المسارات المستخدمة الرسمية (الصفحات، الترقيم ?page=0..17 و?page=0..11، تفاصيل الأخبار، /sites/default/files/*.pdf، /en/rss.xml، /sitemap.xml) مسموحة وفق RFC 9309 وبلا Crawl-delay. شروط الاستخدام وإخلاء المسؤولية لا يمنعان الحصد الآلي صراحةً، لكن الشروط غامضة/صامتة بشأن إعادة النشر وتذكر «الاستخدام الشخصي» و«جميع الحقوق محفوظة»، وسياسة البيانات المفتوحة تشترط الإسناد وعدم التحريف وتخص البيانات المفتوحة فقط. لا يوجد حاليًا أي سند balady في الأرشيف (0 في circulars/manual/arbiter) فلا توجد إعادة استضافة علنية. الحكم conditional بسبب مخاطر مدارة: User-Agent مزيف (Mozilla/5.0 في البروفايل وChrome 122 في common.UA)، غياب فحص robots/Crawl-delay برمجيًا، سقوط TLS -k التلقائي في common.py رغم تحقق TLS حاليًا، غموض الشروط وحذر حقوق النشر مستقبلًا، إضافةً إلى خرق GLOBAL/SHARED لشروط bawadir.io (البند 8(a)-(b)) من bawadir_probe.py لا يُستخدم وحده لتحديد حكم balady لوجود مكشطة رسمية مباشرة.

**Mitigations:**
- استبدال User-Agent المزيف (ترويسة البروفايل «User-Agent: Mozilla/5.0» وcommon.UA = Chrome/122) بمعرّف وصفي يذكر t3meem والغرض وجهة اتصال، وعدم انتحال متصفح.
- إضافة فحص برمجي لـ robots.txt في common.fetch_page (أو طبقة قبل الطلبات) يطبّق RFC 9309 longest-match وCrawl-delay قبل الجلب، مع تسجيل/تخطي أي مسار محظور ومراقبة robots.txt دوريًا لأي تغيير مستقبلي.
- تقييد insecure_fallback في common.py وتسجيل سبب أي استخدام لـ curl -k لكل مضيف بدل السقوط الصامت؛ والإبقاء على التحقق TLS مفعّلًا لـ balady.gov.sa (ناجح حاليًا ssl_verify_result=0).
- الإبقاء على الحجم المنخفض والكاش (900 ثانية) وretries=1 وعدم تنزيل PDFs آليًا أثناء الفحص، وعدم إضافة SharePoint _api أو _next/data أو Strapi أو search proxies أو محاولات تجاوز WAF/CAPTCHA/login/paywall.
- عند إضافة أي سند balady مستقبلًا: حفظ حقل source الرسمي ورابط الصفحة/PDF الأصلي وإسناد «منصة بلدي (BALADY)/وزارة البلديات والإسكان»، وعدم الإيحاء بأن t3meem جهة رسمية أو أن النشر مصرّح به؛ والاكتفاء بالرابط/مقتطف قصير أو الحصول على إذن كتابي مسبق قبل إعادة استضافة PDF/HTML/أخبار كاملة لأن الشروط تذكر «الاستخدام الشخصي» و«جميع الحقوق محفوظة» وهي صامتة/غامضة بشأن إعادة النشر.
- الالتزام بشروط البيانات المفتوحة عند استخدام أي ملف من /ar/about-balady/open-data أو واجهتها الموثقة: رابط المصدر، عدم التحريف، عدم الاستخدام السياسي/غير النظامي، وعدم الإيحاء بالصفة الرسمية؛ وعدم استخدام واجهة apiservices.balady.gov.sa دون مراجعة شروطها (robots.txt لديها 404 ولا تستخدمها المكشطة حاليًا).
- عدم توسيع الفهرسة إلى زحف شامل لـ rules (18 صفحة) أو news (12 صفحة) أو كل PDFs (~10MB+ لكل ملف) دون حاجة؛ الاكتفاء بالمصادر المعلنة والتحقق الدوري الخفيف.
- GLOBAL/SHARED: إيقاف bawadir_probe.py أو الحصول على إذن خطي من bawadir.io، وعدم نسخ/إعادة توزيع محتوى بوادر خارج الاستخدام الداخلي التزامًا بالبند 8(a)-(c) من شروطه، ومعالجة ذلك في تدقيق المجمّعات المستقل دون تعليق حكم balady عليه.

Details: [`docs/tos/balady.md`](tos/balady.md)

### `bkc` — لجنة الإفلاس (BKC)

فُحصت مواقع لجنة الإفلاس (bankruptcy.gov.sa) المستخدمة في البروفايل والإدراج والسكربتات المشتركة. robots.txt يعيد HTTP 200 وكل المسارات المستخدمة مسموحة وفق RFC 9309 (قاعدة Disallow: /_api/ من الجذر لا تطابق مسارات المواقع الفرعية مثل /ar/KnowledgeCenter/News/_api/)، ولا يوجد Crawl-delay. صفحة الشروط الرسمية /ar/Pages/TermsOfUse.aspx وصفحة الخصوصية متاحتان (HTTP 200)؛ لا يوجد بند يمنع الحصد/الزحف الآلي صراحةً، لكن البند (2) يمنع اعتراض التشغيل أو فرض حمل غير معقول، والبند (10) يسمح بالاستخدام الشخصي وغير الربحي مع الإشارة للمصدر ويمنع النسخ/النسخ/إعادة الطبع/النقل/التوزيع/العرض العلني للجمهور أو للأغراض التجارية دون موافقة خطية مسبقة. الأرشيف الحالي لا يحوي أي عنصر bkc مؤرشفًا ولا يعيد نشر محتواه، لذا لا توجد مخالفة نشطة؛ لكن الإبقاء على واجهات SharePoint REST الداخلية غير الموثقة وواجهة الإعلانات غير الموثقة، وUA متصفح مزيف، وTLS fallback بـ curl -k، وغياب فحص robots/Crawl-delay برمجيًا، وخطر إعادة نشر PublishingPageContent/HTML/PDF مستقبلًا، كلها مخاطر قابلة للإدارة تجعل الحكم conditional. تُسجَّل مخالفة شروط bawadir.io (البند 8(a)(b)) كمسألة GLOBAL/SHARED فقط ولا تحدد حكم bkc لأن له بروفايلًا رسميًا مباشرًا.

**Required changes:**
- قبل أي إعادة نشر علنية لمحتوى bkc (PublishingPageContent أو HTML كامل أو PDF)، الحصول على موافقة خطية مسبقة من لجنة الإفلاس أو الاكتفاء بالبيانات الوصفية والمقتطفات القصيرة ورابط المصدر الرسمي مع الإسناد «لجنة الإفلاس (إيسار)».
- استبدال common.UA المزيف (Chrome/122) بمعرّف وصفي يذكر t3meem والغرض ورابط المشروع/جهة اتصال، أو تعيين User-Agent وصفي في ترويسات البروفايل لطلبات bankruptcy.gov.sa.
- إضافة قراءة robots.txt وتطبيق RFC 9309 (مطابقة UA + longest-match + wildcards) وCrawl-delay برمجيًا قبل الطلبات في common.fetch_page/الطبقة المشتركة، مع رفض المسارات Disallowed وتسجيلها.
- تقييد insecure_fallback أو توثيقه صراحةً لمضيف bankruptcy.gov.sa (سلسلة شهادة ناقصة): لا يُستخدم curl -k لتجاوز WAF أو حجب، ويُفضّل التحقق من السلسلة أو تثبيت CA عند الإمكان.
- توثيق الاعتماد على واجهات SharePoint REST الفرعية وAnnouncementNewDataPagedAPI كواجهات قراءة علنية غير موثقة، وعدم توسيع الترقيم إلى كل صفحات الإعلانات الـ236؛ استخدام $select=Id,Title,ArticleStartDate,Created,FileRef,Summary وتفضيل صفحة الأخبار HTML الرسمية عند الإمكان.
- GLOBAL/SHARED: إيقاف bawadir_probe.py أو الحصول على إذن من bawadir.io، وعدم نسخ/إعادة توزيع محتوى بوادر خارج الاستخدام الداخلي، وعدم استخدامه لتدريب النماذج.

**Mitigations:**
- الإبقاء على الحجم المنخفض الحالي (5 مصادر بروفايل فقط + صفحات HTML قليلة، كاش 900 ثانية، retries=1، بلا تنزيل تلقائي للـ PDF) وعدم ترقيم مئات صفحات الإعلانات.
- الاكتفاء بالبيانات الوصفية/المقتطفات القصيرة والروابط الرسمية في أي عرض لـ bkc، والإشارة الصريحة إلى «لجنة الإفلاس (إيسار)» وربط كل بند بمصدره الرسمي دون تعديل أو إيحاء برعاية.
- الاعتماد على صفحة الأخبار HTML الرسمية وواجهات REST العلنية للقراءة فقط دون أي محاولة تجاوز مصادقة أو CAPTCHA أو WAF، وعدم إرسال ترويسات منتحلة إضافية.
- إبقاء الفحص الدوري للشروط وrobots.txt (آخر تدقيق 2026-12-26) قبل أي تغيير في المسارات أو إضافة مضيف، والتحقق من أن أي تعديل مستقبلي لا يمس البند (10) أو (2).
- معالجة مخالفة بوادر على مستوى المشروع (GLOBAL/SHARED) دون أن تؤثر على حكم bkc الحالي؛ والتحقق يدويًا من أي بند يُراد أرشفته عبر المصدر الرسمي ثم تقييم حقوق إعادة النشر قبل النشر.

Details: [`docs/tos/bkc.md`](tos/bkc.md)

### `boe` — هيئة الخبراء بمجلس الوزراء (BOE)

فُحصت مصادر هيئة الخبراء بمجلس الوزراء (boe) الرسمية عبر www.boe.gov.sa وlaws.boe.gov.sa: البروفايل _data/fetch_profiles/boe.json وdocs/fetch/boe.md، مدخل boe في _data/authorities.json، و_data/feeds.json (لا خلاصة لـ boe)، والسكربتات common.py وinspect_websites.py وverify_site_profile.py وmonitor.py وcoverage_audit.py. robots.txt على www.boe.gov.sa يعيد HTTP 200 (18 bytes) بمجموعة User-agent: * بلا قواعد Disallow/Allow وبلا Crawl-delay؛ وعلى laws.boe.gov.sa يعيد HTTP 200 (808 bytes) بـ User-agent: * وCrawl-delay: 10 وDisallow لمسارات إدارية منها /Identity/ و/search/ و/admin/؛ جميع المسارات المستخدمة (/BoeLaws/Laws/Search، /BoeLaws/Laws/LawDetails/، /BoeLaws/Laws/Viewer/، /Files/Download/?attId=، و/_LAYOUTS/15/BOE/PortalHandler.ashx، وصفحات الأخبار والنشرة) مسموحة وفق RFC 9309 longest-match. شروط الاستخدام الرسمية (عربي/إنجليزي) وسياسة الخصوصية HTTP 200 ولا تمنع الحصد/الزحف الآلي صراحةً ولا تتضمن بندًا خاصًا بحقوق النشر/إعادة النشر أو ترخيص بيانات مفتوحة/API، لكنها تمنع اعتراض التشغيل الصحيح للبوابة وفرض حمل غير معقول أو كبير على البنية التحتية. لا يوجد تجاوز WAF/CAPTCHA/تسجيل دخول، والوتيرة الحالية منخفضة (نحو 4-6 طلبات HTML/JSON لكل دورة، كاش 900 ثانية، retries=1، بلا تنزيل PDF تلقائي)، والأرشيف الحالي لا يحتوي أي عنصر أو ملف boe. الحكم conditional بسبب: عدم احترام Crawl-delay: 10 برمجيًا على laws.boe.gov.sa، واستخدام User-Agent متصفح مزيف/غير وصفي (Mozilla/5.0 في البروفايل وChrome 122 في common.py)، وسقوط TLS غير متحقق (-k) بسبب سلسلة شهادة ناقصة، وغياب فحص robots برمجيًا، وحذر إعادة استضافة PDF/HTML مستقبلًا. كما أن bawadir_probe.py يسحب bawadir.io آليًا بما فيه regulator=boe بينما شروط بوادر 8(b) تمنع scrape/crawl/robot صراحةً — يسجل كخلل GLOBAL/SHARED لا يحدد حكم boe لأن لها بروفايل/كاشفًا رسميًا مباشرًا (ولقطة النافذة الحالية تضم 0 عنصر boe).

**Required changes:**
- GLOBAL/SHARED (لا يغير حكم boe): إيقاف bawadir_probe.py أو إضافة موافقة خطية من hello@bawadir.io والتوقف عن أي زحف آلي لـ bawadir.io (البند 8(b))، وعدم نسخ/إعادة توزيع بيانات بوادر خارج الاستخدام الداخلي (البند 8(a))؛ يُعالج ضمن تدقيق id=bawadir.
- استبدال «User-Agent: Mozilla/5.0» في _data/fetch_profiles/boe.json وcommon.UA (Chrome 122) بوكيل وصفي صادق مثل «t3meem-archive/1.0 (+رابط/بريد تواصل)» يوضح هوية المشروع والغرض.
- إضافة احترام برمجي لـ robots.txt يطبق RFC 9309 longest-match لكل مضيف ويحترم Crawl-delay: 10 قبل أي طلب إلى laws.boe.gov.sa (بما فيه البحث والتفاصيل والعارض وPDF)، مع إيقاف/تسجيل أي طلب محظور.
- تقييد insecure_fallback في common.fetch_page بحيث لا يسقط تلقائيًا إلى curl -k لكل خطأ TLS؛ توثيق استثناء سلسلة *.boe.gov.sa الناقصة (أو تثبيت السلسلة الوسيطة) وعدم استخدام -k كميزة عامة.
- قبل أي أرشفة أو إعادة استضافة علنية لملفات PDF أو لقطات HTML أو نصوص كاملة من laws.boe.gov.sa أو www.boe.gov.sa: الاكتفاء بالرابط الرسمي والبيانات الوصفية والإسناد، أو الحصول على إذن كتابي/مراجعة قانونية؛ الشروط الحالية لا تمنح ترخيص إعادة نشر.
- الإبقاء على استخدام PortalHandler.ashx ضمن الحدود الحالية المنخفضة وعدم توسيعه أو إضافة نقاط SharePoint _api داخلية أو استخراج آلي لصفحات PDF/تفاصيل غير ضرورية دون مراجعة.

**Mitigations:**
- الإبقاء على الوتيرة الحالية المنخفضة: 4 مصادر بروفايل + تتبع حتى صفحتين داخليتين كحد أقصى (~6 طلبات/دورة boe)، كاش 900 ثانية، retries=1، وتايم أوت 20-35 ثانية؛ بلا تنزيل PDF تلقائي (EXCLUDE_EXT).
- إضافة تأخير مهذب صريح (10 ثوانٍ على الأقل) بين طلبات laws.boe.gov.sa والحد من تتبع الروابط عبر نفس المضيف، وعدم تشغيل أكثر من طلب متزامن على laws.
- إبقاء رابط المصدر الرسمي والإسناد الصريح إلى هيئة الخبراء بمجلس الوزراء في أي بطاقة/بيان مستقبلي، وعدم تعديل النصوص أو الإيحاء برعاية رسمية.
- تحديث _data/inspection_state.json بعد تفعيل احترام robots/Crawl-delay للتأكد من جلب مصادر laws الأربعة وظهور tls_insecure بشكل موثق.
- مراجعة دورية لصفحات الشروط والخصوصية وrobots للمضيفين وتسجيل أي تغيير في _data/sweep_log.json؛ وتسجيل boe في التغطية استنادًا إلى الفحص المباشر للموقع الرسمي لا إلى لقطة بوادر.

Details: [`docs/tos/boe.md`](tos/boe.md)

### `bog` — ديوان المظالم

فُحص موقع ديوان المظالم (www.bog.gov.sa، SharePoint) وبروفايله _data/fetch_profiles/bog.json (استراتيجية json-api: واجهة SharePoint REST لمكتبة «الصفحات» + خمس صفحات HTML رسمية + 13 رابطًا موثقًا في discovered.circular_urls منها ملف PDF مجمّع، دون أي تنزيل آلي). robots.txt يعيد HTTP 200 text/plain (126 bytes) ويحظر فقط /_layouts/ و/_vti_bin/ و/_catalogs/ بلا Crawl-delay؛ لا يبدأ أي مسار مستخدم فعليًا بأي بادئة محظورة، لذا كل المسارات مسموحة وفق RFC 9309 longest-match لكل الوكلاء (common.UA وUser-Agent: Mozilla/5.0 في البروفايل والوكيل الوصفي). توجد سياسات رسمية معلنة من التذييل: سياسة الاستخدام وسياسة المحتوى وسياسة البيانات المفتوحة وسياسة الخصوصية واتفاقية مستوى الخدمة وواجهة API للبيانات المفتوحة؛ لا يوجد منع صريح للحصد الآلي/الزحف/البوتات، لكن سياسة الاستخدام تمنع اعتراض التشغيل الصحيح وفرض حمل غير معقول، وسياسة المحتوى تقيّد الاستخدام بالاستخدام الشخصي وتذكر «جميع الحقوق محفوظة» وتمنع التعديل والاستنساخ لأغراض تجارية/الأعمال المشتقة دون موافقة كتابية مسبقة. الأرشيف الحالي لا يحتوي أي عنصر أو أصل لـ bog (0 في circulars.json/manual_items.json ولا أصول bog في assets) والبروفايل link-only، فلا إعادة نشر قائمة الآن. المخاطر القابلة للإدارة: UA مزيف/عام (Mozilla/5.0 وChrome/122)، غياب فحص robots/Crawl-delay برمجيًا، استخدام واجهة SharePoint REST داخلية غير مشمولة بشروط API منشورة، insecure_fallback=True (curl -k) كخطر افتراضي رغم سلامة TLS، وخلل is_blocked_page مع صفحات WAF «Request Rejected» في نقاط غير مستخدمة (RSS/search). كما تسجَّل GLOBAL/SHARED مخالفة bawadir_probe.py لشروط bawadir.io (البند 8) لأن لقطة bawadir_window تضم 48 عنصرًا regulator=bog، لكنها لا تحدد حكم bog لوجود بروفايل رسمي مباشر. الحكم conditional مع الإبقاء link-only وتصحيح UA وإضافة احترام robots وتعطيل -k وتوثيق إذن قبل أي إعادة نشر.

**Required changes:**
- إزالة UA المزيّف/العام: استبدال common.UA (Chrome/122) وترويسة البروفايل User-Agent: Mozilla/5.0 بوكيل وصفي مثل «t3meem-archive/1.0 (+رابط/بريد تواصل)» مع إزالة BROWSER_HEADERS غير الضرورية؛ www.bog.gov.sa يقبل الوكيل الوصفي وcurl عاديًا (HTTP 200).
- إضافة قراءة robots.txt وتطبيق RFC 9309 (مطابقة User-Agent + longest-match) واحترام Crawl-delay برمجيًا قبل الجلب في common.fetch_page وتعيميمها على inspect_websites.py وverify_site_profile.py وprobe_authorities.py؛ robots الحالي يسمح بالمسارات وبلا Crawl-delay لكن يجب عدم الاعتماد على الفحص اليدوي.
- تعطيل/تقييد insecure_fallback (curl -k) لمضيف www.bog.gov.sa لأنه يتحقق بنجاح (ssl_verify_result=0، tls_insecure=false)، ومنع السقوط الصامت إلى -k عالميًا أو جعله قرارًا صريحًا لكل مضيف.
- إبقاء bog link-only/بيانات وصفية: عدم تنزيل أو إعادة استضافة ملف PDF المجمّع (~14.7MB) أو ملفات PDF/HTML snapshots/نصوص كاملة علنًا، وربط كل سند بمصدره الرسمي مع إسناد واضح «ديوان المظالم — www.bog.gov.sa»؛ أي نشر كامل أو تعديل أو استخدام تجاري يتطلب موافقة كتابية مسبقة وفق سياسة المحتوى.
- مراجعة استخدام SharePoint REST _api الداخلي: توثيقه كواجهة عامة غير مصادقة ضمن البروفايل/الوثائق أو الانتقال إلى صفحة HTML الرسمية /MediaCenter/news/Pages/default.aspx عند الحاجة، وعدم إضافة نقاط داخلية/search/RSS محجوبة؛ الاكتفاء بـ$top=100 دون سحب $skip آلي كثيف إلا بعد مراجعة سياسة الحمل.
- إضافة حد معدل/مهلة مهذب لكل مضيف (sleep بين الطلبات، عدم تجاوز 6 مصادر + 2 discovery لكل دورة، إبقاء كاش 900s وretries=1) وتفادي جلب ملفات PDF أو صفحات تفاصيل الأخبار آليًا.
- إصلاح common.is_blocked_page ليكتشف «Request Rejected» وتواقيع WAF المشابهة (244/247/6605 bytes مع HTTP 200) ومنع اعتبارها نجاحًا/حالة صحية (مشكلة مشتركة).
- GLOBAL/SHARED: إيقاف bawadir_probe.py أو الحصول على إذن كتابي من bawadir.io قبل الزحف الآلي، وعدم نسخ/إعادة نشر محتوى bawadir خارج الاستخدام الداخلي وعدم استخدامه لتدريب نماذج AI؛ يُعالج في تدقيق المجمّع ولا يغيّر حكم bog.

**Mitigations:**
- البروفايل link-only فعليًا والأرشيف خالٍ من bog: 0 عناصر في circulars.json/manual_items.json/arbiter_items.json ولا ملفات bog في assets؛ لا إعادة استضافة PDF/HTML/نصوص حالية.
- الوتيرة منخفضة: 6 fetch_urls + حتى رابطي discovery لكل دورة، كاش 900s، retries=1، timeout 20–35s، معالجة متسلسلة لموارد الجهة، ولا تنزيل PDF (EXCLUDE_EXT).
- TLS متحقق عاديًا دون -k (ssl_verify_result=0، tls_insecure=false)، وطلبات GET عامة بلا تجاوز CAPTCHA/login/paywall/WAF أو ترويسات خفية.
- robots.txt الحالي يسمح بكل المسارات المستخدمة وبلا Crawl-delay وفق RFC 9309 longest-match؛ يُعاد فحصه يدويًا دوريًا لحين إضافة الفحص البرمجي.
- سياسة البيانات المفتوحة تسمح بإعادة استخدام البيانات المفتوحة بشروط: عدم التحريف، عدم الاستخدام السياسي/غير المشروع، والإشارة إلى رابط البوابة الرسمي؛ يُطبّق ذلك على أي بيانات مفتوحة مستقبلية.
- عند أي إدراج مستقبلي: إسناد «ديوان المظالم — www.bog.gov.sa»، رابط المصدر الرسمي، عدم التعديل، عدم الإيحاء برعاية رسمية، والاكتفاء بالوصف/الرابط إلى أن يُحسم الإذن.
- مراجعة دورية لصفحات السياسات (safe-use-policy، content-policy، UsageGuide) وrobots.txt وتحديث البروفايل/التوثيق قبل أي توسع في الحصد.

Details: [`docs/tos/bog.md`](tos/bog.md)

### `chambers` — الغرف التجارية (تعاميم منقولة)

فُحصت المصادر الرسمية المستخدمة لجهة chambers على www.chamber.org.sa (قائمة تعاميم غرفة الشرقية HTML مع ترقيم ?page=N، صفحات التعاميم، ملفات PDF تحت /documents/، وsitemap.xml). robots.txt يعيد HTTP 200 (163 bytes) ويحظر فقط /admin/ و/django-admin/ و/search/ و/en/search/ و/api/ ضمن User-agent: *، ووفق RFC 9309 longest-match فإن جميع المسارات المستخدمة مسموحة ولا يوجد Crawl-delay. لا توجد أي واجهة API/Feed مستخدمة (rss.xml و/feed/ يعيدان 404 بحسب البروفايل، وfeeds.json لا يذكر chambers). صفحتا الشروط والأحكام (/policy/) وسياسة الخصوصية (/privacy/) عامتان وخاليتان من أي منع صريح للحصد الآلي أو النسخ/إعادة النشر، لكن تذييل الموقع يحمل «© 2026 غرفة الشرقية. جميع الحقوق محفوظة»، والأرشيف يعيد استضافة نسخة HTML كاملة وPDF كامل لتعميم واحد (assets/html/commerce-chemical-permits.html وassets/pdf/commerce-chemical-permits.pdf) مع حقل source يشير إلى القائمة العامة فقط لا إلى صفحة التعميم/PDF. المخاطر المتبقية إدارية: User-Agent متصفح مزيف في البروفايل وcommon.py، غياب فحص robots/Crawl-delay برمجيًا، سقوط common.py إلى curl -k عند خطأ TLS، حصد 423 صفحة تسلسليًا بلا حد معدل واضح، وإعادة نشر الأصول الكاملة دون إذن صريح. لذلك الحكم conditional مع تغييرات ومخففات موصى بها، ولا يوجد أي خرق robots أو بند تعاقدي صريح.

**Required changes:**
- استبدال User-Agent المزيف في البروفايل وcommon.py بوكيل وصفي مثل t3meem-archive/1.0 (+contact) قبل الطلبات الآلية.
- إضافة فحص برمجي لـ robots.txt واحترام Crawl-delay/تأخير مهذب بين صفحات الترقيم الـ423 وصفحات التعاميم وملفات PDF، مع تحديد سقف معدل واضح.
- تقييد insecure_fallback في common.py بحيث لا يُسمح بـ curl -k إلا باستثناء موثق ومُسجّل، وعدم استخدامه افتراضيًا.
- تحديث حقل source للسند commerce-chemical-permits إلى رابط صفحة التعميم القانوني (canonical) ورابط PDF الرسمي بدل قائمة التعاميم العامة، وإضافة إسناد صريح لغرفة الشرقية/وزارة التجارة.

**Mitigations:**
- الاكتفاء برابط المصدر الرسمي والبيانات الوصفية وإيقاف نشر النسخة الكاملة assets/pdf/commerce-chemical-permits.pdf وassets/html/commerce-chemical-permits.html علنًا، أو رفعها فقط بعد إذن كتابي من غرفة الشرقية؛ أو الإبقاء على الأصل داخليًا مع إشعار «جميع الحقوق محفوظة» ورابط رسمي.
- إبقاء الحصد على صفحات HTML الرسمية فقط وعدم إضافة أي نقاط API داخلية أو تجاوز WAF/TLS/CAPTCHA/تسجيل دخول.
- استخدام الكاش 900 ثانية وretries=1 كما هو، وإضافة sleep قصير بين طلبات الترقيم إذا تم توسيع الحصد إلى 423 صفحة.
- مراجعة دورية لـ robots.txt وأي تحديث لصفحتي /policy/ و/privacy/ وتسجيل نتيجة الفحص في _data/sweep_log.json.

Details: [`docs/tos/chambers.md`](tos/chambers.md)

### `chi` — مجلس الضمان الصحي

جميع المسارات المستخدمة على www.chi.gov.sa (صفحة القرارات والتعاميم وواجهة SharePoint REST وملفات PDF) مسموحة في robots.txt ولا يوجد Crawl-delay، والشروط لا تمنع الحصد الآلي صراحةً لكنها تقيد النسخ/إعادة النشر العلني أو التجاري دون موافقة كتابية مسبقة وتشترط الإسناد. المخاطر الحالية إدارية لا مخالفة قائمة: User-Agent متصفح مزيف، سقوط تلقائي إلى curl -k بسبب سلسلة TLS ناقصة، عدم فحص robots برمجيًا، واعتماد واجهة SharePoint _api غير الموثقة؛ مع عدم وجود إعادة نشر حالية لمحتوى chi.

**Required changes:**
- استبدال User-Agent المزيف («Mozilla/5.0» في البروفايل وChrome/122 في common.UA) بمعرّف وصفي يذكر t3meem والغرض وجهة اتصال.
- إضافة قراءة robots.txt وتطبيق قواعد RFC 9309 وCrawl-delay برمجيًا في common.fetch_page (أو قبل الطلبات) قبل أي توسيع للحصد.
- تقييد سقوط TLS -k: تثبيت سلسلة الشهادة الصحيحة أو إدراج chi في استثناء موثق ومُسجّل فقط بدل التفعيل الصامت العالمي، مع إبقاء التحقق TLS مفعّلًا حيث أمكن.
- قبل أي أرشفة أو إعادة نشر علني لملفات PDF/HTML من chi: الحصول على موافقة خطية مسبقة من المجلس (portal@cchi.gov.sa / info@chi.gov.sa) أو الاكتفاء بالبيانات الوصفية والمقتطفات القصيرة والروابط الرسمية مع الإسناد وعدم التعديل؛ وعدم الاعتماد على واجهة _api غير الموثقة دون توثيق/توضيح من الجهة.
- GLOBAL/SHARED: إيقاف bawadir_probe.py أو الحصول على إذن خطي من bawadir.io، وعدم نسخ/إعادة توزيع محتوى بوادر خارج الاستخدام الداخلي.

**Mitigations:**
- الإبقاء على الحجم الحالي المنخفض (مصدرا البروفايل + حتى صفحتين لكل دورة، كاش 900s، retries=1، بلا تنزيل PDF تلقائي) وعدم توسيع الزحف.
- إبقاء الإسناد الرسمي «مجلس الضمان الصحي» ورابط المصدر في أي عرض، وعدم تعديل المحتوى أو الإيحاء برعاية رسمية أو استخدام تجاري.
- مراقبة robots.txt وشروط الاستخدام دوريًا (آخر تحديث للشروط 04/05/2026) قبل أي تغيير في المسارات أو إضافة مضيف.
- الاعتماد على واجهة REST لأقل عدد من الطلبات أو الاكتفاء بصفحة HTML عند إمكانية استخراج الروابط، وتوثيق الاعتماد على SharePoint _api وطلب توضيح من الجهة.
- معالجة مخالفة bawadir المشتركة ضمن تدقيق المجمّعات دون تعليق حكم chi عليها.

Details: [`docs/tos/chi.md`](tos/chi.md)

### `cst` — هيئة الاتصالات والفضاء والتقنية

فُحصت مصادر هيئة الاتصالات والفضاء والتقنية (cst) على المضيف الرسمي www.cst.gov.sa: البروفايل _data/fetch_profiles/cst.json وdocs/fetch/cst.md، ومدخل cst في _data/authorities.json، وفحص _data/feeds.json (لا خلاصة)، والسكربتات common.py وinspect_websites.py وverify_site_profile.py وmonitor.py وcoverage_audit.py. robots.txt يعيد HTTP 200 (118 bytes) بقاعدة User-agent: * وAllow: / مع Disallow لـ /admin/ و/login/ فقط وبلا Crawl-delay؛ جميع المسارات المستخدمة (listing وصفحتا HTML و/_next/data JSON وواجهات /api/feature العامة الموثقة و/-/media PDF وsitemap.xml) مسموحة وفق RFC 9309. شروط الاستخدام الرسمية (العربية والإنجليزية) لا تمنع الحصد/الزحف الآلي صراحةً، لكنها تمنع اعتراض التشغيل أو تحميل البنية التحتية بحمل غير معقول، وتمنع نسخ/استنساخ/إعادة طبع/تحميل/نشر/توزيع/عرض علني/استخدام تجاري لمحتويات الموقع دون موافقة مسبقة إلا للاقتباس العلمي/البحثي/التوعوي بشرط الإحالة، وتمنع تعديل المحتوى وتقيّد إنشاء الروابط للموقع. الأرشيف الحالي لا يحتوي أي عناصر أو ملفات cst (لا إعادة استضافة PDF/HTML)، والتغطية الحالية يدوية/فحص منخفض الوتيرة بلا تجاوز WAF أو TLS أو CAPTCHA، لكن User-Agent في common.py متصفح Chrome 122 مزيف، ولا يوجد فحص برمجي لـ robots/Crawl-delay، وinsecure_fallback=True عام قد يسقط إلى curl -k رغم أن TLS لـ cst يتحقق طبيعيًا؛ لذلك الحكم conditional مع إمكانية إزالة المخاطر بالوكيل الوصفي وفحص robots وتقييد -k والاكتفاء بالربط والإسناد.

**Mitigations:**
- استبدال common.UA (Chrome/122 المزيف) بوكيل وصفي صادق مثل «t3meem-archive/1.0 (+contact)» وعدم انتحال متصفح أو إضافة ترويسات تخفي الهوية.
- إضافة قراءة وتطبيق robots.txt برمجيًا وفق RFC 9309 (longest-match للمضيف والـ UA الفعلي) وفرض Crawl-delay إن وجد في common.fetch_page قبل الطلب، وتخطي/تسجيل أي مسار Disallowed، ومراقبة تغيّر robots دوريًا (حاليًا Allow: / وبلا Crawl-delay).
- تقييد insecure_fallback في common.py أو قصره على مضيفين موثّقين بسلسلة شهادة ناقصة مع تسجيل سبب أي curl -k؛ www.cst.gov.sa يتحقق TLS بنجاح ولا يحتاج -k.
- الإبقاء على الأرشيف الحالي بلا إعادة استضافة: الاكتفاء بالعنوان/التاريخ/الرابط الرسمي وإسناد «هيئة الاتصالات والفضاء والتقنية» وعدم حفظ أو نشر PDF/HTML كاملة علنًا دون موافقة كتابية مسبقة؛ عند الاقتباس الالتزام بالأغراض العلمية/البحثية/التوعوية مع الإحالة إلى الموقع وعدم تعديل المحتوى.
- مراجعة بند الروابط في شروط الاستخدام قبل نشر روابط مباشرة لموقع الهيئة على صفحات عامة، والاكتفاء بروابط الخدمات في سياق متوافق الأهداف أو طلب إذن مسبق عند الحاجة، مع عدم الإيحاء برعاية أو اعتماد رسمي.
- عند استخدام أي مجموعة بيانات من صفحة البيانات المفتوحة: عدم تحريف البيانات أو مصدرها، الإشارة إلى رابط البوابة الإلكترونية للهيئة، وعدم الاستخدام السياسي أو غير النظامي أو المخالف للأنظمة.
- الإبقاء على الوتيرة المنخفضة والكاش (900 ثانية) وretries=1 وعدم زحف sitemap كامل أو تنزيل PDFs تلقائيًا أثناء الفحص؛ عند استخدام POST APIs العامة مستقبلًا الاقتصار على الحجم الأدنى المطلوب (مثل pageSize=200 لمرة واحدة) وعدم استدعاء أي endpoint غير عام.
- مراقبة تغيّر buildId في /_next/data/<buildId>/... والاعتماد على صفحات HTML الرسمية عند 404 دون توسيع نطاق الجلب.
- لا يوجد إجراء GLOBAL/SHARED خاص بـ cst لأن الجهة (cst/citc) لا تظهر في لقطات bawadir/arbiter/rufof؛ إن أضيفت مستقبلًا تُدقّق المجمّعات المخصصة (arbiter/bawadir/rufof) بشكل مستقل.

Details: [`docs/tos/cst.md`](tos/cst.md)

### `dga` — هيئة الحكومة الرقمية

فُحصت جميع مصادر هيئة الحكومة الرقمية الحية: البروفايل _data/fetch_profiles/dga.json (4 مصادر: regulatory_framework، news، rss.xml، sitemap.xml)، ومدخل dga في _data/authorities.json (https://dga.gov.sa/)، وملفات _data/feeds.json (لا خلاصة dga)، والسكربتات common.py وinspect_websites.py وverify_site_profile.py وmonitor.py وcoverage_audit.py وprobe_authorities.py. robots.txt على dga.gov.sa يعيد HTTP 200 ويسمح بكل المسارات المستخدمة فعليًا بلا Crawl-delay، وwww.dga.gov.sa يحوّل إليه؛ المسار /search/ ممنوع في robots ولا يستخدمه أي سكربت. الشروط الفعلية في تذييل الموقع هي «الشروط والأحكام» /ar/terms_and_conditions (والإنجليزية /en/terms_and_conditions) ولا تمنع الحصد/الزحف/الروبوتات صراحة، لكن بند حقوق الملكية يمنع صراحة النسخ/الاستنساخ/إعادة الطبع/التحميل/النشر/التوزيع/العرض العلني/التعديل/إنشاء أعمال مشتقة للجمهور أو لأغراض تجارية دون موافقة خطية مسبقة. لا توجد حاليًا أي إعادة استضافة لمحتوى dga.gov.sa (صفر عناصر/ملفات في الأرشيف)، والسكربتات لا تنزّل ملفات PDF بل تحلل HTML/RSS/sitemap وتعد الروابط فقط. الحكم conditional بسبب قيود حقوق النشر الصريحة وخطر إعادة النشر المستقبلي للـPDF/HTML، وUA متصفح Chrome/122 مزيف، وغياب فحص robots/Crawl-delay برمجيًا، وسقوط TLS الصامت العام إلى curl -k (لم يُستخدم هنا؛ TLS متحقق). dga غير موجود في لقطات المجمّعات bawadir/arbiter/rufof.

**Required changes:**
- استبدال User-Agent المزيف Chrome/122 في common.py (أو تخصيص UA في بروفايل dga) بوكيل وصفي مثل t3meem-archive/1.0 (+contact/URL) وعدم انتحال متصفح.
- إضافة فحص robots.txt برمجيًا وفق RFC 9309 (مطابقة UA + longest-match، ومعالجة 4xx كافتراضي سماح موثق) واحترام Crawl-delay إن وجد قبل الطلبات في common.fetch_page، واستخدامه في inspect_websites.py وverify_site_profile.py وprobe_authorities.py؛ والامتناع عن أي طلب لمسار /search/ الممنوع.
- جعل insecure_fallback صريحًا ومسجلًا لكل مضيف أو تعطيله افتراضيًا بدل السقوط الصامت إلى curl -k؛ dga.gov.sa يعمل بشهادة صالحة دون -k.
- عدم إعادة نشر PDF/HTML الكامل من dga.gov.sa علنًا أو تعديله أو استخدامه تجاريًا دون موافقة خطية مسبقة من إدارة الهيئة وفق بند حقوق الملكية في الشروط والأحكام؛ الاكتفاء بالبيانات الوصفية/مقتطف قصير عند الحاجة مع رابط المصدر الرسمي وإسناد «هيئة الحكومة الرقمية» وعدم الإطارات (framing) أو الإيحاء برعاية/ارتباط غير مصرح به.
- الاكتفاء بالمسارات العامة المسموحة في robots (regulatory_framework، news، rss.xml، sitemap.xml) وعدم استدعاء /search/ أو واجهات غير موثقة؛ وعدم الاعتماد على صفحة البيانات المفتوحة كترخيص لإعادة نشر الوثائق/الأخبار إلا بعد تأكيد الرخصة من الهيئة.
- مراجعة «الشروط والأحكام» (آخر تحديث 26/11/2026) وسياسة الخصوصية وسياسة الاستخدام الآمن دوريًا لرصد أي تحديث يضيف قيدًا على الحصد الآلي أو إعادة النشر.

**Mitigations:**
- الإبقاء على وتيرة منخفضة: 4 مصادر فقط في البروفايل (regulatory_framework، news، rss.xml، sitemap.xml)، كاش 900 ثانية، retries=1، timeout 20–30 ثانية، ومعالجة متسلسلة لكل جهة؛ تجنب جلب sitemap.xml?page=1 الكبيرة (~723KB) متكررًا؛ وعدم تحميل ملفات PDF آليًا أثناء الفحص (تحليل HTML/RSS/sitemap وعدّ الروابط فقط).
- الاكتفاء في الأرشيف بالبيانات الوصفية ومقتطف قصير عند الحاجة مع رابط المصدر الرسمي وإسناد الهيئة، وعدم إعادة استضافة PDF/HTML الكامل من dga.gov.sa دون موافقة خطية مسبقة، وحفظ إشعار حقوق النشر وعدم التعديل أو الاستخدام التجاري أو الإطارات.
- عدم تجاوز CAPTCHA أو تسجيل الدخول أو WAF أو استخدام endpoints داخلية؛ الاكتفاء بمسارات GET العامة المسموحة والترويسات الافتراضية (Accept-Language/Upgrade-Insecure-Requests) دون ترويسات خفية.
- توثيق أن robots.txt على dga.gov.sa متاح 200 ويسمح بكل المسارات المستخدمة بلا Crawl-delay، ويمنع فقط /search/ و/core/ و/profiles/ وغيرها؛ وعدم استخدام /search/node?keys أو search API الداخلي (/dga-search/suggest) في أي حصد آلي.
- الاعتماد على الشروط العربية المعتمدة كمرجع ومراجعة النص الإنجليزي للمقارنة؛ تفضيل روابط المصدر الرسمية على أي إعادة نشر، وطلب موافقة كتابية من الهيئة إذا تقرر مستقبلًا أرشفة/إعادة توزيع كاملة للوثائق التنظيمية أو الأخبار.

Details: [`docs/tos/dga.md`](tos/dga.md)

### `ecza` — هيئة المدن والمناطق الاقتصادية الخاصة (ECZA)

فُحص موقع هيئة المدن والمناطق الاقتصادية الخاصة (ecza.gov.sa) عبر البروفايل الرسمي والإدراج والسكربتات المشتركة. robots.txt يعيد HTTP 200 (100 بايت) بقاعدة User-agent: * وAllow: / وAllow: /api/media/ وDisallow: /api/ بلا Crawl-delay؛ كل المسارات المستخدمة فعليًا (/ar/regulations، الإعلانات، مركز المعرفة، sitemap.xml، صفحات التفاصيل، وملفات PDF تحت /api/media/) مسموحة وفق RFC 9309 longest-match (Allow: /api/media/ أطول من Disallow: /api/). شروط الاستخدام (HTTP 200، تحديث 20 سبتمبر 2026) لا تمنع الحصد الآلي منعًا مطلقًا؛ البند 3 يحظر «استخدام وسائل آلية لجمع المعلومات من الموقع بصورة تؤثر على تشغيله أو تخالف الأنظمة المعمول بها» فقط، بينما البند 5 يجيز الاستفادة من المحتوى للأغراض الشخصية أو البحثية أو غير التجارية مع الإشارة إلى الهيئة كمصدر، ويمنع استخدام الشعار/الهوية بما يوحي باعتماد رسمي دون موافقة. لا يوجد عنصر ecza مؤرشف أو محتوى معاد نشره في الأرشيف حاليًا. المخاطر القابلة للإدارة: UA متصفح مزيف (Chrome/122) في common.UA، غياب فحص robots/Crawl-delay برمجيًا، وضرورة الالتزام بالإسناد وعدم الإيحاء برعاية عند أي أرشفة مستقبلية. تُسجَّل مخالفة شروط bawadir.io (البند 8(a)(b)) كمسألة GLOBAL/SHARED فقط لأن ECZA تظهر كجهة في إدراج بوادر دون إصدارات داخل النافذة، ولا تحدد حكم ecza لوجود بروفايل رسمي مباشر.

**Required changes:**
- استبدال common.UA المزيّف (Chrome/122) بوكيل وصفي صادق يذكر t3meem والغرض ورابط المشروع، أو تعيين User-Agent وصفي لطلبات ecza.gov.sa، لتفادي مخالفة البند 3 «انتحال صفة شخص أو جهة أخرى أو تقديم بيانات مضللة عن الهوية».
- إضافة فحص robots.txt وفق RFC 9309 (مطابقة الوكيل + longest-match + wildcards) واحترام Crawl-delay برمجيًا في common.fetch_page قبل الطلب، ورفض المسارات المحجوبة تلقائيًا (خاصة أي مسار تحت /api/ غير /api/media/).
- ضمان الإسناد الصريح «هيئة المدن والمناطق الاقتصادية الخاصة (ECZA)» ورابط المصدر الرسمي في أي عرض مستقبلي لمحتوى ecza، والاقتصار على الاستخدام غير التجاري/البحثي وعدم استخدام شعار الهيئة أو الإيحاء باعتماد أو شراكة (البند 5).
- تجنّب إعادة استضافة PDF/HTML كامل لـ ecza علنًا ما لم يتم التحقق من توافق ذلك مع البند 5؛ الاكتفاء حاليًا بالبيانات الوصفية والمقتطفات القصيرة والروابط الرسمية هو المسار الآمن.
- معالجة مخالفة شروط bawadir.io (البند 8(a)(b)(c)) على مستوى المشروع (GLOBAL/SHARED): إيقاف bawadir_probe.py أو الحصول على إذن كتابي من bawadir.io، وعدم إعادة توزيع لقطة بوادر أو استخدامها لتدريب النماذج.

**Mitigations:**
- الإبقاء على الحجم المنخفض الحالي (4 مصادر بروفايل + حتى صفحتين مكتشفتين، كاش 900 ثانية، retries=1، بلا تنزيل تلقائي لـ PDF وبلا ترقيم واسع) لتفادي أي تأثير على تشغيل الموقع (البند 3).
- الإبقاء على تحقق TLS العادي دون -k لمضيف ecza.gov.sa، وعدم إضافة ترويسات منتحلة أو محاولات تجاوز CAPTCHA/WAF/مصادقة.
- الاعتماد على المسارات العامة المعلنة (/ar/regulations، الإعلانات، مركز المعرفة، sitemap.xml) والامتناع عن /api/ غير /api/media/ المذكور صراحةً في robots.txt.
- مراجعة robots.txt والشروط دوريًا (آخر تدقيق 2026-12-26) قبل أي تعديل على البروفايل أو إضافة مضيف/مسار جديد، والتحقق من عدم تغيّر البند 3 أو البند 5.
- الاكتفاء حاليًا بعدم أرشفة/إعادة نشر أي محتوى ecza (0 عنصر مؤرشف) وعدم إضافة عنصر إلا بعد التحقق من حقوق إعادة النشر والإسناد المطلوب.

Details: [`docs/tos/ecza.md`](tos/ecza.md)

### `edaa` — مركز إيداع الأوراق المالية وتداول السعودية

الموقع الرسمي https://www.saudiexchange.sa/ محجوب بالكامل من بيئة الفحص عبر Akamai WAF (HTTP 403 Access Denied) لكل المسارات والمضيفات، بما فيها robots.txt وصفحات الشروط؛ لذلك لا يمكن تقييم Disallow/Crawl-delay حيًا ولا يوجد أي مسار محظور مثبت. الشروط الرسمية (الإخطار القانوني) تنص صراحةً على منع نسخ/حفظ أي جزء من الموقع في موقع آخر أو نظام استرجاع إلكتروني عام/خاص أو لاستخلاص البيانات دون موافقة خطية مسبقة، لكن الأرشيف لا يعيد استضافة محتوى تداول حاليًا والبروفايل استراتيجيته blocked ولا يوجد سكربت زحف ناجح. الحكم conditional: المخاطر (شروط حقوق نشر صريحة، robots غير قابل للتحقق، UA متصفح مزيف، غياب فحص robots برمجيًا، fallback TLS -k) قائمة لكنها مُدارة بعدم تجاوز الحجب وعدم إعادة النشر؛ يلزم تحقق يدوي من شبكة غير محجوبة قبل أي تشغيل مستقبلي.

**Required changes:**
- إبقاء استراتيجية edaa = blocked وعدم محاولة تجاوز حجب Akamai (لا تغيير IP/شبكة/ترويسات خفية/curl -k) للحصول على robots.txt أو الصفحات؛ توثيق أن الوصول مرفوض 403.
- عند توفر شبكة غير محجوبة أو إذن كتابي من تداول السعودية: جلب https://www.saudiexchange.sa/robots.txt أولًا وتقييم كل مسار وفق RFC 9309 واحترام أي Disallow/Crawl-delay قبل أي جلب آلي، وتحديث البروفايل فقط بعد التحقق.
- الحصول على موافقة كتابية مسبقة من تداول السعودية قبل أي زحف آلي أو أرشفة/إعادة نشر لمحتوى الموقع، لأن الإخطار القانوني يحظر نسخ أو حفظ أي جزء من الموقع أو محتواه في موقع آخر أو نظام استرجاع إلكتروني أو لاستخلاص البيانات بدون موافقة خطية مسبقة.
- استبدال User-Agent المزيف (Chrome/122) في common.UA وترويسات البروفايل بوكيل وصفي مثل t3meem-archive/1.0 (+contact/URL)، وإضافة فحص robots/Crawl-delay برمجيًا في common.fetch_page، وتوثيق/تقييد أي سقوط TLS -k بدل تفعيله الصامت.
- عدم إعادة استضافة أي PDF أو HTML من www.saudiexchange.sa علنًا دون إذن؛ الاكتفاء ببيانات وصفية/مقتطف قصير مع رابط المصدر والإسناد، وتوضيح أن لقطة ia-reinsurance-cession مصدرها أرقام لا تداول.

**Mitigations:**
- الاكتفاء حاليًا بالاستراتيجية blocked والإدراج الرسمي دون أي جلب ناجح أو محاولة تجاوز؛ الوتيرة منخفضة (كاش 900s، retries=1، مصدر واحد، بلا PDF).
- الاحتفاظ بالإسناد الرسمي «مركز إيداع الأوراق المالية وتداول السعودية» ورابط المصدر في كل عنصر، وعدم إعادة استضافة محتوى تداول.
- مراقبة توفر robots.txt والشروط دوريًا من مصدر شبكة غير محجوب أو عبر الجهة الرسمية، وإضافة أي نتيجة إلى هذا الملف قبل تغيير البروفايل.
- عدم إضافة مسارات /api أو _api أو SharePoint _api أو _next/data غير موثقة لأي مستقبل؛ والاكتفاء بالمسارات العلنية المعلنة عند الحصول على إذن.
- تقييد سقوط TLS -k وتفضيل التحقق الطبيعي (TLS هنا سليم؛ الفشل 403 من WAF وليس شهادة).

Details: [`docs/tos/edaa.md`](tos/edaa.md)

### `expro` — هيئة كفاءة الإنفاق والمشروعات الحكومية (EXPRO)

فُحص بروفايل expro.json وdocs/fetch/expro.md ومدخل authorities.json (manual) والسكربتات المشتركة. المضيف الحي الوحيد هو expro.gov.sa؛ robots.txt يعيد HTTP 200 «User-agent: * / Allow: /» بلا Crawl-delay وكل مسارات البروفايل (مركز المعرفة، المجلدات، الأخبار، sitemap، و/api/uploads PDF) مسموحة وفق RFC 9309. صفحة الشروط والأحكام متاحة حيًا (HTTP 200) ولا تمنع الزحف/البوتات صراحةً، لكنها تقصر النسخ والتحميل على الاستخدام الشخصي ونسخة مطبوعة واحدة/مقتطفات وتمنع الاستخدام التجاري دون ترخيص وتشترط الاعتراف بالحقوق وعدم التعديل؛ وسياسة الخصوصية للبيانات الشخصية فقط؛ والبيانات المفتوحة تسمح بإعادة الاستخدام مع مراعاة الترخيص/النسبة. الأرشيف الحالي لا يحتوي أي عنصر من expro.gov.sa ولا إعادة استضافة PDF/HTML. الحكم conditional بسبب UA متصفح Chrome/122 مزيف في common.py، وعدم فرض robots/Crawl-delay برمجيًا، وfallback إلى curl -k، ومخاطر حقوق النشر إن أُعيد نشر PDFs أو المحتوى مستقبلًا. لا مسار robots محظور مستخدم ولا منع صريح للوصول الآلي، لذا لا يصح noncompliant.

**Required changes:**
- استبدال common.UA المزيف (Chrome/122) وترويسات محاكاة المتصفح بوكيل وصفي مثل t3meem-archive/1.0 (+contact/URL)؛ الموقع لا يتطلب انتحال متصفح.
- إضافة فحص robots.txt وفق RFC 9309 (مطابقة User-agent + longest-match) واحترام Crawl-delay برمجيًا قبل الطلبات في common.fetch_page وinspect_websites.py وverify_site_profile.py.
- تعطيل/تقييد insecure_fallback (curl -k) لمضيف expro.gov.sa لأن TLS يتحقق بنجاح، ومنع السقوط الصامت إلى اتصال غير متحقق.
- عدم إعادة استضافة ملفات PDF كاملة أو لقطات HTML من expro.gov.sa علنًا دون إذن كتابي؛ الاكتفاء بالبيانات الوصفية والروابط الرسمية مع إسناد صريح للهيئة ومراعاة شرط الاستخدام الشخصي ومنع الاستخدام التجاري.
- إضافة حد وتيرة/تأخير بين الطلبات عند تتبع صفحات الكتب/المجلدات وتنزيل المرفقات (مثلاً طلب واحد متسلسل لكل مضيف) وتجنب أي استدعاء لـknowledge-api-prd.expro.gov.sa غير القابل للحل.

**Mitigations:**
- الإبقاء على الطلبات المحدودة الحالية (5 fetch_urls في البروفايل) مع كاش 900s وretries=1 وtimeout 20–25s وعدم تشغيل تنزيل جماعي للمرفقات.
- الاحتفاظ برابط المصدر الرسمي https://expro.gov.sa/... وإسناد «هيئة كفاءة الإنفاق والمشروعات الحكومية (EXPRO)» في أي عنصر مستقبلي وعدم الإيحاء برعاية أو استخدام تجاري.
- قراءة الشروط والأحكام دوريًا (https://expro.gov.sa/terms-conditions) وسياسة الخصوصية والبيانات المفتوحة وتحديث البروفايل عند أي تغيير أو صدور سياسة وصول آلي.
- عدم استخدام endpoints داخلية مثل knowledge-api-prd.expro.gov.sa أو أي مسار يتطلب تجاوز WAF/CAPTCHA أو تسجيل دخول.

Details: [`docs/tos/expro.md`](tos/expro.md)

### `gac` — الهيئة العامة للمنافسة

فُحصت جميع مصادر الهيئة العامة للمنافسة المستخدمة: البروفايل _data/fetch_profiles/gac.json (سبع صفحات أقسام SSR وروابط تفاصيل وملفات PDF)، الإدراج https://gac.gov.sa/ في _data/authorities.json، وفحوص _data/authority_probe.json و_data/inspection_state.json و_data/coverage.json، والسكربتات common.py وinspect_websites.py وverify_site_profile.py وmonitor.py وcoverage_audit.py وprobe_authorities.py. robots.txt على gac.gov.sa وgacbep.gac.gov.sa يعيد HTTP 200 (203 bytes) ويسمح بالمسارات النشطة كافةً (Allow: / مع Disallow لقواعد login/userProfile/forgotPassword/preview/search و/api/) ولا يوجد Crawl-delay؛ الواجهة /api/ موثقة كبديل تقني فقط وليست في fetch_urls ولا يجلبها أي سكربت. سياسة حقوق الملكية والنشر الرسمية تمنع منعًا باتًا نسخ أو إعادة إنتاج أو تعديل أو توزيع أو نشر أو نقل أو إنشاء أعمال مشتقة من أي جزء من المحتوى بأي وسيلة، تجاريًا أو غير تجاري، دون إذن كتابي مسبق، والأرشيف لا يحوي حاليًا أي عنصر أو PDF من gac.gov.sa فلا توجد إعادة استضافة علنية قائمة؛ لكن المخاطر قائمة من UA متصفح مزيف، وسقوط TLS تلقائي إلى curl -k، وغياب فحص robots/Crawl-delay برمجيًا، وقوة بند حقوق الملكية لأي إرشفة مستقبلية.

**Required changes:**
- الإبقاء على واجهات /api/ على gacbep.gac.gov.sa غير مستخدمة (هي محظورة بـ Disallow: /api/)؛ إزالة/تعديل أمر curl في docs/fetch/gac.md أو وسمه صراحةً كمسار محظور لا يجوز استدعاؤه، وتأكيد عدم إضافته إلى fetch_urls.
- إضافة فحص robots.txt برمجيًا وفق RFC 9309 (مطابقة UA + longest-match + دعم wildcards) قبل الطلبات في common.fetch_page، وتخطي/تسجيل أي مسار محظور، واحترام Crawl-delay إن وجد، واستخدامه في inspect_websites.py وverify_site_profile.py وprobe_authorities.py.
- استبدال User-Agent المزيف Chrome/122 في common.py بوكيل وصفي مثل t3meem-archive/1.0 (+contact/URL) بدل انتحال متصفح.
- جعل insecure_fallback صريحًا ومسجلًا لكل مضيف (أو إصلاح سلسلة شهادة gac.gov.sa/gacbep) بدل السقوط التلقائي الصامت إلى curl -k.
- عدم نشر أو إعادة استضافة ملفات PDF أو صفحات HTML كاملة من gac.gov.sa/gacbep.gac.gov.sa علنًا دون الحصول على إذن كتابي مسبق من الهيئة العامة للمنافسة؛ الاكتفاء بالبيانات الوصفية/مقتطف قصير مع رابط المصدر الرسمي والإسناد، أو الحصول على إذن كتابي مسبق قبل أي أرشفة كاملة.

**Mitigations:**
- إبقاء الحصد على المسارات المسموحة فقط (الصفحات السبع وsitemap والتفاصيل) والوتيرة منخفضة: كاش 900s، retries=1، timeout 20-35s، معالجة متسلسلة لمصادر الجهة، وعدم تنزيل PDF آليًا (EXCLUDE_EXT).
- عدم تفعيل واجهة /api/ المحظورة وعدم استخدام ترويسات Origin/Referer لمحاكاة الموقع، وعدم تجاوز CAPTCHA/تسجيل الدخول/WAF/paywall.
- إسناد الهيئة العامة للمنافسة ورابط المصدر الرسمي في أي سند أو تقرير مستقبلي، والامتناع عن الإيحاء برعاية رسمية أو الاستخدام التجاري، وعدم اعتبار صفحة البيانات المفتوحة ترخيصًا للأخبار/القرارات.
- توثيق أن الأرشيف الحالي لا يحوي عناصر أو ملفات من gac.gov.sa/gacbep.gac.gov.sa وأن أي إضافة مستقبلية تخضع لمراجعة بند حقوق الملكية قبل النشر العلني.

Details: [`docs/tos/gac.md`](tos/gac.md)

### `gaca` — الهيئة العامة للطيران المدني

جميع المسارات المستخدمة على gaca.gov.sa (صفحة التعاميم الرسمية، الإعلانات الهامة، صفحات التفاصيل، وملفات PDF تحت /-/media/Files/PDF/) مسموحة في robots.txt وفق RFC 9309 ولا يوجد Crawl-delay. لا توجد صفحة شروط استخدام مستقلة (/terms و/terms-of-use و/disclaimer و/copyright و/ar/terms تعيد soft 404 بعنوان 404 مع HTTP 200)، لكن سياسة الاستخدام الآمن وسياسة الخصوصية وسياسة استخدام البيانات المفتوحة متاحة وتفرض عدم تعطيل/الإضرار بأداء الموقع، وعدم انتحال الهوية، وعدم تعديل المحتوى دون إذن خطي مسبق، مع إعلان التذييل «جميع الحقوق محفوظة للهيئة العامة للطيران المدني ©». لا يوجد منع صريح للحصد الآلي، ولا يوجد حاليًا أي محتوى gaca مُعاد نشره في الأرشيف (لا عناصر في circulars.json/manual_items.json ولا ملفات في assets). المخاطر الحالية إدارية وقابلة للمعالجة: User-Agent متصفح Chrome/122 مزيف، سقوط تلقائي صامت إلى curl -k بسبب سلسلة TLS ناقصة (tls_insecure=true)، غياب فحص robots/Crawl-delay برمجيًا، وغياب رخصة إعادة نشر صريحة. كما يُسجَّل خرق GLOBAL/SHARED لشروط bawadir.io البند 8(a)(b)(c) في مكوّن bawadir لأن gaca يظهر في لقطته (25 عنصر Press Release)، لكنه لا يحدد حكم gaca لأن للجهة بروفايل رسمي مباشر.

**Required changes:**
- استبدال User-Agent المزيف للبروفايل/common.UA بوكيل وصفي صادق مثل t3meem-archive/1.0 (+contact) يذكر الغرض وجهة الاتصال، وعدم إرسال ترويسات تضليل متصفح.
- إضافة قراءة robots.txt وتطبيق قواعد RFC 9309 وCrawl-delay برمجيًا في common.fetch_page (أو قبل كل طلب) لكل مضيف ومسار، بدل الاعتماد على المصادفة.
- تقييد insecure_fallback/curl -k: تثبيت السلسلة الصحيحة للشهادة حيث أمكن، أو حصر الاستثناء في gaca.gov.sa بإقرار وتوثيق وتسجيل صريح بدل تفعيله الصامت عالميًا.
- الإبقاء على gaca link-only (روابط صفحة التفاصيل الرسمية/PDF الرسمي + بيانات وصفية وإسناد الجهة) وعدم إعادة نشر ملفات PDF أو لقطات HTML كاملة علنًا دون إذن خطي مسبق من الهيئة العامة للطيران المدني، وعدم تعديل المحتوى.
- إضافة حد معدل/مهلة مهذبة لكل مضيف (مع الإبقاء على الكاش 900 ثانية وretries=1) وعدم زيادة خيوط الفحص أو استخدام واجهتي GetSubCategories/GetCategoryItems دون حاجة.
- GLOBAL/SHARED: إيقاف bawadir_probe.py أو الحصول على إذن خطي مسبق من bawadir.io، وعدم نسخ/إعادة توزيع محتوى bawadir خارج الاستخدام الداخلي وعدم استخدامه لتدريب نماذج AI.

**Mitigations:**
- الإبقاء على الحجم الحالي المنخفض (مصدرا البروفايل + حتى صفحتين مكتشفتين لكل دورة، كاش 900 ثانية، retries=1، بلا تنزيل PDF تلقائيًا) وعدم توسيع الزحف.
- الاكتفاء بطلب GET واحد لصفحة Category=Circulars (~860KB) وعدم استدعاء POST GetCategoryItems أو أي API غير موثق؛ واستخدام window.lawsData المضمّن في الصفحة العامة.
- إبقاء الإسناد الصريح «الهيئة العامة للطيران المدني» ورابط المصدر الرسمي (صفحة التفاصيل وFileUrl) في أي عرض أو فهرس، وعدم الإيحاء برعاية رسمية أو استخدام تجاري.
- مراقبة robots.txt وسياسات gaca دوريًا (robots معلن تحديثه 2026-11-12؛ سياسة الخصوصية آخر تحديث 14/7/1446هـ) وتسجيل نتيجة الفحص في _data/sweep_log.json قبل أي توسيع للمسارات أو إضافة مضيف.
- إذا استُخدمت بيانات مفتوحة من gaca لاحقًا، الالتزام بشروط /open-data-policy: عدم التحريف أو التعديل، عدم الاستخدام لأغراض سياسية أو غير مشروعة، والإسناد مع رابط الموقع.
- معالجة مخالفة bawadir المشتركة ضمن تدقيق المجمّعات المخصص (bawadir) دون تعليق حكم gaca عليها.

Details: [`docs/tos/gaca.md`](tos/gaca.md)

### `gae` — الهيئة العامة للترفيه

فُحص موقع الهيئة العامة للترفيه (gea.gov.sa → www.gea.gov.sa) عبر بروفايل gae.json، ومدخل authorities.json، وdocs/fetch/gae.md، والسكربتات المشتركة common.py وinspect_websites.py وverify_site_profile.py وmonitor.py وcoverage_audit.py وprobe_authorities.py. robots.txt على www.gea.gov.sa يعيد HTTP 200 برسالة User-agent: * / Allow: / وSitemap فقط (كل Disallow معلّقة) بلا Crawl-delay؛ وفق RFC 9309 فإن جميع المسارات المستخدمة (regulations/news/sitemap/api/News/GetNews/media/*.pdf و/gea.gov.sa/) مسموحة، وTLS صالح دون -k (ssl_verify_result=0). لكن الموقع خلف Cloudflare WAF يرد 403 «تعذر الوصول إلى الصفحة» لكل UA متصفح/curl، والبروفايل يتجاوزه بترويسة User-Agent منتحلة لـ Googlebot لكل fetch_urls بما فيها PDF وواجهة الأخبار؛ كما لا يوجد فحص robots/Crawl-delay برمجيًا. شروط الاستخدام الرسمية (القسم 9 حقوق الملكية) تقصر الاستفادة على الاستخدام الشخصي غير الربحي وتمنع صراحةً البيع/الترخيص/التعديل/النسخ/الطباعة/التحميل/الإعلان/التوزيع/العرض العام/الأعمال المشتقة للجمهور أو للأغراض التجارية دون موافقة خطية مسبقة، وتمنع القسم 2 «استخدام أية وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح للبوابة». الأرشيف حاليًا لا يحوي أي عنصر أو ملف من gae (link-only/بيانات وصفية فقط في البروفايل)، فلا توجد إعادة استضافة علنية قائمة الآن؛ الحكم conditional بشرط إزالة انتحال Googlebot، وإضافة تطبيق robots، والإبقاء link-only وعدم إعادة نشر PDF/HTML/نصوص علنًا دون إذن كتابي مسبق.

**Required changes:**
- إزالة ترويسة User-Agent المنتحلة «Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)» من fetch_urls في البروفايل، واستبدال common.UA المزيف (Chrome/122) بوكيل وصفي صادق مثل «t3meem-archive/1.0 (+contact/URL)» يوضح الغرض وجهة الاتصال؛ وعدم انتحال Googlebot أو أي متصفح لتجاوز Cloudflare WAF. إن رفض WAF الوكيل الصادق فيجب طلب إذن/قناة رسمية من الهيئة أو الاكتفاء بالروابط الرسمية دون تخفي.
- إضافة قراءة robots.txt وتطبيق RFC 9309 longest-match وCrawl-delay برمجيًا قبل كل طلب في common.fetch_page (ولكل مضيف)، واستخدامه في inspect_websites.py وverify_site_profile.py وprobe_authorities.py، مع تسجيل حالة عدم إمكانية قراءة robots بسبب WAF بدل تجاهلها.
- الإبقاء على gae link-only: عدم تنزيل أو إعادة نشر ملفات PDF أو لقطات HTML كاملة أو نصوص مستنسخة أو أعمال مشتقة علنًا دون الحصول على موافقة خطية مسبقة من الهيئة العامة للترفيه وفق القسم 9؛ الاكتفاء بالبيانات الوصفية/مقتطف قصير مع رابط المصدر الرسمي وإسناد الهيئة وعدم تعديل المحتوى أو الإيحاء برعاية رسمية.
- عدم استخدام واجهة POST /api/News/GetNews أو روابط PDF آليًا بكثافة دون مراجعة؛ إن استُخدمت واجهة الأخبار الرسمية مستقبلاً فيجب احترام robots (مسموحة حاليًا) والوتيرة المنخفضة والكاش وعدم إعادة نشر content كاملاً، وتفضيل الصفحات HTML المعلنة إن كانت كافية.
- جعل insecure_fallback صريحًا ومسجلًا لكل مضيف بدل السقوط الصامت إلى curl -k (لم يُفعّل لـ gae حالياً لكن TLS سليم دون -k)، وإضافة حد معدل/مهلة مهذبة لكل مضيف وعدم توسيع الزحف أو زيادة threads/طلبات gae.

**Mitigations:**
- الإبقاء على الحجم الحالي المنخفض: 3 مصادر بروفايل + حتى صفحتين مكتشفتين، كاش TTL=900 ثانية، retries=1، timeout 20-35s، معالجة مصادر الجهة تسلسليًا، وEXCLUDE_EXT يمنع تنزيل PDF تلقائيًا.
- الحفاظ على التحقق الصارم من TLS بدون -k (ssl_verify_result=0؛ tls_insecure=false في inspection_state/authority_probe) وعدم تفعيل insecure_fallback لـ gae.
- توثيق أن الأرشيف لا يحوي أي عنصر أو أصل من gea.gov.sa/www.gea.gov.sa حاليًا، ومراجعة بند حقوق الملكية قبل أي إضافة مستقبلية؛ أي أرشفة كاملة تتطلب موافقة كتابية مسبقة.
- إبراز إسناد «الهيئة العامة للترفيه (GEA)» ورابط المصدر الرسمي (صفحة/PDF) في أي عرض مستقبلي، وعدم الإيحاء برعاية رسمية أو استخدام تجاري.
- مراجعة robots.txt (آخر تعديل 24 يونيو 2026) وشروط الاستخدام (آخر تعديل 10 سبتمبر 2026) وسياسة البيانات المفتوحة دوريًا وتسجيل نتيجة الفحص في _data/sweep_log.json قبل أي توسيع، والالتزام بأن سياسة البيانات المفتوحة لا ترخص اللوائح/الأخبار/PDF.

Details: [`docs/tos/gae.md`](tos/gae.md)

### `gaft` — الهيئة العامة للتجارة الخارجية (GAFT)

فُحصت الهيئة العامة للتجارة الخارجية (gaft) عبر gaft.gov.sa: البروفايل _data/fetch_profiles/gaft.json وdocs/fetch/gaft.md، مدخل authorities (method=manual, bawadir_id=gaft)، _data/feeds.json (لا خلاصة لـ gaft)، والسكربتات common.py وinspect_websites.py وverify_site_profile.py وmonitor.py وcoverage_audit.py، إضافة إلى مكوّن بوادر المشترك لأن gaft تظهر في لقطته (16 عنصرًا). robots.txt على gaft.gov.sa يعيد HTTP 200 (70 bytes) بـ «User-agent: *» و«Disallow:» فارغ وبلا Crawl-delay، فجميع المسارات المستخدمة (3 صفحات HTML + 8 روابط PDF مكتشفة + الرئيسية) مسموحة وفق RFC 9309 longest-match. TLS يتحقق بنجاح (ssl_verify_result=0) ولا تُستخدم SharePoint _api ولا _next/data ولا Strapi ولا search proxy ولا RSS/Atom ولا sitemap في الجلب الفعلي. شروط الاستخدام لا تمنع الحصد الآلي صراحةً لكنها تحظر اعتراض التشغيل الصحيح وفرض حمل كبير، وسياسة حقوق الملكية الفكرية تحظر صراحةً «إعادة إنتاج، توزيع، أو تعديل أي من هذه المحتويات دون إذن كتابي مسبق من الهيئة». الأرشيف الحالي لا يحتوي أي عنصر أو PDF/HTML لـ gaft (0 في circulars/manual_items/arbiter_items ولا assets)، فلا إعادة نشر حالية. الحكم conditional بسبب الحذر من حقوق النشر عند أي أرشفة مستقبلية، واستخدام User-Agent متصفح مزيف (common.UA Chrome/122)، وغياب فحص robots/Crawl-delay برمجيًا، وخطر -k الكامن في common.py رغم عدم الحاجة إليه هنا؛ كما أن bawadir_probe.py يخالف شروط بوادر 8(b) بسحب regulator=gaft ضمن 78 جهة (GLOBAL/SHARED لا يحدد حكم gaft لأن لها بروفايلًا رسميًا مباشرًا).

**Required changes:**
- GLOBAL/SHARED (لا يغير حكم gaft): إيقاف bawadir_probe.py أو الحصول على إذن كتابي من hello@bawadir.io قبل أي وصول آلي إلى bawadir.io (البند 8(b))، وعدم نسخ/إعادة توزيع بيانات بوادر خارج الاستخدام الداخلي (البند 8(a))؛ يُعالج ضمن تدقيق id=bawadir.
- استبدال common.UA (Chrome/122 المزيف) بوكيل وصفي صادق مثل «t3meem-archive/1.0 (+رابط/بريد تواصل)» يوضح هوية المشروع والغرض، وعدم إرسال ترويسات توحي بمتصفح.
- إضافة احترام برمجي لـ robots.txt يطبق RFC 9309 longest-match لكل مضيف ويحترم أي Crawl-delay قبل الطلبات وتتبع الروابط المكتشفة؛ وإيقاف/تسجيل أي مسار محظور.
- عدم إعادة إنتاج أو توزيع أو تعديل محتوى gaft.gov.sa (نصوص/صور/PDF/لقطات HTML كاملة) علنًا دون إذن كتابي مسبق من الهيئة وفق سياسة حقوق الملكية الفكرية؛ الاكتفاء بالرابط الرسمي والبيانات الوصفية والإسناد أو الحصول على إذن/مراجعة قانونية قبل أي أرشفة كاملة.
- تقييد insecure_fallback في common.fetch_page بحيث لا يسقط تلقائيًا إلى curl -k لكل خطأ TLS، وتوثيق أن gaft.gov.sa يتحقق بنجاح دون -k (ssl_verify_result=0).

**Mitigations:**
- الإبقاء على الوتيرة الحالية المنخفضة: 3 مصادر HTML في البروفايل + تتبع حتى صفحتين داخليتين كحد أقصى (~5 طلبات/دورة gaft)، كاش 900s، retries=1، timeout 20-35، وبلا تنزيل PDF تلقائي (EXCLUDE_EXT)؛ عدم تشغيل أكثر من طلب متزامن على gaft.
- الاكتفاء بروابط PDF الرسمية في gaft.gov.sa/media/... مع الإسناد الصريح للهيئة العامة للتجارة الخارجية في أي بطاقة مستقبلية، وعدم تعديل النصوص أو الإيحاء برعاية رسمية أو نشر ملفات PDF/نصوص كاملة دون إذن كتابي.
- التحقق من TLS دون -k والاستمرار في ذلك (ssl_verify_result=0)؛ مراجعة دورية لـ robots.txt وصفحات الشروط/الخصوصية/الملكية الفكرية وتسجيل أي تغيير في _data/sweep_log.json.
- تحديث ملاحظات coverage/sweep لـ gaft لتستند إلى الفحص المباشر للموقع الرسمي (والبروفايل) بدل الاكتفاء بوصف «فحص عبر لقطة بوادر»، مع الإبقاء على مقارنة بوادر كمصدر مقارنة داخلي فقط.
- قياس الطلبات وتجنب إضافة نقاط داخلية مثل /api/Survey/SubmitPageRating أو أي نقاط API مستقبلية دون شروط API/إذن صريح.

Details: [`docs/tos/gaft.md`](tos/gaft.md)

### `gami` — الهيئة العامة للصناعات العسكرية (GAMI)

فُحصت الهيئة العامة للصناعات العسكرية (id=gami، listing=https://www.gami.gov.sa/ar/) live عبر curl/Python. robots.txt على www.gami.gov.sa يعيد HTTP 200 (776 بايت، بلا Crawl-delay) ويسمح بـ Allow: / و/ar/ و/en/ مع Disallow لمسارات الإدارة/البحث/الأصول الداخلية فقط؛ جميع المسارات المستخدمة في البروفايل (_data/fetch_profiles/gami.json: /ar/policies-and-regulations، /ar/news، /ar/policies-regulations، /ar/sitemap.xml) والقائمة /ar/ وصفحة الاكتشاف /ar/media-center وروابط PDF/news تسمح وفق RFC 9309 longest-match، ولا يوجد مسار Disallowed. شروط الاستخدام الرسمية /ar/terms-and-conditions (و/en/terms-and-conditions) HTTP 200 وآخر تحديث 7 أغسطس 2026: لا تمنع الحصد/الزحف/الروبوتات صراحةً، لكنها تمنع اعتراض التشغيل أو الحمل غير المعقول، وتقصر الاستخدام على «الاستخدام الشخصي وغير الربحي» مع الإشارة إلى المصدر، وتمنع صراحةً البيع/الترخيص/التعديل/النسخ/إعادة الطبع/التحميل/الإعلان/النقل/التوزيع/العرض العلني/إنشاء أعمال مشتقة من مواد البوابة «للجمهور أو لأغراض تجارية» دون موافقة خطية مسبقة. لذلك الحكم conditional لا noncompliant: لا يوجد منع صريح للوصول الآلي ولا إعادة استضافة حالية لأي عنصر/ملف GAMI (0 في circulars.json/manual_items.json ولا assets)، لكن توجد مخاطر مدارة: UA متصفح مزيف Chrome/122، غياب فحص robots/Crawl-delay برمجيًا، سقوط TLS تلقائي إلى curl -k في common.fetch_page (رغم أن TLS الحالي متحقق ssl_verify_result=0)، وحذر حقوق نشر قبل أي إعادة نشر علنية مستقبلية؛ إضافةً إلى وجود GAMI في لقطة مجمّع بوادر (13 عنصرًا) وما يترتب على ذلك من مخالفة GLOBAL/SHARED لشروط bawadir.io §8(a)-(b) لا تحدد حكم gami لوجود بروفايل رسمي مباشر.

**Required changes:**
- استبدال common.UA (Chrome/122 المزيف) بوكيل وصفي صادق مثل «t3meem-archive/1.0 (+رابط المشروع/جهة تواصل)» وعدم انتحال متصفح، مع إمكانية تخصيص UA في البروفايل إن لزم.
- إضافة قراءة وتطبيق robots.txt وفق RFC 9309 (مطابقة User-Agent، longest-match، معالجة 4xx/403) واحترام Crawl-delay برمجيًا قبل الطلبات في common.fetch_page/الفحص/الإثبات؛ حتى لو كان robots الحالي يسمح وبلا Crawl-delay.
- تقييد insecure_fallback في common.fetch_page بحيث لا يسقط صامتًا إلى curl -k لكل المضيفين، أو جعله اختياريًا صريحًا مع تسجيله؛ www.gami.gov.sa يتحقق TLS عاديًا (ssl_verify_result=0) ولا يحتاج -k.
- إبقاء الحصد الرسمي لـ gami link-only/بيانات وصفية (صفحات الأقسام والأخبار وsitemap) وعدم تنزيل أو إعادة استضافة ملفات PDF أو لقطات HTML أو نصوص كاملة علنًا دون موافقة خطية مسبقة من الهيئة؛ أي عنصر مستقبلي يجب أن يحمل رابط المصدر الرسمي وإسناد «الهيئة العامة للصناعات العسكرية (GAMI)» وعدم التعديل أو الإيحاء برعاية رسمية، والالتزام بالاستخدام الشخصي/غير الربحي وشرط الإشارة للمصدر.
- عدم إضافة نقاط داخلية/غير معلنة (JSON:API/SharePoint/_next/Strapi/search proxies) أو تجاوز WAF/CAPTCHA/login/paywall؛ والاكتفاء بالمصادر المعلنة في البروفايل وsitemap الرسمي والقائمة، مع الإبقاء على الوتيرة المنخفضة وعدم توسيع تتبع PDFs آليًا.
- GLOBAL/SHARED (لا يغير حكم gami منفردًا): إصلاح bawadir_probe.py ضمن تدقيق id=bawadir بإيقاف الجلب الآلي أو الحصول على إذن من bawadir.io حسب §8(b)، وحصر/إزالة إعادة نشر عناوين/روابط لقطة بوادر (خصوصًا عناصر gami الثلاثة عشر في _data/bawadir_window.json وعنوانَي docs/COVERAGE.md) حفاظًا على §8(a).

**Mitigations:**
- الإبقاء على الحجم الحالي المنخفض: 4 مصادر بروفايل فقط لكل دورة/إثبات + حد أقصى صفحتين مكتشفتين (/ar/media-center حاليًا) + طلب listing واحد في probe_authorities.py، مع كاش 900s وretries=1 وtimeout 20–35s ومعالجة متسلسلة لكل جهة.
- حصر السطح في HTML العام وsitemap الرسمي المعلن في robots؛ لا APIs غير موثقة ولا PDFs تُنزّل آليًا (EXCLUDE_EXT يستبعد .pdf)، ولا زحف شامل لصفحات ?page=0..19 إلا عند الحاجة.
- الاكتفاء حاليًا بالروابط الرسمية والبيانات الوصفية والإسناد الصريح للهيئة؛ عدم حفظ أو نشر PDF/HTML/نص كامل علنًا دون إذن كتابي مسبق، وطلب الإذن قبل أي إعادة استضافة مستقبلية.
- مراجعة دورية لـ robots.txt والشروط/الخصوصية (آخر تحديث للشروط 7 أغسطس 2026) وتسجيل نتيجة الفحص الرسمي المباشر في sweep_log بدل الاعتماد على لقطة بوادر وحدها.
- في حال تغيّر الشروط أو إضافة منع صريح للحصد الآلي أو توسيع البروفايل إلى تنزيل PDFs/إعادة نشر كامل: إعادة التقييم فورًا وتحويل الحكم إلى noncompliant/إيقاف الجلب حتى الحصول على إذن.
- GLOBAL/SHARED: متابعة تدقيق bawadir المشترك لمعالجة §8(a)-(b) وعدم استخدام لقطة بوادر مرجعًا وحيدًا لـ gami.

Details: [`docs/tos/gami.md`](tos/gami.md)

### `gamr` — الهيئة العامة لتنظيم الإعلام

الموقع الرسمي gmedia.gov.sa (بدل gamr.gov.sa غير المُحلّ في DNS) تطبيق SPA يعتمد واجهة JSON عامة تحت /api/public/ دون مصادقة. robots.txt يعيد HTTP 200 ويسمح بكل المسارات عدا /admin مع عدم وجود Crawl-delay، وكل المسارات المستخدمة مسموحة وفق RFC 9309. لا توجد صفحة شروط استخدام أو إخلاء مسؤولية منشورة (HTTP 404)، وسياسة الخصوصية لا تحظر الحصد الآلي بل تحيل مرة واحدة إلى «شروط الاستخدام التابعة للهيئة» دون نشر نصها، وصفحة البيانات المفتوحة تجيز إعادة الاستخدام الحر وفق الرخصة، بينما إشعار التذييل «جميع الحقوق محفوظة». الحكم conditional: لا تعارض صريح حالي مع robots/الشروط ولا يوجد محتوى من gamr معاد استضافته في الأرشيف، لكن يلزم UA وصفي، وفحص robots برمجيًا، وتوخي حقوق النشر قبل أي إعادة نشر لملفات PDF/HTML، وتوثيق طبيعة /api/public/ غير الموثقة.

**Required changes:**
- استبدال common.UA المزيف (Chrome/122) بوكيل وصفي مثل t3meem-archive/1.0 (+contact/URL) وإزالة محاولة محاكاة المتصفح غير الضرورية، لأن الموقع يستجيب لـcurl/UA الوصفي بـHTTP 200.
- إضافة فحص robots.txt وفق RFC 9309 (مطابقة UA + longest-match) واحترام Crawl-delay برمجيًا قبل جلب أي مسار في common.fetch_page/تعميمها على inspect_websites.py وverify_site_profile.py وprobe_authorities.py.
- تقييد أو تعطيل insecure_fallback (curl -k) لمضيف gmedia.gov.sa لأنه TLS سليم، ومنع السقوط الصامت إلى -k.
- عدم إعادة استضافة ملفات PDF الكاملة أو لقطات HTML أو محتوى مستخرج علنًا من gmedia.gov.sa دون موافقة/إذن مناسب؛ الاكتفاء بالبيانات الوصفية والروابط الرسمية مع الإسناد وإشعار الحقوق.
- توثيق أن /api/public/* هي واجهة التطبيق الأمامي العامة وليست API منشورة بشروط، والاكتفاء بالعنوانين المستخدمين فعليًا (executive-regulations وnews) دون نقاط أخرى، ومتابعة الهيئة لطلب توضيح شروط الاستخدام/الـAPI عند الحاجة.

**Mitigations:**
- الإبقاء على طلبين فقط لكل فحص لـ gamr مع كاش 900s وretries=1 وtimeout 20 ثانية وعدم استخدام pageSize/نقاط إضافية أو صفحات PDF داخل الفحص الدوري.
- الاحتفاظ برابط المصدر الرسمي والإسناد الواضح للهيئة العامة لتنظيم الإعلام (gmedia.gov.sa) في أي عنصر مستقبلي، وعدم الإيحاء برعاية أو استخدام تجاري.
- عدم نشر ملفات PDF/HTML كاملة من gamr في المستودع العلني ما لم يوجد إذن/ترخيص؛ عند النشر اكتفِ بالبيانات الوصفية والرابط الرسمي.
- مراجعة دورية لـrobots.txt وصفحات الخصوصية/البيانات المفتوحة/أي شروط استخدام جديدة، وتحديث البروفايل عند صدور شروط API أو صفحة ToS.
- إبقاء TLS متحققًا عاديًا دون -k والاكتفاء بالطلبات العامة GET دون أي ترويسات تجاوز أو تصريح.

Details: [`docs/tos/gamr.md`](tos/gamr.md)

### `gastat` — الهيئة العامة للإحصاء

فُحصت جميع مصادر الهيئة العامة للإحصاء (gastat) المستخدمة: البروفايل _data/fetch_profiles/gastat.json (ستة fetch_urls: صفحتا الأنظمة واللوائح AR/EN، صفحتا الأخبار delta=60&start=1..2، منصة المنقولات، وsitemap.xml) والإدراج https://www.stats.gov.sa/ في _data/authorities.json، وdocs/fetch/gastat.md، والسكربتات common.py وinspect_websites.py وverify_site_profile.py وmonitor.py وcoverage_audit.py وprobe_authorities.py، إضافة إلى _data/feeds.json (لا مدخل gastat) والمجمّع bawadir_probe.py (لقطة _data/bawadir_window.json تضم 33 عنصر regulator=gastat). الفحص الحي في 2026-12-26 أظهر أن F5 ASM يحجب كل مسارات www.stats.gov.sa وstats.gov.sa بصفحة «Request Rejected» (HTTP 200 text/html 244 bytes) أو تحدي TSPD (6605 bytes) لكل الوكلاء المجرّبة (curl/8.0، curl الافتراضي، Mozilla/5.0، t3meem-archive/1.0)، بما فيها robots.txt وصفحات الشروط؛ لذلك robots.txt الحالي غير قابل للتحقق حيًا (unreachable). لقطة Wayback 2026-10-12 لـrobots.txt كانت «User-Agent: * / Disallow: /api/ / Disallow: /c/portal/ / Disallow: /o/ / Sitemap» بلا Crawl-delay، ولا يحظر أي مسار مستخدم فعليًا وفق RFC 9309 longest-match. سياسة الاستخدام الرسمية (AR/EN، لقطة 2026-11-08) لا تمنع الزحف/الحصد الآلي صراحةً، بل تجيز صراحةً النسخ وإعادة الإنتاج والنشر والتوزيع وإعادة الاستخدام للأغراض التجارية وغير التجارية وفق مبدأ البيانات المفتوحة بشرط الإشارة إلى الهيئة العامة للإحصاء بوصفها المصدر الرسمي وتوضيح التعديلات، وتستثني الشعارات والعلامات التجارية وتشترط موافقة خطية لها؛ المادة 1.4.3 غامضة بشأن «الاستخدام غير المصرح به». لا توجد عناصر gastat معاد استضافة في الأرشيف (0 في circulars.json/manual_items.json/assets) والبروفايل link-only ولا ينزّل PDF. لكن البروفايل يستخدم عمدًا ترويسة User-Agent: curl/8.0 لعبور جدار F5 ASM الذي يرفض وكلاء المتصفح (تجاوز/تلاعب بفلترة WAF وUA غير وصفي)، وcommon.UA متصفح Chrome/122 مزيف، ولا يوجد فحص برمجي لـrobots/Crawl-delay، وis_blocked_page لا يكتشف «Request Rejected»/TSPD ما جعل verify_site_profile --live يمرّ زورًا على صفحة WAF 244 bytes وinspection_state يسجل حالة ok زائفة. كما أن مجمّع bawadir المشترك يخالف شروط بوادر §8(b) (GLOBAL/SHARED لا يحدد حكم gastat). الحكم conditional: المخاطر قابلة للإدارة بوقف تجاوز WAF واستخدام UA وصفي والتعامل مع الحجب كرفض وعدم إعادة نشر PDF/HTML دون إسناد وتوضيح تعديلات، مع تحقق يدوي من robots/الوصول.

**Required changes:**
- إزالة أسلوب تجاوز WAF عبر الترويسات: التوقف عن فرض User-Agent: curl/8.0 في fetch_urls (أو أي وكيل متصفح مزيف) لعبور F5 ASM؛ استخدام وكيل وصفي صادق مثل t3meem-archive/1.0 (+رابط/بريد تواصل). إذا أعاد الموقع صفحات Request Rejected/TSPD أو حجبًا، فيجب اعتباره رفضًا للوصول الآلي وإيقاف الجلب الآلي لـgastat وتحويله إلى blocked/فحص يدوي موثق حتى يسمح الموقع/تتاح شبكة أو إذن رسمي — دون تغيير UA أو الترويسات للالتفاف على الحجب.
- إصلاح is_blocked_page في common.py ليشمل تواقيع F5 ASM («Request Rejected»، «TSPD»، «TSPD_101»، «bobcmn»، Support ID) مع اشتراط إشارة محتوى إيجابية حقيقية؛ ومنع verify_site_profile.py --live وinspect_websites.py وprobe_authorities.py من قبول صفحات 244/6605 bytes كاستجابة صحية، وعدم تخزينها في الكاش/اعتبارها status=ok، وتصحيح/تجاهل حالة 2026-12-22 الزائفة في inspection_state/authority_probe.
- إضافة قراءة robots.txt برمجيًا وتقييم RFC 9309 (مطابقة User-Agent + longest-match) مع دعم Crawl-delay قبل كل طلب في common.fetch_page وتعميمها على inspect_websites.py وverify_site_profile.py وprobe_authorities.py وharvest_feeds.py، ومعاملة استجابة robots الملفوفة بصفحة WAF HTML 200/244 كـunreachable لا كقواعد صالحة؛ والتحقق يدويًا من robots الحالي من شبكة غير محجوبة قبل أي استئناف. وفق النسخة المؤرشفة لا يُستخدم /api/ أو /c/portal/ أو /o/ على www (محظورة) ويجب عدم إضافتها.
- تعطيل/تقييد insecure_fallback (curl -k) افتراضيًا وجعله قرارًا صريحًا مسجلًا لكل مضيف؛ TLS الخاص بـstats.gov.sa يتحقق عاديًا (ssl_verify_result=0) فلا حاجة لـ-k.
- الإبقاء على الأرشيف link-only/بيانات وصفية لـgastat وعدم تنزيل/إعادة نشر ملفات PDF الكاملة أو لقطات HTML أو نصوص كاملة/معدلة علنًا دون الالتزام الصريح بسياسة الاستخدام: الإشارة إلى الهيئة العامة للإحصاء كمصدر رسمي (1.2.2)، توضيح أي تعديل/معالجة بوضوح، عدم تقديم النتائج المعدلة كإحصاءات رسمية أو الإيحاء باعتماد الهيئة (1.4.2)، والامتناع عن نسخ/استخدام الشعارات والعلامات التجارية دون موافقة خطية مسبقة (1.2.3).
- GLOBAL/SHARED (مجمّع bawadir): إيقاف bawadir_probe.py أو الحصول على إذن كتابي من Bawadir قبل أي زحف/وصول آلي، والامتناع عن نسخ/إعادة نشر لقطة bawadir خارج الاستخدام الداخلي، وفق شروط الخدمة §8(a)/(b)؛ وعدم استخدام اللقطة كمصدر رسمي لـgastat.

**Mitigations:**
- الوتيرة الحالية منخفضة: 6 fetch_urls فقط مع كاش 900s وretries=1 وtimeout 20-35s، ومعالجة متسلسلة لموارد الجهة، ولا تنزيل PDF آلي (EXCLUDE_EXT يستبعد .pdf/pdf، ولا توجد صفحات تفاصيل أخبار تُجلب آليًا).
- الاكتفاء حاليًا بالبيانات الوصفية/الروابط الرسمية لـgastat: لا عناصر gastat في الأرشيف ولا أصول PDF/HTML معاد استضافتها، والبروفايل يكتفي بروابط discovered.circular_urls.
- الإسناد الواضح «الهيئة العامة للإحصاء — stats.gov.sa» مع رابط المصدر الرسمي وتوضيح التعديلات وعدم استخدام شعارات/علامات الهيئة أو الإيحاء برعاية رسمية عند أي نشر مستقبلي؛ احترام استثناءات 1.2.2/1.2.3 و1.4.2.
- التعامل مع حجب F5 ASM الحالي كرفض: عدم إرسال طلبات متكررة أو تبديل وكلاء للالتفاف عليه، وإبقاء التحقق اليدوي/التوثيق حتى يزول الحجب أو يُمنح إذن/قناة رسمية.
- تحديث البروفايل/الوثيقة وفحص robots وسياسة الاستخدام يدويًا من شبكة غير محجوبة قبل أي استئناف، والتحقق من عدم وجود Crawl-delay أو Disallow جديد؛ والحفاظ على TLS متحقق وطلبات GET عامة بلا تجاوز CAPTCHA/login/paywall.
- معالجة GLOBAL/SHARED لبوادر بشكل مستقل بإيقاف bawadir_probe.py أو ترخيصه؛ وعدم الاعتماد على اللقطة في قرارات تغطية gastat.

Details: [`docs/tos/gastat.md`](tos/gastat.md)

### `gca` — الديوان العام للمحاسبة (GCA)

فُحصت جميع مصادر الديوان العام للمحاسبة: البروفايل _data/fetch_profiles/gca.json (أربع واجهات SharePoint REST JSON على gca.gov.sa فقط)، الإدراج https://gca.gov.sa/ في _data/authorities.json (method=manual، bawadir_id=gca)، وسكربتات common.py وinspect_websites.py وverify_site_profile.py وmonitor.py وcoverage_audit.py وprobe_authorities.py، ولا يوجد مدخل gca في _data/feeds.json ولا خلاصات RSS/Atom. robots.txt على gca.gov.sa وwww.gca.gov.sa يعيد HTTP 200 (136 بايت) ويسمح بجميع المسارات النشطة (User-agent: * مع Disallow فقط لـ /_layouts/ و/_vti_bin/ و/_catalogs/) ولا يوجد Crawl-delay؛ لذلك كل مسارات /_api/web/lists/getbytitle(...)/items و/Pages/... و/List/.../Attachments مسموحة وفق RFC 9309 longest-match. لا توجد شروط API منفصلة، وصفحتا التذييل «الشروط والأحكام» /Pages/TermsAndConditions.aspx و«سياسة الخصوصية» /Pages/privacy.aspx تعملان HTTP 200 لكن محتواهما يُحمّل عبر JavaScript من قائمتي AboutDewan وTabs؛ نص الشروط الحي يمنع «نسخها أو نشرها أو استخدامها بطريقة تخالف ما نشرت لأجله، أو أن تستغل لأهداف ومصالح شخصية دون إذن رسمي مسبق» ويشترط ذكر الديوان كمصدر في الاستخدام النظامي، ولا يمنع الحصد/الزحف الآلي صراحةً، كما أن بند حقوق الطبع للمجلة يمنع إعادة إنتاج الأعمال العلمية دون موافقة مسبقة إلا للاقتباس المحدود مع ذكر المرجع. الأرشيف الحالي لا يحوي أي عنصر أو PDF مصدره gca.gov.sa، والبروفايل يجلب بيانات JSON وصفية وروابط فقط ولا ينزّل ملفات PDF. المخاطر القابلة للإدارة: UA متصفح مزيف Chrome/122، غياب فحص robots/Crawl-delay برمجيًا، بند ملكية فكرية يشترط الإذن/الإسناد لأي إعادة نشر مستقبلية، ومخالفة مجمّع بوادر المشترك (GLOBAL/SHARED، تدقيق منفصل id=bawadir) لا تحدد حكم gca لوجود جالب رسمي مباشر.

**Required changes:**
- إضافة فحص robots.txt برمجيًا وفق RFC 9309 (مطابقة UA ومجموعة * + longest-match ودعم wildcards) قبل الطلبات في common.fetch_page، وتخطي/تسجيل أي مسار محظور، واحترام Crawl-delay إن وجد، واستخدامه في inspect_websites.py وverify_site_profile.py وprobe_authorities.py
- استبدال User-Agent المزيف Chrome/122 في common.py بوكيل وصفي مثل t3meem-archive/1.0 (+رابط/بريد تواصل) بدل انتحال متصفح، وإبقاء الترويسات في الحد الأدنى المطلوب
- إبقاء insecure_fallback صريحًا ومسجلًا لكل مضيف بدل السقوط الصامت إلى curl -k (رغم أن gca.gov.sa يجتاز TLS طبيعيًا حاليًا)
- عدم نشر أو إعادة استضافة ملفات PDF (خاصة أعداد مجلة الديوان والنشرات والمعايير) أو صفحات HTML كاملة من gca.gov.sa علنًا دون الحصول على إذن رسمي مسبق من الديوان أو الاكتفاء بالبيانات الوصفية/مقتطف قصير مع ذكر «الديوان العام للمحاسبة (GCA)» ورابط المصدر الرسمي
- تسجيل مخالفة بوادر 8(b)/8(a) كمسألة GLOBAL/SHARED ضمن تدقيق id=bawadir وإيقاف/تصحيح bawadir_probe.py ونشر لقطة _data/bawadir_window.json وفق تدقيق بوادر (لا تؤثر في حكم gca)

**Mitigations:**
- إبقاء الحصد على واجهات SharePoint REST الأربع المسموحة في robots.txt فقط، بلا طلبات إلى /_layouts/ أو /_vti_bin/ أو /_catalogs/، وعدم تفعيل أي endpoint غير مستخدم
- الاكتفاء حاليًا بالبيانات الوصفية/الروابط من JSON وعدم تنزيل PDF أو تخزين HTML كامل (EXCLUDE_EXT في inspect_websites.py وdiscovered فقط)، وإسناد الديوان العام للمحاسبة ورابط المصدر الرسمي في أي استخدام مستقبلي
- الوتيرة منخفضة: كاش 900 ثانية، retries=1، استعلامات $top محدودة (20/50/20/20)، معالجة متسلسلة لمصادر الجهة، وعدم وجود CAPTCHA/تسجيل دخول/تجاوز WAF أو TLS غير متحقق
- تجنب الإيحاء برعاية رسمية أو استخدام تجاري، والامتناع عن استخدام شعار/محتوى الديوان خارج حدود الاستخدام النظامي والإسناد؛ الرجوع إلى الديوان رسميًا قبل أي أرشفة كاملة أو نشر لأعمال المجلة
- الإبقاء على سلوك gca مستقلًا عن مجمّع بوادر وعدم الاعتماد على لقطة بوادر كمصدر نشر لمحتوى الديوان

Details: [`docs/tos/gca.md`](tos/gca.md)

### `gdcd` — المديرية العامة للدفاع المدني (GDCD)

فُحص الموقع الرسمي للمديرية العامة للدفاع المدني (998.gov.sa) عبر البروفايل _data/fetch_profiles/gdcd.json (3 أقسام HTML + sitemap + روابط مكتشفة)، ومدخل gdcd في _data/authorities.json، و_data/feeds.json (لا خلاصة gdcd)، والسكربتات common.py وinspect_websites.py وverify_site_profile.py وmonitor.py وcoverage_audit.py وprobe_authorities.py. robots.txt يعيد HTTP 200 (259 بايت) بقاعدة User-agent: * وAllow للملفات الثابتة وDisallow فقط لـ /HajReadiness/، بلا Crawl-delay؛ جميع المسارات المستخدمة (الأقسام الثلاثة، sitemap.xml، صفحات الأخبار، وروابط PDF المعلنة/المكتشفة) مسموحة وفق RFC 9309 ولا يستخدم السكربت /HajReadiness/. شروط الاستخدام الفعلية في /ar/SitePages/Policy/ (HTTP 200) لا تمنع الحصد/الزحف/الروبوتات صراحةً ولا توجد شروط API أو بيانات مفتوحة، لكنها تقصر الموقع على «استخدامك الشخصي» وتمنع اعتراض التشغيل أو فرض حمل غير معقول أو كبير، وتمنع في المادة 8 صراحةً البيع/الترخيص/التأجير/التعديل/النسخ/الاستنساخ/إعادة الطبع/التحميل/الإعلان/النقل/التوزيع/العرض العلني/التحرير/إنشاء أعمال مشتقة للجمهور أو للأغراض التجارية دون موافقة خطية مسبقة. الأرشيف الحالي لا يحوي أي عنصر أو ملف gdcd (0 في circulars.json وmanual_items.json وarbiter_items.json ولا مجلد assets) فلا توجد إعادة استضافة علنية قائمة. الحكم conditional بسبب مخاطر مدارة: UA متصفح مزيف (Chrome/120 في البروفايل وChrome/122 في common.UA)، غياب فحص robots/Crawl-delay برمجيًا، سقوط TLS الصامت العام إلى curl -k (لم يُستخدم هنا؛ TLS متحقق tls_insecure=false)، وحذر حقوق النشر/الاستخدام الشخصي لأي أرشفة مستقبلية كاملة. كما يُسجّل خرق GLOBAL/SHARED لشروط bawadir.io (البند 8(a)-(b)) في bawadir_probe.py ولقطة _data/bawadir_window.json التي تضم 31 عنصرًا regulator=gdcd، دون استخدامه لتحديد حكم gdcd لوجود بروفايل رسمي مباشر.

**Required changes:**
- استبدال User-Agent المزيف في common.py (Chrome/122) وترويسة User-Agent في _data/fetch_profiles/gdcd.json (Chrome/120) بوكيل وصفي مثل t3meem-archive/1.0 (+رابط/بريد تواصل) وعدم انتحال متصفح.
- إضافة قراءة robots.txt وتطبيق RFC 9309 (مطابقة UA + longest-match + wildcards) واحترام Crawl-delay برمجيًا قبل الطلبات في common.fetch_page أو طبقة مشتركة تُستخدم في inspect_websites.py وverify_site_profile.py وprobe_authorities.py؛ رفض/تسجيل أي مسار Disallowed مثل /HajReadiness/.
- جعل insecure_fallback صريحًا ومعطلًا افتراضيًا أو مسجلًا لكل مضيف بدل السقوط الصامت إلى curl -k؛ 998.gov.sa يعمل بشهادة صالحة (tls_insecure=false) ولا يحتاج -k.
- عدم إعادة نشر/استضافة PDF أو HTML الكامل أو الأخبار علنًا أو تعديلها أو بيعها/ترخيصها/توزيعها/عرضها للجمهور أو لأغراض تجارية دون موافقة خطية مسبقة من المديرية العامة للدفاع المدني وفق المادة 8؛ الاكتفاء بالبيانات الوصفية/مقتطف قصير عند الحاجة مع رابط المصدر الرسمي وإسناد «المديرية العامة للدفاع المدني» وعدم الإطارات أو الإيحاء برعاية غير مصرح بها.
- الحفاظ على وتيرة منخفضة متوافقة مع منع «الحمل غير المعقول أو الكبير»: الإبقاء على ~4 مصادر HTML/XML لكل فحص، كاش 900s، retries=1، معالجة متسلسلة لكل جهة، وعدم تنزيل PDFs آليًا أو زيادة التزامن/التكرار.
- تصحيح أو إزالة رابط PDF العربي المشوّه/غير الصالح في discovered.circular_urls بعد التحقق الحي (يعيد حاليًا صفحة SharePoint File Not Found بحجم 1,000 بايت ونوع application/pdf).
- مراجعة شروط الاستخدام (/ar/SitePages/Policy/) وسياسة الخصوصية (/ar/SitePages/Terms/) وسياسة المشاركة الإلكترونية دوريًا لرصد أي تحديث يضيف قيدًا على الحصد الآلي أو إعادة النشر.
- GLOBAL/SHARED: إيقاف bawadir_probe.py أو الحصول على إذن خطي من bawadir.io، وعدم نسخ/إعادة نشر/توزيع محتوى بوادر خارج الاستخدام الداخلي (البند 8(a)-(c)) ومعالجة اللقطة في تدقيق المجمّع المستقل.

**Mitigations:**
- الأرشيف الحالي خالٍ من محتوى gdcd (0 عناصر في circulars/manual/arbiter، لا assets)؛ الإبقاء على نموذج الروابط/البيانات الوصفية فقط وعدم إعادة استضافة PDF/HTML كامل، مع رابط المصدر الرسمي وإسناد الجهة عند أي إضافة مستقبلية.
- الوتيرة منخفضة: 4 مصادر فقط في inspect_websites/verify، والرئيسية فقط في probe_authorities، وcoverage_audit محلي؛ كاش 900s، retries=1، timeouts 20-30s، ومعالجة متسلسلة لكل جهة؛ لا تنزيل PDFs آليًا.
- عدم تجاوز CAPTCHA أو تسجيل الدخول أو WAF أو paywall وعدم استخدام endpoints داخلية (_api الداخلي 10.16.19.x غير مستخدم)؛ الاكتفاء بمسارات GET عامة والترويسات الافتراضية.
- TLS متحقق فعليًا لكل مصادر gdcd (tls_insecure=false) فلا يُسقط common.py إلى curl -k؛ إبقاء المراقبة لكي لا يُفعّل fallback غير الآمن مستقبلًا.
- robots.txt يعيد 200 ويسمح بكل المسارات المستخدمة بلا Crawl-delay؛ /HajReadiness/ الممنوع الوحيد غير مستخدم في أي سكربت أو بروفايل.
- توثيق أن صفحة الشروط الفعلية هي /ar/SitePages/Policy/ وليس /ar/SitePages/Terms/ (الأخيرة إشعار خصوصية) لتجنب سوء القراءة مستقبلًا، ومراجعة النصوص العربية المعتمدة دوريًا.
- فصل مخالفة بوادر GLOBAL/SHARED عن حكم gdcd لأن للجهة بروفايل رسمي مباشر وفحصًا دوريًا؛ معالجة المخالفة في تدقيق bawadir المستقبلي.

Details: [`docs/tos/gdcd.md`](tos/gdcd.md)

### `geosa` — الهيئة العامة للمساحة والمعلومات الجيومكانية (GEOSA)

فُحص موقع الهيئة العامة للمساحة والمعلومات الجيومكانية (geosa.gov.sa) عبر بروفايل الجلب الرسمي والإدراج والسكربتات المشتركة، مع التحقق الحي (2026-12-26). robots.txt يعيد HTTP 200 (980 بايت) على النطاقين geosa.gov.sa وwww.geosa.gov.sa بقاعدة User-agent: * وAllow: /، وDisallow لمسارات SharePoint الإدارية والبحثية، مع تعليق على /_layouts/ (أي أن /_layouts/ غير محظور). جميع المسارات المستخدمة فعليًا (واجهة HomepageHandler.handler JSON، صفحة organisation.aspx، ملفات PDF التسعة، صفحات الأخبار، sitemap.xml، الإدراج /ar، والصفحات المكتشفة Open_data.aspx وfaq.aspx) مسموحة وفق RFC 9309 longest-match ولا يوجد Crawl-delay. صفحة شروط الاستخدام الرسمية (عربي/إنجليزي، آخر تحديث 24/12/2026) موجودة وتُمنع فيها الوسائل المعترضة للتشغيل والأحمال غير المعقولة، ولا توجد فيها عبارة صريحة تحظر scraping/crawling/robots؛ لكنها تمنع نسخ/استنساخ/إعادة طبع/نشر/توزيع/عرض المحتوى علنًا لأغراض عامة أو تجارية دون موافقة خطية مسبقة، وتشترط تقديم طلب وموافقة قبل إنشاء روابط إلكترونية للبوابة أو محتواها. لا يوجد محتوى geosa مؤرشف أو ملفات PDF/HTML معاد استضافتها حاليًا في الأرشيف (فقط روابط وبيانات وصفية في سجل الفحص ولقطة بوادر)، لذلك لا توجد مخالفة فعّالة. الحكم conditional بسبب: UA متصفح مزيف (Chrome/122) مع ترويسات متصفح، غياب فحص robots/Crawl-delay برمجيًا، وجود insecure_fallback (curl -k) افتراضي، استخدام handler مخصص غير موثق علنًا (/ _layouts/GEOSA/MediaCenterHandlers/HomepageHandler.handler)، وقيود الشروط على النسخ/إعادة النشر والربط. تُسجَّل مخالفة شروط bawadir.io (البند 8(b)) كمسألة GLOBAL/SHARED فقط لأن geosa تظهر في لقطة بوادر (13 عنصرًا)، ولا تحدد حكم geosa لوجود بروفايل رسمي مباشر.

**Required changes:**
- استبدال common.UA المزيف (Chrome/122) وBROWSER_HEADERS بوكيل وصفي مثل «t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem; contact)» وإزالة محاكاة المتصفح؛ الموقع يستجيب HTTP 200 لوكيل التدقيق الوصفي ولا يبدو أنه يشترط UA متصفح.
- تعطيل insecure_fallback (curl -k) افتراضيًا في common.fetch_page أو جعله صريحًا اختياريًا بعد تسجيل الخطأ؛ الاختبار الحي يثبت TLS سليم (ssl_verify_result=0، tls_insecure=false) فلا حاجة لأي -k لـ geosa.gov.sa.
- إضافة فحص robots.txt وفق RFC 9309 (مطابقة UA + longest-match) واحترام Crawl-delay برمجيًا في common.fetch_page أو طبقة يستدعيها inspect_websites.py/verify_site_profile.py قبل أي جلب؛ حاليًا لا يوجد أي فحص برمجي. يجب ألا يعتمد السماح الحالي على الفحص اليدوي، مع ملاحظة أن /_layouts/ معلّق الآن وقد يصبح محظورًا مستقبلًا فيلزم إيقاف HomepageHandler إن تغير robots.
- عدم إعادة استضافة ملفات PDF/HTML كاملة من geosa.gov.sa أو نشر مقتطفات كاملة علنًا دون موافقة خطية مسبقة من الهيئة التزامًا بقسم حقوق الملكية في شروط الاستخدام؛ عند إضافة أي عنصر geosa مستقبلًا الاكتفاء ببيانات وصفية/رابط مباشر إلى المصدر الرسمي مع إسناد واضح وعدم الإيحاء برعاية رسمية، ومراجعة/طلب إذن بخصوص إنشاء الروابط وفق قسم «الروابط من وإلى بوابتنا».

**Mitigations:**
- الإبقاء على معدل الطلب المنخفض الحالي (~4-6 طلبات لكل تشغيل) مع الكاش 900s وretries=1 وعدم تشغيل harvester متزامن/ضخم على geosa.gov.sa؛ تجنب أي حمولة غير معقولة التزامًا ببند البنية التحتية.
- توثيق أن HomepageHandler.handler واجهة عرض عامة تُستخدم من custom.js وليست تجاوزًا لجدار/Paywall، ومراقبة استقرارها وتفضيل المصادر الستاتيكية (organisation.aspx وsitemap.xml وصفحات الأخبار) عند غيابها أو تغيرها.
- الاحتفاظ بالإسناد ورابط المصدر الرسمي لكل عنصر geosa وأي مرجع مستقبلي، وعدم تعديل محتوى الهيئة أو إعادة توزيعه تجاريًا، ومراجعة الترخيص/الإشعار عند استخدام أي مجموعة بيانات مفتوحة فعلية من صفحة البيانات المفتوحة.
- تسجيل مخالفة شروط bawadir.io (البند 8(b)) كمسألة GLOBAL/SHARED ومتابعة إصلاح bawadir_probe/lقطتها ضمن تدقيق id=bawadir؛ لا تُستخدم لتحديد حكم geosa الحالي.
- إعادة تدقيق هذا الملف عند أي تغيير في robots.txt أو شروط الاستخدام أو عند إضافة عناصر geosa إلى الأرشيف العام.

Details: [`docs/tos/geosa.md`](tos/geosa.md)

### `gosi` — المؤسسة العامة للتأمينات الاجتماعية

فُحصت مصادر المؤسسة العامة للتأمينات الاجتماعية (gosi) في _data/fetch_profiles/gosi.json وdocs/fetch/gosi.md ومدخل gosi في _data/authorities.json (_data/feeds.json بلا خلاصة لـ gosi)، مع السكربتات المشتركة common.py وinspect_websites.py وverify_site_profile.py وmonitor.py وcoverage_audit.py وprobe_authorities.py، إضافةً إلى تغطية bawadir.io للجهة في _data/bawadir_window.json (15 عنصر regulator=gosi). robots.txt على www.gosi.gov.sa يعيد HTTP 200 (79 بايت) بـ User-agent: * وDisallow فارغ (كل المسارات مسموحة) وبلا Crawl-delay، وعلى beta.gosi.gov.sa يعيد 200 بـ Allow: / وبلا Crawl-delay، وrobots على cmsapi.gosi.gov.sa وcmsgosi.gosi.gov.sa يعيد 404 بلا قواعد (وفق RFC 9309 يمكن الزحف إذن)؛ وكل المسارات المستخدمة مسموحة. شروط الاستخدام (اتفاقية الاستخدام) والشروط والأحكام على beta.gosi.gov.sa لا تمنع الحصد الآلي أو الزحف أو الروبوتات صراحةً، لكنها تمنع صريحًا توزيع المواد على الآخرين وأي استخدام آخر إلا بإذن خطي مسبق، وتمنع استخدام أي قسم من الموقع في موقع آخر أو ربط موقع آخر بالموقع دون إذن خطي مسبق، وتشترط عدم التلاعب بالمعرّفات لإخفاء المصدر. السلوك المباشر عبر واجهة CMS الرسمية JSON (cmsapi.gosi.gov.sa/api/SharePoint/*) خفيف ومتسلسل مع كاش، ولا يجلب PDFs آليًا أثناء الفحص، لكنه يستخدم UA متصفح Chrome 122 مزيفًا، ولا يفحص robots/Crawl-delay برمجيًا، وcommon.py يملك سقوط TLS -k صامتًا محتملًا رغم نجاح التحقق حاليًا. الأرشيف الحالي لا يحتوي أي PDF/HTML/لقطة من gosi.gov.sa (العنصر الوحيد gosi-service-improvements مصدره okaz.com.sa)، فلا توجد إعادة استضافة فعلية لمحتوى GOSI. الحكم conditional لأن المخاطر قائمة وقابلة للإدارة، إضافةً إلى خرق GLOBAL/SHARED لشروط bawadir.io بسبب bawadir_probe.py (لا يحدد حكم gosi لوجود مكشطة رسمية مباشرة).

**Mitigations:**
- استبدال common.UA (Chrome/122 المزيف) بوكيل وصفي مثل t3meem-archive/1.0 (+contact) وعدم انتحال متصفح؛ الشروط تمنع التلاعب بالمعرّفات لإخفاء المصدر والواجهة تعمل بلا ترويسات خاصة.
- إضافة فحص برمجي لـ robots.txt في common.fetch_page يطبق RFC 9309 longest-match وCrawl-delay لكل مضيف قبل الجلب، مع التعامل مع 404 كـ«غير متاح/مسموح» وتسجيل نتائج www/beta/cmsapi/cmsgosi ومراقبة تغيّرها دوريًا (حاليًا كل المسارات مسموحة وبلا Crawl-delay).
- تقييد insecure_fallback في common.py وتسجيل سبب أي استخدام لـ curl -k لكل مضيف بدل السقوط الصامت؛ والإبقاء على تحقق TLS مفعّلًا للمضيفات الأربعة (ناجح حاليًا ssl_verify_result=0 بلا -k).
- الإبقاء على استخدام GET البسيط بلا ترويسات/مفاتيح لواجهة cmsapi الرسمية وعدم توسيع الاستدعاءات إلى واجهات غير موثقة أو تجاوز WAF/CAPTCHA/login؛ ومراعاة cache-control max-age=14400 وعدم استدعاء GetNewsContent لكل PageName دفعة واحدة.
- عدم إعادة استضافة أي PDF من cmsgosi.gosi.gov.sa أو PageContent HTML كامل أو لقطة SSR من beta.gosi.gov.sa علنًا دون إذن خطي مسبق؛ الاكتفاء برابط المصدر الرسمي وإسناد «المؤسسة العامة للتأمينات الاجتماعية» ومقتطف قصير، أو طلب موافقة كتابية قبل أي أرشفة كاملة.
- مراجعة شرط الروابط في اتفاقية الاستخدام (منع استخدام أي قسم من الموقع في موقع آخر أو ربط أي موقع آخر بالموقع دون إذن خطي مسبق) قبل نشر روابط gosi.gov.sa في مواد t3meem العامة؛ الأفضل طلب إذن كتابي أو الاكتفاء بالمرجع النصي/التحقق اليدوي.
- عند إضافة أي سند GOSI مستقبلًا من مصدر رسمي: حفظ source الرسمي ورابط الصفحة/الملف وإسناد الجهة وعدم الإيحاء بالصفة الرسمية، ومراعاة منع التعديل/العبث ومنع الاستخدام التجاري وشرط الإسناد في قسم شبكات التواصل إن استُخدمت مشاركات اجتماعية.
- الإبقاء على الوتيرة المنخفضة: جلب مصادر البروفايل الأربعة متسلسلًا للجهة، كاش 900 ثانية (أو احترام 14400 للـ API)، retries=1، وعدم تنزيل PDFs آليًا (EXCLUDE_EXT .pdf قائم) وعدم إضافة auto_ingest لـ gosi.
- عدم إضافة RSS/Atom مزعوم من /rss أو /ar/rss (قوقعة SPA HTML) وعدم توسيع الفهرسة إلى الـ sitemaps الثابتة التي لا تحوي أخبارًا؛ وعدم محاولة تجاوز WAF على open.data.gov.sa/ar/terms.
- GLOBAL/SHARED: إيقاف bawadir_probe.py أو الحصول على إذن خطي من bawadir.io، وعدم نسخ/إعادة توزيع محتوى بوادر خارج الاستخدام الداخلي التزامًا بالبند 8(a)-(c) من شروطه، ومعالجة ذلك في تدقيق المجمّعات المستقل دون تعليق حكم gosi عليه.

Details: [`docs/tos/gosi.md`](tos/gosi.md)

### `hasi` — الهيئة العليا للأمن الصناعي (HASI)

فُحص الموقع الرسمي الوحيد المستخدم https://sais.gov.sa/ عبر الجلب الحي (curl) بتاريخ 2026-12-26: البروفايل _data/fetch_profiles/hasi.json (استراتيجية html-section لصفحتي اللوائح /ar/regulations-ar.html والأخبار /ar/news-main-ar.html)، الإدراج في _data/authorities.json (method=manual، bawadir_id=hasi، listing=https://sais.gov.sa/ الذي يعيد 302 إلى /ar/)، ولا يوجد مدخل hasi في _data/feeds.json ولا RSS/Atom/API/sitemap فعلي. robots.txt على sais.gov.sa يعيد HTTP 200 لكنه صفحة HTML عامة (Content-Type text/html، 112,724 بايت) بلا أي توجيهات User-agent/Allow/Disallow، فلا توجد مسارات محظورة ولا Crawl-delay وفق RFC 9309؛ ومضيف www.sais.gov.sa لا يُحل (DNS). صفحة شروط الاستخدام الرسمية /ar/secure-usage-policies.html تنص على أن الموقع «متاح لاستخدامك الشخصي» وتقول «يُمنع نسخ أو نقل محتويات الموقع.» و«تعطيل أي جانب من الخدمة أو القيام بأي تصرف يضع حملاً غير مناسب أو مفرط على الموقع.» و«حقوق الملكية: تحظر أي تعديلات على محتويات الموقع دون الحصول على إذن خطي مسبق من الهيئة.» ولا يوجد منع صريح للزحف/الحصد الآلي أو bots/scraping/crawling، كما أن الأرشيف الحالي لا يحوي أي عنصر أو PDF/HTML مصدره sais.gov.sa والبروفايل يجلب الصفحتين العامتين فقط ولا ينزّل ملفات PDF (روابط discovered فقط). المخاطر القابلة للإدارة: UA متصفح Chrome/122 مزيف، غياب فحص robots/Crawl-delay برمجيًا، insecure_fallback افتراضي إلى curl -k رغم أن TLS سليم (ssl_verify_result=0 ولم يُستخدم)، وقيود النسخ/النقل والاستخدام الشخصي تمنع أي إعادة استضافة كاملة مستقبلية؛ ومخالفة مجمّع بوادر المشترك (GLOBAL/SHARED، تدقيق منفصل id=bawadir) لا تحدد حكم hasi لوجود جالب رسمي مباشر.

**Required changes:**
- إضافة فحص robots.txt برمجيًا وفق RFC 9309 (مطابقة UA ومجموعة * + longest-match + wildcards) في common.fetch_page واستخدامه في inspect_websites.py وverify_site_profile.py وprobe_authorities.py، مع التعامل الصريح مع حالة robots.txt غير الصالح/HTML 200 كـ«لا قواعد = سماح شامل» وتسجيل ذلك، واحترام أي Crawl-delay إن ظهر مستقبلًا
- استبدال User-Agent المزيف Chrome/122 في common.py بوكيل وصفي مثل t3meem-archive/1.0 (+رابط/بريد تواصل) بدل انتحال متصفح، وإبقاء الترويسات في الحد الأدنى المطلوب
- الالتزام ببند شروط الاستخدام «يُمنع نسخ أو نقل محتويات الموقع» و«الموقع الإلكتروني متاح لاستخدامك الشخصي»: عدم تنزيل أو إعادة استضافة ملفات PDF (regulation1.pdf/regulation2.pdf) أو نشر HTML/محتوى كامل من sais.gov.sa علنًا دون إذن خطي مسبق من الهيئة؛ الاكتفاء بالرابط الرسمي والبيانات الوصفية/مقتطف قصير مع الإسناد إلى «الهيئة العليا للأمن الصناعي (HASI)» وعدم الإيحاء برعاية رسمية
- إبقاء insecure_fallback صريحًا ومسجلًا لكل مضيف بدل السقوط الصامت إلى curl -k (رغم أن sais.gov.sa يجتاز TLS طبيعيًا حاليًا)، وعدم إضافة أي headers/تجاوزات غير ضرورية
- تسجيل مخالفة بوادر 8(b)/8(a) كمسألة GLOBAL/SHARED ضمن تدقيق id=bawadir وإيقاف/تصحيح bawadir_probe.py ونشر لقطة/مشتقات _data/bawadir_window.json وفق تدقيق بوادر (لا تؤثر في حكم hasi)

**Mitigations:**
- إبقاء الحصد على صفحتي HTML الثابتتين المسموحتين في البروفايل فقط (/ar/regulations-ar.html و/ar/news-main-ar.html) وعدم تفعيل أي endpoint آخر أو API أو sitemap/RSS غير موجود
- عدم تنزيل PDFs أو تخزين HTML كامل في الأرشيف؛ الروابط في discovered فقط وEXCLUDE_EXT في inspect_websites.py يستبعد .pdf، وinspection_state يخزن hash/عنوان/حجم فقط
- الوتيرة منخفضة: كاش 900 ثانية، retries=1، معالجة متسلسلة لمصادر الجهة، 12 خيطًا على مستوى جميع الجهات، وعدم وجود CAPTCHA/تسجيل دخول/تجاوز WAF أو TLS غير متحقق
- في حال إضافة أي عنصر hasi مستقبلي: الإبقاء على رابط المصدر الرسمي وإسناد «الهيئة العليا للأمن الصناعي (HASI)» ومقتطف/بيانات وصفية محدودة فقط، والرجوع إلى الهيئة (info@hcis.gov.sa كما في تذييل الموقع) قبل أي أرشفة كاملة أو نشر تجاري
- الإبقاء على سلوك hasi مستقلًا عن مجمّع بوادر وعدم الاعتماد على لقطة بوادر كمصدر نشر لمحتوى الهيئة، ومراجعة robots.txt دوريًا لأنه قد يتغير من HTML 200 إلى ملف صالح بقواعد

Details: [`docs/tos/hasi.md`](tos/hasi.md)

### `hrc` — هيئة حقوق الإنسان

فُحصت المصادر الرسمية لهيئة حقوق الإنسان (hrc) على hrc.gov.sa: بروفايل fetch_profiles/hrc.json (أخبار HTML وRSS وإستراتيجيات وسياسات ومركز المعرفة مع ترويسة Cookie: TSPD_101)، ومدخل hrc في authorities.json، وخلاصة hrc_rss في feeds.json، ومكوّن المجمّع المشترك bawadir.io (23 عنصر hrc في bawadir_window.json). robots.txt الرسمي يعيد HTTP 200 text/plain (67 bytes) بسياسة User-agent: * وDisallow فارغ وSitemap فقط، بلا أي Disallow ولا Crawl-delay، لذا فكل المسارات المستخدمة مسموحة وفق RFC 9309. صفحة شروط الاستخدام /website/terms-of-use لا تمنع الحصد/الزحف الآلي صراحةً، لكنها تحظر اعتراض التشغيل الصحيح وفرض حمل غير معقول، وتقصر الموقع على الاستخدام الشخصي، وتمنع البيع/الترخيص/التعديل/النسخ/إعادة الطبع/التحميل/الإعلان/النقل/التوزيع/العرض العلني/الأعمال المشتقة للجمهور أو لأغراض تجارية دون موافقة مسبقة، مع استثناء الاقتباس للأغراض العلمية والبحثية ونشر الوعي بشرط الإحالة إلى الموقع. الأرشيف الحالي لا يعيد استضافة أي محتوى hrc (0 عنصر في circulars.json وmanual_items.json وfeeds_window.json)، فلا توجد إعادة نشر علنية حالية. المخاطر المتبقية: كوكي TSPD_101 المضمّنة في البروفايل منتهية وتعيد صفحة تحدّي F5 بحجم 5774/5791 بايت، والاعتماد على حل تحدّي F5 في متصفح ثم إعادة إرسال الكوكي عبر curl، وUser-Agent مزيف (Chrome 122) غير وصفي، وعدم فحص robots/Crawl-delay برمجيًا، وعدم كشف common.is_blocked_page لصفحتَي تحدّي TSPD و«Request Rejected»، وإمكانية TLS -k عبر insecure_fallback الحالي، وقيد إعادة النشر. وتُسجَّل مخالفة شروط bawadir.io (البند 8b) للحصد الآلي كمسألة GLOBAL/SHARED لا تحدد حكم hrc لوجود بروفايل رسمي مباشر.

**Required changes:**
- الاكتفاء بالربط إلى المصدر الرسمي مع الإسناد الصريح (هيئة حقوق الإنسان + رابط الصفحة/الوثيقة) وعدم إعادة نشر ملفات PDF أو لقطات HTML كاملة لـ hrc علنًا إلا ضمن استثناء الاقتباس العلمي/البحثي/نشر الوعي بشرط الإحالة أو بعد موافقة مسبقة من الإدارة العامة لتقنية المعلومات بالهيئة؛ أي سند مستقبلي يجب أن يكون رابطًا ومقتطفًا وصفيًا فقط.
- التوقف عن الاعتماد على كوكي TSPD_101 منتهٍ/مُلصق يدويًا وعن حل تحدّي F5/TSPD في متصفح ثم إعادة إرساله عبر curl؛ استبدال ذلك بطلب رسمي من الهيئة للوصول/السماح أو الاعتماد على مصدر عام رسمي قابل للجلب دون تجاوز WAF، وعدم تحديث الكوكي يدويًا كحل دائم.
- استبدال User-Agent المتصفح المزيف (Chrome 122) في common.py والبروفايل بوكيل وصفي مثل t3meem-archive/1.0 (+contact)، وتجنب التظاهر بمتصفح/بصمة غير حقيقية.
- إضافة فحص برمجي لـ robots.txt واحترام Crawl-delay/تأخير مهذب قبل الطلبات في common.fetch_page، مع تسجيل نتيجة الفحص، وتوسيع كشف الحجب في common.is_blocked_page ليشمل F5/TSPD (bobcmn) و«Request Rejected» حتى لا تُعد صفحات التحدي نجاحًا.
- تقييد insecure_fallback في common.py بحيث لا يُسمح بـ curl -k تلقائيًا إلا باستثناء موثق ومُسجّل؛ TLS الحالي لـ hrc يتحقق دون -k.
- إصلاح inspect_websites.py ليمرر ترويسات البروفايل إلى الصفحات المكتشفة، وإصلاح harvest_feeds.py ليمرر ترويسات/كوكي البروفايل عند وجوده أو تعطيل hrc_rss حتى لا يُعامل تحدي F5 كخلاصة فارغة.
- إيقاف/تعديل سحب bawadir.io الآلي في bawadir_probe.py التزامًا بالبند 8(b) من شروطه (GLOBAL/SHARED)، أو الحصول على إذن مناسب، وعدم الاعتماد على نسخ/إعادة نشر محتواه خارج الاستخدام الداخلي.

**Mitigations:**
- الإبقاء على الأرشيف الحالي خاليًا من إعادة استضافة أي PDF/HTML لـ hrc، والاكتفاء بالروابط الرسمية والبيانات الوصفية والعناوين المختصرة؛ لا توجد عناصر hrc في circulars.json أو manual_items.json أو feeds_window.json.
- حفظ حقل source الرسمي ورابط الوثيقة في كل عنصر مستقبلي، وإضافة إشعار إسناد واضح لهيئة حقوق الإنسان مع رابط الصفحة الرسمية التزامًا بشرط «الاقتباس بشرط الإحالة إلى الموقع».
- الاستفادة من سياسة البيانات المفتوحة للبيانات الإحصائية فقط ضمن حدودها (الإشارة إلى المصدر ورابط البوابة، عدم التحريف، عدم الإيحاء بتأييد الهيئة)، وعدم اعتبارها ترخيصًا لإعادة نشر الأخبار أو الأنظمة أو التعاميم PDF.
- إبقاء الوتيرة منخفضة: كاش 900 ثانية، retries=1، طلبات متسلسلة للجهة، وعدم توسيع الترقيم إلى 25 صفحة دون تأخير وسقف واضح، وعدم إضافة تنزيل تلقائي لملفات PDF أثناء الفحص الدوري.
- مراجعة دورية لـ /website/terms-of-use و/website/open-data وrobots.txt (عبر متصفح أو جلسة رسمية) وأي تحديث للشروط أو الكوكي، وتسجيل النتيجة في _data/sweep_log.json.
- تجنب استخدام واجهات غير موثقة؛ البروفايل الحالي لا يستخدم SharePoint _api ولا Strapi ولا _next/data ولا search proxy، ويُفضّل البقاء على صفحات HTML/RSS الرسمية المعلنة.

Details: [`docs/tos/hrc.md`](tos/hrc.md)

### `hrsd` — وزارة الموارد البشرية والتنمية الاجتماعية

فُحصت مصادر وزارة الموارد البشرية والتنمية الاجتماعية (hrsd) على www.hrsd.gov.sa: بروفايل JSON عبر /api/proxy غير الموثق، وصفحتا HTML للقرارات والإعلانات، وخلاصة RSS في feeds.json، وقائمة الأخبار في authorities.json، إضافةً إلى مكوّني المجمّعات المشتركين bawadir.io وrufof.com اللذين يحتويان عناصر HRSD. robots.txt يعيد HTTP 200 بسياسة User-agent: * وAllow: / فقط بلا أي Disallow ولا Crawl-delay، لذا فكل المسارات المستخدمة مسموحة وفق RFC 9309. صفحة الشروط والأحكام /how-use (والنسخة الإنجليزية /en/how-use) لا تمنع الحصد أو الزحف الآلي صراحةً، لكنها تمنع «اعتراض أو محاولة اعتراض التشغيل الصحيح» وفرض «حمل غير معقول» وتقصر الاستفادة على الاستعمال الشخصي وغير الربحي مع الإسناد، وتمنع النسخ/النقل/إعادة الطبع/التحميل/التوزيع/العرض العلني للجمهور أو للأغراض التجارية دون موافقة خطية مسبقة. لا يوجد حاليًا أي سند HRSD في الأرشيف (0 عنصر في circulars.json وmanual_items.json، وخلاصة feeds_window روابط فقط)، فلا توجد إعادة استضافة فعلية. المخاطر المتبقية: استدعاء واجهة /api/proxy الداخلية غير الموثقة، وترويسة User-Agent متصفح Chrome مزيفة، وغياب فحص robots/Crawl-delay برمجيًا وسقوط TLS غير الآمن في common.py، واحتمال إعادة نشر PDF/HTML مستقبلًا رغم قيد الحقوق. كما تُسجَّل مخالفة شروط bawadir.io (البند 8b) وrufof.com (البند 6) للحصد الآلي كمسألة GLOBAL/SHARED لا تحدد حكم hrsd لوجود مكشطة رسمية مباشرة.

**Required changes:**
- الاكتفاء بالربط إلى المصدر الرسمي مع الإسناد الصريح (وزارة الموارد البشرية والتنمية الاجتماعية + رابط البوابة/الوثيقة) وعدم إعادة نشر ملفات PDF أو لقطات HTML كاملة علنًا لمحتوى hrsd إلا بعد موافقة خطية مسبقة من الوزارة؛ أي إضافة مستقبلية لسندات hrsd يجب أن تكون روابط ومقتطفات وصفية فقط.
- استبدال User-Agent المتصفح المزيف في common.py والبروفايل بوكيل وصفي مثل t3meem-archive/1.0 (+contact).
- إضافة فحص برمجي لـ robots.txt واحترام Crawl-delay/تأخير مهذب قبل الطلبات في common.fetch_page، وتسجيل نتيجة الفحص.
- تقييد insecure_fallback في common.py بحيث لا يُسمح بـ curl -k تلقائيًا إلا باستثناء موثق ومُسجّل؛ TLS الحالي لـ hrsd يتحقق دون -k.
- تخفيض الاعتماد على واجهة /api/proxy الداخلية غير الموثقة: استخدام صفحات HTML الرسمية و/أو خلاصة RSS كمصدر أساسي أو موثق، وعدم زيادة معدل الصفحات (0..6) دون تأخير وسقف واضح.
- إيقاف/تعديل سحب bawadir.io وrufof.com الآلي في bawadir_probe.py وwatch_indexes.py التزامًا بشروطهما (GLOBAL/SHARED)، أو الحصول على إذن مناسب.

**Mitigations:**
- الإبقاء على الأرشيف الحالي خاليًا من إعادة استضافة أي PDF/HTML لـ hrsd، والاكتفاء بالروابط الرسمية والبيانات الوصفية والعناوين المختصرة.
- حفظ حقل source الرسمي ورابط الوثيقة في كل عنصر مستقبلي، وإضافة إشعار إسناد واضح للوزارة مع رابط الصفحة الرسمية.
- الاستفادة من سياسة البيانات المفتوحة للبيانات الإحصائية فقط ضمن حدودها (عدم التحريف، الإشارة إلى رابط البوابة، عدم الإيحاء بالصفة الرسمية)، وعدم اعتبارها ترخيصًا لإعادة نشر القرارات/التعاميم PDF.
- إبقاء الوتيرة منخفضة: كاش 900 ثانية، retries=1، طلبات متسلسلة للجهة، وعدم إضافة تنزيل تلقائي لملفات PDF أثناء الفحص الدوري.
- مراجعة دورية لـ /how-use وrobots.txt وأي تحديث للشروط وتسجيل النتيجة في _data/sweep_log.json.

Details: [`docs/tos/hrsd.md`](tos/hrsd.md)

### `infath` — مركز الإسناد والتصفية (إنفاذ)

robots.txt على infath.gov.sa يعيد HTTP 200 بقاعدة User-agent: * / Allow: / وبلا Disallow أو Crawl-delay، وجميع المسارات المستخدمة (صفحات الأخبار والأنظمة واللوائح وsitemap.xml وملفات PDF المكتشفة) مسموحة وفق RFC 9309 longest-match. لا تمنع شروط الاستخدام الآمن صراحةً scraping/crawling/robots، لكنها تقيّد النسخ/إعادة الإنتاج/إعادة البيع، والاستخدام التجاري بلا ترخيص، والربط بغير الصفحة الرئيسية دون مراجعة/تواصل، وتحميل كميات كبيرة، واتفاقية مستوى الخدمة تمنع نسخ أو استخدام محتوى الموقع لأغراض تجارية أو شخصية دون إذن. لا يوجد حاليًا أي عنصر infath مؤرشف أو معاد استضافته في الأرشيف (0 في circulars.json/manual_items/assets)، والاستدعاء الفعلي محدود بفحص inspect_websites/probe_authorities/verify_site_profile عبر common.py (كاش 900s، retries=1) مع UA متصفح مزيف وترويسة البروفايل User-Agent: Mozilla/5.0، وبلا فرض برمجي لـ robots/Crawl-delay، مع insecure_fallback (-k) غير مستخدم فعليًا لأن TLS متحقق. تظهر infath أيضًا في لقطة بوادر (8 عناصر) وفي شروط بوادر 8(b) مخالفة GLOBAL/SHARED مسجلة في تدقيق bawadir ولا تحدد حكم infath.

**Required changes:**
- استبدال common.UA المزيف (Chrome/122) وBROWSER_HEADERS وإزالة ترويسة «User-Agent: Mozilla/5.0» من _data/fetch_profiles/infath.json بوكيل وصفي مثل «t3meem-archive/1.0 (+URL/contact)»؛ الموقع يستجيب HTTP 200 لوكيل التدقيق الوصفي t3meem-tos-audit/1.0 ولا يبدو أنه يشترط UA متصفح.
- تعطيل insecure_fallback (curl -k) افتراضيًا في common.fetch_page أو جعله صريحًا اختياريًا بعد تسجيل الخطأ؛ الاختبار الحي يثبت TLS سليم (ssl_verify_result=0، tls_insecure=false) فلا حاجة لأي -k لـ infath.gov.sa.
- إضافة فحص robots.txt وفق RFC 9309 (مطابقة UA + longest-match) واحترام Crawl-delay برمجيًا في common.fetch_page أو طبقة يستدعيها inspect_websites.py/verify_site_profile.py/probe_authorities.py قبل أي جلب؛ حاليًا لا يوجد أي فحص برمجي. robots الحالي Allow: / بلا Crawl-delay لكن يجب ألا يعتمد السماح على فحص يدوي.
- عدم إعادة استضافة ملفات PDF/HTML كاملة من infath.gov.sa أو نشر كميات كبيرة/مقتطفات واسعة في الأرشيف العام دون ترخيص/إذن من إنفاذ؛ الالتزام بقيود شروط الاستخدام واتفاقية مستوى الخدمة (النسخ/إعادة الإنتاج/إعادة البيع/الاستخدام التجاري/الربط بغير الصفحة الرئيسية) والاكتفاء بالبيانات الوصفية والرابط الرسمي مع إسناد واضح عند إضافة أي عنصر infath مستقبلي، والتواصل مع info@infath.gov.sa لأي استخدام للمحتوى غير الربط بالصفحة الرئيسية.

**Mitigations:**
- الإبقاء على الوتيرة المنخفضة الحالية: لا حاصد مخصص لـ infath، 3 مصادر بروفايل + حتى رابطين مكتشفين لكل تشغيل يومي، كاش 900s، retries=1، timeout 20-35s، وThreadPoolExecutor(12) مشترك بين كل الجهات؛ تجنب أي حاصد متزامن/ضخم أو تنزيل كميات كبيرة التزامًا ببند عدم إثقال الخادم وبند عدم تحميل كميات كبيرة.
- الاكتفاء حاليًا بالبيانات الوصفية/الروابط وعدم وجود أي PDF/HTML من infath في الأرشيف (0 عنصر)؛ عند أي أرشفة مستقبلية إبقاء رابط المصدر الرسمي وإسناد «مركز الإسناد والتصفية (إنفاذ)» وعدم تعديل المحتوى أو استخدامه تجاريًا.
- توثيق أن الجلب الحالي يقتصر على صفحات HTML عامة وsitemap.xml الرسمي المعلن في robots ولا يستخدم تسجيل دخول apirp.infath.gov.sa ولا CAPTCHA/paywall/WAF bypass ولا نقاط API داخلية (_api/_next/data/Strapi/search proxy)، مع مراقبة أي تغيير في robots.txt أو الشروط.
- تسجيل مخالفة شروط bawadir.io (البند 8(b) و8(a)) كمسألة GLOBAL/SHARED ومتابعة إصلاح bawadir_probe/lقطتها ضمن تدقيق id=bawadir؛ لا تُستخدم لتحديد حكم infath الحالي.
- إعادة تدقيق هذا الملف عند أي تغيير في robots.txt أو شروط الاستخدام/اتفاقية مستوى الخدمة أو عند إضافة عناصر infath إلى الأرشيف العام.

Details: [`docs/tos/infath.md`](tos/infath.md)

### `kacst` — مدينة الملك عبدالعزيز للعلوم والتقنية (KACST)

فُحصت المكشطة الرسمية لموقع مدينة الملك عبدالعزيز للعلوم والتقنية (kacst.gov.sa): البروفايل يستخدم استراتيجية json-api عبر أربعة مصادر ثابتة عامة (app_pages.json وnews_events.json وapp_pages_routes.json وsitemap.xml)، مع 7 روابط PDF مكتشفة تحت /docs/ لا يتضمنها fetch_urls ولا يجلبها أي سكربت. robots.txt يعيد HTTP 200 بلا أي Disallow لأي مسار مستخدم وبلا Crawl-delay. شروط الاستخدام (صفحة terms-and-conditions المضمّنة في app_pages.json) لا تمنع الحصد أو الزحف الآلي صراحةً، لكنها تمنع بيع/نسخ/إعادة طبع/تحميل/نشر/توزيع/عرض محتوى الموقع علنًا أو تحريره للأغراض التجارية دون موافقة خطية مسبقة، وتستثني الأغراض العلمية والبحثية ونشر الوعي بشرط الاقتباس والإحالة إلى الموقع، وتمنع أي تعديل للمحتوى. لا يوجد حاليًا أي سند kacst في الأرشيف العام (circulars.json/manual_items.json) ولا ملفات KACST مُعاد استضافتها، فلا يوجد خرق فعلي. الحكم conditional بسبب غموض بند حقوق النشر (الاقتباس مقابل إعادة النشر الكامل) عند إضافة أي سند مستقبلًا، ولأن common.UA وكيل متصفح Chrome مزيف ولا يوجد فحص برمجي لـ robots/Crawl-delay وسقوط TLS إلى curl -k متاح. كما تُسجَّل مخالفة شروط bawadir.io البند 8(b) كمسألة GLOBAL/SHARED فقط لأن bawadir_probe.py يزور صفحة kacst ضمن 78 جهة (0 نتائج) ولا تُستخدم وحدها لتحديد حكم kacst.

**Mitigations:**
- تغيير User-Agent في common.py (أو عبر ترويسة في بروفايل kacst) إلى وكيل وصفي مثل t3meem-archive/1.0 (+contact) بدلًا من Mozilla/Chrome/122 المزيف.
- إضافة قراءة برمجية لـ robots.txt وتطبيق RFC 9309 وCrawl-delay وRetry-After قبل الطلبات في common.fetch_page، مع تسجيل نتيجة الفحص وعدم متابعة 429/403.
- تقييد insecure_fallback أو تسجيل سبب السقوط إلى curl -k لكل مضيف؛ على kacst الشهادة صحيحة ولا حاجة إلى -k.
- عند أرشفة أي تعميم KACST مستقبلًا: الإبقاء على رابط المصدر الرسمي وإسناد «مدينة الملك عبدالعزيز للعلوم والتقنية» وعدم تعديل النص؛ تفضيل الاقتباس/الربط الرسمي على إعادة نشر PDF/HTML كامل إلى أن يُحصل على إذن كتابي مسبق أو يتضح نطاق استثناء البحث/نشر الوعي.
- الاستمرار في الاعتماد على ملفات JSON/XML الرسمية العامة فقط وعدم استدعاء /api/ أو /backend/ أو /cms/ أو /search-result المحظورة في robots.txt، وعدم إضافة endpoints داخلية غير معلنة.
- إبقاء الوتيرة منخفضة (كاش 900 ثانية، retries=1، عدم تنزيل PDFs تلقائيًا أثناء الفحص، وعدم تتبع روابط PDF من discovered).
- GLOBAL/SHARED: إيقاف bawadir_probe.py أو الحصول على إذن/Terms تسمح بالحصد الآلي من bawadir.io التزامًا بالبند 8(b).

Details: [`docs/tos/kacst.md`](tos/kacst.md)

### `lcgpa` — هيئة المحتوى المحلي والمشتريات الحكومية

lcgpa.gov.sa خلف F5 WAF وتطبيق Mendix SPA مع تحدي TSPD؛ البروفايل الرسمي يجلب فقط https://lcgpa.gov.sa/sitemap.xml (HTTP 200 application/xml، 10,899 bytes، 114 مسارًا) وهو مسموح في robots.txt وفق RFC 9309 ولا يوجد Crawl-delay. robots.txt يعيد 200 (215 bytes) ويمنع /api/ و/mxapi/ و/login و/admin و/private و/*?session= و/*?token= وهي غير مستخدمة. لا توجد خلاصة RSS/Atom ولا مدخل في feeds.json ولا SharePoint/_api أو Next/Strapi/search proxy مستخدم. صفحات Terms_of_Use وUsage_Policy وPrivacy_Policy وOpen_Data مدرجة في sitemap لكن محتواها الحي غير قابل للقراءة عبر curl/المتصفح (هيكل SPA + تحدي TSPD وPOST /xas/ يرد Request Rejected)؛ نسخة Wayback الرسمية لصفحة Usage-Policy القديمة تنص على «Reproduction of this material is prohibited» وقيود ربط مباشر، وسياسة الخصوصية للبيانات الشخصية فقط. الحكم conditional: لا مسار robots محظور مستخدم ولا إعادة استضافة حالية لمحتوى lcgpa (السند الحالي مصدره alwatan.com.sa)، لكن يلزم UA وصفي بدل Chrome/122 المزيف، وفحص robots/Crawl-delay برمجيًا، وتعطيل -k غير المستخدم، وتوضيح/متابعة شروط الاستخدام الحالية، والحذر من حقوق النشر وعدم استخدام /xas/ الداخلي دون توضيح.

**Required changes:**
- استبدال common.UA المزيف (Chrome/122) وترويسات محاكاة المتصفح بوكيل وصفي مثل t3meem-archive/1.0 (+contact/URL) في common.py وبروفايل lcgpa، لأن UA الوصفي أثبت حيًا أنه يعيد 200 application/xml لـsitemap.xml بينما WAF يرفض UA الذي يحتوي curl/ فقط.
- إضافة فحص robots.txt وفق RFC 9309 (مطابقة User-agent + longest-match) واحترام Crawl-delay برمجيًا قبل الطلبات في common.fetch_page مع تعميمها على inspect_websites.py وverify_site_profile.py وprobe_authorities.py.
- تقييد/تعطيل insecure_fallback (curl -k) لمضيف lcgpa.gov.sa لأن TLS يتحقق بنجاح (ssl_verify_result=0)، ومنع السقوط الصامت إلى اتصال غير متحقق.
- متابعة يدوية لصفحات Terms_of_Use/Usage_Policy/Privacy_Policy/Open_Data الحالية المحجوبة بـTSPD/رفض /xas/ للحصول على نسخة شروط حالية موثقة، وعدم استخدام /xas/ الداخلي أو جلسات/تحديات TSPD لحصد المحتوى قبل توضيح الشروط والسماح.
- عدم إعادة استضافة ملفات PDF أو لقطات HTML كاملة من lcgpa.gov.sa في المستودع العلني دون إذن؛ الاكتفاء بالبيانات الوصفية والروابط الرسمية مع إسناد الجهة، وعدم تجاوز قيود الربط المباشر في سياسة الاستخدام القديمة.
- إصلاح/توثيق استخراج sitemap namespaced (<ns1:url><ns1:loc>) إن أريد حصد مسارات الأقسام فعليًا من sitemap.xml مع الالتزام بالوتيرة المهذوبة.

**Mitigations:**
- الإبقاء على طلب sitemap.xml واحد فقط لكل دورة (~10.9KB) مع كاش 900s وretries=1 وtimeout 20s وعدم تحميل PDFs أو تتبع 114 مسارًا من sitemap.
- الاحتفاظ بروابط المصدر الرسمي lcgpa.gov.sa وإسناد واضح لهيئة المحتوى المحلي والمشتريات الحكومية في أي عنصر مستقبلي، وعدم الإيحاء برعاية أو استخدام تجاري.
- الاكتفاء حاليًا بجلب sitemap.xml المسموح فقط وعدم استدعاء /xas/ أو /mxapi/ أو /api/ أو /filetransfer/ أو أي مسار داخلي محجوب.
- إبقاء TLS متحققًا عاديًا دون -k والاكتفاء بطلبات GET عامة دون ترويسات تجاوز أو CAPTCHA/login/paywall.
- مراجعة دورية لـrobots.txt والشروط الحالية (Terms_of_Use/Usage_Policy/Privacy_Policy/Open_Data) وتحديث البروفايل عند توفر نصها أو صدور سياسة وصول آلي/API.

Details: [`docs/tos/lcgpa.md`](tos/lcgpa.md)

### `mcit` — وزارة الاتصالات وتقنية المعلومات (MCIT)

فُحص موقع وزارة الاتصالات وتقنية المعلومات (mcit.gov.sa) عبر البروفايل الرسمي html-section والإدراج والسكربتات المشتركة، مع تحقق حي في 2026-12-26. robots.txt على mcit.gov.sa يعيد HTTP 200 text/plain ويسمح بجميع المسارات المستخدمة (صفحات الأنظمة والأخبار والإصدارات وsitemap.xml وروابط PDF) وفق RFC 9309 longest-match ولا يعلن Crawl-delay؛ www.mcit.gov.sa يعيد صفحة تحدي F5/BigIP بصيغة HTML ورمز 200 بدل robots. صفحة شروط الاستخدام الرسمية موجودة (عربي/إنجليزي) ولا تمنع الحصد الآلي أو الزحف صراحةً، لكنها تحظر الاعتراض على التشغيل والأحمال غير المعقولة، وتقيد بيع/نسخ/استنساخ/إعادة طبع/تحميل/توزيع/عرض المحتوى دون موافقة خطية مسبقة، مع استثناء الاقتباس للأغراض العلمية والبحثية ونشر الوعي المجانية بشرط الإحالة إلى البوابة، وتمنع أي تعديل للمحتوى، وتذكر «جميع الحقوق محفوظة ... 2026 ©». الأرشيف الحالي لا يحتوي أي سند أو ملف من mcit (0 في circulars.json وmanual_items.json ولا assets) والبروفايل link-only، فلا يوجد فعل إعادة نشر مخالف قائم. الحكم conditional بسبب قيود حقوق النشر/الاقتباس، واستخدام UA متصفح مزيف، وغياب فحص robots/Crawl-delay برمجيًا، ووجود insecure_fallback (curl -k) افتراضي مع أن TLS سليم، ومشكلة أن رابط الإدراج www يعيد تحدي WAF برمز 200 لا يلتقطه الفحص. تُسجَّل مخالفة شروط bawadir.io (البند 8) كمسألة GLOBAL/SHARED لأن mcit يظهر ضمن 78 جهة في مجمّع بوادر (177 إصدارًا في الصفحة الحية، 0 داخل نافذة اللقطة المحلية) ولا تحدد حكم mcit لوجود بروفايل رسمي مباشر.

**Required changes:**
- إبقاء mcit ضمن حدود الاقتباس المسموح: الاكتفاء بالبيانات الوصفية (العنوان/التاريخ/النوع) ورابط المصدر الرسمي mcit.gov.sa مع إحالة واضحة إلى البوابة، وعدم إعادة استضافة ملفات PDF الكاملة أو لقطات HTML أو نص مستخرج منشور علنًا أو تعديل المحتوى دون موافقة خطية مسبقة من إدارة بوابة الوزارة؛ أي استخدام تجاري أو إعادة توزيع يتطلب إذنًا كتابيًا مسبقًا.
- استبدال common.UA المزيف (Chrome/122) وترويسات محاكاة المتصفح بوكيل وصفي مثل «t3meem-archive/1.0 (+contact/URL)» وإزالة التمويه غير الضروري، بعد التحقق من أن mcit.gov.sa يستجيب لوكيل وصفي (robots يستجيب 200 لوحده).
- إضافة فحص robots.txt وفق RFC 9309 (مطابقة UA + longest-match) واحترام Crawl-delay برمجيًا قبل جلب أي مسار في common.fetch_page وتعيممه على inspect_websites.py وverify_site_profile.py وprobe_authorities.py؛ robots الحالي يسمح بكل المسارات وبلا Crawl-delay لكن يجب ألا يعتمد ذلك على الفحص اليدوي.
- تعطيل أو تقييد insecure_fallback (curl -k) لمضيف mcit.gov.sa لأنه يتحقق بنجاح (ssl_verify_result=0، tls_insecure=false)، ومنع السقوط الصامت إلى -k عالميًا.
- تصحيح رابط الإدراج/الفحص لاستخدام https://mcit.gov.sa/ar (بدون www) بدل https://www.mcit.gov.sa/ar، وتشديد is_blocked_page ليكتشف صفحات تحدي F5/BigIP الكبيرة (TSPD/bobcmn/بلا عنوان) حتى لا تُسجَّل كنجاح في probe_authorities.py أو inspection_state.json.
- إبقاء الوتيرة منخفضة وإضافة مهلة/حد معدل مهذب لكل مضيف (الاكتفاء بصفحات HTML الرسمية الأربعة وعدم تنزيل PDF أثناء الفحص الدوري، مع الإبقاء على كاش 900s وretries=1 وtimeout 20–25s وfollow≤2).
- مراجعة شروط الاستخدام وسياسة البيانات المفتوحة دوريًا وتوثيق أي طلب إذن/توضيح من الوزارة بخصوص الأرشفة الآلية والنشر؛ وعدم استخدام أي محتوى mcit لتدريب النماذج أو الإيحاء برعاية الوزارة.
- GLOBAL/SHARED: إيقاف bawadir_probe.py أو الحصول على إذن كتابي من bawadir.io، وعدم نسخ/إعادة توزيع محتوى bawadir خارج الاستخدام الداخلي وعدم استخدامه لتدريب نماذج AI؛ يُعالج في التدقيق المخصص لـ bawadir ولا يغيّر حكم mcit.

**Mitigations:**
- البروفايل الحالي link-only ويحفظ روابط الصفحات وPDF والأخبار كمراجع فقط؛ الأرشيف لا يحتوي أي عناصر أو ملفات mcit (0 في circulars.json وmanual_items.json ولا assets) فلا إعادة استضافة أو تعديل قائم الآن.
- طلبات الفحص محدودة بأربعة عناوين fetch_urls (ثلاث صفحات HTML + sitemap.xml) مع كاش 900s وretries=1 وtimeout 20–25s وfollow≤2، ولا تُنزَّل ملفات PDF في inspect_websites.py أو verify_site_profile.py.
- TLS متحقق عادي دون -k (ssl_verify_result=0) ولا تُستخدم ترويسات تجاوز أو CAPTCHA/login/paywall أو نقاط API داخلية؛ يُبقى GET العام فقط.
- الإسناد الواضح «وزارة الاتصالات وتقنية المعلومات — mcit.gov.sa» وحفظ رابط المصدر الرسمي لأي عنصر مستقبلي، والامتناع عن أي استخدام تجاري أو إيحاء برعاية الوزارة، والالتزام بحد الاقتباس بشرط الإحالة.
- عدم نشر أي PDF أو HTML كامل أو نص مستخرج من mcit في المستودع العلني ما لم يوجد إذن كتابي مسبق؛ الاكتفاء بالوصف والرابط الرسمي إلى أن يُحسم الإذن/التوضيح مع الوزارة.
- إعادة التدقيق عند أي تغيير في robots.txt أو شروط الاستخدام أو عند إضافة تنزيل/أرشفة فعلية لـ mcit، واستخدام non-www في الإدراج وتشديد كشف WAF.
- الاحتفاظ بلقطة bawadir للاستخدام الداخلي فقط لحين معالجة التدقيق المخصص للمجمّع.

Details: [`docs/tos/mcit.md`](tos/mcit.md)

### `mda` — هيئة تطوير منطقة المدينة المنورة (MDA)

تدقيق حي لموقع هيئة تطوير منطقة المدينة المنورة (mda.gov.sa / www.mda.gov.sa) أظهر أن robots.txt (HTTP 308 من mda.gov.sa إلى www.mda.gov.sa ثم HTTP 200، 111 بايت) يحجب فقط /api/ و/Error/ و/search ولا يوجد Crawl-delay؛ جميع المسارات المستخدمة فعليًا في البروفايل (html-listing: /ar/news و/ar/ads و/files/Regulations.pdf و/ar/home/GetNewsHtml وصفحات التفاصيل /ar/news/details/<id>) والجذر / مسموحة وفق RFC 9309. شروط الاستخدام الرسمية (/ar/pages/termsandconditions و/en/pages/termsandconditions، HTTP 200) لا تحظر الحصد الآلي صراحةً، لكنها تقيّد الاستخدام للاستخدام الشخصي وغير الربحي مع الإسناد، وتمنع الاعتراض/الحمل غير المعقول، وتمنع النسخ/الاستنساخ/إعادة الطبع/التحميل/النشر/النقل/التوزيع/العرض العلني للمواد للجمهور أو للأغراض التجارية إلا بموافقة خطية مسبقة، وتمنع استنساخ الصور/الرسومات دون موافقة. الأرشيف الحالي لا يعيد استضافة أي PDF/HTML لـ mda (0 عناصر في circulars.json/manual_items.json ولا مجلد assets) لكن المخاطر قائمة: UA متصفح Chrome/122 مزيف، لا فحص برمجي لـ robots/Crawl-delay، insecure_fallback (-k) موجود افتراضيًا وإن لم يُستخدم لأن TLS يتحقق، ونقطة /ar/home/GetNewsHtml غير موثقة في sitemap. كما تُسجَّل مخالفة مشتركة GLOBAL/SHARED لشروط بوادر (mda مدرج في كتالوج 78 جهة وفي تغطية auth:mda بصفر عناصر داخل النافذة) دون أن تحدد حكم mda لوجود بروفايل رسمي مباشر. الحكم conditional مع إصلاحات ومتابعة موثقة.

**Required changes:**
- استبدال common.UA المزيف (Chrome/122) وBROWSER_HEADERS بوكيل وصفي صادق مثل «t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem; contact)» وإزالة محاكاة المتصفح؛ mda.gov.sa يستجيب HTTP 200 لوكيل التدقيق الوصفي.
- إضافة فحص robots.txt وفق RFC 9309 (مطابقة UA + longest-match + قواعد Allow/Disallow) واحترام Crawl-delay برمجيًا في common.fetch_page أو طبقة تُستدعى قبل أي جلب من inspect_websites.py/verify_site_profile.py/probe_authorities.py؛ تخطي/رفض أي مسار Disallowed تلقائيًا، وعدم الاعتماد على الفحص اليدوي فقط. حالياً /api/ و/Error/ و/search محجوبة ويجب ألا تُستخدم مستقبلًا.
- تعطيل insecure_fallback (curl -k) افتراضيًا في common.fetch_page أو جعله صريحًا اختياريًا بعد تسجيل سبب الاستخدام؛ TLS لـ mda.gov.sa وwww.mda.gov.sa وcms.mda.gov.sa يتحقق سليمًا (ssl_verify_result=0) فلا حاجة لأي -k.
- عدم إعادة استضافة أو نشر ملفات PDF/HTML كاملة أو صور من mda.gov.sa/cms.mda.gov.sa علنًا دون موافقة خطية مسبقة من الهيئة التزامًا ببنود النسخ/الاستنساخ/التحميل/النشر/التوزيع/العرض العلني/استنساخ الصور؛ الاكتفاء بالبيانات الوصفية ورابط المصدر الرسمي مع الإسناد الظاهر وعدم تعديل المحتوى، ومراجعة أي إضافة مستقبلية لمقتطفات أو نسخ محفوظة مع مراعاة حقوق طرف ثالث في الأخبار الصحفية.
- توثيق /ar/home/GetNewsHtml كنقطة HTML غير مدرجة في sitemap.xml أو إزالتها من fetch_urls/الاكتفاء بـ /ar/news؛ وربط ذلك بحد الحمل غير المعقول عبر عدم جلب /files/Regulations.pdf (6.5MB) تلقائيًا في كل فحص دوري (جعله اختياريًا/موسميًا) وإضافة فاصل/حد معدل لكل مضيف إن تعددت الطلبات.
- معالجة مخالفة شروط بوادر ضمن تدقيق id=bawadir (إيقاف bawadir_probe.py/الوصول الآلي أو الحصول على إذن كتابي من hello@bawadir.io)؛ مخالفة GLOBAL/SHARED لا تُنسب لحكم mda لكن يجب تتبعها في تدقيق المجمّع.
- إعادة التدقيق عند أي تغيير في robots.txt أو شروط الاستخدام أو عند إضافة عناصر mda إلى الأرشيف العام.

**Mitigations:**
- الإبقاء على وتيرة الجلب المنخفضة الحالية (~4-6 طلبات لكل فحص لـ mda) مع الكاش 900s وretries=1 وعدم تشغيل حاصد متزامن/ضخم على mda.gov.sa التزامًا ببند الحمل غير المعقول.
- الإبقاء على TLS متحقق (بلا -k فعلي) وعدم استخدام أي تجاوز CAPTCHA/login/paywall/WAF أو ترويسات سرية؛ mda.gov.sa يعمل عبر HTTPS عادي.
- الاكتفاء حاليًا بالمصادر العامة المسموحة في robots (/ar/news و/ar/ads) مع مراقبة /files/Regulations.pdf و/ar/home/GetNewsHtml وعدم جلب cms.mda.gov.sa للصور.
- الإبقاء على الإسناد ورابط المصدر الرسمي لأي مرجع مستقبلي، وعدم تعديل المحتوى، وتجنب أي استخدام تجاري/علني دون موافقة خطية مسبقة.
- اعتماد البيانات الوصفية/الروابط فقط في الأرشيف (لا PDF/HTML/صور معاد استضافتها) ما دام لا توجد موافقة كتابية، وتوثيق ذلك في docs/fetch/mda.md.
- تسجيل مخالفة شروط bawadir (البند 8(b)/(a)) كمسألة GLOBAL/SHARED ومتابعة إصلاحها في تدقيق id=bawadir؛ لا تُستخدم لتحديد حكم mda الحالي.

Details: [`docs/tos/mda.md`](tos/mda.md)

### `mim` — وزارة الصناعة والثروة المعدنية

جميع المسارات النشطة على www.mim.gov.sa (واجهة /api/news، صفحة اللوائح والتقارير وصفحاتها، صفحة الأخبار، وsitemap.xml) مسموحة في robots.txt (Allow: / بلا Crawl-delay)، ولا تمنع سياسة الاستخدام وإخلاء المسؤولية الحصد الآلي صراحةً لكنها تحظر اعتراض التشغيل الصحيح والتحميل الكبير للبنية التحتية وتذييل الموقع يقول «جميع الحقوق محفوظة». المخاطر الرئيسية قابلة للإدارة: مضيف الملفات cdn.mim.gov.sa يعيد robots.txt نصه Disallow: / لكل الوكلاء، بينما docs/fetch/mim.md يأمر بتنزيل PDF من cdn (غير موجود في fetch_urls ولا ينفذه أي سكربت حاليًا)؛ كذلك common.UA متصفح مزيف ولا يوجد فحص برمجي لـ robots/Crawl-delay، ولا توجد إعادة نشر حالية لمحتوى mim. الحكم conditional بشرط إزالة أمر تنزيل PDF من cdn وعدم تفعيله مستقبلًا وتصحيح UA وإضافة احترام robots.

**Required changes:**
- إزالة/تصحيح الخطوة 4 في docs/fetch/mim.md التي تقول «ثم نزّل PDF من cdn.mim.gov.sa» وتوضيح أن robots.txt على cdn.mim.gov.sa هو Disallow: / لكل الوكلاء؛ عدم إضافة أي رابط cdn إلى fetch_urls وعدم جلب أي PDF من cdn آليًا في أي سكربت أو حاصد مستقبلي.
- استبدال User-Agent المزيف Chrome/122 في common.py (وعدم استخدام User-Agent متصفح في أي بروفايل) بمعرّف وصفي يذكر t3meem والغرض وجهة اتصال/رابطًا للمشروع.
- إضافة قراءة robots.txt وتطبيق RFC 9309 (مطابقة UA + longest-match + wildcards) وCrawl-delay برمجيًا قبل الطلبات في common.fetch_page (أو طبقة مشتركة قبل الجلب)، مع تخطي/تسجيل أي مسار Disallowed، واستخدامه في inspect_websites.py وverify_site_profile.py وprobe_authorities.py.
- قبل أي أرشفة مستقبلية لمحتوى mim: الاكتفاء بالبيانات الوصفية والمقتطفات القصيرة والروابط الرسمية مع الإسناد وعدم الإيحاء برعاية رسمية؛ عدم إعادة استضافة PDF كاملة (خاصة من cdn) أو لقطات HTML كاملة دون موافقة كتابية من الوزارة (info@mim.gov.sa / 199001).
- GLOBAL/SHARED: إيقاف bawadir_probe.py أو الحصول على إذن خطي من bawadir.io، وعدم نسخ/إعادة توزيع محتوى بوادر خارج الاستخدام الداخلي.

**Mitigations:**
- الإبقاء على الحجم الحالي المنخفض (5 مصادر فقط لكل دورة/إثبات، كاش 900 ثانية، retries=1، بلا تنزيل PDF تلقائي) وعدم توسيع الزحف.
- الإبقاء على الإسناد الرسمي «وزارة الصناعة والثروة المعدنية» ورابط المصدر الرسمي على www.mim.gov.sa في أي عرض، وعدم تعديل المحتوى أو الإيحاء برعاية رسمية أو استخدام تجاري.
- مراقبة robots.txt وسياسة الاستخدام دوريًا (آخر تعديل للسياسة 2025/10/15) قبل أي تغيير في المسارات أو إضافة مضيف، خصوصًا robots الخاص بـ cdn.mim.gov.sa.
- الاعتماد على واجهة /api/news الرسمية وصفحة اللوائح والتقارير وصفحة الأخبار وsitemap كرموز اكتشاف فقط، وعدم استدعاء واجهات SharePoint _api أو _next/data أو Strapi أو search proxies.
- إبقاء التحقق من TLS مفعّلًا لـ www.mim.gov.sa (يعمل دون -k) وتقييد أي insecure_fallback مستقبلي بدل السقوط الصامت إلى curl -k.
- الاكتفاء بروابط PDF الرسمية للإشارة إلى المستندات دون جلبها من cdn.mim.gov.sa، ومراجعة أي محتوى جديد قبل نشره علنًا.

Details: [`docs/tos/mim.md`](tos/mim.md)

### `misa` — وزارة الاستثمار

فُحصت جميع مصادر وزارة الاستثمار المستخدمة: البروفايل _data/fetch_profiles/misa.json (صفحتا /circulars/ و/ar/circulars/ وروابط PDF المكتشفة)، مدخل misa في _data/authorities.json (https://misa.gov.sa/circulars/)، خلاصتا _data/feeds.json (misa_rss: /feed/ و/ar/feed/)، والسكربتات common.py وinspect_websites.py وverify_site_profile.py وmonitor.py وcoverage_audit.py وharvest_feeds.py وprobe_authorities.py. robots.txt على https://misa.gov.sa/robots.txt يعيد HTTP 200 (text/plain، 83 bytes، آخر تعديل 2026-10-18) ويتضمن User-agent: * وCrawl-delay: 30 وDisallow: /wp-admin/ مع Allow: /wp-admin/admin-ajax.php؛ جميع المسارات المستخدمة (الصفحات، ملفات PDF، الخلاصات، sitemap، WP REST) مسموحة وفق RFC 9309 longest-match لكل UA، ولا يوجد أي مسار Disallowed. لكن السكربتات لا تفحص robots.txt ولا تفرض Crawl-delay: 30، وتصدر عدة طلبات متتالية للصفحة والصفحتين المكتشفتين والخلاصتين في التشغيل نفسه دون انتظار 30 ثانية. شروط الاستخدام الرسمية (PDF، Terms and Conditions الإصدار الثامن 2026 بالعربية والإنجليزية، ورابطها في تذييل الموقع) لا تذكر الزحف/الحصد/الروبوتات/data mining صراحةً، لكنها تقصر البوابة على الاستخدام الشخصي وتمنع اعتراض التشغيل والحمل غير المعقول وتمنع نقل/نسخ محتويات البوابة وبيع/نسخ/استنساخ/إعادة طبع/تحميل/نشر/توزيع/عرض علني أو إنشاء أعمال مشتقة للجمهور أو لأغراض تجارية دون موافقة خطية مسبقة. صفحة البيانات المفتوحة /resources/open-data/ ترخص البيانات المفتوحة فقط (CSV/XLS/JSON/XML) بإسناد وعدم تحريف، وسياسة الخصوصية تخص البيانات الشخصية. الأرشيف لا يحوي أي عنصر أو أصل من misa.gov.sa حاليًا، فلا توجد إعادة استضافة عامة. الحكم conditional بسبب عدم احترام Crawl-delay، وUser-Agent غير الوصفي (مع أن UA وصفيًا يعيد 200)، وقيود الشروط على النسخ/إعادة النشر؛ يمكن إدارة المخاطر بالبقاء link-only/بيانات وصفية والالتزام بفاصل 30 ثانية واستخدام وكيل وصفي.

**Required changes:**
- إضافة فحص robots.txt وفق RFC 9309 في common.fetch_page (تطابق User-Agent + longest-match، مع معالجة 403/404/5xx) وتطبيقه قبل كل طلب في common/inspect_websites/verify_site_profile/probe_authorities/harvest_feeds/monitor، مع تخطي/تسجيل أي مسار Disallowed (لا يوجد حاليًا) واستخدامه كبوابة.
- احترام Crawl-delay: 30 المعلن في robots.txt برمجيًا لكل مضيف: يجب أن يفصل الجالب بين طلبات المتابعة لنفس المضيف بفاصل 30 ثانية على الأقل (أو توزيع/إلغاء الجلب المتسلسل للصفحتين المكتشفتين والخلاصتين في التشغيل نفسه). ملاحظة: Crawl-delay ليس جزءًا من RFC 9309 القياسي لكنه directive معلن من الموقع ويجب احترامه هنا. حتى تعديل common.py، يجب إيقاف/تخفيف inspect_websites.py وharvest_feeds.py عن misa.gov.sa أو إضافة مهلة 30 ثانية يدويًا.
- استبدال common.UA (Chrome/122) وترويسة البروفايل User-Agent: Mozilla/5.0 بوكيل وصفي يحمل اسم الأرشيف وجهة اتصال، مثل t3meem-archive/1.0 (+contact/URL)، وإزالة تكرار User-Agent في البروفايل (الترويسة موجودة في headers العامة وفي headers لكل fetch_url). الاختبار الحي يثبت أن الوكيل الوصفي يعيد HTTP 200 على /circulars/ و/robots.txt و/feed/، فلا حاجة لانتحال متصفح.
- الإبقاء على أرشفة misa بنمط link-only/بيانات وصفية فقط في هذه المرحلة وعدم تنزيل/إعادة نشر ملفات PDF كاملة (5198.pdf أو الدليل أو دليل المستثمر) أو لقطات HTML أو نصوص كاملة علنًا دون موافقة خطية مسبقة من وزارة الاستثمار وفق القسم السادس (نقل/نسخ المحتويات) والقسم الثالث عشر (حقوق الملكية)؛ عند وجود موافقة خطية يُنسب المصدر «وزارة الاستثمار — misa.gov.sa» مع رابط رسمي وعدم التعديل.
- تنقية _data/feeds.json من المعرّف المكرر misa_rss (إما حذف /ar/feed/ المكرر أو جعل المعرّفات فريدة)، وعدم الاعتماد على الخلاصتين لاكتشاف التعاميم لأنها أخبار فقط؛ والتحقق من تحديث الوثائق docs/fetch/misa.md عند أي تغيير.

**Mitigations:**
- الإبقاء على الحجم المنخفض الحالي: 3 طلبات يومية تقريبًا من inspect_websites (صفحة القسم + صفحتا discovery) وطلبا خلاصة من harvest_feeds، مع كاش 900s وretries=1 وtimeout 20-35s وعدم استخدام WAF/CAPTCHA/تسجيل دخول/paywall أو ترويسات خفية؛ هذا يقلل الأثر لكنه لا يعفي من احترام Crawl-delay: 30.
- الاعتماد على inspection_state.json وauthority_probe.json للمقارنة وإبقاء coverage كفحص يدوي auth:misa؛ عدم تنزيل PDFs آليًا وعدم إضافة عناصر إلى الأرشيف.
- إبقاء رابط المصدر الرسمي والإسناد واضحًا («وزارة الاستثمار — misa.gov.sa») في أي عرض مستقبلي، وعدم الإيحاء برعاية رسمية أو استخدام تجاري، وعدم اعتبار سياسة البيانات المفتوحة غطاءً للتعاميم أو الأخبار.
- مراجعة PDFs الشروط والخصوصية وسياسة الاستخدام الآمن دوريًا (تغيير الإصدار/التاريخ) وطلب إذن كتابي من الوزارة إذا لزم الأمر لنشر محتوى كامل أو أتمتة أوسع.
- التحقق الحي أظهر أن UA وصفيًا يعمل بلا انتحال متصفح؛ إذا أعاد الخادم 403/429 لاحقًا فيجب اعتباره رفضًا للوصول الآلي والتوقف/خفض الوتيرة بدل تغيير الترويسات.

Details: [`docs/tos/misa.md`](tos/misa.md)

### `modon` — الهيئة السعودية للمدن الصناعية ومناطق التقنية (مدن)

فُحصت جميع مسارات مدن الحية: البروفايل _data/fetch_profiles/modon.json (خلاصتا RSS العربية والإنجليزية)، ومدخل modon في _data/authorities.json (https://www.modon.gov.sa/)، وملفات _data/feeds.json (لا خلاصة modon)، والسكربتات common.py وinspect_websites.py وverify_site_profile.py وmonitor.py وcoverage_audit.py وprobe_authorities.py. robots.txt على www.modon.gov.sa (وmodon.gov.sa يحوّل إليه) يعيد HTTP 200 ويسمح بكل المسارات (Allow: /) بلا Crawl-delay، فلا يوجد أي مسار مستخدم ممنوع. لا توجد صفحة «الشروط والأحكام» عامة للموقع (المسارات /ar-SA/Terms-of-Use وTerms-and-Conditions وTerms-of-Service وCopyright وDisclaimer كلها HTTP 404)، ولا يرد في سياسة الاستخدام الآمن والخصوصية أو سياسة المشاركة الإلكترونية منع صريح للحصد/الزحف/الروبوتات؛ لكن سياسات الاستخدام والبيانات المفتوحة «شروط إعادة الاستخدام» تلزم بعدم تحريف البيانات أو مصدرها وبالإشارة إلى مدن كمصدر وباستخدام بحثي/علمي غير تجاري، وتذييل الموقع يعلن «جميع الحقوق محفوظة». لا يوجد حاليًا أي عنصر أو ملف من modon.gov.sa في الأرشيف (صفر إعادة استضافة). الحكم conditional بسبب: UA متصفح مزيف، سقوط TLS تلقائي إلى curl -k لأن سلسلة شهادة *.modon.gov.sa ناقصة (ssl_verify_result=20)، غياب فحص robots/Crawl-delay برمجيًا، وغياب شروط عامة صريحة لإعادة نشر محتوى الأخبار/RSS مع قيود إعادة الاستخدام المفتوحة. modon غير موجود في لقطات المجمّعات bawadir/arbiter/rufof.

**Required changes:**
- استبدال User-Agent المزيف Chrome/122 في common.py (أو تمرير UA وصفي خاص بمدن عبر البروفايل) بوكيل واضح مثل t3meem-archive/1.0 (+contact/URL) وعدم انتحال متصفح.
- جعل insecure_fallback صريحًا وقابلًا للضبط لكل مضيف بدل السقوط الصامت إلى curl -k، أو تثبيت السلسلة الوسيطة الصحيحة لشهادة *.modon.gov.sa؛ فمدن حاليًا يفشل تحقق TLS العادي (curl exit 60 / ssl_verify_result=20) ويعتمد على -k في كل طلب.
- إضافة فحص robots.txt برمجيًا وفق RFC 9309 (مطابقة UA وlongest-match ومعالجة 4xx كسماح موثق) واحترام Crawl-delay إن وجد قبل الطلبات في common.fetch_page وكل مستهلكي البروفايل (inspect_websites.py وverify_site_profile.py وprobe_authorities.py)؛ والامتناع عن أي مسار غير مسموح.
- إذا أُضيفت عناصر modon لاحقًا: عدم إعادة نشر HTML/PDF/صور/نصوص RSS الكاملة علنًا دون موافقة أو مراجعة قانونية؛ الاكتفاء بالعنوان والتاريخ ومقتطف قصير ورابط المصدر الرسمي وإسناد «الهيئة السعودية للمدن الصناعية ومناطق التقنية (مدن)» وحفظ إشعار «جميع الحقوق محفوظة»، مع مراعاة شروط إعادة الاستخدام (عدم تحريف البيانات/المصدر، الإسناد، الاستخدام البحثي/العلمي غير التجاري).
- إبقاء الاستخدام على الخلاصات الرسمية العامة فقط (عدم استخدام /api/proxy أو /sitecore/api/graph/edge أو أي GraphQL/بحث داخلي)، وعدم توسيع الجلب إلى صفحات الأخبار الفردية أو الصور/PDF آليًا، والاكتفاء بمصدرين RSS مع الكاش والوتيرة المنخفضة.
- مراجعة سياسات الموقع دوريًا (آخر تحديث للخصوصية 2026-08-26 وللسياسة 2026-08-30) ورصد ظهور صفحة شروط استخدام عامة أو تحديث يقيد الحصد الآلي أو إعادة النشر.

**Mitigations:**
- الوتيرة الحالية مهذبة: مصدران RSS فقط لكل فحص، كاش 900 ثانية، retries=1، timeouts 20–35 ثانية، ومعالجة متسلسلة لمدن؛ الإبقاء على ذلك وعدم رفع التكرار أو إضافة جلب صفحات أخبار فردية/ملفات.
- لا يوجد حاليًا أي محتوى modon في الأرشيف (صفر عناصر/ملفات)، فلا توجد إعادة استضافة أو نشر فعلي؛ الاستمرار في الاكتفاء بالفهرسة/الروابط والإسناد إن أُضيفت عناصر مستقبلًا.
- الاعتماد على الخلاصة الرسمية المنشورة على النطاق نفسه (/ar-SA/api/Rss/RSSNews و/en/api/Rss/RSSNews) والروابط العامة المسموحة في robots؛ عدم استخدام الواجهات الداخلية (GraphQL /api/proxy أو Sitecore edge) أو تجاوز WAF/CAPTCHA/تسجيل الدخول.
- توثيق أن robots.txt يسمح بكل المسارات المستخدمة بلا Crawl-delay، ومراقبة تغيره مستقبلًا؛ عند إضافة فحص robots تلقائي سيبقى الوضع مسموحًا ما دامت القواعد كما هي.
- عند الحاجة إلى إعادة استخدام أوسع أو أرشفة كاملة للأخبار/الوثائق، التواصل مع مدن (info@modon.gov.sa أو DPO@modon.gov.sa) وطلب توضيح/إذن كتابي، والالتزام بالإسناد وعدم التحريف وعدم الاستخدام التجاري وفق «شروط إعادة الاستخدام» و«حرية المعلومات».
- استخدام النص العربي للسياسات كمرجع (سياسة الخصوصية تنص صراحة على أن العربية هي المعتمدة عند الاختلاف) واعتماد روابط المصدر الرسمية بدل الإطارات أو الإيحاء برعاية غير مصرح بها.

Details: [`docs/tos/modon.md`](tos/modon.md)

### `moe` — وزارة التعليم

فُحصت المصادر المباشرة لجهة moe على الموقع الرسمي moe.gov.sa: البروفايل _data/fetch_profiles/moe.json (قائمة المركز الإعلامي /ar/updates-and-media/updates، البحث ?q=تعميم، وsitemap.xml)، وسجل _data/authorities.json، والسكربتات المشتركة التي تجلب الموقع (inspect_websites.py وverify_site_profile.py وmonitor.py وcommon.py وprobe_authorities.py) وcoverage_audit.py. لا توجد خلاصات RSS/Atom لـ moe في _data/feeds.json ولا واجهات JSON/API أو نقاط SharePoint _api أو _next/data أو Strapi أو بحث غير معلن مستخدمة. robots.txt يعيد HTTP 200 (74 bytes) وفيه User-agent: * / Allow: / بلا أي Disallow وبلا Crawl-delay، ووفق RFC 9309 longest-match فإن جميع المسارات المستخدمة مسموحة لكل من common.UA (Chrome 122) وUser-Agent البروفايل (Mozilla/5.0)؛ لكن Sitemap directive يشير إلى portal-new.moe.gov.sa غير القابل للحل عبر DNS بينما الخريطة الفعلية تستخدم https://moe.gov.sa/sitemap.xml ويُعاد كتابة مضيف روابطها. صفحة الشروط والأحكام الرسمية /ar/terms-and-conditions (ونسختها الإنجليزية) وصفحتا الخصوصية والكوكيز متاحة HTTP 200 ولا تمنع صراحةً الحصد الآلي أو الزحف أو البوتات أو تعدين البيانات، لكنها تصف مواد البوابة بأنها للاستخدام الشخصي «كما هي» وغير هادفة للربح، وتذييل الموقع يقول «جميع الحقوق محفوظة لوزارة التعليم © 2026»، وسياسة البيانات المفتوحة تسمح بإعادة استخدام مجموعات البيانات الإحصائية المنشورة على البوابة الوطنية فقط. لا توجد حاليًا أي سندات لـ moe في الأرشيف (_data/circulars.json و_data/manual_items.json) ولا إعادة استضافة PDF/HTML لصفحات الوزارة. المخاطر المتبقية إدارية: User-Agent متصفح مزيف أو غير وصفي، غياب فحص robots/Crawl-delay برمجيًا، وجود insecure_fallback (curl -k) صامت في common.py وإن لم يُستخدم مع moe، واحتمال حقوق النشر إذا أُعيد نشر نصوص/ملفات الوزارة كاملة لاحقًا. لذلك الحكم conditional بلا خرق robots أو بند تعاقدي صريح حالي.

**Required changes:**
- استبدال User-Agent غير الوصفي «Mozilla/5.0» في البروفايل والمزيف Chrome 122 في common.py/probe_authorities.py بوكيل وصفي مثل «t3meem-archive/1.0 (+رابط/بريد التواصل)» قبل أي طلب آلي إلى moe.gov.sa.
- إضافة فحص برمجي لـ robots.txt يطبق RFC 9309 longest-match لكل مضيف ويحترم Crawl-delay؛ منع الطلب إذا كان المسار Disallowed، مع كاش لسياسة robots وتسجيل نتيجة الفحص.
- تقييد insecure_fallback في common.py بحيث لا يُسمح بـ curl -k إلا باستثناء موثق ومسجّل لكل جهة (moe.gov.sa لا يحتاجه) وعدم استخدامه افتراضيًا.
- إضافة تأخير مهذب وحد معدل واضح عند أي اجتياز لصفحات ?page= أو sitemap.xml أو صفحات العناصر (225 صفحة/5,390 تحديثًا)، وتقليل follow أو جعله واعيًا بـ robots.
- عدم إعادة نشر نصوص الأخبار/الإعلانات/التعاميم أو ملفاتها كاملة علنًا دون إذن؛ الاكتفاء برابط المصدر الرسمي canonical والإسناد الوصفي لوزارة التعليم، وإن لزم حفظ لقطة داخلية للتوثيق فتبقى غير منشورة أو بمقتطف مشروع مع إشعار الحقوق.
- تطبيع كل روابط sitemap والعناصر من portal-new.moe.gov.sa إلى https://moe.gov.sa وترميز المسارات العربية، وتوجيه حقل source في أي سند مستقبلي إلى صفحة العنصر الرسمية لا إلى القائمة العامة.

**Mitigations:**
- الإبقاء على الحجم الحالي المنخفض للطلبات: ثلاثة مصادر معلنة في البروفايل فقط + حد أقصى صفحتين مكتشفتين لكل دورة، مع كاش 900 ثانية وretries=1 وتايم أوت 20-35 ثانية.
- حصر الحصد في HTML العلني وsitemap.xml فقط وعدم إضافة أي نقاط API داخلية أو بحث غير معلن أو تجاوز WAF/TLS/CAPTCHA/تسجيل دخول.
- مراجعة دورية لـ robots.txt وصفحات /ar/terms-and-conditions و/ar/privacy-policy و/ar/services/data-and-statistics-center/opendata وتسجيل النتيجة في _data/sweep_log.json.
- إبقاء الأرشيف الحالي بلا أي نسخ PDF/HTML معادة الاستضافة لـ moe.gov.sa، والاكتفاء بالإشارة إلى المصدر الرسمي مع إسناد وزارة التعليم في أي بطاقة مستقبلية.

Details: [`docs/tos/moe.md`](tos/moe.md)

### `mof` — وزارة المالية

فُحصت مصادر وزارة المالية (mof) في _data/fetch_profiles/mof.json وdocs/fetch/mof.md ومدخل mof في _data/authorities.json (_data/feeds.json بلا خلاصة لـ mof) مع السكربتات المشتركة common.py وinspect_websites.py وverify_site_profile.py وmonitor.py وcoverage_audit.py، إضافة إلى تغطية bawadir.io للجهة في _data/bawadir_window.json (8 عناصر regulator=mof). robots.txt على www.mof.gov.sa يعيد HTTP 200 (67 بايت) بـ User-Agent: * وDisallow فارغ (كل المسارات مسموحة) وبلا Crawl-delay؛ وكل المسارات المستخدمة (/ar/announcements-and-circulars وترقيم page_number_... و/ar/rules-and-regulation و/w/...) مسموحة وفق RFC 9309. شروط الاستخدام (/ar/terms-of-use و/en/terms-of-use) لا تمنع الحصد الآلي/الزحف/الروبوتات صراحةً، لكنها تقيد إعادة إنتاج مواد الوزارة المملوكة/المرخصة (التصميم والتخطيط والمظهر والرسومات) إلا وفق إشعار حقوق الملكية، وتنبه من «الاستخدام غير المصرح به للموقع»، وتشترط موافقة خطية مسبقة لإضافة رابط إلى الموقع من موقع آخر أو مستند. السلوك المباشر HTML عام فقط وبوتيرة خفيفة (لا PDFs تلقائيًا، كاش 900 ثانية، retries=1)، لكن UA مزيف (Chrome 122)، ولا يوجد فحص برمجي لـ robots/Crawl-delay، وinsecure_fallback=True قد يسقط إلى curl -k صامتًا رغم أن TLS يتحقق حاليًا. الأرشيف العام لا يعيد استضافة أي عنصر من mof.gov.sa حاليًا (0 عنصر في circulars/manual_items/arbiter_items)؛ أما bawadir_probe.py فيخالف شروط bawadir.io (البند 8 يمنع scrape/crawl/automated means) وتغطي لقطته 8 عناصر mof، وهذا خرق GLOBAL/SHARED لا يحدد حكم mof لوجود مكشطة رسمية مباشرة. الحكم conditional مع توصيات إلزامية للمخاطر المذكورة.

**Mitigations:**
- استبدال common.UA (Chrome/122 المزيف) بوكيل وصفي مثل t3meem-archive/1.0 (+contact) وعدم انتحال متصفح، وعدم إضافة ترويسة UA تخفي الهوية.
- إضافة فحص برمجي لـ robots.txt في common.fetch_page يطبق RFC 9309 longest-match وCrawl-delay قبل الجلب، مع تسجيل/تخطي أي مسار محظور ومراقبة تغييرات robots.txt دوريًا (حاليًا كل المسارات مسموحة وبلا Crawl-delay).
- تقييد insecure_fallback في common.py وتسجيل سبب أي استخدام لـ curl -k لكل مضيف بدل السقوط الصامت؛ والإبقاء على تحقق TLS مفعّلًا لـ www.mof.gov.sa (ناجح حاليًا ssl_verify_result=0).
- مراجعة شرط الروابط في شروط الاستخدام (موافقة خطية مسبقة لإضافة رابط إلى الموقع من موقع آخر أو مستند) قبل نشر روابط mof.gov.sa في صفحات الموقع أو المستندات العامة؛ الأفضل طلب إذن كتابي أو تجنب نشر روابط مباشرة للموقع في المواد العامة.
- عند إضافة أي سند من mof.gov.sa مستقبلًا: حفظ source الرسمي ورابط الصفحة/الملف وإسناد «وزارة المالية»، وعدم الإيحاء بالصفة الرسمية؛ الاكتفاء بالرابط/مقتطف قصير أو الحصول على إذن كتابي مسبق قبل إعادة استضافة أي PDF/HTML/لقطة كاملة حذرًا من بند إعادة الإنتاج والاستخدام غير المصرح به.
- الالتزام بشروط البيانات المفتوحة عند استخدام أي ملف من /ar/open-data: عدم التحريف، الإشارة إلى رابط البوابة، وعدم الاستخدام السياسي/غير المشروع/المخالف للأنظمة.
- الإبقاء على الحجم المنخفض والكاش (900 ثانية) وretries=1 وعدم تنزيل PDFs/RAR آليًا أثناء الفحص، وعدم إضافة SharePoint _api أو _next/data أو Strapi أو search proxies أو محاولات تجاوز WAF/CAPTCHA/login.
- عدم توسيع الفهرسة إلى زحف شامل لصفحات /ar/rules-and-regulation/الوثائق أو الترقيم الكامل 27 صفحة دون حاجة؛ إن أُضيف الترقيم مستقبلًا فيجب أن يمر عبر نفس طبقة فحص robots/Crawl-delay وبوتيرة متسلسلة.
- GLOBAL/SHARED: إيقاف bawadir_probe.py أو الحصول على إذن خطي من bawadir.io، وعدم نسخ/إعادة توزيع محتوى بوادر خارج الاستخدام الداخلي التزامًا بالبند 8(a)-(c) من شروطه، ومعالجة ذلك في تدقيق المجمّعات المستقل دون تعليق حكم mof عليه.

Details: [`docs/tos/mof.md`](tos/mof.md)

### `mofa` — وزارة الخارجية

حكم خاص بسكربتات الموقع الرسمي لوزارة الخارجية (mofa): conditional. robots.txt على www.mofa.gov.sa وعلى securitycouncil.mofa.gov.sa يعيد HTTP 200 بنوع text/html (صفحة «الموقع المطلوب غير متاح / Page not found») بلا أي قواعد User-agent/Allow/Disallow/Crawl-delay، لذا فإن جميع المسارات المستخدمة مسموحة وفق RFC 9309 (لا توجد قواعد مسارية). لا يوجد منع صريح للحصد الآلي في الصفحات المتاحة، لكن صفحتي «سياسة الإستخدام» و«سياسة الخصوصية» في التذييل تعيدان صفحة soft-404 (HTTP 200 «عفواً الموقع المطلوب غير متاح»)، ولا توجد شروط استخدام موقع شاملة؛ المتاح فقط سياسة المشاركة الإلكترونية وسياسة الوصول للمعلومات/الخدمات الرقمية (14/06/2026) ولا تتضمنان منعًا للحصد أو إعادة النشر. السكربت يستخدم User-Agent منتحلًا لمتصفح (Chrome 122 في common.py و«Mozilla/5.0» في البروفايل)، ولا تفحص common.py/inspect_websites.py robots.txt أو Crawl-delay إطلاقًا، وتوجد شبكة fallback TLS بـ -k (لم تُحتج live: tls=0)، ويستدعي واجهات SharePoint _api غير الموثقة علنًا مع GUIDs ثابتة. المحتوى موسوم «جميع الحقوق محفوظة 2026» والأرشيف الحالي لا يعيد استضافة أي عنصر mofa. ملاحظة GLOBAL/SHARED: شروط bawadir.io §8(b) تمنع scrape/crawl/robot وأداة bawadir_probe.py تخالفها، لكن mofa يُجلب مباشرة عبر الموقع الرسمي ولا يُعتمد على المجمّع، لذا لا تُغيّر هذه المخالفة حكم mofa (تدقيق bawadir منفصل).

**Required changes:**
- تغيير User-Agent إلى هوية وصفية تحمل اسم t3meem ورابط/بريد تواصل بدل انتحال متصفح في common.UA وheaders البروفايل (وإزالة ترويسات المتصفح المزيفة غير الضرورية)
- إضافة جلب robots.txt قبل الطلبات واحترام قواعد RFC 9309 وCrawl-delay في طبقة الجلب المشتركة (مع أن robots الحالي بلا قواعد) وتسجيل ذلك في common.py/inspect_websites.py
- تعطيل fallback TLS غير الآمن (-k) لنطاق mofa.gov.sa بعد نجاح التحقق TLS، أو قصره على حالات موثقة فقط
- عدم إعادة استضافة PDFs/HTML الخاصة بـ mofa محليًا في الأرشيف (الاكتفاء بالرابط الرسمي والإسناد) أو الحصول على إذن كتابي من الوزارة؛ كما يُطلب توضيح رسمي بخصوص الاستخدام الآلي وواجهات _api
- GLOBAL/SHARED (تدقيق bawadir): إيقاف bawadir_probe.py أو الحصول على إذن من bawadir.io قبل الحصد لأن شروطها §8(b) تمنع الحصد الآلي و§8(a) تمنع إعادة النشر

**Mitigations:**
- الإبقاء على mofa كجهة manual وعدم أتمتة حصد الأخبار/التصريحات؛ استخدام اللوائح الخمس يدويًا مع الإبقاء على source URL الرسمي وإسناد الوزارة
- تقليل الحجم والإبقاء على cache TTL=900s وretry=1 والاكتفاء بـ4 مصادر بروفايل بلا pagination؛ عدم رفع $top أو إضافة جولات كثيفة
- توثيق أن robots.txt غير صالح فعليًا (soft-404) وأن شروط الموقع غير منشورة حاليًا، وإعادة التدقيق فور نشر سياسة استخدام/خصوصية أو تغيير robots
- إبقاء مراقبة يدوية لأي تغيير في robots.txt أو سياسة الاستخدام وإيقاف الجلب الآلي فور ظهور منع صريح
- الامتناع عن تخزين لقطة HTML/PDF كاملة من mofa في المستودع العام؛ الاكتفاء بالبيانات الوصفية والرابط الرسمي

Details: [`docs/tos/mofa.md`](tos/mofa.md)

### `moi` — وزارة الداخلية

فُحصت مكشطة موقع وزارة الداخلية (moi) الرسمية على المضيفين www.moi.gov.sa وmoi.gov.sa (يحوّل www إلى apex): البروفايل _data/fetch_profiles/moi.json وdocs/fetch/moi.md، ومدخل moi في _data/authorities.json، و_data/feeds.json (لا خلاصة RSS/Atom لـ moi)، والسكربتات common.py وinspect_websites.py وverify_site_profile.py وmonitor.py وcoverage_audit.py وprobe_authorities.py. robots.txt يعيد HTTP 200 (4106 bytes) بقاعدة User-agent: * وAllow: / وDisallow: /api/ مع استثناءات Allow صريحة لـ /api/MediaCenter/Documents و/api/MediaCenter/News و/api/Events/GetAnnouncements و/api/DataStatistics/OpenData وغيرها؛ وفق RFC 9309 longest-match جميع المسارات المستخدمة (Documents/News JSON وsitemap.xml وSharePointMedia/GetMediaByURL وPages/newsDetails وصفحات الشروط) مسموحة ولا يوجد Crawl-delay. شروط الاستخدام الرسمية (العربية والإنجليزية) وسياسة إخلاء المسؤولية لا تذكر الحصد أو الزحف أو الروبوتات أو Data Mining صراحةً، لكنها تحظر اعتراض التشغيل أو تحميل البنية التحتية بحمل غير معقول، وتنص صراحةً على أن «caching and links to, and the framing of this Portal or any of its contents are prohibited» وتشترط «تقديم طلب محدد، والحصول على موافقة وزارة الداخلية قبل إنشاء روابط إلكترونية لهذه البوابة»، كما تمنع النسخ/الاستنساخ/إعادة النشر/التحميل/التوزيع/العرض العلني/الاستخدام التجاري دون موافقة خطية مسبقة وتمنع التعديل. الأرشيف الحالي لا يحوي أي عنصر أو PDF/HTML لـ moi (لا إعادة استضافة)، والسلوك منخفض الوتيرة ولا يستخدم تجاوز WAF/TLS/CAPTCHA أو تسجيل دخول، لكن User-Agent في common.py متصفح Chrome 122 مزيف، ولا يوجد فحص برمجي لـ robots/Crawl-delay، وinsecure_fallback=True عام قد يسقط إلى curl -k رغم أن TLS لـ moi يتحقق طبيعيًا، واشتقاق روابط JSON النسبية قد يولّد مسارات /api/MediaCenter/ws=... محظورة إن صار News المصدر الرئيسي. كما تُسجَّل مخالفة GLOBAL/SHARED: bawadir_probe.py يسحب bawadir.io رغم أن شروطها البند 8(b) تمنع scrape/crawl/robot، وmoi يظهر بـ119 عنصرًا في _data/bawadir_window.json؛ لا تحدد هذه المخالفة حكم moi لوجود بروفايل/مكشطة رسمية مباشرة. الحكم conditional مع mitigations وتغييرات موصى بها.

**Required changes:**
- استبدال User-Agent المتصفح المزيف في common.py (Mozilla/5.0 ... Chrome/122.0) بوكيل وصفي صادق مثل t3meem-archive/1.0 (+contact/url)، وإزالة ترويسات التمويه (Accept-Language/Upgrade-Insecure-Requests) حيث لا يحتاجها الموقع.
- إضافة قراءة وتطبيق robots.txt وفق RFC 9309 longest-match وCrawl-delay قبل الطلب في common.fetch_page (مع تخطي/تسجيل أي مسار Disallowed)، وتصحيح اشتقاق الروابط النسبية ws=... في inspect_websites/extract_json_links لمنع توليد أو تتبع /api/MediaCenter/ws=... المحظور تحت Disallow: /api/.
- تقييد/تعطيل insecure_fallback الصامت إلى curl -k في common.py أو قصره على مضيفين موثقين بسلسلة شهادات ناقصة مع تسجيل الاستخدام؛ moi يتحقق TLS بنجاح دون -k.
- قبل نشر أي رابط أو مقتطف أو أرشفة/إعادة استضافة لـ moi، طلب موافقة خطية مسبقة من وزارة الداخلية أو مراجعة قانونية التزامًا ببنود «caching and links ... prohibited» و«الحصول على موافقة وزارة الداخلية قبل إنشاء روابط إلكترونية» وبند حقوق الملكية؛ تجنّب حفظ/نشر PDF/HTML كامل علنًا دون إذن.
- معالجة مخالفة GLOBAL/SHARED المتعلقة بـ bawadir_probe.py على مستوى المشروع (إيقاف السحب الآلي لـ bawadir.io أو الحصول على إذن/اتفاق API) لأنها تخالف البند 8 من شروط bawadir؛ تُعالج في تدقيق bawadir ولا تُستخدم وحدها لتحديد حكم moi.

**Mitigations:**
- الإبقاء على الأرشيف الحالي خاليًا من أي PDF/HTML/عناصر moi (لا شيء حاليًا في circulars.json/manual_items.json/assets)، والاكتفاء بالفحص الوصفي/البيانات الوصفية؛ إن أُضيف عنصر مستقبلي بعد الموافقة يكون رابطًا رسميًا ومقتطفًا مختصرًا مع إسناد «وزارة الداخلية» دون تعديل أو إيحاء برعاية.
- الاعتماد فقط على المسارات المعلنة في robots.txt: /api/MediaCenter/Documents و/api/MediaCenter/News و/sitemap.xml و/SharePointMedia/api/Home/GetMediaByURL؛ تجنّب /swagger/ و/App_Data/ و/Logs/ والمسارات الداخلية تحت /api/.
- الإبقاء على الوتيرة المنخفضة (~5 مصادر/دورة، كاش 900s، retries=1، معالجة متسلسلة لكل جهة) وعدم زحف 1528 رابط sitemap وعدم تنزيل PDFs تلقائيًا أثناء الفحص؛ وإضافة تأخير مهذب بين الطلبات عند أي إضافة مستقبلية.
- تحديث docs/fetch/moi.md والبروفايل لتنبيه المشغلين إلى قيود الشروط (خصوصًا منع caching/hyperlinking دون موافقة ومنع إعادة النشر) بدل الاقتراح المباشر بحفظ PDFs تحت assets/ دون إذن.
- مراقبة تغيّر robots.txt أو الشروط دوريًا وإعادة التدقيق؛ عدم تنزيل/تخزين أكثر من اللازم من الصفحات والوثائق، وعدم استخدام أي كوكي/جلسة/تجاوز حماية (لا يوجد حاليًا).

Details: [`docs/tos/moi.md`](tos/moi.md)

### `momah` — وزارة البلديات والإسكان

فُحص موقع وزارة البلديات والإسكان (momah.gov.sa) والمكوّنات التي تلمسه: البروفايل الرسمي (الأنظمة واللوائح والإعلانات)، وinspect_websites.py/monitor.py، وverify_site_profile.py، وcommon.py، ومكوّنات المجمّعات التي تغطي momah (rufof.com عبر watch_indexes.py وbawadir.io عبر bawadir_probe.py). robots.txt يعيد HTTP 200 بسياسة User-agent: * وكل المسارات المستخدمة الرسمية (الصفحات، الترقيم pageNumber، PDFs تحت /sites/default/files/) مسموحة وفق RFC 9309 وبلا Crawl-delay. سياسة الاستخدام/شروط الاستخدام الرسمية عامة وصامتة بشأن الحصد الآلي وإعادة النشر، وسياسة البيانات المفتوحة تسمح بالاستخدام المجاني مع وجوب الإشارة إلى المصدر وعدم التحريف؛ ولا يوجد في الأرشيف الحالي أي سند momah (0 عنصر) فلا توجد إعادة استضافة حالية. الحكم conditional لأن المخاطر المدارة قائمة: User-Agent مزيف (Chrome 122)، غياب فحص robots/Crawl-delay برمجيًا، سقوط TLS -k التلقائي في common.py، غموض الشروط تجاه إعادة نشر PDF/HTML مستقبلًا، إضافةً إلى خرق GLOBAL/SHARED لشروط rufof.com (البند 6) وbawadir.io (البند 8(b)) بسبب watch_indexes.py/bawadir_probe.py مع أن robots يسمح بمساراتهما؛ لا تُستخدم مخالفتا المجمّعين وحدها لتحديد حكم momah لوجود مكشطة رسمية مباشرة.

**Mitigations:**
- استبدال User-Agent المزيف (Chrome/122 في common.UA وعدم وجود ترويسة UA وصفي في البروفايل) بمعرّف وصفي يذكر t3meem والغرض وجهة اتصال، وعدم انتحال متصفح.
- إضافة فحص برمجي لـ robots.txt في common.fetch_page (أو طبقة قبل الطلبات) يطبّق RFC 9309 longest-match وCrawl-delay قبل الجلب، مع تسجيل/تخطي أي مسار محظور؛ ومراقبة robots.txt دوريًا لأي تغيير مستقبلي.
- تقييد insecure_fallback في common.py وتسجيل سبب أي استخدام لـ curl -k لكل مضيف بدل السقوط الصامت؛ والإبقاء على التحقق TLS مفعّلًا لـ momah.gov.sa (ناجح حاليًا).
- الإبقاء على الحجم المنخفض والكاش (900 ثانية) وretries=1 وعدم تنزيل PDFs آليًا أثناء الفحص، وعدم إضافة SharePoint _api أو _next/data أو Strapi أو search proxies أو محاولات تجاوز WAF/CAPTCHA/login.
- عند إضافة أي سند momah مستقبلًا: حفظ حقل source الرسمي ورابط الصفحة/PDF الأصلي وإسناد «وزارة البلديات والإسكان»، وعدم الإيحاء بأن t3meem جهة رسمية أو أن النشر مصرّح به؛ والاكتفاء بالرابط/مقتطف قصير أو الحصول على إذن كتابي مسبق قبل إعادة استضافة PDF/HTML كامل لأن الشروط صامتة/غامضة بشأن إعادة النشر.
- الالتزام بشروط البيانات المفتوحة عند استخدام أي ملف من /ar/open-data: رابط المصدر، عدم التحريف، عدم الاستخدام لأغراض سياسية/غير نظامية، وعدم الإيحاء بالصفة الرسمية.
- عدم توسيع الفهرسة إلى زحف شامل لـ /ar/regulations (21 صفحة) أو /ar/announcements (3 صفحات) أو كل PDFs دون حاجة؛ الاكتفاء بالمصادر المعلنة والتحقق الدوري الخفيف.
- GLOBAL/SHARED: إيقاف سحب rufof.com في watch_indexes.py أو الحصول على إذن كتابي من رُفوف القانون، التزامًا بالبند 6 من شروطه الذي يمنع سحب المحتوى آليًا وإعادة نشره أو بيعه (مع مراعاة أن rufof يحظر / لبعض بوتات الذكاء الاصطناعي).
- GLOBAL/SHARED: إيقاف bawadir_probe.py أو الحصول على إذن خطي من bawadir.io، وعدم نسخ/إعادة توزيع محتوى بوادر خارج الاستخدام الداخلي التزامًا بالبند 8(a)-(c) من شروطه، ومعالجة ذلك في تدقيق المجمّعات المستقل دون تعليق حكم momah عليه.

Details: [`docs/tos/momah.md`](tos/momah.md)

### `monshaat` — الهيئة العامة للمنشآت الصغيرة والمتوسطة (منشآت)

فُحص موقع الهيئة العامة للمنشآت الصغيرة والمتوسطة (monshaat.gov.sa وwww.monshaat.gov.sa) عبر _data/fetch_profiles/monshaat.json و_data/authorities.json (method=manual) وdocs/fetch/monshaat.md والسكربتات المشتركة common.py وinspect_websites.py وverify_site_profile.py وmonitor.py وcoverage_audit.py وprobe_authorities.py. robots.txt على المضيفين يعيد HTTP 200 text/plain (2,027 بايت) بقاعدة User-agent: * وتحظر /core/ و/profiles/ و/search/ و/user/login وبعض الملفات/المسارات الإدارية فقط، بلا Crawl-delay؛ جميع المسارات المستخدمة فعلياً أو الموثقة (/ و/ar و/ar/regulations و/ar/news-posts-list و/ar/node/* و/jsonapi/node/regulate و/jsonapi/node/content_type_news و/sitemap.xml و/ar/sitemap-new و/sites/default/files/*.pdf) مسموحة وفق RFC 9309 longest-match. TLS صالح (ssl_verify_result=0) والمضيف يستجيب 200 لـ curl/8.5.0 وChrome/122 وt3meem-archive/1.0 بلا WAF أو ترويسات خاصة. شروط الاستخدام الرسمية (/ar/terms و/en/terms، آخر تحديث 9 أكتوبر 2026) تقول إن البوابة «متاحة لاستخدامك الشخصي» / «available for personal use»، وتمنع «استخدام أي وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح للبوابة» و«القيام بأي إجراء يفرض حملاً غير معقول»، كما تنص على أنه «يمنع نقل أو نسخ أي من محتويات بوابة الهيئة ...» وتمنع تعديل المحتوى واستنساخ الرسومات/الصور دون موافقة خطية مسبقة. لا يوجد منع صريح بعبارة scraping/crawling/bots، وجميع مسارات robots مسموحة، والأرشيف الحالي لا يحوي أي عنصر أو ملف من monshaat (0 عناصر في circulars/manual_items ولا أصول محلية)، فلا توجد إعادة استضافة علنية قائمة. الحكم conditional بسبب: User-Agent متصفح مزيف (Chrome/122) غير وصفي، وغياب فحص robots/Crawl-delay برمجياً، وعدم وجود شروط API مستقلة لواجهة Drupal JSON:API الرسمية المستخدمة، وخطر حقوق النشر/منع النسخ والنقل إذا أُعيد نشر PDF/HTML كاملاً مستقبلاً، مع insecure_fallback عام غير مفعّل هنا. لا توجد مكوّنات arbiter/bawadir/rufof لهذه الجهة.

**Required changes:**
- استبدال common.UA المزيف (Chrome/122) بوكيل وصفي صادق مثل «t3meem-archive/1.0 (+رابط/بريد تواصل)» يوضح الغرض وجهة الاتصال، وعدم انتحال متصفح؛ المضيف لا يحجب الوكيل الصادق (t3meem-archive/1.0 أعاد 200).
- إضافة قراءة robots.txt وتطبيق RFC 9309 longest-match وCrawl-delay برمجياً قبل كل طلب في common.fetch_page (ولكل مضيف)، واستعماله في inspect_websites.py وverify_site_profile.py وmonitor.py وprobe_authorities.py، مع تخطي أي مسار Disallowed وتسجيل ذلك.
- الإبقاء على النشر link-only: عدم إعادة استضافة ملفات PDF كاملة أو لقطات HTML/نصوص كاملة علناً دون موافقة خطية مسبقة من الهيئة، والاكتفاء ببيانات وصفية/مقتطف قصير مع رابط المصدر الرسمي وإسناد «الهيئة العامة للمنشآت الصغيرة والمتوسطة (منشآت)» وعدم تعديل المحتوى أو الإيحاء برعاية رسمية، والالتزام بالاستخدام الشخصي غير التجاري وفق الشروط.
- عدم استخدام الرسومات/الصور من الموقع إلا بموافقة خطية مسبقة، وعدم تعديل أي محتوى منسوخ؛ أي أرشفة كاملة مستقبلية تستلزم التواصل مع Info@monshaat.gov.sa لطلب إذن مكتوب وتوثيقه.
- تقصير/تعطيل السقوط الصامت إلى curl -k في common.py لـ monshaat (الشهادة سليمة ssl_verify_result=0)، أو توثيقه وقصره على مضيفين بشهادة ناقصة معروفة.
- إضافة حد معدل مهذب/فاصل زمني لكل مضيف والاكتفاء بالحقول اللازمة من JSON:API وعدم الزحف الكامل لـ sitemap.xml (1,145 رابطاً) أو لكل صفحات news (links.next) إلا عند الحاجة وفي حدود النافذة.
- تصحيح وصف /jsonapi في البروفايل (يعيد data=[] بعد التحويل إلى /ar/jsonapi) وعدم الاعتماد على ذكر 1013 نوع مورد؛ واعتبار JSON:API واجهة عامة بلا شروط API مستقلة وتطبيق أخف استخدام ممكن.

**Mitigations:**
- الحجم الحالي منخفض: 5 مصادر للبروفايل فقط لكل دورة، طلب واحد لكل endpoint مع اتباع links.next عند الحاجة، كاش TTL=900 ثانية، retries=1، timeout 30-35s، ومعالجة مصادر الجهة تسلسلياً؛ لا تنزيل آلي لملفات PDF (EXCLUDE_EXT).
- الإبقاء على التحقق الصارم من TLS دون -k (ssl_verify_result=0 في كل الفحوص)، وعدم تفعيل insecure_fallback لـ monshaat.
- الاحتفاظ بالأرشيف الحالي link-only لـ monshaat (0 عناصر و0 أصول محلية) ومراجعة الشروط قبل أي إضافة: عدم نشر PDF/HTML كامل علناً؛ أي نشر مستقبلي يبقى مقتطفاً قصيراً + رابط المصدر + إسناد الجهة وبإذن كتابي إذا لزم.
- إبراز إسناد «الهيئة العامة للمنشآت الصغيرة والمتوسطة (منشآت)» ورابط المصدر الرسمي (monshaat.gov.sa) في أي عرض مستقبلي، وعدم الإيحاء برعاية رسمية أو استخدام تجاري.
- عدم استخدام/إعادة نشر بيانات pservices.monshaat.gov.sa Real Time API (غير مستخدمة أصلاً) إلا وفق سياسة البيانات المفتوحة وترخيصها؛ والاكتفاء حالياً بـ monshaat.gov.sa فقط.
- مراجعة robots.txt (2,027 بايت، بلا Crawl-delay) وشروط الاستخدام (آخر تحديث 9 أكتوبر 2026) وسياسة إخلاء المسؤولية (27 أكتوبر 2026) وسياسة البيانات المفتوحة دورياً وتسجيل تاريخ المراجعة في _data/sweep_log.json، والاستمرار بلا أي اعتماد على arbiter/bawadir/rufof لهذه الجهة.

Details: [`docs/tos/monshaat.md`](tos/monshaat.md)

### `mos` — وزارة الرياضة

فُحصت حيًا جميع مسارات وزارة الرياضة المستخدمة في البروفايل والسكربتات: الموقع www.mos.gov.sa (Next.js + Sitecore) وواجهة GraphQL الرسمية العامة على /sitecore/api/graph/edge بمفتاح sc_apikey المضمّن في حزمة الموقع، وصفحتا «الأنظمة واللوائح» و«الأخبار»، و46 مستندًا/صفحة يعيدها GraphQL (43 PDF وDOCX واحد وصفحتان للاتحادات)، والإدراج mos.gov.sa الذي يحوّل 301 إلى www.mos.gov.sa. robots.txt على www.mos.gov.sa وmos.gov.sa يعيد HTTP 200 text/html صفحة WAF «تعذّر الوصول | Access Unavailable» بلا أي قواعد قابلة للتحليل أو Crawl-delay، وrobots على opendata.mos.gov.sa يعيد 404؛ لا يوجد أي مسار مستخدم محظور وفق RFC 9309 (غياب القواعد يعني السماح الافتراضي) ولا Crawl-delay. شروط الاستخدام (شروط الإستخدام) وحقوق الملكية الفكرية لا تمنعان الزحف/الحصد الآلي صراحةً، لكن صفحة حقوق الملكية الفكرية تمنع منعًا باتًا نسخ/إعادة توزيع/نشر أي جزء من البيانات لأي استخدام تجاري إلا بموافقة خطية صريحة، وتجيز طباعة/تحميل أجزاء للاستخدام غير التجاري بشرط بقاء إشعار حقوق النشر، وتشترط عدم التعديل أو شطب الشعارات؛ وسياسة البيانات المفتوحة تجيز إعادة الاستخدام مع الإسناد وعدم التحريف لكنها تخص بيانات صفحة البيانات المفتوحة وليست ترخيصًا عامًا لكل PDF/الأخبار. لا توجد حاليًا أي عناصر mos مؤرشفة أو ملفات معاد استضافتها (0 في circulars/manual_items/arbiter_items/assets)، والأرشيف link-only عند الإدراج. المخاطر قابلة للإدارة: UA في common.UA متصفح Chrome/122 مزيف، ولا قراءة برمجية لـ robots/Crawl-delay، والـ GraphQL غير موثّق بشروط API منشورة ويُستدعى بترويسات شبيهة بالمتصفح (Origin/Referer) لتجاوز WAF، وinspect_websites.py يجلب GraphQL بـ GET بلا جسم فيعده صفحة WAF «ناجحة» بسبب حجمها >6000 بايت. الحكم conditional مع إلزام تصحيح UA وإضافة احترام robots والاكتفاء بالبيانات الوصفية/الروابط الرسمية وعدم إعادة استضافة PDF/HTML أو الاستخدام التجاري دون إذن كتابي. مسألة bawadir GLOBAL/SHARED مسجلة أدناه ولا تحدد حكم mos لعدم وجود mos في لقطات المجمّعات.

**Required changes:**
- استبدال common.UA المزيف (Chrome/122) بمعرّف وصفي يذكر t3meem والغرض ورابط المشروع/جهة اتصال.
- إضافة قراءة robots.txt وتطبيق RFC 9309 (مطابقة UA + longest-match + wildcards) وCrawl-delay برمجيًا قبل الطلبات في common.fetch_page (أو طبقة مشتركة)، مع التعامل مع صفحة WAF HTML بدل robots.txt كملف غير متاح وتسجيل ذلك، واستخدامه في inspect_websites.py وverify_site_profile.py وprobe_authorities.py.
- عدم إعادة نشر أو استضافة PDF/HTML كاملة لمحتوى وزارة الرياضة علنًا أو استخدامها تجاريًا دون موافقة خطية صريحة («يمنع منعاً باتاً الحصول على أي جزء من البيانات ... للاستخدام التجاري إلا بموافقة خطية صريحة»)؛ الاكتفاء بالبيانات الوصفية والمقتطفات القصيرة والروابط الرسمية مع الإسناد لوزارة الرياضة وعدم التعديل أو شطب الشعارات وبقاء إشعار حقوق النشر.
- تصحيح inspect_websites.py ليستدعي GraphQL عبر POST JSON كما في البروفايل أو يتخطى kind=api غير المدعوم بـ GET، وتعديل كشف WAF/صفحة «تعذّر الوصول» ليعمل مع الأجسام الأكبر من 6000 بايت حتى لا تُسجَّل صفحة WAF كنجاح.
- عدم اعتبار سياسة البيانات المفتوحة ترخيصًا عامًا لكل ملفات/أخبار www.mos.gov.sa؛ والأفضل إبقاء أي أرشفة لاحقة link-only مع رابط المصدر الرسمي canonical وإسناد «وزارة الرياضة» وعدم الإيحاء برعاية رسمية.
- GLOBAL/SHARED (لا يحدد حكم mos): إيقاف/تعليق bawadir_probe.py أو الحصول على إذن من bawadir.io وعدم نسخ/إعادة توزيع محتوى بوادر خارج الاستخدام الداخلي.

**Mitigations:**
- الإبقاء على الحجم الحالي المنخفض (3 مصادر بروفايل فقط لكل دورة/إثبات، كاش 900 ثانية، retries=1، بلا تنزيل PDF تلقائي) وتجنب الطلبات المتكررة السريعة واعتماد تباعد/توقف عند صفحات WAF.
- استخدام استدعاء GraphQL POST مرة واحدة first=100 للحصول على 46 عنصرًا بدل جلب تفاصيل متعددة، وعدم استدعاء SharePoint _api أو _next/data أو Strapi أو search proxies.
- الإبقاء على التحقق من TLS مفعّلًا لـ www.mos.gov.sa (يعمل دون -k؛ tls_insecure=false) وتقييد insecure_fallback في common.py أو استثنائه لهذا النطاق بدل السقوط الصامت إلى curl -k.
- الاكتفاء بالبيانات الوصفية (العنوان/التاريخ/النوع) ورابط المصدر الرسمي canonical والإسناد الصريح لوزارة الرياضة في أي بطاقة مستقبلية، وعدم التعديل أو استخدام الشعارات أو الإيحاء برعاية رسمية.
- مراجعة robots.txt والشروط وحقوق الملكية الفكرية وسياسة البيانات المفتوحة دوريًا (تاريخ التدقيق 2026-12-26) قبل أي تغيير في المسارات أو إضافة حاصد ينزّل PDFs؛ الامتناع عن أي استخدام تجاري دون موافقة خطية.

Details: [`docs/tos/mos.md`](tos/mos.md)

### `muhu` — وزارة الحج والعمرة

فُحصت جميع مصادر وزارة الحج والعمرة (muhu) على المضيف الوحيد haj.gov.sa: البروفايل _data/fetch_profiles/muhu.json (واجهتا Sitecore /s-core/customApi لمكتبة الوثائق والأخبار + 3 صفحات وثائق HTML + sitemap.xml)، والإدراج في _data/authorities.json (https://haj.gov.sa/)، وdocs/fetch/muhu.md، والسكربتات common.py وinspect_websites.py وverify_site_profile.py وmonitor.py وcoverage_audit.py. لا يوجد feed في _data/feeds.json ولا عناصر muhu في الأرشيف أو أي مجمّع. robots.txt يعيد HTTP 200 (614 bytes) بثلاث مجموعات (Googlebot/Bingbot/*) بلا Crawl-delay، وكل المسارات المستخدمة (/s-core/customApi/... و/sitemap.xml وصفحات الوثائق وPDF) مسموحة وفق RFC 9309 لأن Allow: / يطابقها ولا يطابقها أي Disallow (/api/ و/sitecore/ لا يطابقان /s-core/). لكن الحكم conditional بسبب مخاطر إدارية/قانونية: البروفايل يتجاوز حجب Cloudflare 403 عمدًا بترويسة User-Agent مختصرة «Mozilla/5.0» (بينما UA كروم الكامل وUA وصفي كلاهما يعيد 403)، ولا تفحص common/inspect/verify ملف robots.txt أو Crawl-delay برمجيًا، والواجهتان /s-core/customApi غير موثقتين كواجهة عامة، وشروط الاستخدام لا تمنع الحصد الآلي صراحةً لكنها تمنع اعتراض/تعطيل التشغيل والوصول غير المصرح به والانتحال وتؤكد «جميع الحقوق محفوظة». لا توجد حاليًا أي عناصر muhu مُعاد استضافتها (الأرشيف يخلو منها)، فيجب الاكتفاء بالربط والإسناد وعدم إعادة نشر PDF/HTML كاملة علنًا دون إذن. لا تظهر الوزارة في لقطات bawadir أو arbiter أو rufof فلا توجد مكوّنات مجمّعات.

**Required changes:**
- إيقاف تجاوز حجب Cloudflare 403 عبر ترويسة User-Agent المختصرة «Mozilla/5.0» (أو أي ترويسة متصفح منتحلة)؛ إما الحصول على إذن/قناة رسمية/مفتاح API من الوزارة للوصول الآلي، أو استخدام UA وصفي صادق مثل t3meem-archive/1.0 مع جهة اتصال وقبول نتيجة 403 والامتناع عن الجلب الآلي عند الحجب، والاكتفاء بالفحص اليدوي.
- إضافة فحص robots.txt برمجي وفق RFC 9309 (longest-match للـ UA الفعلي) وفرض Crawl-delay (حاليًا null) في common.fetch_page أو قبل الجلب في inspect_websites.py وverify_site_profile.py، مع تخطي أي مصدر محظور وتسجيل واضح بدل جلبه، ومراقبة تغيّر robots دوريًا (لاحظ أن تعليق robots يستثني APIs).
- التحقق من أن /s-core/customApi/Document-Library/GetAll و/s-core/customApi/News/GetAll واجهتان عامتان مسموح استخدامهما آليًا وفق سياسة الوزارة؛ إن لم يكن كذلك فالتوقف عن استخدامهما والاكتفاء بصفحات الوثائق الرسمية وsitemap.xml، وتقليل الطلبات إلى الحد الأدنى مع تأخير مهذب بينها.
- الاكتفاء بالربط إلى المصدر الرسمي (haj.gov.sa) والإسناد الصريح لوزارة الحج والعمرة ورقم/تاريخ الوثيقة لكل عنصر مستقبلي، وعدم إعادة نشر ملفات PDF أو لقطات HTML كاملة علنًا (GitHub Pages) دون موافقة خطية مسبقة؛ عند إعادة استخدام بيانات مفتوحة الالتزام بعدم التحريف والإشارة إلى البوابة ورابطها.
- تقصير/تعطيل السقوط الصامت إلى curl -k في common.fetch_page (أو قصره على مضيفين بشهادة سلسلة ناقصة معروفة)؛ haj.gov.sa يتحقق TLS بنجاح (ssl_verify_result=0) ولا يحتاجه.
- تصحيح/إزالة روابط PDF المعطوبة (soft-404) من docs/fetch/muhu.md وdiscovered والتحقق من application/pdf قبل الحفظ؛ وتحديث سجل sweep_log/الفحص اليدوي بدل الاعتماد على حالة 403 القديمة.

**Mitigations:**
- الأرشيف الحالي لا يحتوي أي عناصر أو ملفات مُعاد استضافتها لـ muhu، فلا يوجد تعرض حالي لإعادة نشر محمي؛ الإبقاء على ذلك (روابط/بيانات وصفية فقط) يقلل مخاطر حقوق النشر.
- جميع المسارات المستخدمة مسموحة في robots.txt ولا يوجد Crawl-delay؛ عدم وجود مسار محظور يعني أن الحكم ليس noncompliant.
- حجم الطلبات الحالي منخفض ومقيد: 7 مصادر فقط لكل دورة فحص، طلب متسلسل لكل جهة، كاش افتراضي 900s، retries=1، الإثبات الحي 6 طلبات بـ force=True فقط، وinspect/verify لا ينزّلون PDF تلقائيًا (EXCLUDE_EXT)؛ لا زحف شامل لـ 4830 رابط sitemap.
- TLS سليم ولا يُستخدم -k مع haj.gov.sa؛ لا تجاوز CAPTCHA أو تسجيل دخول أو paywall؛ الاعتماد فقط على صفحات وواجهات JSON عامة بلا كوكيز/بيانات اعتماد.
- الإبقاء على رابط المصدر الرسمي والإسناد الواضح للوزارة في أي بطاقة/بيان مستقبلي، وعدم تعديل العناوين/النصوص، والالتزام بشروط إعادة استخدام البيانات المفتوحة عند الاقتضاء.
- توثيق حالة الحجب 403 في inspection_state والاعتماد على الفحص اليدوي المؤرخ في sweep_log إلى أن تُحل مسألة UA/الإذن، وعدم توسيع نطاق الجلب الآلي أو إضافة واجهات _next/data/SharePoint/Strapi غير مستخدمة.
- لا توجد مكوّنات مجمّعات لهذا الموقع (لا ظهور في bawadir/arbiter/rufof) فلا يلزم أي إجراء GLOBAL/SHARED خاص بـ muhu.

Details: [`docs/tos/muhu.md`](tos/muhu.md)

### `nazaha` — هيئة الرقابة ومكافحة الفساد (نزاهة)

فُحص موقع هيئة الرقابة ومكافحة الفساد (نزاهة) nazaha.gov.sa: البروفايل html-listing يستخدم الإدراج https://www.nazaha.gov.sa/ وصفحة /News (مع ترقيم ?PageNumber=N) وصفحتي /PageDetails/rules و/PageDetails/financial-settlement-rules، ولا توجد خلاصة RSS/Atom أو API عام أو مدخل في feeds.json أو المجمّعات. robots.txt يعيد HTTP 200 على www.nazaha.gov.sa وnazaha.gov.sa ويحوي User-agent: * وAllow: / وDisallow: /api/ وSitemap فقط بلا Crawl-delay؛ وفق RFC 9309 longest-match جميع المسارات المستخدمة مسموحة و/api/ وحده محظور وغير مستخدم (/api/news و/api/PageDetails/rules يعيدان 404). توجد شروط استخدام رسمية (/Terms و/PageDetails/service-level-agreement و/Privacy) لا تحظر الحصد/الزحف/البوتات صراحةً لكنها تمنع التدخل أو الحمل غير المعقول أو الوصول لبيانات غير مقصودة أو تحريف الهوية، وتؤكد ملكية نزاهة الحصرية لحقوق الطبع لجميع المحتوى و«لا يحق لأي جهة أو أي فرد استخدامها بأي شكل من الأشكال» لتصميم الموقع وصوره وشعاراته وقواعد بياناته؛ صفحة البيانات المفتوحة (/PageDetails/open-data) بلا ترخيص مرئي ومنصة open.data.gov.sa ترفض الطلب بـWAF. الأرشيف الحالي لا يحتوي أي عنصر أو ملف nazaha (0 في circulars.json وmanual_items.json)، فلا توجد إعادة استضافة قائمة. المخاطر: UA غير وصفي/منتحل (User-Agent: Mozilla/5.0 يتجاوز common.UA)، وسقوط TLS غير متحقق curl -k فعلي بسبب سلسلة شهادة ناقصة (curl exit 60 وinspection_state.tls_insecure=true)، وغياب فحص robots/Crawl-delay برمجيًا، وقيود حقوق واسعة تمنع أي نشر مستقبلي للـHTML/PDF دون إذن. الحكم conditional مع إبقاء الأرشيف link-only وتحسين UA/TLS/robots.

**Required changes:**
- إبقاء nazaha link-only: عدم إعادة استضافة ملفات PDF أو لقطات HTML كاملة أو نص مستخرج منشور علنًا دون إذن كتابي صريح من هيئة الرقابة ومكافحة الفساد (نزاهة)؛ عند إضافة أي سند مستقبلي اقتصر على البيانات الوصفية (العنوان/التاريخ/النوع) ورابط المصدر الرسمي www.nazaha.gov.sa مع إسناد واضح وعدم الإيحاء برعاية أو استخدام تجاري.
- استبدال common.UA المزيف (Chrome/122) وترويسة البروفايل العامة User-Agent: Mozilla/5.0 بوكيل وصفي مثل «t3meem-archive/1.0 (+contact/URL)» وإزالة محاكاة المتصفح غير الضرورية (مع التحقق من أن الخادم لا يكرر User-Agent فيرد 500).
- إضافة فحص robots.txt وفق RFC 9309 (مطابقة UA + longest-match) واحترام Disallow وCrawl-delay برمجيًا قبل كل طلب في common.fetch_page وتعيممه على inspect_websites.py وverify_site_profile.py وprobe_authorities.py؛ والالتزام بعدم طلب /api/ أبدًا.
- معالجة سلسلة شهادة nazaha الناقصة (تثبيت/تحديث CA أو تثبيت الشهادة) وتقييد/تعطيل insecure_fallback (curl -k) الصامت لهذا النطاق؛ لا يجوز الاعتماد الدائم على تجاوز تحقق TLS دون توثيق واستثناء صريح.
- إن أُضيف جلب ترقيم /News?PageNumber=0..29 آليًا فليكن تدريجيًا مع فاصل زمني مهذب وتخزين مؤقت أطول، وتجنب جلب 30 صفحة في كل دورة؛ والإبقاء على عدم تنزيل PDF/KB الكبيرة في الفحص الدوري.
- طلب توضيح/إذن من نزاهة بشأن الأرشفة الآلية وإعادة النشر قبل أي تخزين علني للمحتوى؛ ومراجعة شروط منصة البيانات المفتوحة يدويًا (محجوبة بـWAF) قبل استخدام أي ملف بيانات مفتوحة من open.data.gov.sa.
- مراجعة /Terms و/Privacy و/PageDetails/service-level-agreement دوريًا وتوثيق أي تحديث؛ وإبقاء الإسناد «هيئة الرقابة ومكافحة الفساد (نزاهة) — nazaha.gov.sa» مع رابط المصدر الرسمي في أي عنصر مستقبلي.

**Mitigations:**
- البروفايل حاليًا link-only ويحفظ روابط المصدر الرسمية فقط؛ الأرشيف لا يحتوي أي عنصر أو ملف nazaha (0 في circulars.json وmanual_items.json وarbiter/bawadir/watch/feeds) فلا توجد إعادة استضافة قائمة الآن.
- الطلبات محدودة بثلاث صفحات HTML في fetch_urls (+ حتى صفحتين داخليتين) مع كاش 900s وretries=1 وtimeout 20–25s وعدم تنزيل PDF؛ سلوك مهذب ولا يوجد حصد مكثف خاص بالجهة.
- لا تُستخدم أي نقاط داخلية أو API (و/api/ محظور وغير مستخدم، وكل مسارات API المختبرة 404)، ولا CAPTCHA/login/paywall/WAF bypass ولا ترويسات خفية؛ GET عام فقط.
- TLS: رغم أن curl -k يُستخدم تلقائيًا بسبب سلسلة الشهادة الناقصة، فإن الطلبات للقراءة العامة فقط ويُسجل tls_insecure؛ يُستحسن تثبيت CA موثوق وإيقاف السقوط الصامت.
- الإسناد الواضح «هيئة الرقابة ومكافحة الفساد (نزاهة) — www.nazaha.gov.sa» وحفظ رابط المصدر الرسمي لأي عنصر مستقبلي، مع الامتناع عن أي استخدام تجاري أو إعادة نشر كاملة دون إذن.
- إعادة التدقيق عند تغيّر robots.txt أو الشروط أو عند إضافة أرشفة/تنزيل فعلي؛ وعدم الاعتماد على sitemap.xml لتغطية التعاميم لأنه لا يسرد ملفات/تعاميم.

Details: [`docs/tos/nazaha.md`](tos/nazaha.md)

### `nca` — الهيئة الوطنية للأمن السيبراني

فُحصت جميع مصادر الهيئة الوطنية للأمن السيبراني الحية: البروفايل _data/fetch_profiles/nca.json (خمسة مسارات JSON عامة على backend.nca.gov.sa + صفحة /ar/regulatory-documents/)، ومدخل nca في _data/authorities.json (https://nca.gov.sa/)، وملفات _data/feeds.json (لا خلاصة nca)، والسكربتات common.py وinspect_websites.py وverify_site_profile.py وmonitor.py وcoverage_audit.py وprobe_authorities.py، ولقطة المجمّع bawadir_window (يظهر nca فيها بـ200 عنصر). robots.txt على nca.gov.sa يعيد HTTP 200 ويسمح بكل المسارات المستخدمة (Allow: / مع Disallow: /404 و/strategic فقط) بلا Crawl-delay، بينما robots.txt على backend.nca.gov.sa وcdn.nca.gov.sa يعيد 404 (بلا قواعد؛ الافتراضي السماح وفق RFC 9309). صفحة الشروط الفعلية هي «مبادئ الاستخدام» /ar/principles-of-use/ ولا تمنع الحصد/الزحف/الروبوتات صراحة، لكن بند حقوق الملكية الفكرية يمنع بيع/نسخ/استنساخ/إعادة طبع/تحميل/نقل/توزيع/عرض علني/تعديل/إنشاء أعمال مشتقة للجمهور أو لأغراض تجارية دون موافقة خطية مسبقة، ويقصر الاستفادة على المستخدم الشخصي والاستخدام غير الربحي مع ضرورة الإسناد. لا توجد حاليًا إعادة استضافة لأي ملف PDF/HTML من nca.gov.sa: العنصر المؤرشف الوحيد uqn-nca-2026-10-02 مصدره جريدة أم القرى portal.uqn.gov.sa مع ملف العدد المحلي، مع إسناد الهيئة. الحكم conditional بسبب قيود حقوق النشر الصريحة وخطر إعادة النشر المستقبلي، وUser-Agent متصفح مزيف، وغياب فحص robots/Crawl-delay برمجيًا، وسقوط TLS الصامت العام إلى curl -k (لم يُستخدم هنا؛ TLS متحقق). كما لوحظ مخالفة شروط استخدام في المجمّع المشترك bawadir.io (المادة 8 تمنع الحصد/الزحف/الوسائل الآلية وإعادة النشر) وهي مشكلة GLOBAL/SHARED لا تُستخدم لتحديد حكم nca لأن للجهة بروفايلًا رسميًا مباشرًا.

**Required changes:**
- استبدال User-Agent المزيف Chrome/122 في common.py (أو تخصيص UA في بروفايل nca) بوكيل وصفي مثل t3meem-archive/1.0 (+contact/URL) وعدم انتحال متصفح.
- إضافة فحص robots.txt برمجيًا وفق RFC 9309 (مطابقة UA + longest-match، وتعامل 4xx كافتراضي سماح موثق) واحترام Crawl-delay إن وجد قبل الطلبات في common.fetch_page، واستخدامه في inspect_websites.py وverify_site_profile.py وprobe_authorities.py.
- جعل insecure_fallback صريحًا ومسجلًا لكل مضيف أو تعطيله افتراضيًا بدل السقوط الصامت إلى curl -k؛ مضيفات nca تعمل بشهادة صالحة دون -k.
- عدم إعادة نشر PDF/HTML الكامل من nca.gov.sa أو cdn.nca.gov.sa علنًا دون موافقة خطية مسبقة من الهيئة؛ الاكتفاء بالبيانات الوصفية/الرابط الرسمي مع إسناد «الهيئة الوطنية للأمن السيبراني» وحفظ إشعارات حقوق النشر، وعدم التعديل أو الاستخدام التجاري، ومراجعة النص العربي لأنه المعتمد.
- إضافة رابط صفحة الهيئة الرسمية المطابقة (مثل https://nca.gov.sa/ar/news/registration/) إلى العنصر المؤرشف uqn-nca-2026-10-02 مع توضيح أن PDF المعاد استضافته من عدد أم القرى 5187 وليس منشورًا من موقع الهيئة.
- GLOBAL/SHARED (معرّف bawadir منفصل عن nca): إيقاف bawadir_probe.py أو طلب إذن كتابي/واجهة رسمية من bawadir.io قبل أي حصد، لأن شروطها المادة 8(ب) تمنع الحصد/الزحف/الوسائل الآلية والمادة 8(أ) تمنع إعادة النشر/التوزيع.

**Mitigations:**
- إبقاء الوتيرة منخفضة: 5 مسارات JSON + صفحة HTML في البروفايل، كاش 900 ثانية، retries=1، timeout 20-35 ثانية، ومعالجة متسلسلة لكل جهة؛ عدم تحميل ملفات PDF آليًا أثناء الفحص (تحليل JSON/HTML وعدّ الروابط فقط).
- الاكتفاء في الأرشيف بالبيانات الوصفية ومقتطف قصير عند الحاجة مع رابط المصدر الرسمي وإسناد الهيئة، وعدم إعادة استضافة ملفات PDF أو لقطات HTML كاملة من nca.gov.sa/cdn.nca.gov.sa دون إذن خطي مسبق.
- عدم تجاوز CAPTCHA أو تسجيل الدخول أو WAF أو استخدام endpoints داخلية؛ الاكتفاء بمسارات GET العامة الخمسة في /api/public/cms/content والترويسات Accept/Accept-Language.
- مراجعة «مبادئ الاستخدام» وسياسة الخصوصية دوريًا (آخر تعديل 2025-05-01 و2026-04-30 على التوالي) لرصد أي إضافة تمنع الحصد الآلي صراحة، والاعتماد على النص العربي المعتمد.
- توثيق أن robots.txt غير موجود على backend/cdn (404) وأن المسارات مسموحة افتراضيًا وفق RFC 9309، مع تجنّب أي زحف كثيف؛ وrobots.txt على nca.gov.sa يمنع فقط /404 و/strategic ولا يمس أي مسار مستخدم.
- فصل مخالفة bawadir.io المشتركة (GLOBAL/SHARED) عن حكم nca المباشر ومتابعتها في تدقيق المجمّع bawadir؛ وعدم استخدام بيانات bawadir كمصدر وحيد لتعاميم nca.

Details: [`docs/tos/nca.md`](tos/nca.md)

### `ncosh` — المجلس الوطني للسلامة والصحة المهنية (NCOSH)

الحكم conditional لموقع ncosh.gov.sa: robots.txt يعيد 200 بسياسة «User-agent: * / Allow: /» بلا Disallow أو Crawl-delay وكل المسارات المستخدمة مسموحة، والموقع HTML/XML ثابت بلا API/RSS، والطلب الرسمي خفيف (~5 صفحات/دورة، كاش 900s، بلا تنزيل PDF) ولا يوجد محتوى ncosh معاد نشره حاليًا. المخاطر: UA متصفح مزيف، سقوط TLS غير متحقق (-k) بسبب سلسلة ناقصة، عدم فحص robots برمجيًا، وشروط ncosh تمنع النسخ/النشر للجمهور أو تجاريًا دون موافقة خطية مسبقة. يوجد أيضًا GLOBAL/SHARED: bawadir_probe.py يخالف شروط خدمة بوادر 8(b)/8(a) ويشمل ncosh في لقطته، لكنه لا يحدد حكم ncosh لأن للجهة حاصدًا رسميًا مباشرًا عبر بروفايلها.

**Required changes:**
- استبدال «User-Agent: Mozilla/5.0» في _data/fetch_profiles/ncosh.json (وUA common.py الافتراضي Chrome) بمعرّف وصفي مثل t3meem-archive/1.0 مع رابط/بريد اتصال.
- إضافة قراءة robots.txt وتطبيق قواعدها وCrawl-delay برمجيًا في common.fetch_page/inspect_websites.py قبل الطلبات (المسارات الحالية مسموحة ولا Crawl-delay، لكن الفحص مطلوب للاستمرارية).
- تقييد/توثيق سقوط TLS -k في common.fetch_page: تفضيل تثبيت السلسلة الوسيطة أو حزمة CA الصحيحة بدل تعطيل التحقق صامتًا، وتسجيل tls_insecure في كل التقارير.
- قبل أي أرشفة أو إعادة استضافة لملفات PDF أو لقطات HTML من ncosh للجمهور أو لأغراض تجارية: الاكتفاء بالرابط الرسمي والبيانات الوصفية والإسناد، أو الحصول على موافقة خطية مسبقة من المجلس (OSHcare@ncosh.gov.sa) وفق بند حقوق الملكية.
- GLOBAL/SHARED (ليس أساس حكم ncosh): إيقاف تشغيل bawadir_probe.py/الامتناع عن أي سحب آلي لـ bawadir.io حتى موافقة خطية من hello@bawadir.io، وإزالة الاعتماد على _data/bawadir_window.json في coverage_audit.py لصالح المصدر الرسمي ncosh.gov.sa والسجل اليدوي، وعدم نسخ/إعادة نشر محتوى بوادر (المادة 8(a)/(b)).

**Mitigations:**
- الإبقاء على حجم الطلب الحالي المنخفض (~5 طلبات HTML/XML لكل دورة ncosh: 3 مصادر + تتبع صفحتين، بلا PDF تلقائي) مع الكاش 900 ثانية وretries=1 وطلب متسلسل لكل جهة.
- إضافة حد أقصى للصفحات/الروابط المكتشفة وتأخير مهذب بين الطلبات، وعدم توسيع تتبع sitemap (512 عنوانًا) إلى زحف كامل متكرر.
- الإبقاء على رابط المصدر الرسمي وإسناد المجلس الوطني للسلامة والصحة المهنية في كل بطاقة/بيان، وعدم تعديل المحتوى أو الإيحاء برعاية رسمية.
- عدم استخدام محتوى ncosh لأغراض تجارية أو إعادة توزيعه للجمهور دون موافقة كتابية؛ طلب إذن من OSHcare@ncosh.gov.sa قبل أي إعادة استضافة كاملة.
- توثيق استثناء TLS (بصمة/سبب سلسلة الشهادة الناقصة) وتفضيل تثبيت السلسلة الوسيطة بدل curl -k، مع عدم استخدام -k مع أي مضيف لا يعاني نفس المشكلة.
- مراجعة شروط ncosh دوريًا (آخر تعديل 03/12/2025) وإعادة التدقيق عند تغيّرها، والاعتماد على المصدر الرسمي ncosh.gov.sa بدل مجمّع بوادر.

Details: [`docs/tos/ncosh.md`](tos/ncosh.md)

### `nhic` — المركز الوطني للتأمين الصحي (NHIC)

فُحص موقع المركز الوطني للتأمين الصحي (www.cnhi.gov.sa) عبر البروفايل الرسمي html-section والإدراج والسكربتات المشتركة، مع تحقق حي في 2026-12-26. robots.txt يعيد HTTP 200 (154 بايت) بـ User-agent: * و Disallow: /_layouts/ و/_vti_bin/ و/_catalogs/ و Crawl-Delay: 10 و Sitemap: https://www.cnhi.gov.sa:443/sitemap.xml؛ جميع مسارات البروفايل المستخدمة فعليًا (الصفحتان الرسميتان وصفحات الأخبار وملفات PDF وsitemap.xml) مسموحة وفق RFC 9309 longest-match ولا يوجد Crawl-delay ملتزم به برمجيًا. لا توجد صفحة «شروط الاستخدام»؛ صفحات Terms البديلة 404، وصفحة «سياسة الخصوصية» الرسمية عربي/إنجليزي (HTTP 200) لا تمنع الحصد/الزحف/البوتات صراحةً لكنها تنص «يقدم المركز موقعه وخدماته للاستخدام الشخصي» وتذييل الموقع «جميع الحقوق محفوظة - مركز التأمين الصحي الوطني © 2026»، وصفحة البيانات المفتوحة تحيل إلى رخصة البيانات المفتوحة لمنصة البيانات الوطنية لا لمحتوى التعاميم. واجهة CNHI.ashx الموثقة للاستكشاف تقع تحت /_layouts/ المحظور في robots لكن لا يستدعيها أي سكربت حاليًا. الأرشيف الحالي لا يحتوي أي سند أو ملف من nhic فلا إعادة نشر قائمة. الحكم conditional بسبب غموض الشروط/الاستخدام الشخصي وحقوق النشر، وUA متصفح مزيف، وغياب فحص robots/Crawl-delay برمجيًا مع Crawl-Delay=10، وinsecure_fallback (curl -k) الافتراضي رغم سلامة TLS، وتوثيق endpoint محظور للاستكشاف، إضافة إلى مخالفة شروط bawadir.io المسجلة GLOBAL/SHARED لأن nhic يظهر في لقطة/تغطية بوادر.

**Required changes:**
- عدم استدعاء /_layouts/15/External/CNHI.ashx آليًا أو الاعتماد عليه في الاستكشاف/التوثيق لأنه يقع تحت «Disallow: /_layouts/» في robots.txt؛ إزالة الإشارة إليه كطريقة اكتشاف والاكتفاء بروابط القائمة/الصفحات الرسمية المعلنة.
- تطبيق قراءة robots.txt وفق RFC 9309 (مطابقة UA + longest-match) واحترام Crawl-Delay=10 ثوانٍ وRetry-After/التوقف عند 429/403 برمجيًا في common.fetch_page وتعيميمه على inspect_websites.py وverify_site_profile.py قبل أي جلب لـ www.cnhi.gov.sa.
- استبدال common.UA المزيف (Chrome/122) بوكيل وصفي مثل t3meem-archive/1.0 (+contact/URL) وإزالة ترويسات محاكاة المتصفح غير الضرورية.
- تعطيل/تقييد insecure_fallback (curl -k) لمضيف www.cnhi.gov.sa لأنه يتحقق بنجاح دون -k، وعدم السقوط الصامت إلى -k عالميًا.
- إبقاء أي محتوى NHIC مستقبلي link-only أو مقتبسًا مع إسناد «المركز الوطني للتأمين الصحي» ورابط المصدر الرسمي ودون تعديل؛ عدم إعادة استضافة PDF/HTML كامل علنًا دون إذن كتابي أو توضيح من المركز احترامًا لـ«الاستخدام الشخصي» و«جميع الحقوق محفوظة © 2026».

**Mitigations:**
- الإبقاء على جلب صفحتي الأنظمة والتشريعات والأخبار الرسميتين فقط (ولا PDFs) في الفحص الدوري، مع كاش 900 ثانية وretries=1 وtimeout 20–35 ثانية ووتيرة منخفضة/مهلة 10 ثوانٍ لكل مضيف.
- عدم استدعاء SharePoint REST/_api أو RssGenerator أو CNHI.ashx (المحظور في robots) وعدم إضافة أي endpoint غير معلن.
- تسجيل نتيجة/مصدر أي تحقق TLS في السجل والامتناع عن -k على www.cnhi.gov.sa.
- عند إضافة سندات NHIC مستقبلًا: حفظ العنوان والتاريخ ورابط المصدر الرسمي وإسناد الجهة، وعدم تعديل النص، وتفضيل الاقتباس/الربط الرسمي على إعادة نشر الملفات كاملة إلى أن يتضح الإذن.
- GLOBAL/SHARED: إيقاف bawadir_probe.py أو الحصول على إذن كتابي من bawadir.io التزامًا بالبند 8(b) من شروطها، وعدم إعادة توزيع محتواها خارج الاستخدام الداخلي؛ يُعالج في تدقيق bawadir ولا يغيّر حكم nhic.

Details: [`docs/tos/nhic.md`](tos/nhic.md)

### `nrrc` — هيئة الرقابة النووية والإشعاعية (NRRC)

تدقيق حي لموقع هيئة الرقابة النووية والإشعاعية (nrrc.gov.sa) أظهر أن robots.txt يعيد HTTP 200 (369 بايت، User-agent: *، Allow:/، Disallow لمسارات Umbraco الإدارية /umbraco و/umbracobackoffice و/App_Plugins و/bin و/Config/Views/umbraco_client، وبلا Crawl-delay)؛ جميع المسارات المستخدمة فعليًا (/ وأقسام «الإطار القانوني» و«المركز الإعلامي» وصفحة «اللوائح الفنية الخاصة» المكتشفة و/media/*.pdf وصفحات الشروط) مسموحة وفق RFC 9309 longest-match ولا يوجد أي مسار Disallowed. شروط الاستخدام (/ar/عام/شروط-الاستخدام/ و/en/generic/terms-of-use/، HTTP 200) لا تحظر scraping/crawling/bots صراحةً، لكنها تقيد الاستخدام بالاستخدام الشخصي وتمنع اعتراض التشغيل والحمل الكبير والإضرار بسلامة المعلومات/استمرار توفرها، وتذكر تحميل/رفع ملفات لا يملكها المستخدم أو لا يملك ترخيصها. صفحة حقوق الملكية الفكرية (/ar/عن-الهيئة/حقوق-الملكية-الفكرية/ و/en/about-nrrc/intellectual-property-rights/، HTTP 200) تسمح بالاطلاع والاستفادة للأغراض الشخصية أو غير التجارية مع الإسناد وعدم التحريف أو الإيحاء بغير الهيئة، وتمنع نسخ/إعادة إنتاج/تعديل/نشر/توزيع/استغلال أي جزء لأغراض تجارية أو مؤسسية أو إعلامية دون موافقة خطية مسبقة. الأرشيف الحالي لا يعيد استضافة أي PDF أو HTML من nrrc (0 عناصر في circulars.json/manual_items.json/arbiter_items.json ولا أصول nrrc في assets) لكن المخاطر قائمة: common.UA متصفح Chrome/122 مزيف، لا فحص برمجي لـ robots/Crawl-delay، insecure_fallback (-k) موجود افتراضيًا وإن لم يُستخدم لأن TLS يتحقق، والنقطة المكتشفة /ar/.../اللوائح-الفنية-الخاصة/ تُجلب ضمن follow، مع حاجة لإذن كتابي قبل أي أرشفة/إعادة نشر كاملة مستقبلًا. كما تُسجَّل مخالفة GLOBAL/SHARED لشروط بوادر (nrrc مدرج في لقطة بوادر بـ3 عناصر وفي تغطية auth:nrrc) دون أن تحدد حكم nrrc لوجود بروفايل رسمي مباشر. الحكم conditional مع تغييرات ومتابعة موثقة.

**Required changes:**
- استبدال common.UA المزيف (Chrome/122) وBROWSER_HEADERS بوكيل وصفي صادق مثل «t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)» وإزالة محاكاة المتصفح؛ nrrc.gov.sa يستجيب HTTP 200 لوكيل التدقيق الوصفي t3meem-tos-audit/1.0.
- إضافة فحص robots.txt وفق RFC 9309 (مطابقة UA + مجموعات + longest-match + Allow/Disallow) واحترام Crawl-delay برمجيًا في common.fetch_page أو طبقة تُستدعى قبل أي جلب من inspect_websites.py/verify_site_profile.py/probe_authorities.py؛ تخطي/رفض أي مسار Disallowed تلقائيًا وعدم استخدام /umbraco /umbracobackoffice /App_Plugins /bin /config /umbraco_client /Views مستقبلًا.
- تعطيل insecure_fallback (curl -k) افتراضيًا في common.fetch_page أو جعله صريحًا اختياريًا مع تسجيل سبب الاستخدام؛ TLS لـ nrrc.gov.sa يتحقق سليمًا (ssl_verify_result=0) فلا حاجة لأي -k.
- عدم إعادة استضافة أو نشر ملفات PDF/HTML/صور/أخبار كاملة من nrrc.gov.sa علنًا دون موافقة خطية مسبقة من الهيئة التزامًا ببند حقوق الملكية الفكرية (منع النسخ/إعادة الإنتاج/النشر/التوزيع/الاستغلال لأغراض تجارية أو مؤسسية أو إعلامية)؛ الاكتفاء بالبيانات الوصفية ورابط المصدر الرسمي مع إسناد ظاهر وعدم تحريف أو إيحاء بغير الهيئة، والاستخدام في حدود شخصي/غير تجاري. أي إضافة مستقبلية لعناصر nrrc إلى الأرشيف يجب أن تقتصر على الميتاداتا/الرابط أو تحصل على إذن كتابي موثق قبل حفظ الأصل في assets/pdf أو assets/html.
- تجنب تنزيل أصول /media/*.pdf أو الأخبار برمجيًا في الفحص الدوري ما دام بند «تحميل أو رفع ملفات ... ليست مملوكة لك أو لا تملك ترخيصاً بشأنها» قائمًا وبلا إذن؛ إبقاء البروفايل على صفحات الأقسام العامة أو الاقتصار على فحص الروابط دون حفظ الملفات، وتوثيق ذلك في docs/fetch/nrrc.md.
- إضافة حد معدل/فاصل زمني لكل مضيف (مثل تأخير 1–2 ثانية وحد تزامن 1 لـ nrrc) وتقليل إعادة المحاولات على الأخطاء العابرة التزامًا ببند عدم فرض حمل كبير/الإخلال بتوفر الخدمة؛ والإبقاء على الطلبات منخفضة الحجم وعدم تشغيل verify_site_profile --live بشكل متكرر بلا داعٍ.
- عدم الاعتماد على لقطة بوادر وحدها في تغطية auth:nrrc؛ تسجيل فحص يدوي/رسمي مؤرخ في sweep_log.authorities.nrrc أو اعتماد نتيجة الفحص الرسمي المباشر، مع الإبقاء على الأولوية للمصدر الرسمي nrrc.gov.sa.
- معالجة مخالفة شروط بوادر ضمن تدقيق id=bawadir (إيقاف bawadir_probe.py/الوصول الآلي أو الحصول على إذن كتابي من hello@bawadir.io)؛ مخالفة GLOBAL/SHARED لا تُنسب لحكم nrrc لكن يجب تتبعها في تدقيق المجمّع.
- إعادة التدقيق عند أي تغيير في robots.txt أو شروط الاستخدام/حقوق الملكية الفكرية أو عند إضافة عناصر nrrc إلى الأرشيف العام أو عند استخدام أي API/خلاصة جديدة.

**Mitigations:**
- الإبقاء على وتيرة الجلب المنخفضة الحالية (~4-6 طلبات لكل فحص لـ nrrc) مع الكاش 900s وretries=1 وعدم تشغيل حاصد متزامن/ضخم على nrrc.gov.sa التزامًا ببند الحمل الكبير.
- الإبقاء على TLS متحقق (بلا -k فعلي) وعدم استخدام أي تجاوز CAPTCHA/login/paywall/WAF أو ترويسات سرية أو API داخلي؛ nrrc.gov.sa يخدم HTML/PDF عامًا عبر HTTPS عادي.
- الاكتفاء بالصفحات العامة المسموحة في robots (/ar/... و/media/*.pdf كروابط) وعدم جلب أي مسار إداري أو ممنوع، وعدم حفظ PDFs/HTML كاملة في الأرشيف العام.
- الإبقاء على الإسناد ورابط المصدر الرسمي لأي مرجع مستقبلي، وعدم تعديل المحتوى أو نسبته لغير الهيئة، وتجنب أي استخدام تجاري/مؤسسي/إعلامي دون موافقة خطية مسبقة.
- اعتماد البيانات الوصفية/الروابط فقط في الأرشيف ما دام لا توجد موافقة كتابية، وتوثيق ذلك في docs/fetch/nrrc.md وعدم إضافة nrrc إلى assets/pdf أو assets/html.
- تسجيل مخالفة شروط bawadir (البند 8(b)/(a)) كمسألة GLOBAL/SHARED ومتابعة إصلاحها في تدقيق id=bawadir؛ لا تُستخدم لتحديد حكم nrrc الحالي.

Details: [`docs/tos/nrrc.md`](tos/nrrc.md)

### `pp` — النيابة العامة

pp.gov.sa يُخدَم حاليًا كموقع Drupal ثابت/مصدّر: الصفحة الرئيسية https://www.pp.gov.sa/ فقط (HTTP 200، 50,218 bytes، TLS متحقق ssl_verify_result=0) هي المسار الرسمي الوحيد الذي يجلبْه البروفايل والسكربتات، ولا توجد خلاصات RSS/Atom ولا sitemap ولا JSON API ولا SharePoint/Next/Strapi/search proxy ولا روابط تعاميم أو PDF (كل بطاقات الصفحة href="#" والأقسام /news و/prosecution-education و/documents-library و/knowledge و/ar/... تعيد 404). robots.txt يعيد HTTP 404 على www.pp.gov.sa وpp.gov.sa (743 bytes) بلا أي Disallow أو Crawl-delay؛ وفق RFC 9309 (4xx) لا توجد قيود والمسار المستخدم "/" غير محظور. صفحة الشروط الحالية غير منشورة (رابط التذييل «الشروط والأحكام» href="#" و/ar/terms-of-use و/terms 404)، وسياسة الخصوصية الحية (200، 70,505 bytes) للبيانات الشخصية فقط ولا تمنع الحصد؛ النسخة الرسمية المؤرشفة للشروط (Wayback 2021-10-28) تحصر الاستفادة في الاستخدام الشخصي غير الربحي مع الإسناد وتمنع النسخ/النسخ/إعادة النشر/التوزيع العلني أو التجاري والتعديل دون موافقة خطية مسبقة، مع منع الإجراءات التي تفرض حملًا غير معقول على البنية التحتية، ولا تذكر scraping/crawling/bots صراحةً. الأرشيف الحالي خالٍ تمامًا من عناصر pp/pp.gov.sa ولا يعيد استضافة PDF/HTML. الحكم conditional: لا مسار robots محظور ولا منع صريح قائم للحصد ولا إعادة نشر حالية، لكن يلزم توضيح/متابعة الشروط الحالية (الرابط مكسور والنسخة المؤرشفة مقيّدة)، واستخدام UA وصفي بدل Chrome/122 المزيف، وفحص robots/Crawl-delay برمجيًا، وتعطيل سقوط -k الافتراضي، والبقاء link-only. كما يوجد خرق GLOBAL/SHARED مستقل في مجمّع bawadir_probe.py (14 عنصر pp في لقطة bawadir) لا يحدد حكم pp لوجود جالب رسمي مباشر.

**Required changes:**
- إبقاء أرشيف pp link-only/بيانات وصفية: عدم تنزيل أو إعادة نشر PDF/HTML/نصوص كاملة للنيابة العامة علنًا أو لأغراض تجارية دون موافقة خطية مسبقة من النيابة العامة؛ أي استخدام مستقبلي يجب أن يلتزم بالاستخدام الشخصي/غير الربحي مع الإسناد الواضح «النيابة العامة — pp.gov.sa» وعدم التعديل أو الإيحاء برعاية رسمية
- استخدام User-Agent وصفي صادق مثل t3meem-archive/1.0 (+رابط/بريد تواصل) بدل common.UA المزيف Chrome/122؛ الفحص الحي أثبت أن الوكيل الوصفي يعيد 200 (50,218 bytes) للصفحة الرئيسية فلا حاجة لانتحال متصفح
- إضافة قراءة robots.txt وتقييم RFC 9309 (مطابقة User-Agent + longest-match) ودعم Crawl-delay برمجيًا في common.fetch_page قبل كل طلب (مع معاملة 404 كـunavailable/بلا قواعد وتسجيلها) وتعميمها على inspect_websites.py وverify_site_profile.py وprobe_authorities.py
- تعطيل/تقييد insecure_fallback (curl -k) افتراضيًا وجعله قرارًا صريحًا مسجلًا لكل مضيف؛ TLS الخاص بـpp.gov.sa متحقق (ssl_verify_result=0) فلا حاجة لـ-k
- متابعة الشروط الحالية للنيابة العامة يدويًا: رابط «الشروط والأحكام» في التذييل href="#" و/ar/terms-of-use يعيد 404؛ توثيق/طلب نسخة حالية أو إذن قبل أي توسيع مستقبلي للحصد خارج الصفحة الرئيسية
- GLOBAL/SHARED (مجمّع bawadir): إيقاف bawadir_probe.py أو الحصول على إذن كتابي من Bawadir قبل أي زحف/وصول آلي، والامتناع عن نسخ/إعادة نشر لقطة bawadir خارج الاستخدام الداخلي وفق شروطها §8(a)/(b)، وعدم استخدام لقطة bawadir كمصدر رسمي لـpp

**Mitigations:**
- الوتيرة منخفضة جدًا: مصدر واحد فقط https://www.pp.gov.sa/ (~50KB) بطلب GET واحد لكل دورة فحص، كاش 900s، retries=1، timeout 20–35s، ومعالجة متسلسلة لموارد pp؛ لا تنزيل PDF ولا تتبع روابط ولا طلبات API
- لا إعادة استضافة حالية: الأرشيف خالٍ من عناصر pp/pp.gov.sa ولا توجد أصول PDF/HTML محلية؛ البروفايل link-only/بيانات وصفية فقط
- TLS متحقق (ssl_verify_result=0) و-k غير مستخدم؛ لا CAPTCHA/login/paywall bypass ولا WAF bypass ولا نقاط داخلية غير موثقة
- UA وصفي t3meem-archive/1.0 يعمل حيًا على الصفحة الرئيسية (HTTP 200، 50,218 bytes) فيمكن إزالة انتحال Chrome/122 دون فقدان الوصول
- robots.txt يعيد 404 بلا قواعد ولا Crawl-delay وفق RFC 9309، والمسار المستخدم الوحيد "/" غير محظور
- coverage_audit.py يعامل pp كفحص يدوي auth:pp ولا يجلب الموقع؛ monitor.py يستدعي inspect_websites.py بدورة واحدة خفيفة
- عند عودة الأقسام التفصيلية مستقبلًا: إعادة فحص robots والشروط الحالية أولًا، والإبقاء على طلبات منخفضة ومهذوبة، وعدم إعادة نشر المحتوى الكامل دون إذن/إسناد

Details: [`docs/tos/pp.md`](tos/pp.md)

### `rcjy` — الهيئة الملكية للجبيل وينبع (RCJY)

فُحصت مصادر الهيئة الملكية للجبيل وينبع (rcjy) الرسمية: البروفايل _data/fetch_profiles/rcjy.json (صفحتا HTML /ar/rules-and-regulations و/ar/news)، الإدراج https://www.rcjy.gov.sa/ar/ في authorities.json، وسكربتات common.py وinspect_websites.py وverify_site_profile.py وmonitor.py وcoverage_audit.py وprobe_authorities.py. الموقع أعاد HTTP 503 (Service Unavailable، صفحة خطأ 752 بايت) لكل الطلبات الحية أثناء التدقيق بما فيها robots.txt والشروط، لذا استُند إلى آخر لقطة أرشيفية رسمية (Wayback 2026-05-01) وإلى فهرس البحث للصفحات الرسمية، مع توثيق حالة 503. robots.txt المؤرشف (ثابت من 2026-02-01 إلى 2026-05-01) يمنع /documents/* و/w/* و/web/rcjy-internet/* وبوابات Liferay، ولا يوجد Crawl-delay؛ مسارات الجلب النشطة (/ar/, /ar/rules-and-regulations, /ar/news, /ar/w/news/<slug>) مسموحة، لكن ملف PDF المدرج في discovered.circular_urls تحت /documents/... محظور. لا يجلب أي سكربت هذا الـPDF ولا يوجد أي عنصر rcjy مؤرشف أو مُعاد نشره، لذلك لا توجد مخالفة robots قائمة الآن. الشروط الرسمية لا تمنع الحصد الآلي صراحةً، لكنها تقصر الخدمات على الاستخدام الشخصي وتمنع «نقل أو نسخ المحتويات» و«إعادة نشرها» دون إذن، مع تحذير من UA متصفح مزيف وغياب فحص robots/Crawl-delay برمجيًا وسقوط TLS -k المحتمل. الحكم conditional مع تغييرات/توصيات واضحة، إضافة إلى GLOBAL/SHARED لسكربت بوادر الذي يخالف شروط bawadir.io.

**Required changes:**
- عدم جلب أو تنزيل الرابط https://www.rcjy.gov.sa/documents/...pdf/... أو أي مسار يبدأ بـ /documents/ أو /w/ أو /web/rcjy-internet/ لأنه محظور في robots.txt المؤرشف (Disallow: /documents/*، /w/*، /web/rcjy-internet/*)؛ إزالة الرابط من discovered.circular_urls أو وسمه صراحةً بأنه disallowed ومحظور الجلب، وتحديث docs/fetch/rcjy.md لتحذير المستخدم من زرّي «تحميل/معاينة» ومن عدم اتباع رابط الـPDF آليًا/يدويًا عبر /documents/.
- تصحيح وصف robots.txt في _data/fetch_profiles/rcjy.json وdocs/fetch/rcjy.md ليشمل Disallow: /documents/* و/w/* و/web/rcjy-internet/* وSitemap https، وإعادة جلب robots.txt الحي وتحديث الوصف بعد زوال HTTP 503.
- إضافة قراءة robots.txt وتطبيق RFC 9309 (مطابقة UA، longest-match، wildcards) واحترام Crawl-delay برمجيًا قبل الطلبات في common.fetch_page، واستخدامه في inspect_websites.py وverify_site_profile.py وprobe_authorities.py، مع تخطي/تسجيل أي مسار Disallowed.
- استبدال User-Agent المزيف Chrome/122 في common.py بوكيل وصفي يذكر t3meem والغرض وجهة اتصال/رابطًا للمشروع بدل انتحال متصفح.
- جعل insecure_fallback صريحًا ومسجلًا لكل مضيف (أو تعطيله لـ rcjy) بدل السقوط التلقائي الصامت إلى curl -k عند أخطاء TLS.
- عدم إعادة نشر أو استضافة ملفات PDF أو لقطات HTML كاملة من rcjy علنًا دون إذن كتابي مسبق من الهيئة؛ الاكتفاء بالبيانات الوصفية/المقتطفات القصيرة ورابط المصدر الرسمي والإسناد وعدم الإيحاء برعاية رسمية أو عرض المحتوى في إطار (framing) بسبب بند «منع نقل أو نسخ المحتويات».
- GLOBAL/SHARED: إيقاف bawadir_probe.py أو الحصول على إذن كتابي من bawadir.io (hello@bawadir.io) قبل أي زحف آلي، وعدم نسخ/إعادة توزيع محتوى بوادر خارج الاستخدام الداخلي.

**Mitigations:**
- الإبقاء على حجم الجلب الحالي المنخفض (مصدرا البروفايل فقط + حتى رابطين مكتشفين، كاش 900s، retries=1، timeout 20-35s) وعدم توسيع الزحف إلى sitemap أو PDFs أو صفحات الأخبار التفصيلية.
- عدم تجاوز CAPTCHA/تسجيل الدخول/WAF/paywall أو استخدام ترويسات سرية؛ الاكتفاء بـ GET عام وترويسات مقبولة (Accept-Language) دون محاكاة متصفح كاملة.
- الاكتفاء حالياً بعدم إضافة أي عنصر من rcjy أو نسخ أصوله إلى assets/ حتى تصحيح مسار الـPDF ومراجعة الشروط؛ وأي إضافة مستقبلية تكون برابط رسمي وإسناد ومقتطف قصير فقط.
- إعادة التحقق يدويًا من robots.txt والشروط عند عودة الموقع من HTTP 503 وتحديث ملف التدقيق إن ظهرت قاعدة أو بند جديد.

Details: [`docs/tos/rcjy.md`](tos/rcjy.md)

### `rcmc` — الهيئة الملكية لمدينة مكة المكرمة والمشاعر المقدسة (RCMC)

الحكم conditional لموقع rcmc.gov.sa: robots.txt يعيد HTTP 200 («User-agent: * / Allow: /» مع Disallow لـ /search و/en-us/search و/en-us/developed-districts-program وبلا Crawl-delay)، وكل المسارات المستخدمة فعليًا (/news وترقيمها و/الأخبار، /media-center/guidelines وملفات PDF المكتشفة، /e-services/tnc، /sitemap.xml، والإدراج /) مسموحة وفق RFC 9309 longest-match لكلٍّ من common.UA وUA البروفايل «Mozilla/5.0». الموقع HTML/XML ثابت بلا RSS/API/SharePoint/Next/Strapi، والجلب الرسمي خفيف (~6 صفحات HTML/XML لكل دورة، كاش 900s، بلا تنزيل PDF تلقائي) وTLS متحقق فعليًا (tls_insecure=false). المخاطر: سياسة الاستخدام الرسمية (عربي/إنجليزي) لا تمنع الحصد الآلي بعبارة صريحة لكنها تقصر الاستخدام على غير التجاري/الاستخدام الخاص وتمنع نسخ/تعديل/إعادة إنتاج/توزيع المحتوى دون موافقة خطية مسبقة مع جميع الحقوق محفوظة؛ والأرشيف لا يحوي حاليًا أي عنصر rcmc ولا يعيد استضافة PDF/HTML، لكن البروفايل يوثّق 10 روابط PDF؛ كما أن UA متصفح مزيف، ولا يوجد فحص برمجي لـ robots/Crawl-delay، وcommon.fetch_page يحتفظ بسقوط TLS صامت إلى -k (غير مستخدم هنا). يوجد أيضًا GLOBAL/SHARED: bawadir_probe.py يخالف شروط خدمة بوادر 8(b)/8(a) ويشمل rcmc في لقطته (14 عنصرًا)، لكنه لا يحدد حكم rcmc لأن للجهة حاصدًا رسميًا مباشرًا عبر بروفايلها.

**Required changes:**
- استبدال «User-Agent: Mozilla/5.0» في _data/fetch_profiles/rcmc.json وUA common.UA الافتراضي (Chrome/122) وBROWSER_HEADERS بوكيل وصفي مثل «t3meem-archive/1.0 (+URL/contact)» وإزالة انتحال المتصفح.
- إضافة قراءة robots.txt وتطبيق قواعدها وفق RFC 9309 (مطابقة UA + longest-match) واحترام Crawl-delay برمجيًا في common.fetch_page وinspect_websites.py وverify_site_profile.py وprobe_authorities.py، وتخطي/تسجيل أي مسار Disallowed مثل /search و/en-us/search و/en-us/developed-districts-program قبل الطلب.
- جعل insecure_fallback في common.fetch_page صريحًا اختياريًا/مسجلًا لكل مضيف بدل السقوط الصامت إلى curl -k؛ لا حاجة لأي -k مع rcmc لأن TLS متحقق (tls_insecure=false).
- قبل أي أرشفة أو إعادة استضافة علنية لملفات PDF أو لقطات HTML من rcmc: الاكتفاء بالبيانات الوصفية/مقتطف قصير مع رابط المصدر الرسمي وإسناد الهيئة، أو الحصول على موافقة خطية مسبقة من الهيئة الملكية لمدينة مكة المكرمة والمشاعر المقدسة (Care@rcmc.gov.sa) وفق سياسة الاستخدام؛ وعدم الاستفادة التجارية من المحتوى وعدم تعديله أو الإيحاء برعاية رسمية.
- الامتناع عن استخدام POST /news/getnews آليًا ما لم يُضبط بمعدل منخفض جدًا وموثق (يكفي GET /news?page=N للاكتشاف)، وعدم اعتباره API عامًا مرخصًا لعدم وجود شروط API منشورة.
- GLOBAL/SHARED (ليس أساس حكم rcmc): إيقاف bawadir_probe.py وعدم أي جلب آلي لـ bawadir.io حتى الحصول على إذن كتابي من hello@bawadir.io، وإزالة الاعتماد على لقطة _data/bawadir_window.json في coverage_audit.py/sweep_log لصالح المصدر الرسمي rcmc.gov.sa والسجل اليدوي، وعدم نسخ/إعادة نشر محتوى بوادر (المادة 8(a)/(b)).
- تحسين select_discovery_links/circular_candidates لتفادي المرشحين الكاذبين («English»، «تعرّف أكثر») وتوثيق ذلك، مع الإبقاء على follow=2 أو تقليله.

**Mitigations:**
- الإبقاء على الوتيرة المنخفضة الحالية لـ rcmc (~6 صفحات HTML/XML لكل دورة: 4 مصادر بروفايل + حتى صفحتين داخليتين، كاش 900s، retries=1، timeout 20–35s، طلب متسلسل لكل جهة، بلا تنزيل PDF تلقائي بسبب EXCLUDE_EXT) وverify_site_profile.py --live على 4 مصادر فقط.
- الاعتماد على الروابط الرسمية فقط في البيانات الوصفية/الفهرس (كل عناصر rcmc الـ14 في لقطة بوادر تحمل source إلى www.rcmc.gov.sa/news/...) والحفاظ على الإسناد ورابط المصدر في أي سجل مستقبلي، بلا تعديل محتوى أو إيحاء برعاية رسمية.
- عدم إعادة استضافة PDF/HTML أو لقطات HTML كاملة علنًا دون موافقة كتابية مسبقة؛ حاليًا الأرشيف بلا أي عنصر rcmc وبلا مجلد assets/ فلا مخالفة إعادة نشر قائمة.
- عدم تجاوز CAPTCHA/login/paywall/WAF أو استخدام كوكيز/ترويسات سرية أو APIs داخلية؛ الاكتفاء بـ GET العام لـ HTML/XML والتحقق من أن POST /news/getnews غير مستخدم.
- توثيق أن TLS لـ rcmc سليم (ssl_verify_result=0، CN=www.rcmc.gov.sa، Sectigo DV R36 حتى 2027-03-09) وعدم استخدام -k، وتفضيل إصلاح/تثبيت السلسلة في المضيفين الآخرين بدل fallback صامت.
- مراجعة سياسة الاستخدام دوريًا (آخر تعديل عربي 10/06/2026، إنجليزي 15/09/2026) وrobots.txt (Last-Modified 2026-10-19) وإعادة التدقيق عند أي تغيير أو قبل أي أرشفة/نشر جديد.
- GLOBAL/SHARED: إيقاف الاعتماد على مجمّع بوادر للجهة وتوثيق أن مخالفة شروط بوادر تُعالج في تدقيق id=bawadir ولا تغيّر حكم rcmc.

Details: [`docs/tos/rcmc.md`](tos/rcmc.md)

### `rcrc` — الهيئة الملكية لمدينة الرياض (RCRC)

تدقيق حي لموقع الهيئة الملكية لمدينة الرياض (www.rcrc.gov.sa) أظهر أن robots.txt يعيد HTTP 200 (143 بايت مفكوكة، Content-Length مضغوط 111) ويحوي User-agent: * مع Disallow: /wp-admin/ وAllow: /ajax.php وإعلان sitemap.xml وsitemap.rss، وبلا Crawl-delay؛ جميع المسارات المستخدمة فعليًا (الجذر /، /news-ar/، /wp-json/wp/v2/posts و/search، /publications/، خلاصات /publications/feed/ و/category/news-ar/feed/ و/feed/، و/sitemap.xml و/expanded feeds/ وصفحات التفاصيل وملفات PDF المكتشفة) لا تطابق أي Disallow وفق RFC 9309 longest-match => Allowed. شروط الاستخدام الرسمية (/terms-of-use-ar/ و/en/terms-of-use/، HTTP 200، آخر تعديل 01/07/2026) لا تحظر scraping/crawling/bots/data mining صراحةً، لكنها تمنح الإذن بزيارة الموقع واستخدام المحتوى «فقط للاستخدامات غير التجارية» وتنص: «يمكنك الاستفادة من محتوى الموقع لاستخدامك الخاص فقط؛ وليس لنسخ المحتوى أو تعديله أو إعادة إنتاجه أو توزيعه دون الحصول على موافقتنا الخطية المسبقة. أنت توافق على عدم الاستفادة تجارياً من محتوى الموقع» (وبالإنجليزية: «access its Contents solely for Your own private use; and not to copy, amend, reproduce or distribute the Content without obtaining Our prior written consent»). الأرشيف الحالي لا يعيد استضافة أي PDF/HTML من rcrc (0 عناصر في circulars/manual/arbiter و0 أصول في assets) والبروفايل الرسمي (json-api) وسكربتات الفحص تجلب صفحات/واجهات عامة فقط بلا حفظ محتوى كامل؛ لكن أي أرشفة/إعادة نشر مستقبلية للـPDF أو HTML أو الأخبار تتطلب موافقة كتابية مسبقة. مخاطر إضافية قابلة للإدارة: common.UA متصفح Chrome/122 مزيف، لا فحص برمجي لـ robots/Crawl-delay، insecure_fallback (-k) موجود افتراضيًا وإن لم يُستخدم لأن TLS متحقق، والاعتماد في التغطية على لقطة بوادر (87 عنصرًا) التي يخالف جلبها الآلي شروط بوادر البند 8(b) — مخالفة GLOBAL/SHARED مسجلة في تدقيق id=bawadir ولا تحدد حكم rcrc لوجود بروفايل رسمي مباشر. النطاق: مكوّنات الموقع الرسمي لـ rcrc فقط؛ الحكم conditional مع تغييرات ومتابعة موثقة.

**Required changes:**
- استبدال common.UA المزيف (Chrome/122) وBROWSER_HEADERS بوكيل وصفي صادق مثل «t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)»؛ www.rcrc.gov.sa يقبل وكيل التدقيق الوصفي t3meem-tos-audit/1.0 ويعيد 200 على robots/terms/البروفايل.
- إضافة فحص robots.txt وفق RFC 9309 (مطابقة UA + مجموعات + longest-match + Allow/Disallow) واحترام Crawl-delay برمجيًا في common.fetch_page أو طبقة تُستدعى قبل inspect_websites.py/verify_site_profile.py/probe_authorities.py/harvest_feeds.py؛ رفض أي مسار Disallowed تلقائيًا (حاليًا /wp-admin/ هو الوحيد الممنوع وغير مستخدم).
- تعطيل insecure_fallback (curl -k) افتراضيًا في common.fetch_page أو جعله صريحًا اختياريًا مع تسجيل سبب الاستخدام؛ TLS لـ www.rcrc.gov.sa يتحقق سليمًا (DigiCert G5 حتى 2027-06-26، ssl_verify_result=0) فلا حاجة لأي -k.
- عدم إعادة استضافة أو نشر ملفات PDF/HTML/صور/نصوص الأخبار كاملة من rcrc.gov.sa علنًا دون موافقة خطية مسبقة من الهيئة التزامًا بشروط الاستخدام («ليس لنسخ المحتوى أو تعديله أو إعادة إنتاجه أو توزيعه دون الحصول على موافقتنا الخطية المسبقة» و«You will access its Contents solely for Your own private use» وتقييد الاستخدام بغير التجاري). الاكتفاء بالبيانات الوصفية ورابط المصدر الرسمي مع إسناد ظاهر وعدم تحريف أو إيحاء بغير الهيئة، والاستخدام في حدود غير تجارية/خاصة؛ أي إضافة مستقبلية لعناصر rcrc إلى الأرشيف يجب أن تقتصر على الميتاداتا/الرابط أو تحصل على إذن كتابي موثق قبل حفظ الأصل في assets/pdf أو assets/html.
- إبقاء البروفايل على الصفحات/الواجهات العامة فقط وعدم تنزيل أصول /static/app/uploads/**/*.pdf أو حفظ HTML كامل برمجيًا دون إذن؛ توثيق ذلك في docs/fetch/rcrc.md، وعدم تشغيل الحصد الكامل لـ572 منشورًا/196 إصدارًا/58 صفحة RSS دفعة واحدة.
- إضافة حد معدل/فاصل زمني لكل مضيف (مثل تأخير 1–2 ثانية وحد تزامن 1 لـ www.rcrc.gov.sa) وتقليل تكرار verify_site_profile --live (6 مصادر دون كاش) وinspect_websites (6 مصادر) وعدم تشغيلها مع monitor/harvest_feeds في نفس اللحظة؛ احترام حدود per_page=100 في WordPress REST وعدم إجراء طلبات متوازية كثيرة على rcrc.
- إزالة التكرار في inspect_websites بين /news-ar/ و/ar/news-ar/ (الثاني يحوّل 301 إلى الأول) ومراجعة الخلاصات المكتشفة غير المستخدمة (/sitemap/ و/comments/feed/) وتقييد discovery للصفحات ذات الصلة فقط.
- عدم الاعتماد على لقطة بوادر وحدها في تغطية auth:rcrc؛ تسجيل فحص يدوي/رسمي مؤرخ في sweep_log.authorities.rcrc أو اعتماد نتيجة الفحص الرسمي المباشر، مع الإبقاء على الأولوية للمصدر الرسمي www.rcrc.gov.sa.
- معالجة مخالفة شروط بوادر ضمن تدقيق id=bawadir (إيقاف bawadir_probe.py/الوصول الآلي أو الحصول على إذن كتابي من hello@bawadir.io)؛ المخالفة GLOBAL/SHARED لا تُنسب لحكم rcrc لكن يجب تتبعها في تدقيق المجمّع.
- إعادة التدقيق عند أي تغيير في robots.txt أو شروط الاستخدام/الخصوصية/إخلاء المسؤولية/البيانات المفتوحة أو عند إضافة عناصر rcrc إلى الأرشيف العام أو استخدام أي API/خلاصة جديدة أو تغيير إعدادات UA/TLS.

**Mitigations:**
- الإبقاء على وتيرة الجلب المنخفضة الحالية (~6 مصادر بروفايل لكل فحص، طلب واحد للجذر، طلب واحد لـ /feed/، كاش 900s، retries=1) وعدم تنفيذ حصد كامل متزامن أو متكرر على www.rcrc.gov.sa؛ /publications/feed/ و/category/news-ar/feed/ بدائل خفيفة عبر ?paged عند الحاجة.
- الإبقاء على TLS متحقق (بلا -k فعلي) وعدم استخدام أي تجاوز CAPTCHA/login/paywall/WAF أو ترويسات سرية أو نقاط API داخلية؛ WordPress REST /wp-json/wp/v2/posts و/search مسارات عامة موثقة والجذر 403 لا يُتجاوز.
- الاكتفاء بالصفحات والواجهات العامة المسموحة في robots (/، /news-ar/، /publications/، /wp-json/wp/v2/*، الخلاصات، sitemap) وعدم جلب /wp-admin/ أو أي مسار ممنوع، وعدم حفظ PDFs/HTML كاملة في الأرشيف العام.
- الاكتفاء بالبيانات الوصفية/الروابط والإسناد ورابط المصدر الرسمي في أي مرجع مستقبلي، وعدم تعديل المحتوى أو نسبته لغير الهيئة، وتجنب أي استخدام تجاري دون موافقة خطية مسبقة، وتوثيق ذلك في docs/fetch/rcrc.md.
- طلب موافقة كتابية من الهيئة (info@rcrc.gov.sa) قبل أي أرشفة/إعادة نشر لملفات PDF أو HTML أو صور أو نصوص أخبار كاملة؛ حتى ذلك الحين عدم إضافة rcrc إلى assets/pdf أو assets/html.
- تسجيل مخالفة شروط bawadir (البند 8(b)/(a)) كمسألة GLOBAL/SHARED ومتابعة إصلاحها في تدقيق id=bawadir؛ لا تُستخدم لتحديد حكم rcrc الحالي.
- مراجعة شروط الاستخدام الدورية (آخر تعديل 01/07/2026) وسياسة الخصوصية (08/11/2026) وإخلاء المسؤولية (30/06/2026) قبل أي توسيع للحصد؛ وتجنب الاعتماد على my.gov.sa/ar/content/e-participation لأنه يحجب بـCloudflare 403.

Details: [`docs/tos/rcrc.md`](tos/rcrc.md)

### `rcu` — الهيئة الملكية لمحافظة العلا (RCU)

فُحص موقع الهيئة الملكية لمحافظة العلا (www.rcu.gov.sa) المستخدم مباشرة عبر البروفايل وسكربتات الفحص: robots.txt يعيد HTTP 200 (120 بايت: User-agent: * مع Disallow لـ /admin/ و/login/ و/checkout/ وبلا Crawl-delay)، وكل المسارات المستخدمة فعليًا (الصفحة الرئيسية، صفحات الأدوات التنظيمية الثلاث، صفحة الأخبار، وروابط /getmedia/*.pdf المكتشفة/الموثقة) مسموحة وفق RFC 9309 longest-match لكل من common.UA (Chrome/122) وUA البروفايل «Mozilla/5.0»، ولا يوجد أي مسار Disallowed. لا توجد صفحة شروط استخدام منفصلة (/terms و/terms-of-use و/terms-and-conditions تعيد 404)، لكن «سياسة الاستخدام الآمن» (https://www.rcu.gov.sa/secure-usage-policy) تعمل كشروط استخدام وتنص: «الملكية الفكرية: جميع محتويات هذا الموقع محمية بموجب أنظمة واتفاقيات ومعاهدات الملكية الفكرية... ويحظر الاستخدام أو النشر أو النسخ غير المصرح به» و«Unauthorized use, publication, or reproduction is prohibited»، مع «إخلاء مسؤولية» يؤكد «تحتفظ الهيئة بكافة حقوق النشر والملكية الفكرية لكافة محتويات الموقع». لا يوجد منع صريح للحصد/الزحف الآلي أو bots/data mining، والسياسة لا تمنع قراءة الصفحات العامة صراحةً؛ لكن الحظر العام للاستخدام/النشر/النسخ غير المصرح به يجعل أي أرشفة أو إعادة استضافة كاملة لملفات PDF/HTML مستقبلًا محفوفة بالمخاطر. الأرشيف الحالي لا يحوي أي عنصر rcu (0 في circulars/manual/arbiter/overrides ولا مجلد assets) ولا يجلب أي سكربت ملفات PDF تلقائيًا، لذا لا توجد مخالفة نشر/إعادة استضافة نشطة. المخاطر القائمة: UA متصفح مزيف في البروفايل وcommon.py، غياب فحص robots/Crawl-delay برمجيًا، وinsecure_fallback الصامت إلى curl -k (غير مستخدم لأن TLS يتحقق)، إضافة إلى مخالفة GLOBAL/SHARED لشروط bawadir.io البند 8(b)/(a) عبر bawadir_probe.py الذي يجلب كتالوج 78 جهة ومنها rcu (0 عناصر داخل النافذة) ولا تحدد حكم rcu لوجود بروفايل رسمي مباشر. الحكم conditional مع تخفيفات وتغييرات موثقة.

**Required changes:**
- استبدال UA المزيف: تعديل _data/fetch_profiles/rcu.json «User-Agent: Mozilla/5.0» وcommon.UA (Chrome/122) وBROWSER_HEADERS إلى وكيل وصفي صادق مثل «t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)» أو بريد اتصال؛ www.rcu.gov.sa يستجيب HTTP 200 لوكيل التدقيق الوصفي t3meem-tos-audit/1.0.
- إضافة قراءة robots.txt وتطبيق RFC 9309 (مطابقة UA + longest-match + Allow/Disallow) واحترام Crawl-delay برمجيًا في common.fetch_page/طبقة الجلب وكل مستدعي inspect_websites.py وverify_site_profile.py وprobe_authorities.py، ورفض أي طلب يطابق /admin/ أو /login/ أو /checkout/ (الحالي بلا Crawl-delay وبلا مسارات محظورة مستخدمة).
- تعطيل insecure_fallback (curl -k) افتراضيًا في common.fetch_page أو جعله صريحًا اختياريًا مع تسجيل السبب؛ TLS لـ www.rcu.gov.sa يتحقق سليمًا (ssl_verify_result=0 وtls_insecure=false) فلا حاجة لأي -k.
- الامتناع عن حفظ أو إعادة استضافة أو نشر ملفات PDF/HTML/لقطات HTML كاملة من www.rcu.gov.sa علنًا دون موافقة كتابية مسبقة من الهيئة، التزامًا ببند الملكية الفكرية («يحظر الاستخدام أو النشر أو النسخ غير المصرح به») وحقوق النشر المحفوظة؛ الاكتفاء بالبيانات الوصفية/مقتطف قصير مع رابط المصدر الرسمي وإسناد الهيئة («الهيئة الملكية لمحافظة العلا (RCU)»). أي عنصر rcu مستقبلي يجب أن يكون link/ميتاداتا فقط أو يُرفق بإذن كتابي موثق قبل وضع الأصل في assets/pdf أو assets/html.
- إبقاء السكربتات على عدم تنزيل /getmedia/*.pdf تلقائيًا (EXCLUDE_EXT الحالي) وعدم إضافة حاصد PDF/HTML لـ rcu ما دامت السياسة لا تمنح ترخيص نسخ/نشر؛ وتحديث docs/fetch/rcu.md/البروفايل ليعكسا 7 ملفات PDF إنجليزية حاليًا (المجموع الحي 20 رابط PDF) بدل ملاحظة 8.
- إضافة حد/فاصل زمني مهذب لكل مضيف (مثل تأخير 1–2 ثانية وتزامن 1 لـ rcu) ومعالجة 429/Retry-After/backoff، مع الإبقاء على العدد المنخفض الحالي (3–4 صفحات/دورة) وعدم تشغيل verify_site_profile --live بشكل متكرر بلا داعٍ.
- GLOBAL/SHARED (ليس أساس حكم rcu): إيقاف bawadir_probe.py وعدم أي جلب آلي لـ bawadir.io حتى الحصول على إذن كتابي صريح من hello@bawadir.io، ومنع النسخ/إعادة النشر العلني لمحتوى بوادر التزامًا بالبند 8(a)/(b)/(9)، واستبدال الاعتماد على لقطة بوادر في sweep_log.authorities.rcu بفحص رسمي/مباشر مؤرخ لـ www.rcu.gov.sa (مع الإبقاء على الأولوية للمصدر الرسمي).
- إعادة التدقيق عند أي تغيير في robots.txt أو سياسة الاستخدام الآمن/إخلاء المسؤولية أو عند إضافة أي عنصر rcu إلى الأرشيف العام أو استخدام API/خلاصة جديدة.

**Mitigations:**
- الإبقاء على الوتيرة المنخفضة الحالية لـ www.rcu.gov.sa (~3 صفحات HTML لكل inspect_websites، 4 مصادر لكل verify_site_profile --live، طلب واحد لكل probe_authorities؛ كاش 900s، retries=1، timeout 20–35s، طلب متسلسل لكل جهة، EXCLUDE_EXT يمنع تنزيل PDF) وعدم تشغيل جلب متزامن/ضخم للمضيف.
- عدم تجاوز CAPTCHA/login/paywall/WAF أو استخدام كوكيز/ترويسات سرية أو API داخلي؛ الاكتفاء بـ GET عام لصفحات HTML المسموحة في robots (والتي أعادت HTTP 200 بلا أي مقاومة) وعدم استدعاء /admin/ /login/ /checkout/.
- الإبقاء على TLS متحقق فعليًا (ssl_verify_result=0؛ tls_insecure=false في inspection_state/authority_probe/verify) وعدم استخدام -k؛ وتعويض مخاطرة insecure_fallback بمراقبة أعلام tls_insecure في الحالة والتقارير.
- حماية حقوق النشر عمليًا: لا يوجد حاليًا أي عنصر rcu أو أصل PDF/HTML في الأرشيف/المستودع؛ إبقاء البروفايل والوثائق روابط فقط، واستخدام رابط المصدر الرسمي وإسناد الهيئة في أي إشارة مستقبلية، وعدم الإيحاء برعاية رسمية أو تعديل المحتوى.
- الاعتماد على المصدر الرسمي المباشر www.rcu.gov.sa (بروفايل + inspect_websites + سجل الفحص اليدوي/الآلي) بدل لقطة بوادر للتغطية؛ تسجيل أي تغيير/فحص في sweep_log.authorities.rcu أو via inspection_state.
- تسجيل مخالفة شروط bawadir (8(b)/(a)) كمسألة GLOBAL/SHARED ومتابعة إصلاحها في تدقيق id=bawadir؛ لا تُستخدم وحدها لتحديد حكم rcu.

Details: [`docs/tos/rcu.md`](tos/rcu.md)

### `rdia` — هيئة تنمية البحث والتطوير والابتكار (RDIA)

فُحص الموقع الرسمي https://rdia.gov.sa/ وسكربتات الجلب المباشرة المرتبطة به (بروفايل html-section، authorities.json، inspect_websites.py، verify_site_profile.py، monitor.py، coverage_audit.py، common.py). robots.txt يعيد HTTP 200 بقاعدة User-agent: * / Allow: / بلا أي Disallow ولا Crawl-delay، وجميع المسارات المستخدمة (صفحة الأدلة واللوائح ومرآتها الإنجليزية والأخبار وsitemap و7 روابط PDF مكتشفة) مسموحة وفق RFC 9309 longest-match. صفحة «الشروط والأحكام» الرسمية (عربية وإنجليزية) لا تحظر الحصد أو الزحف أو البوتات صراحةً، لكنها تحظر «أي إجراء يفرض حملاً غير معقول أو كبير» وتشترط موافقة خطية مسبقة لبيع/نسخ/استنساخ/إعادة طبع/تحميل/نشر/توزيع محتوى البوابة للجمهور أو للأغراض التجارية، مع استثناء الاقتباس للأغراض العلمية والبحثية ونشر الوعي المجانية بشرط الإحالة إلى البوابة، وتمنع منعًا باتًا تعديل المحتوى. لا يحتوي الأرشيف حاليًا أي سند أو أصل لـ rdia فلا توجد إعادة نشر فعلية. المخاطر قابلة للإدارة: UA متصفح مزيف Chrome/122، غياب فحص robots/Crawl-delay برمجيًا، احتمال سقوط TLS إلى curl -k، وغموض «الاقتباس» مقابل إعادة نشر PDF كاملة مستقبلًا؛ إضافةً إلى مسألة GLOBAL/SHARED في مجمّع بوادر (بند 8(b) يمنع الحصد الآلي) لا تحدد حكم الموقع الرسمي. الحكم conditional مع mitigations.

**Mitigations:**
- تغيير User-Agent في common.py (أو ترويسة في بروفايل rdia) إلى وكيل وصفي مثل t3meem-archive/1.0 (+contact) بدلًا من Mozilla/Chrome/122 المزيف.
- إضافة قراءة برمجية لـ robots.txt وتطبيق RFC 9309 وCrawl-delay وRetry-After قبل الطلبات في common.fetch_page، مع التوقف عند 429/403 وعدم إعادة المحاولة العنيفة.
- تقييد insecure_fallback أو تسجيل سبب السقوط إلى curl -k لكل مضيف؛ على rdia الشهادة صحيحة ولا حاجة إلى -k.
- عند أرشفة أي وثيقة rdia مستقبلًا: الإبقاء على رابط المصدر الرسمي وإسناد «هيئة تنمية البحث والتطوير والابتكار (RDIA)» وعدم تعديل النص؛ تفضيل الاقتباس/الربط الرسمي على إعادة نشر PDF/HTML كامل إلى أن يُحصل على إذن كتابي مسبق أو يتضح نطاق استثناء البحث/نشر الوعي.
- الاستمرار في الاعتماد على صفحات HTML العامة وsitemap.xml فقط وعدم استدعاء POST /umbraco/surface/Report/SearchReports أو أي endpoints داخلية غير معلنة.
- إبقاء الوتيرة منخفضة (كاش 900 ثانية، retries=1، عدم تنزيل PDFs تلقائيًا أثناء الفحص، وعدم تتبع روابط discovered).
- GLOBAL/SHARED: إيقاف bawadir_probe.py أو الحصول على إذن/Terms تسمح بالحصد الآلي من bawadir.io التزامًا بالبند 8(b).

Details: [`docs/tos/rdia.md`](tos/rdia.md)

### `rega` — الهيئة العامة للعقار

فُحصت جميع مصادر الهيئة العامة للعقار (rega) المستخدمة: البروفايل _data/fetch_profiles/rega.json (صفحة التعاميم HTML مع ترويسة User-Agent متصفح، 5 روابط PDF مكتشفة، وخلاصة /rss وخريطة /sitemap)، ومدخل rega في _data/authorities.json، وdocs/fetch/rega.md، و_data/feeds.json (لا يوجد فيه rega)، والسكربتات common.py وinspect_websites.py وverify_site_profile.py وmonitor.py وcoverage_audit.py. robots.txt على https://rega.gov.sa/robots.txt يعيد HTTP 200 (text/plain، 104 bytes) ويتضمن User-agent: * مع Disallow: /Data/ و/JsonFile/ و/csv/ فقط، بلا Allow وبلا Crawl-delay؛ وفق RFC 9309 longest-match فكل المسارات المستخدمة (/, /media-center/التعاميم/, /media/...pdf, /rss, /sitemap, /الأنظمة-والقرارات/) مسموحة. الموقع خلف WAF يرفض curl الافتراضي بـHTTP 503 «Request Rejected» (246 bytes) بينما يقبل User-Agent متصفح، لذا البروفايل يرسل Chrome/131.0.0.0 وcommon.UA يرسل Chrome/122 (وكيل مزيف غير وصفي). لا يوجد بند صريح يمنع الحصد/الزحف/الروبوتات، لكن المادة (8) من صفحة «الأحكام والشروط» (/الأحكام-والشروط/ و/en/terms-and-conditions/) تمنع صراحة بيع/ترخيص/تعديل/نسخ/استنساخ/إعادة طبع/تحميل/إعلان/نقل/توزيع/عرض/إنشاء أعمال مشتقة من أي محتوى «سواء لأغراض تجارية أو غير ذلك من الأغراض» دون موافقة خطية من الهيئة، وسياسة المشاركة الإلكترونية تقصر النسخ على الاستخدام الشخصي مع حفظ المصدر، وسياسة الاستخدام الآمن تمنع اعتراض التشغيل أو فرض حمل غير معقول. الأرشيف الحالي لا يحوي أي عنصر أو ملف PDF/HTML من rega.gov.sa (0 عناصر في circulars.json وmanual_items.json ولا يوجد مجلد assets)، والمكشطة تكتفي بجلب صفحة القسم الرسمية وتسجيل الروابط/البصمات دون تنزيل PDF. لا تظهر rega في لقطات arbiter/bawadir/rufof. الحكم conditional: لا خرق حالي لـ robots ولا إعادة نشر فعلية، لكن المخاطر متوسطة بسبب ضيق بند حقوق الملكية، وUA المزيف لتجاوز WAF، وغياب فحص robots/Crawl-delay برمجيًا، واحتمال curl -k عبر insecure_fallback (لم يُستدعَ؛ TLS صالح).

**Required changes:**
- عدم تنزيل أو إعادة استضافة ملفات PDF أو لقطات HTML الكاملة لـ rega.gov.sa علنًا؛ الاكتفاء بالروابط الرسمية والإسناد وحفظ حقل source، وطلب موافقة خطية من الهيئة العامة للعقار قبل أي أرشفة/إعادة نشر فعليّة وفق المادة (8).
- استبدال User-Agent المزيف (Chrome/131 في البروفايل وChrome/122 في common.py) بوكيل وصفي مثل t3meem-archive/1.0 (+contact)؛ إن استمر WAF في رفضه بـ503 فيجب التنسيق مع الهيئة/طلب إذن بدل الاعتماد الدائم على انتحال متصفح.
- إضافة فحص برمجي لـ robots.txt واحترام Disallow وCrawl-delay (تأخير مهذب) قبل أي طلب لـ rega.gov.sa، وإيقاف الجلب إذا أصبح مسار مستخدم محجوبًا.
- تقييد أو تعطيل insecure_fallback (curl -k) لمضيف rega.gov.sa لأن شهادته صالحة، وعدم السماح بالسقوط الصامت إلى TLS غير متحقق.
- الإبقاء على وتيرة منخفضة وعدم إضافة تنزيل تلقائي لملفات PDF أثناء الفحص الدوري، ومراجعة الأحكام والشروط وrobots.txt دوريًا وتسجيل النتيجة.
- إصلاح المخالفتين المشتركتين لـ bawadir_probe.py/watch_indexes.py بشكل منفصل عن rega (GLOBAL/SHARED).

**Mitigations:**
- الأرشيف الحالي خالٍ من أي عنصر أو ملف معاد استضافته لـ rega.gov.sa؛ لا توجد إعادة نشر عامة تخالف المادة (8) الآن.
- inspect_websites.py يكتفي بجلب صفحات HTML الرسمية ويسجل الروابط/العناوين/البصمات فقط؛ لا ينزّل PDFs ولا يخزن نسخ HTML كاملة في المستودع.
- جميع المسارات المستخدمة مسموحة في robots.txt ولا يوجد Crawl-delay؛ robots.txt نفسه صغير وواضح (104 bytes).
- الوتيرة محدودة بالكاش 900 ثانية وretries=1 وتايم أوت 20–35 ثانية وطلبات قليلة لكل جهة، ولا يوجد تجاوز CAPTCHA/تسجيل دخول/endpoint داخلي.
- TLS متحقق عاديًا لـ rega.gov.sa (tls_insecure=false)؛ لم يُستخدم curl -k.
- الحفاظ على رابط المصدر الرسمي وإسناد الهيئة في أي صفحة/عنصر مستقبلي، وعدم استخدام المحتوى تجاريًا أو إنشاء أعمال مشتقة دون إذن.

Details: [`docs/tos/rega.md`](tos/rega.md)

### `saac` — المركز السعودي للاعتماد (SAAC)

فُحص موقع المركز السعودي للاعتماد (saac.gov.sa) حيًا في 2026-12-26 عبر البروفايل الرسمي html-section والإدراج والسكربتات المشتركة. robots.txt يعيد HTTP 200 (271 بايت) لـ User-agent: * مع Disallow لـ /umbraco/ و/install/ و/config/ و/App_Data/ و/bin/ و/backoffice/ و/surface/ و/api/ وAllow: /، بلا Crawl-delay؛ جميع المسارات المستخدمة فعليًا (صفحتا الأخبار /ar/media-center/news/ والمعرفة /ar/knowledge/، وصفحات التفاصيل /news/<id>/، وملفات /media/*.pdf، والإدراج www.saac.gov.sa/ar المحوّل إلى saac.gov.sa/ar/homesaac/) مسموحة وفق RFC 9309 longest-match. لا توجد صفحة «شروط استخدام» مستقلة (/ar/terms/ و/ar/terms-of-use/ و/ar/terms-and-conditions/ و/ar/disclaimer/ كلها 404)؛ الصفحات الرسمية المتاحة هي سياسة الخصوصية /ar/privacy-policy/ والبيانات المفتوحة /ar/open-data/ واتفاقية مستوى الخدمات الإلكترونية /ar/sla/ وسياسة المشاركة الإلكترونية، ولا تحظر أي منها الحصد/الزحف/الروبوتات صراحةً؛ لكنها لا تمنح ترخيصًا عامًا للمحتوى، وتذييل الموقع ينص «جميع الحقوق محفوظة للمركز السعودي للاعتماد © 2026»، ووثيقة البيانات المفتوحة تحيل إلى ترخيص البوابة الوطنية للبيانات المفتوحة فقط. الأرشيف الحالي لا يعيد استضافة أي أصل من saac.gov.sa (0 عناصر في circulars/manual/arbiter و0 ملفات saac في assets)؛ لكن المخاطر قائمة في UA المزيف (common.UA Chrome/122 وترويسة البروفايل User-Agent: Mozilla/5.0)، وغياب فحص robots/Crawl-delay برمجيًا، وinsecure_fallback (curl -k) الافتراضي رغم سلامة TLS، وغموض الشروط/حقوق النشر لأي إعادة نشر مستقبلية، إضافة إلى مخالفة شروط bawadir.io المسجلة GLOBAL/SHARED لأن saac يظهر فعليًا في لقطة بوادر وتغطيتها (13 عنصر Press Release) دون أن تحدد حكم saac لأن له بروفايلًا رسميًا مباشرًا. لذلك الحكم conditional لا compliant ولا noncompliant.

**Required changes:**
- استبدال common.UA المزيف (Chrome/122) وBROWSER_HEADERS بوكيل وصفي صادق مثل «t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)»، وإزالة ترويسة البروفايل «User-Agent: Mozilla/5.0» أو استبدالها بنفس الوكيل الوصفي؛ saac.gov.sa يقبل الوكيل الوصفي ويعيد 200.
- إضافة فحص robots.txt وفق RFC 9309 (مطابقة مجموعة UA + longest-match + Allow/Disallow) واحترام Crawl-delay برمجيًا في common.fetch_page أو طبقة تُستدعى قبل inspect_websites.py/verify_site_profile.py/probe_authorities.py/monitor.py/coverage_audit.py؛ منع /umbraco/ و/install/ و/config/ و/App_Data/ و/bin/ و/backoffice/ و/surface/ و/api/ تلقائيًا (حاليًا لا مسار محظور مستخدم).
- تعطيل insecure_fallback (curl -k) افتراضيًا أو جعله اختياريًا صريحًا مع تسجيل السبب؛ TLS لـ saac.gov.sa يتحقق سليمًا (DigiCert Global G2، CN=*.saac.gov.sa، ssl_verify_result=0) فلا حاجة لـ-k.
- إبقاء أرشيف SAAC على الميتاداتا/الروابط فقط وعدم تنزيل أو إعادة استضافة PDF/HTML/صور/نصوص أخبار كاملة علنًا دون موافقة كتابية مسبقة من المركز؛ الإسناد ورابط المصدر الرسمي ظاهران في كل مرجع؛ أي إعادة نشر مستقبلية يجب أن تراعي «جميع الحقوق محفوظة للمركز السعودي للاعتماد © 2026» وألا تفسر صفحة البيانات المفتوحة كترخيص عام لكل محتوى الموقع (الترخيص يخص البيانات المفتوحة عبر البوابة الوطنية فقط).
- إضافة حد معدل/فاصل 1–2 ثانية وتزامن 1 لكل مضيف لـ saac (أو إبقاء الطلبات قليلة ومتسلسلة) وعدم تشغيل verify_site_profile --live وinspect_websites/probe_authorities بالتوازي/التكرار على saac؛ احترام Retry-After عند 429/503.
- إزالة أي اعتماد محتمل على umbraco/surface/RatingUpdate/sendRate أو أي endpoint تحت /umbraco/ أو /surface/ أو /api/؛ عدم استخدامه وتوثيق أنه غير مستخدم.
- تحديث البروفايل/الدليل ليعكس 68 رابط PDF فريدًا حيًا (بدل 67) و151 خبرًا، والاكتفاء بالصفحتين الرسميتين وعدم تنزيل كل PDFs/صفحات التفاصيل آليًا دون إذن.
- معالجة مخالفة شروط بوادر (البند 8(b)/(a)) ضمن تدقيق id=bawadir عبر إيقاف bawadir_probe.py/الوصول الآلي أو الحصول على إذن كتابي من hello@bawadir.io؛ وعدم جعل لقطة بوادر أساس تغطية auth:saac بل تفضيل الفحص الرسمي المباشر وتحديث sweep_log.
- إعادة التدقيق عند أي تغيير في robots.txt أو السياسات (سياسة الخصوصية/البيانات المفتوحة/اتفاقية مستوى الخدمة/المشاركة الإلكترونية) أو عند إضافة أي أصل SAAC إلى الأرشيف العام أو استخدام API/خلاصة جديدة أو تغيير UA/TLS.

**Mitigations:**
- الوتيرة الحالية منخفضة جدًا: طلبان فقط لصفحتي البروفايل (~941KB و~1.07MB) لكل inspect/verify، طلب واحد للجذر في probe_authorities، كاش 900s، retries=1، timeout 20–35s؛ لا تنزيل لملفات PDF أو صفحات التفاصيل بواسطة أي سكربت.
- TLS متحقق فعليًا دون -k (tls_insecure=false، ssl_verify_result=0) ولا CAPTCHA/login/paywall/WAF bypass ولا POST/auth/ترويسات سرية ولا نقاط API داخلية/غير موثقة.
- جميع المسارات المستخدمة مسموحة في robots.txt (HTTP 200 271 بايت) ولا Crawl-delay؛ المسارات المحظورة (/api/ /umbraco/ /surface/ /backoffice/ ...) غير مستخدمة.
- الأرشيف الحالي لا يعيد استضافة أي PDF/HTML/صور من saac.gov.sa (0 عناصر و0 ملفات assets)؛ لقطة بوادر المتضمنة 13 خبرًا وصفية فقط مع source رسمي إلى www.saac.gov.sa.
- لا feeds.json ولا RSS/API/sitemap مستخدم لـ saac؛ sitemap.xml معلن فقط ولا يسرد PDFs؛ coverage_audit.py لا يجري طلبات HTTP إضافية إلى saac.
- الاكتفاء بالسياسات الرسمية المعلنة والوكيل الوصفي مقبول (200) عند أي تواصل مستقبلي؛ الصفحات الرسمية المتاحة لا تحظر الحصد الآلي صراحةً.

Details: [`docs/tos/saac.md`](tos/saac.md)

### `sago` — الهيئة العامة للأمن الغذائي

فُحص الموقع الرسمي الجديد gfsa.gov.sa (الهيئة العامة للأمن الغذائي / GFSA، النطاق القديم sago.gov.sa لم يعد يُحلّ DNS) عبر البروفايل _data/fetch_profiles/sago.json وطبقة common.py/Scripts الفحص. robots.txt يعيد HTTP 200 بسياسة User-agent: * وAllow: / وبلا Crawl-delay؛ وبمطابقة RFC 9309 (longest-match) فإن كل المسارات المستخدمة (خلاصة Atom، /regulations، /announcements، /blog/khbr-lhyy-1 وصفحاته /page/2..، /web/content/10882 PDF، /ln، sitemap.xml) مسموحة، ولا يوجد مسار Disallow. لا تمنع سياسة الخصوصية أو سياسة الاستخدام الآمن الحصد الآلي للصفحات العامة صراحةً، لكنهما تحظران «نسخها أو نشرها أو استخدامها بطريقة تخالف ما نشرت لأجله أو أن تستغل لأهداف ومصالح شخصية دون إذن خطي مسبق من الهيئة» وتوجبان الإشارة إلى الهيئة كمصدر؛ والأرشيف الحالي لا يحتوي أي سند لـ sago (لا PDF/HTML مُعاد استضافته)، لذا الحكم conditional بسبب: User-Agent متصفح مزيف (Chrome 122)، غياب فحص برمجي لـ robots/Crawl-delay، وسقوط common.fetch_page إلى curl -k (سُجّل tls_insecure=true في inspection_state 2026-12-22) رغم أن TLS يتحقق حاليًا دون -k، مع وجوب الاكتفاء بالروابط والإسناد وعدم إعادة نشر PDF/HTML كاملًا إلا بإذن. كما تُسجّل مخالفة GLOBAL/SHARED: bawadir_probe.py يسحب bawadir.io رغم البند 8(b) الذي يمنع الحشد الآلي، وتظهر 16 عنصر GFSA في _data/bawadir_window.json، دون أن تحدد وحدها حكم sago.

**Required changes:**
- تغيير User-Agent إلى وكيل وصفي مثل t3meem-archive/1.0 (+contact) بدل متصفح Chrome 122 المزيف في common.UA/البروفايل.
- إضافة فحص برمجي لـ robots.txt وفق RFC 9309 واحترام أي Crawl-delay قبل الطلبات في common.fetch_page/inspect_websites.py.
- تقييد/تعطيل السقوط الصامت إلى curl -k لمضيف gfsa (إزالة tls_insecure في سجلات sago) وعدم استخدام TLS غير متحقق إلا بتبرير مسجل.
- الاكتفاء بروابط المصدر الرسمية وإسناد «الهيئة العامة للأمن الغذائي ©» في أي سند sago مستقبلي، وعدم إعادة استضافة PDF /web/content/10882 أو لقطات HTML كاملة علنًا دون إذن خطي مسبق.
- إيقاف/تقييد استخدام bawadir_probe.py لسحب bawadir.io التزامًا بالبند 8(b) من شروطه (مسألة GLOBAL/SHARED).

**Mitigations:**
- الاعتماد على خلاصة Atom الرسمية وصفحات HTML الثابتة فقط، وعدم استخدام JSON-RPC الداخلي (يتطلب جلسة) أو أي API غير معلن.
- الإبقاء على وتيرة الطلبات المنخفضة والكاش (900 ثانية) وretries=1 وعدم تنزيل PDFs تلقائيًا أثناء الفحص.
- مراجعة سياسة الخصوصية وسياسة الاستخدام الآمن دوريًا لأن صفحة /terms الحالية قالب Odoo غير مستكمل.
- عدم إعادة نشر محتوى gfsa الكامل علنًا إلا بإذن خطي مع الإسناد، لأن الأرشيف الحالي لا يحتوي سندات sago بعد.
- معالجة مخالفة bawadir.io على مستوى المشروع بشكل منفصل عن حكم sago.

Details: [`docs/tos/sago.md`](tos/sago.md)

### `saso` — الهيئة السعودية للمواصفات والمقاييس والجودة

الموقع الرسمي https://www.saso.gov.sa/ يعمل عبر HTTPS صالح (HTTP 200) لكنه في وضع صيانة/نموذج أولي: لا robots.txt (404) ولا قواعد Disallow/Crawl-delay، ولا توجد شروط استخدام متاحة (روابط الشروط والخصوصية وسياسة المشاركة الإلكترونية والبيانات المفتوحة كلها maintenance.html?page=... تعرض صفحة صيانة)، وصفحات الموقع تحمل <meta name="robots" content="noindex,nofollow">. البروفايل والسكربتات تجلب فقط 4-5 مسارات HTML على www.saso.gov.sa بوتيرة منخفضة وبلا PDF/API/feed ولا إعادة استضافة لمحتوى saso، لكن ToS غير قابل للتحقق وUA متصفح مزيف ولا يوجد فحص برمجي لـ robots/meta robots؛ لذا الحكم conditional مع تخفيفات وإعادة تدقيق عند استعادة الموقع.

**Required changes:**
- استبدال User-Agent المزيف في common.py (Chrome/122) بوكيل وصفي يذكر t3meem والغرض وجهة اتصال مثل «t3meem-archive/1.0 (+contact)»، وعدم إضافة ترويسات متصفح مزيفة.
- إضافة قراءة وتطبيق robots.txt برمجيًا (RFC 9309 longest-match لكل مضيف) في common.fetch_page قبل الطلب: تخطي/تسجيل أي مسار Disallowed، احترام Crawl-delay إن وجد، والتعامل مع 4xx كـ unavailable مع تسجيل النتيجة؛ وكذلك احترام <meta name="robots" content="noindex,nofollow"> بعدم الفهرسة/تتبّع الروابط أثناء صيانة الموقع.
- اعتبار الشروط غير متاحة مؤقتًا: تقليل الفحص إلى أدنى حد (الصفحة الرئيسية فقط إن لزم) أثناء وضع الصيانة/النموذج الأولي، وإعادة تدقيق robots/الشروط فور عودة صفحات terms/privacy/epolicy/opendata أو عودة نشر المحتوى في laws/technical/؛ عدم توسيع الحصد أو إضافة مضيفات/مسارات قبل ذلك.
- الحفاظ على الأرشيف بلا إعادة استشارة/نشر كامل: الاكتفاء بالعنوان/التاريخ/رابط المصدر الرسمي والإسناد الصريح «الهيئة السعودية للمواصفات والمقاييس والجودة»؛ عدم حفظ أو نشر PDF/HTML كامل لـ saso علنًا دون إذن خطي مسبق لأن التذييل يعلن «جميع الحقوق محفوظة ... © 2026» والشروط غير قابلة للتحقق.
- تقييد insecure_fallback في common.py بحيث لا يسقط صامتًا إلى curl -k؛ الإبقاء على تحقق TLS الصالح لـ saso (ssl_verify_result=0) وتسجيل أي استثناء مستقبلي.
- عدم إضافة e.saso.gov.sa أو open.data.gov.sa إلى أي مكشطة دون تدقيق منفصل: e.saso robots يُرجع SPA HTML وليس robots.txt صالحًا وواجهاته /api/ غير مستخدمة، وopen.data.gov.sa يرد WAF «Request Rejected»؛ لا حاجة لهما لتعاميم saso.
- GLOBAL/SHARED: معالجة مخالفتَي bawadir_probe.py (شروط bawadir.io البند 8) وwatch_indexes.py (شروط rufof.com البند 6) ضمن تدقيق المجمّعات المخصصة دون تعليق حكم saso عليهما.

**Mitigations:**
- الوتيرة الحالية مهذبة: 4 مصادر HTML في البروفايل + حتى رابط اكتشاف واحد (news-1) لكل دورة، كاش 900 ثانية، retries=1، معالجة متسلسلة لكل جهة، وبلا تنزيل PDF/صور تلقائيًا (EXCLUDE_EXT).
- TLS متحقق فعليًا دون -k (ssl_verify_result=0، tls_insecure=false في inspection_state.json)؛ لا توجد محاولات تجاوز WAF/CAPTCHA/login/paywall ولا ترويسات سرية.
- لا توجد أي إعادة استضافة PDF/HTML أو لقطات لمحتوى saso (الأرشيف بلا عناصر saso ولا مجلد assets)، فلا خطر إعادة توزيع حالي.
- عدم استخدام أي خلاصة RSS/Atom أو sitemap.xml أو واجهة JSON/SharePoint/_next/Strapi أو ملف PDF؛ لا مدخل saso في _data/feeds.json.
- الإبقاء على الإسناد الرسمي ورابط المصدر في أي سند مستقبلي وعدم التعديل أو الإيحاء برعاية رسمية والامتناع عن الاستخدام التجاري.
- مراقبة robots.txt والشروط/الخصوصية وسياسة المشاركة الإلكترونية والبيانات المفتوحة دوريًا وإعادة التدقيق عند استعادة الموقع وتحديث _data/sweep_log.json/_data/inspection_state.json.
- عدم تحميل e.saso.gov.sa أو open.data.gov.sa (روابط تنقّل فقط) وعدم استخدام مسارات /api/ الظاهرة في حزمة e.saso.

Details: [`docs/tos/saso.md`](tos/saso.md)

### `sba` — الهيئة السعودية للمحامين

فُحصت واجهة API الرسمية api.sba.gov.sa وموقع sba.gov.sa المستخدمان في بروفايل sba: robots.txt على sba.gov.sa يعيد 200 بقاعدة User-agent: * / Allow: / بلا Disallow أو Crawl-delay، وrobots.txt على api.sba.gov.sa يعيد 404 (لا قيود وفق RFC 9309)، فكل المسارات المستخدمة مسموحة. لا توجد في «سياسة الاستخدام وإخلاء المسؤولية» عبارة تمنع الحصد الآلي صراحةً، لكنها تمنع فرض حمل غير معقول، وتحظر نسخ/توزيع/عرض محتوى البوابة علنًا أو لأغراض تجارية دون موافقة خطية مسبقة وتدعو لاستخدام شخصي، كما تطلب موافقة قبل إنشاء روابط للبوابة. الأرشيف الحالي لا يحتوي أي عنصر لـ sba (لا إعادة استضافة PDF/HTML)، لذا الحكم conditional مع توصيات: وكيل وصفي، تعطيل -k، فحص robots/Crawl-delay، وإبقاء sba على الروابط والإسناد دون إعادة نشر المحتوى إلا بإذن.

**Required changes:**
- حفظ عناصر sba المستقبلية كروابط مصدر وإسناد (source + entity) دون إعادة استضافة PDF/HTML أو نسخ النص للجمهور إلا بإذن خطي مسبق أو في حدود الاستخدام الشخصي/الاقتباس المحدود
- استبدال common.UA (أو تجاوزها لـ sba) بوكيل وصفي من نوع t3meem-archive/1.0 (المعرف باسم الأرشيف)
- تعطيل insecure_fallback (curl -k) لـ sba أو تقييده بعدم وجود سقوط TLS لأن الشهادة صالحة
- إضافة فحص robots.txt وCrawl-delay قبل جلب روابط sba في common.py/inspect_websites.py

**Mitigations:**
- الإبقاء على عدد الطلبات منخفضًا: pageSize=100 (13 صفحة كحد أقصى) واستخدام الكاش 900 ثانية وretries=1 وعدم تشغيل حصد متكرر لـ sba
- الاعتماد على الواجهة الرسمية api.sba.gov.sa فقط وعدم استخدام أي مسارات داخلية أو تجاوزات
- توثيق إسناد الهيئة السعودية للمحامين ورابط المصدر الرسمي لكل عنصر منشور مستقبلًا، والنظر في التواصل مع الهيئة (DMO@sba.gov.sa) بخصوص بند الروابط/النشر إن أُضيف محتوى sba

Details: [`docs/tos/sba.md`](tos/sba.md)

### `sce` — الهيئة السعودية للمهندسين (SCE)

فُحصت جهة الهيئة السعودية للمهندسين (id=sce، method=manual، listing=https://www.saudieng.sa/Arabic/) ومكوّناتها المباشرة: بروفايل الجلب _data/fetch_profiles/sce.json (واجهتا SharePoint REST JSON لأخبار/إعلانات الهيئة + صفحة الأخبار HTML + صفحة الأنظمة HTML مع 23 رابط PDF)، والصفحة الرسمية www.saudieng.sa/Arabic/ التي تحوّل 302 إلى www.sce.gov.sa/Arabic/Pages/default.aspx، وطبقة common.py المشتركة. robots.txt على www.sce.gov.sa يعيد HTTP 200 (6,754 بايت مفكوكة) ويسمح ضمن User-agent: * بكل المسارات المستخدمة فعليًا وفق RFC 9309 longest-match (لا يوجد مسار Disallowed)، لكنه يعلن Crawl-delay: 30 وهو غير مطبّق برمجيًا في أي سكربت. شروط الاستخدام الرسمية (سياسة الاستخدام وإخلاء المسؤولية عربي/إنجليزي) متاحة HTTP 200 ولا تمنع الحصد الآلي بالاسم، لكنها تحصر البوابة في الاستخدام الشخصي، وتحظر أي وسيلة لاعتراض التشغيل الصحيح أو فرض حمل غير معقول، وتشترط طلبًا وموافقة مسبقة قبل إنشاء روابط إلكترونية للبوابة أو أي من محتوياتها، وتنص في بند حقوق الملكية على أنه «يمنع منعاً باتاً نسخها أو نشرها أو استخدامها بطريقة تخالف ما نشرت لأجله أو أن تستغل لأهداف ومصالح شخصية دون إذن خطي مسبق من الهيئة». لا توجد حاليًا أي تعاميم SCE في _data/circulars.json ولا ملفات SCE معاد استضافتها في assets/ (المستودع بلا مجلد assets أصلًا)؛ الأرشيف الحالي يكتفي بالفحص/الروابط والوصف ولا يعيد نشر PDF/HTML رسمي، لذلك الحكم conditional لا noncompliant. المخاطر القابلة للمعالجة: User-Agent متصفح Chrome مزيف (common.UA Chrome/122 وبروفايل Chrome/120)، غياب قراءة robots.txt وتطبيق Crawl-delay=30 برمجيًا، وجود insecure_fallback=True في common.fetch_page (لم يُستخدم لأن TLS متحقق ssl=0)، استخدام endpoint SharePoint _api/web/lists غير الموثّق كواجهة عامة بلا شروط API منشورة، وبند الروابط وحقوق النشر/الاستخدام الشخصي الذي يستلزم تجنّب إعادة استضافة أي PDF/HTML والحصول على إذن خطي عند الحاجة. ظهور SCE في لقطة بوادر (4 عناصر إخبارية/دليل، كلها مستبعدة ولا تعاميم فيها) يلامس مخالفة بوادر للبند 8(b) وهذا مسجّل كمسألة GLOBAL/SHARED لا تُستخدم لتحديد حكم sce لأن للجهة فاحصًا رسميًا مباشرًا وid ليس bawadir.

**Required changes:**
- إضافة قراءة robots.txt برمجيًا وتطبيق RFC 9309 (مطابقة UA + longest-match) واحترام Crawl-delay=30 ثانية لـ www.sce.gov.sa وwww.saudieng.sa قبل كل طلب في common.fetch_page أو في مستدعيه (inspect_websites.py وverify_site_profile.py وprobe_authorities.py)؛ حالياً لا يوجد أي كود لـ robots/Crawl-delay رغم إعلان 30 ثانية.
- استبدال common.UA المزيف (Chrome/122) وترويسة البروفايل User-Agent (Chrome/120) وترويسات BROWSER_HEADERS المحاكية للمتصفح بوكيل وصفي مثل «t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem; contact)» في common.py و_data/fetch_profiles/sce.json.
- تعطيل insecure_fallback (curl -k) لهذا الموقع أو جعله خارج common.fetch_page افتراضيًا؛ TLS متحقق حيًا (ssl_verify_result=0) ولا حاجة لأي -k.
- عدم تحويل أي PDF/HTML/lقطة من SCE إلى assets/ أو نشر نص كامل في المستودع العام؛ الاكتفاء بالبيانات الوصفية والروابط إلى المصدر الرسمي مع الإسناد، وطلب إذن خطي مسبق من الهيئة قبل أي إعادة نشر أو إنشاء روابط علنية واسعة وفق بندي الروابط وحقوق الملكية في سياسة الاستخدام وإخلاء المسؤولية.
- إصلاح فحص feeds الوهمي في probe_authorities.py الذي يعيد جلب Arabic/English MembersSearch.aspx وSiteMap.aspx كأنها خلاصات بسبب مطابقة regex خاطئة (rss داخل MembersSearch وsitemap داخل SiteMap)، وإضافة استثناء يمنع طلبات زائدة على SCE.
- توثيق/مراجعة استخدام SharePoint REST /_api/web/lists/getbytitle('الصفحات')/items كواجهة غير موثّقة: تقييد الاستخدام بالحد الأدنى من الصفحات/الحقول والاعتماد على الصفحات العلنية عند تعذّرها، وعدم إرسال طلبات متتابعة تفصل بينها أقل من 30 ثانية.

**Mitigations:**
- المسارات المستخدمة فعليًا كلها مسموحة في robots.txt (لا Disallowed) والموقع لا يحجب الجلب ولا يحتاج -k؛ TLS متحقق (ssl_verify_result=0).
- لا يوجد حاليًا أي محتوى SCE معاد نشره أو محفوظ في assets/ أو _data/circulars.json؛ الأرشيف يكتفي بجرد/فحص وروابط مصدر رسمية، ما يبقي مخاطرة حقوق النشر محتملة مستقبلًا لا نشطة الآن.
- سياسة البيانات المفتوحة تسمح بإعادة استخدام مجموعات البيانات المفتوحة الستة مع ذكر المصدر وعدم التحريف والاستخدام المشروع/التعليمي؛ يمكن الاعتماد عليها فقط للبيانات المفتوحة المنشورة في منصة البيانات المفتوحة وليس للأخبار/التعاميم/PDF.
- تقليل الطلبات أكثر: استخدام كاش 900s الحالي، والاعتماد على البروفايل (4 مصادر) بدل زيارات discover إضافية، وتجنّب تحميل الـ23 PDF إلا عند الحاجة وبعد إذن/مراجعة.
- إبقاء إسناد المصدر الرسمي (www.sce.gov.sa / www.saudieng.sa) في أي بيانات وصفية مستقبلية، وعدم الإيحاء بملكية محتوى الهيئة.

Details: [`docs/tos/sce.md`](tos/sce.md)

### `scfhs` — الهيئة السعودية للتخصصات الصحية

فُحصت جميع مصادر الهيئة السعودية للتخصصات الصحية (scfhs): البروفايل _data/fetch_profiles/scfhs.json (صفحات /ar/ClassGuide و/ar/news و/ar/general/instructions وخريطة /ar/sitemap.xml مع روابط PDF مكتشفة)، ومدخل scfhs في _data/authorities.json، وdocs/fetch/scfhs.md، و_data/feeds.json (لا يوجد فيه scfhs)، والسكربتات common.py وinspect_websites.py وverify_site_profile.py وmonitor.py وcoverage_audit.py، ولقطة بوادر _data/bawadir_window.json التي تضم 6 عناصر regulator=scfhs. robots.txt على https://scfhs.org.sa/robots.txt يعيد HTTP 200 (text/plain، 2027 bytes) بقاعدة User-agent: * تحظر /search/ و/admin/ و/core/ و/profiles/ وبعض مسارات Drupal فقط، بلا Crawl-delay وبلا Sitemap directive؛ وفق RFC 9309 longest-match فكل المسارات المستخدمة فعليًا (/, /ar, /ar/ClassGuide, /ar/news?page=0..14, /ar/sitemap.xml, /ar/general/instructions, /ar/regulations, /node/2269, /sites/default/files/*.pdf, /ar/news/<slug>) مسموحة. البحث الداخلي /ar/search/data?que= محظور عبر Disallow: /search/ لكنه غير مستخدم في fetch_urls ولا في أي سكربت. لا يوجد بند صريح يمنع الحصد/الزحف/الروبوتات/data mining في السياسات، لكن سياسة حقوق الملكية الفكرية (/ar/سياسة-حقوق-الملكية-الفكرية/ و/en/Intellectual-Property-Rights-for-Websites-of-SCFHS) تمنع صراحة «إعادة إنتاج أي جزء من هذا الموقع أو تخزينه أو نقله بأي شكل من الأشكال دون الحصول على موافقة خطية مسبقة من الهيئة» و«No part of this website may be reproduced, stored, or transmitted in any form or by any means without prior written consent from the Commission»، وصفحة «الخصوصية وشروط الاستخدام» هي إشعار خصوصية فقط. الأرشيف الحالي لا يحوي أي عنصر أو PDF/HTML معاد استضافته من scfhs.org.sa (0 في circulars.json وmanual_items.json ولا assets)، والسكربتات تكتفي بجلب صفحات HTML الرسمية وsitemap وتسجيل الروابط/البصمات دون تنزيل PDFs. المخاطر القائمة: UA متصفح مزيف (Chrome/122 في common.py) غير وصفي، غياب فحص robots/Crawl-delay برمجيًا، وجود insecure_fallback=True قد يسقط إلى curl -k رغم سلامة TLS (لم يُستخدم؛ ssl_verify_result=0 وtls_insecure=false)، وأي إعادة استضافة مستقبلية لملفات PDF/نص كامل تصطدم مباشرة ببند حقوق الملكية. كما توجد مخالفة GLOBAL/SHARED في لقطة/مكشطة بوادر (6 عناصر scfhs) لا تُستخدم وحدها للحكم لأن للهيئة بروفايلًا رسميًا مباشرًا. الحكم conditional.

**Required changes:**
- عدم تنزيل أو إعادة استضافة ملفات PDF أو لقطات HTML أو نص كامل من scfhs.org.sa علنًا؛ الاكتفاء بروابط المصدر الرسمية والإسناد وحفظ حقل source وبيانات وصفية، وطلب موافقة خطية مسبقة من الهيئة قبل أي أرشفة/إعادة نشر فعلية وفق سياسة حقوق الملكية الفكرية.
- استبدال User-Agent المزيف (common.UA Chrome/122) بوكيل وصفي يذكر t3meem والغرض وجهة اتصال مثل «t3meem-archive/1.0 (+contact)»، وعدم إضافة ترويسات متصفح منتحلة.
- إضافة قراءة وتطبيق robots.txt برمجيًا وفق RFC 9309 (longest-match للـ UA الفعلي) وفرض Crawl-delay إن وجد قبل أي طلب لـ scfhs.org.sa، وتخطي/تسجيل أي مسار Disallowed بدل جلبه؛ والإبقاء على /ar/search/data?que= (المحظور عبر /search/) غير مستخدم.
- تقييد أو تعطيل insecure_fallback (curl -k) لمضيف scfhs.org.sa لأن شهادته صالحة (ssl_verify_result=0) ومنع السقوط الصامت إلى TLS غير متحقق.
- الإبقاء على وتيرة منخفضة وعدم إضافة تنزيل تلقائي لملفات PDF أثناء الفحص الدوري (منع تحويل روابط ClassGuide إلى أرشيف عام دون موافقة خطية)، والاكتفاء بالفحص الدوري لصفحات HTML/sitemap.
- GLOBAL/SHARED: إيقاف/تسوية الحصد الآلي لبوادر (bawadir_probe.py) في تدقيق bawadir المخصص وإزالة الاعتماد على _data/bawadir_window.json أو عدم توسيعه، مع إبقاء المصدر الرسمي scfhs.org.sa هو الأساس.

**Mitigations:**
- الأرشيف الحالي خالٍ من أي عنصر أو ملف PDF/HTML معاد استضافته من scfhs.org.sa (0 عناصر في circulars.json وmanual_items.json ولا assets)، فلا توجد إعادة نشر عامة تخالف بند حقوق الملكية الآن.
- inspect_websites.py وverify_site_profile.py يكتفيان بجلب صفحات HTML وsitemap الرسمية ويستخرجان الروابط/العناوين/البصمات فقط؛ لا ينزّلان PDFs ولا يخزنان نسخ HTML كاملة في المستودع.
- جميع المسارات المستخدمة مسموحة في robots.txt ولا يوجد Crawl-delay؛ robots.txt صغير وواضح (2027 bytes) والبحث الداخلي المحظور غير مستخدم.
- TLS متحقق فعليًا دون -k (SSL certificate verify ok، tls_insecure=false)؛ لا توجد محاولات تجاوز WAF/CAPTCHA/تسجيل دخول/جدار دفع ولا endpoints داخلية غير موثقة.
- الوتيرة محدودة بالكاش 900 ثانية وretries=1 وتايم أوت 20–35 ثانية وطلبات قليلة لكل جهة (4 مصادر + حتى رابطي اكتشاف)، مع استبعاد الامتدادات الثنائية من الاكتشاف.
- مكوّن بوادر المشترك مسجل كـ GLOBAL/SHARED ولا يستخدم وحده لتحديد حكم scfhs لأن للجهة بروفايلًا رسميًا مباشرًا؛ يتطلب معالجة في تدقيق bawadir المخصص.

Details: [`docs/tos/scfhs.md`](tos/scfhs.md)

### `sdaia` — الهيئة السعودية للبيانات والذكاء الاصطناعي (سدايا)

فُحص بروفايل sdaia الحي على المضيف الوحيد sdaia.gov.sa: robots.txt (HTTP 200، تحديث 2026-09-30) يسمح بجميع المسارات المستخدمة وفق RFC 9309 ولا يوجد Crawl-delay، وTLS صالح ومتحقق دون -k. لكن الموقع خلف WAF يرفض UA curl الافتراضي وUA المختصر، والبروفايل يتجاوزه بترويسة User-Agent متصفح Chrome/131 مزيفة غير وصفية (وcommon.UA = Chrome/122)، ولا يوجد فحص برمجي لـ robots/Crawl-delay. صفحات شروط الاستخدام الرسمية (TermsAndConditions) وسياسة حقوق الملكية الفكرية تنص صراحةً على عدم جواز نسخ/استنساخ/تحميل/نقل/توزيع/نشر مواد الموقع أو إنشاء أعمال مشتقة منها للجمهور أو لأغراض تجارية دون موافقة خطية مسبقة، وتمنع الاعتراض أو التحميل غير المعقول وإنشاء روابط للموقع خارج شروط. لا يوجد حاليًا أي محتوى sdaia مُعاد استضافته في الأرشيف (لا عناصر في circulars.json/manual_items.json ولا ملفات assets)، لذا الحكم conditional مع إلزام الإبقاء link-only وعدم إعادة نشر PDF/HTML علنًا دون إذن كتابي مسبق، واستبدال UA المزيف وإضافة تطبيق robots برمجيًا.

**Required changes:**
- استبدال User-Agent المزيف (common.UA = Chrome/122 وترويسة البروفايل Chrome/131) بوكيل وصفي صادق مثل t3meem-archive/1.0 (+contact) يوضح الغرض وجهة الاتصال، وعدم الاعتماد على محاكاة متصفح لتجاوز WAF؛ إن رفض WAF الوكيل الصادق فيلزم طلب إذن/قناة رسمية أو الاكتفاء بروابط رسمية بدل التخفي.
- إضافة قراءة robots.txt وتطبيق RFC 9309 longest-match وCrawl-delay برمجيًا في common.fetch_page (أو قبل كل طلب) لكل مضيف ومسار، بدل الاعتماد على المصادفة.
- الإبقاء على sdaia link-only: عدم إعادة نشر ملفات PDF أو لقطات HTML كاملة أو نصوص مستنسخة أو أعمال مشتقة علنًا دون موافقة خطية مسبقة من سدايا وفق بند حقوق الملكية الفكرية، وعدم تعديل المحتوى، وربط المصدر الرسمي وإسناد الهيئة في كل عنصر.
- عدم استخدام أي واجهة غير موثقة (sdaiaapi أو SharePoint _api) والاكتفاء بالصفحة العامة RegulationsAndPolicies.aspx وDataSource الأرشيف المعلن من صفحة الأرشيف؛ ومراعاة بند الروابط بعدم الإيحاء برعاية سدايا أو استخدام تجاري.
- إضافة حد معدل/مهلة مهذبة لكل مضيف والاحتفاظ بالكاش 900 ثانية وretries=1 وعدم توسيع الزحف أو تنزيل PDF تلقائيًا، وتقييد insecure_fallback/curl -k بإقرار صريح بدل السقوط الصامت.

**Mitigations:**
- الإبقاء على حجم الطلبات الحالي المنخفض: 3 مصادر بروفايل + حتى صفحتين مكتشفتين لكل دورة، verify 3 طلبات، probe طلب واحد، كاش 900 ثانية، retries=1، وبلا تنزيل آلي لملفات PDF.
- الحفاظ على التحقق الصارم من TLS (verify=0 ناجح لسدايا؛ لا حاجة إلى -k) ومراقبة عدم تفعيل tls_insecure.
- إبراز الإسناد «الهيئة السعودية للبيانات والذكاء الاصطناعي (سدايا)» ورابط الصفحة/PDF الرسمي في أي عرض أو فهرس، وعدم الإيحاء برعاية رسمية أو استخدام تجاري أو تعديل المحتوى.
- مراجعة robots.txt (تحديث 2026-09-30) وصفحات الشروط/حقوق الملكية الفكرية دوريًا وتسجيل نتيجة الفحص في _data/sweep_log.json قبل أي توسيع للمسارات أو إضافة مضيف.
- الاكتفاء بالصفحة العامة للأنظمة واللوائح وDataSource الأرشيف الرسمي، وعدم استدعاء /sdaiaapi أو SharePoint _api أو محاولة تجاوز WAF.
- طلب موافقة كتابية مسبقة من الجهة المشرفة (سدايا) قبل أي أرشفة/إعادة نشر علنية كاملة لأي وثيقة PDF أو محتوى HTML، مع خيار الاكتفاء بالروابط والبيانات الوصفية.

Details: [`docs/tos/sdaia.md`](tos/sdaia.md)

### `sera` — الهيئة السعودية لتنظيم الكهرباء (SERA)

الموقع الرسمي https://www.sera.gov.sa/ (Sitecore JSS، ومكرر وظيفيًا مع wera) يسمح بكل المسارات في robots.txt بلا Crawl-delay، ولا يوجد في سياسة الاستخدام أو صفحات السياسات منع صريح للحصد/الزحف الآلي. لكن سياسة الاستخدام تحظر الاعتراض والتحميل غير المعقول على البنية التحتية وتحصر بيع/ترخيص/تعديل/نسخ/تحميل/توزيع/عرض محتويات البوابة علنًا أو تجاريًا بموافقة خطية مسبقة من إدارة البوابة، والجالب يعتمد على واجهة Sitecore SSC /sitecore/api/ssc/aggregate/content/Items بمفتاح sc_apikey مضمّن في JS، ويستخدم UA متصفح Chrome/122 مزيفًا بلا فحص robots/Crawl-delay برمجيًا مع insecure_fallback (-k) غير مستخدم فعليًا. كما أن inspect_websites.py يتبع روابط Url داخلية على wera-prod-ex.sera.gov.sa (DNS غير محلول) وينتج مرشحات معلّقة بعناوينها. الأرشيف الحالي لا يحتوي أي عنصر أو PDF من sera.gov.sa، فلا توجد إعادة استضافة قائمة. الحكم مشروط بالحفاظ على الوتيرة المنخفضة، ومنع إعادة نشر PDF/HTML كامل علنًا دون إذن، وتصفية مضيف الروابط الداخلي.

**Required changes:**
- تصفية الروابط المكتشفة من JSON في inspect_websites.py بحيث لا تُتبع ولا تُسجَّل عناوين حقل Url/@odata.context على المضيف الداخلي wera-prod-ex.sera.gov.sa؛ اقتصر على المضيف العام www.sera.gov.sa أو روابط نسبية، وامنع إرسال طلبات DNS إلى أسماء داخلية.
- الاكتفاء بالبيانات الوصفية والروابط الرسمية وإسناد «الهيئة السعودية لتنظيم الكهرباء (SERA)» في أي عنصر مستقبلي؛ لا تُعَد استضافة ملفات PDF أو لقطات HTML كاملة من sera.gov.sa علنًا دون موافقة خطية مسبقة من إدارة البوابة، ولا استخدام تجاري أو تعديل وفق بند حقوق الملكية.
- تقييد استدعاء /sitecore/api/ssc/aggregate/content/Items على 4 طلبات GET متسلسلة الحالية مع كاش، وعدم زيادتها أو استخدامها خارج الفهرسة، ومراقبة تغيّر sc_apikey أو بنية الواجهة، وتوثيق أنها واجهة Sitecore غير موثقة كـAPI عام.
- إضافة فحص robots.txt برمجيًا وفق RFC 9309 واحترام Crawl-delay إن وُجد مستقبلًا، واستخدام UA وصفي مثل t3meem-archive/1.0 (+contact) بدل متصفح Chrome/122 المزيف، وجعل insecure_fallback (-k) صريحًا أو معطّلًا افتراضيًا، ومراجعة سياسة الاستخدام وسياسة الوصول وسياسة البيانات المفتوحة دوريًا.

**Mitigations:**
- الوتيرة منخفضة: 4 طلبات API GET فقط لكل دورة فحص لـ sera، متسلسلة داخل الجهة، كاش 900 ثانية، retries=1، timeout 20-30 ثانية، ولا تنزيل تلقائي لملفات PDF (تحليل JSON وعدّ الروابط فقط).
- عدم تجاوز WAF/CAPTCHA/تسجيل دخول أو استخدام ترويسات تمويه سرية؛ TLS متحقق عادي دون -k (tls_insecure=false) و curl الافتراضي/UA الوصفي يعيد 200.
- إبقاء الأرشيف على البيانات الوصفية/مقتطف قصير مع رابط المصدر الرسمي وإسناد الهيئة، وعدم إعادة نشر PDF/HTML كامل علنًا إلا بإذن كتابي مسبق؛ الأرشيف الحالي لا يحتوي أي عنصر من sera.gov.sa.
- الاعتماد على sitemap.xml والصفحات الرسمية للتحقق من الروابط، وتوثيق أن واجهة Sitecore SSC غير موثقة كـAPI عام وأن استخدامها مقصور على القراءة المنخفضة، مع مراجعة السياسات دوريًا.
- معالجة مخالفة بوادر ضمن تدقيق المجمّع المستقل id=bawadir (إيقاف bawadir_probe.py/الوصول الآلي أو إذن كتابي، وحصر اللقطة في غير مستودع عام) دون استخدامها لتغيير حكم sera المباشر.

Details: [`docs/tos/sera.md`](tos/sera.md)

### `sjc` — المجلس الأعلى للقضاء (SJC)

فُحصت جهة المجلس الأعلى للقضاء (id=sjc، method=manual، listing=https://www.scj.gov.sa/، bawadir_id=sjc) ومكوّناتها المباشرة: بروفايل الجلب _data/fetch_profiles/sjc.json (الصفحة الرئيسية، أرشيف الأخبار /home/newsarchive، ترقيم /Home/NewsArchiveShowMore، والأسئلة الشائعة /home/faq)، وdocs/fetch/sjc.md، ومدخل _data/authorities.json، وطبقة common.py، وinspect_websites.py/verify_site_profile.py/monitor.py/probe_authorities.py/coverage_audit.py، وفحص حي بـ curl/Python في 2026-12-26. لا يوجد سكربت SJC مخصص ولا مدخل لـ sjc في _data/feeds.json؛ الجلب الآلي الفعلي هو 4 روابط GET من البروفايل عبر common.fetch_page. robots.txt على www.scj.gov.sa وscj.gov.sa يعيد HTTP 404 (بلا قواعد Allow/Disallow وبلا Crawl-delay؛ وhttp يعيد 302 إلى https ثم 404)، ووفق RFC 9309 استجابة 4xx تعني تعذّر الوصول فيجوز الزحف دون قيود robots؛ لا يوجد أي مسار Disallowed. صفحات السياسات الثلاث مرتبطة في تذييل الرئيسية (سياسة المحتوى وسياسة الاستخدام الآمن وسياسة الخصوصية، كلها HTTP 200): لا يوجد منع صريح للزحف/الحصد الآلي/الروبوتات بالاسم، لكن سياسة المحتوى تخضع جميع المواد لحقوق الملكية الفكرية للمجلس وتحظر تعديل المحتوى وتقصر الاستغلال التجاري/الاستنساخ/الأعمال المشتقة على موافقة خطية مسبقة وتسمح فقط للمستخدم الشخصي بالاستفادة من المحتوى مع الإشارة إلى موقع المجلس الأعلى للقضاء كمصدر، وسياسة الاستخدام الآمن تحظر اعتراض التشغيل الصحيح والحمل غير المعقول. لا يوجد حاليًا أي إعادة نشر علني لمحتوى SJC: 0 عناصر في circulars.json/manual_items.json، ولا مجلد assets/، والأرشيف يكتفي بفحص/روابط وصفية؛ لذلك الحكم conditional لا noncompliant. المخاطر القابلة للمعالجة: User-Agent متصفح Chrome/122 مزيف في common.UA وBROWSER_HEADERS، غياب قراءة robots.txt برمجيًا، insecure_fallback=True في common.fetch_page (لم يُستخدم حيًا لأن TLS متحقق ssl_verify_result=0)، واعتماد توثيق البروفايل على endpoint POST داخلي غير موثّق /Home/GetNewsList (لا ينفّذه أي سكربت حاليًا)، وبند الاستخدام الشخصي/حقوق النشر/الإسناد الذي يقيّد أي إعادة استضافة مستقبلية. ظهور SJC في نطاق مقارنة بوادر (78 جهة، صفر إصدارات داخل النافذة) يلامس مخالفة شروط بوادر للبند 8(b) وهو مسجّل كمسألة GLOBAL/SHARED لا تحدد حكم sjc لأن للجهة فاحصًا رسميًا مباشرًا وليست arbiter/bawadir/rufof.

**Required changes:**
- إضافة قراءة robots.txt برمجيًا وتطبيق RFC 9309 (مطابقة UA + longest-match + احترام Crawl-delay إن ظهر مستقبلًا) في common.fetch_page أو مستدعيه (inspect_websites.py، verify_site_profile.py، probe_authorities.py)؛ حاليًا لا يوجد أي كود لـ robots رغم أن robots.txt الحالي 404 وبلا Crawl-delay.
- استبدال common.UA المزيف (Chrome/122) وBROWSER_HEADERS المحاكية بمتصفح بوكيل وصفي مثل «t3meem-archive/1.0 (+repo URL/contact)» في common.py (البروفايل بلا ترويسات مخصصة).
- تعطيل insecure_fallback (curl -k) لـ www.scj.gov.sa أو افتراضيًا؛ TLS متحقق حيًا (ssl_verify_result=0، tls_insecure=false) ولا حاجة لأي -k.
- الالتزام بعدم إعادة استضافة محتوى SJC: عدم حفظ PDF «تشكيل المحاكم» أو HTML/صور/نص الأخبار كاملًا في assets/ أو نشرها علنًا؛ الاكتفاء بالبيانات الوصفية والروابط إلى المصدر الرسمي مع الإشارة الصريحة إلى «المجلس الأعلى للقضاء» كمصدر وفق سياسة المحتوى، وطلب موافقة خطية مسبقة قبل أي استخدام تجاري أو استنساخ/عمل مشتق أو إعادة نشر واسعة.
- الحد من أي استخدام مستقبلي لنقطة AJAX غير الموثقة POST /Home/GetNewsList و/Home/NewsArchiveShowMore: توثيقها كواجهة داخلية غير معلنة، وتفضيل الصفحات العلنية في fetch_urls، وعدم تنفيذ POST آلي دون مراجعة شروط/إذن، مع طلب متسلسل ومحدود وبلا تجاوز لـ F5 أو أي WAF.
- عدم الاعتماد على لقطة بوادر لمقارنة SJC والاكتفاء بالبروفايل الرسمي المباشر (المسألة GLOBAL/SHARED متابعة في تدقيق bawadir).

**Mitigations:**
- جميع المسارات المستخدمة فعليًا مسموحة لأن robots.txt يعيد 404 (لا Disallow ولا Crawl-delay)، والموقع يعيد 200 لكل مصادر البروفايل الأربعة عبر TLS متحقق (ssl_verify_result=0) دون -k.
- لا يوجد حاليًا أي محتوى SJC معاد نشره أو محفوظ في assets/ أو _data/circulars.json/manual_items.json؛ الأرشيف يكتفي بالفحص والروابط الوصفية، ما يبقي خطر حقوق النشر محتملًا مستقبلًا لا نشطًا الآن.
- الحجم الآلي الحالي ضئيل ومحدود: 4 طلبات GET للجهة عبر البروفايل وطلب واحد لـ probe_authorities مع كاش 900s وretries=1؛ لا CAPTCHA/login/paywall/WAF bypass ولا ترويسات سرية.
- إبقاء الإسناد الرسمي «المجلس الأعلى للقضاء / www.scj.gov.sa» في أي بيانات وصفية مستقبلية وعدم الإيحاء بملكية المحتوى، ومراجعة سياسة المحتوى قبل أي إضافة جديدة لـ SJC.
- إعادة فحص robots.txt دوريًا (قد يتغير من 404 لاحقًا) وتطبيق أي قواعد جديدة عند ظهورها.

Details: [`docs/tos/sjc.md`](tos/sjc.md)

### `socpa` — الهيئة السعودية للمراجعين والمحاسبين (SOCPA)

فُحص الموقع الرسمي socpa.org.sa وكل السكربتات التي تلمسه: robots.txt غير موجود ويعيد HTTP 404 بصفحة HTML (وفق RFC 9309 فإن 4xx تعني السماح بكل المسارات)، ولا توجد أي قاعدة Disallow ولا Crawl-delay، وكل المسارات المستخدمة (صفحة «تعاميم لمكاتب المحاسبة» و?page=2 و/Socpa/LQ/2028.aspx القديم المحوّل وروابط /CMSPages/GetFile.aspx?guid=...) مسموحة. شروط الاستخدام لا تتضمن منعًا صريحًا للحصد الآلي أو الزحف أو النسخ/إعادة النشر، لكن البند (01) يقصر استخدام خدمات الموقع ومحتوياته على «ما تم منح الأذن فيه» بموافقة الهيئة، والبند (07) يقرر أن جميع المحتويات ملك للهيئة ومحمية بالأنظمة مع عبارة «جميع الحقوق محفوظة © 2026»، وسياسة الخصوصية تخص البيانات الشخصية فقط ولا تحوي بند حصد. المخاطر الأساسية: الأرشيف العام يعيد استضافة 3 ملفات PDF كاملة مطابقة بايتًا ببايت للأصل الرسمي (مع وجود حقل source وإسناد للجهة)، واستخدام User-Agent متصفح Chrome مزيف، وعدم فحص robots.txt برمجيًا، وسقوط TLS اختياري إلى curl -k. كما أن parse_socpa يقرأ 22 صفًا قديمًا داخل تعليق HTML (إجمالي 32 بدل 10 صفوف حية). لا توجد endpoints داخلية أو API أو Strapi أو SharePoint _api أو تجاوز حماية. تسجيل مخالفة بوادر (8(b)/8(a)) مسألة GLOBAL/SHARED لا تحدد حكم socpa لأن له مكشطة رسمية مباشرة. الحكم conditional مع تغييرات موصى بها تشمل إزالة إعادة الاستضافة العلنية الكاملة للـPDF أو استئذان الهيئة، واستخدام UA وصفي، وفرض robots/Crawl-delay مستقبلًا.

**Required changes:**
- إزالة أو إيقاف إعادة الاستضافة العلنية الكاملة لملفات PDF الثلاثة (assets/pdf/socpa-*.pdf) من الأرشيف المنشور على GitHub Pages، أو الحصول على إذن كتابي مسبق من الهيئة السعودية للمراجعين والمحاسبين؛ البديل الموصى به هو الاكتفاء ببيانات وصفية وروابط المصدر الرسمية /CMSPages/GetFile.aspx مع الإسناد.
- تحديث حقل source للعنصرين socpa-ifrs-sme-third-edition وsocpa-residency-fees-accounting إلى الرابط الرسمي الحديث/المباشر (أو رابط القائمة الحديث) بدل /Socpa/LQ/2028.aspx القديم المحوّل.
- استخدام User-Agent وصفي مثل t3meem-archive/1.0 (+contact) بدل متصفح Chrome مزيف، وتعطيل insecure_fallback (curl -k) لهذا الموقع أو قصره على سماح صريح لأن TLS متحقق.
- إضافة قراءة robots.txt واحترام قواعد RFC 9309 وCrawl-delay برمجيًا في common.py/inspect_websites.py/coverage_audit.py؛ التعامل مع 4xx كسماح صريح فقط بعد تسجيل الحالة، والامتناع عن أي مسار يظهر لاحقًا كـ Disallow.
- GLOBAL/SHARED: إيقاف bawadir_probe.py (وما يتبعه من عرض لقطة بوادر في docs/COVERAGE.md) عن الوصول الآلي إلى bawadir.io التزامًا بالبند 8(b) من شروطه، أو الحصول على إذن كتابي من hello@bawadir.io قبل أي سحب؛ هذه مسألة مشتركة لا تغيّر حكم socpa وحده.

**Mitigations:**
- إزالة تعليقات HTML قبل تمرير الصفحة إلى parse_socpa والاعتماد على الجدول الحي فقط، مع إضافة اختبار يضمن استخراج 10 صفوف بدل 32.
- الإبقاء على معدل الطلبات المنخفض (طلب قائمة واحد + page=2 كحد أقصى) وعدم تشغيل تعدد خيوط على صفحات SOCPA، مع احترام الكاش 900 ثانية وretries=1.
- الاحتفاظ برابط المصدر الرسمي وإسناد الجهة في كل سند، وإضافة رابط الملف الرسمي GetFile ورقم GUID في البيانات الوصفية لتمكين المستخدم من الرجوع للأصل.
- مراجعة شروط الاستخدام دوريًا (آخر تحديث عربي 17 يناير 2026) وتوثيق أي إذن كتابي من الهيئة قبل أي إعادة نشر كاملة مستقبلية.
- إذا ظهر robots.txt مستقبلًا أو تغيّرت الشروط، تحديث هذا الملف وتقليل الجلب فورًا؛ وعدم استخدام أي endpoint داخلي أو تجاوز حماية.
- توثيق مسألة بوادر GLOBAL/SHARED في سجل المخالفات المشتركة وعدم استخدامها وحدها لتحديد حكم الجهات ذات المكشطة الرسمية.

Details: [`docs/tos/socpa.md`](tos/socpa.md)

### `spga` — الهيئة العامة لعقارات الدولة

فُحص جالب الهيئة العامة لعقارات الدولة (spga.gov.sa / www.spga.gov.sa): robots.txt يسمح بجميع المسارات المستخدمة عدا /error و/en/error غير المستخدمين ولا يوجد Crawl-delay؛ واجهات ApiGateway عامة ويستدعيها المتصفح ولا توجد endpoints داخلية مخفية. لكن الجالب يستخدم User-Agent متصفح مزيفًا (Chrome/122) وترويسات محاكاة متصفح لتجاوز WAF رغم أن UA وصفي يعمل 200، ولا يفحص robots/Crawl-delay برمجيًا، وصفحتا شروط الاستخدام وإخلاء المسؤولية الرسميتان تعيدان API بخطأ HTTP 400 ItemNotExist فلا يمكن قراءة نصهما، بينما سياسة الاستخدام الآمن والخصوصية تمنع نسخ/نشر المواد أو استخدامها على نحو يخالف غرض النشر أو لمصالح شخصية دون إذن خطي مسبق، وسياسة البيانات المفتوحة تشترط موافقة الهيئة لإعادة النشر والإسناد وعدم التحريف. الأرشيف حاليًا بلا أي عنصر من spga (لا إعادة استضافة PDF/HTML)، والوتيرة منخفضة، لذا الحكم شرطي مع تغييرات إلزامية موثقة.

**Required changes:**
- استبدال User-Agent متصفح Chrome/122 المزيف في common.py/البروفايل بوكيل وصفي مثل t3meem-archive/1.0 (+contact/URL) وإزالة ترويسات محاكاة المتصفح (Referer/Origin/Accept-Language/lang) قدر الإمكان، لأن الاختبار الحي أثبت أن UA الوصفي يعيد HTTP 200 بلا حاجة إلى انتحال متصفح.
- إضافة فحص robots.txt وفق RFC 9309 (مطابقة UA + longest-match) واحترام Crawl-delay برمجيًا في common.fetch_page قبل الطلبات، مع معالجة 403/404/5xx بحذر؛ حاليًا لا يوجد أي فحص آلي.
- إيقاف/تقييد insecure_fallback=False لمضيفي spga.gov.sa صراحةً (الشهادة صالحة، ssl_verify_result=0) ومنع السقوط الصامت إلى curl -k.
- الإبقاء على أرشفة spga كبيانات وصفية ورابط رسمي فقط وعدم إعادة نشر ملفات PDF كاملة أو لقطات HTML أو بيانات مستخرجة علنًا دون موافقة كتابية مسبقة من الهيئة وفق بند حقوق الملكية وسياسة البيانات المفتوحة؛ عند الحصول على إذن يلزم الإسناد لـ«الهيئة العامة لعقارات الدولة» وعدم التحريف أو التغيير.
- متابعة الهيئة كتابيًا (cs@spga.gov.sa أو OD@spga.gov.sa أو it.support@spga.gov.sa) لطلب توضيح/نسخة من شروط الاستخدام وإخلاء المسؤولية (واجهتاهما تعيدان 400 ItemNotExist) وطلب إذن/ترخيص للوصول الآلي والأرشفة غير التجارية، وحفظ الرد في سجل التدقيق.

**Mitigations:**
- إبقاء spga ضمن الفحص اليدوي/منخفض الوتيرة (coverage_audit auth:spga) وعدم تشغيل حاصد آلي عالي الحجم؛ الكاش 900s وretries=1 وtimeout 20-35s ومعالجة متسلسلة لكل جهة.
- الاكتفاء حاليًا بروابط المصدر الرسمية والبيانات الوصفية (العناوين والتواريخ وروابط PDF على www.spga.gov.sa) دون تنزيل/إعادة استضافة الملفات الكاملة في المستودع العلني.
- عرض إسناد واضح «الهيئة العامة لعقارات الدولة — spga.gov.sa» وحفظ رابط المصدر وإشعار الحقوق في أي صفحة مستقبلية، وعدم الإيحاء برعاية رسمية أو استخدام تجاري.
- مراجعة /terms-of-use و/disclaimer و/privacy و/open-data-policy دوريًا لرصد أي تحديث أو إصلاح لواجهة UseTerms/Disclaimer والعمل حسب أحدث نص منشور.
- عدم استغلال WAF أو إرسال ترويسات انتحال متصفح لتجاوز الحجب؛ إذا حجب الخادم UA الوصفي فيجب اعتباره رفضًا للوصول الآلي والتوقف ومتابعة الجهة.

Details: [`docs/tos/spga.md`](tos/spga.md)

### `srca` — هيئة الهلال الأحمر السعودي

فُحصت مصادر هيئة الهلال الأحمر السعودي (srca) المباشرة في _data/fetch_profiles/srca.json و_data/authorities.json وdocs/fetch/srca.md مع فحص حي في 2026-12-26. الموقع الرسمي العامل هو www.srca.gov.sa (WordPress، HTTP 200) بينما إدراج authorities.json ما زال على النطاق القديم www.srca.org.sa غير القابل للحل (srca.org.sa ينتهي بالمهلة). robots.txt على www.srca.gov.sa وsrca.gov.sa يعيد HTTP 404 فلا قواعد ولا Crawl-delay، ووفق RFC 9309 فكل المسارات المستخدمة مسموحة؛ robots النطاق القديم وuatportal.srca.org.sa غير قابلين للوصول. توجد صفحة شروط استخدام عربية/إنجليزية (HTTP 200) تسمح بالاستخدام الشخصي غير الربحي مع الإسناد إلى البوابة كمصدر، وتمنع النسخ/إعادة النشر/التوزيع العلني أو التجاري والتخزين/الإطار دون موافقة خطية مسبقة، وتمنع تعطيل التشغيل أو الحمل غير المعقول، لكنها لا تحظر الحصد/الزحف الآلي صراحةً. لا يوجد أي عنصر srca مؤرشف حاليًا (0 في circulars.json وفي المجمّعات) ولا يُعاد استضافة PDF/HTML منه؛ الخطر المتبقي إداري: ترويسة User-Agent عامة «Mozilla/5.0» فوق common.UA متصفح مزيف، غياب فحص robots/Crawl-delay برمجيًا، وسقوط TLS -k المتاح عالميًا دون تفعيل هنا (الشهادة سليمة)، إضافة إلى قيود حقوق النشر التي تمنع إعادة النشر العلني دون إذن. الحكم conditional مع تغييرات وتدابير موثقة.

**Required changes:**
- إزالة ترويسة البروفايل «User-Agent: Mozilla/5.0» واستبدال common.UA/UA بترويسة وصفية صريحة مثل «t3meem-archive/1.0 (+رابط/بريد تواصل)» بدل انتحال متصفح Chrome.
- إضافة جلب/تقييم robots.txt برمجيًا في common.py أو inspect_websites.py/verify_site_profile.py مع احترام RFC 9309 وCrawl-delay قبل كل جلب، رغم أن robots الحالي 404.
- منع إعادة استضافة ملفات PDF كاملة أو لقطات HTML لمحتوى srca.gov.sa علنًا (أو إعادة نشر نص كامل) دون إذن كتابي مسبق من الهيئة؛ الاكتفاء بالعنوان/المقتطف والرابط الرسمي والإسناد الصريح «المصدر: بوابة هيئة الهلال الأحمر السعودي».
- تحديث إدراج _data/authorities.json للجهة srca من https://www.srca.org.sa/ إلى https://www.srca.gov.sa/ وتحديث ملاحظة sweep_log accordingly.
- تجنّب جلب روابط uatportal.srca.org.sa (نطاق اختباري غير قابل للحل) واعتبار أي رابط PDF عليها غير متاح/يُستبدل بالتحقق من www.srca.gov.sa.
- تقييد سقوط TLS -k أو إيقافه لنطاق srca.gov.sa الذي شهادته سليمة (ssl_verify_result=0) حتى لا يُستخدم بالخطأ.

**Mitigations:**
- الإبقاء على معدل طلبات منخفض (بضع طلبات متسلسلة لكل فحص) وفاصل زحف/تخزين مؤقت مهذّب، وعدم تشغيل حصد مكثف أو متوازٍ لهذا الموقع.
- إضافة page=2 من أخبار WP REST إلى fetch_urls إن أريد تغطية الأخبار كاملة (الآن البروفايل يذكرها في الملاحظات فقط).
- مراجعة صفحة شروط الاستخدام دوريًا (آخر تعديل 16/09/2026) لأن البنود قابلة للتحديث فور النشر دون إشعار.
- قصر التخزين المؤقت لمحتوى srca على الحد الأدنى أو تخفيض TTL لهذا الموقع تفاديًا لأي التباس مع منع التخزين/الإطار في الشروط.
- التواصل عبر info@srca.org.sa أو القنوات الرسمية للحصول على إذن كتابي قبل أي أرشفة علنية/تجارية لمحتوى الهيئة.
- توثيق الفحص اليدوي المؤرخ في sweep_log إلى أن يُعتمد البروفايل في التشغيل الدوري.

Details: [`docs/tos/srca.md`](tos/srca.md)

### `srsa` — الهيئة السعودية للبحر الأحمر (SRSA)

جميع مسارات الموقع الرسمي المستخدمة على redsea.gov.sa وwww.redsea.gov.sa مسموحة في robots.txt (HTTP 200، User-agent: *، بلا Crawl-delay وبلا Disallow مطابق)، والفحص الحي 2026-12-26 نجح بتحقق TLS صارم (ssl_verify_result=0) على الصفحات الست في البروفايل. لم توجد صفحة شروط استخدام مستقلة (/terms و/ar/terms و/en/terms-of-use وشروط الاستخدام والأحكام وغيرها كلها HTTP 404)، لكن سياسة الاستخدام الآمن العربية على /ar/سياسة-الاستخدام-الآمن (HTTP 200) تمنع «نسخ أو إعادة استخدام أو نشر أي من محتويات الموقع بأي وسيلة كانت دون الحصول على موافقة خطية مسبقة من الهيئة» وتحظر إساءة استخدام المحتوى وانتحال صفة الهيئة والإيحاء باعتماد رسمي، مع «© 2026 الهيئة السعودية للبحر الأحمر. جميع الحقوق محفوظة». لا يوجد حاليًا أي محتوى srsa في الأرشيف (0 عناصر في circulars.json/manual_items.json/arbiter_items.json و0 ملفات في assets)، والبروفايل والسكربتات تحفظ روابط وبيانات وصفية فقط ولا تنزّل ملفات PDF تلقائيًا؛ لذلك الحكم شرطي لا غير ممتثل، والمخاطر قابلة للمعالجة بإبقاء srsa link-only وبإصلاح UA المزيف وغياب فحص robots/Crawl-delay وسقوط TLS -k المحتمل. كما يُسجّل خرق GLOBAL/SHARED لشروط bawadir.io البند 8(a)(b)(c) لأن bawadir_probe.py يجلب /en/regulators/srsa ضمن 78 جهة (11 أداة إجمالًا، 0 داخل النافذة)، دون أن يكون أساس حكم srsa لأن للجهة بروفايلًا رسميًا مباشرًا.

**Required changes:**
- استبدال الترويسة المزيفة «User-Agent: Mozilla/5.0» في البروفايل وcommon.UA بوكيل وصفي صادق مثل t3meem-archive/1.0 (+contact) يذكر الغرض وجهة الاتصال، وعدم إرسال ترويسات تضليل متصفح.
- إضافة قراءة robots.txt وتطبيق قواعد RFC 9309 وCrawl-delay برمجيًا في common.fetch_page (أو قبل كل طلب) لكل مضيف ومسار، بدل الاعتماد على المصادفة.
- تقييد insecure_fallback/curl -k: الاعتماد على التحقق الصارم حيث ينجح (التحقق الصارم نجح لـ srsa في 2026-12-26) وحصر أي استثناء بمضيف محدد بإقرار وتوثيق وتسجيل صريح بدل تفعيله الصامت عالميًا.
- الإبقاء على srsa link-only (روابط الصفحات الرسمية وPDF الرسمي + بيانات وصفية وإسناد الجهة) وعدم نسخ أو إعادة استخدام أو نشر ملفات PDF أو لقطات HTML كاملة أو محتوى الموقع علنًا دون موافقة خطية مسبقة من الهيئة السعودية للبحر الأحمر، وعدم الإيحاء بوجود علاقة أو شراكة أو اعتماد رسمي.
- إضافة حد معدل/مهلة مهذبة لكل مضيف (مع الإبقاء على الكاش 900 ثانية وretries=1) وعدم توسيع الزحف إلى PDF أو صفحات أكثر أو زيادة خيوط الفحص.
- GLOBAL/SHARED: إيقاف bawadir_probe.py أو الحصول على إذن خطي مسبق من bawadir.io، وعدم نسخ/إعادة توزيع محتوى bawadir خارج الاستخدام الداخلي وعدم استخدامه لتدريب نماذج AI.

**Mitigations:**
- الإبقاء على الحجم الحالي المنخفض (6 صفحات بروفايل + حتى صفحتين مكتشفتين لكل دورة، كاش 900 ثانية، retries=1، بلا تنزيل PDF تلقائيًا) وعدم توسيع الزحف.
- الاكتفاء بـ GET للصفحات العامة فقط وعدم استخدام أي API غير موثق (/jsonapi و/_api و/api وrss.xml كلها 404 أصلًا) وعدم محاولة تجاوز أي حجب أو WAF.
- إبقاء الأرشيف بلا أي عناصر أو ملفات srsa مُعادة الاستضافة؛ عند الحاجة لعرض بيانات وصفية فقط تُذكر «الهيئة السعودية للبحر الأحمر» ورابط المصدر الرسمي في كل سجل، دون شعارات أو إيحاء برعاية رسمية أو استخدام تجاري.
- في حال إعادة استخدام البيانات المفتوحة وفق سياسة البيانات المفتوحة: الإشارة الواضحة إلى المصدر برابط الموقع الرسمي، وعدم التحريف أو الاستخدام السياسي أو غير النظامي، وعدم الإيحاء بالملكية الحصرية.
- طلب موافقة خطية مسبقة من الهيئة قبل أي أرشفة/إعادة نشر علنية لملفات PDF أو صفحات HTML كاملة أو محتوى محمي؛ وإعادة مراجعة robots.txt وسياسة الاستخدام الآمن قبل تشغيل حاصد مخصص لاحق.

Details: [`docs/tos/srsa.md`](tos/srsa.md)

### `swa` — الهيئة السعودية للمياه (SWA)

فُحص موقع الهيئة السعودية للمياه (swa.gov.sa) حيًا في 2026-12-26 عبر البروفايل الرسمي html-section والإدراج والسكربتات المشتركة. robots.txt على www.swa.gov.sa وswa.gov.sa (يحوّل إلى www) يعيد HTTP 200 بجسم «User-agent: * / Disallow: / Sitemap: https://www.swa.gov.sa/sitemap.xml» (Disallow فارغ) وبلا Crawl-delay؛ وswa-cdn.swa.gov.sa/robots.txt يعيد HTTP 404 (NoSuchKey) أي لا قيود وفق RFC 9309؛ لذلك كل المسارات المستخدمة (الصفحات الثلاث للبروفايل، الإدراج، sitemap.xml، الأخبار التفصيلية، وروابط PDF على CDN و/assets) مسموحة ولا يوجد أي مسار Disallowed. لكن صفحتا «الاستخدام وإخلاء المسؤولية» و«حقوق الملكية الفكرية» تنصان صراحةً على منع إعادة إنتاج أو نشر أو توزيع أو تعديل أي محتوى من الموقع دون إذن كتابي مسبق، وقصر الاستخدام على الاستخدام الشخصي غير التجاري؛ كما أن البروفايل وcommon.UA يستخدمان UA متصفح مزيفًا (Chrome/122 و«User-Agent: Mozilla/5.0»)، ولا يوجد فحص برمجي لـ robots/Crawl-delay، وinsecure_fallback (-k) مفعّل افتراضيًا رغم سلامة TLS. الأرشيف الحالي لا يعيد استضافة أي أصل من SWA (0 عناصر و0 ملفات assets) ويحتفظ فقط بميتاداتا/بصمات، لذلك لا يوجد سبب noncompliant الآن؛ لكن أي تنزيل أو نشر مستقبلي لـPDF/HTML كامل دون إذن كتابي سيخالف الشروط. كما أن swa يظهر فعليًا في لقطة بوادر (35 عنصرًا) وشروط bawadir.io البند 8(b) تحظر الوصول الآلي وتُسجَّل كمخالفة GLOBAL/SHARED لا تحدد حكم swa لأنه يملك بروفايل رسميًا مباشرًا. الحكم conditional.

**Required changes:**
- استبدال common.UA المزيف (Chrome/122) وBROWSER_HEADERS بوكيل وصفي صادق مثل «t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)»، وإزالة ترويسة البروفايل «User-Agent: Mozilla/5.0» أو استبدالها بنفس الوكيل الوصفي؛ www.swa.gov.sa يعيد 200 للوكيل الوصفي.
- إضافة فحص robots.txt وفق RFC 9309 (مطابقة مجموعة UA + longest-match + Allow/Disallow) واحترام Crawl-delay برمجيًا في common.fetch_page أو طبقة تُستدعى قبل inspect_websites.py/verify_site_profile.py/probe_authorities.py/monitor.py/coverage_audit.py؛ حاليًا لا مسار محظور مستخدم لكن الاعتماد يدوي بالكامل.
- تعطيل insecure_fallback (curl -k) افتراضيًا أو جعله اختياريًا صريحًا مع تسجيل السبب؛ TLS لـ swa.gov.sa وswa-cdn.swa.gov.sa يتحقق سليمًا (ssl_verify_result=0) فلا حاجة لـ-k.
- إبقاء أرشيف SWA على الميتاداتا/الروابط فقط مع إسناد ظاهر ورابط المصدر الرسمي، وعدم تنزيل أو إعادة استضافة PDF/HTML/صور/نصوص أخبار SWA كاملة علنًا دون موافقة كتابية مسبقة من الهيئة؛ عدم تفسير سياسة البيانات المفتوحة كترخيص عام لملفات اللوائح/الأخبار، وطلب إذن كتابي للاستخدام التعليمي/البحثي غير التجاري وفق صفحة حقوق الملكية الفكرية.
- إضافة حد معدل/فاصل 1–2 ثانية وتزامن 1 لكل مضيف لـ swa.gov.sa/swa-cdn.swa.gov.sa وعدم تشغيل verify_site_profile --live وinspect_websites/probe_authorities بالتوازي أو التكرار على الموقع؛ احترام Retry-After عند 429/503 وتخفيف تنزيلات PDF الكبيرة (حتى 30.8MB) وعدم تنزيلها آليًا بلا حاجة.
- عدم تحويل /ar/chunk-LBWOH2WW.js أو /ar/api/search إلى مصدر حصد/واجهة غير معلنة أو الاعتماد عليها برمجيًا دون مراجعة الشروط؛ تفضيل الصفحات الرسمية HTML وsitemap.xml فقط، وتوثيق أن لا SharePoint _api ولا _next/data ولا Strapi مستخدم.
- معالجة مخالفة شروط بوادر GLOBAL/SHARED (البند 8(b)/(a)) ضمن تدقيق id=bawadir عبر إيقاف bawadir_probe.py/الوصول الآلي أو الحصول على إذن كتابي من hello@bawadir.io، وإزالة/عدم نشر لقطة بوادر أو العناصر المشتقة في المستودع العام، وعدم جعل لقطة بوادر أساس تغطية auth:swa بل تفضيل الفحص الرسمي المباشر وتحديث sweep_log.
- تحديث discovered.circular_urls/docs/fetch/swa.md ليشمل روابط PDF الحية الإضافية (SWA_Brand_Guideline_V2.pdf وESG manual والرابط النسبي /assets/regulationsRules/...) إن أُريد جرد كامل، وإعادة التدقيق عند تغيير robots.txt أو السياسات أو إضافة أي أصل SWA إلى الأرشيف العام أو استخدام API/خلاصة/وكيل/TLS جديد.

**Mitigations:**
- الوتيرة الحالية منخفضة: 3 مصادر فقط للبروفايل (regulations-rules/news/sitemap) لكل inspect/verify، وطلب إدراج واحد في probe_authorities، وحد أقصى رابطا discovery، كاش 900s، retries=1، timeout 25–35s؛ لا تنزيل لملفات PDF ولا صفحات تفاصيل بواسطة أي سكربت.
- جميع المسارات المستخدمة مسموحة في robots.txt (www HTTP 200، Disallow فارغ؛ swa-cdn 404 فلا قيود) ولا Crawl-delay، ولا مسار Disallowed مستخدم.
- TLS متحقق فعليًا بلا -k (ssl_verify_result=0، tls_insecure=false)؛ لا CAPTCHA/login/paywall/WAF bypass ولا POST/auth/ترويسات سرية ولا نقاط API داخلية/غير موثقة.
- الأرشيف الحالي لا يعيد استضافة أي PDF/HTML/صور من SWA (0 عناصر و0 ملفات assets)؛ _data/inspection_state.json يحفظ بصمات وروابط فقط، ولقطة بوادر الوصفية (35 عنوانًا/رابطًا) تحمل source رسميًا إلى www.swa.gov.sa/ar/news/<slug>.
- سياسة البيانات المفتوحة تسمح بإعادة استخدام البيانات المفتوحة مع الإسناد وعدم التحريف ولأغراض غير ربحية؛ لا تُستخدم كترخيص لملفات اللوائح/الأخبار العامة.
- مخالفة شروط بوادر GLOBAL/SHARED مُسجلة في تدقيق id=bawadir ولا تحدد حكم swa؛ يمكن تقليل أثرها على swa بحصر الاعتماد على المصدر الرسمي المباشر وإزالة عناصر بوادر من التغطية.

Details: [`docs/tos/swa.md`](tos/swa.md)

### `taqeem` — الهيئة السعودية للمقيمين المعتمدين

فُحص موقع الهيئة السعودية للمقيمين المعتمدين (taqeem.gov.sa): البروفايل html-section يستخدم صفحتي قسم «تعاميم» العربية والإنجليزية فقط، ويسجل أربعة روابط مرفقات Odoo عامة (/web/content/portal.rules/<id>/attachment_ar?download=false) دون تنزيلها، ولا توجد خلاصة RSS/Atom في feeds.json ولا واجهة API داخلية مستخدمة. robots.txt يعيد 303 إلى /en/robots.txt ثم 200 ويحوي User-agent: * وSitemap فقط بلا Allow أو Disallow أو Crawl-delay، فكل المسارات المستخدمة مسموحة وفق RFC 9309 longest-match. توجد صفحة شروط استخدام رسمية (آخر تعديل 23/12/2026) لا تمنع الحصد الآلي أو الزحف أو البوتات صراحةً، لكنها تقصر استخدام المحتوى على الأغراض الشخصية غير التجارية وتمنع «تعديل، ونشر، ونقل، وبيع، وإعادة إنتاج، واشتقاق، وتوزيع، وعرض» أي محتوى كلِّيًا أو جزئيًا وتمنع تخزين أي جزء منه إلكترونيًا ونسخه/نشره/توزيعه دون إذن صريح من الهيئة، مع «جميع الحقوق محفوظة». الأرشيف الحالي لا يحتوي أي عنصر أو ملف من taqeem (0 في circulars.json وmanual_items.json ولا مجلد assets)، والبروفايل link-only؛ لذلك لا يوجد فعل نسخ/إعادة نشر عام قائم، والحكم conditional مع مخاطر copyright متوسطة وضرورة الإبقاء على الروابط/البيانات الوصفية والإسناد وعدم إعادة استضافة PDF/HTML دون إذن، واستبدال UA المزيف وفحص robots/Crawl-delay برمجيًا وتعطيل سقوط curl -k. كما تُسجَّل مخالفة GLOBAL/SHARED لشروط bawadir.io (البند 8) لأن bawadir_probe.py يسحب اللقطة التي تضم 8 عناصر regulator=taqeem، لكنها لا تحدد حكم taqeem لوجود بروفايل رسمي مباشر.

**Required changes:**
- إبقاء taqeem link-only: عدم إعادة استضافة ملفات PDF الكاملة (4 ملفات ~21.6MB) أو لقطات HTML أو نص مستخرج منشور علنًا دون إذن كتابي صريح من الهيئة السعودية للمقيمين المعتمدين؛ عند إدراج أي سند مستقبلي اقتصر على البيانات الوصفية (العنوان/التاريخ/النوع) ورابط المصدر الرسمي taqeem.gov.sa مع إسناد واضح للجهة وعدم الإيحاء برعاية أو استخدام تجاري.
- استبدال common.UA المزيف (Chrome/122) وترويسات محاكاة المتصفح BROWSER_HEADERS بوكيل وصفي مثل «t3meem-archive/1.0 (+contact/URL)» وإزالة التمويه غير الضروري، لأن taqeem.gov.sa يستجيب HTTP 200 لوكيل وصفي وcurl عادي مع TLS سليم.
- إضافة فحص robots.txt وفق RFC 9309 (مطابقة UA + longest-match) واحترام Crawl-delay برمجيًا قبل جلب أي مسار في common.fetch_page وتعيميمها على inspect_websites.py وverify_site_profile.py وprobe_authorities.py؛ robots الحالي يسمح بكل المسارات وبلا Crawl-delay لكن يجب ألا يعتمد ذلك على الفحص اليدوي.
- تعطيل أو تقييد insecure_fallback (curl -k) لمضيف taqeem.gov.sa لأنه يتحقق بنجاح (ssl_verify_result=0، tls_insecure=false)، ومنع السقوط الصامت إلى -k عالميًا.
- إبقاء الوتيرة منخفضة وإضافة مهلة/حد معدل مهذب لكل مضيف (الاكتفاء بصفحتي قسم التعاميم وعدم تنزيل PDF أثناء الفحص الدوري، مع الإبقاء على كاش 900s وretries=1 وtimeout 20–25s وfollow≤2).
- مراجعة صفحة شروط الاستخدام وسياسة الخصوصية دوريًا (شروط الاستخدام محدثة 23/12/2026) وتوثيق أي طلب إذن/توضيح من الهيئة بخصوص الأرشفة الآلية والنشر؛ وتجنب أي استخدام لـ/rules/detail أو واجهات غير عامة، وعدم استخدام أي محتوى taqeem لتدريب نماذج.
- GLOBAL/SHARED: إيقاف bawadir_probe.py أو الحصول على إذن كتابي من bawadir.io، وعدم نسخ/إعادة توزيع محتوى bawadir خارج الاستخدام الداخلي وعدم استخدامه لتدريب نماذج AI؛ يُعالج في التدقيق المخصص لـ bawadir ولا يغيّر حكم taqeem.

**Mitigations:**
- البروفايل الحالي link-only ويحفظ روابط القسم والمرفقات فقط؛ الأرشيف لا يحتوي أي عناصر أو ملفات taqeem (0 في circulars.json/manual_items.json، لا assets) فلا إعادة استضافة قائمة الآن.
- طلبات الفحص محدودة بصفحتي HTML (قسم التعاميم العربي والإنجليزي) مع كاش 900s وretries=1 وtimeout 20–25s وfollow≤2، ولا تُجلب ملفات PDF الأربعة آليًا في inspect_websites.py أو verify_site_profile.py.
- TLS متحقق عادي دون -k (ssl_verify_result=0، inspection_state.tls_insecure=false)، ولا تُستخدم ترويسات تجاوز أو CAPTCHA/login/paywall أو نقاط API داخلية؛ يُبقى GET العام فقط.
- الإسناد الواضح «الهيئة السعودية للمقيمين المعتمدين — taqeem.gov.sa» وحفظ رابط المصدر الرسمي لأي عنصر مستقبلي، مع الامتناع عن أي استخدام تجاري أو إيحاء برعاية الهيئة.
- عدم نشر أي PDF أو HTML كامل أو نص مستخرج من taqeem في المستودع العلني ما لم يوجد إذن صريح؛ الاكتفاء بالوصف والرابط الرسمي إلى أن يُحسم الإذن/التوضيح مع الهيئة.
- إعادة التدقيق عند أي تغيير في robots.txt أو شروط الاستخدام أو عند إضافة تنزيل/أرشفة فعلية لملفات taqeem، والاحتفاظ بلقطة bawadir للاستخدام الداخلي فقط لحين معالجة التدقيق المخصص للمجمّع.

Details: [`docs/tos/taqeem.md`](tos/taqeem.md)

### `tga` — الهيئة العامة للنقل

فُحصت جميع مصادر الهيئة العامة للنقل المستخدمة: البروفايل _data/fetch_profiles/tga.json (طلب AJAX الرسمي /ar/MediaCenter/MediaContent?recordId=27 مع ترويسة X-Requested-With وصفحة القسم maritime-circulars)، ومدخل tga في _data/authorities.json، والسكربتات common.py وinspect_websites.py وverify_site_profile.py وmonitor.py وcoverage_audit.py (وprobe_authorities.py). robots.txt يعيد HTTP 200 (62 bytes، سطر Sitemap فقط بلا أي User-agent/Allow/Disallow) لذا جميع المسارات المستخدمة مسموحة وفق RFC 9309 ولا يوجد Crawl-delay. لا توجد في شروط الاستخدام أو سياسة الاستخدام الآمن أو الخصوصية أو البيانات المفتوحة عبارة صريحة تمنع الحصد/الزحف/الروبوتات/data mining، لكن شروط الاستخدام تقصر المحتوى على الاستخدام الشخصي وتمنع استخدام أي جزء منه لأغراض تجارية دون ترخيص وتشترط الاحتفاظ بإشعارات حقوق النشر، وسياسة الاستخدام الآمن تمنع الوصول غير المصرح به وفحص الثغرات وتعطيل الخدمة وسرقة الموارد، وشروط البيانات المفتوحة تشترط الإسناد ورابط الهيئة ومنع الحمل غير المعقول. المخاطر المتبقية منخفضة: User-Agent متصفح Chrome 122 مزيف بلا تعريف t3meem، وغياب فحص برمجي لـ robots/Crawl-delay، وسقوط TLS تلقائي إلى curl -k على مستوى common.py (لم يُستدعَ هنا لأن شهادة tga.gov.sa صالحة)، والأرشيف حاليًا لا يحوي أي عنصر أو ملف من tga.gov.sa فلا توجد إعادة استضافة حالية. لا توجد عناصر tga في مجمّعات bawadir/arbiter/rufof ولا في feeds.json. الحكم conditional مع تخفيفات وتغييرات موصى بها قبل أي أرشفة مستقبلية.

**Required changes:**
- استبدال User-Agent المزيف Chrome/122 في common.py (أو تخصيصه في البروفايل) بوكيل وصفي مثل t3meem-archive/1.0 (+contact/URL) وعدم انتحال متصفح.
- إضافة فحص robots.txt برمجيًا وفق RFC 9309 (مطابقة UA + longest-match) واحترام Crawl-delay إن وجد قبل الطلبات في common.fetch_page، واستخدامه في inspect_websites.py وverify_site_profile.py وprobe_authorities.py؛ حالته الحالية مسموحة لكن الفحص غير منفذ برمجيًا.
- جعل insecure_fallback صريحًا ومسجلًا لكل مضيف أو تعطيله افتراضيًا بدل السقوط الصامت إلى curl -k؛ موقع tga.gov.sa يعمل بشهادة صالحة دون -k.
- إذا أُضيفت لاحقًا تعاميم tga إلى الأرشيف فلا تُعد نشر ملفات PDF أو لقطات HTML كاملة علنًا دون ترخيص/إذن من الهيئة؛ الاكتفاء بالبيانات الوصفية/مقتطف قصير مع رابط المصدر الرسمي وإسناد «الهيئة العامة للنقل» والاحتفاظ بإشعارات حقوق النشر، وعدم الاستخدام التجاري.

**Mitigations:**
- إبقاء الوتيرة منخفضة: طلب MediaContent واحد بـ pagesize=100 + صفحة القسم + حتى صفحتين داخليتين، كاش 900 ثانية، retries=1، timeout 20-35 ثانية، ومعالجة متسلسلة لكل جهة؛ لا حاجة لتنزيل PDF أثناء الفحص (EXCLUDE_EXT).
- عدم تجاوز CAPTCHA أو تسجيل الدخول أو WAF أو استخدام endpoints داخلية؛ الاكتفاء بالطلب AJAX الرسمي العام وترويسة X-Requested-With المطابقة لاستدعاء الموقع.
- في أي سند مستقبلي: حفظ رابط المصدر الرسمي (صفحة maritime-circulars أو رابط /ar/WebSiteFile/<guid>) وإسناد الهيئة، وعدم الإيحاء برعاية رسمية، وعدم استخدام المحتوى تجاريًا، وحفظ إشعارات حقوق النشر كما تشترط الشروط.
- اعتبار شروط البيانات المفتوحة غير قابلة للتطبيق على ملفات التعاميم PDF، ومراجعة الشروط دوريًا لرصد أي تحديث يضيف قيدًا على الحصد الآلي.
- توثيق أن الصفحات المرشحة data-sharing-request وinformation-access-request هي خدمات تتطلب تسجيل دخول وليست صفحات شروط، وأن sitemap.xml غير مستخدم في الجلب النشط.

Details: [`docs/tos/tga.md`](tos/tga.md)

### `tvtc` — المؤسسة العامة للتدريب التقني والمهني (TVTC)

فُحص الموقع الرسمي https://tvtc.gov.sa (id=tvtc، method=manual، bawadir_id=tvtc، listing=https://tvtc.gov.sa/ar) وبروفايل الجلب _data/fetch_profiles/tvtc.json وdocs/fetch/tvtc.md ومدخل _data/authorities.json والسكربتات المشتركة (common.py، inspect_websites.py، verify_site_profile.py، monitor.py، coverage_audit.py، probe_authorities.py) حيًا في 2026-12-26. المصدر الأساسي هو واجهة SharePoint REST للمجلد /ar/Departments/tvtcdepartments/hr/Documents التي تعيد HTTP 200 وJSON بـ73 عنصرًا (72 PDF + docx واحد) في طلب واحد مع ترويسة Accept، إضافة إلى صفحتي HTML رسميتين للتعاميم والإعلانات وروابط PDFs مكتشفة. لا مدخل لـ tvtc في _data/feeds.json ولا سكربت حاصد مخصص ولا عناصر TVTC مؤرشفة حاليًا. robots.txt على المضيف الوحيد tvtc.gov.sa يعيد HTTP 404 (SharePoint File Not Found)؛ وفق RFC 9309 لا قواعد Allow/Disallow ولا Crawl-delay ولا يوجد أي مسار Disallowed مستخدم. شروط الاستخدام الرسمية (TermsCondition.aspx، HTTP 200) لا تحظر الزحف/الحصد الآلي صراحةً لكنها تحظر اعتراض التشغيل الصحيح وفرض حمل غير معقول، وتشترط الامتناع عن تحميل/توفير ملفات لا تملك ترخيصًا بشأنها؛ وسياسة البيانات المفتوحة تسمح بالاستخدام وإعادة الاستخدام مع الإسناد وعدم التحريف لكنها تخص البيانات المفتوحة لا تعاميم PDF. الحكم conditional لأن المخاطر قابلة للمعالجة: User-Agent متصفح Chrome/122 مزيف في common.UA، غياب قراءة robots.txt/Crawl-delay برمجيًا، وجود insecure_fallback=True (لم يُستخدم حيًا لأن TLS متحقق ssl_verify_result=0)، واستخدام SharePoint REST _api غير المذكور في صفحة Open Data APIs، وحقوق النشر/إعادة الاستضافة الكاملة لأي PDF مستقبلي. الأرشيف لا يعيد نشر أي PDF/HTML لـ TVTC حاليًا، وindex.html يربط المصدر الرسمي مع أي عنصر مستقبلي. ظهور TVTC في لقطة بوادر (22 إصدارًا كلها Press Release/other مستبعدة) يلامس مخالفة شروط بوادر 8(b) وهو مسجّل GLOBAL/SHARED ولا يحدد حكم tvtc لأن للجهة مصدرًا رسميًا مباشرًا وليست arbiter/bawadir/rufof.

**Required changes:**
- استبدال common.UA المزيف (Chrome/122) بمعرّف وصفي مثل t3meem-archive/1.0 (+رابط المشروع/بريد تواصل) واستخدامه في طلبات tvtc.gov.sa عبر common.py أو ترويسة UA خاصة بالبروفايل، دون محاكاة متصفح.
- إضافة قراءة robots.txt وكاش وتطبيق RFC 9309 (مطابقة UA + longest-match + wildcards) واحترام Crawl-delay برمجيًا في common.fetch_page قبل الطلبات، وتخطي/تسجيل أي مسار Disallowed في inspect_websites.py وverify_site_profile.py وprobe_authorities.py.
- تعطيل insecure_fallback في common.fetch_page افتراضيًا أو حصره باستثناء موثق لكل جهة؛ TVTC لا يحتاجه (TLS متحقق ssl_verify_result=0) ويجب رفض أي سقوط صامت إلى curl -k.
- عدم تنزيل/إعادة استضافة ملفات PDF الكاملة أو لقطات HTML الكاملة لتعاميم TVTC علنًا دون إذن كتابي أو ترخيص؛ الاكتفاء بالبيانات الوصفية والمقتطفات القصيرة والروابط الرسمية مع الإسناد الصريح «المؤسسة العامة للتدريب التقني والمهني (TVTC)» وعدم التحريف أو الإيحاء برعاية رسمية؛ وطلب إذن قبل أي أرشفة جماعية للـ72 PDF.
- إضافة حد معدل/تأخير مهذب لكل مضيف في inspect_websites.py وprobe_authorities.py وverify_site_profile.py (منع الطلبات المتزامنة لنفس المضيف)، وعدم جلب رابط SiteMap.aspx كخلاصة عند --update-feeds، والاكتفاء بمصادر البروفايل الثلاثة.
- GLOBAL/SHARED (بوادر): إيقاف bawadir_probe.py أو الحصول على إذن كتابي من bawadir.io (hello@bawadir.io)، وعدم نسخ/إعادة نشر محتوى بوادر أو لقطة bawadir_window.json خارج الاستخدام الداخلي؛ مسجّل في تدقيق id=bawadir ولا يغيّر حكم tvtc.

**Mitigations:**
- الإبقاء على الحجم الحالي المنخفض: 3 مصادر بروفايل فقط لكل دورة، REST واحد يعيد 73 عنصرًا بلا ترقيم صفحات، بلا تنزيل PDF تلقائي، كاش 900 ثانية، retries=1، وحد أقصى صفحتين مكتشفتين.
- الإبقاء على الإسناد الرسمي «المؤسسة العامة للتدريب التقني والمهني (TVTC)» ورابط المصدر الرسمي على tvtc.gov.sa في كل عنصر مستقبلي (index.html يعرض رابط «المصدر الرسمي»)، وعدم الإيحاء بأن الأرشيف جهة رسمية أو مرخّص.
- إجراء فحص TLS صارم دون -k في كل تحقق حي لـ tvtc.gov.sa والاعتماد على أن الشهادة سليمة (ssl_verify_result=0) وتوثيق أي فشل TLS بدل تجاوزه.
- الاكتفاء بالمسارات العلنية المذكورة في البروفايل وعدم استدعاء /_api/search/query (403) أو واجهات إدارية أو search proxies أو _next/data/Strapi؛ REST المجلد قياسي ومجهول ومحدود.
- إبقاء الأرشيف خاليًا من إعادة استضافة PDF/HTML لـ TVTC؛ عند الحاجة لعنصر TVTC، حفظ مقتطف/وصف مع رابط المصدر والإسناد وطلب الإذن قبل نشر الملف الكامل، وتوضيح أن سياسة البيانات المفتوحة تخص مجموعات البيانات لا تعاميم PDF.
- إعادة فحص robots.txt والشروط وسياسة البيانات المفتوحة والإعلانات دوريًا (آخر تدقيق 2026-12-26) وتحديث البروفايل/السجل اليدوي عند تغيّر المسارات أو ظهور شروط API/ترخيص، والاعتماد على المصدر الرسمي المباشر بدل لقطة بوادر.

Details: [`docs/tos/tvtc.md`](tos/tvtc.md)

### `weqaya` — هيئة الصحة العامة (وقاية)

فُحصت مصادر هيئة الصحة العامة (وقاية) المباشرة في _data/fetch_profiles/weqaya.json و_data/authorities.json وdocs/fetch/weqaya.md، مع فحص حي لكل المسارات في 2026-12-26. robots.txt على www.pha.gov.sa (وpha.gov.sa المحوّل إليه) يعيد HTTP 200 ويحظر فقط /_layouts/ و/_vti_bin/ و/_catalogs/ بلا Crawl-delay. المسارات الفعلية في fetch_urls الثلاثة (News.aspx، EvidenceAndProcedures، sitemap.aspx) مسموحة، لكن البروفايل يوثّق ضمن discovered.feeds خلاصة SharePoint تحت /ar-sa/Media/News/_layouts/15/listfeed.aspx وهي محظورة بـ Disallow: /_layouts/ ولا يجلبها أي سكربت حالي. وجدت صفحة «سياسة الاستخدام» (شروط استخدام البوابة) وصفحة «سياسة الخصوصية»؛ الشروط لا تمنع الحصد الآلي ولا إعادة النشر صراحةً لكنها تمنع تعطيل البوابة أو الاعتراض أو الوصول غير المصرح به. لا يوجد عنصر weqaya مؤرشف حالياً (صفر في circulars.json وفي المجمّعات). الخطر المتبقي إداري: UA متصفح عام/مكرر (Mozilla/5.0 مع common.UA)، عدم فرض robots برمجياً، وجود مسار محظور موثّق في discovered، وسقوط TLS -k الصامت المتاح عالمياً في common.py وإن لم يُستخدم هنا لأن الشهادة سليمة. الحكم conditional مع توصيات واضحة.

**Required changes:**
- عدم جلب /ar-sa/Media/News/_layouts/15/listfeed.aspx أو أي مسار يبدأ بـ /_layouts/ أو /_vti_bin/ أو /_catalogs/؛ وسم رابط الخلاصة في discovered.feeds بأنه disallowed/disabled أو إزالته.
- إضافة فحص robots.txt واحترام Disallow وCrawl-delay برمجياً قبل الطلبات في inspect_websites.py/verify_site_profile.py/common.py.
- استبدال ترويسة UA العامة/المتخفية بـ User-Agent وصفي للجهة مع جهة اتصال، وتجنّب إرسال ترويسة User-Agent مكررة.

**Mitigations:**
- الإبقاء على الوصول إلى الصفحات العامة الثلاث فقط بمعدل منخفض (3 طلبات، cache 900s، retry واحد) دون زحف شامل لكل الـ sitemap.
- تعطيل سقوط TLS -k لنطاق weqaya أو تسجيله بوضوح لأن شهادة *.pha.gov.sa سليمة (ssl_verify_result=0).
- عند أرشفة أي خبر/دليل لاحقاً: تخزين الرابط الرسمي والإسناد إلى هيئة الصحة العامة (وقاية) وعدم إعادة استضافة HTML/PDF كاملاً.

Details: [`docs/tos/weqaya.md`](tos/weqaya.md)

### `wera` — هيئة تنظيم المياه والكهرباء (الهيئة السعودية لتنظيم الكهرباء — سيرا / SERA)

الموقع الرسمي www.sera.gov.sa (Sitecore JSS لدى الهيئة السعودية لتنظيم الكهرباء، ومكرر وظيفيًا مع sera) يسمح بكل المسارات في robots.txt بلا Crawl-delay، ولا يوجد في سياسة الاستخدام أو صفحات السياسات منع صريح للحصد/الزحف الآلي. لكن سياسة الاستخدام تحظر الاعتراض أو التحميل غير المعقول على البنية التحتية، وتحصر نسخ/تحميل/توزيع/عرض محتويات البوابة علنًا أو تجاريًا بموافقة خطية مسبقة من إدارة البوابة، كما أن الجالب يعتمد على واجهة Sitecore SSC شبه العامة /sitecore/api/ssc/aggregate/content/Items بمفتاح sc_apikey مضمّن في JS. الأرشيف الحالي لا يحتوي أي عنصر أو ملف من sera.gov.sa فلا توجد إعادة استضافة قائمة. الحكم مشروط بالحفاظ على وتيرة منخفضة، وعدم إعادة نشر PDF/HTML كامل علنًا دون إذن، وتوثيق الاعتماد على واجهة غير موثقة كـAPI عام.

**Required changes:**
- الاكتفاء بالبيانات الوصفية والروابط الرسمية وإسناد «الهيئة السعودية لتنظيم الكهرباء (سيرا)» في أي عنصر مستقبلي؛ لا تُعَد استضافة ملفات PDF أو لقطات HTML كاملة من sera.gov.sa علنًا دون موافقة خطية مسبقة من إدارة البوابة، ولا استخدام تجاري أو تعديل.
- تقييد استدعاء /sitecore/api/ssc/aggregate/content/Items على طلبات GET قليلة ومتسلسلة (الاستعلامات الثلاثة الحالية) مع كاش، وعدم زيادتها أو استخدامها لأغراض غير الفهرسة، ومراقبة تغيّر sc_apikey أو أي تغيير في الواجهة.
- إضافة فحص robots.txt برمجيًا وفق RFC 9309 واحترام Crawl-delay إن وُجد مستقبلًا، واستخدام UA وصفي مثل t3meem-archive/1.0 (+contact) بدل متصفح Chrome/122 المزيف، وجعل insecure_fallback (-k) صريحًا أو معطّلًا افتراضيًا.

**Mitigations:**
- الوتيرة منخفضة: 3 طلبات JSON فقط لكل دورة فحص، معالجة متسلسلة لكل جهة، كاش 900 ثانية، retries=1، timeout 20-30 ثانية، ولا تنزيل تلقائي لملفات PDF (تحليل JSON وعدّ الروابط فقط).
- عدم تجاوز WAF/CAPTCHA/تسجيل دخول أو استخدام ترويسات تمويه؛ TLS متحقق عادي دون -k.
- إبقاء الأرشيف على البيانات الوصفية/مقتطف قصير مع رابط المصدر الرسمي وإسناد الهيئة، وعدم إعادة نشر PDF/HTML كامل علنًا إلا بإذن كتابي مسبق.
- مراجعة سياسة الاستخدام (آخر تعديل 2025-04-08) وسياسة الوصول وسياسة البيانات المفتوحة دوريًا لرصد أي شرط جديد يمنع الحصد الآلي أو يغيّر ترخيص إعادة الاستخدام.
- الاعتماد على sitemap.xml والصفحات الرسمية للتحقق من الروابط، مع توثيق أن واجهة Sitecore SSC غير موثقة كـAPI عام وأن استخدامها مقصور على القراءة المنخفضة.

Details: [`docs/tos/wera.md`](tos/wera.md)

