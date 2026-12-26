# Site & data reference — t3meem

## Files

```
t3meem/
  _config.yml                  Jekyll config (Arabic RTL, no plugins)
  index.html                   single-page index: cards, search, filters, dark mode, JSON link
  _data/window.json            since / until / recent_start / labels / collected
  _data/arbiter_items.json     harvested arbiter تعميم items (in window)  ← managed by scripts
  _data/manual_items.json      everything else (gazette, CMA, SFDA, SAMA, ZATCA, chambers, …) ← edit by hand
  _data/uqn_issues.json        Umm Al-Qura Friday issues reviewed (date, issue no., saved pdf, found ids)
  _data/overrides.json         per-id corrections verified from the original PDFs (applied last by rebuild.py)
  _data/sweep_log.json         dated record of manual checks (zatca, chambers, web_search, cma_pdf_dates, authorities.<id>)
  _data/authorities.json       authority registry: 7 auto / 2 aggregator / 87 manual bodies with listing URLs
  _data/inspection_state.json  website inspection baselines + reachability (inspect_websites.py)
  _data/watch_state.json       baseline hashes for undated title indexes (rufof agencies) used by watch_indexes.py
  _data/coverage.json          generated candidate ledger (coverage_audit.py)
  docs/COVERAGE.md, docs/INBOX.md, docs/WEBSITE_INSPECTIONS.md   generated coverage proof, monitor inbox, website inspection report
  _data/circulars.json         merged + filtered + sorted output of rebuild.py (all items)
  _data/groups.json            same items grouped by month (with `key`: YYYY-MM)
  _data/meta.json              window label, count, collected date
  assets/pdf/                  official PDFs (incl. full Umm Al-Qura issues for gazette items)
  assets/html/                 saved source pages (arbiter detail pages, agency pages)
  assets/img/                  image originals (e.g. ministry of tourism webp)
  assets/data/circulars.json   public JSON export (same as _data/circulars.json)
  _site/                       Jekyll build output (served by `jekyll serve`)
  docs/                        human how-to guides
  .opencode/skills/t3meem-expand/   this project skill (scripts + references)
```

## Item schema (`_data/*_items.json`, `_data/circulars.json`)

```json
{
  "id": "cma-2613524",                 // kebab-case, stable, also the card anchor id: #item-cma-2613524
  "kind": "تعميم",                      // تعميم | برقية تعميمية | أمر ملكي تعميمي | آليات تنفيذية (قرار وزاري) | إعلان …
  "entity": "هيئة السوق المالية",       // issuing body shown as a chip and used by the entity filter
  "issuer": null,                       // optional signatory
  "num": "2613524",                     // optional instrument/circular number
  "title": "…",
  "hijri": "1448-05-18",                // optional
  "greg": "2026-10-29",                 // REQUIRED: publication date (YYYY-MM-DD) — the window filter uses this
  "pdf": "/assets/pdf/cma-2613524.pdf", // optional local original
  "html": "/assets/html/…​.html",        // optional saved source page
  "source": "https://cma.gov.sa/…",     // official URL (opens in new tab)
  "note": "…",                          // optional context (issue number, page, decision number)
  "window": "آخر 3 أشهر"                // computed by rebuild.py: "آخر أسبوعين" if greg >= recent_start
}
```

`rebuild.py` drops items outside `[since, until]`, nulls file paths that do not exist on disk,
dedupes ids (arbiter file wins order, first occurrence kept), computes `window`, sorts newest first,
re-creates groups, and writes the public JSON export.

## Adding one manual circular (recipe)

Full step-by-step process map, correction rules and verification gates: `docs/how-to-add-one-circular.md`.

1. Save the original under `assets/pdf/<id>.pdf` (or `assets/html/<id>.html` snapshot) — keep the real file
   from the agency; never link only to a live URL.
2. Append a record to `_data/manual_items.json` (copy an existing one). Use `greg` = publication date.
   To correct an existing item, edit `manual_items.json` or add a per-id entry to `_data/overrides.json`
   (applied last by `rebuild.py`; survives arbiter re-harvests).
