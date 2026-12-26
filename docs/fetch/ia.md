# هيئة التأمين (ia) — تبويب «التعاميم» عبر ASP.NET postback على صفحة اللوائح الرسمية

## Approach
The official source is the Regulations page of the Insurance Authority:

- <https://www.ia.gov.sa/ar/Regulations> (alias: <https://www.ia.gov.sa/ar/regulations-and-licenses/regulations>; `/Regulations` redirects to `/ar/Regulations`)
- English: <https://www.ia.gov.sa/en/Regulations>

The page is an ASP.NET WebForms page (`aspnetForm`, method `post`). Its four category tabs are server-rendered buttons and the circulars tab is **«التعاميم»** with `data-categoryid="3"` (default tab is category `2` «القواعد والتعليمات»). Switching tabs is a server-side postback, not a GET query parameter:

1. `GET /ar/Regulations` with a cookie jar and browser User-Agent; collect all hidden inputs (`__VIEWSTATE`, `__VIEWSTATEGENERATOR`, `__EVENTVALIDATION`, `__REQUESTDIGEST`, `ctl00$ctl36$g_...$ctl00$hfSelectedCategoryId`, `hfSearchQuery`, `hfResetPage`, …).
2. `POST /ar/Regulations` with `hfSelectedCategoryId=3`, `hfResetPage=1`, `__EVENTTARGET=ctl00$ctl36$g_5f4221a9_c9f2_4a67_b580_7f432999ee85$ctl00$paginationContainer`, `__EVENTARGUMENT=categoryChanged`, plus the hidden fields and cookies.
3. Paginate with `__EVENTTARGET=<...>rptPager$ctlNN$lnkPagerPage` / `btnNext` (9 cards per page).
4. Parse each `<div class="nds-card ..." data-categoryid="3">`: `<h3 class="nds-card-title">` (title), `<span class="nds-label">dd/mm/yyyy</span>` (publication date), and `href="/Regulations/<Arabic-title>.pdf"` (percent-encoded direct PDF).

`harvest_ia.py` already implements this exact flow. `inspect_websites.py` / `verify_site_profile.py` only issue GET requests, so the profile points at the official section URL; its GET response is the section shell with the category tabs and 9 PDF cards, while the full category-3 harvest requires the POST flow above.

## Evidence discovered
- Live POST harvest of category `3`: first 2 pages returned **18 circulars** (9 per page, dates `2025-05-15 .. 2026-08-13`); the full catalogue is **293 circulars over 33 pages**, latest listed `2026-08-13`.
- Sample category-3 cards and direct PDF URLs (all `HTTP 200`, `Content-Type: application/pdf`, e.g. 1,648,800 bytes for the marine insurance instructions PDF):
  - `2026-08-05` — تعميم اعتماد الدليل الارشادي للمستفيد الحقيقي — <https://www.ia.gov.sa/Regulations/%D8%AA%D8%B9%D9%85%D9%8A%D9%85%20%D8%A7%D8%B9%D8%AA%D9%85%D8%A7%D8%AF%20%D8%A7%D9%84%D8%AF%D9%84%D9%8A%D9%84%20%D8%A7%D9%84%D8%A7%D8%B1%D8%B4%D8%A7%D8%AF%D9%8A%20%D9%84%D9%84%D9%85%D8%B3%D8%AA%D9%81%D9%8A%D8%AF%20%D8%A7%D9%84%D8%AD%D9%82%D9%8A%D9%82%D9%8A.pdf>
  - `2026-08-05` — تعميم بشأن الاستعلام عن المستفيد الحقيقي الخاص بقطاع الأوقاف — <https://www.ia.gov.sa/Regulations/%D8%AA%D8%B9%D9%85%D9%8A%D9%85%20%D8%A8%D8%B4%D8%A3%D9%86%20%D8%A7%D9%84%D8%A7%D8%B3%D8%AA%D8%B9%D9%84%D8%A7%D9%85%20%D8%B9%D9%86%20%D8%A7%D9%84%D9%85%D8%B3%D8%AA%D9%81%D9%8A%D8%AF%20%D8%A7%D9%84%D8%AD%D9%82%D9%8A%D9%82%D9%8A%20%D8%A7%D9%84%D8%AE%D8%A7%D8%B5%20%D8%A8%D9%82%D8%B7%D8%A7%D8%B9%20%D8%A7%D9%84%D8%A3%D9%88%D9%82%D8%A7%D9%81.pdf>
  - `2025-12-06` — تعميم باعتماد قواعد العقوبات المالية — <https://www.ia.gov.sa/Regulations/%D8%AA%D8%B9%D9%85%D9%8A%D9%85%20%D8%A8%D8%A7%D8%B9%D8%AA%D9%85%D8%A7%D8%AF%20%D9%82%D9%88%D8%A7%D8%B9%D8%AF%20%D8%A7%D9%84%D8%B9%D9%82%D9%88%D8%A8%D8%A7%D8%AA%20%D8%A7%D9%84%D9%85%D8%A7%D9%84%D9%8A%D8%A9.pdf>
- No feeds: `/ar/rss.xml`, `/rss.xml`, `/ar/feed`, `/ar/Regulations/rss`, `/ar/Regulations/feed` all return `404`.
- `https://www.ia.gov.sa/sitemap.xml` exists (118 URLs) but lists only static pages (Arabic/English), not circular PDFs. `robots.txt` points to it.
- SharePoint REST endpoints (`/_api/web/lists`, `/_api/search/query`, folder queries) return either metadata pages only (Pages/Images/Documents libraries) or the site's generic 12228-byte error page; there is no usable JSON listing API for the Regulations cards. The `/Regulations/` directory itself returns `401 UNAUTHORIZED`, while individual `/Regulations/<name>.pdf` files are public.
- TLS certificate verifies normally (`ssl_verify_result=0`); no `-k` fallback is needed. A browser `User-Agent` and `Accept-Language: ar,en;q=0.8` are sufficient; no special WAF bypass required.

## Limits
- Category selection and paging are ASP.NET server-side postbacks; plain GET query parameters (`?category=3`, `?tab=3`, etc.) are ignored and always return the default category `2`.
- Because the verifier only fetches profile URLs with GET, it proves the official Regulations section responds (with category tabs and default PDF cards); harvesting the «التعاميم» tab specifically needs the POST flow implemented in `harvest_ia.py`.
- Dates are displayed as `dd/mm/yyyy` in the card label and must be converted to ISO `YYYY-MM-DD`.
- PDF filenames are Arabic with percent-encoding; some titles/dates in the tab may extend beyond the site's latest static update (page footer says last modified 2026-12-07, latest circular currently 2026-08-13).
- Aggregators (Tadawul disclosures, rufof, ريحان) are secondary cross-checks only; always archive the official `ia.gov.sa/Regulations/...pdf` original.

## Proof command
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id ia --live
```
