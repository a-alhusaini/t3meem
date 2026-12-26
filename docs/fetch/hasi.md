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
