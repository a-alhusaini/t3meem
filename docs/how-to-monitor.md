# التغطية والمراقبة المستمرة — كيف نضمن ألّا يفوتنا تعميم

هذا الدليل يغطي مسارين مترابطين:

1. **إثبات التغطية لنافذة مغلقة** عبر سجل المرشحين (`coverage_audit.py`) — يثبت أن كل مرشح ظاهر في المصادر القانونية داخل النافذة له قرار مكتوب.
2. **المراقبة المستمرة لما بعد النافذة** عبر `monitor.py` (يشغّل `inspect_websites.py` و`watch_indexes.py` ويكتب `docs/INBOX.md`).

كل الأوامر من جذر المشروع `t3meem/`، والسكربتات في `.opencode/skills/t3meem-expand/scripts/`.

## خريطة العملية خطوة بخطوة

```mermaid
flowchart TD
    S1["1. نافذة مغلقة + مدخلات<br/>_data/window.json · authorities.json · sweep_log.json"] --> S2["2. تحديث كاش آربيتر<br/>harvest_arbiter.py --refresh"]
    S2 --> S3["3. فحص مواقع الجهات<br/>inspect_websites.py"]
    S3 --> S4["4. مراقبة الفهارس بلا تواريخ<br/>watch_indexes.py"]
    S4 --> S5["5. الفحوص اليدوية المؤرّخة<br/>sweep_log.json (web_search · authorities · cma_pdf_dates)"]
    S5 --> S6["6. إثبات التغطية<br/>coverage_audit.py → docs/COVERAGE.md"]
    S6 -->|"GAP / ORPHAN"| S7["7. المعالجة: أدرج السند أو استبعده بسبب مكتوب"]
    S7 --> S6
    S6 -->|"CLEAN"| S8["8. المراقبة المستمرة<br/>monitor.py → docs/INBOX.md"]
    S8 -->|"جديد / جهة متأخرة"| S9["9. فرز الوارد<br/>manual_items · dismissed · uqn_issues"]
    S9 --> S10["10. إعادة البناء وإعادة الاعتماد<br/>rebuild · jekyll · verify · تحديث خط الأساس"]
    S10 --> S8
    S8 -->|"لا جديد"| S11["11. النشر والالتزام<br/>commit + جدولة يومية"]
```

### جدول الخطوات (المدخل ← المخرج ← بوابة النجاح)

| # | المرحلة | الأمر / الإجراء | المدخلات | المخرجات | بوابة النجاح |
|---|---|---|---|---|---|
| 1 | تجهيز النافذة | `expand.py` أو تعديل `_data/window.json` | `since`, `until`, `collected` | نافذة مغلقة وتاريخ جمع | `since ≤ until` و`collected` تاريخ صالح |
| 2 | كاش آربيتر | `harvest_arbiter.py --refresh` | صفحات آربيتر | `/tmp/t3meem-harvest/items.jsonl` | الملف موجود (وإلا يظهر GAP «كاش آربيتر غير موجود») |
| 3 | فحص المواقع | `inspect_websites.py` | 96 جهة من `authorities.json` | `_data/inspection_state.json` + `docs/WEBSITE_INSPECTIONS.md` | خط أساس محدَّث، ولا مرشحات معلّقة غير معالجة؛ المواقع الفاشلة لها فحص يدوي مؤرّخ |
| 4 | فهارس بلا تواريخ | `watch_indexes.py` | فهارس رفوف لـ 5 جهات | `_data/watch_state.json` | `RESULT: 0 new title(s)` أو معالجة الجديد ثم `--update-baseline` |
| 5 | الفحوص اليدوية | تحديث `_data/sweep_log.json` | البحث العربي + الجهات الفاشلة + تواريخ CMA | سجلات بتاريخ `checked ≥ collected` | كل مصدر يدوي له سجل حديث أو فحص آلي ناجح حديث |
| 6 | سجل التغطية | `coverage_audit.py` | كل ما سبق + `_data/circulars.json` | `_data/coverage.json` · `coverage_summary.json` · `docs/COVERAGE.md` | `CLEAN` (0 فراغات، 0 أيتام) |
| 7 | معالجة الفراغات | أضف سندًا أو استبعادًا مكتوبًا | أسطر `GAP` / `ORPHAN` | أرشيف/سجل محدَّث | إعادة الخطوة 6 حتى `CLEAN` |
| 8 | المراقبة المستمرة | `monitor.py` | كاش آربيتر + الشبكة + الحالة | `docs/INBOX.md` + مخرجات `[NEW]` | رمز خروج `0` (لا جديد ولا جهات متأخرة) |
| 9 | فرز الوارد | `manual_items.json` / `sweep_log.dismissed` / `uqn_issues.json` | عناصر `INBOX.md` | سندات أو استبعادات مسجّلة | كل عنصر له قرار مكتوب |
| 10 | إعادة البناء والاعتماد | `rebuild.py` → `jekyll build -d _site` → `verify.py` → `inspect_websites.py --update-baseline` / `watch_indexes.py --update-baseline` | تغييرات الأرشيف والخط الأساس | أرشيف مُتحقَّق وخط أساس جديد | `verify.py` → `OK` ثم `monitor.py` → `0` |
| 11 | النشر والالتزام | تحديث الوثائق ثم `git commit` + cron/Actions | كل ما سبق | أرشيف منشور ومراقَب يوميًا | `./ci.sh` يطبع `t3meem CI: CLEAN` |

