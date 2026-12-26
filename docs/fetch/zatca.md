# هيئة الزكاة والضريبة والجمارك (zatca) — طريقة الحصد المتوافقة (link-only)

## الوضع الحالي بعد التدقيق
- **الخلاصة RSS تحت `/_layouts/15/feed.aspx` محذوفة نهائيًا**: مسار `/_layouts/` محظور صراحةً في robots.txt (`Disallow: /_layouts/`)، ولا يجوز أي طلب إليه. حُذف المدخل `zatca_rss` من `_data/feeds.json` ولا يُستبدل بمسار بديل تحت نفس المجلد المحظور.
- **واجهات `PortalHandler.ashx` غير الموثقة تحت `/ar/_LAYOUTS/15/GAZTInternet/` استُغني عنها**: أُزيلت من `fetch_urls` في البروفايل التزامًا بتوصية التدقيق (الاكتفاء بصفحات HTML الثابتة أو طلب إذن/توضيح خطي من الهيئة قبل أي توسع). تبقى معرفتها في `_data/fetch_profiles/zatca.json` كملاحظة اكتشاف فقط.
- **لا إعادة نشر علني**: نسختا HTML الكاملتان السابقتان (`assets/html/zatca-topup-tax.html` و`zatca-1118.html`) حُذفتا؛ السجلات في `_data/manual_items.json` و`_data/circulars.json` وصفية/رابطية فقط (`pdf/html/img = null`, `link_only = true`) مع رابط المصدر الرسمي والإسناد. أي إعادة نشر كامل لصفحة/PDF تتطلب موافقة كتابية مسبقة من الهيئة وفق بند حقوق الملكية في `/ar/Pages/Terms.aspx`، وأي استخدام يجب أن يبقى شخصيًا غير ربحي مع الإسناد.

## الطريقة المتوافقة
1. **صفحات HTML ثابتة مسموحة في robots.txt** (تُجلب عبر `common.fetch_page` بفرض robots وRFC 9309):
   - `https://zatca.gov.sa/ar/RulesRegulations/Taxes/Pages/WithholdingTax.aspx` — «القرارات والتعاميم الخاصة بضريبة الاستقطاع»، وتضم رابط PDF مباشر تحت `/ar/RulesRegulations/Taxes/Documents/` (يُدار كرابط مصدر فقط).
   - `https://zatca.gov.sa/ar/RulesRegulations/Taxes/Pages/excise-tax.aspx` — تضم `ExsiseRules.pdf` وقرارًا آخر (روابط مصدر فقط).
   - `https://zatca.gov.sa/ar/RulesRegulations/Taxes/Pages/ZakatRegulations.aspx` — تضم 4 ملفات PDF منها `ZakatRegulation_1445.pdf` (روابط مصدر فقط).
2. **الأرشفة link-only**: كل عنصر يُسجَّل بوصف + رابط المصدر الرسمي + إسناد «هيئة الزكاة والضريبة والجمارك» دون تنزيل أو نسخ محتوى أو إعادة استضافة.
3. **بلا تنزيل PDF تلقائي** وبلا زحف كامل عبر واجهات غير موثقة؛ الحجم الحالي (~7→3 مصادر بروفايل + حتى صفحتين مكتشفتين لكل دورة) مع كاش 900s و`retries=1` يجب الإبقاء عليه.

## قواعد HTTP الإلزامية (طبقة common.py)
- User-Agent صادق وصفي: `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)` — **يُمنع** أي انتحال متصفح مثل `Mozilla/5.0`.
- فرض robots.txt قبل كل جلب (RFC 9309، longest-match) مع احترام Crawl-delay؛ أي مسار محظور (مثل `/_layouts/`، `/_vti_bin/`، `/_catalogs/`) يُسجَّل/يُتخطى ولا يُجلب.
- تحقق TLS صارم دائمًا لـ zatca (نجاح TLS موثق حاليًا)؛ **لا** `curl -k` ولا fallback غير متحقق منه صامت — أي استثناء TLS مستقبلي يتطلب توثيق السبب وتفضيل تثبيت سلسلة الشهادة.

## الأدلة التاريخية (من الفحص اليدوي)
- `WithholdingTax.aspx` أعادت HTTP 200 (~245KB) و29 رابطًا منها رابط PDF تحت `/ar/RulesRegulations/Taxes/Documents/`.
- `excise-tax.aspx` تضم PDFs و`ZakatRegulations.aspx` تضم 4 PDFs.
- `/sitemap.xml` يشير إلى `sitemap0.xml` و`sitemap_mobile0.xml` وكلاهما `urlset` فارغ (0 رابط).
- الموقع لا يحجب الطلبات (HTTP 200 دون WAF)، وTLS العادي يعمل.

## القيود
- لا توجد صفحة تعاميم واحدة قابلة للحصر الآلي؛ التعاميم موزعة بين صفحات الأنظمة واللوائح وقسم تعاميم AEOI (11 ملفًا) والإعلانات والأخبار.
- صفحات القوائم (مثل `Taxes/Pages/default.aspx`) تعرض عناصرها عبر JavaScript (كانت واجهة PortalHandler)؛ مع استبعاد تلك الواجهة يكتفي الحصد بالصفحات الثابتة أعلاه، وأي فهرسة أعمق تتطلب إذنًا خطيًا من الهيئة.
- شروط الاستخدام الرسمية (`/ar/Pages/Terms.aspx`) تقصر الاستفادة على الاستخدام الشخصي غير الربحي مع الإسناد وتمنع النسخ/التوزيع/العرض العلني دون موافقة خطية مسبقة.

## أمر الإثبات
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id zatca --live
```