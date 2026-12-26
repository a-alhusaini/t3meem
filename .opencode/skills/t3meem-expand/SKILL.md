---
name: T3meem Expand
description: Expand, refresh, audit or repair the t3meem archive of Saudi administrative circulars (تعاميم) in the t3meem repo. Use for any task on t3meem — adding a new time window, finding missed circulars, downloading originals, rebuilding the Jekyll site, or fixing data.
---

# T3meem Expand

Repo: the `t3meem` directory containing this skill: `<repo>/.opencode/skills/t3meem-expand/`.
All commands below are run **from the repo root**. If your cwd is not the repo root, `cd` there first.

**Follow the steps in order. Do not improvise, do not rename files, do not skip `verify.py`.**

## What counts (the only judgment you need to make)

| INCLUDE (a Saudi lawyer would call it تعميم) | EXCLUDE |
|---|---|
| تعميم (any agency: CMA, SFDA, SAMA, الموانئ, MOJ, Tourism, SOCPA, Jeddah, NCA…) | أنظمة، لوائح تنفيذية، مراسيم ملكية (except «أمر ملكي تعميمي» — include, flagged) |
| برقية تعميمية (from مجلس الوزراء, often printed in أم القرى) | قرارات فردية: SFDA import bans (حظر مؤقت), banned-country lists, appointments |
| آليات وإجراءات تنفيذية / ضوابط / توجيهات تنفيذ | News items, service launches (e.g. "customs rulings now open to all"), filing reminders |
| إعلان توجيهي للجهات الحكومية / إعلان تطبيق قاعدة (e.g. ZATCA top-up tax) | Anything non-Saudi (the "هيئة تنظيم النقل البري" invoice circular is Jordanian — reject) |
| — | **Company-specific shareholder notices**: CMA «تعميم المساهمين – شركة …» and «مستند العرض الموجه لمساهمي شركة …» (6 items were dropped for this reason) — they concern one company's shareholders/offer, not how a law is implemented |

Test: *does it bind/guide agencies or regulated entities generally on how an existing law/regulation is applied, without being a law itself?* If yes → include. Company-specific investor/shareholder documents → exclude.
`update_arbiter_data.py` and `audit_gaps.py` auto-skip arbiter titles containing `تعميم المساهمين`, `تعميم مساهمي`, `مستند العرض الموجه لمساهمي`.
When borderline → include and explain in `note`.
Window rule: filter on **`greg` = publication date (YYYY-MM-DD)**, inclusive `[since, until]` from `_data/window.json`.
Items with `greg >= recent_start` get the «آخر أسبوعين» chip automatically.

## Fast path — one command

```sh
python3 .opencode/skills/t3meem-expand/scripts/expand.py --since 2026-12-08 --until 2026-12-21
```

This runs: window.json update → arbiter harvest → originals sync → arbiter data merge → rebuild → `jekyll build`
→ `verify.py` (must print `OK`; a failure aborts) → writes `/tmp/t3meem-harvest/SWEEP.md` → `audit_gaps.py`
→ `coverage_audit.py` (ledger → `docs/COVERAGE.md`, advisory so GAPs can be worked through).
It is safe to re-run; it uses the cache unless you add `--refresh`.

## Full workflow (same as expand.py, for when you need control)

**Step 1 — set the window** in `_data/window.json` (or pass `--since/--until/--recent-start` to `expand.py`):
`since`, `until`, `recent_start` (defaults to `until − 13 days`), `label_ar`, `recent_label_ar`, `collected`.

**Step 2 — harvest arbiter.sa** (all pages → `/tmp/t3meem-harvest/items.jsonl`):
```sh
python3 .opencode/skills/t3meem-expand/scripts/harvest_arbiter.py --since YYYY-MM-DD --until YYYY-MM-DD [--refresh]
```
Expected: `in-window تعميم (..): N`. If network fails, the cache in `/tmp/t3meem-harvest` is reused.

