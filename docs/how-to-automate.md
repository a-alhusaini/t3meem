# الأتمتة — تشغيل t3meem دوريًا

## أمر واحد

```sh
./ci.sh                 # rebuild + jekyll build + verify + audit_gaps + coverage_audit + watch_indexes + monitor
./ci.sh --since 2026-12-01 --until 2026-12-21   # تمرير نطاق مخصص إلى monitor.py
```

- رمز الخروج `0` = كل الفحوص نظيفة ولا جديد؛ `1` = فشل فحص أو توجد مرشحات جديدة في `docs/INBOX.md`.
- متغيرات: `T3MEEM_WATCH=0` يتجاوز `watch_indexes.py`، `T3MEEM_HTTP_TTL` مدة كاش الشبكة (ثوانٍ، افتراضي 900).

## جدولة

- **cron:** انسخ السطر من `ops/cron.example` (`crontab -e`) — يشغّل الحصاد ثم `ci.sh` يوميًا.
- **GitHub Actions:** `.github/workflows/t3meem.yml` جاهز (يومي 03:00 UTC + تشغيل يدوي) ويرفع `docs/INBOX.md` و`docs/COVERAGE.md` و`_data/coverage_summary.json` كـ artifacts.
- أي جدولة أخرى: نفّذ `harvest_arbiter.py --refresh` ثم `./ci.sh`، وأرسل تنبيهًا عند رمز خروج غير صفري.

## دورة المعالجة

1. عند خروج غير صفري: افتح `docs/INBOX.md` (أو مخرجات `[GAP]`/`[NEW]`).
2. نفّذ الخطوة المقترحة لكل عنصر (أضف إلى `_data/manual_items.json` أو صحّح `sweep_log`).
3. بعد معالجة تنبيهات رفوف: `watch_indexes.py --update-baseline`.
4. أعد `./ci.sh` حتى يطبع `t3meem CI: CLEAN`، ثم حدّث الوثائق و`git commit`.
