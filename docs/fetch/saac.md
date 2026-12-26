# SAAC — المركز السعودي للاعتماد (saac.gov.sa)

## Approach

`saac` has no dedicated circulars section and no RSS/Atom/JSON feed. The best official method is `html-section`: fetch two static, server-rendered HTML pages in one request each, using the site's canonical apex host `https://saac.gov.sa` (the `www.` host 301-redirects to it) and the honest descriptive `User-Agent: t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)` (the site accepts it and returns 200 — no browser-UA spoofing is used or needed):

1. **Announcements / news** — `https://saac.gov.sa/ar/media-center/news/` (~941 KB, HTTP 200). All 151 announcement cards are embedded in the HTML as `.news-card-item` elements with `data-title`, `data-date` (Hijri), `data-display-date` (Arabic Gregorian), `data-desc` and a link to `/ar/media-center/news/<id>/`. Pagination (15 per page), sorting and search run only in the browser, so one request returns the whole archive.
2. **Regulations / policies / documents library** — `https://saac.gov.sa/ar/knowledge/` (~1 MB, HTTP 200). All library tabs are static in the same HTML; 68 unique live PDF files under `/media/<hash>/<file>.pdf` (2026-12-26 audit) are linked from card blocks where the `h3` gives the Arabic/English document title and the anchor text is just `عرض`.

> **Compliance (link-only archive):** the SAAC archive keeps metadata/links only. Do **not** download or re-host any PDF/HTML/images from saac.gov.sa (including full news text) without prior written permission from the Center; every record must show the attribution and official source link. The open-data page licenses only open data via the National Data Portal — it is **not** a general license for the whole site. Only the two official listing pages are fetched automatically; do not bulk-download all PDFs or detail pages.

## Evidence

- `news/` listing: 151 unique `/ar/media-center/news/<id>/` links (ids 1–161 with gaps). Latest `/news/161/` = «المملكة ترأس الاجتماع السنوي الرابع للجمعية العمومية للمنتدى الإسلامي لجهات اعتماد الحلال IFHAB», `data-date="1448-07-06"`, `data-display-date="15 ديسمبر 2026"`. Detail pages like `/news/1/` carry the title and a last-modified timestamp in `DD-MM-YYYY` form (e.g. `06-05-2026`), not always a publication date.
- `knowledge/` listing: 68 unique live PDF links (2026-12-26 audit; previously counted 67), including «لائحة اعتماد جهات تقويم المطابقة المقابل المالي الجديد» at `/media/odrib42y/...pdf` (verified `200 application/pdf`, 563,313 bytes), policies (`a-02-11`, `a-06-03`, ...), accreditation guides and ISO transition plans (`saac-transition-plan-for-iso-9001_2026.pdf`, `14001-2026-الخطة-الانتقالية.pdf`).
- `https://saac.gov.sa/sitemap.xml` returns 200 with 501 page URLs (news, articles, static pages) but no PDFs.
- `robots.txt` disallows `/api/`, `/umbraco/`, `/backoffice/`, `/surface/` and points to the sitemap.
- Feeds/API probes all 404: `/ar/rss`, `/ar/feed`, `/feed`, `/rss`, `/rss.xml`, `/atom.xml`, `/ar/media-center/news/rss`, `/ar/media-center/news/feed`, `/ar/knowledge/rss`, `/ar/knowledge/feed`, `/api`, `/ar/api`. The only Umbraco surface endpoint visible is `umbraco/surface/RatingUpdate/sendRate` (ratings, not content) — it and every other `/umbraco/`, `/surface/`, `/api/`, `/backoffice/` endpoint are **never used** by any script.
- TLS verifies cleanly without `-k` (DigiCert Global G2, CN=`*.saac.gov.sa`, `ssl_verify_result=0`); no cookies or special headers are needed beyond the honest `User-Agent: t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)`. Rate: 1–2 s per-host delay, concurrency 1, honor `Retry-After` on 429/503. All fetched paths are robots-allowed (RFC 9309 longest-match); re-audit if robots.txt or the site policies change. The bawadir.io aggregator is ToS-disabled (its 13-news snapshot is descriptive metadata only, with official `www.saac.gov.sa` source links) and is not the coverage basis for `auth:saac` — prefer direct official checks.

## Limits

- Both pages are large (~1 MB each) but fully static; do not rely on JS pagination or `?page=` parameters.
- News card dates are Hijri (`data-date`) plus Arabic Gregorian display text (`data-display-date`); detail-page timestamps are last-modified `DD-MM-YYYY`.
- Document titles must be paired from the card `h3`, not from the generic anchor text `عرض`.
- No public feed/JSON API and `sitemap.xml` does not list document PDFs; `www.` must be followed/redirected to the apex domain.

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id saac --live
```
