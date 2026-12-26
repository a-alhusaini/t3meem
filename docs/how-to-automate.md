# الأتمتة والـCI المجدول — خريطة العملية خطوة بخطوة

هذا الدليل يوثّق **مسار الأتمتة** من لحظة التشغيل المجدول حتى إصدار الحكم `t3meem CI: CLEAN` أو فتح صندوق الوارد للمعالجة.
كل الأوامر من جذر المشروع `t3meem/`؛ السكربتات في `.opencode/skills/t3meem-expand/scripts/` (ويُشار إليها أدناه بـ`S/`).

- **الفكرة الأساسية:** `./ci.sh` بوابة واحدة تُشغَّل محليًا أو من cron أو من GitHub Actions، ولا تعدّل الأرشيف أبدًا؛
  تتحقق من سلامة الأرشيف والموقع، تُحدّث تقارير التغطية والفحص، وتكتب المرشحات الجديدة في `docs/INBOX.md`.
- **المرجع المرافق:** تفاصيل إثبات التغطية والمراقبة في [`how-to-monitor.md`](how-to-monitor.md)، ودورة المعالجة اليدوية للوارد في القسم 4 أدناه.

## خريطة العملية

```mermaid
flowchart TD
    T["المشغّل: cron · GitHub Actions · تشغيل يدوي"] --> H["0. تحديث كاش آربيتر<br/>harvest_arbiter.py --refresh"]
    H --> C1["1. compileall + selftest.py<br/>صحة السكربتات والاختبارات الذاتية"]
    C1 --> C2["2. rebuild.py<br/>توليد circulars.json / groups.json / meta.json"]
    C2 --> C3["3. jekyll build -d _site -q<br/>بناء الموقع إن وُجد Jekyll"]
    C3 --> C4["4. verify.py<br/>سلامة الأرشيف والأصول والموقع المبني"]
    C4 --> C5["5. audit_gaps.py<br/>فحص سريع للفراغات مقابل المصادر"]
    C5 --> C6["6. inspect_websites.py (ما لم يُعطَّل)<br/>فحص مواقع الـ96 جهة مرة واحدة"]
    C6 --> C7["7. coverage_audit.py<br/>سجل التغطية → CLEAN أو GAP/ORPHAN"]
    C7 --> C8["8. monitor.py --skip-inspect<br/>مراقبة 12 مصدرًا + فهارس رفوف → docs/INBOX.md"]
    C8 -->|"خروج 0"| OK["t3meem CI: CLEAN — لا إجراء"]
    C1 -->|"فشل"| TRI["دورة المعالجة: INBOX.md / [GAP] / [NEW]"]
    C4 -->|"فشل"| TRI
    C5 -->|"فشل"| TRI
    C7 -->|"فشل"| TRI
    C8 -->|"خروج 1"| TRI
    TRI --> BASE["اعتماد خط الأساس بعد المعالجة:<br/>watch_indexes.py / inspect_websites.py --update-baseline"]
    BASE --> C1
```

### جدول الخطوات (المدخل ← المخرج ← بوابة النجاح)

| # | المرحلة | الأمر | المدخلات | المخرجات | بوابة النجاح |
|---|---|---|---|---|---|
| 0 | تحديث الكاش (قبل `ci.sh`) | `python3 S/harvest_arbiter.py --refresh` | صفحات `law.arbiter.sa` | `/tmp/t3meem-harvest/items.jsonl` | `items: …`؛ فشله يوقف الجدولة ولا يُشغّل `ci.sh` بكاش قديم |
| 1 | الصحة البرمجية | `python3 -m compileall -q S` ثم `python3 S/selftest.py` | سكربتات `S/` | — | لا أخطاء صياغة، وكل الاختبارات الذاتية `OK` |
| 2 | إعادة بناء البيانات | `python3 S/rebuild.py` | `_data/*_items.json`، `window.json`، `overrides.json` | `_data/circulars.json` · `groups.json` · `meta.json` · `assets/data/circulars.json` | عدد السندات مطابق للمدخلات |
| 3 | بناء الموقع | `jekyll build -d _site -q` (إن وُجد Jekyll) | `index.html`، `_config.yml`، `assets/` | `_site/` | خروج `0`؛ يُتخطى فقط عند غياب Jekyll |
| 4 | التحقق | `python3 S/verify.py` | `_data/*`، `assets/`، `_site/`، `authorities.json` | `OK: N items \| …` | لا `FAIL` ولا `WARN unreferenced assets` |
| 5 | فحص الفراغات السريع | `python3 S/audit_gaps.py` | `_data/circulars.json`، الكاش، المصادر المباشرة | أسطر `[GAP]` | `RESULT: 0 gap(s)` |
| 6 | فحص المواقع | `python3 S/inspect_websites.py` | 96 جهة من `_data/authorities.json` | `_data/inspection_state.json` · `docs/WEBSITE_INSPECTIONS.md` | خروج `0` دائمًا (المرشحات يُقررها `monitor.py`)؛ مطلوب قبل الخطوة 7 |
| 7 | إثبات التغطية | `python3 S/coverage_audit.py` | كل ما سبق + `sweep_log.json` | `_data/coverage.json` · `coverage_summary.json` · `docs/COVERAGE.md` | `CLEAN` (0 `GAP`، 0 `ORPHAN`) |
| 8 | المراقبة وصندوق الوارد | `python3 S/monitor.py --skip-inspect` | الكاش + 12 مصدرًا + `watch_indexes` | `docs/INBOX.md` + `[NEW]` | خروج `0`: لا مرشحات ولا جهات متأخرة |
| 9 | الحكم النهائي | `echo "t3meem CI: CLEAN"` | كل البوابات السابقة | رمز خروج `0` | أي فشل سابق يُخرج `1` فورًا (fail-fast) |