**Step 3 — sync originals** (only `kind=تعميم` inside the window):
```sh
python3 .opencode/skills/t3meem-expand/scripts/sync_originals.py --since YYYY-MM-DD --until YYYY-MM-DD
python3 .opencode/skills/t3meem-expand/scripts/update_arbiter_data.py
```
`NO-FILE` on a line means no downloadable file was found automatically. Check that item in
`sources-playbook.md` §"Per-agency fixes" and add it by hand (step 5).

**Step 4 — rebuild, build, verify:**
```sh
python3 .opencode/skills/t3meem-expand/scripts/rebuild.py
jekyll build -d _site
python3 .opencode/skills/t3meem-expand/scripts/verify.py
```
`verify.py` MUST print `OK: ...` and exit 0. Fix any `FAIL` before continuing (see Troubleshooting).

**Step 5 — sweep what arbiter does not cover.** Open `/tmp/t3meem-harvest/SWEEP.md` and complete every
checkbox. Run the gap auditor first — it checks SAMA, SFDA, CMA (circular PDFs + PR + NEWS), arbiter cache
and Umm Al-Qura Fridays automatically:
```sh
python3 .opencode/skills/t3meem-expand/scripts/audit_gaps.py
```
- Every `[GAP]` line names the source, date, URL and the exact next action. Handle each one:
  - `arbiter` → run the suggested `sync_originals.py --slugs …` + `update_arbiter_data.py`.
  - `SAMA` / `SFDA` / `CMA-PR` / `CMA-NEWS` → download original, add a record to `_data/manual_items.json`.
  - `CMA-circular` → open the PDF, read page 1 (render it to PNG below), if in window save as
    `assets/pdf/cma-<num>.pdf` and add to manual_items.
  - `UmmAlQura` → process that Friday's issue (below) and record it in `_data/uqn_issues.json`.
- **Automated website inspection (all 96 registered bodies):**
  ```sh
  python3 .opencode/skills/t3meem-expand/scripts/inspect_websites.py
  ```
  It fetches each authority's official listing URL plus up to 2 relevant internal pages
  (تعاميم / أنظمة ولوائح / قرارات وإعلانات / أخبار), extracts circular-like links, and diffs them
  against the baseline in `_data/inspection_state.json`. New unmatched candidates go to `docs/INBOX.md`;
  status/errors are written to `docs/WEBSITE_INSPECTIONS.md`. A healthy fresh inspection with no pending
  candidates satisfies the authority freshness rule in `verify.py`/`coverage_audit.py`. 
  Sites that fail (DNS/HTTP 403/WAF/JS challenge) are listed in the report and still need a dated manual
  fallback entry `sweep_log.authorities.<id> = {checked, found, notes}`. After handling new candidates,
  accept the baseline with `inspect_websites.py --update-baseline`.
- Then do what remains genuinely manual (also listed in SWEEP.md §C):
  Arabic web searches for each month in the window (and a dated visual check for any authority whose
  automated inspection failed). **Record every manual check** in `_data/sweep_log.json`
  (`checked` date = collection date, `found` = item ids). `coverage_audit.py` treats a manual source with no
  entry, or one that is old and has no fresh automated inspection, as a GAP.
  **Manual authorities:** `_data/authorities.json` lists every body (auto / aggregator / manual).
  New entities surface through inspection or manual sweeps: IA (15 Nov 2026 reinsurance circular) and GOSI
  (16 Nov 2026 employer-services circular) were found only by a manual sweep, not by any index.
