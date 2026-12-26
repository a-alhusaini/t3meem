# NCOSH (المجلس الوطني للسلامة والصحة المهنية) — `ncosh`

## Approach

Use **html-section** against the official site `https://ncosh.gov.sa`:

1. **Primary — regulations/circulars section (HTML, static):**
   `https://ncosh.gov.sa/ar/knowledge-center/rules-regulations/administrative-systems/`
   This single page lists **38 cards**, each with an Arabic `h3` title, a description paragraph, and a direct PDF link (`/media/<id>/<filename>.pdf`). It includes the council's circulars, ministerial decisions, regulations, and guides, e.g.:
   - `تعميم-إطار-حوكمة-السلامة-والصحة-المهنية-على-المستوى-الوطني-3.pdf`
   - `قرار-وزاري-رقم-161238-اعتماد-لائحة-السلامة-والصحة-المهنية.pdf`
   - `قرار-وزاري-رقم-3337-حظر-العمل-تحت-اشعة-الشمس.pdf`
   - `قرار-وزاري-رقم-1559-حظر-العمل-تحت-اشعة-الشمس.pdf`
   - `تنظيم-المجلس-الوطني-للسلامة-والصحة-المهنية-1.pdf`
   No JavaScript, cookies, or special API are needed; links are mixed relative and absolute and Arabic filenames are percent-encoded.

2. **Announcements — news listing (HTML, paginated):**
   `https://ncosh.gov.sa/ar/media-center/news/`
   10 items per page with Arabic publish dates and links `/ar/media-center/news/<slug>/`; archive pages use `?pageNo=1..4` (about 39 articles). Example:
   `https://ncosh.gov.sa/ar/media-center/news/mesbar-bulletin-second-edition-2026/`

3. **Discovery aid — sitemap:**
   `https://ncosh.gov.sa/sitemap.xml` (HTTP 200, `application/xml`, ~160 KB, 512 `<loc>` entries) lists news articles and regulation detail pages (39 detail pages under `/ar/knowledge-center/rules-regulations/administrative-systems/`). It does **not** list PDF files themselves. `robots.txt` allows everything but points its Sitemap line at the old host `webstg.ncosh.gov.sa`; the real sitemap is at the root of `ncosh.gov.sa`.

## Evidence (live check 2026-12-26)

- `https://ncosh.gov.sa/ar` → 200, ~226 KB static HTML with section links.
- `.../rules-regulations/administrative-systems/` → 200, ~225 KB HTML, 38 unique `.pdf` links and Arabic titles/descriptions.
- Sample PDF `https://ncosh.gov.sa/media/hird1pnm/تعميم-إطار-حوكمة-السلامة-والصحة-المهنية-على-المستوى-الوطني-3.pdf` → 200 `application/pdf`, 6,420,005 bytes, 23 pages.
- `.../media-center/news/` → 200, ~202 KB HTML, 10 cards per page, pagination `?pageNo=1..4`, dates like «نشر في يوم 29 نوفمبر 2026».
- No RSS/Atom `<link>` in pages, `/rss` and `/ar/rss` return 404, and no JSON/API endpoint is referenced.

## TLS and headers

The server certificate chain is incomplete: plain `curl` fails with exit code 60 (`unable to get local issuer certificate`). **Do not use `curl -k` and do not silently disable verification.** Prefer pinning the missing intermediate certificate or the correct CA bundle; if any `tls_insecure` condition ever occurs, it must be logged in reports, never silent. No special headers are mandatory: the honest descriptive UA `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)` is used (no browser-UA impersonation), and `common.fetch_page` enforces robots.txt (RFC 9309) and per-host polite delays programmatically. ncosh.gov.sa's robots.txt allows everything (`User-agent: * / Allow: /`, no Crawl-delay), so the current fetch paths are permitted.

## Compliance (link-only archive)

NCOSH terms forbid copying/publishing site content to the public or commercial use without prior written permission (ownership clause; contact **OSHcare@ncosh.gov.sa**, terms last modified 2025-12-03 — re-audit on change). Therefore:

- Archive records are **link-only**: official source link + metadata + attribution to «المجلس الوطني للسلامة والصحة المهنية»; never re-host full PDFs (`/media/`, 38 links) or HTML snapshots publicly without prior written consent.
- Keep requests low (~5 HTML/XML fetches per cycle: 3 sources + 2 tracking pages, cache 900s, retries=1, sequential per authority), cap discovered pages/links, and do not expand the 512-entry sitemap into a repeated full crawl.
- Rely on the official source ncosh.gov.sa and the manual ledger — the bawadir.io aggregator is disabled for ToS reasons (§8(a)/(b)) and its snapshot is not a source.

## Limits

- There is no separate "circulars" page; circulars/decisions/regulations live inside the administrative-systems page and some announcements appear only in news.
- The administrative-systems page renders all 38 cards at once with no dates on cards; read dates from the PDF itself if needed.
- News pagination must be walked with `?pageNo=1..4`; dates are Arabic textual dates.
- Sitemap omits PDFs and its robots.txt Sitemap host is stale.

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id ncosh --live
```
