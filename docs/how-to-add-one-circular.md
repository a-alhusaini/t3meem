# كيف تضيف تعميمًا واحدًا (أو تصحّح سندًا)

الهدف: إدخال تعميم جديد إلى الأرشيف أو تصحيح بيانات سند موجود **مع حفظ الأصل محليًا وإثبات صحة الناتج**.
كل الأوامر من جذر المشروع `t3meem/`، والسكربتات في `.opencode/skills/t3meem-expand/scripts/`.

**القاعدة الذهبية:** لا تُعدِّل الملفات المولَّدة يدويًا أبدًا — `_data/circulars.json`، `_data/groups.json`،
`_data/meta.json`، `assets/data/circulars.json`، `_site/`. عدّل **المصادر** فقط ثم أعد البناء:
`_data/manual_items.json`، `_data/overrides.json`، `_data/arbiter_items.json`، `_data/window.json`،
`_data/uqn_issues.json`، `_data/sweep_log.json`.

## خريطة العملية خطوة بخطوة

```mermaid
flowchart TD
    S1["1. حدّد نوع المهمة<br/>إضافة تعميم أم تصحيح سند؟"] -->|"إضافة"| S2["2. احفظ الأصل في assets/<br/>pdf · html · img"]
    S1 -->|"تصحيح"| C1{"أين السجل؟"}
    C1 -->|"manual_items.json"| C2["عدّل الحقل مباشرة"]
    C1 -->|"arbiter / حصد آلي / تعارض مع الأصل"| C3["أضف تصحيحًا بالـ id في _data/overrides.json"]
    S2 --> S3["3. أضف سجلًا إلى _data/manual_items.json<br/>id فريد · greg تاريخ النشر · أصل محلي"]
    C2 --> S4
    C3 --> S4
    S3 --> S4["4. سجّل مصدر الاكتشاف إن لزم<br/>uqn_issues.json · sweep_log.json"]
    S4 --> S5["5. أعد البناء<br/>rebuild.py → jekyll build -d _site"]
    S5 --> S6["6. بوابة التحقق<br/>verify.py (OK / FAILED)"]
    S6 -->|"FAIL"| FIX["7. أصلح سبب الفشل في الأصل/السجل/التصحيح"]
    FIX --> S5
    S6 -->|"OK"| S8["8. إثبات الصحة<br/>selftest · audit_gaps · coverage_audit · reconcile"]
    S8 -->|"GAP / ORPHAN"| S4
    S8 -->|"OK + CLEAN"| S9["9. النشر والالتزام<br/>إعادة الخادم · README/docs · git commit"]
```

### جدول الخطوات (المدخل ← المخرج ← بوابة النجاح)

| # | المرحلة | الأمر / الإجراء | المخرج | بوابة النجاح |
|---|---|---|---|---|
| 1 | تحديد المسار | تحقّق مما إذا كان السند **مضافًا يدويًا** أم **محصودًا** (آربيتر/مباشر)، وهل المهمة إضافة أم تصحيح | ملف المصدر الصحيح | لا تعديل للملفات المولَّدة |
| 2 | حفظ الأصل | نزّل الملف الرسمي إلى `assets/pdf/<id>.pdf` أو صورة `assets/html/<id>.html` (أو `assets/img/`) | نسخة محلية دائمة | الملف غير فارغ ومطابق للأصل؛ لا يكفي رابط حي |
| 3 | الإضافة | أضف سجلًا جديدًا إلى `_data/manual_items.json` (انسخ سجلًا مشابهًا) | سند جديد | `id` فريد kebab-case، `greg` داخل `[since, until]`، أصل محلي موجود |
| 3′ | التصحيح | عدّل `_data/manual_items.json` **أو** أضف بندًا بالـ `id` في `_data/overrides.json` | سند مُصحَّح | مفتاح `overrides.json` معروف في الأرشيف؛ التصحيح يطابق الأصل |
| 4 | تسجيل المصدر | أضف العدد إلى `_data/uqn_issues.json` و/أو الفحص إلى `_data/sweep_log.json` | سجل تغطية قابل للتدقيق | `checked` بتاريخ الفحص، `found` يحتوي `id` السند |
| 5 | إعادة البناء | `rebuild.py` ← `jekyll build -d _site` | `circulars.json`، `groups.json`، `meta.json`، `assets/data/circulars.json`، `_site/` | لا تحذير `WARN missing local file` ولا `dup skipped` غير متوقَّع |
| 6 | بوابة التحقق | `verify.py` (`--json` للإخراج الآلي) | `OK: …` أو `FAILED: …` | رمز خروج `0` وطباعة `OK`؛ أي `FAIL` يمنع النشر |
| 7 | إثبات الصحة | `selftest.py` ← `audit_gaps.py` ← `coverage_audit.py` ← `reconcile.py` | اختبارات + `docs/COVERAGE.md` | `OK` + `RESULT: 0 gap(s)` + `CLEAN` (0 فراغات، 0 أيتام) |
| 8 | النشر | أعد تشغيل الخادم إن كان يعمل، حدّث `README.md` إن تغيّر العدد، ثم `git commit` | أرشيف منشور ومُلتزَم به | `./ci.sh` يطبع `t3meem CI: CLEAN` |

