# mewa — وزارة البيئة والمياه والزراعة

## Approach

The official site `https://www.mewa.gov.sa/` is a SharePoint/DGA portal with **no dedicated circulars («تعاميم») section**. Regulatory circulars, executive-regulation updates, consultations, and announcements are published under **الإعلانات** (`/ar/MediaCenter/Ads`), with additional regulatory news under **الأخبار والأحداث** (`/ar/MediaCenter/News/Pages/Home.aspx`).

The best machine-readable official method is the **SharePoint RSS feed** for the Ads list, linked from the Ads page itself:

```
https://www.mewa.gov.sa/_layouts/15/feed.aspx?xsl=1&web=%2Far%2FMediaCenter%2FAds&page=4cac5af2-c1f9-4e28-9ee4-29aff00c35d6&wp=8a59ae3c-f2d3-4bca-ba28-2b01b5af8c2a&pageurl=%2Far%2FMediaCenter%2FAds%2FPages%2Fdefault%2Easpx
```

It returns RSS 2.0 with 15 items, each with `<title>`, `<link>` (detail page) and `<pubDate>` (Gregorian date). No special headers, no WAF, TLS validates normally (`tls_insecure=false`).

Fallbacks / complementary official URLs:
- `https://www.mewa.gov.sa/ar/MediaCenter/Ads/Pages/default.aspx` — static HTML listing of the same 15 Ads with Hijri dates; ASP.NET PostBack pager.
- `https://www.mewa.gov.sa/ar/MediaCenter/News/Pages/Home.aspx` — static HTML listing, 12 news/announcement cards on page 1 with Hijri dates; PostBack pager.
- `https://www.mewa.gov.sa/sitemap.xml` — announced in `robots.txt`, 2,681 URLs (1,721 Arabic news, 440 English news, 81 Ads, 120 events) with `lastmod`; good for discovering new detail pages.

## Evidence (live check 2026-12-26)

- `https://www.mewa.gov.sa/` → HTTP 200 (~279 KB); `/ar/` → 301 to root.
- `robots.txt` → 200; declares `Sitemap: https://www.mewa.gov.sa/sitemap.xml`; disallows `*feed.aspx*`, `*DispForm.aspx*`, `/_vti_bin/`, `/_catalogs/`.
- Ads RSS feed → HTTP 200, `text/xml`, 15 items, e.g.:
  - مشروع دليل الرقابة الفنية على التعاونيات الزراعية في المملكة العربية السعودية — 2026-12-03
  - مشروع الإطار التنظيمي لبرنامج البيئة التنظيمية التجريبية — 2026-11-17
  - تحديث اللائحة التنفيذية للمناطق المحمية — 2026-10-07
  - اللائحة التنفيذية لحساب التعويضات عن الأضرار البيئية — 2026-09-29
  - تحديث تصنيف مخالفات نظام الزراعة والعقوبات — 2026-09-16
  - الوزارة تعتمد تعديل ثلاث مواد في اللائحة التنفيذية لنظام الزراعة — 2026-07-01
- Ads HTML page → HTTP 200 (~265 KB), 15 detail links under `/ar/MediaCenter/Ads/Pages/*.aspx`.
- News Home → HTTP 200 (~295 KB), 12 cards; pager uses `__doPostBack` with page numbers 1–5 and `...`.
- `sitemap.xml` → HTTP 200, `text/xml`, ~408 KB, 2,681 `<loc>` entries.
- Internal search `/ar/Search/Pages/default.aspx?k=تعميم` → 200 but results are loaded dynamically; no static circular list.
- `/_api/web` and `/_api/search/query` → return the HTML homepage (no public JSON API). No RSS/Atom feed exists for the News page.

## Limits

- No dedicated «تعاميم» section; circular-like material appears as Ads/announcements and occasionally News, so manual relevance filtering is required.
- Ads RSS is capped at the latest 15 items; Ads HTML pager uses PostBack, not GET pages.
- `robots.txt` disallows `*feed.aspx*`: for strict robots compliance, schedule the Ads HTML listing (and sitemap) instead of the feed; the feed remains the official RSS exposed by the page.
- News listing shows only 12 items per page and pagination is PostBack-only; use page 1 + `sitemap.xml` for discovery.
- HTML dates are Hijri; RSS `pubDate` is Gregorian `YYYY-MM-DD`.
- Detail pages are static HTML; no JSON API and generally no attached PDF for regulation announcements.

## Proof command

```sh
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id mewa --live
```
