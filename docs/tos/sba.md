# ToS & robots.txt audit — sba (الهيئة السعودية للمحامين)

**Verdict: `conditional`** — all in-use paths are robots-allowed (sba.gov.sa allows `/`; api.sba.gov.sa has no robots.txt → 404/no restrictions), no express ban on automated crawling, but the site's Official Usage Policy bans unreasonable load, restricts copying/distribution/public display to prior written consent and personal use, requires prior approval for hyperlinks, and the shared HTTP layer uses a spoofed Chrome UA, enables `curl -k` fallback, and does not enforce robots/Crawl-delay programmatically. The current archive contains no sba items (no PDF/HTML rehosting), so the risk is manageable → conditional.

## Approach

- Read `_data/fetch_profiles/sba.json`, `docs/fetch/sba.md`, the sba entry in `_data/authorities.json` (method `manual`, listing `https://sba.gov.sa/`, notes `تعاميم مهنة المحاماة`), `_data/feeds.json` (no sba), and all scripts (`common.py`, `inspect_websites.py`, `verify_site_profile.py`, `monitor.py`, `coverage_audit.py`, plus aggregator scripts). No script hard-codes sba; the profile is consumed by `inspect_websites.py`/`verify_site_profile.py` through `common.fetch_page`. `monitor.py`/`coverage_audit.py` do not fetch sba live. sba does not appear in `bawadir_window.json`, `arbiter_items.json`, `window.json`, or aggregator coverage, so no aggregator components apply.
- Live endpoints inventoried:
  - `https://api.sba.gov.sa/api/news?page=1&pageSize=100` (list, 1238 items, 13 pages at pageSize=100)
  - `https://api.sba.gov.sa/api/news/search?q=%D8%AA%D8%B9%D8%A7%D9%85%D9%8A%D9%85` (search, `q` required)
  - `https://api.sba.gov.sa/api/news/cb72a047-c51a-4a71-b1e1-c11303bb214d` (detail by id)
  - `https://sba.gov.sa/` and SPA news/regulations paths (all return the same 6991-byte HTML shell); discovered static PDFs under `/docs/*.pdf` (e.g. `law-of-practice.pdf`, HTTP 200 `application/pdf`, 446,420 bytes), not fetched by the script.
  - Endpoints were discovered from the official bundle `https://sba.gov.sa/assets/endpoints-BNI_EvB-.js` (`https://api.sba.gov.sa`, `/api/news`, `/api/news/{id}`, `/api/news/search`). No SharePoint `_api`, Next.js `_next/data`, Strapi, search proxy, RSS/Atom, or sitemap (sitemap paths return the SPA shell).

## Robots.txt

- `https://sba.gov.sa/robots.txt` → **HTTP 200** `text/plain`, 23 bytes:
  ```
  User-agent: *
  Allow: /
  ```
  No `Disallow`, no `Crawl-delay`. Under RFC 9309 longest-match, `Allow: /` matches every in-use `sba.gov.sa` path for both `common.UA` and any browser-like UA (group `*`). All in-use paths allowed.
- `https://api.sba.gov.sa/robots.txt` → **HTTP 404**, empty body. Per RFC 9309 §2.3.1.3 a 4xx response means crawlers may assume no restrictions, so `/api/news`, `/api/news/search`, and `/api/news/{id}` are allowed. No Crawl-delay.
- TLS is valid without `-k` on both hosts.

## Terms of Service

No conventional footer `/terms` HTML page exists (SPA returns the shell), but the Official **«سياسة الاستخدام وإخلاء المسؤولية» (Usage Policy & Disclaimer)** and **«سياسة الخصوصية وحماية البيانات»** are embedded in the official bundle `https://sba.gov.sa/assets/routes-Bngb2Vll.js` (route `/ar/authority/strategies-policies/policies/usage-disclaimer`, privacy `/ar/authority/strategies-policies/policies/privacy-data-protection`). The open-data policy route is a placeholder with no content. Key exact clauses:

- **Load/automated behaviour** (شروط الاستخدام):
  > «باستخدامك لبوابة الهيئة السعودية للمحامين، تقر بالامتناع عما يلي: ... استخدام أي وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لبوابة الهيئة السعودية للمحامين. ... القيام بأي إجراء يفرض حملاً غير معقول أو كبير بصورة غير مناسبة على البنية التحتية لبوابة الهيئة السعودية للمحامين.»
  No express ban on scraping/crawling/data mining; protects against interference and unreasonable load.
- **Linking**:
  > «باستثناء ما هو وارد أدناه، يمتنع عليك نقل أو نسخ أو إنشاء روابط إلكترونية ببوابة الهيئة السعودية للمحامين أو أي من محتوياتها، أو عرض أي منها في إطار. ... يجب عليك تقديم طلب محدد، والحصول على موافقة الهيئة السعودية للمحامين قبل إنشاء روابط إلكترونية لهذه البوابة، أو عرض أي من محتوياتها في إطار»
- **Copyright / reproduction** (حقوق الملكية):
  > «وباستثناء ما يبين خلاف ذلك، لا يجوز لك بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو استنساخ أو إعادة طبع أو تحميل أو إعلان أو نقل أو توزيع أو العرض بصورة علنية أو تحرير أو إنشاء أعمال مشتقة من أي مواد أو محتويات من هذه البوابة للجمهور أو لأغراض تجارية، دون الحصول على الموافقة الخطية المسبقة من الهيئة السعودية للمحامين بالمملكة العربية السعودية. ويمنع منعاً باتاً أي تعديل لأي من محتويات البوابة.»