## 1) إثبات التغطية لنافذة مغلقة: سجل المرشحين (`coverage_audit.py`)

```sh
python3 .opencode/skills/t3meem-expand/scripts/coverage_audit.py
# خيارات: --repo PATH  --cache /tmp/t3meem-harvest  --no-network  --no-write  --json
```

- يفحص **كل مصدر قانوني** داخل النافذة، ويسرد كل مرشح ظاهر فيه، ويعطيه قرارًا واحدًا:
  `archived` (مع معرّف السند) أو `excluded` (مع السبب) — وأي مرشح بلا قرار = `GAP` يُفشل الفحص.
- يتحقق أيضًا من **orphans**: أي سند في الأرشيف لا يغطيه أي مصدر في السجل (يظهر ضمن `gaps` وضمن `orphans` معًا، وأي `orphan` يُفشل الفحص).
- يكتب ثلاثة مخرجات: `_data/coverage.json` (آلي)، `_data/coverage_summary.json` (ملخص للاستخدام البرمجي)، و`docs/COVERAGE.md` (تقرير مقروء).
- **رمز الخروج:** `0` فقط عندما `gaps=0` (وبالتالي `orphans=0`)؛ غير ذلك `1`.
- مع `--json` يُطبع ملخص JSON فقط على stdout (التحذيرات إلى stderr)، و`--no-write` يمنع كتابة الملفات.
- **المصادر الآلية:** آربيتر (الكاش)، ساما، الغذاء والدواء، ملفات `CircularNNN.pdf` لدى هيئة السوق (أحدث 15)،
  بيانات هيئة السوق الصحفية PR والأخبار NEWS، السياحة (MT)، الموانئ (Mawani)، SOCPA، أيام جمعة أم القرى (`uqn_issues.json`)،
  ولقطة بوادر (مقارنة عبر الجهات).
- **الفحوص البشرية المتبقية** (البحث العربي على الويب، تواريخ ملفات CMA) تُسجَّل بتاريخها في `_data/sweep_log.json`؛
  أي مصدر بلا سجل، أو بسجل أقدم من تاريخ الجمع `collected`، يُعدّ فراغًا.
- **`--no-network` ليس إثباتًا كاملًا:** يتخطى المصادر الشبكية (ساما/الغذاء/هيئة السوق/السياحة/الموانئ/SOCPA)
  ويُبقي آربيتر وبوادر وأم القرى والمصادر اليدوية والجهات اليدوية والأيتام؛ يُستخدم للتشخيص والعمل بلا شبكة فقط.

### الفحص الآلي لمواقع الجهات (`inspect_websites.py`)

كل جهة في `_data/authorities.json` (96 جهة) لها صفحة إدراج رسمية. `inspect_websites.py`:

```sh
python3 .opencode/skills/t3meem-expand/scripts/inspect_websites.py
python3 .opencode/skills/t3meem-expand/scripts/inspect_websites.py --only misa,mof   # جهات محددة
python3 .opencode/skills/t3meem-expand/scripts/inspect_websites.py --update-baseline  # اعتماد الخط الأساس بعد المعالجة
# خيارات إضافية: --force (تجاهل الكاش)  --follow 2  --timeout 20  --threads 12  --no-network  --json  --strict
```

- يجلب الصفحة الرسمية المدرجة بأسلوب متصفح (مع إعادة محاولة، وكشف حالة HTTP، وتجاوز شهادات ناقصة للقراءة العامة فقط)،
  ثم يتتبّع حتى **صفحتين داخليتين ذات صلة** (تعاميم / أنظمة ولوائح / قرارات وإعلانات / أخبار) إن وُجدت.
