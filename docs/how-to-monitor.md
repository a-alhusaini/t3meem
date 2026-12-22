# التغطية والمراقبة المستمرة — كيف نضمن ألّا يفوتنا تعميم

## 1) إثبات التغطية لنافذة مغلقة: سجل المرشحين (Coverage Ledger)

```sh
python3 .opencode/skills/t3meem-expand/scripts/coverage_audit.py
```

- يفحص **كل مصدر قانوني** داخل النافذة، ويسرد كل مرشح ظاهر فيه، ويعطيه قرارًا واحدًا:
  `archived` (مع معرّف السند) أو `excluded` (مع السبب) — وأي مرشح بلا قرار = `GAP` يُفشل الفحص.
- يتحقق أيضًا من **orphans**: أي سند في الأرشيف لا يغطيه أي مصدر في السجل.
- يكتب `_data/coverage.json` (آلي) و`docs/COVERAGE.md` (تقرير مقروء).
- المصادر الآلية: آربيتر (كاش)، ساما، الغذاء والدواء، ملفات `CircularNNN.pdf` لدى هيئة السوق (أحدث 15)،
  بيانات هيئة السوق الصحفية PR والأخبار NEWS، السياحة، الموانئ، SOCPA، أيام جمعة أم القرى (`uqn_issues.json`)،
  ولقطة بوادر (مقارنة).
- الفحوص البشرية المتبقية (البحث العربي على الويب، تواريخ ملفات CMA) تُسجَّل بتاريخها في `_data/sweep_log.json`؛
  أي مصدر بلا سجل، أو بسجل أقدم من تاريخ الجمع `collected`، يُعدّ فراغًا.

### الفحص الآلي لمواقع الجهات (`inspect_websites.py`)

كل جهة في `_data/authorities.json` (96 جهة) لها صفحة إدراج رسمية. `inspect_websites.py`:

```sh
python3 .opencode/skills/t3meem-expand/scripts/inspect_websites.py
python3 .opencode/skills/t3meem-expand/scripts/inspect_websites.py --only misa,mof   # جهات محددة
python3 .opencode/skills/t3meem-expand/scripts/inspect_websites.py --update-baseline  # اعتماد الخط الأساس بعد المعالجة
```

- يجلب الصفحة الرسمية المدرجة بأسلوب متصفح (مع إعادة محاولة، وكشف حالة HTTP، وتجاوز شهادات ناقصة للقراءة العامة فقط)،
  ثم يتتبّع حتى **صفحتين داخليتين ذات صلة** (تعاميم / أنظمة ولوائح / قرارات وإعلانات / أخبار) إن وُجدت.
- يستخرج روابط التعاميم/البرقيات/الآليات/الضوابط (عربي وإنجليزي) ويقارنها بخط أساس محفوظ في
  `_data/inspection_state.json` (بصمات رابط+عنوان). الجديد غير المطابق لسند مؤرشف أو مستبعد مسجّل في
  `sweep_log.dismissed` يظهر كمرشح معلّق في `docs/INBOX.md`، ولا يُضاف للخط الأساس حتى تعالجه أو تعتمد الخط الأساس.
- التقرير التفصيلي: `docs/WEBSITE_INSPECTIONS.md` — حالة كل موقع، الصفحات المفحوصة، روابط التعاميم، المرشحات الجديدة،
  والمواقع الفاشلة (DNS / HTTP 403 / WAF / صفحة تحقق JS) مع سبب الفشل.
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
```

- **لا يعدّل الأرشيف**؛ يكتب `docs/INBOX.md` ويطبع `[NEW]` لكل مرشح جديد مع الرابط والخطوة التالية.
- رمز الخروج: `0` لا جديد ولا جهات متأخرة، `1` توجد مرشحات معلّقة أو جهات تحتاج فحصًا يدويًا.
- يشغّل تلقائيًا:
  - `inspect_websites.py` لفحص مواقع **جميع الجهات المسجّلة** (مع كاش HTTP قصير)؛
  - `watch_indexes.py` لمقارنة فهارس رفوف بلا تواريخ (`_data/watch_state.json`).
- يفحص أيضًا: كاش آربيتر (شغّل `harvest_arbiter.py --refresh` قبله)، ساما، الغذاء والدواء، أي ملف `CircularNNN.pdf`
  جديد غير مؤرشف وغير مُسجَّل في `sweep_log`، بطاقات PR/NEWS التعميمية لدى هيئة السوق، قائمة هيئة التأمين المباشرة،
  واجهة الموانئ، صفحة السياحة، الخلاصات الرسمية (`feeds.json`)، وأيام جمعة أم القرى غير المراجعة.
- لا يفحص آليًا: **البحث العربي على الويب** (`sweep_log.web_search` يبقى يدويًا).

### مراقبة الفهارس التي بلا تواريخ (`watch_indexes.py`)

بعض الجهات تُفهرس تعاميمها بالعنوان فقط دون تواريخ (مجمّع **رفوف** لساما وهيئة التأمين والعدل والبلديات والإسكان والموارد البشرية).
يرصدها `watch_indexes.py` بمقارنة **خط أساس** محفوظ في `_data/watch_state.json`:

```sh
python3 .opencode/skills/t3meem-expand/scripts/watch_indexes.py                  # يعرض العناوين الجديدة منذ خط الأساس
python3 .opencode/skills/t3meem-expand/scripts/watch_indexes.py --update-baseline # بعد معالجة التنبيهات: اعتماد القائمة الحالية خط أساس
```

### جدولة (مثال cron)

```cron
# كل يوم 6 صباحًا: حدّث كتالوج آربيتر ثم شغّل المراقب (يشمل فحص المواقع)
0 6 * * * cd /path/to/t3meem && python3 .opencode/skills/t3meem-expand/scripts/harvest_arbiter.py --refresh >/dev/null && python3 .opencode/skills/t3meem-expand/scripts/monitor.py --cache /tmp/t3meem-harvest
```

أو شغّل البوابة الكاملة `./ci.sh` (اختبارات ذاتية + تحقق + فحص مواقع + تغطية + مراقب).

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

## 4) الطريق نحو الثقة الكاملة

- **الآن:** سجل مرشحين لكل المصادر القابلة للحصر + مراقب يومي + **فحص آلي لمواقع جميع الجهات** مع خط أساس
  وكشف الجديد + بديل يدوي مؤرّخ للمواقع المحجوبة.
- **المتبقي:** البحث العربي على الويب (يدوي)، والمواقع الخمسة المحجوبة آليًا (Cloudflare/Akamai/WAF/DNS)،
  وتوسيع كاشفات الصفحات المبنية بجافاسكربت عبر واجهات API إن وُجدت.
- **المبدأ الثابت:** لا يُدرج سند ولا يُستبعد إلا بقرار مكتوب؛ المرشح الجديد يظهر دائمًا في `INBOX.md` قبل أن يُنسى.
