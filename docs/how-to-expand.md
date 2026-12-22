# كيف توسّع الأرشيف لنافذة زمنية جديدة

الهدف: إضافة كل تعميم/برقية تعميمية/آليات تنفيذية/إعلان توجيهي صدر أو نُشر خلال نافذة جديدة مع حفظ أصله.
المهارة: `.opencode/skills/t3meem-expand/SKILL.md`. كل الأوامر من جذر المشروع `t3meem/`.

## الطريقة السريعة (أمر واحد)

```sh
python3 .opencode/skills/t3meem-expand/scripts/expand.py --since 2026-12-08 --until 2026-12-21
```

- يحدّث `_data/window.json` تلقائيًا (`recent_start` = `until − 13 يومًا` إن لم تحدده بـ `--recent-start`).
- يحصد كتالوج آربيتر، ينزّل الأصول، يدمج، يعيد البناء، يبني `_site`، يشغّل `verify.py` ثم `audit_gaps.py` ثم `coverage_audit.py` (سجل التغطية).
- يكتب قائمة المتابعة `/tmp/t3meem-harvest/SWEEP.md` (أيام الجمعة، روابط الجهات، عبارات البحث، وما هو مُدرج أصلًا).
- آمن للتكرار؛ استخدم `--refresh` لتحديث كاش آربيتر، و`--skip-harvest` للاعتماد على الكاش.
- الخيارات: `--recent-start`، `--collected`، `--label`، `--cache`، `--no-build`، `--no-audit`.

## ثم: أكمل الحصاد اليدوي

1. شغّل المدقّق:
   ```sh
   python3 .opencode/skills/t3meem-expand/scripts/audit_gaps.py
   ```
   يفحص تلقائيًا: كاش آربيتر، البنك المركزي، الغذاء والدواء، ملفات هيئة السوق المالية (Circular*.pdf) وصفحاتها الصحفية، وأعداد أم القرى (أيام الجمعة). كل سطر `[GAP]` يذكر الجهة والتاريخ والرابط والخطوة التالية.
2. شغّل الفحص الآلي لمواقع كل الجهات:
   ```sh
   python3 .opencode/skills/t3meem-expand/scripts/inspect_websites.py
   ```
   يرصد الروابط التعميمية الجديدة ويطبع المرشحات الفاشلة؛ المواقع التي يتعذّر فحصها آليًا (DNS/HTTP 403/WAF)
   تظهر في `docs/WEBSITE_INSPECTIONS.md` وتحتاج فحصًا يدويًا مؤرّخًا. راجع `docs/INBOX.md`.
3. امسح ما لا يفحصه المدقّق أو الفحص الآلي: **البحث العربي على الويب** لكل شهر (وتأكّد من أي جهة فشل فحصها الآلي).
4. لكل جمعة في النافذة: `python3 .opencode/skills/t3meem-expand/scripts/uqn_issue.py YYYY-MM-DD` ينزّل العدد ويحوّل الصفحات المرشحة إلى صور PNG (`/tmp/t3meem-png/uqn-<date>/`) — اقرأ الصور بنفسك (لا تعتمد على النص المستخرج)، ثم سجّل النتيجة في `_data/uqn_issues.json`.
5. أضف ما تجده إلى `_data/manual_items.json` (انسخ سجلًا موجودًا؛ انظر `how-to-add-one-circular.md`).
6. سجّل الفحوص البشرية في `_data/sweep_log.json` (البحث العربي، الجهات التي فشل فحصها الآلي، وتواريخ ملفات CMA غير المؤرشفة
   ضمن `cma_pdf_dates.checked_files`) بتاريخ الفحص `checked`. سجل قديم/ناقص بلا فحص آلي ناجح = فراغ في سجل التغطية.
7. أعد التحقق وأثبت التغطية:
   ```sh
   python3 .opencode/skills/t3meem-expand/scripts/rebuild.py
   jekyll build -d _site
   python3 .opencode/skills/t3meem-expand/scripts/verify.py
   python3 .opencode/skills/t3meem-expand/scripts/audit_gaps.py
   python3 .opencode/skills/t3meem-expand/scripts/inspect_websites.py
   python3 .opencode/skills/t3meem-expand/scripts/coverage_audit.py
   ```
   النجاح: `verify.py` يطبع `OK`، و`audit_gaps.py` يطبع `RESULT: 0 gap(s)`، و`inspect_websites.py` يحدّث تقريره
   بلا مرشحات معلّقة غير معالجة، و`coverage_audit.py` يطبع `CLEAN` ويكتب `docs/COVERAGE.md`. أي `[GAP]` في سجل
   التغطية = مرشح بلا قرار (أدرجه أو استبعده بسبب مكتوب).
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

## ما يُدرج وما يُستبعد

- **يُدرج**: تعميم، برقية تعميمية، أمر ملكي تعميمي (موسوم)، آليات/ضوابط تنفيذية، توجيهات، إعلان توجيهي للجهات الحكومية أو إعلان تطبيق قاعدة.
- **يُستبعد**: الأنظمة واللوائح، المراسيم الملكية العادية، قرارات حظر الاستيراد وقوائم الدول المحظورة (الغذاء والدواء)، الأخبار والخدمات، تعاميم المساهمين ومستندات العرض الخاصة بشركة بعينها، وأي تعميم غير سعودي.
- **المعيار**: هل يغيّر/يوضّح/يوحّد تطبيق حكم قائم على الجهات المنظَّمة أو الحكومة عمومًا دون أن يكون نظامًا في ذاته؟

التفاصيل الكاملة للمصادر والمزالق: `.opencode/skills/t3meem-expand/references/sources-playbook.md`.
