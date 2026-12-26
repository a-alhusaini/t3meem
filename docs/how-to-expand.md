# كيف توسّع الأرشيف لنافذة زمنية جديدة

الهدف: إضافة كل تعميم/برقية تعميمية/آليات تنفيذية/إعلان توجيهي صدر أو نُشر خلال نافذة جديدة مع حفظ أصله.
المهارة: `.opencode/skills/t3meem-expand/SKILL.md`. كل الأوامر من جذر المشروع `t3meem/`.
المدخل: نافذة `[since, until]` بتاريخ النشر الميلادي `greg`. المخرج: أرشيف مُبنى ومُتحقَّق منه مع سجل تغطية بلا فراغات.

## خريطة العملية خطوة بخطوة

```mermaid
flowchart TD
    S1["1. تحديد النافذة<br/>_data/window.json"] --> S2["2. الحصد الآلي (expand.py)<br/>آربيتر → الأصول → دمج → rebuild → jekyll → verify"]
    S2 -->|"verify FAIL"| FIX["إصلاح سبب الفشل وإعادة التشغيل"]
    FIX --> S2
    S2 -->|"verify OK"| S3["3. قائمة المتابعة<br/>SWEEP.md"]
    S3 --> S4["4. المسح اليدوي والمدققون<br/>audit_gaps · inspect_websites · أم القرى · البحث العربي"]
    S4 --> S5["5. الإضافة والتسجيل<br/>manual_items · uqn_issues · sweep_log · overrides"]
    S5 --> S6["6. إعادة البناء وإثبات التغطية<br/>rebuild · jekyll · verify · audit_gaps · inspect_websites · coverage_audit · selftest"]
    S6 -->|"FAIL / GAP / ORPHAN"| S4
    S6 -->|"OK + CLEAN"| S7["7. النشر والمراقبة<br/>README/docs · إعادة الخادم · commit · monitor.py"]
```

### جدول الخطوات (المدخل ← المخرج ← بوابة النجاح)

| # | المرحلة | الأمر / الإجراء | المخرج | بوابة النجاح |
|---|---|---|---|---|
| 1 | النافذة | `expand.py --since … --until …` يكتب `_data/window.json` (`recent_start` = `until − 13 يومًا` ما لم يُحدَّد) | `since`, `until`, `recent_start`, `collected`, التسميات | تواريخ ISO صالحة و`since ≤ recent_start ≤ until` |
| 2 | حصد آربيتر | `harvest_arbiter.py` (كل الصفحات، كاش `/tmp/t3meem-harvest`) | `<cache>/items.jsonl` | سطر `in-window تعميم (..): N` |
| 3 | الأصول والدمج | `sync_originals.py` ثم `update_arbiter_data.py` | `assets/`, `<cache>/originals.json`, `_data/arbiter_items.json` | لا `NO-FILE` غير مُعالَج؛ استبعاد تعاميم المساهمين تلقائيًا |
| 4 | البناء والتحقق | `rebuild.py` → `jekyll build -d _site` → `verify.py` | `_data/circulars.json`, `groups.json`, `meta.json`, `assets/data/circulars.json`, `_site/` | `verify.py` يطبع `OK`؛ أي `FAIL` يُنهي `expand.py` برمز غير صفري |
| 5 | قائمة المتابعة | يكتب `expand.py` ملف `<cache>/SWEEP.md` | جمعات النافذة، روابط الجهات، عبارات البحث، المُدرج أصلًا، معايير الإنجاز | تُنجز كل خانات القائمة أو تُستبعد بسبب موثّق |
| 6 | فحص الفجوات | `audit_gaps.py` | أسطر `[GAP]` أو `RESULT: 0 gap(s)` | لا فجوة بلا قرار (`أدرجه` أو `استبعده`) |
| 7 | فحص مواقع الجهات | `inspect_websites.py` | `docs/INBOX.md`, `docs/WEBSITE_INSPECTIONS.md`, `_data/inspection_state.json` | لا مرشحات معلّقة؛ المواقع الفاشلة لها فحص يدوي مؤرّخ |
| 8 | أم القرى والبحث | `uqn_issue.py <جمعة>` + بحث عربي شهري + فحص الجهات اليدوية | `_data/uqn_issues.json`, `_data/sweep_log.json` | كل جمعة مُراجَعة بصريًا؛ كل فحص يدوي مُسجَّل بتاريخه |
| 9 | الإضافة والتصحيح | حفظ الأصل في `assets/` ثم سجل في `_data/manual_items.json`؛ التصحيح في `_data/overrides.json` | سندات جديدة/مُصحَّحة | `id` فريد kebab-case، `greg` داخل النافذة، أصل محلي موجود |
| 10 | إثبات التغطية | `rebuild.py` → `jekyll build -d _site` → `verify.py` → `audit_gaps.py` → `inspect_websites.py` → `coverage_audit.py` → `selftest.py` | `docs/COVERAGE.md`, `_data/coverage.json` | `OK` + `RESULT: 0 gap(s)` + `CLEAN` (0 فراغات، 0 أيتام) |
| 11 | النشر والمتابعة | تحديث `README.md` (العدد والجدول) و`docs/`، إعادة الخادم، `git commit`، جدولة `monitor.py` | أرشيف منشور ومراقَب | `docs/INBOX.md` بلا تعاميم جديدة معلّقة |