- **Umm Al-Qura recipe (visual, never trust extracted Arabic text):**
  0. One command does steps 1–2: `python3 .opencode/skills/t3meem-expand/scripts/uqn_issue.py YYYY-MM-DD`
     (downloads `assets/pdf/uqn-issue-<date>.pdf` if missing and renders `hot` pages as paired PNGs under `/tmp/t3meem-png/uqn-<date>/`).
  1. `https://portal.uqn.gov.sa/digital?date=YYYY-MM-DD` → find `pdf-download/<id>` → download
     `https://www.uqn.gov.sa/pdf-download/<id>` → save as `assets/pdf/uqn-issue-<date>.pdf`.
  2. Render candidate pages (pages whose extracted text contains تعميم/برقية/آليات), then **look at the images**:
     ```sh
     uv run --with pypdfium2 --with pillow python - <<'PY'
     import pypdfium2 as pdfium
     pdf = pdfium.PdfDocument('assets/pdf/uqn-issue-2026-12-04.pdf')
     pdf[7].render(scale=1.6).to_pil().save('/tmp/uqn_page.png')   # 0-based index
     PY
     ```
     Read `/tmp/uqn_page.png` with the image-reading tool. Look for: تعميم، برقية تعميمية، أمر ملكي تعميمي، آليات.
  3. Add one record to `_data/uqn_issues.json`: `{"date","issue","pdf","reviewed","found":[ids]}` (even if nothing found).

**Step 6 — add manual items** (shape — copy an existing record from `_data/manual_items.json`):
```json
{"id":"kebab-case","kind":"تعميم","entity":"…","issuer":null,"num":"2613524","title":"…",
 "hijri":null,"greg":"2026-10-29","pdf":"/assets/pdf/<id>.pdf","html":null,
 "source":"https://…","note":"…"}
```
- Save the original file first: `assets/pdf/<id>.pdf` (or snapshot `assets/html/<id>.html`).
- `greg` is the publication date. `id` is unique kebab-case (it is also the card anchor `#item-<id>`).
- Every item needs at least one existing local file (`pdf` or `html`).

**Step 7 — finish + prove coverage:**
```sh
python3 .opencode/skills/t3meem-expand/scripts/rebuild.py
jekyll build -d _site
python3 .opencode/skills/t3meem-expand/scripts/verify.py
python3 .opencode/skills/t3meem-expand/scripts/audit_gaps.py
python3 .opencode/skills/t3meem-expand/scripts/inspect_websites.py
python3 .opencode/skills/t3meem-expand/scripts/coverage_audit.py
python3 .opencode/skills/t3meem-expand/scripts/selftest.py
```
Definition of done:
- [ ] `verify.py` prints `OK` (no WARN unreferenced assets)
- [ ] `audit_gaps.py` prints `RESULT: 0 gap(s)` / `CLEAN`
- [ ] `inspect_websites.py` report generated; any failed sites documented/checked manually, no unexplained pending candidates
- [ ] `coverage_audit.py` prints `CLEAN` and regenerates `docs/COVERAGE.md` (0 gaps, 0 orphans)
- [ ] every checkbox in `SWEEP.md` is done or explicitly ruled out; manual checks recorded in `_data/sweep_log.json`
- [ ] README count + table updated; docs updated if anything new was learned
- [ ] server restarted if running (`serve` uses `--no-watch`), and `git commit` done

Restart server (run the kill and the serve in **separate** commands — `pkill` otherwise kills its own shell):
```sh
pkill -f "[j]ekyll serve"
```
```sh
cd <repo> && jekyll serve -H 0.0.0.0 -P 4000 --no-watch
```

## Direct-source harvesters (status)

