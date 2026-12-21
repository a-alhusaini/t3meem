# كيف تضيف تعميمًا واحدًا (أو تصحّح سندًا)

## 1. نزّل الأصل

- **PDF** → `assets/pdf/<id>.pdf` (اسم kebab-case قصير، مثل `cma-2613524` أو `uqn-44896`).
- **صفحة مصدر** (عندما لا يوجد PDF) → احفظ HTML في `assets/html/<id>.html`.
- إن كان السند داخل عدد من أم القرى، احفظ العدد كاملًا باسم `assets/pdf/uqn-issue-YYYY-MM-DD.pdf`
  وأشر إلى الصفحة/العدد في `note`.

## 2. أضف السجل إلى `_data/manual_items.json`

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

قواعد:
- `id` فريد (kebab-case) وهو أيضًا معرّف البطاقة في الصفحة (`#item-<id>`).
- `greg` تاريخ النشر الميلادي (YYYY-MM-DD) — عليه تُبنى النافذة الزمنية وترتيب الأشهر.
- `hijri` اختياري.
- `pdf` و `html` و `source` جميعها اختيارية لكن يجب توفر أصل محلي واحد على الأقل.
- `kind` وصف صادق للأداة: «تعميم»، «برقية تعميمية»، «أمر ملكي تعميمي»، «آليات تنفيذية (قرار وزاري)»، «إعلان هيئة…».
- **لا تُدرج**: قرار حظر استيراد، لائحة/نظام، خبر أو خدمة لا تغيّر حكمًا.

## 3. أعد البناء والتحقق

```sh
python3 .opencode/skills/t3meem-expand/scripts/rebuild.py
jekyll build -d _site
python3 .opencode/skills/t3meem-expand/scripts/verify.py
```

`verify.py` سيفشل إن كان الملف المحلي مفقودًا أو خارج النافذة أو إن كانت `assets/data/circulars.json` غير متزامنة.

## 4. للتصحيح

- عدّل الحقل مباشرة في `manual_items.json` (أو `arbiter_items.json` لبنود آربيتر — لكن `update_arbiter_data.py`
  يحفظ `note` فقط من السجل القديم، فعدّل `arbiter_items.json` أو أعد التشغيل ثم أضف `note`).
- لتغيير صورة/ملف: استبدل الملف في `assets/…` بنفس الاسم ثم أعد البناء.

## ملاحظة لأعداد أم القرى

بعد إضافة تعميم من عدد أم القرى، سجّل العدد في `_data/uqn_issues.json` (أضف `date`، `issue`، `pdf` إن حفظت العدد،
`reviewed`، و`found` بمعرّفات السندات التي وجدتها). هذا يمنع `audit_gaps.py` من اعتبار ذلك الجمعة غير مُعالج لاحقًا.