## الطريقة السريعة (أمر واحد)

```sh
python3 .opencode/skills/t3meem-expand/scripts/expand.py --since 2026-12-08 --until 2026-12-21
```

- ينفّذ الخطوات 1–4 ثم 6 ويكتب `SWEEP.md` (الخطوة 5) بالترتيب:
  `window.json` → `harvest_arbiter` → `sync_originals` → `update_arbiter_data` → `rebuild` → `jekyll build` → `verify` → `SWEEP.md` → `audit_gaps` → `coverage_audit`.
- **إدارة الفشل**: فشل أي خطوة في الحصد/البناء/`verify.py` يُنهي الأمر فورًا برمز خطأ؛ أما `audit_gaps.py` و`coverage_audit.py` فتُبلّغ عن الفجوات دون إيقاف الأمر لأنها قائمة عمل المسح اليدوي.
- آمن للتكرار؛ يعيد استخدام الكاش إلا مع `--refresh` (إعادة تنزيل صفحات آربيتر).
- الخيارات: `--recent-start`، `--collected`، `--label`، `--repo`، `--cache`، `--refresh`، `--skip-harvest`، `--no-build`، `--no-audit`.
- إن غاب `jekyll` يُطبع تحذير ويُتخطّى البناء (مع `--no-build` يُتخطّى بلا تحذير).

## ثم: أكمل المسح اليدوي

1. افتح `/tmp/t3meem-harvest/SWEEP.md` وتعامل مع كل `[GAP]` حسب مصدره:
   - `arbiter` ← `sync_originals.py --slugs …` ثم `update_arbiter_data.py`.
   - `SAMA` / `SFDA` / `CMA-PR` / `CMA-NEWS` ← نزّل الأصل وأضف سجلًا إلى `_data/manual_items.json`.
   - `CMA-circular` ← اعرض الصفحة الأولى من PDF (بصريًا)، فإن كانت داخل النافذة احفظها `assets/pdf/cma-<num>.pdf` وأضفها إلى `manual_items.json`، وإلا سجّل تاريخها في `sweep_log.cma_pdf_dates.checked_files`.
   - `UmmAlQura` ← راجع عدد الجمعة أدناه وسجّله في `_data/uqn_issues.json` (حتى لو لم تجد شيئًا).
2. شغّل الفحص الآلي لمواقع كل الجهات:
   ```sh
   python3 .opencode/skills/t3meem-expand/scripts/inspect_websites.py
   ```
   يرصد الروابط التعميمية الجديدة ويقارنها بخط الأساس؛ المواقع التي يتعذّر فحصها آليًا (DNS/HTTP 403/WAF)
   تظهر في `docs/WEBSITE_INSPECTIONS.md` وتحتاج فحصًا يدويًا مؤرّخًا في `_data/sweep_log.json` تحت `authorities.<id>`.
   راجع `docs/INBOX.md`، وبعد معالجة المرشحين الجدد حدّث خط الأساس بـ `inspect_websites.py --update-baseline`.
