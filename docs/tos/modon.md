# ToS & robots.txt audit — modon (الهيئة السعودية للمدن الصناعية ومناطق التقنية)

**Verdict: `conditional`** — all in-use URLs are robots-allowed (`www.modon.gov.sa/robots.txt` HTTP 200, `User-agent: * / Allow: /`, no `Disallow`, no `Crawl-delay`), there is no general website Terms-of-Use page with an express anti-scraping clause, and the archive currently contains zero `modon.gov.sa` items (no re-hosting). Risks: the shared HTTP layer sends a spoofed Chrome/122 UA, silently falls back to `curl -k` because the `*.modon.gov.sa` certificate chain omits its intermediate, and does not enforce robots/Crawl-delay programmatically; the published policies are open-data/privacy policies that require attribution, no misrepresentation and research/non-commercial use rather than a clear license for republishing news/RSS content.

## Approach

- Read `_data/fetch_profiles/modon.json`, `docs/fetch/modon.md`, the `modon` entry in `_data/authorities.json` (`method=manual`, `listing=https://www.modon.gov.sa/`, notes `تعاميم المدن الصناعية`), `_data/feeds.json` (no modon entry), `_data/tos_profiles/_template.json`, `docs/tos/README.md`, and all touching scripts: `common.py`, `inspect_websites.py`, `verify_site_profile.py`, `monitor.py`, `coverage_audit.py`, plus `probe_authorities.py` (it fetches the listing) and `harvest_feeds.py` (no modon feed). No script hard-codes `modon`; the profile is consumed via `common.fetch_page` by `inspect_websites.py` and `verify_site_profile.py`. `coverage_audit.py` treats `auth:modon` as a manual entry with no dedicated network call; `monitor.py` runs `inspect_websites.py` periodically.
- Inventoried live endpoints (all on `www.modon.gov.sa`; `modon.gov.sa` redirects to `www`):
  - Profile `fetch_urls` (only two sources): `https://www.modon.gov.sa/ar-SA/api/Rss/RSSNews?language=ar-SA` (primary, HTTP 200 `application/xml; charset=utf-8`, 452,348 bytes, 105 `<item>`s) and `https://www.modon.gov.sa/en/api/Rss/RSSNews?language=en` (alternate, HTTP 200, 333,501 bytes, 101 items). Without the locale prefix `/api/Rss/RSSNews` returns 404.
  - Profile `discovered.circular_urls`: 8 news URLs `https://www.modon.gov.sa/ar-SA/News/News0226`, `News0326`, `News0426`, `News0126`, `News59`, `News62`, `News74`, `News100` (not fetched/downloaded as files by the scraper).
  - Documented discovery endpoints: `https://www.modon.gov.sa/sitemap.xml` (HTTP 200 `text/xml`, 503,560 bytes, 999 `<loc>`), `https://www.modon.gov.sa/ar-SA/RSS-News` (200, 101,786 bytes), `https://www.modon.gov.sa/ar-SA/News` (200, 103,155 bytes), sample item `https://www.modon.gov.sa/ar-SA/News/News0226` (200, 111,958 bytes).
  - Authority listing/homepage: `https://www.modon.gov.sa/` (HTTP 200 `text/html`, ~287 KB uncompressed; footer links to policies).
  - Profile notes record failed manual probes of internal `/api/proxy` (`/graphql/search`, WAF `Request Rejected`) and `/sitecore/api/graph/edge` (400); neither is in `fetch_urls` nor called by any script. No SharePoint `_api`, Next.js `_next/data`, Strapi, or search proxy is used.
  - `_data/feeds.json` has no modon feed; `_data/circulars.json`, `_data/manual_items.json`, `coverage.json`, and `inspection_state.json` contain no modon content item (sweep log: «لا تعاميم داخل النافذة»).

## Robots.txt

- `https://www.modon.gov.sa/robots.txt` → **HTTP 200** `text/plain; charset=utf-8`, 166 bytes (fetched with `common.UA` and `curl -k`; plain `curl` fails TLS first):
  ```
  User-agent: *
  Allow: /
  Sitemap: https://www.modon.gov.sa/sitemap.xml
  # modon-nextjs-allow
  User-agent: *
  Allow: /_next/static/
  Allow: /_next/image
  Allow: /favicon.ico
  ```
