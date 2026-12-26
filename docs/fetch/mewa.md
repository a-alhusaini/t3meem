# mewa — وزارة البيئة والمياه والزراعة

## Approach (compliant, link-only)

The official site `https://www.mewa.gov.sa/` is a SharePoint/DGA portal with **no dedicated circulars («تعاميم») section**. Regulatory circulars, executive-regulation updates, consultations, and announcements are published under **الإعلانات** (`/ar/MediaCenter/Ads`).

`robots.txt` explicitly declares **`Disallow: *feed.aspx*`** (and `*DispForm.aspx*`, `/_vti_bin/`, `/_catalogs/`), so the SharePoint RSS feed is **banned and permanently disabled** (kept only in `discovered.disabled_urls` for evidence; no script fetches it).

The compliant primary sources — all allowed by robots.txt under RFC 9309 — are:

1. `https://www.mewa.gov.sa/ar/MediaCenter/Ads/Pages/default.aspx` — static HTML listing of the latest 15 Ads/regulations (Hijri dates, title, detail link `/ar/MediaCenter/Ads/Pages/<slug>.aspx`; PostBack pager).
2. `https://www.mewa.gov.sa/ar/MediaCenter/News/Pages/Home.aspx` — static HTML listing, 12 news/announcement cards on page 1 with Hijri dates (PostBack pager).
3. `https://www.mewa.gov.sa/sitemap.xml` — announced in `robots.txt`, 2,681 URLs (1,721 Arabic news, 440 English news, 81 Ads, 120 events) with `lastmod`; fetched only when discovery is needed, with a longer cache.

Strategy: `html-listing`. No `/_layouts/`, `/_api`, `/_vti_bin/`, `/_next/data`, Strapi, PDF downloads, or search proxies are used.

## Compliance rules for this site

- **Robots enforcement**: every fetch goes through `common.fetch_page`, which evaluates `robots.txt` with the honest UA `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)` (RFC 9309 longest-match, per-host polite delay, Crawl-delay respected); disallowed/unavailable robots block the request and are logged.
- **TLS**: strict verification (mewa verifies normally, `tls_insecure=false`); no `curl -k` / silent insecure fallback; no browser-UA/header impersonation; no WAF/CAPTCHA/login bypass.
- **Link-only archive**: the site's terms forbid copying/re-publishing portal content without permission. Archive records for any mewa item must contain only title, date, the official source link, and explicit attribution to وزارة البيئة والمياه والزراعة. **Never** re-host PDFs, HTML snapshots, or images publicly, and never re-add `pdf`/`html`/`img` fields (`sync_originals`/`auto_ingest`/`uqn_issue` must stay off for mewa). Sharing official links is permitted «بشرط عدم إساءة استخدامها»; no commercial use or modification.
- **Rate**: modest cadence (~4 profile requests + up to two discovery links per cycle), 900s cache, retries=1, per-host rate limiting; avoid duplicate fetches between `inspect_websites.py` and `probe_authorities.py`.
- **Monitoring**: re-audit if `robots.txt`, the terms-of-use pages, or mewa archiving/attachments change.

## Evidence (live check 2026-12-26)

- `https://www.mewa.gov.sa/` → HTTP 200 (~279 KB); `/ar/` → 301 to root.
- `robots.txt` → 200; declares `Sitemap: https://www.mewa.gov.sa/sitemap.xml`; disallows `*feed.aspx*`, `*DispForm.aspx*`, `/_vti_bin/`, `/_catalogs/`.
- Ads HTML page → HTTP 200 (~265 KB), 15 detail links under `/ar/MediaCenter/Ads/Pages/*.aspx`, e.g.:
  - مشروع دليل الرقابة الفنية على التعاونيات الزراعية في المملكة العربية السعودية — 2026-12-03
  - مشروع الإطار التنظيمي لبرنامج البيئة التنظيمية التجريبية — 2026-11-17
  - تحديث اللائحة التنفيذية للمناطق المحمية — 2026-10-07
  - اللائحة التنفيذية لحساب التعويضات عن الأضرار البيئية — 2026-09-29
  - تحديث تصنيف مخالفات نظام الزراعة والعقوبات — 2026-09-16
- News Home → HTTP 200 (~295 KB), 12 cards; pager uses `__doPostBack` with page numbers 1–5 and `...`.
- `sitemap.xml` → HTTP 200, `text/xml`, ~408 KB, 2,681 `<loc>` entries.
- Internal search `/ar/Search/Pages/default.aspx?k=تعميم` → 200 but results load dynamically; no static circular list.
- `/_api/web` and `/_api/search/query` → return the HTML homepage (no public JSON API).
- The former SharePoint feed `/_layouts/15/feed.aspx?...` returned RSS 2.0 (15 items) but is **robots-disallowed and disabled**; it is listed in `discovered.disabled_urls` and must never be fetched again.

## Limits

- No dedicated «تعاميم» section; circular-like material appears as Ads/announcements and occasionally News, so manual relevance filtering is required.
- Ads HTML pager uses PostBack, not GET pages; use page 1 + `sitemap.xml` for discovery.
- News listing shows only 12 items per page; pagination is PostBack-only.
- HTML dates are Hijri (no Gregorian `pubDate` source is used now that the feed is disabled); normalize dates for archive metadata.
- Detail pages are static HTML; generally no attached PDF — do not download attachments regardless.

## Proof command

```sh
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id mewa --live
```