| Body | Direct source | Harvester |
|---|---|---|
| CMA | cma.gov.sa circulars PDFs + PR/NEWS | `coverage_audit.py` / `monitor.py` |
| SAMA | rulebook.sama.gov.sa circulars table | `coverage_audit.py` / `monitor.py` |
| SFDA | sfda.gov.sa/ar/circulars cards | `coverage_audit.py` / `monitor.py` |
| Umm Al-Qura | weekly issue PDFs via digital?date= | `uqn_issue.py` |
| وزارة السياحة (MT) | mt.gov.sa/ar/guidelines-and-regulations (needs full browser headers; `<li class="doc">` list with time[datetime] + cdn PDF/PNG; 8 circulars in window — 6 were missed by arbiter) | `harvest_mt.py` (monitor runs it) |
| الموانئ (Mawani) | mawani.gov.sa Strapi `GET /api/circulars` (203 circulars, 3 pages; date filters) | `harvest_mawani.py` (called by monitor) |
| هيئة التأمين (IA) | ia.gov.sa/ar/Regulations «التعاميم» tab (ASP.NET postback; 293 items, 33 pages, last listed 2026-08-13) | `harvest_ia.py` (page 1 checked by monitor) |
| SOCPA | socpa.org.sa/Socpa/LQ/2028.aspx «تعاميم لمكاتب المحاسبة» (Hijri dates; h2g conversion) | `coverage_audit.py` socpa source |
| HRSD (news RSS) | hrsd.gov.sa/ar/rss.xml (direct RSS, 50 latest) | `harvest_feeds.py` (called by monitor) |
| **All 96 bodies** | official listing URL from `authorities.json` + up to 2 discovered internal pages (تعاميم/أنظمة/قرارات/أخبار) | `inspect_websites.py` (called by monitor + ci.sh); baseline diff → `docs/INBOX.md` + `docs/WEBSITE_INSPECTIONS.md` |
| Failed sites (DNS/HTTP 403/WAF/JS challenge) | e.g. `muhu`, `edaa`, `gae`, `srca`, `sgs` | dated manual fallback in `sweep_log.authorities.<id>` |

Aggregators (arbiter, rufof via `watch_indexes.py`, bawadir via `bawadir_probe.py`) are secondary; always archive the official original.

## Proof of completeness — the coverage ledger (`coverage_audit.py`)

Run: `python3 .opencode/skills/t3meem-expand/scripts/coverage_audit.py`

- Every candidate visible on a canonical source listing inside the window gets exactly one disposition:
  `archived` (with an item id) or `excluded` (with a reason). Anything else is a `GAP`; archived items no
  source accounts for are `ORPHANS`. Exit 0 only when both are zero.
- Auto-checked: arbiter cache, SAMA list, SFDA list, CMA latest 15 `CircularNNN.pdf` (capital-C series only),
  CMA PR page and NEWS page (every in-window card is classified), Umm Al-Qura Fridays from `_data/uqn_issues.json`.
- Manual sources are covered through `_data/sweep_log.json` keys `zatca`, `chambers`, `web_search`, plus
  `cma_pdf_dates.checked_files` for unarchived recent CMA PDFs. `zatca`/`chambers` and manual authorities can
  also be proven fresh by a healthy automated inspection (`_data/inspection_state.json`, same `collected`
  date, no pending new candidates). `web_search` has no website to inspect and stays manual.
- Outputs: `_data/coverage.json` + `docs/COVERAGE.md`. When a GAP appears, handle it — never silence it.

## Ongoing monitoring — end goal (`monitor.py`)

Once a window is clean, watch for newly issued circulars:
```sh
python3 .opencode/skills/t3meem-expand/scripts/harvest_arbiter.py --refresh
python3 .opencode/skills/t3meem-expand/scripts/monitor.py          # range: day after window.until .. today
```
- Read-only: writes `docs/INBOX.md`, prints `[NEW]` lines with URL + next action. Exit 1 = pending items.
- **Website inspection**: runs `inspect_websites.py` over ALL registered authority listings automatically
  (cached HTTP), reporting new circular-like links and flagging failed sites; state `_data/inspection_state.json`,
  report `docs/WEBSITE_INSPECTIONS.md`. `--skip-inspect` opts out for offline runs; `--skip-watch` skips the rufof watcher (both are used by `ci.sh` to avoid duplicate passes).
- Watches arbiter cache, SAMA, SFDA, any new CMA `CircularNNN.pdf` not archived/not dated in sweep_log,
  **IA's own circular list** (direct postback via `harvest_ia.py`, page 1),
  CMA PR/NEWS circularish cards, unreviewed Umm Al-Qura Fridays, plus **undated title indexes** via
  `watch_indexes.py` (rufof.com agency lists for SAMA/IA/MOJ/MOMAH/HRSD; baseline hashes in `_data/watch_state.json`).