- يستخرج روابط التعاميم/البرقيات/الآليات/الضوابط (عربي وإنجليزي) ويقارنها بخط أساس محفوظ في
  `_data/inspection_state.json` (بصمات رابط+عنوان). الجديد غير المطابق لسند مؤرشف أو مستبعد مسجّل في
  `sweep_log.dismissed` يظهر كمرشح معلّق في `docs/INBOX.md`، ولا يُضاف للخط الأساس حتى تعالجه أو تعتمد الخط الأساس.
- التقرير التفصيلي: `docs/WEBSITE_INSPECTIONS.md` — حالة كل موقع، الصفحات المفحوصة، روابط التعاميم، المرشحات الجديدة،
  والمواقع الفاشلة (DNS / HTTP 403 / WAF / صفحة تحقق JS) مع سبب الفشل.
- **رمز الخروج:** `0` افتراضيًا حتى لو وُجدت مرشحات معلّقة أو مواقع فاشلة (لأن `monitor.py` هو من يقرر رمز الخروج)؛
  مع `--strict` يُخرج `1` عند وجود مرشحات معلّقة. `--no-network` لا يحدّث الحالة ولا التقرير ويعيد الملخص الحالي.
- **أثر الفحص على التغطية:** الجهة اليدوية تُعدّ مغطّاة إذا كان فحصها الآلي ناجحًا حديثًا (تاريخه ≥ `collected`)
  وبلا مرشحات جديدة، **أو** إذا وُجد فحص يدوي مؤرّخ في `sweep_log.authorities.<id>`.
  المواقع التي تفشل آليًا (حاليًا 5 جهات: `muhu`، `edaa`، `gae`، `srca`، `sgs`) تبقى بحاجة إلى فحص يدوي مؤرّخ.
- **حدود الضمان:** الفحص يقارن ما يظهر في HTML/الروابط الساكنة للصفحة والصفحات المستكشفة؛ التطبيقات التي لا تعرض
  محتواها إلا بجافاسكربت قد لا تُظهر روابط جديدة آليًا، ولذلك تظهر حالة الفشل/التحقق في التقرير وتُستكمل يدويًا.

**سجل الجهات:** `_data/authorities.json` يسرد 96 جهة (7 آلية + 2 مجمّع + 87 يدوية/موقع رسمي). أي جهة يدوية بلا سجل
فحص يدوي حديث وبلا فحص آلي ناجح حديث تُظهر `GAP` باسمها. لا يثبت التقرير وجود جهة تنشر تعاميمها دون فهرس
ولم تُذكر في السجل؛ لذلك يبقى البحث العربي على الويب فحصًا يدويًا مسجّلًا في `sweep_log.web_search`.

## 2) المراقبة المستمرة: `monitor.py`

```sh
# يفحص من اليوم التالي لتاريخ آخر جمع (window.until) حتى اليوم
python3 .opencode/skills/t3meem-expand/scripts/monitor.py

# أو نطاقًا محددًا
python3 .opencode/skills/t3meem-expand/scripts/monitor.py --since 2026-12-01 --until 2026-12-21

# تخطي فحص المواقع مؤقتًا (عمل بلا شبكة)
python3 .opencode/skills/t3meem-expand/scripts/monitor.py --skip-inspect
python3 .opencode/skills/t3meem-expand/scripts/monitor.py --no-network
# خيارات: --repo PATH  --cache /tmp/t3meem-harvest  --inspect-threads 12  --json
# --skip-inspect يتخطى إعادة فحص المواقع ويقرأ المرشحات المسجّلة، --skip-watch يتخطى فهارس رفوف (يستخدمهما ci.sh لمنع التكرار)
```

- **لا يعدّل الأرشيف**؛ يكتب `docs/INBOX.md` ويطبع `[NEW]` لكل مرشح جديد مع الرابط والخطوة التالية.
- **رمز الخروج:** `0` لا جديد ولا جهات متأخرة، `1` توجد مرشحات معلّقة أو جهات تحتاج فحصًا يدويًا مؤرّخًا.
- مع `--json` يُطبع JSON فقط على stdout (يتضمن `new` و`manual_to_recheck` و`website_summary`)، والتحذيرات إلى stderr.
- يشغّل تلقائيًا:
  - `inspect_websites.py` لفحص مواقع **جميع الجهات المسجّلة** (مع كاش HTTP قصير)؛
  - `watch_indexes.py` لمقارنة فهارس رفوف بلا تواريخ (`_data/watch_state.json`).