3. Run:
   ```sh
   python3 .opencode/skills/t3meem-expand/scripts/rebuild.py
   jekyll build -d _site
   python3 .opencode/skills/t3meem-expand/scripts/verify.py
   ```
   Both Python scripts accept `--json` for machine-readable output (same exit codes).
4. Prove correctness (`selftest.py`, `audit_gaps.py`, `coverage_audit.py`, `reconcile.py`), then restart the
   running server (`jekyll serve` runs with `--no-watch`) and commit.

## Site features (`index.html`)

- **Dark mode**: inline head script sets `data-theme` from `localStorage['t3meem-theme']`, falling back to
  `prefers-color-scheme: dark`; the header button toggles and persists. CSS variables are under `:root` and
  `[data-theme="dark"]` — add new colours there, not inline.
- **Search**: `#q` filters cards client-side on `data-q` (title, entity, num, kind, dates, note, issuer, source)
  after normalising Arabic (tashkeel/tatweel removed; أإآ→ا; ى→ي; ة→ه; ؤ→و; ئ→ي). 120 ms debounce.
- **Entity filter**: `#entity` options are built from cards, sorted by frequency, with counts.
- **Recent filter**: `#recent` checkbox keeps only cards whose `data-window` is `آخر أسبوعين`.
- **Counts**: month heading chips and `#count` update live; an empty-state message appears when nothing matches.
- **Permalinks**: every card is `<div class="item" id="item-<id>">` and has a 🔗 link to its anchor; `:target` highlights it.
- **Links**: all external/asset links use `target="_blank" rel="noopener"`. Keep this invariant.
- **JSON export link** in the footer: `/assets/data/circulars.json`.

## Scripts (in `.opencode/skills/t3meem-expand/scripts/`)

| script | purpose |
|---|---|
| `expand.py --since --until` | one command: window.json → harvest → sync originals → merge → rebuild → jekyll build → verify → audit → writes `<cache>/SWEEP.md` |
| `harvest_arbiter.py` | download + parse all arbiter catalogue pages → `<cache>/items.jsonl` |
| `sync_originals.py` | detail pages + official files (magic-byte detection; handles MOJ/SOCPA) → `assets/`, `<cache>/originals.json` |
| `update_arbiter_data.py` | merge harvest into `_data/arbiter_items.json` |
| `rebuild.py` | merge arbiter + manual + `overrides.json` → `_data/circulars.json`, groups, meta, `assets/data/circulars.json` (`--json` for summary) |
| `verify.py` | integrity + built-HTML link check; exits 1 on failure (`--json` for report) |
| `audit_gaps.py` | quick gap finder: SAMA, SFDA, CMA (PDFs + PR + NEWS), arbiter cache, Umm Al-Qura Fridays; exits 1 on gaps |
| `coverage_audit.py` | full ledger: every in-window candidate from every source gets archived/excluded disposition; writes `_data/coverage.json` + `docs/COVERAGE.md`; exits 1 on gaps/orphans; accepts fresh healthy automated inspections for manual authorities/zatca/chambers |
| `inspect_websites.py` | **automated inspection of every authority website**: fetches listing + up to 2 relevant internal pages, diffs circular-like links vs `_data/inspection_state.json`, writes `docs/WEBSITE_INSPECTIONS.md`, flags new candidates; `--update-baseline`, `--only`, `--follow`, `--no-network`, `--strict` |
| `monitor.py` | read-only watch for newly issued circulars (range: after `window.until` .. today); runs `inspect_websites.py` + `watch_indexes.py`, writes `docs/INBOX.md`; exit 1 if pending or stale/failed authority |
| `probe_authorities.py` | probes all registry listing URLs for harvesting capability (keywords/PDF/candidates/RSS/HTTP status/TLS fallback) → `_data/authority_probe.json` + `docs/SOURCE_HEALTH.md`; `--update-feeds` auto-adds valid RSS |
| `verify_site_profile.py` | validates `_data/fetch_profiles/<id>.json` + `docs/fetch/<id>.md` and (with `--live`) freshly proves the documented fetch method works; `inspect_websites.py` loads these profiles automatically |
| `auto_ingest.py` | auto-download + add gaps found by direct harvesters (--source mt|mawani|ia), then rebuild |
| `harvest_feeds.py` | direct RSS/Atom feed harvester (_data/feeds.json) → circular-like items in range; called by monitor.py |
| `harvest_mt.py` | direct Tourism page harvester (full browser headers; li.doc list → title/date/url; matches archive) |
| `harvest_mawani.py` | direct Mawani harvester via Strapi `https://mawani.gov.sa/api/circulars` (URL-encode the bracketed params!) |
| `harvest_ia.py` | direct IA circular list harvester (ASP.NET postback emulation) |
| `reconcile.py` | whole-project docs/scripts/counts consistency gate |
| `bawadir_probe.py` | cross-regulator probe of bawadir.io (78 bodies, date filters) → `_data/bawadir_window.json`; flags circular gaps |
| `gen_authorities_doc.py` | generates `docs/AUTHORITIES.md` from authorities + sweep_log + inspection_state + items |
| `uqn_issue.py` | download an Umm Al-Qura Friday issue + render hot pages to PNG |
| `common.py` | shared cached HTTP fetch (`T3MEEM_HTTP_TTL`), retries, HTTP status, insecure-TLS fallback for public pages, atomic JSON + Arabic normalisation/matching/date helpers |
| `sources.py` | canonical parsers for SAMA, SFDA, CMA (circulars/PR/NEWS) and SOCPA pages, shared by ledger/audit/monitor/tests |
| `selftest.py` | fast stdlib self-tests (Arabic normalisation, dates/Hijri, source parsers, website extraction/diff, cached fetch against local HTTP server) |
| `watch_indexes.py` | baseline-diff watcher for undated title indexes (rufof: SAMA/IA/MOJ/MOMAH/HRSD); `--update-baseline` accepts new baseline; called by monitor.py |
| `render_pdf.py` | render PDF pages to PNG for visual reading (`uv run --with pypdfium2 --with pillow --with pypdf python render_pdf.py <pdf> hot --pair --top 0.8`) |

