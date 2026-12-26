# mwan — المركز الوطني لإدارة النفايات (موان)

## Approach

The official site `https://mwan.gov.sa/` (Odoo-based) has **no dedicated circulars section**. Official announcements, news and regulatory updates are published in the Media Center blog:

- **Primary method — Atom feed:** `https://mwan.gov.sa/blog/30/feed` (declared via `<link rel="alternate">` on `/blog`). It returns valid `application/atom+xml` (HTTP 200, ~12.7 KB, 15 entries) with `title`, `link/@href`, `summary`, and `updated` (ISO 8601). This is the fastest way to discover new items.
- **Section HTML:** `https://mwan.gov.sa/blog/news-30` (HTTP 200, ~150 KB) lists 15 posts per page with pagination at `/blog/news-30/page/2`…`/page/5`; detail URLs follow `/blog/news-30/news-<id>`.
- **Regulations:** `https://mwan.gov.sa/executive-regulations` (HTTP 200) links the Executive Regulations and violation classification table as attachments via `/web/content/<id>` (currently `/web/content/547838` and `/web/content/6591315`).
- **Sitemap fallback:** `https://mwan.gov.sa/sitemap.xml` (HTTP 200, 35 URLs, announced in `robots.txt`).

No special headers or TLS fallback are required; plain HTTPS works (certificate verifies normally). No public JSON/API endpoint exists for circulars.

## Evidence / discovered links

- Feed: `https://mwan.gov.sa/blog/30/feed` — 15 Atom entries, latest:
  - `https://mwan.gov.sa/blog/news-30/news-111` — "موان" يعلن تأهّل 15 تحالفًا… (2026-12-03)
  - `https://mwan.gov.sa/blog/news-30/news-110` — "موان" يطرح 27 فرصة استثمارية… (2026-12-03)
  - `https://mwan.gov.sa/blog/news-30/news-100` — "موان" يختتم موسم حج 1447هـ…
- Home page highlights: `/blog/khbr-lmrkz-30/news-95`, `news-96`, `news-98`.
- Regulations attachments: `https://mwan.gov.sa/web/content/547838`, `https://mwan.gov.sa/web/content/6591315`.

## Limits

- No circular-specific section; blog posts mix news, tenders and regulatory announcements, so filtering for circulars/regulations may be needed.
- Atom feed returns only the latest 15 items and has no pagination; use the blog HTML pagination or sitemap for the archive.
- `robots.txt` explicitly disallows `*/feed`, `/requests/`, and `/knowledge/search`; for strict robots-compliance, poll the HTML section or sitemap and keep the Atom feed as the official direct source where allowed.
- Detail pages use the Odoo template and may attach PDFs via `/web/content/<id>`.

## Exact proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id mwan --live
```
