# الأتمتة — تشغيل t3meem دوريًا

## أمر واحد

```sh
./ci.sh                 # compile + selftest + rebuild + jekyll build + verify + audit_gaps + inspect_websites + coverage_audit + watch_indexes + monitor
./ci.sh --since 2026-12-01 --until 2026-12-21   # تمرير نطاق مخصص إلى monitor.py
```

- رمز الخروج `0` = كل الفحوص نظيفة ولا جديد؛ `1` = فشل فحص أو توجد مرشحات جديدة في `docs/INBOX.md`.
- رموز الخروج الفرعية: `coverage_audit.py` = `1` عند أي GAP/ORPHAN، `watch_indexes.py` = `1` عند عناوين رفوف جديدة،
  `monitor.py` = `1` عند مرشحات معلّقة أو جهات يدوية متأخرة، و`inspect_websites.py` = `0` افتراضيًا (`1` مع `--strict` عند مرشحات معلّقة).
- خريطة العملية الكاملة (إثبات التغطية ثم المراقبة ثم فرز الوارد) في `docs/how-to-monitor.md`.
- متغيرات: `T3MEEM_INSPECT=0` يتجاوز `inspect_websites.py`، `T3MEEM_WATCH=0` يتجاوز `watch_indexes.py`،
  `T3MEEM_HTTP_TTL` مدة كاش الشبكة (ثوانٍ، افتراضي 900).
- `inspect_websites.py` يفحص مواقع الجهات الـ96 (صفحة الإدراج + حتى صفحتين داخليتين) في موازاة؛
  المواقع التي تفشل (DNS/HTTP 403/WAF) لا تُفشل CI بذاتها لكنها تظهر في `docs/WEBSITE_INSPECTIONS.md`
  وتبقى مطالبة بفحص يدوي مؤرّخ في `sweep_log.authorities`.

## جدولة

- **cron:** انسخ السطر من `ops/cron.example` (`crontab -e`) — يشغّل الحصاد ثم `ci.sh` يوميًا.
- **GitHub Actions:** `.github/workflows/t3meem.yml` جاهز (يومي 03:00 UTC + تشغيل يدوي) ويرفع `docs/INBOX.md` و`docs/COVERAGE.md` و`docs/WEBSITE_INSPECTIONS.md` و`_data/coverage_summary.json` و`_data/inspection_state.json` كـ artifacts.
- أي جدولة أخرى: نفّذ `harvest_arbiter.py --refresh` ثم `./ci.sh`، وأرسل تنبيهًا عند رمز خروج غير صفري.

## دورة المعالجة

1. عند خروج غير صفري: افتح `docs/INBOX.md` (أو مخرجات `[GAP]`/`[NEW]`).
2. نفّذ الخطوة المقترحة لكل عنصر (أضف إلى `_data/manual_items.json` أو صحّح `sweep_log`).
3. بعد معالجة تنبيهات رفوف: `watch_indexes.py --update-baseline`؛ وبعد معالجة تنبيهات مواقع الجهات:
   `inspect_websites.py --update-baseline`.
4. أعد `./ci.sh` حتى يطبع `t3meem CI: CLEAN`، ثم حدّث الوثائق و`git commit`.