- **Personal use**:
  > «إن بوابة الهيئة السعودية للمحامين والخدمات والمعلومات والمواد والوظائف المتاحة بها ... تُوفر لاستخدامكم الشخصي “كما هي” و”كما هي متاحة” دون أي إقرار أو وعود أو ضمانات من أي نوع.»
- Privacy policy (البند الأول) is consent-based data processing; no scraping provision. Liability: portal provided «كما هي» for personal use, user bears risk.

## Findings

- **Robots**: all in-use URLs allowed (`sba.gov.sa` 200 `Allow: /`; `api.sba.gov.sa` 404 no restrictions). No Crawl-delay.
- **Actual behaviour**: profile uses only the official public JSON API backing the site's own front-end; no headers tricks, no TLS bypass needed on sba, no login/CAPTCHA/paywall bypass, no undocumented/internal APIs. But `common.py` sends spoofed Chrome 122 UA (`Mozilla/5.0 ... Chrome/122.0 Safari/537.36`), enables `insecure_fallback=True` (`curl -k`) on TLS errors, and neither `common.py` nor `inspect_websites.py`/`verify_site_profile.py` fetches or enforces robots.txt or Crawl-delay programmatically.
- **Rate/volume**: polite: 3 profile URLs per inspection, paginated `pageSize=100` (≤13 pages), shared 900s cache, `retries=1`, timeouts 20–35s; `inspect_websites` is sequential per authority with cross-authority threads default 12. Complies with the no-unreasonable-load clause if not increased.
- **Republishing**: the outward archive (GitHub Pages) normally republishes full PDFs/HTML snapshots when items are archived; however **no sba items exist** in `_data/circulars.json`, `_data/manual_items.json`, `assets/data/circulars.json`, or `assets/` (sweep log says «لا تعاميم داخل النافذة»). Thus no current SBA content is re-hosted, but future archiving of full SBA content publicly would conflict with the personal-use/copyright/linking clauses without prior written consent/attribution consideration.
- **Aggregators**: none include sba, no GLOBAL/SHARED aggregator issue relevant here.

## Verdict

`conditional` — no active robots or express anti-scraping violation; official API only; polite volume; no SBA content republished. Risks: spoofed UA, TLS `-k` fallback, no programmatic robots/Crawl-delay enforcement, and strict copyright/linking/personal-use terms requiring caution and attribution if SBA items are ever archived.

## Required changes / Mitigations

- Keep any future SBA items as links to the official source with clear attribution (`source`, entity) and do **not** re-host full PDFs/HTML or republish full text publicly without prior written permission from SBA.
- Use a descriptive UA (e.g. `t3meem-archive/1.0`) instead of the spoofed Chrome UA, at least for SBA hosts.
- Disable `insecure_fallback` (`curl -k`) for SBA (valid certificate verified without `-k`).
- Add robots.txt + Crawl-delay enforcement to `common.py`/profile consumers.
- Keep request volume low (`pageSize=100`, cache, no repeated full harvest), and consider contacting SBA (`DMO@sba.gov.sa`) regarding the hyperlink clause before archiving/linking at scale.

## Evidence quotes

1. `https://sba.gov.sa/robots.txt` — `User-agent: *\nAllow: /` (HTTP 200, 23 bytes).
2. `https://api.sba.gov.sa/robots.txt` — HTTP 404, 0 bytes (RFC 9309: no restrictions).
3. `https://sba.gov.sa/assets/endpoints-BNI_EvB-.js` — `var t=\`https://api.sba.gov.sa\`` … `/api/news` … `/api/news/${t}` … `/api/news/search`.
4. `https://sba.gov.sa/assets/routes-Bngb2Vll.js` — `استخدام أي وسيلة أو برنامج أو إجراء لاعتراض أو محاولة اعتراض التشغيل الصحيح لبوابة الهيئة السعودية للمحامين.` and `القيام بأي إجراء يفرض حملاً غير معقول أو كبير بصورة غير مناسبة على البنية التحتية`.
5. Same bundle — `يمتنع عليك نقل أو نسخ أو إنشاء روابط إلكترونية ببوابة الهيئة السعودية للمحامين ... يجب عليك تقديم طلب محدد، والحصول على موافقة الهيئة السعودية للمحامين قبل إنشاء روابط إلكترونية`.
6. Same bundle — `لا يجوز لك بيع أو ترخيص أو تأجير أو تعديل أو نسخ أو استنساخ أو إعادة طبع أو تحميل أو إعلان أو نقل أو توزيع أو العرض بصورة علنية ... للجمهور أو لأغراض تجارية، دون الحصول على الموافقة الخطية المسبقة`.
7. Same bundle — `تُوفر لاستخدامكم الشخصي “كما هي” و”كما هي متاحة”`.
8. `https://api.sba.gov.sa/api/news?page=1&pageSize=1` — HTTP 200 `application/json` with `{"success":true,"data":{"items":[{"id":"cb72a047-c51a-4a71-b1e1-c11303bb214d",...`.
9. `https://sba.gov.sa/docs/law-of-practice.pdf` — HTTP 200 `application/pdf`, 446,420 bytes.
10. `https://sba.gov.sa/ar/authority/strategies-policies/policies/usage-disclaimer` — HTTP 200 `text/html`, 6991-byte SPA shell.

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id sba
```
