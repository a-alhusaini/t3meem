# hasi — الهيئة العليا للأمن الصناعي (HASI)

## Approach

The official site `https://sais.gov.sa/` is a static HTML site served directly (root 302 → `/ar/`, no WAF, no special headers, no TLS fallback needed). The best official fetch method is **html-section** on two static pages:

1. **Regulations / circulars section**: `https://sais.gov.sa/ar/regulations-ar.html` — official لوائح and اشتراطات issued by administrative decisions, each card linking directly to an official PDF.
2. **News / announcements section**: `https://sais.gov.sa/ar/news-main-ar.html` — official news items linking to detail pages such as `/ar/news-autherity-stratigic.html`.

Both pages return 200 with full static HTML and are parsed by the standard extractor (`html-section`). No custom `headers` are required.

## Evidence / discovered links

- `https://sais.gov.sa/ar/regulations-ar.html` (~128 KB, HTTP 200):
  - «اشتراطات مزاولة أنشطة الخدمات الأمنية» — القرار الإداري رقم 327 وتاريخ 1446/11/24هـ → `https://sais.gov.sa/assets/images/regulation1.pdf`
  - «اشتراطات مزاولة أنشطة تراخيص الوقاية والحماية من الحريق» — القرار الإداري رقم 327 وتاريخ 1446/11/24هـ → `https://sais.gov.sa/assets/images/regulation2.pdf`
  - PDF links appear relative as `../../assets/images/regulation1.pdf` from `/ar/` and resolve to `/assets/images/regulation1.pdf` (verified HTTP 200, `application/pdf`, ~1.4 MB).
- `https://sais.gov.sa/ar/news-main-ar.html` (~139 KB, HTTP 200) links to:
  - `https://sais.gov.sa/ar/news-autherity-stratigic.html`
  - `https://sais.gov.sa/ar/news-autherity-program.html`
  - `https://sais.gov.sa/ar/news-cooperation-agreement.html`
  - `https://sais.gov.sa/ar/news-commission-Industrial.html`
  - `https://sais.gov.sa/ar/news-signing-cooperation-king-saud-university.html`
- Feeds / API / sitemap: none. `robots.txt`, `sitemap.xml`, `sitemap_index.xml`, `rss`, `feed`, `ar/rss`, `ar/feed` all return the static homepage HTML (~112 KB) rather than actual feeds/sitemaps; no JSON API was found. No separate circulars page exists in the site navigation.

## Limits

- Small, finite listing: only two active regulation PDFs (plus a few commented/disabled cards with `href="#"`) and five news items; there is no archive, pagination, or RSS feed.
- Some regulation cards on the page are disabled placeholders (`href="#"`) with no document.
- Because unknown paths return the homepage with HTTP 200, detection of new content must compare the actual section pages (`regulations-ar.html`, `news-main-ar.html`) rather than rely on sitemap/RSS.
- No anti-bot/WAF restrictions or TLS issues observed.

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id hasi --live
```

## Compliance (link-only, conditional)

- **ToS**: the official terms page `/ar/secure-usage-policies.html` states the site is «متاح لاستخدامك الشخصي» and «يُمنع نسخ أو نقل محتويات الموقع», and forbids excessive load. Therefore: **no downloading or re-hosting** of `regulation1.pdf` / `regulation2.pdf` or full HTML from sais.gov.sa without prior written permission from the Authority. The archive keeps only the official source link plus short metadata/excerpts, attributed to «الهيئة العليا للأمن الصناعي (HASI)» with no implied official sponsorship. Contact: `info@hcis.gov.sa` (site footer) before any full archiving or commercial publication.
- **robots.txt**: returns HTTP 200 as a generic HTML page with no `User-agent`/`Allow`/`Disallow` directives — treated per RFC 9309 as "no rules = allow all" and logged as such by `common.robots_decision` (HTML-shell detection). Review periodically; it may later become a valid file with rules, and any `Crawl-delay` must then be respected.
- **Fetch layer**: all requests go through `common.fetch_page` with the honest UA `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)` (no browser impersonation), minimal headers, strict TLS (no silent `curl -k` / `insecure_fallback`), 900s cache, `retries=1`, sequential per-authority processing.
- **Scope**: only the two allowed static pages `/ar/regulations-ar.html` and `/ar/news-main-ar.html` are fetched. Discovered PDFs and news detail pages stay **link-only**; `EXCLUDE_EXT` in `inspect_websites.py` excludes `.pdf`; `inspection_state` stores hash/title/size only. No feeds/API/sitemap exist and none are enabled.
- **Independence**: hasi does not rely on the bawadir aggregator snapshot (bawadir scraping is disabled by compliance policy) as a publication source for Authority content.
