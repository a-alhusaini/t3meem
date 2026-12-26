# SAAC — المركز السعودي للاعتماد (saac.gov.sa)

## Approach

`saac` has no dedicated circulars section and no RSS/Atom/JSON feed. The best official method is `html-section`: fetch two static, server-rendered HTML pages in one request each, using the site's canonical apex host `https://saac.gov.sa` (the `www.` host 301-redirects to it) and a browser `User-Agent`:

1. **Announcements / news** — `https://saac.gov.sa/ar/media-center/news/` (~941 KB, HTTP 200). All 151 announcement cards are embedded in the HTML as `.news-card-item` elements with `data-title`, `data-date` (Hijri), `data-display-date` (Arabic Gregorian), `data-desc` and a link to `/ar/media-center/news/<id>/`. Pagination (15 per page), sorting and search run only in the browser, so one request returns the whole archive.
2. **Regulations / policies / documents library** — `https://saac.gov.sa/ar/knowledge/` (~1 MB, HTTP 200). All library tabs are static in the same HTML; 67 unique PDF files under `/media/<hash>/<file>.pdf` are linked from card blocks where the `h3` gives the Arabic/English document title and the anchor text is just `عرض`.

## Evidence

- `news/` listing: 151 unique `/ar/media-center/news/<id>/` links (ids 1–161 with gaps). Latest `/news/161/` = «المملكة ترأس الاجتماع السنوي الرابع للجمعية العمومية للمنتدى الإسلامي لجهات اعتماد الحلال IFHAB», `data-date="1448-07-06"`, `data-display-date="15 ديسمبر 2026"`. Detail pages like `/news/1/` carry the title and a last-modified timestamp in `DD-MM-YYYY` form (e.g. `06-05-2026`), not always a publication date.
- `knowledge/` listing: 67 unique PDF links, including «لائحة اعتماد جهات تقويم المطابقة المقابل المالي الجديد» at `/media/odrib42y/...pdf` (verified `200 application/pdf`, 563,313 bytes), policies (`a-02-11`, `a-06-03`, ...), accreditation guides and ISO transition plans (`saac-transition-plan-for-iso-9001_2026.pdf`, `14001-2026-الخطة-الانتقالية.pdf`).
- `https://saac.gov.sa/sitemap.xml` returns 200 with 501 page URLs (news, articles, static pages) but no PDFs.
- `robots.txt` disallows `/api/`, `/umbraco/`, `/backoffice/`, `/surface/` and points to the sitemap.
- Feeds/API probes all 404: `/ar/rss`, `/ar/feed`, `/feed`, `/rss`, `/rss.xml`, `/atom.xml`, `/ar/media-center/news/rss`, `/ar/media-center/news/feed`, `/ar/knowledge/rss`, `/ar/knowledge/feed`, `/api`, `/ar/api`. The only Umbraco surface endpoint visible is `umbraco/surface/RatingUpdate/sendRate` (ratings, not content).
- TLS works without `-k`; no cookies or special headers are needed beyond `User-Agent: Mozilla/5.0`.

## Limits

- Both pages are large (~1 MB each) but fully static; do not rely on JS pagination or `?page=` parameters.
- News card dates are Hijri (`data-date`) plus Arabic Gregorian display text (`data-display-date`); detail-page timestamps are last-modified `DD-MM-YYYY`.
- Document titles must be paired from the card `h3`, not from the generic anchor text `عرض`.
- No public feed/JSON API and `sitemap.xml` does not list document PDFs; `www.` must be followed/redirected to the apex domain.

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id saac --live
```