## 1) ما يُدرج وما يُستبعد

- **يُدرج:** تعميم، برقية تعميمية، أمر ملكي تعميمي (موسوم)، آليات/ضوابط تنفيذية، توجيهات تنفيذ، إعلان توجيهي للجهات الحكومية أو إعلان تطبيق قاعدة.
- **يُستبعد:** الأنظمة واللوائح التنفيذية، المراسيم الملكية العادية، قرارات حظر الاستيراد وقوائم الدول المحظورة (الغذاء والدواء)، الأخبار والخدمات، تعاميم المساهمين ومستندات العرض الخاصة بشركة بعينها، وأي تعميم غير سعودي.
- **المعيار:** هل يلزم/يوجّه الجهات أو الجهات المنظَّمة عمومًا في تطبيق حكم قائم دون أن يكون نظامًا في ذاته؟ وعند التردّد أدرجه واشرح السبب في `note`.

## 2) إضافة تعميم جديد

### أ. نزّل الأصل أولًا

- **PDF** → `assets/pdf/<id>.pdf` (اسم kebab-case قصير، مثل `cma-2613524` أو `uqn-44896`).
- **صفحة مصدر** (عندما لا يوجد PDF) → احفظ HTML في `assets/html/<id>.html`، أو صورة في `assets/img/<id>.<ext>`.
- **عدد أم القرى** → احفظ العدد كاملًا باسم `assets/pdf/uqn-issue-YYYY-MM-DD.pdf` وأشر إلى العدد/الصفحة في `note`.
- **لا تجعل رابطًا حيًا هو النسخة الوحيدة**: `verify.py` يفشل إن كان الملف المحلي المشار إليه مفقودًا.

### ب. أضف السجل إلى `_data/manual_items.json`

انسخ سجلًا مشابهًا وعدّله:

```json
{
 "id": "commerce-chemical-permits",
 "kind": "تعميم (برقية وزارية)",
 "entity": "وزارة التجارة — عبر غرفة الشرقية",
 "issuer": null,
 "num": null,
 "title": "نقل اختصاص إصدار أذون استيراد المواد الكيميائية … اعتبارًا من 1 ديسمبر 2026",
 "hijri": null,
 "greg": "2026-11-09",
 "pdf": "/assets/pdf/commerce-chemical-permits.pdf",
 "html": "/assets/html/commerce-chemical-permits.html",
 "source": "https://www.chamber.org.sa/chamber-service/isc/memos/",
 "note": "تعميم غرفة الشرقية رقم (20/45558372) …"
}
```

قواعد الحقول:

| الحقل | القاعدة |
|---|---|
| `id` | فريد، `^[a-z0-9]+(-[a-z0-9]+)*$`، وهو أيضًا معرّف البطاقة `#item-<id>`؛ لا يُغيَّر بعد النشر إلا مع تحديث كل الإشارات إليه |
| `greg` | **تاريخ النشر الميلادي** `YYYY-MM-DD`؛ عليه تُبنى النافذة `[since, until]`، الترتيب، وشارة «آخر أسبوعين» (`greg >= recent_start`) |
| `hijri` | اختياري، بنفس صيغة `YYYY-MM-DD` إن وُجد |
| `pdf` / `html` / `img` | اختيارية، لكن **يجب توفر أصل محلي واحد على الأقل**؛ المسارات تبدأ بـ `/assets/…` |
| `source` | رابط الجهة الرسمي (اختياري، وإن وُجد يجب أن يبدأ بـ `http://` أو `https://`) |
| `kind` | وصف صادق للأداة: «تعميم»، «برقية تعميمية»، «أمر ملكي تعميمي»، «آليات تنفيذية (قرار وزاري)»، «إعلان هيئة…» |
| `title` / `entity` | مطلوبان وغير فارغين؛ `entity` يغذّي فلتر الجهات في الصفحة |
| `note` | السياق (رقم العدد، الصفحة، القرار، سبب الإدراج عند التردّد) |

`rebuild.py` يدمج `arbiter_items.json` ثم `manual_items.json`، ويُطبّق `overrides.json` أخيرًا، ثم يحذف ما هو خارج النافذة،
ويُسقط المسارات غير الموجودة على القرص (مع `WARN`)، ويُكرّر المعرّفات (الأول يفوز)، ويُرتّب الأحدث أولًا.

### ج. سجّل مصدر الاكتشاف (حتى لا يظهر فراغ في سجل التغطية)

- من **عدد أم القرى**: سجّل العدد في `_data/uqn_issues.json` (`date`, `issue`, `pdf`, `reviewed`, `found: ["<id>"]`) حتى لو لم تجد شيئًا؛ وإلا اعتبر `audit_gaps.py` ذلك الجمعة غير مُعالَج.
- من **فحص يدوي** (بحث عربي، جهة فشل فحصها الآلي، غرفة تجارة، CMA PDF مؤرَّخ خارج الأرشيف): أضف أو حدّث سجلًا في `_data/sweep_log.json` بتاريخ `checked` و`found` (أو `cma_pdf_dates.checked_files` لتواريخ ملفات CMA غير المؤرشفة).
- من **قوائم ساما/الغذاء والدواء/هيئة السوق/السياحة/الموانئ/SOCPA/آربيتر**: لا تحتاج سجلًا يدويًا؛ يطابقها `coverage_audit.py` تلقائيًا عبر `source`/`note`/العنوان/الرقم.

## 3) تصحيح سند موجود

| الحالة | أين تُصحّح | لماذا |
|---|---|---|
| السند في `_data/manual_items.json` | عدّل الحقل مباشرة في `_data/manual_items.json` | هو مصدره الأصلي ولا يُعاد توليده |
| السند من آربيتر أو حصد آلي، **أو** الأصل يخالف البيانات المخزّنة (رقم/تاريخ/عنوان) | أضف بندًا بمعرّف السند في `_data/overrides.json` | ينجو من إعادة الحصد (`update_arbiter_data.py` يستبدل سجلات آربيتر، ويحفظ `note` فقط) |
| تريد تغيير `id` نفسه | عدّل `id` في ملف المصدر وانقل أي تصحيح إليه، ثم احذف المفتاح القديم من `overrides.json` | `verify.py` يرفض أي مفتاح في `overrides.json` ليس `id` معروفًا في الأرشيف |

مثال `_data/overrides.json` (تصحيحات موثّقة من الأصل):

```json
{
 "uqn-4002647": {
  "num": "409",
  "note": "صدر بقرار وزير المالية رقم (409) وتاريخ 1448/06/08هـ؛ نُشرت في عدد أم القرى 5201 (18 ديسمبر 2026)."
 },
 "sfda-circulars-19751": {
  "num": "30935",
  "hijri": "1448-05-01"
 }
}
```

