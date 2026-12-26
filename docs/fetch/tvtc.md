# TVTC — المؤسسة العامة للتدريب التقني والمهني (`tvtc`)

**Listing:** https://tvtc.gov.sa/ar

## Approach

The live TVTC site runs on SharePoint. The Media Center "Circulars" page
`/ar/MediaCenter/Circulars/Pages/default.aspx` exists but is currently empty
(`لا يوجد بيانات`). The populated official circulars section is the Human
Resources "التعاميم" page:

- https://tvtc.gov.sa/ar/Departments/tvtcdepartments/hr/Pages/Regulations.aspx

That page renders a SharePoint document library via JavaScript from an embedded
`WPQ1ListData` JSON object (30 rows per page, `NextHref` for pages 2–3, 73 items
total). The cleanest fetch is the official SharePoint REST endpoint for the same
folder, which returns **all 73 files in one JSON request** with no pagination
and no special cookies:

```
GET https://tvtc.gov.sa/ar/Departments/tvtcdepartments/hr/_api/web/GetFolderByServerRelativeUrl(%27%2Far%2FDepartments%2Ftvtcdepartments%2Fhr%2FDocuments%27)/files
Accept: application/json;odata=nometadata
```

The `Accept` header is **required**: without it the same URL returns an Atom XML
feed (`application/atom+xml`, ~657 KB) instead of JSON.

Secondary source for administrative announcements/circulars outside HR:
https://tvtc.gov.sa/ar/MediaCenter/Elan/Pages/default.aspx (8 dated
announcements on page 1; detail pages such as `job.aspx` / `Announcement1.aspx`
link to PDFs under `/ar/MediaCenter/Elan/Documents/`).

## Evidence / discovered data

Live proof (2026-12-26):

- REST API: HTTP 200, `application/json;odata=nometadata`, 94,171 bytes,
  `value` length **73** (72 PDFs + 1 docx), no `odata.nextLink`.
- Fields per item: `Name`, `Title`, `ServerRelativeUrl`, `TimeCreated`,
  `TimeLastModified`, `Length`, `UniqueId`.
- Sample items:
  - `معايير وضوابط مكافأة التميز لأعضاء هيئة التدريب.pdf` — 2026-12-09, 1,352,319 bytes
  - `تعميم ضوابط شغل الوظائف وترقيات المدربين لعام 1441هـ.PDF` — 2025-05-20, 617,706 bytes
  - `الحفاظ على سرية تداول الوثائق الرسمية.pdf` — 2025-03-06, 96,674 bytes
  - `تعميم حيث ان إدارة الخدمات المالية البشرية...pdf`
- Sample PDF download: `https://tvtc.gov.sa` + encoded `ServerRelativeUrl`
  returns HTTP 200 `application/pdf` (1,852,319 bytes, valid PDF 1.7).
- HR HTML page: HTTP 200, 132,553 bytes, `WPQ1ListData` has 30 rows on page 1
  (`FirstRow=1`, `LastRow=30`) with `NextHref`; `PageFirstRow=31` returns rows
  31–60; remaining page has 13 rows (73 total).
- No RSS/Atom feed of circulars: `/_api/web` reports `AllowRssFeeds=false`,
  `/ar/rss` and `/en/rss` return HTTP 404, `/_layouts/15/RssFeed.aspx` is an
  empty generic SharePoint page.
- Sitemap `https://tvtc.gov.sa/ar/Documents/sitemap_ar-V3.xml` (HTTP 200,
  `text/xml`, 133 URLs) does not include this circulars page or the PDFs.
- SharePoint search `/_api/search/query` and `$select` on list `items` return
  HTTP 403; `GetFolderByServerRelativeUrl(...)/files` works anonymously.
- Related official folders: `tadreeb/Documents/اللوائح و التعاميم` (7 regulation
  files) and `Investment` document library (3 regulations, 7 items).

## Compliance (link-only)

- **Link-only archive**: keep metadata (name, dates, `ServerRelativeUrl`, length)
  plus short excerpts only; store the official source link with explicit
  attribution «المؤسسة العامة للتدريب التقني والمهني (TVTC)». **Never download or
  re-host the full PDFs/HTML** (including the 72 HR PDFs or full-page snapshots)
  publicly without written permission — the open-data policy covers datasets, not
  PDF circulars. Sample-download evidence above is diagnostic only; no
  sync_originals/auto_ingest pipeline applies to `tvtc`.
- **Polite fetching**: exactly the 3 profile sources per cycle (one REST call
  returns all 73 items, no pagination), 900 s cache, `retries=1`, max 2 discovered
  pages, honest UA `t3meem-archive/1.0`, strict TLS (no `-k`), per-host polite
  delay, no concurrent requests to the same host, and do **not** fetch
  `SiteMap.aspx` as a feed or call `/_api/search/query` (403) / admin endpoints.
- **robots.txt**: `https://tvtc.gov.sa/robots.txt` returns HTTP 404 → per RFC 9309
  there are no Allow/Disallow/Crawl-delay rules; enforcement still runs through
  `common.fetch_page`. Re-check robots/terms/open-data policy periodically (last
  audit 2026-12-26).

## Limits

- `TimeLastModified` / `TimeCreated` are SharePoint upload/modify dates, not the
  circular issuance date (most legacy files were bulk-uploaded on 2023-05-18).
  Extract the real date from the PDF text or the circular number/year in the
  title.
- The HR folder covers HR-related circulars only; other departments publish in
  their own subsites (e.g. Tadreeb, Investment) or as Media Center
  announcements.
- The `Accept: application/json;odata=nometadata` header is mandatory for JSON;
  `$select`/`$filter`/`$orderby` on the list `items` endpoint return HTTP 403,
  so fetch the full list and filter/sort locally.
- One near-duplicate file exists (`..._compressed.pdf`); dedupe by title/hash.
- No WAF or special cookies observed; TLS verifies normally. Missing pages can
  return a soft-404 HTML page with HTTP 200.

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id tvtc --live
```