> **لماذا `--skip-inspect` في الخطوة 8؟** `monitor.py` يشغّل `inspect_websites.py` و`watch_indexes.py` تلقائيًا عند استدعائه منفردًا.
> أما داخل `ci.sh` فقد فحصنا المواقع مرة واحدة في الخطوة 6 (لأن `coverage_audit.py` يحتاج حالة فحص حديثة)،
> فيُمرَّر `--skip-inspect` لمنع فحص الـ96 موقع مرتين في الدقيقة نفسها؛ ويقرأ `monitor.py` المرشحات المعلّقة المسجّلة
> في `_data/inspection_state.json` فيدرجها مرة واحدة في `docs/INBOX.md` دون تكرار.
> فهارس رفوف (`watch_indexes.py`) تعمل مرة واحدة داخل `monitor.py` وتُضمَّن نتائجها في `docs/INBOX.md`.

## 1) أمر واحد ورموز الخروج

```sh
./ci.sh                                            # الجولة الكاملة
./ci.sh --since 2026-12-01 --until 2026-12-21      # تمرير نطاق مخصص إلى monitor.py
T3MEEM_INSPECT=0 ./ci.sh                           # تخطي فحص المواقع (للعمل بلا شبكة)
T3MEEM_WATCH=0 ./ci.sh                             # تخطي مراقبة فهارس رفوف
```

| المتغير | الافتراضي | الأثر |
|---|---|---|
| `PYTHON` | `python3` | مفسّر Python المستخدم لكل خطوات البوابة |
| `T3MEEM_INSPECT` | `1` | `0` يتخطى `inspect_websites.py` ويمرّر `--skip-inspect` إلى `monitor.py` |
| `T3MEEM_WATCH` | `1` | `0` يمرّر `--skip-watch` إلى `monitor.py` (يتخطى فهارس رفوف) |
| `T3MEEM_HTTP_TTL` | `900` | مدة صلاحية كاش HTTP بالثواني (`0` يعطّل القراءة من الكاش) |
| `T3MEEM_HTTP_CACHE` | `/tmp/t3meem-harvest/http` | مسار كاش HTTP المشترك بين السكربتات |

**رموز الخروج:** `0` = كل الفحوص نظيفة ولا مرشحات معلّقة؛ `1` = فشل أي بوابة أو وجود مرشحات في `docs/INBOX.md` (تتوقف الجولة عند أول بوابة تفشل).
رموز السكربتات الفرعية: `coverage_audit.py` = `1` عند أي `GAP`/`ORPHAN`؛ `watch_indexes.py` = `1` عند عناوين رفوف جديدة؛
`monitor.py` = `1` عند مرشحات معلّقة أو جهات يدوية متأخرة؛ `inspect_websites.py` = `0` افتراضيًا (`1` مع `--strict`)؛
`verify.py` = `1` عند أي `FAIL` أو أصل غير مُشار إليه.

المواقع الفاشلة (DNS/HTTP 403/WAF) لا تُفشل `inspect_websites.py` بذاتها، لكنها تظهر في `docs/WEBSITE_INSPECTIONS.md`
وتبقى مطالبة بفحص يدوي مؤرّخ في `sweep_log.authorities.<id>`، وإلا اعتبرها `monitor.py` / `coverage_audit.py` جهة متأخرة.

## 2) الجدولة

| المشغّل | الإعداد | السلوك |
|---|---|---|
| **cron** | انسخ `ops/cron.example` إلى `crontab -e` | يوميًا 03:00 UTC (= 06:00 الرياض): `harvest_arbiter.py --refresh` ثم `./ci.sh` داخل `flock` مع سجل في `~/t3meem-ci.log` |
| **GitHub Actions** | `.github/workflows/t3meem.yml` | `schedule` يومي 03:00 UTC + `workflow_dispatch` يدوي؛ `concurrency` يمنع التداخل، `timeout-minutes: 45`، ويرفع التقارير + `ci.log` كـartifacts حتى عند الفشل (`if: always()`) |
| **أي جدولة أخرى** | نفّذ `harvest_arbiter.py --refresh && ./ci.sh` | أرسل تنبيهًا عند رمز خروج غير صفري، واحتفظ بـ`/tmp/t3meem-harvest` بين الجولات إن أمكن |

