# أدلة الاستخدام — t3meem

هذه الأدلة موجّهة للبشر (وللوكيل عند تنفيذ مهام التوسعة). المهارة البرمجية للمشروع موجودة في
`.opencode/skills/t3meem-expand/` وتحتوي السكربتات والمراجع التفصيلية.

| الدليل | متى تستخدمه |
|---|---|
| [how-to-expand.md](how-to-expand.md) | توسعة الأرشيف لنافذة زمنية جديدة أو تحديثه شهريًا |
| [how-to-monitor.md](how-to-monitor.md) | إثبات التغطية (سجل المرشحين) والمراقبة المستمرة للتعاميم الجديدة |
| [how-to-add-one-circular.md](how-to-add-one-circular.md) | إضافة تعميم واحد أو تصحيح سند موجود |
| [how-to-run-and-publish.md](how-to-run-and-publish.md) | تشغيل الموقع، تفتيشه (البحث/الوضع الليلي/JSON)، التحقق والنشر على GitHub Pages |
| [sources.md](sources.md) | خريطة المصادر الرسمية وأين تجد التعاميم |
| [fetch/README.md](fetch/README.md) | طرق الحصد لكل جهة: `_data/fetch_profiles/<id>.json` + `docs/fetch/<id>.md` والتحقق الحي بـ `verify_site_profile.py` |
| [TOS_COMPLIANCE.md](TOS_COMPLIANCE.md) + [tos/README.md](tos/README.md) | تدقيق الامتثال لشروط الاستخدام وrobots.txt لكل مكشطة (94 بروفايل + 3 مجمّعات): `_data/tos_profiles/<id>.json` + `docs/tos/<id>.md` والتحقق بـ `verify_tos_profile.py` |
| [how-to-automate.md](how-to-automate.md) | تشغيل `ci.sh` والجدولة (cron / GitHub Actions) |
| [AUTHORITIES.md](AUTHORITIES.md) | دليل الجهات المرصودة (96 جهة) — مُولَّد آليًا |
| [SOURCE_HEALTH.md](SOURCE_HEALTH.md) | صحة المصادر وقدرة الحصد المباشر لكل جهة (مُولَّد آليًا) |
| [WEBSITE_INSPECTIONS.md](WEBSITE_INSPECTIONS.md) | **الفحص الآلي لمواقع الجهات** — حالة كل موقع، خط الأساس، المرشحات الجديدة، والمواقع التي تحتاج فحصًا يدويًا (مُولَّد آليًا) |
| [COVERAGE.md](COVERAGE.md) | **تقرير التغطية المُولَّد آليًا** — كل مرشح داخل النافذة وقراره |
| [INBOX.md](INBOX.md) | صندوق الوارد المُولَّد من `monitor.py` — تعاميم جديدة معلّقة |
| `../.opencode/skills/t3meem-expand/references/sources-playbook.md` | التفاصيل التقنية الكاملة للمصادر (روابط، نقاط نهاية، مزالق) |