3. امسح ما لا يفحصه المدقّق أو الفحص الآلي: **البحث العربي على الويب** لكل شهر (وتأكّد بصريًا من أي جهة فشل فحصها الآلي).
4. لكل جمعة في النافذة: `python3 .opencode/skills/t3meem-expand/scripts/uqn_issue.py YYYY-MM-DD` ينزّل العدد ويحوّل الصفحات المرشحة إلى صور PNG (`/tmp/t3meem-png/uqn-<date>/`) — اقرأ الصور بنفسك (**لا تعتمد على النص المستخرج**)، ثم سجّل النتيجة في `_data/uqn_issues.json`.
5. أضف ما تجده إلى `_data/manual_items.json` (احفظ الأصل أولًا، ثم انسخ سجلًا موجودًا؛ انظر `how-to-add-one-circular.md`). عند تعارض الأصل مع البيانات المخزّنة ضع التصحيح في `_data/overrides.json` لا في الملفات المولَّدة.
6. سجّل الفحوص البشرية في `_data/sweep_log.json` (البحث العربي، الجهات التي فشل فحصها الآلي، وتواريخ ملفات CMA غير المؤرشفة ضمن `cma_pdf_dates.checked_files`) بتاريخ الفحص `checked`. سجل قديم/ناقص بلا فحص آلي ناجح = فراغ في سجل التغطية.
7. أعد التحقق وأثبت التغطية:
   ```sh
   python3 .opencode/skills/t3meem-expand/scripts/rebuild.py
   jekyll build -d _site
   python3 .opencode/skills/t3meem-expand/scripts/verify.py
   python3 .opencode/skills/t3meem-expand/scripts/audit_gaps.py
   python3 .opencode/skills/t3meem-expand/scripts/inspect_websites.py
   python3 .opencode/skills/t3meem-expand/scripts/coverage_audit.py
   python3 .opencode/skills/t3meem-expand/scripts/selftest.py
   ```
   النجاح: `verify.py` يطبع `OK` (أي `FAIL` يمنع النشر؛ `WARN unreferenced assets` تحذير غير مُفشِل)،
   و`audit_gaps.py` يطبع `RESULT: 0 gap(s)`، و`inspect_websites.py` يحدّث تقريره بلا مرشحات معلّقة غير معالجة،
   و`coverage_audit.py` يطبع `CLEAN` ويكتب `docs/COVERAGE.md`. أي `[GAP]` أو `ORPHAN` في سجل التغطية =
   مرشح/سند بلا قرار (أدرجه أو استبعده بسبب مكتوب).
   - تنبيه تعلُّمي: في بيان هيئة السوق الصحفي قد يكون العنوان «تهيب» أو «تعتمد الأحكام التنظيمية» وليس «تعمم» — وسجل التغطية يلتقطها.
8. أعد تشغيل الخادم إن كان يعمل (الأمران في سطرين منفصلين):
   ```sh
   pkill -f "[j]ekyll serve"
   ```
   ```sh
   jekyll serve -H 0.0.0.0 -P 4000 --no-watch
   ```
9. حدّث `README.md` (العدد والجدول) و`docs/`، ثم `git add -A && git commit`.
10. للمراقبة المستمرة: `monitor.py` يشغّل `inspect_websites.py` ويكتب الجديد في `docs/INBOX.md` — انظر `how-to-monitor.md`.

## تعريف الإنجاز (Definition of done)

- [ ] كل جمعة في `SWEEP.md` مُراجَعة ومُسجَّلة في `_data/uqn_issues.json`، وكل خانات القائمة منجزة أو مستبعدة بسبب مكتوب.
- [ ] الفحوص اليدوية مُسجَّلة في `_data/sweep_log.json` بتاريخ `checked`، والمواقع الفاشلة آليًا لها بديل يدوي مؤرّخ.
- [ ] `verify.py` → `OK`، `audit_gaps.py` → `RESULT: 0 gap(s)`، `coverage_audit.py` → `CLEAN` (0 فراغات، 0 أيتام، `docs/COVERAGE.md` مُحدَّث)، `selftest.py` → `OK`.
- [ ] `README.md` (العدد والجدول) و`docs/` مُحدَّثة، والخادم أُعيد تشغيله إن كان يعمل، والتغييرات مُلتزَم بها (`git commit`).
- [ ] `monitor.py` مجدول لمتابعة ما يُصدر لاحقًا.

## ما يُدرج وما يُستبعد

- **يُدرج**: تعميم، برقية تعميمية، أمر ملكي تعميمي (موسوم)، آليات/ضوابط تنفيذية، توجيهات، إعلان توجيهي للجهات الحكومية أو إعلان تطبيق قاعدة.
- **يُستبعد**: الأنظمة واللوائح، المراسيم الملكية العادية، قرارات حظر الاستيراد وقوائم الدول المحظورة (الغذاء والدواء)، الأخبار والخدمات، تعاميم المساهمين ومستندات العرض الخاصة بشركة بعينها، وأي تعميم غير سعودي.
- **المعيار**: هل يغيّر/يوضّح/يوحّد تطبيق حكم قائم على الجهات المنظَّمة أو الحكومة عمومًا دون أن يكون نظامًا في ذاته؟ وعند التردّد أدرجه واشرح السبب في `note`.

**القاعدة الذهبية**: لا تُعدِّل الملفات المولَّدة يدويًا (`_data/circulars.json`، `_data/groups.json`، `_data/meta.json`، `assets/data/circulars.json`، `_site/`، `_data/inspection_state.json`)، ولا تُسكِت `[GAP]` في سجل التغطية.

التفاصيل الكاملة للمصادر والمزالق: `.opencode/skills/t3meem-expand/references/sources-playbook.md`، ودليل استكشاف الأخطاء في `.opencode/skills/t3meem-expand/SKILL.md`.
