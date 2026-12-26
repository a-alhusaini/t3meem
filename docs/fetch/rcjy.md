# RCJY (rcjy) — الهيئة الملكية للجبيل وينبع

## Approach

The official site `https://www.rcjy.gov.sa/ar/` is a Liferay portal that
server-renders its sections as regular HTML (`GET`, HTTP 200, valid TLS,
no special headers or cookies needed). The best official fetch method is
`html-section` over two sections:

1. **Regulations:** `https://www.rcjy.gov.sa/ar/rules-and-regulations`
   (الأنظمة واللوائح) lists regulation cards with an `h2` title, a
   `لوائح` tag, and a Liferay Documents PDF link under `/documents/` —
   **robots-disallowed: never fetch, download, or re-host it** (see Limits).
2. **Announcements / press releases:** `https://www.rcjy.gov.sa/ar/news`
   (البيانات الصحفية) lists dated `.journal-content-article` cards with
   `data-analytics-asset-title`, an English month-date string
   (e.g. `Sep 9, 2026`), a `أخبار` tag, and `/ar/w/news/<slug>` detail links.

There is no useful RSS/Atom feed, no public JSON/Headless API, and the
sitemap only lists static pages, so `html-section` is the most direct and
reliable official method.

## Evidence / discovered links

Live check 2026-12-26:

- `https://www.rcjy.gov.sa/ar/rules-and-regulations` — HTTP 200, ~221 KB,
  one regulation card:
  - Title: `لائحة الجزاءات عن المخالفات البلدية لمدن الهيئة الملكية 2024 - نهائي`
  - Tag: `لوائح`
  - PDF: `https://www.rcjy.gov.sa/documents/5272171/5276821/%D9%84%D8%A7%D8%A6%D8%AD%D8%A9%20%D8%A7%D9%84%D8%AC%D8%B2%D8%A7%D8%A1%D8%A7%D8%AA%20%D8%B9%D9%86%20%D8%A7%D9%84%D9%85%D8%AE%D8%A7%D9%84%D9%81%D8%A7%D8%AA%20%D8%A7%D9%84%D8%A8%D9%84%D8%AF%D9%8A%D8%A9%20%D9%84%D9%85%D8%AF%D9%86%20%D8%A7%D9%84%D9%87%D9%8A%D8%A6%D8%A9%20%D8%A7%D9%84%D9%85%D9%84%D9%83%D9%8A%D8%A9%202024%20-%20%D9%86%D9%87%D8%A7%D8%A6%D9%8A%20(1).pdf/170b6134-efa1-32b8-293e-8ae1f25c01da`
- `https://www.rcjy.gov.sa/ar/news` — HTTP 200, ~238 KB, 7 press-release
  cards. Sample detail links:
  - `https://www.rcjy.gov.sa/ar/w/news/the-rcjy-participates-in-the-world-defence-exhibition-2026` (Feb 12, 2026)
  - `https://www.rcjy.gov.sa/ar/w/news/industrial-deals-multi-sector-milestones-shape-rcjy-q1-performance` (Apr 16, 2026)
  - `https://www.rcjy.gov.sa/ar/w/news/fawzi-alsaeedi-appointed-ceo-of-jazan-city-for-primary-and-downstream-industries` (Sep 9, 2026)
  - `https://www.rcjy.gov.sa/ar/w/news/international-conference-on-learning-cities-in-jubail-industrial-city` (Dec 16, 2025)
- English mirrors `/en/rules-and-regulations` and `/en/news` also return 200.
- `robots.txt` (archived snapshot, stable 2026-02-01 → 2026-05-01) disallows
  `/documents/*`, `/w/*`, `/web/rcjy-internet/*` and Liferay portals
  (`/c/`, `/delegate/`, `/group/` …), sets no `Crawl-delay`, and declares
  `Sitemap: https://www.rcjy.gov.sa/sitemap.xml`. The active fetch paths
  (`/ar/`, `/ar/rules-and-regulations`, `/ar/news`, `/ar/w/news/<slug>`) are
  allowed. During the Dec 2026 audit the live site returned HTTP 503 for all
  requests (including robots.txt), so this description relies on the archived
  snapshot; re-fetch the live robots.txt manually once the 503 clears and
  re-check the terms for new rules.
- `sitemap.xml` is a Liferay sitemapindex with 62 child sitemaps listing 88
  static page URLs (including `/rules-and-regulations` and `/news`), but it
  does **not** list dynamic news detail URLs or `/documents/...` file links.
- No feeds: `/rss.xml`, `/news/rss`, `/atom.xml` return 404.
- No public API: `/o/headless-delivery/v1.0/...` and `/api/jsonws` return 403.
- TLS verified normally (`ssl_verify_result=0`, HSTS present); no custom
  `User-Agent` or headers required.

## Limits

- No dedicated circulars section (`/ar/circulars` and `/ar/announcements`
  return 404 or time out); regulations currently contain a single PDF.
- `/ar/news` is a general press-release section (7 cards, no pagination
  controls); filter cards by regulatory/circular keywords before adding.
- Some static paths are slow and time out (e.g. `/ar/site-map`,
  `/ar/consultations`, `/ar/versions`); the two profile URLs consistently
  return 200, so use a 30–40s timeout and one retry.
- Document links are relative under `/documents/...`, include the Arabic
  filename followed by `.pdf/<uuid>`, and appear twice per card
  (`تحميل` + `معاينة`). **Do NOT fetch or follow them** — `/documents/*` is
  robots-disallowed and is also hard-blocked by `blocked_url_prefixes` in
  `_data/compliance_blocklist.json`. Warn users away from both «تحميل» and
  «معاينة» buttons and never follow the PDF link automatically or manually
  through `/documents/`. Record the document's existence as descriptive
  metadata only.
- No public re-hosting or mirroring of rcjy PDFs or full HTML snapshots
  without prior written permission from the authority (its terms forbid
  transferring/copying content). Archive records stay link-only: metadata,
  a short quote, the official source link, attribution, and no implied
  official endorsement or iframe framing.
- No insecure TLS fallback for rcjy: `insecure_fallback` must stay off
  (no silent fall back to `curl -k` on TLS errors).

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id rcjy --live
```
