# bkc — لجنة الإفلاس (إيسار)

## Approach

The official site `https://bankruptcy.gov.sa/ar/` is a SharePoint site with no dedicated
«تعاميم» section and no working RSS/Atom feed or sitemap. Its public content is served by
**official JSON APIs** (SharePoint REST for subsite lists, plus an ASP.NET JSON API for
announcements). Use them instead of scraping the HTML shells:

- **Primary discovery — News list REST API** (151 news/press pages; this is the source
  bawadir cites for BKC press releases):
  `https://bankruptcy.gov.sa/ar/KnowledgeCenter/News/_api/web/lists(guid'9ff96a20-bf77-45f1-a1f8-356facfeb904')/items?$orderby=Created%20desc&$top=50`
  Fields: `Id`, `Title`, `ArticleStartDate`, `Created`, `Modified`, `Summary`,
  `PublishingPageContent`, `FileRef` (e.g. `/ar/KnowledgeCenter/News/Pages/P147.aspx`).
  Paginate with `$top`/`$skip`; filter with `$filter=Created ge datetime'YYYY-MM-DD'`.
- **Announcements JSON API** (3,528 records, paged):
  `https://bankruptcy.gov.sa/eservices/api/AnnouncementNewDataPagedAPI?actionType=&page=1&pageSize=15`
  Fields: `AnnId`, `Id`, `ActionType`, `ActionTypeEn`, `CourtType`, `AnnouncementType`,
  `Header`, `Comment`, `PublishDate`, `debtorName`, `url`, `debtorIdentifier`.
  Supports `search`, `actionType`, `fromdates`/`todates` (`MM/DD/YYYY`), `page`, `pageSize`.
- **Committee decisions REST API** (8 active regulatory decisions, stable list):
  `https://bankruptcy.gov.sa/ar/BankruptcyLaw/Decisions/_api/web/lists(guid'1ebe453f-c704-4340-88a3-6e8d0bcd9b8b')/items?$orderby=order0%20asc`
  Fields: `Title`, `details`, `isActive`, `order0`, `Created`, `Modified`.
- **Statutory documents REST API** (23 rules/regulation pages):
  `https://bankruptcy.gov.sa/ar/BankruptcyLaw/StatutoryDocuments/_api/web/lists(guid'6cf069b8-42f0-407b-b4a3-313a00451eaf')/items?$orderby=Modified%20desc`
- **HTML fallback — News page** (server-rendered, HTTP 200, ~240 KB):
  `https://bankruptcy.gov.sa/ar/KnowledgeCenter/News/Pages/default.aspx`
  Lists the latest 50 news items with Arabic dates and `/Pages/P<id>.aspx` links.

No custom headers or API keys are needed. Requests go through `common.fetch_page` with the
honest descriptive UA `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)`
(programmatic robots.txt enforcement per RFC 9309 — UA match, longest-match, wildcards —
plus Crawl-delay/polite per-host delay). Do not add browser-spoofing headers.

**TLS:** the server omits part of its chain, so a fully verified curl fails with
`SSL certificate problem` (rc 60). Verification is strict by default: **never use
`curl -k` or `insecure_fallback` to bypass a WAF or any block.** The insecure fallback is
only an explicit, documented exception (opt-in via `insecure_fallback=True` **and**
`T3MEEM_ALLOW_INSECURE_TLS=1`); prefer verifying the chain or pinning/installing the
intermediate CA when possible.

## Evidence / discovered

- Home: `https://bankruptcy.gov.sa/ar/` → 302 to `/ar/Pages/default.aspx` → HTTP 200
  (~157 KB).
- **News REST** returns 151 items (HTTP 200, ~348 KB for `$top=50`). Latest:
  - `P147.aspx` — 2026-12-22 — «دعوة للانضمام إلى قائمة مقدمي خدمات بيع أصول التفليسة في إجراءات التصفية الإدارية.»
  - `P146.aspx` — 2026-12-02 — «إيسار» واتحاد الغرف السعودية ينفذان 7 لقاءات توعوية…
  - `P145.aspx` — 2026-11-18 — «إيسار» تنظم ورشة متخصصة حول انقضاء الدين وأثره على قائمة المطالبات
  - `P144.aspx` (2026-10-25), `P143.aspx` (2026-10-12), `P142.aspx` (2026-10-11),
    `P141.aspx` (2026-10-07, issuance of the third trustee guidance volume), etc.
