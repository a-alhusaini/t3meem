# GOSI — المؤسسة العامة للتأمينات الاجتماعية (`gosi`)

## Approach

Use the official CMS JSON API backing the GOSI website instead of scraping the
Angular shell:

- Primary: `https://cmsapi.gosi.gov.sa/api/SharePoint/GetAllNewsList?lang=ar`
  (all 381 current news/announcement/circular items in one ~195 KB JSON response).
- Fast check: `https://cmsapi.gosi.gov.sa/api/SharePoint/GetHomeNewsList?lang=ar`
  (latest 5 items).
- Full article body: `https://cmsapi.gosi.gov.sa/api/SharePoint/GetNewsContent?lang=ar&pageName=<PageName>`
  (`PageContent` HTML).
- Media releases with PDFs: `https://cmsapi.gosi.gov.sa/api/SharePoint/GetMediaReleasesList?lang=ar`.

No custom headers, API key, or TLS fallback are required (HTTP/2 200 via
Cloudflare). The old site `https://www.gosi.gov.sa/` and its news/regulations
routes return only a ~14.5 KB SPA HTML shell and load content from this API.

## Evidence

Sample response fields from `GetAllNewsList?lang=ar`:

- Top-level: `NewsList`, `DisplayTitle`, `ItemsCount` (390), `ItemsPerPage` (0),
  `LastPublishedDate`, `ReturnCode`, `Message`.
- Item: `ID`, `Title`, `ArticleAbstract`, `ArticleDate` (`YYYY-MM-DD`),
  `PageName`, `ArticleUrlImage`.
- Latest item (2026-12-24, `PageName=024122026`):
  «التأمينات الاجتماعية: اللجنة الوزارية تعتمد معايير استحقاق القطاعات والمنشآت
  لدعم أجور السعوديين عبر نظام "ساند"…» — directly relevant to establishment
  circulars. Other recent examples: `24122026`, `002412202600`, `0024122026`,
  `0002122026`.
- Article URLs:
  - Old site (SPA): `https://www.gosi.gov.sa/ar/MediaCenter/News/NewsDetails/1/<PageName>`
    e.g. <https://www.gosi.gov.sa/ar/MediaCenter/News/NewsDetails/1/0002122026>
  - New official Next.js site (SSR): `https://beta.gosi.gov.sa/news/<PageName>`
    e.g. <https://beta.gosi.gov.sa/news/0002122026>
- `GetNewsContent?lang=ar&pageName=0002122026` returns the article HTML in
  `PageContent`.
- `GetMediaReleasesList?lang=ar` returns 3 releases with `PdfUrl` on
  `cmsgosi.gosi.gov.sa` (e.g. `OccupationalSafetyandHealthv3.pdf`, HTTP 200 PDF).
- Keyword scan of the news JSON finds circular/instruction-related items
  (`تعميم`/`آلية`/`ضوابط`/`قرار`/`تعليمات`) among 381 rows, e.g. flexible-work
  registration mechanism (`28052024`) and recent establishment-support criteria
  (`024122026`).

## Limits

- Circulars are published inside news/announcements, not a dedicated circulars
  section; filter titles/abstracts by keywords (`تعميم`, `تعاميم`, `آلية`,
  `ضوابط`, `قرار`, `تعليمات`, `circular`, `guidance`).
- `GetAllNewsList` has no pagination (`ItemsPerPage=0`) and returns all items at
  once; `ItemsCount=390` vs 381 returned, and `lang=en` returns 319 items.
- No RSS/Atom feed exists. Sitemaps (`https://www.gosi.gov.sa/assets/sitemap.xml`
  with 47 static EN URLs; `https://beta.gosi.gov.sa/sitemap.xml` with 182 static
  URLs) do not list news/circulars.
- Old-site detail pages are empty SPA shells; use `GetNewsContent` or
  `beta.gosi.gov.sa/news/<PageName>` for full text.
- Cloudflare-fronted API returns `200` without special headers; respect polite
  scheduling and caching (responses include `cache-control: max-age=14400`).

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id gosi --live
```
