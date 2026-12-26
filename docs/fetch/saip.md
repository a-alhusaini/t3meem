# الهيئة السعودية للملكية الفكرية (`saip`) — Sections HTML with embedded Next.js RSC payload

## Approach
The Saudi Authority for Intellectual Property (SAIP / الهيئة السعودية للملكية الفكرية) runs a Next.js site with **no dedicated «تعاميم» page, no RSS/Atom feed, and no public JSON listing API**. The best official direct method is to fetch two server-rendered HTML sections with a normal browser `User-Agent` and `Accept-Language: ar,en;q=0.8`:

1. **Laws & regulations (primary regulatory source)** — <https://saip.gov.sa/ar/resources/lows-and-regulations/systems-and-regulations>
   - Returns HTTP 200 (~314 KB).
   - Shows 6 cards in the DOM but embeds the **complete list of 27 regulations/laws/controls** in the Next.js RSC payload (`self.__next_f.push(...)`).
   - Each item carries `title`, `publicationNumber`, `durationDate` (Arabic-Indic display), `durationDateValue` (ISO date), `labels`/`category`, and direct PDF URLs (`primaryButtonHref` / `secondaryButtonHref`) through `/api/proxy-file?path=...`.
2. **Media center / announcements** — <https://saip.gov.sa/ar/media-center/media-library/media-center>
   - Returns HTTP 200 (~445 KB).
   - Embeds the **complete list of 277 news/announcement items** in RSC with `id`, `title`, `publishDate` (`DD.MM.YYYY`), categories, and `href` (`/ar/media-center/media-library/media-center/<id>`).
   - Pagination is client-side; `?page=2` returns the same page (all items are already in the HTML payload).
3. The English mirror <https://www.saip.gov.sa/en/resources/lows-and-regulations/systems-and-regulations> also returns HTTP 200 with the same 27 items.

No browser/JS execution is needed: a plain `GET` of the HTML contains the full data payload. Parse the RSC flight strings for the item arrays (or the visible cards for the first page).

## Evidence / discovered links
- **Regulations section:** 27 items embedded in HTML; newest items include:
  - `2026-11-01` — اللائحة التنفيذية لنظام حماية المؤشرات الجغرافية — publication `2026-39-01` — PDF via `/api/proxy-file?path=.../2026-11/_اللائحة التنفيذية لنظام حماية المؤشرات الجغرافية .pdf&action=download`
  - `2026-10-22` — نظام براءات الأختراع ونماذج المنفعة — `م/102`
  - `2026-10-20` — نظام التصميمات التخطيطية للدارات المتكاملة
  - `2026-07-19` — اللائحة التنفيذية لنظام حقوق المؤلف — `33/ت/2026`
  - `2026-07-19` — قواعد تسوية مخالفات نظام حقوق المؤلف
  - `2026-03-29` — ضوابط ومعايير تسجيل الأسماء العائلية كعلامات تجارية
  - `2025-11-17` — نظام المؤشرات الجغرافية — `م/102`
  - `2025-07-31` — قواعد الترخيص لتقديم خدمات الملكية الفكرية
  - Older baseline documents include `نظام حماية حقوق المؤلف ولائحته التنفيذية` (`1688/1`), `لائحة حماية المعلومات التجارية السرية`, and `سياسات الملكية الفكرية الإسترشادية`.
- **Direct PDF proxy verified:** <https://saip.gov.sa/api/proxy-file?path=%2Fsites%2Fdefault%2Ffiles%2Fsaip_legal%2Fdocuments%2FPolicy.pdf&action=download> returns `HTTP 200`, `Content-Type: application/pdf`, `1,151,060` bytes. The backend host `externalportal-backend-production.saip.gov.sa` returns `403 Forbidden` when hit directly, but the official `/api/proxy-file` route works.
- **Media center:** 277 unique item IDs embedded in RSC; latest entries:
  - `2026-12-21` — مجلس إدارة الهيئة السعودية للملكية الفكرية يعقد اجتماعه (الثالث والأربعون) — <https://saip.gov.sa/ar/media-center/media-library/media-center/3177>
  - `2026-12-17` — «الملكية الفكرية» تمكّن أصحاب العلامات التجارية من تسجيل علاماتهم دوليًا عبر بروتوكول مدريد — <https://saip.gov.sa/ar/media-center/media-library/media-center/3166>
  - `2026-11-17` — الملكية الفكرية تطلق تقرير الأصول غير الملموسة في المملكة لعام 2025م — <https://saip.gov.sa/ar/media-center/media-library/media-center/3140>
  - `2026-10-20` — رئيس مجلس إدارة الهيئة: موافقة مجلس الوزراء على أربعة أنظمة… — <https://saip.gov.sa/ar/media-center/media-library/media-center/3115>
- **No feeds:** `/ar/rss.xml`, `/feed`, `/ar/feed` return `404`; `/rss.xml` returns an HTML SPA page (not XML). No `<link rel="alternate" type="application/rss+xml">` is present.
- **Sitemap:** <https://saip.gov.sa/sitemap.xml> returns `application/xml` with 506 URLs, but only static pages (no news detail pages and no regulation PDFs). `robots.txt` points to it.
- **Search API:** `/api/search?searchKey=...&page=1&lang=ar&type=news&items_per_page=10` is an official Next.js route returning JSON, but it is search-only and not a listing API: queries for `تعميم`, `الأنظمة`, `قرار` returned `{"data":[]}` and `نظام` returned only scattered search hits. `/api/news` and `/api/regulations` return `404`.
- **TLS:** certificate validates normally; no `-k`/insecure fallback is required.

## Limits
- SAIP publishes **no «تعاميم» section** and no circular-specific feed/API; the profile covers the official regulations section plus the official media-center announcements. The word «تعميم» does not appear in either list (regulatory instruments are titled نظام/لائحة/ضوابط/قواعد/System/Regulation).
- The regulations list currently contains 27 items and the media center 277 items; both lists are complete in the single HTML response. Media-center pagination and filters run client-side in JS, so URL query parameters such as `?page=2` do not paginate.
- Regulations cards render dates in Arabic-Indic numerals (`١٣‏/٣‏/٢٠٢٢`) while the embedded RSC object has ISO `durationDateValue`; media-center dates use `DD.MM.YYYY` (`21.12.2026`) and need normalization.
- PDF links are `/api/proxy-file` URLs with double percent-encoded Arabic filenames; they are served as `application/pdf`. Direct links to the Drupal backend host return 403 and must not be used.
- Next.js chunk names can change between deployments, but the data is server-rendered into `self.__next_f.push` in the HTML; parse the RSC flight payload (or DOM cards as fallback) rather than relying on hashed JS assets.
- Aggregators (e.g. Bawadir references to media-center items) are secondary cross-checks only; always archive the official `saip.gov.sa` page/PDF original.

## Proof command
```bash
python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py --repo . --id saip --live
```