- **Announcements API** returns `TotalRecords=3528`, `TotalPages=236` at `pageSize=15`.
  Latest items: `Id=10959` (2026-12-23, إجراء التصفية الإدارية — فهد محمد علي جعفري),
  `Id=10955` (2026-12-22, شركة خيرات ميراد التجارية), `Id=10954` (2026-12-22,
  شركة الكيماويات الحديثه للصناعة), `Id=10953` (2026-12-21). The announcements page
  `/ar/Announcements/Pages/default.aspx` is an HTML shell; its script
  `/_layouts/15/BCY.Branding/src/scripts/announcementsListDate.js` calls this API.
- **Decisions REST** returns 8 decisions, e.g. حد الدين الأدنى (رقم 0218/06),
  معايير صغار المدينين (0218/12), لائحة المعلومات والوثائق (0218/17 و0220/99),
  قواعد السلوك المهني (0219/02), قواعد الترخيص (0219/12), القواعد المنظمة لعمل
  الأمناء والخبراء (0220/98), قواعد حفظ وإدارة سجل الإفلاس (0219/01).
- **Statutory documents REST** returns 23 pages such as «القواعد المنظمة لإجراءات
  الإفلاس العابرة للحدود», «قواعد أتعاب الأمناء والخبراء», «لائحة المعلومات والوثائق».
- System/regulation pages (`/ar/BankruptcyLaw/SystemAndRegulations/`) also use SharePoint
  REST (`BCSystem` = 231 items, `BCRegulation` = 98), but these are law/regulation texts,
  not circulars.
- **No feeds / sitemap:** `robots.txt` advertises `https://bankruptcy.gov.sa/sitemap.xml`,
  but it returns 404; `/ar/sitemap.xml` is 404; `/_layouts/15/RssFeed.aspx` is 404;
  `?RSS=1` returns ordinary HTML, not a feed. The only `<link rel="alternate">` is
  `/_vti_bin/spsdisco.aspx` (SharePoint discovery, not content).

## Limits

- No dedicated circulars section; recent output is news/press releases and individual
  bankruptcy-procedure announcements. Filter by keywords (`تعميم`, `تعاميم`, `قرار`,
  `قواعد`, `لائحة`, `ضوابط`, `آلية`, `دليل إرشادي`) and by t3meem scope.
- `AnnouncementNewDataPagedAPI` listings are overwhelmingly debtor-specific insolvency
  notices (excluded as individual announcements); treat them as an announcements source,
  not as general circulars.
- The 8 committee decisions are old (list modified 2022; latest decision dated 1442/05/08هـ)
  and rarely change; the news list is the live discovery channel.
- REST endpoints work only on subsite paths such as
  `/ar/KnowledgeCenter/News/_api/...` and `/ar/BankruptcyLaw/Decisions/_api/...`;
  root `/ar/_api/web/lists` and `/ar/Announcements/_api/...` return **401**. Use list GUIDs
  rather than Arabic list titles in URLs.
- Full REST responses are large (`~348 KB` for 50 news items); always add
  `$select=Id,Title,ArticleStartDate,Created,FileRef,Summary` (or the equivalent minimal
  field set per list) for polling. Do **not** request `PublishingPageContent`.
- TLS certificate chain is incomplete: strict verification by default; the insecure
  fallback is an explicit documented exception only (see Approach), never a WAF/block bypass.
- `robots.txt` disallows root paths `/_api/`, `/_layouts/`, `/_catalogs/`; the subsite
  REST paths under `/ar/.../_api/` are not matched by the root `/_api/` prefix under
  RFC 9309 longest-match. Never fetch `/_layouts/`, `/_vti_bin/`, `/_catalogs/` paths;
  poll politely and respect site load.

## Compliance (audit 2026-12-26 — conditional)

- The subsite SharePoint REST endpoints and `AnnouncementNewDataPagedAPI` are **public
  read-only, undocumented interfaces**. Do not expand announcement pagination to all 236
  pages; prefer the official HTML news page when possible. No auth/CAPTCHA/WAF bypass,
  no impersonating headers.
- **Link-only archive:** before any public re-hosting of bkc content (PublishingPageContent,
  full HTML, or PDF), obtain prior written permission from لجنة الإفلاس; otherwise keep only
  metadata/short excerpts plus the official source link, attributed to «لجنة الإفلاس (إيسار)»
  without modification or any suggestion of endorsement. Archive records stay link-only
  (no pdf/html/img fields); no automatic PDF download/rehost pipelines.
- Keep the low-volume posture: 5 profile sources + few HTML pages, 900 s cache, retries=1.
- Re-check terms and robots.txt periodically (last audit 2026-12-26) before any path or
  host change; ensure future edits do not touch Terms clauses (10) or (2).

## Exact proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id bkc --live
```