- التصحيح يُطبّق **بعد** دمج المصادر وقبل تنظيف المسارات وفلترة النافذة؛ لذا يمكنه تعديل `greg` (وقد يُدخل السند إلى النافذة أو يُخرجه منها)، و`title`، و`num`، و`hijri`، و`note`، و`pdf`/`html`.
- لتعطيل حقل اضبطه إلى `null` (مثل `"pdf": null`)؛ لا تحذف مفتاح التصحيح إن أردت إبقاءه ساريًا.
- لتغيير ملف الأصل: استبدل الملف في `assets/…` **بنفس الاسم** ثم أعد البناء (أو حدّث المسار في السجل/التصحيح).

## 4) إعادة البناء والتحقق (بوابة النجاح)

```sh
python3 .opencode/skills/t3meem-expand/scripts/rebuild.py
jekyll build -d _site
python3 .opencode/skills/t3meem-expand/scripts/verify.py
```

- `rebuild.py` يكتب أربع مخرجات ذرّيًا: `_data/circulars.json`، `_data/groups.json`، `_data/meta.json`، `assets/data/circulars.json`.
  مع `--json` يطبع ملخصًا آليًا فقط (`count`, `recent`, `by_entity`, `meta`)؛ رمز الخروج `0`.
- `jekyll build -d _site` تحدّث الصفحة المبنية التي يفحصها `verify.py` (و`jekyll serve` يعمل بـ `--no-watch`، لذا يلزم إعادة تشغيله إن كان يعمل).
- `verify.py` يفحص: صحة كل JSON؛ الصيغة واليومية لكل `greg`/`hijri`؛ النافذة؛ تفرد وkebab-case الـ `id`؛
  `title`/`kind`/`entity`؛ صحة `source`؛ شارة النافذة؛ أن `overrides.json` لا يشير إلى معرّفات مجهولة؛
  وجود أصل محلي واحد على الأقل وعدم فقدان أي ملف مشار إليه؛ تطابق `assets/data/circulars.json` مع `_data/circulars.json`؛
  عدد بطاقات `_site/index.html` وسلامة روابط `/assets/`؛ واتساق سجل الجهات (`authorities.json` مع `sweep_log.json` و`inspection_state.json` و`coverage.json`).
- **رمز الخروج:** `0` فقط عند `OK: …`؛ `1` عند أي سطر `FAIL`. سطر `WARN unreferenced assets` تحذير غير مُفشِل (ملفات محفوظة بلا سند مُدرج).

## 5) إثبات صحة الناتج

بعد `verify.py`، أثبت أن الإضافة/التصحيح لم يخلّ بالتغطية ولا بالاختبارات:

```sh
python3 .opencode/skills/t3meem-expand/scripts/selftest.py
python3 .opencode/skills/t3meem-expand/scripts/audit_gaps.py
python3 .opencode/skills/t3meem-expand/scripts/coverage_audit.py
python3 .opencode/skills/t3meem-expand/scripts/reconcile.py
```

- `selftest.py` → `Ran … tests … OK` (يشمل اختبارات الإضافة والتصحيح عبر `rebuild.py`/`verify.py` و`overrides.json`).
- `audit_gaps.py` → `RESULT: 0 gap(s)` و`CLEAN: …` (رمز `0`)؛ أي `[GAP]` يعني مرشحًا لم يُدرج ولم يُستبعد بسبب مكتوب.
- `coverage_audit.py` → `CLEAN` (0 فراغات، 0 أيتام، رمز `0`) ويعيد كتابة `_data/coverage.json` و`docs/COVERAGE.md`.
  مع `--json` يُطبع تقريرًا آليًا فقط على stdout؛ ومع `--no-write` لا يكتب الملفات.
  - `GAP` = مرشح ظاهر في مصدر قانوني بلا قرار؛ `ORPHAN` = سند في الأرشيف لا يغطيه أي مصدر في السجل (غالبًا نقص تسجيل في `uqn_issues.json`/`sweep_log.json`، أو كاش آربيتر غير محدَّث). **لا تُسكِت الفراغات**: أدرج السند أو استبعده بسبب مكتوب.