- يفحص أيضًا: كاش آربيتر (شغّل `harvest_arbiter.py --refresh` قبله)، ساما، الغذاء والدواء، أي ملف `CircularNNN.pdf`
  جديد غير مؤرشف وغير مُسجَّل في `sweep_log`، بطاقات PR/NEWS التعميمية لدى هيئة السوق، قائمة هيئة التأمين المباشرة،
  واجهة الموانئ، صفحة السياحة، الخلاصات الرسمية (`feeds.json`)، وأيام جمعة أم القرى غير المراجعة.
- مع `--no-network` يتخطى فحص المواقع والفهارس والمصادر الشبكية، لكنه يبقى يفحص كاش آربيتر وأيام الجمعة والجهات المتأخرة.
- لا يفحص آليًا: **البحث العربي على الويب** (`sweep_log.web_search` يبقى يدويًا).

### مراقبة الفهارس التي بلا تواريخ (`watch_indexes.py`)

بعض الجهات تُفهرس تعاميمها بالعنوان فقط دون تواريخ (مجمّع **رفوف** لساما وهيئة التأمين والعدل والبلديات والإسكان والموارد البشرية).
يرصدها `watch_indexes.py` بمقارنة **خط أساس** محفوظ في `_data/watch_state.json`:

```sh
python3 .opencode/skills/t3meem-expand/scripts/watch_indexes.py                  # يعرض العناوين الجديدة منذ خط الأساس
python3 .opencode/skills/t3meem-expand/scripts/watch_indexes.py --update-baseline # بعد معالجة التنبيهات: اعتماد القائمة الحالية خط أساس
python3 .opencode/skills/t3meem-expand/scripts/watch_indexes.py --json
```

- **رمز الخروج:** `1` عند وجود عناوين جديدة، `0` عند نظافة القائمة (أو بعد `--update-baseline`).
- أول تشغيل لمصدر ما يُنشئ خط الأساس فقط بلا تنبيهات للقديم. العنوان الجديد لا يُضاف للخط الأساس حتى تعالجه أو تعتمد الخط الأساس.
- حماية من تغيّر شكل الفهرس: إذا ظهر أكثر من 200 عنوان جديد دفعة واحدة يُعاد ضبط خط الأساس مع ملاحظة بدل إغراق الوارد.
- مع `--json` يُطبع `{"news": [...], "notes": [...]}` فقط.

## 3) دورة المعالجة عند وصول جديد

1. افتح `docs/INBOX.md` (أو مخرجات `[NEW]` / `docs/WEBSITE_INSPECTIONS.md`).
2. لكل عنصر: نزّل الأصل إلى `assets/pdf/` أو `assets/html/`، وأضف سجلًا في `_data/manual_items.json`
   (أو نفّذ أمر آربيتر المقترح). إن كان العنصر ليس تعميمًا فسجّله في `sweep_log.dismissed` مع السبب.
3. لعدد أم القرى الجديد: `uqn_issue.py YYYY-MM-DD` (ينزّل العدد ويجهّز صور الصفحات المرشحة). ولأي PDF آخر:
   `render_pdf.py` ثم اقرأ الصورة:
   ```sh
   uv run --with pypdfium2 --with pillow --with pypdf \
     python .opencode/skills/t3meem-expand/scripts/render_pdf.py assets/pdf/uqn-issue-YYYY-MM-DD.pdf hot --pair --top 0.8
   ```
4. أعد: `rebuild.py` ← `jekyll build -d _site` ← `verify.py` ← `audit_gaps.py` ← `inspect_websites.py` ← `coverage_audit.py`.
5. بعد معالجة التنبيهات: `watch_indexes.py --update-baseline` و/أو `inspect_websites.py --update-baseline` حسب المصدر.
6. إذا وصلت لبداية شهر/أسبوع جديد، وسّع النافذة: عدّل `_data/window.json` أو أعد `expand.py --since ... --until ...`.
7. أعد `./ci.sh` حتى يطبع `t3meem CI: CLEAN`، ثم `git add -A && git commit`.

## 4) الأتمتة والجدولة

المصدر المعتمد للجدولة هو [`how-to-automate.md`](how-to-automate.md) مع `ops/cron.example` و`.github/workflows/t3meem.yml`:
كل يوم 03:00 UTC (06:00 الرياض) يُحدَّث كاش آربيتر ثم تُشغَّل البوابة الكاملة `./ci.sh` (اختبارات ذاتية + تحقق + فحص مواقع + تغطية + مراقب)
داخل `flock` لمنع التداخل، مع حفظ السجل والتقارير. المتغيرات المفيدة: `T3MEEM_INSPECT=0` (تخطي فحص المواقع في CI)،
`T3MEEM_WATCH=0` (تخطي مراقب رفوف)، `T3MEEM_HTTP_TTL` (مدة كاش الشبكة بالثواني، افتراضي 900).

