# منهج الجلب — bawadir (مجمّع بوادر)

**الحالة: BLOCKED — لا جلب آلي.**

- السبب: شروط الخدمة https://bawadir.io/en/terms (و/ar/terms) البند 8(b) يحظر صراحةً
  scrape/crawl/robot/automated means للوصول إلى الخدمة. المضيف `bawadir.io` مُدرج في
  `_data/compliance_blocklist.json` ويُحجب في `common.fetch`، والبروفايل في
  `_data/fetch_profiles/bawadir.json` بحالة `strategy=blocked`.
- أوقف: `bawadir_probe.py` (حارس compliance يمنع التنفيذ)، job `bawadir` في
  `cycle_runner.py` (يرفض التنفيذ)، وأي فحص دوري عبر inspect_websites/monitor/
  probe_authorities لـ id=bawadir (method=aggregator مستثنى، automated=false).
- بيانات اللقطة أُزيلت من المستودع العام التزامًا بالبند 8(a): يبقى `_data/bawadir_window.json`
  علامة نصب معطلة فقط (`disabled: true` و`items: []` — صفر عنصر، لا محتوى بوادر منشور)،
  و`coverage_audit.py` يتخطى النصب المعطّل فلا يدخل المجمّع ولا بياناته في سجل التغطية،
  وتُخلو المخرجات العامة `docs/COVERAGE.md` و`_data/coverage.json` من قسم بوادر عند
  إعادة توليد السجل التالي.
- لا محاكاة متصفح ولا `curl -k`؛ إن مُنح إذن كتابي مستقبلي من hello@bawadir.io:
  وكيل وصفي `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)`،
  احترام robots.txt (RFC 9309) وCrawl-delay، تأخير/حد معدل لكل مضيف، retry مهذب،
  أرشيف link-only، ويُوثّق الإذن في `docs/tos/bawadir.md`.
- المصدر المعتمد للبيانات: المواقع الرسمية للجهات الـ78 مع الإسناد؛ بوادر للمقارنة فقط.

## أمر الإثبات — verify_site_profile.py

من جذر المستودع (فحص بنيوي بلا أي طلب حي؛ وحتى مع `--live` لا تُجلب صفحة لأن
البروفايل `compliance_blocked` ومصادر الجلب فارغة فيُعتبر مثبتًا بلا شبكة):

```sh
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id bawadir
```

المخرجات المتوقعة: `[OK ] bawadir` و`PROFILES: total=1 passed=1 failed=0 live=False`.