- `reconcile.py` → `reconcile: … -> OK` (اتساق الوثائق والأعداد وسجل الجهات).
- للتحقق الكامل قبل الالتزام: `./ci.sh` → `t3meem CI: CLEAN`.

## 6) النشر والالتزام

1. أعد تشغيل الخادم إن كان يعمل (الأمران في سطرين منفصلين):
   ```sh
   pkill -f "[j]ekyll serve"
   ```
   ```sh
   jekyll serve -H 0.0.0.0 -P 4000 --no-watch
   ```
2. حدّث `README.md` (عدد السندات والجدول) و`docs/` إن تعلّمت شيئًا جديدًا، ثم `git add -A && git commit` برسالة توضّح السند أو التصحيح.

## تعريف الإنجاز (Definition of done)

- [ ] الأصل محفوظ في `assets/` والسند مضاف إلى `_data/manual_items.json` أو مُصحَّح في `manual_items.json` / `overrides.json` (ولا تعديل يدوي للملفات المولَّدة).
- [ ] مصدر الاكتشاف مسجَّل في `_data/uqn_issues.json` و/أو `_data/sweep_log.json` عند لزومه.
- [ ] `rebuild.py` ← `jekyll build -d _site` ← `verify.py` → `OK` (رمز `0`) بلا `WARN missing local file`.
- [ ] `selftest.py` → `OK`، `audit_gaps.py` → `RESULT: 0 gap(s)`، `coverage_audit.py` → `CLEAN`، `reconcile.py` → `OK`.
- [ ] الخادم أُعيد تشغيله إن كان يعمل، و`README.md`/`docs/` محدَّثة، والتغييرات مُلتزَم بها (`git commit`).

## استكشاف الأخطاء

| الرسالة / العَرَض | السبب والإصلاح |
|---|---|
| `verify.py: FAIL missing file` | المسار في `pdf`/`html`/`img` غير موجود — نزّل الملف إلى `assets/…` أو اضبط الحقل إلى `null` وأعد `rebuild.py` |
| `verify.py: FAIL no local original` | السند بلا أي ملف محلي — احفظ الأصل أولًا |
| `verify.py: FAIL assets/data/circulars.json out of sync` | نسيت إعادة البناء بعد تعديل المصدر — شغّل `rebuild.py` ثم `jekyll build -d _site` |
| `verify.py: FAIL built page has N cards` | `_site/` قديم — شغّل `jekyll build -d _site` |
| `verify.py: FAIL overrides.json references unknown ids` | مفتاح التصحيح ليس `id` سند معروف، أو نُقل السند/حُذف — صحّح المفتاح أو انقل التصحيح |
| `verify.py: FAIL bad id` / `duplicate ids` | استخدم kebab-case فريدًا في ملف المصدر؛ لا تُكرّر المعرّف بين `arbiter_items.json` و`manual_items.json` |
| `verify.py: FAIL out-of-window` | `greg` خارج `[since, until]` — لا تُعدّل السند ليطابق النافذة؛ غيّر النافذة في `_data/window.json` عبر `expand.py` إن لزم |
| `verify.py: FAIL stale manual authority sweep` | سجل `sweep_log.authorities.<id>` أقدم من `collected` بلا فحص آلي حديث — سجّل فحصًا مؤرّخًا أو حدّث خط الأساس |
| `rebuild.py: WARN missing local file` / `WARN invalid greg skipped` | `rebuild.py` أسقط المسار أو السند — صحّح المصدر ثم أعد البناء |
| `coverage_audit.py: ORPHAN` | السند حقيقي لكن لا مصدر يغطّيه — أضفه إلى `uqn_issues.json.found` أو `sweep_log.json` أو حدّث كاش آربيتر |
| `coverage_audit.py: GAP` | مرشح بلا قرار — أدرجه (هذه الخطوة) أو سجّل سبب استبعاده في مصدره المخصّص |

التفاصيل الكاملة للمصادر والمزالق: `.opencode/skills/t3meem-expand/SKILL.md`،
`.opencode/skills/t3meem-expand/references/site-and-data.md`، و`docs/how-to-expand.md` و`docs/how-to-monitor.md`.
