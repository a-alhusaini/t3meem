# كيف توسّع الأرشيف لنافذة زمنية جديدة

الهدف: إضافة كل سند (تعميم/برقية تعميمية/آليات تنفيذية/إعلان توجيهي) صدر أو نُشر خلال نافذة جديدة،
مع حفظ أصله الرسمي. المهارة: `.opencode/skills/t3meem-expand/SKILL.md` (تستدعيها بـ `@t3meem-expand` من داخل مجلد المشروع).

## 0. جهّز النافذة

عدّل `_data/window.json`:

```json
{
 "since": "2026-09-21",
 "until": "2026-12-21",
 "recent_start": "2026-12-08",
 "label_ar": "آخر 3 أشهر: 21 سبتمبر – 21 ديسمبر 2026 …",
 "recent_label_ar": "آخر أسبوعين",
 "collected": "2026-12-21"
}
```

`greg` هو **تاريخ النشر** الميلادي. السندات التي `greg >= recent_start` تحصل على شارة «آخر أسبوعين».

## 1. احصد كتالوج آربيتر (الأغنى)

```sh
python3 .opencode/skills/t3meem-expand/scripts/harvest_arbiter.py --since 2026-09-21 --until 2026-12-21
```

- ينزّل صفحات `law.arbiter.sa/circulars?page=N` إلى `/tmp/t3meem-harvest` (195 صفحة، 5,800+ بندًا).
- يقبل فقط `kind == "تعميم"` داخل النافذة. **إن كان الكاش قديمًا لا تحذفه** — يمكن تحديثه بـ `--refresh`.
- تحقق من العدد المطبوع `in-window تعميم`.

## 2. نزّل الأصول الرسمية لبنود آربيتر

```sh
python3 .opencode/skills/t3meem-expand/scripts/sync_originals.py --since 2026-09-21 --until 2026-12-21
python3 .opencode/skills/t3meem-expand/scripts/update_arbiter_data.py
```

- يحفظ صفحة المصدر في `assets/html/<slug>.html` ويحمّل ملف الجهة الرسمي إلى `assets/pdf|img/`.
- إن ظهر `NO-FILE` راجع قسم «إصلاحات لكل جهة» في `sources-playbook.md` (SFDA يحتاج Referer، SOCPA، تقرير وزارة العدل، …).
- بعد التصحيح أعد `update_arbiter_data.py` (يقرأ `originals.json` من الكاش).

## 3. امسح المصادر التي لا يغطيها آربيتر أو المتأخر عنها

> آربيتر توقف عند 18 نوفمبر 2026 في آخر حصاد؛ لذلك كل ما بعد ذلك جاء من الجهات والجريدة مباشرة.
> التفاصيل الكاملة في `.opencode/skills/t3meem-expand/references/sources-playbook.md`.

1. **جريدة أم القرى** — لكل جمعة في النافذة:
   `https://portal.uqn.gov.sa/digital?date=YYYY-MM-DD` → استخرج `pdf-download/<id>` → نزّل العدد كاملًا
   من `https://www.uqn.gov.sa/pdf-download/<id>`.
   **لا تعتمد على استخراج النص العربي** (يتشوش في الأعمدة). حوّل الصفحات المرشحة إلى صور:
   ```sh
   uv run --with pypdfium2 --with pillow python - <<'PY'
   import pypdfium2 as pdfium
   pdf = pdfium.PdfDocument('assets/pdf/uqn-issue-2026-12-04.pdf')
   pdf[7].render(scale=1.6).to_pil().save('/tmp/page8.png')   # ثم افتح الصورة
   PY
   ```
   ابحث عن: تعميم، برقية تعميمية، أمر ملكي تعميمي، آليات، إعلانات الجهات.
2. **هيئة السوق المالية** — `cma.gov.sa/RulesRegulations/circulars/Pages/default.aspx` (ملفات `Circular1xx.pdf`)
   + `MediaCenter/PR` و `MediaCenter/NEWS`.
3. **الغذاء والدواء** — `sfda.gov.sa/ar/circulars` (خذ «تعميم» فقط، اترك «قرار» حظر الاستيراد).
4. **البنك المركزي** — `rulebook.sama.gov.sa/ar/تعاميم-البنك-المركزي`.
5. **زاتكا** — `zatca.gov.sa/ar/MediaCenter/News` و `Elan` (الإعلانات التوجيهية فقط).
6. **الغرف** (الشرقية `chamber.org.sa`، أبها `abhacci.org.sa/Circulars`) للبرقيات الوزارية المنقولة.
7. **بحث عربي**: `"تعميم" + الجهة + نوفمبر 2026 OR ديسمبر 2026`. احذر النتائج غير السعودية
   (مثل «هيئة تنظيم النقل البري» الأردنية).

أضف كل لقطة جديدة إلى `_data/manual_items.json` (انسخ سجلًا موجودًا؛ التفاصيل في `how-to-add-one-circular.md`).

## 4. أعد البناء وتحقق

```sh
python3 .opencode/skills/t3meem-expand/scripts/rebuild.py
jekyll build -d _site
python3 .opencode/skills/t3meem-expand/scripts/verify.py     # يجب أن يطبع OK
```

ثم أعد تشغيل الخادم إن كان يعمل (لأنه يشتغل بـ `--no-watch`):

```sh
pkill -f "[j]ekyll serve"; jekyll serve -H 0.0.0.0 -P 4000 --no-watch &
```

## 5. حدّث الوثائق

- جدول الجهات والأعداد في `README.md`.
- أي مزلق جديد اكتشفته → أضفه إلى `SKILL.md` و `sources-playbook.md`.