## 5) تعريف الإنجاز (Definition of done)

- [ ] كاش آربيتر محدَّث (`harvest_arbiter.py --refresh`) وموجود في `/tmp/t3meem-harvest/items.jsonl`.
- [ ] `inspect_websites.py` أنتج `_data/inspection_state.json` و`docs/WEBSITE_INSPECTIONS.md` بلا مرشحات معلّقة غير معالجة؛ المواقع الفاشلة لها فحص يدوي مؤرّخ.
- [ ] `watch_indexes.py` بلا عناوين جديدة (أو عولجت ثم اعتمد الخط الأساس بـ `--update-baseline`).
- [ ] الفحوص اليدوية في `_data/sweep_log.json` بتاريخ `checked ≥ collected`.
- [ ] `coverage_audit.py` يطبع `CLEAN` ويكتب `docs/COVERAGE.md` (0 فراغات، 0 أيتام).
- [ ] `monitor.py` يخرج بـ `0` و`docs/INBOX.md` بلا تعاميم جديدة معلّقة ولا جهات متأخرة.
- [ ] `./ci.sh` يطبع `t3meem CI: CLEAN`، ثم `git commit`.

## 6) استكشاف الأخطاء

| العَرَض | السبب / الحل |
|---|---|
| `GAP: (كاش آربيتر غير موجود)` | شغّل `harvest_arbiter.py --refresh` ثم أعد `coverage_audit.py` / `monitor.py` |
| `monitor.py` يخرج بـ 1 بلا `[NEW]` | توجد جهات في `MANUAL AUTHORITIES TO RE-CHECK`؛ سجّل فحصًا يدويًا مؤرّخًا في `sweep_log.authorities.<id>` أو أصلح رابط الإدراج/الفحص الآلي |
| موقع في `WEBSITE_INSPECTIONS.md` بحالة فشل | صحّح رابط الإدراج في `authorities.json` إن انتقل الموقع، أو سجّل بديلًا يدويًا مؤرّخًا للمواقع المحجوبة (WAF/JS/DNS) |
| مرشح موقع معلّق لا يختفي | إما أدرجه في `manual_items.json` أو استبعد عنوانه في `sweep_log.dismissed`؛ ثم `inspect_websites.py --update-baseline` |
| مرشح في `INBOX.md` من خلاصة RSS بلا رابط | أُصلح في `monitor.py`: أصبح يقرأ سطر `url:` التالي لسطر `[GAP]` |
| `watch_indexes.py` يغرق بعناوين قديمة | خط الأساس مفقود أو تغيّر شكل الفهرس؛ يعيد الضبط تلقائيًا عند >200 جديد، وإلا راجع ثم `--update-baseline` |
| بطاقة PR/NEWS لدى هيئة السوق تظهر `GAP` «غير مصنفة» | اقرأها؛ إن كانت تعميمًا أدرجها، وإن كانت قرارًا فرديًا أضف نمطها إلى `NON_CIRCULAR` في `common.py` |
| `GAP` لملف CMA جديد | `CircularNNN.pdf` بلا تاريخ: حوّل الصفحة الأولى إلى PNG، اقرأ التاريخ؛ إن كان داخل النافذة أرشفه وإلا سجّله في `sweep_log.cma_pdf_dates.checked_files` |
| `coverage_audit.py --no-network` يظهر فراغات | متوقع: الوضع بلا شبكة يتخطى المصادر الشبكية؛ استخدم الوضع الكامل لإثبات التغطية |
| `--json` لا يُحلَّل كـ JSON | تأكد من استخدام النسخ الحالية؛ المخارج الآن JSON خالص على stdout والتحذيرات إلى stderr |

## 7) الطريق نحو الثقة الكاملة

- **الآن:** سجل مرشحين لكل المصادر القابلة للحصر + مراقب يومي + **فحص آلي لمواقع جميع الجهات** مع خط أساس
  وكشف الجديد + بديل يدوي مؤرّخ للمواقع المحجوبة + مخارج JSON نظيفة + اختبارات ذاتية تغطي دورة الخط الأساس والفرز والتصنيف.
- **المتبقي:** البحث العربي على الويب (يدوي)، والمواقع الخمسة المحجوبة آليًا (Cloudflare/Akamai/WAF/DNS)،
  وتوسيع كاشفات الصفحات المبنية بجافاسكربت عبر واجهات API إن وُجدت.
- **المبدأ الثابت:** لا يُدرج سند ولا يُستبعد إلا بقرار مكتوب؛ المرشح الجديد يظهر دائمًا في `INBOX.md` قبل أن يُنسى.