**Artifacts في GitHub Actions:** `docs/INBOX.md`، `docs/COVERAGE.md`، `docs/WEBSITE_INSPECTIONS.md`، `docs/SOURCE_HEALTH.md`،
`_data/coverage_summary.json`، `_data/inspection_state.json`، `ci.log`.
كاش آربيتر في `/tmp` مؤقت في Actions (يُعاد بناؤه في كل جولة)، ودائم على آلة cron؛ لذلك يبدأ كل مشغّل بخطوة الحصد `--refresh`.
ملاحظة: جداول GitHub Actions تعمل على الفرع الافتراضي فقط، وقد تُعطَّل تلقائيًا بعد خمول المستودع؛ راجع تبويب Actions عند توقف التنبيهات.

## 3) قراءة النتائج

| الملف | ما يخبرك به |
|---|---|
| `docs/INBOX.md` | كل مرشح جديد (`[NEW]`) وجهة تحتاج فحصًا يدويًا مؤرّخًا، مع الرابط والخطوة المقترحة |
| `docs/COVERAGE.md` + `_data/coverage_summary.json` | قرار كل مرشح داخل النافذة (`archived`/`excluded`) وأي `GAP`/`ORPHAN` |
| `docs/WEBSITE_INSPECTIONS.md` | حالة كل موقع من الـ96، الصفحات المفحوصة، المرشحات الجديدة، وأسباب الفشل |
| `ci.log` (Actions) أو `~/t3meem-ci.log` (cron) | مخرجات كل بوابة بالترتيب، مع رسالة الفشل المحددة |

## 4) دورة المعالجة عند خروج غير صفري

1. افتح `docs/INBOX.md` أو ابحث عن أسطر `[GAP]`/`[NEW]`/`FAILED` في السجل.
2. نفّذ الخطوة المقترحة لكل عنصر: نزّل الأصل إلى `assets/pdf/` أو `assets/html/` وأضف سجلًا إلى `_data/manual_items.json`
   (أو نفّذ أمر آربيتر المقترح)، أو سجّل الاستبعاد مع سبب في `sweep_log.dismissed` / `sweep_log.authorities.<id>`.
3. بعد معالجة تنبيهات فهارس رفوف: `python3 S/watch_indexes.py --update-baseline`؛
   وبعد معالجة تنبيهات مواقع الجهات: `python3 S/inspect_websites.py --update-baseline`.
4. أعد `./ci.sh` حتى يطبع `t3meem CI: CLEAN`، ثم حدّث الوثائق و`git commit`.

## 5) تعريف الإنجاز (Definition of done)

- [ ] `harvest_arbiter.py --refresh` أنتج `/tmp/t3meem-harvest/items.jsonl` قبل تشغيل البوابة.
- [ ] `selftest.py` → `OK`، `verify.py` → `OK`، `audit_gaps.py` → `RESULT: 0 gap(s)`.
- [ ] `coverage_audit.py` → `CLEAN` (0 فراغات، 0 أيتام) و`docs/COVERAGE.md` محدَّث.
- [ ] `monitor.py` → `RESULT: 0 new candidates`، `docs/INBOX.md` بلا تعاميم معلّقة ولا جهات متأخرة.
- [ ] `./ci.sh` يطبع `t3meem CI: CLEAN` برمز خروج `0`، والتقارير مُرفوعة/محفوظة، والتغييرات مُلتزَم بها.

## 6) استكشاف الأخطاء

| العَرَض | السبب / الحل |
|---|---|
| `GAP: (كاش آربيتر غير موجود)` أو `[INFO] arbiter: no harvest cache` | شغّل `harvest_arbiter.py --refresh` قبل `./ci.sh` (الخطوة 0) |
| `selftest: FAILED` | شغّل `python3 S/selftest.py` بلا توجيه المخرجات لقراءة الاختبار الفاشل |
| `verify: missing file` / `out of sync` | أصل ناقص أو `_site/` قديم: نزّل الأصل أو أعد `rebuild.py` ثم `jekyll build -d _site` |
| `audit_gaps: RESULT: N gap(s)` | أضف السند إلى `_data/manual_items.json` أو سجّل سبب الاستبعاد، ثم أعد `./ci.sh` |
| `coverage_audit: NOT CLEAN` | عالج أسطر `GAP`/`ORPHAN` في `docs/COVERAGE.md`؛ لا تُسكِت الفراغات |
| `monitor: pending candidates` | راجع `docs/INBOX.md` ثم اعتماد خط الأساس بعد المعالجة (القسم 4) |
| `cron` لا يجد `jekyll` | أضف مسار Ruby/Jekyll إلى `PATH` في `ops/cron.example`؛ بوابة `verify.py` تعمل حتى بدون `_site/` لكن النشر يحتاج البناء |
| جولتان متداخلتان تكتبان الحالة نفسها | فعّل `flock` كما في `ops/cron.example`، وتجنّب `cancel-in-progress: true` في Actions |
| `Actions` لا يرفع تقارير عند الفشل | تأكد من `if: always()` في خطوة `Upload reports`، وافتح `ci.log` في الـartifacts |