- `https://modon.gov.sa/robots.txt` returns the same file after redirect to `https://www.modon.gov.sa/robots.txt`.
- No `Disallow`, no `Crawl-delay`. Under RFC 9309 longest-match, `User-agent: *` applies to `common.UA` (and any UA); the longest matching rule for every in-use path (`/`, `/ar-SA/api/Rss/RSSNews`, `/en/api/Rss/RSSNews`, `/ar-SA/News/...`, `/sitemap.xml`) is `Allow: /`, so **all in-use paths are allowed**. No 403/404/unreachable robots.txt.
- TLS: ordinary verified `curl` fails (`ssl_verify_result=20`; `openssl s_client` shows leaf `*.modon.gov.sa` issued by `DigiCert Global G2 TLS RSA SHA256 2020 CA1` with `Verify return code: 21 (unable to verify the first certificate)` because the intermediate is not sent). `common.fetch_page` retries with `curl -k` automatically (`insecure_fallback=True`), which is why `verify_site_profile.py --live`, `authority_probe.json`, and `inspection_state.json` show `tls_insecure=true`.

## Terms of Service

No general website Terms of Use / الشروط والأحكام page exists: `/ar-SA/Terms-of-Use`, `/ar-SA/Terms-and-Conditions`, `/ar-SA/Terms-of-Service`, `/ar-SA/Copyright`, and `/ar-SA/Disclaimer` all return **HTTP 404**. `/Terms-and-requirements-of-factory-operating-license` is a factory-licensing requirements page, not website terms.

Official policy pages found in sitemap/footer (all HTTP 200):

- **Usage Policies and Permissions / سياسة وصلاحيات الاستخدام**: `https://www.modon.gov.sa/ar-SA/Usage-Policies-and-Permissions` (108,109 bytes; updated 2026-08-30), with tabs:
  - **Terms of Reuse / شروط إعادة الاستخدام**: `https://www.modon.gov.sa/ar-SA/Usage-Policies-and-Permissions/Terms-of-Reuse` (95,168 bytes; English `/en/...` 75,268 bytes).
  - **Freedom of Information / حرية المعلومات**: `https://www.modon.gov.sa/ar-SA/Usage-Policies-and-Permissions/Freedom-of-Information` (96,777 bytes).
  - **Open Data Key Principles** (98,174 bytes) and **Open Data General Rules** (97,330 bytes).
- **Privacy Policy / سياسة الاستخدام الآمن والخصوصية**: `https://www.modon.gov.sa/ar-SA/Privacy-Policy` (124,034 bytes; updated 2026-08-26; English `/en/Privacy-Policy`).
- **E-participation policy / سياسة المشاركة الالكترونية**: `https://www.modon.gov.sa/ar-SA/E-participation-policy` (107,082 bytes; updated 2026-08-17) and `/ar-SA/E-Participation/E-participation-policy` (92,579 bytes).
- **Beneficiary Centralized Policy / سياسة مركزية المستفيد**: `https://www.modon.gov.sa/ar-SA/Beneficiary-Centralized-Policy` (175,021 bytes; updated 2026-08-17).

Key clauses:

- No express ban on scraping/crawling/robots/bots/data mining appears in the Arabic or English policy text (search found only cookies "automated technologies" and e-participation "pirating/fraud" clauses).
- Terms of Reuse: «يجب على المستخدم عدم تحريف هذه البيانات أو مصدرها.» / «يجب ألا تُستخدم هذه البيانات في أغراض سياسية، أو لدعم نشاط غير مشروع أو إجرامي...» / «يجب عند استخدام هذه البيانات بصورتها الأولية الإشارة إلى أن مصدرها الهيئة السعودية للمدن الصناعية ومناطق التقنية "مدن".» English: «When using such data in its original form, the user shall indicate that the source is the Saudi Authority for Industrial Cities and Technology Zones (Modon).»
- Freedom of Information: «وأن يكون استخدام البيانات للأغراض البحثية والعلمية وليست لغرض تجاري، مع الاحتفاظ بحقوق الملكية للهيئة السعودية للمدن الصناعية ومناطق التقنية.» and «"مدن" غير مسؤولة عن أي ضرر أو سوء استخدام تتعرض له الجهات نتيجة استخدام هذه البيانات المنشورة بالبوابة الإلكترونية.»
- Open Data Key Principles: «نقوم بإتاحة البيانات وتوفيرها بصيغة مقروءة آلياً تسمح بمعالجتها بشكل آلي...» / «إمكانية الوصول للبيانات المفتوحة متاحة للجميع ولا تحتاج إلى تسجيل دخول.» / «البيانات المفتوحة مجانية للجميع.»
- E-participation policy: «حقوق الملكية الفكرية: يجب على المستخدمين عدم نسخ أو توزيع أو استخدام أي محتوى يخضع لحماية حقوق الملكية الفكرية دون الحصول على إذن من صاحب الحق.» and prohibition of hacking/fraud.
- Footer: «جميع الحقوق محفوظة الهيئة السعودية للمدن الصناعية ومناطق التقنية © 2026». Privacy policy states use of the website constitutes acceptance of the privacy notice and that Arabic is the authoritative text.
- These policies are framed for open data/privacy/e-participation; they do not clearly grant or deny a license to republish RSS news descriptions or HTML pages.

## Findings

- **Robots**: all in-use paths allowed; no `Crawl-delay`. Only host used for fetching is `www.modon.gov.sa`.
- **Actual behaviour**: profile uses only official public RSS endpoints linked from the official site; no undocumented/internal API in actual use (failed `/api/proxy` and `/sitecore/api/graph/edge` probes exist only in profile notes and are not called). No WAF/CAPTCHA/login/paywall bypass or header tricks.
- **Risks**: `common.UA` is a spoofed Chrome/122 desktop UA with no `t3meem` identification; `common.fetch_page` has no robots.txt or Crawl-delay enforcement; TLS verification is silently bypassed via `curl -k` fallback on this host (certificate chain incomplete); policy ambiguity/copyright reservation means future republishing of full news text/HTML/PDF would be risky.
- **Rate/volume**: polite — 2 RSS URLs per inspection, sequential per authority, shared 900s cache, `retries=1`, 20–35s timeouts, no PDF/image downloads.
- **Republishing**: no modon items or files exist in the archive now; nothing from modon.gov.sa is re-hosted. Each feed item links to its official `www.modon.gov.sa` URL. Future items should remain link/metadata-based with attribution.
- **Aggregators**: modon does not appear in `bawadir_window.json`, `arbiter_items.json`, or `watch_state.json`; no aggregator component applies and no GLOBAL/SHARED finding.

## Verdict

`conditional` — no robots-disallowed path and no express terms clause banning automated crawling, but TLS `-k` fallback, spoofed UA, no programmatic robots/Crawl-delay enforcement, and ambiguous open-data/copyright terms require documented mitigations and caution before any future republication. The current archive contains no modon re-hosted content.

## Required changes / Mitigations

- Replace the spoofed Chrome/122 UA (or pass a modon-specific header via profile) with a descriptive UA such as `t3meem-archive/1.0 (+contact/URL)`.
- Make the TLS insecure fallback explicit/opt-in per host or pin the missing intermediate certificate; currently every modon request fails verification and relies on `curl -k`.
- Add RFC 9309 robots.txt parsing/longest-match + `Crawl-delay` enforcement to `common.fetch_page` and consumers (`inspect_websites.py`, `verify_site_profile.py`, `probe_authorities.py`).
- Keep fetching only the two official RSS feeds; do not use `/api/proxy` or `/sitecore/api/graph/edge`, do not expand into bulk fetching of news pages/images/PDFs.
- If modon items are ever archived: do not republish full HTML/PDF/news text publicly without permission/review; use title/date/short excerpt + official source link + attribution to «الهيئة السعودية للمدن الصناعية ومناطق التقنية (مدن)» and preserve the copyright notice; honor no-misrepresentation, attribution and research/non-commercial constraints.
- Re-check policy pages periodically (Privacy updated 2026-08-26; Usage policy updated 2026-08-30) for new terms or restrictions; contact `info@modon.gov.sa` / `DPO@modon.gov.sa` before wider reuse.

## Evidence quotes

