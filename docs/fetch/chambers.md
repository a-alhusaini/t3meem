# chambers — الغرف التجارية (تعاميم منقولة)

## Approach

The official listing `https://www.chamber.org.sa/chamber-service/isc/memos` (canonical trailing-slash URL: `https://www.chamber.org.sa/chamber-service/isc/memos/`) is a server-rendered HTML section of **غرفة الشرقية** (chamber.org.sa) dedicated to circulars/memos. It lists 12 memos per page, each linking to a detail page `/chamber-service/isc/memos/<slug>/` with a `<time datetime="YYYY-MM-DD">` date and one or more direct PDF attachments under `/documents/<id>/<name>.pdf`. Pagination uses `?page=N` (observed links up to `?page=423`). This is the best official method because it is stable, server-rendered, and directly exposes both memo pages and PDF originals.

## Evidence / discovered

- Listing HTML (HTTP 200, ~92 KB, `Content-Type: text/html; charset=utf-8`, `Server: waitress`); `/chamber-service/isc/memos` returns 301 to `/chamber-service/isc/memos/`.
- Sample detail page: `https://www.chamber.org.sa/chamber-service/isc/memos/الاستفادة-من-بيانات-منصة-تجار-تسويق-خدمة-استرداد/` (HTTP 200, ~68 KB) with `<time datetime="2026-12-23">` and attachment `https://www.chamber.org.sa/documents/3044/..._-_1604.pdf`.
- Sample circular links discovered on page 1:
  - `/chamber-service/isc/memos/الاستفادة-من-بيانات-منصة-تجار-تسويق-خدمة-استرداد/`
  - `/chamber-service/isc/memos/دخول-المقابل-المالي-لتراخيص-انشطة-النقل-البري/`
  - `/chamber-service/isc/memos/الالتزام-بضوابط-التخفيضات-والمسابقات-التجارية-واستضافة-المؤثرين/`
  - `/chamber-service/isc/memos/بدء-تحقيق-مكافحة-الاغراق-ضد-واردات-المملكة-من-منتج-الدجاج-المجمد/`
- Feeds/API checks: `rss.xml` → 404, `/feed/` → 404, no `<link rel="alternate">` RSS/Atom in page head. `robots.txt` disallows `/api/` and advertises `https://www.chamber.org.sa/sitemap.xml` (sitemapindex, e.g. `sitemap-pages.xml`). English mirror: `https://www.chamber.org.sa/en/chamber-service/home/memos/`.

## Limits

- No WAF/JS browser requirement observed; plain HTTP fetch works. Browser headers/UA spoofing are **forbidden** by policy.
- 423 listing pages must be traversed via `?page=N`; pagination is server-side.
- Dates are in `<time datetime>` attributes, not link text; Arabic URL/PDF filenames are percent-encoded.
- The site is the Eastern Province Chamber (غرفة الشرقية), not a consolidated portal for every Saudi chamber.
- Harvest strategy: collect memo detail links from the paginated listing pages, then fetch each detail page (HTML only) to extract its `<time datetime>` date and record the `/documents/...pdf` link as metadata. **Do not download the PDF files themselves** — see Compliance.

## Compliance (link-only; audit 2026-12-26, verdict conditional → mitigated)

All requests go through `common.fetch_page` (COMPLIANCE_FETCH_V1), which enforces:

- **Honest UA:** `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)` — no browser impersonation; the profile sends no custom `User-Agent` header (`headers: []`).
- **robots.txt (RFC 9309 longest-match)** is fetched and evaluated programmatically before every request; disallowed/unavailable robots block the fetch. All used paths (`/chamber-service/isc/memos/`, `?page=N`, `/sitemap*.xml`, `/documents/` links as metadata) are currently allowed; `/admin/`, `/django-admin/`, `/search/`, `/en/search/`, `/api/` are never fetched.
- **Rate limit cap:** no `Crawl-delay` in robots.txt, so the per-host polite delay applies (`T3MEEM_MIN_HOST_DELAY`, default 1.0s between requests to www.chamber.org.sa). If harvesting is expanded to all 423 pagination pages, keep the default delay (≈1 req/s cap, sequential, threads=1 at authority level), cache TTL 900s and `retries=1` — do not lower the delay or parallelize against this host.
- **Strict TLS:** no `curl -k`; `insecure_fallback` requires the explicit operator env `T3MEEM_ALLOW_INSECURE_TLS=1` and is not used for this host.
- **Link-only archiving (copyright):** the footer says «© 2026 غرفة الشرقية. جميع الحقوق محفوظة» and no terms clause grants republishing rights, so archive records for chamber items must stay `link_only=true` with `pdf/html/img = null`. Store only the official circular page URL (canonical `/chamber-service/isc/memos/<slug>/`), title, date, entity attribution (غرفة الشرقية / وزارة التجارة) and the official `/documents/` PDF link as metadata. The `sync_originals`/`auto_ingest`/`uqn_issue` pipelines must not download or re-host PDF/HTML for this site, and `assets/pdf|html/` must not be repopulated without written permission from غرفة الشرقية.
- **Periodic review:** re-check `robots.txt`, `/policy/` and `/privacy/` on each cycle and record the result in `_data/sweep_log.json`.

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id chambers --live
```