- **Cross-check aggregators are secondary**: `bawadir_probe.py` harvests bawadir.io's 78 regulators for the window
  into `_data/bawadir_window.json` (fed to the ledger); rufof via `watch_indexes.py`; arbiter. They never replace
  the official source — always archive the agency original and put the direct URL in `source`.
- Arabic web search remains manual (ZATCA/chambers websites are covered by `inspect_websites.py`).
- Schedule it (`ops/cron.example` / `.github/workflows/t3meem.yml`; full process map in `docs/how-to-automate.md`); process the inbox with the normal add-item flow.
- After handling rufof new-title alerts, accept the new baseline: `python3 .opencode/skills/t3meem-expand/scripts/watch_indexes.py --update-baseline`.
- After handling website-inspection alerts/baseline changes, accept the new baseline:
  `python3 .opencode/skills/t3meem-expand/scripts/inspect_websites.py --update-baseline`.

## NEVER

- **Never hand-edit generated files**: `_data/circulars.json`, `_data/groups.json`, `_data/meta.json`,
  `assets/data/circulars.json`, `_site/`, `_data/inspection_state.json`, `docs/WEBSITE_INSPECTIONS.md`.
  They are regenerated by `rebuild.py`/`inspect_websites.py`/`jekyll build`.
  Edit sources only: `_data/arbiter_items.json`, `_data/manual_items.json`, `_data/window.json`,
  `_data/uqn_issues.json`, `_data/authorities.json`, `index.html`; baseline changes go through
  `inspect_websites.py --update-baseline`.
- **Never** drop the `target="_blank" rel="noopener"` on outbound links; never remove the dark-mode toggle.
- **Never** put a live URL as the only copy of an original — always save the file under `assets/`.
- **Never** modify items to fit the window: change the window instead.
- If the original PDF contradicts stored metadata (number/date/title), put the correction in `_data/overrides.json` (per id) — do not edit the generated file.
- **Never silence a GAP** in `coverage_audit.py`: either archive the candidate or record why it is excluded.
- **Reconcile beyond the cycle**: after every cycle run `reconcile.py` (docs/scripts/counts consistency), `verify.py`, `coverage_audit.py`, `monitor.py` and commit.
- **Never trust extracted Arabic PDF text** for dates/titles — render pages to PNG with `render_pdf.py` and read the images.
- **Direct sources first**: build/maintain direct harvesters for each body (CMA/SAMA/SFDA/Umm Al-Qura are direct today). Aggregators (arbiter, rufof, bawadir) are cross-checks; if an aggregator shows a circular, archive the official original and cite the agency URL.
- CMA press releases are circulars even when the title says «تهيب» or «تعتمد الأحكام التنظيمية» (not only «تعمم»).
- Some bodies (هيئة التأمين، التأمينات الاجتماعية، وزارات…) publish circulars only via news/disclosures and have no machine-readable index. They live in `authorities.json` as `manual`; every cycle needs either a fresh healthy automated inspection (`_data/inspection_state.json`, no pending candidates) or a dated `sweep_log.authorities.<id>` fallback entry when the site blocks automated checks. Never claim coverage of a body that isn't in `authorities.json` — add it there first.

## Troubleshooting

For adding one circular or correcting an existing item, follow `docs/how-to-add-one-circular.md`.
For running, inspecting and publishing the site (Jekyll, `baseurl`, GitHub Pages), follow `docs/how-to-run-and-publish.md`.

