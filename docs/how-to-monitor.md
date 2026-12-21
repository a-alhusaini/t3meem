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
  بيانات هيئة السوق الصحفية PR والأخبار NEWS (كل بطاقات النافذة تُصنَّف)، أيام جمعة أم القرى (سجل `uqn_issues.json`).
- الفحوص البشرية (زاتكا، الغرف، البحث العربي، تواريخ ملفات CMA) تُسجَّل بتاريخها في `_data/sweep_log.json`؛
  أي مصدر يدوي بلا سجل، أو بسجل أقدم من تاريخ الجمع `collected`، يُعدّ فراغًا.

**حدود الضمان:** يثبت التقرير تسوية كل مرشح ظاهر في القوائم المذكورة. لا يثبت وجود جهة تنشر تعاميمها
دون فهرس قابل للحصر ولم تُذكر في `sweep_log.json`. لذلك السجل اليدوي جزء من الإثبات لا اختياري.

## 2) المراقبة المستمرة: `monitor.py`

```sh
# يفحص من اليوم التالي لتاريخ آخر جمع (window.until) حتى اليوم
python3 .opencode/skills/t3meem-expand/scripts/monitor.py

# أو نطاقًا محددًا
python3 .opencode/skills/t3meem-expand/scripts/monitor.py --since 2026-12-01 --until 2026-12-21
```

- **لا يعدّل الأرشيف**؛ يكتب فقط `docs/INBOX.md` ويطبع `[NEW]` لكل مرشح جديد مع الرابط والخطوة التالية.
- رمز الخروج: `0` لا جديد، `1` توجد مرشحات معلّقة.
- يراقب: كاش آربيتر (شغّل `harvest_arbiter.py --refresh` قبله)، ساما، الغذاء والدواء، أي ملف `CircularNNN.pdf`
  جديد غير مؤرشف وغير مُسجَّل في `sweep_log`، بطاقات PR/NEWS التعميمية لدى هيئة السوق، وأيام جمعة أم القرى غير المراجعة.
- لا يراقب آليًا: زاتكا، الغرف، البحث العربي (راجع `SWEEP.md`).

### جدولة (مثال cron)

```cron
# كل يوم 6 صباحًا: حدّث كتالوج آربيتر ثم شغّل المراقب
0 6 * * * cd /path/to/t3meem && python3 .opencode/skills/t3meem-expand/scripts/harvest_arbiter.py --refresh >/dev/null && python3 .opencode/skills/t3meem-expand/scripts/monitor.py --cache /tmp/t3meem-harvest
```

(استخدم `--cache` نفسه في كل تشغيل حتى لا يُعاد تنزيل الصفحات.)

## 3) دورة المعالجة عند وصول جديد

1. افتح `docs/INBOX.md` (أو مخرجات `[NEW]`).
2. لكل عنصر: نزّل الأصل إلى `assets/pdf/` أو `assets/html/`، وأضف سجلًا في `_data/manual_items.json`
   (أو نفّذ أمر آربيتر المقترح).
3. للصور/التواريخ داخل PDF: `render_pdf.py` ثم اقرأ الصورة:
   ```sh
   uv run --with pypdfium2 --with pillow --with pypdf \
     python .opencode/skills/t3meem-expand/scripts/render_pdf.py assets/pdf/uqn-issue-YYYY-MM-DD.pdf hot --pair --top 0.8
   ```
4. أعد: `rebuild.py` ← `jekyll build -d _site` ← `verify.py` ← `audit_gaps.py` ← `coverage_audit.py`.
5. إذا وصلت لبداية شهر/أسبوع جديد، وسّع النافذة: عدّل `_data/window.json` أو أعد `expand.py --since ... --until ...`.

## 4) الطريق نحو الثقة الكاملة (الهدف النهائي)

- **الآن:** سجل مرشحين لكل المصادر القابلة للحصر + مراقب يومي + سجل فحوص بشرية مؤرّخ.
- **التوسعة القادمة:** إضافة مصادر آلية جديدة (زاتكا، الغرف) إلى `coverage_audit.py`/`monitor.py` عبر
  `_data/sweep_log.json` أو parsers، وربط `monitor.py` بجدولة (cron/CI) مع إشعار عند رمز الخروج 1.
- **المبدأ الثابت:** لا يُدرج سند ولا يُستبعد إلا بقرار مكتوب؛ المرشح الجديد يظهر دائمًا في `INBOX.md` قبل أن يُنسى.
