# الهيئة السعودية للملكية الفكرية (`saip`) — BLOCKED: manual review only, no automated fetching

> **Compliance status (2026-12-26 audit):** NONCOMPLIANT — automated fetching is **disabled**.
> SAIP's official Terms & Conditions (EN) <https://saip.gov.sa/en/terms-conditions> §5(c) explicitly
> prohibit using «automated systems to access the site», and the Arabic version
> <https://saip.gov.sa/ar/terms-conditions> forbids copying/downloading/distributing/publishing
> portal content without prior written permission. The host `saip.gov.sa` (and `www.saip.gov.sa`)
> is listed in `_data/compliance_blocklist.json`; the fetch profile is
> `strategy="blocked"`, `automated_disabled=true`, `compliance_blocked=true`, with empty `fetch_urls`.

## Method (current, compliant)

- **Manual inspection only.** SAIP is recorded as `auth:saip` manual coverage in
  `_data/authorities.json` (`method: "manual"`, `automated: false`).
- **Link-only metadata.** Any archived record must be metadata only (link to the official
  `saip.gov.sa` source, short excerpt if any) with attribution «الهيئة السعودية للملكية الفكرية»,
  preserving the copyright notice «جميع الحقوق محفوظة للهيئة السعودية للملكية الفكرية».
  Non-commercial use only; no implication of official sponsorship.
- **No public re-hosting.** Do not re-publish full PDFs, HTML snapshots, or images from
  `saip.gov.sa` without prior written permission. No automated download/re-host pipelines
  (sync_originals / auto_ingest / uqn_issue) for this site.
- **No automated network requests.** `common.fetch_page` refuses any `saip.gov.sa` URL via the
  compliance blocklist; `inspect_websites.py`, `verify_site_profile.py --live`, and
  `probe_authorities.py` skip it (blocklist / `automated=false` gates).

## Path to unblocking (requires written permission)

1. Request a written license/permission from SAIP (legal@saip.gov.sa or the portal
   administration) for automated access and non-commercial archiving with attribution; keep the
   reply in the audit trail.
2. Alternatively, wait for SAIP to update `/en/terms-conditions` / `/ar/terms-conditions` to
   explicitly permit automated access; review both pages periodically.
3. If permission is granted: re-enable with a low rate (≤2 sources, few pages, 900s cache,
   retries=1, timeout 20–35s, sequential processing), honest UA `t3meem-archive/1.0
   (+https://github.com/a-alhusaini/t3meem)`, RFC 9309 robots.txt checks with Crawl-delay
   honored, strict TLS (no `-k`), no CAPTCHA/login/WAF bypass, and PDFs excluded from
   inspection fetches (`EXCLUDE_EXT`). Keep archiving link-only.

## Historical site facts (reference only — do NOT fetch automatically)

Recorded from a 2026-12-26 audit snapshot (do not re-verify live while blocked):

- Next.js site, no dedicated «تعاميم» section, no RSS/Atom feed, no public JSON listing API.
- Laws & regulations section `/ar/resources/lows-and-regulations/systems-and-regulations`
  embedded 27 regulatory items in the RSC payload; media center `/ar/media-center/media-library/media-center`
  embedded 277 news items. PDFs were served via the public `/api/proxy-file` route.
- `robots.txt` (both hosts) allows everything (`Allow: /`, no Disallow, no Crawl-delay) —
  robots is **not** the blocker; the Terms & Conditions automated-access ban is.
- TLS validates normally; no insecure fallback is ever needed for this host.

## Proof command

None while blocked. Do **not** run `verify_site_profile.py --id saip --live`; any live run
must fail closed against `_data/compliance_blocklist.json`.