Cache default: `/tmp/t3meem-harvest` (`items.jsonl`, `originals.json`, `arbdet/`, `SWEEP.md`, `http/`).
`_data/feeds.json` stores direct RSS/Atom feeds of authorities (e.g. HRSD news RSS) for `harvest_feeds.py`.

## Running, inspecting and publishing

Full step-by-step process map, browser checks, GitHub Pages workflow and troubleshooting: `docs/how-to-run-and-publish.md`.

```sh
cd t3meem
python3 .opencode/skills/t3meem-expand/scripts/rebuild.py
jekyll build -d _site
jekyll serve -H 0.0.0.0 -P 4000 --no-watch     # http://localhost:4000/t3meem/
python3 .opencode/skills/t3meem-expand/scripts/verify.py
```
`baseurl: "/t3meem"` in `_config.yml` (project site at `https://a-alhusaini.github.io/t3meem/`), so all asset
links use `relative_url` and the site root is `/t3meem/`, not `/`. `--no-watch` means edits need `rebuild.py` +
`jekyll build -d _site` + restart in two separate commands (`pkill -f "[j]ekyll serve"`, then `jekyll serve …`).
On push to `main`, `.github/workflows/jekyll-gh-pages.yml` builds and runs `verify.py` before deploying.

## Checks (`verify.py`)

- all JSON files under `_data/` and `assets/data/` parse; window dates and item dates are valid ISO dates;
- every item inside `[since, until]`, unique kebab-case ids, required fields, window label;
- every item has at least one existing local original; overrides reference known ids;
- `assets/data/circulars.json` equals `_data/circulars.json`;
- `_site/index.html` renders the same card count, every `/assets/…` link resolves (respecting `baseurl`),
  and `_site/assets/data/circulars.json` matches `_data/circulars.json`;
- authorities: unique ids; every manual authority has a fresh `sweep_log.authorities` entry **or** a fresh
  healthy automated inspection in `inspection_state.json` with no pending candidates; auto/aggregator
  authorities reference ledger sources in `coverage.json`; inspection state only references known authorities;
- warnings about unreferenced files in `assets/`.

## Python tooling notes

- No system pip: use `uv run --with pypdfium2 --with pillow python …` for PDF rendering,
  `uv run --with pypdf …` for page counts/page text heuristics. Nothing needs installing into the repo.
- Harvest cache defaults to `/tmp/t3meem-harvest` (not committed).
