# GSO — هيئة التقييس لدول مجلس التعاون لدول الخليج العربية (`gso`)

## Status: BLOCKED (manual / link-only only)

Automated fetching is **disabled** for this authority. The official terms of
use (https://www.gso.org.sa/ar/contact-gso/terms-of-use/ and the English
mirror), the intellectual-property policy, and the legal agreement explicitly
prohibit copying or saving any portion of the site or its contents in any
other site or electronic system for data extraction without prior written
approval from GSO. Free use is restricted to GSO/member-state standardization
bodies and government entities.

Consequently:

- `_data/fetch_profiles/gso.json` is set to `strategy="blocked"` with
  `fetch_urls=[]`, `automated_disabled=true`, `compliance_blocked=true`.
- Hosts `gso.org.sa` and `www.gso.org.sa` are in
  `_data/compliance_blocklist.json`; `common.fetch_page` refuses them.
- `_data/authorities.json` has `method="manual"`, `automated=false`.
- No GSO feeds exist in `_data/feeds.json`; no full-text records, PDFs,
  HTML pages, or images are stored locally; cached inspection state for `gso`
  was scrubbed from `_data/inspection_state.json`.
- `inspect_websites.py`, `monitor.py`, `verify_site_profile.py`,
  `probe_authorities.py`, and `cycle_runner.py` must not request GSO.

## Compliant method: manual, link-only

Record only short descriptive metadata (authority name, title, date) with:

- The official source URL (e.g. `https://www.gso.org.sa/ar/`, the terms-of-use
  page, and the official regulations/policies page
  `https://www.gso.org.sa/ar/about-gso/guides-and-policies/`).
- Attribution to GSO as the source.
- `link_only=true` with `pdf`/`html`/`img` fields set to `null` in any
  manual/arbiter items. Never download or re-host any GSO file.

## Resuming automation (only with written permission)

1. Send a written permission request to `csc@gso.org.sa` explicitly asking for
   the right to copy/save site content electronically for extraction.
2. Store the written reply verbatim in the audit record and in the fetch
   profile before any programmatic fetching resumes.
3. If granted: keep requests within the authorized scope only, use the honest
   descriptive User-Agent `t3meem-archive/1.0 (+https://github.com/a-alhusaini/t3meem)`,
   enforce robots.txt/Crawl-delay programmatically per RFC 9309 (already
   implemented in `common.py`), keep strict TLS (no `curl -k`/insecure
   fallback), keep request rates low, and attribute GSO with the official
   source link in every permitted display.

## Historical note (documentation only — do NOT fetch)

robots.txt on both hosts allows all paths (empty `Disallow:`, HTTP 200), so
robots alone never blocked this site; the block is driven by the site's terms
of use / IP policy. The former profile discovered an open WordPress REST API
(`wp-json/wp/v2/posts?categories=221`, `wp-json/wp/v2/pages?slug=guides-and-policies`)
and RSS feeds (`/ar/feed/`, `/en/feed/`), all now listed under
`discovered.disabled_urls`. These URLs are retained solely as an audit trail
and must not be requested.