1. `https://www.modon.gov.sa/robots.txt` — HTTP 200 text/plain, 166 bytes:
   ```
   User-agent: *
   Allow: /
   Sitemap: https://www.modon.gov.sa/sitemap.xml
   # modon-nextjs-allow
   User-agent: *
   Allow: /_next/static/
   Allow: /_next/image
   Allow: /favicon.ico
   ```
2. `https://www.modon.gov.sa/ar-SA/api/Rss/RSSNews?language=ar-SA` — HTTP 200 `application/xml; charset=utf-8`, 452,348 bytes, 105 items; first item title «"مدن" تحصد جائزة محافظة المجمعة لريادة الأعمال في نسختها الخامسة عن مسار التمكين», link `https://www.modon.gov.sa/ar-SA/News/News0226`; `tls_insecure=true`.
3. `https://www.modon.gov.sa/en/api/Rss/RSSNews?language=en` — HTTP 200 `application/xml`, 333,501 bytes, 101 items; first item «MODON Attracts SAR 18 Billion in New Local Investments and SAR 12 Billion in Foreign Investments in 2025», link `https://www.modon.gov.sa/en/News/News1`.
4. `https://www.modon.gov.sa/` — footer: `جميع الحقوق محفوظة الهيئة السعودية للمدن الصناعية ومناطق التقنية © 2026`; footer links to `/Privacy-Policy`, `/E-Participation`, `/Beneficiary-Centralized-Policy`, `/Usage-Policies-and-Permissions`.
5. `https://www.modon.gov.sa/ar-SA/Usage-Policies-and-Permissions/Terms-of-Reuse` (HTTP 200, 95,168 bytes) — «يجب على المستخدم عدم تحريف هذه البيانات أو مصدرها.» / «يجب ألا تُستخدم هذه البيانات في أغراض سياسية، أو لدعم نشاط غير مشروع أو إجرامي...» / «يجب عند استخدام هذه البيانات بصورتها الأولية الإشارة إلى أن مصدرها الهيئة السعودية للمدن الصناعية ومناطق التقنية "مدن".»
6. `https://www.modon.gov.sa/en/Usage-Policies-and-Permissions/Terms-of-Reuse` (HTTP 200, 75,268 bytes) — `The user may not misrepresent such data or source thereof.` / `When using such data in its original form, the user shall indicate that the source is the Saudi Authority for Industrial Cities and Technology Zones (Modon).`
7. `https://www.modon.gov.sa/ar-SA/Usage-Policies-and-Permissions/Freedom-of-Information` (HTTP 200, 96,777 bytes) — «وأن يكون استخدام البيانات للأغراض البحثية والعلمية وليست لغرض تجاري، مع الاحتفاظ بحقوق الملكية للهيئة السعودية للمدن الصناعية ومناطق التقنية.»
8. `https://www.modon.gov.sa/ar-SA/Privacy-Policy` (HTTP 200, 124,034 bytes) — «ويعد استخدام موقع "مدن" الإلكتروني بمثابة موافقة من المستخدم على إشعار الخصوصية الخاصة بالمستخدم في هذا الإشعار.»; no scraping ban.
9. `https://www.modon.gov.sa/ar-SA/E-participation-policy` (HTTP 200, 107,082 bytes) — «حقوق الملكية الفكرية: يجب على المستخدمين عدم نسخ أو توزيع أو استخدام أي محتوى يخضع لحماية حقوق الملكية الفكرية دون الحصول على إذن من صاحب الحق.»
10. `https://www.modon.gov.sa/sitemap.xml` (HTTP 200 text/xml, 503,560 bytes, 999 `<loc>`) — includes `/Usage-Policies-and-Permissions`, `/Privacy-Policy`, `/News`, `/RSS-News`.
11. `https://www.modon.gov.sa/ar-SA/Terms-of-Use` (and Terms-and-Conditions/Terms-of-Service/Copyright/Disclaimer) — HTTP 404.
12. TLS evidence: plain `curl` → `curl failed to verify the legitimacy of the server... http=000 ssl=20`; `openssl s_client` → `Verify return code: 21 (unable to verify the first certificate)`.

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_tos_profile.py --repo . --id modon
```