| Symptom | Fix |
|---|---|
| `sync_originals` prints `NO-FILE` | open the arbiter detail page, use its «الملفّ»/«المصدر الرسمي»; SFDA needs a browser UA **and** `Referer`; MOJ shares one PDF (`moj-monthly-report-91.pdf`); SOCPA is `GetFile.aspx?guid=…` (magic-bytes detection now handles both automatically) |
| `inspect_websites.py` reports a failed site | check `docs/WEBSITE_INSPECTIONS.md`: fix the listing URL in `authorities.json` if the body moved/renamed, or record a dated manual fallback in `sweep_log.authorities.<id>` for WAF/JS-blocked sites |
| `verify.py` says `missing file` | the record points at a path that does not exist — download it into `assets/` or set the field to `null` |
| `verify.py` says `out of sync` | run `rebuild.py` then `jekyll build -d _site` |
| `verify.py` says `overrides.json references unknown ids` | the key must be an existing item `id`; fix the key or move the correction to `_data/manual_items.json` |
| `audit_gaps.py` lists a `[GAP]` you believe is excluded | verify it is a قرار/لائحة; if genuinely excluded, do nothing (only SFDA حظر/قائمة are auto-skipped) — otherwise add it |
| arbiter dates look wrong | the parser maps `<bdi>DATE</bdi>` by the following `هـ`/`م`; do not change that logic |
| uqn `api/widget/52/json` ignores `date_range`/`pdfnumber` | expected — it only supports `query` + `pgno`; scan issues via the digital pages instead |
| uqn Arabic text is garbled | expected — render pages to PNG and read the image |
| `pkill -f "jekyll serve"` kills your own shell | run `pkill -f "[j]ekyll serve"` in its own command, then start serve separately |
| rufof watcher floods with old titles | baseline was missing or index shape changed — it auto-resets on >200 new; otherwise run `watch_indexes.py --update-baseline` after clearing the inbox |
| server shows old data | it runs with `--no-watch`: `jekyll build -d _site` then restart it |
| `coverage_audit.py` reports an ORPHAN | the item is real but no ledger source accounts for it: add it to the matching source or to `sweep_log.json` found list |
| `coverage_audit.py` reports a CMA-circular GAP | new `CircularNNN.pdf`: render page 1 with `render_pdf.py`, read its date; archive it if in window, else add it to `sweep_log.cma_pdf_dates.checked_files` |
| CMA PR/NEWS card is unclassified (GAP) | read it; if it is a circular add it (save HTML snapshot + manual_item); else add a pattern to `NON_CIRCULAR` in `common.py` |
| need to read a PDF page | `uv run --with pypdfium2 --with pillow --with pypdf python .opencode/skills/t3meem-expand/scripts/render_pdf.py <pdf> hot --pair --top 0.8` then read the PNGs |

## Files

- Sources: `_data/window.json`, `_data/arbiter_items.json`, `_data/manual_items.json`, `_data/uqn_issues.json`, `_data/overrides.json`, `_data/sweep_log.json`, `_data/authorities.json`, `_data/feeds.json`
- Generated: `_data/circulars.json`, `_data/groups.json`, `_data/meta.json`, `assets/data/circulars.json`, `_data/coverage.json`, `docs/COVERAGE.md`, `docs/INBOX.md`, `docs/WEBSITE_INSPECTIONS.md`, `_site/`
- State: `_data/watch_state.json` (rufof title baselines — update only with `watch_indexes.py --update-baseline`), `_data/inspection_state.json` (website baselines/checks — update only with `inspect_websites.py`)
- Site: `index.html` (search, entity/recent filters, permalinks, dark mode, JSON link), `_config.yml`,
  `.github/workflows/jekyll-gh-pages.yml`; guide: `docs/how-to-run-and-publish.md`
- Fetch profiles: `_data/fetch_profiles/<id>.json` + `docs/fetch/<id>.md` (per-authority best fetch method; loaded automatically by `inspect_websites.py`; validated/proven by `verify_site_profile.py --id <id> --live`).
- Scripts: `scripts/{expand,harvest_arbiter,sync_originals,update_arbiter_data,rebuild,verify,audit_gaps,coverage_audit,inspect_websites,verify_site_profile,monitor,watch_indexes,bawadir_probe,harvest_ia,harvest_mawani,harvest_mt,harvest_feeds,auto_ingest,probe_authorities,reconcile,render_pdf,uqn_issue,gen_authorities_doc,selftest}.py` + `common.py` (cached HTTP/TLS/status + Arabic matching) + `sources.py` (shared source parsers) · repo `ci.sh`
- Details: `references/sources-playbook.md` (every source + per-agency fixes), `references/site-and-data.md`, `docs/WEBSITE_INSPECTIONS.md`
