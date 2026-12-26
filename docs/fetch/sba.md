# SBA — الهيئة السعودية للمحامين (`sba`)

## Approach

Use the official JSON API backing the Saudi Bar Association website:
`https://api.sba.gov.sa`, discovered in the site's own JavaScript bundle
`/assets/endpoints-BNI_EvB-.js`. The public site (`https://sba.gov.sa/`) is a
client-rendered React SPA whose every route returns the same ~6.9 KB HTML shell,
so scraping its pages yields no circular content.

Primary endpoints:

- List (all news/announcements, newest first):
  `https://api.sba.gov.sa/api/news?page=1&pageSize=100`
- Keyword search:
  `https://api.sba.gov.sa/api/news/search?q=%D8%AA%D8%B9%D8%A7%D9%85%D9%8A%D9%85`
  (e.g. `q=تعاميم`; `q` is required, otherwise HTTP 400).
- Full item by id:
  `https://api.sba.gov.sa/api/news/<id>`
  e.g. `https://api.sba.gov.sa/api/news/cb72a047-c51a-4a71-b1e1-c11303bb214d`

No API key, custom headers, or TLS fallback are needed: HTTPS uses a valid
certificate (verified curl returns HTTP 200), and requests work with plain
`curl`/`fetch_page`.

Official regulations/statutes are separate static PDFs linked from
`/ar/digital-library/regulations` inside the compiled JS bundle, e.g.:

- `https://sba.gov.sa/docs/law-of-practice.pdf` (HTTP 200, PDF, 15 pages)
- `https://sba.gov.sa/docs/executive-regulation-law-of-practice.pdf`
- `https://sba.gov.sa/docs/professional-conduct-rules.pdf`

There are 11 such PDFs (`/docs/sba-organization.pdf`, `membership-regulation.pdf`,
`lawyers-committees-regulation.pdf`, `legal-training-rules.pdf`,
`document-attestation-rules.pdf`, `legal-volunteering-regulation.pdf`,
`legal-entity-licensing-policy.pdf`, `training-plan-templates-law-firms.pdf`).

## Evidence

`curl -sS -D - 'https://api.sba.gov.sa/api/news?page=1&pageSize=100'` returns
`content-type: application/json; charset=utf-8`, HTTP 200, with this shape:

- Envelope: `success`, `data`.
- Pagination: `page`, `pageSize`, `totalCount` (1238), `totalPages`.
  Default `pageSize=12` gives 104 pages; `pageSize=100` gives 13 pages.
- Items (`data.items[]`): `id`, `titleAr`, `titleEn`, `publishedDate`
  (`YYYY-MM-DD`), `contentAr`, `contentEn`, `imageUrl`, `imageUrls`.
- Date range: newest `2026-12-20`, oldest `2017-01-12` (1238 items total).
- Keyword scan of all items finds 73 matches for
  `تعميم|تعاميم|برقية|آلية|ضوابط|توجيه|تعليمات` in title/content.

Search endpoint evidence: `/api/news/search?q=تعاميم` returns `totalCount: 3`
with items having `newsId`, `titleAr`, `titleEn`, `snippet` (with `<mark>`),
`matchedLang`, `priorityTier`, `publishedDate`. Examples:

- `2018-09-01` — «تتيح الهيئة السعودية للمحامين الاطلاع على تشريعات مهنة
  المحاماة، والتعاميم ذات الصلة الصادرة من وزارة العدل»
  (`newsId=21d0ce36-956b-453d-a2f3-7fb256c2f318`).
- `2019-03-03` — «هيئة المحامين تطلق 12 برنامجاً لمركز الدراسات والبحوث»
  (`newsId=47cdb563-fcc5-45f2-aaea-4e853db3c184`).

Latest item (`2026-12-20`, id `cb72a047-c51a-4a71-b1e1-c11303bb214d`):
«وزير العدل يستعرض توجهات تطوير قطاع المحاماة ويدشّن عددًا من المشاريع
والخدمات». Public SPA article URL:
`https://sba.gov.sa/ar/media-center/news/<id>` (rendered from this API).

Absent/other methods checked:

- No RSS/Atom feed found (`discovered.feeds: []`).
- `https://sba.gov.sa/robots.txt` is `User-agent: * / Allow: /`.
- `https://sba.gov.sa/sitemap.xml` and `sitemap_index.xml` return the 6991-byte
  SPA HTML shell, not XML.
- `/ar/media-center/news`, `/ar/media-center/news/<id>`, and
  `/ar/digital-library/regulations` all return the same empty SPA shell.

## Limits

- Circulars/instructions are published as news/announcements rather than a
  dedicated circulars section; filter titles/content by keywords such as
  `تعميم`, `تعاميم`, `ضوابط`, `آلية`, `قرار`, `تعليمات`, `circular`, `guidance`.
- The list endpoint is paginated (`page`, `pageSize`); use `pageSize=100` to
  reduce requests and page through `1..totalPages` politely.
- `/api/news/search` requires `q` and returns `400` without it; it searches text
  and is useful for targeted lookups but not as a complete listing.
- The regulations page is a static list of `/docs/*.pdf` files baked into the JS
  bundle (no API). Per site ToS these files must be treated as **link-only**:
  record the official `https://sba.gov.sa/docs/*.pdf` URLs as source links with
  attribution; do not download or re-host them.
- The main site's HTML pages are empty SPA shells; always use `api.sba.gov.sa`.

## Compliance (audit 2026-12-26 — conditional, mitigated link-only)

- **Link-only archive.** Every future sba record is stored as descriptive
  metadata (title, date, short snippet) with the official source link and
  attribution «الهيئة السعودية للمحامين» (`pdf/html/img = null`,
  `link_only=true`). No public re-hosting of PDF/HTML/images or full-text
  republication without prior written permission; the site's usage policy bans
  copying/distribution/public or commercial display, encourages personal use,
  and requires permission before creating links to the portal (follow up via
  DMO@sba.gov.sa before publishing any sba content).
- **Honest UA.** All requests go through `common.fetch_page` with the
  descriptive agent `t3meem-archive/1.0
  (+https://github.com/a-alhusaini/t3meem)`; no browser spoofing.
- **robots + rate.** `robots.txt` is checked programmatically (RFC 9309)
  before fetching: `sba.gov.sa` allows all (`Allow: /`, no Disallow or
  Crawl-delay); `api.sba.gov.sa/robots.txt` returns 404 (no rules). Low volume
  only: `pageSize=100` (≤13 pages), 900 s cache, `retries=1`, no repeated
  harvesting of sba.
- **Strict TLS.** The certificate is valid; `curl -k` / `insecure_fallback`
  stays disabled for sba.
- **Official API only.** Rely solely on `api.sba.gov.sa`; no internal paths or
  workarounds.

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id sba --live
```
