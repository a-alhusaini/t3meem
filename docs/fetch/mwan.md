# mwan — المركز الوطني لإدارة النفايات (موان)

## Approach

The official site `https://mwan.gov.sa/` (Odoo-based) has **no dedicated circulars section**. Official announcements, news and regulatory updates are published in the Media Center blog:

- **Compliance note (authoritative):** `robots.txt` returns HTTP 200 and disallows `*/feed` for every user-agent (RFC 9309 longest-match). The Atom feed `https://mwan.gov.sa/blog/30/feed` (redirects to `/blog/news-30/feed`) is therefore **robots-disallowed and is never fetched**. It was removed from `fetch_urls` and kept only as a historical note under `discovered.disabled_urls`.
- **Primary method — section HTML:** `https://mwan.gov.sa/blog/news-30` (HTTP 200, ~150 KB) lists 15 posts per page with pagination at `/blog/news-30/page/2`…`/page/5`; detail URLs follow `/blog/news-30/news-<id>`.
- **Regulations:** `https://mwan.gov.sa/executive-regulations` (HTTP 200) links the Executive Regulations and violation classification table as attachments via `/web/content/<id>` (currently `/web/content/547838` and `/web/content/6591315`). Attachments are **not** downloaded or re-hosted automatically (link-only archive).
- **Sitemap:** `https://mwan.gov.sa/sitemap.xml` (HTTP 200, 35 URLs, announced in `robots.txt`) is the allowed discovery index.

All fetching goes through `common.fetch_page` with the honest User-Agent `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)`, programmatic `robots.txt` enforcement (RFC 9309 longest-match, disallowed paths aborted before any request), per-host Crawl-delay/polite sequential rate limiting, 900s cache TTL, and strict TLS (no `curl -k` / insecure fallback). No browser-UA impersonation is used.

## Evidence / discovered links

- Feed (historical note only — **disallowed by robots `*/feed`, never fetched**): `https://mwan.gov.sa/blog/30/feed` previously returned 15 Atom entries, latest:
  - `https://mwan.gov.sa/blog/news-30/news-111` — "موان" يعلن تأهّل 15 تحالفًا… (2026-12-03)
  - `https://mwan.gov.sa/blog/news-30/news-110` — "موان" يطرح 27 فرصة استثمارية… (2026-12-03)
  - `https://mwan.gov.sa/blog/news-30/news-100` — "موان" يختتم موسم حج 1447هـ…
- Home page highlights: `/blog/khbr-lmrkz-30/news-95`, `news-96`, `news-98`.
- Regulations attachments (link-only, not downloaded): `https://mwan.gov.sa/web/content/547838`, `https://mwan.gov.sa/web/content/6591315`.

## Limits

- No circular-specific section; blog posts mix news, tenders and regulatory announcements, so filtering for circulars/regulations may be needed.
- `robots.txt` explicitly disallows `*/feed`, `/requests/`, and `/knowledge/search` for all agents; the Atom feed is **not** a permitted source and must not be fetched by any code path. Archive coverage comes from the blog HTML pagination (`/blog/news-30/page/N`) and `sitemap.xml`.
- Archive is link-only: short descriptive metadata + official source link + attribution to موان; no public re-hosting of full PDFs/HTML/images without written permission. Keep requests low and sequential per host, rely on the 900s cache, no automatic fetching of heavy attachments, and review the site's usage policy periodically (it can change) without disrupting portal operation.
- Detail pages use the Odoo template and may attach PDFs via `/web/content/<id>` (do not re-host).

## Exact proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id mwan --live
```
