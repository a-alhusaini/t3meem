# chambers — الغرف التجارية (تعاميم منقولة)

## Approach

The official listing `https://www.chamber.org.sa/chamber-service/isc/memos` (canonical trailing-slash URL: `https://www.chamber.org.sa/chamber-service/isc/memos/`) is a server-rendered HTML section of **غرفة الشرقية** (chamber.org.sa) dedicated to circulars/memos. It lists 12 memos per page, each linking to a detail page `/chamber-service/isc/memos/<slug>/` with a `<time datetime="YYYY-MM-DD">` date and one or more direct PDF attachments under `/documents/<id>/<name>.pdf`. Pagination uses `?page=N` (observed links up to `?page=423`). This is the best official method because it is stable, server-rendered, and directly exposes both memo pages and PDF originals.

## Evidence / discovered

- Listing HTML (HTTP 200, ~92 KB, `Content-Type: text/html; charset=utf-8`, `Server: waitress`); `/chamber-service/isc/memos` returns 301 to `/chamber-service/isc/memos/`.
- Sample detail page: `https://www.chamber.org.sa/chamber-service/isc/memos/الاستفادة-من-بيانات-منصة-تجار-تسويق-خدمة-استرداد/` (HTTP 200, ~68 KB) with `<time datetime="2026-12-23">` and attachment `https://www.chamber.org.sa/documents/3044/..._-_1604.pdf`.
- Sample circular links discovered on page 1:
  - `/chamber-service/isc/memos/الاستفادة-من-بيانات-منصة-تجار-تسويق-خدمة-استرداد/`
  - `/chamber-service/isc/memos/دخول-المقابل-المالي-لتراخيص-انشطة-النقل-البري/`
  - `/chamber-service/isc/memos/الالتزام-بضوابط-التخفيضات-والمسابقات-التجارية-واستضافة-المؤثرين/`
  - `/chamber-service/isc/memos/بدء-تحقيق-مكافحة-الاغراق-ضد-واردات-المملكة-من-منتج-الدجاج-المجمد/`
- Feeds/API checks: `rss.xml` → 404, `/feed/` → 404, no `<link rel="alternate">` RSS/Atom in page head. `robots.txt` disallows `/api/` and advertises `https://www.chamber.org.sa/sitemap.xml` (sitemapindex, e.g. `sitemap-pages.xml`). English mirror: `https://www.chamber.org.sa/en/chamber-service/home/memos/`.

## Limits

- No WAF/JS browser requirement observed; plain HTTP fetch with `User-Agent` and `Accept-Language: ar` works.
- 423 listing pages must be traversed via `?page=N`; pagination is server-side.
- Dates are in `<time datetime>` attributes, not link text; Arabic URL/PDF filenames are percent-encoded.
- The site is the Eastern Province Chamber (غرفة الشرقية), not a consolidated portal for every Saudi chamber.
- Harvest strategy: collect memo detail links from the paginated listing pages, then fetch each detail page to extract its `<time datetime>` date and `/documents/...pdf` attachment links.

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id chambers --live
```
