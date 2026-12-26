# GSO — هيئة التقييس لدول مجلس التعاون لدول الخليج العربية (`gso`)

## Approach

The official site `https://www.gso.org.sa/ar/` is a WordPress installation with
an open, unauthenticated WordPress REST API. Fetch the official JSON API
instead of scraping HTML:

- Primary (all Arabic news/announcements/decisions):
  `https://www.gso.org.sa/wp-json/wp/v2/posts?categories=221&per_page=100&page=1&_fields=id,date,link,title,excerpt`
  Paginate `page=1..3` (header `X-WP-Total: 241`, `X-WP-TotalPages: 3`).
- Regulations and policies page + PDF links:
  `https://www.gso.org.sa/wp-json/wp/v2/pages?slug=guides-and-policies&_fields=id,link,title,content`
  (Arabic page id `8054`; also returns the English page).
- Quick monitor / fallback: official RSS feed
  `https://www.gso.org.sa/ar/feed/` (`application/rss+xml`, latest 3 posts;
  English feed at `https://www.gso.org.sa/en/feed/`).

No custom headers, API key, cookies, browser, or TLS fallback are required.
Both `www.gso.org.sa` and `gso.org.sa` answer directly over TLS (Apache,
HTTP/2 200). Sitemaps exist at `https://www.gso.org.sa/wp-sitemap.xml`
(`post-sitemap.xml` 503 URLs, `page-sitemap.xml` 152 URLs) but the REST API is
more direct, structured, and filterable.

## Evidence

- GSO is WordPress: `/wp-json/` exposes `wp/v2` routes; `/wp-json/wp/v2/types`
  lists only `post`, `page`, `attachment` (no custom circulars post type).
- Arabic categories: `أخبار` id `221` (241 posts), `أخبار الهيئة في الصحافة`
  id `216` (223 posts, mostly external press links).
- Latest post (2026-12-03, id `10351`):
  «هيئة التقييس الخليجية تعزز التعاون الفني مع جمهورية كوريا في مجالات
  التقييس وتقويم المطابقة» —
  <https://www.gso.org.sa/ar/media/2026/12/gso-strengthens-technical-cooperation-with-the-republic-of-korea-in-the-fields-of-standardization-and-conformity-assessment/>
- Recent regulation/decision-related posts discovered via the API:
  - «المجلس الفني لهيئة التقييس الخليجية يختتم اجتماعه الـ(63) ويعلن حزمة من
    القرارات» (2026-09-18):
    <https://www.gso.org.sa/ar/media/2026/09/gso-technical-council-concludes-63rd-meeting-in-riyadh/>
  - «اللجنة الوزارية لشؤون التقييس تعقد اجتماعها العاشر في الكويت وتعتمد 14
    مشروع لائحة فنية خليجية جديدة» (2025-10-30):
    <https://www.gso.org.sa/ar/media/2025/10/the-ministerial-committee-for-standardization-holds-its-10th-meeting-in-kuwait/>
  - «اللجنة الوزارية لشؤون التقييس تعتمد 17 لائحة فنية خليجية» (2024-05-02):
    <https://www.gso.org.sa/ar/media/2024/05/the-ministerial-committee-for-standardization-affairs-approves-17-gulf-technical-regulations-for-a-number-of-goods-and-products/>
- Official regulations/policies page
  <https://www.gso.org.sa/ar/about-gso/guides-and-policies/> returns 4 Arabic
  PDFs through the pages API `content.rendered`, e.g.
  `https://www.gso.org.sa/wp-content/uploads/2026/11/سياسة-الجودة-الإصدار-3.pdf`,
  `https://www.gso.org.sa/wp-content/uploads/2024/08/سياسة-إدارة-المعرفة-1.pdf`.
- REST keyword search for `تعميم` / `تعاميم` / `circular` yields no circular
  posts; decisions/regulations are announced inside news posts. The tenders
  page `/ar/contact-gso/tenders/` is static.
- RSS `/ar/feed/` is valid RSS 2.0 with 3 `<item>` entries (latest 2026-12-03,
  2026-11-28, 2026-11-10), each with Arabic title, category, `pubDate`, link.

## Limits

- No dedicated circulars/regulations section or circular taxonomy exists;
  circular-type content is mixed into news/announcements (`categories=221`).
  Filter titles/excerpts by keywords (`تعميم`, `قرار`, `قرارات`, `لائحة`,
  `لوائح`, `مواصفة`, `نظام`, `سياسة`, `دليل`, `circular`, `regulation`).
- Category `216` is press coverage (often external links), not official
  issuances; prefer `221`.
- `per_page` max is 100, so covering all 241 Arabic posts requires 3 requests;
  RSS only exposes the latest 3 items.
- WordPress `posts` excludes static pages; fetch `guides-and-policies` via the
  `pages?slug=` endpoint (returns both Arabic and English versions).
- Many «لائحة فنية خليجية» news items report adoption without a direct PDF of
  the regulation; policy PDFs on `wp-content/uploads` are directly accessible.
- No WAF/Cloudflare block observed; no special headers or TLS bypass needed.

## Proof command

```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id gso --live
```
