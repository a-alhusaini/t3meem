# SRSA — الهيئة السعودية للبحر الأحمر (redsea.gov.sa)

## Approach
The official site is a Drupal 10 site reachable at `https://www.redsea.gov.sa` (the bare
`https://redsea.gov.sa/` 301-redirects to `/en`). There is **no RSS/Atom feed, no
JSON:API, and no separate circulars endpoint**: `/rss.xml`, `/ar/rss.xml`,
`/en/rss.xml`, and `/jsonapi` all return HTTP 404 HTML. The method is therefore
`html-section`, kept **link-only and compliant**: GET the official static HTML
section pages with the honest agent `t3meem-archive/1.0` (never a spoofed browser
UA), record only official source links + descriptive metadata with attribution to
«الهيئة السعودية للبحر الأحمر», and never download or re-host PDFs/HTML. The site's
safe-use policy (`/ar/سياسة-الاستخدام-الآمن`) forbids copying/reuse/publication of any
site content without the Authority's prior written consent; public re-hosting of PDF
files or full HTML snapshots therefore requires written permission first.

Compliance controls in effect: `common.fetch_page` enforces robots.txt (RFC 9309
longest-match for the honest UA) with Crawl-delay/per-host delay, cache 900s,
retries=1; strict TLS only (verification succeeds — no `curl -k`/insecure_fallback
for this host); GET of public pages only; no crawling expansion (6 profile pages +
at most 2 discovered pages per run); no undocumented APIs and no WAF/block bypass.

Key official sections (all HTTP 200, static HTML, no JavaScript required, served over
valid TLS):

- **Regulations (اللوائح التنظيمية)** — `https://www.redsea.gov.sa/ar/اللوائح-التنظيمية`
  (~42.8 KB, 7 regulation PDFs). English mirror: `https://www.redsea.gov.sa/en/regulations`.
- **Requirements and Conditions (المتطلبات والاشتراطات)** —
  `https://www.redsea.gov.sa/en/requirements-and-conditions` (1 PDF).
- **Guides (الأدلة)** — `https://www.redsea.gov.sa/en/guides` (2 PDFs).
- **Codes (الأكواد)** — `https://www.redsea.gov.sa/en/codes` (4 PDFs).
- **Controls and Procedures (الضوابط والإجراءات)** —
  `https://www.redsea.gov.sa/en/controls-and-procedures`.
- **Media Center (المركز الإعلامي)** — `https://www.redsea.gov.sa/ar/المركز-الإعلامي`
  (~85.5 KB), listing announcements/news as `/ar/مقال/<slug>` and `/ar/article/<slug>`.

## Evidence / discovered links

Regulations page (Arabic titles, direct PDF links):

- `https://www.redsea.gov.sa/sites/default/files/2026-02/اللائحة التنظيمية لليخوت السعودية.pdf`
- `.../2026-02/اللائحة التنظيمية لليخوت الزائرة_0.pdf`
- `.../2026-02/اللائحة التنظيمية لسفن الرحلات السياحية (الكروز).pdf`
- `.../2026-02/اللائحة التنظيمية لتصميم وتشغيل المراسي السياحية.pdf`
- `.../2026-02/اللائحة التنظيمية للوكيل الملاحي السياحي.pdf`
- `.../2026-02/اللائحة التنظيمية لتأجير اليخوت الضخمة.pdf`
- `.../2026-02/اللائحة التنظيمية لتصنيف الوسائط البحرية السياحية.pdf`

Other sections:

- Requirements: `/sites/default/files/2026-10/RequirementsAndConditions%20%281%29_0.pdf`
- Codes: `/sites/default/files/2026-03/Marinas%20Planning%20and%20Design%20Code%20-%20EN.pdf`,
  `Marina%20Operations%20Code`, `Cruise%20Terminal%20Planning%20and%20Design%20Code`,
  `Cruise%20Terminal%20Operations%20Code`.
- Guides: `/sites/default/files/2026-10/2025SRSA%20Beach%20Safety%20Guide-EN-AR.pdf`,
  `/sites/default/files/2026-11/Sighting-Calendar-of-the-Red-Sea-Giant-Marine-Creatures.pdf`.
- Announcements include `/ar/مقال/اصدار-أول-لائحة-تنظيمية-لليخوت-السعودية` and
  `/ar/مقال/الهيئة-السعودية-للبحر-الأحمر-تصدر-متطلبات-واشتراطات-نشاط-تأجير-قوارب-النزهة`.

`https://www.redsea.gov.sa/sitemap.xml` returns HTTP 200 (77 `<loc>` entries) but
only lists pages/articles, not PDFs. `robots.txt` does not block content paths.

## Limits

- The regulation/circular content is distributed across several static section
  pages rather than one "circulars" page, so all listed sections must be polled.
- PDF filenames contain Arabic text, spaces and parentheses; URL-encode paths when
  requesting them and resolve relative links against `https://www.redsea.gov.sa`.
- Regulation cards have no explicit publication dates; dates must be inferred from
  the file path `YYYY-MM` or from the corresponding Media Center article.
- The Media Center shows recent articles without a simple pagination parameter, and
  announcements are mixed with general news/licensing PR.
- No special headers or TLS bypass are needed: TLS verification succeeds without `-k`,
  and requests use only the honest agent `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)`
  — no browser-UA impersonation headers. Archive records stay link-only (official source
  link + attribution «الهيئة السعودية للبحر الأحمر»); no PDF/HTML/image downloads or re-hosting
  without the Authority's prior written consent.

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id srsa --live
```
