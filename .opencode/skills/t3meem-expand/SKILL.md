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
→ `verify.py` → `audit_gaps.py` → writes `/tmp/t3meem-harvest/SWEEP.md`.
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
- Then do the manual sources that are **not** auto-checked (also listed in SWEEP.md §C):
  ZATCA announcements, chambers (Asharqia/Abha), Arabic web searches for each month in the window.
- **Umm Al-Qura recipe (visual, never trust extracted Arabic text):**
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

**Step 7 — finish:**
```sh
python3 .opencode/skills/t3meem-expand/scripts/rebuild.py
jekyll build -d _site
python3 .opencode/skills/t3meem-expand/scripts/verify.py
python3 .opencode/skills/t3meem-expand/scripts/audit_gaps.py
```
Definition of done:
- [ ] `verify.py` prints `OK` (no WARN unreferenced assets)
- [ ] `audit_gaps.py` prints `RESULT: 0 gap(s)` and `CLEAN`
- [ ] every checkbox in `SWEEP.md` is done or explicitly ruled out
- [ ] README count + table updated; docs updated if anything new was learned
- [ ] server restarted if running (`serve` uses `--no-watch`), and `git commit` done

Restart server (run the kill and the serve in **separate** commands — `pkill` otherwise kills its own shell):
```sh
pkill -f "[j]ekyll serve"
```
```sh
cd <repo> && jekyll serve -H 0.0.0.0 -P 4000 --no-watch
```

## NEVER

- **Never hand-edit generated files**: `_data/circulars.json`, `_data/groups.json`, `_data/meta.json`,
  `assets/data/circulars.json`, `_site/`. They are regenerated by `rebuild.py` / `jekyll build`.
  Edit sources only: `_data/arbiter_items.json`, `_data/manual_items.json`, `_data/window.json`,
  `_data/uqn_issues.json`, `index.html`.
- **Never** drop the `target="_blank" rel="noopener"` on outbound links; never remove the dark-mode toggle.
- **Never** put a live URL as the only copy of an original — always save the file under `assets/`.
- **Never** modify items to fit the window: change the window instead.
- If the original PDF contradicts stored metadata (number/date/title), put the correction in `_data/overrides.json` (per id) — do not edit the generated file.

## Troubleshooting

| Symptom | Fix |
|---|---|
| `sync_originals` prints `NO-FILE` | open the arbiter detail page, use its «الملفّ»/«المصدر الرسمي»; SFDA needs a browser UA **and** `Referer`; MOJ shares one PDF (`moj-monthly-report-91.pdf`); SOCPA is `GetFile.aspx?guid=…` (magic-bytes detection now handles both automatically) |
| `verify.py` says `missing file` | the record points at a path that does not exist — download it into `assets/` or set the field to `null` |
| `verify.py` says `out of sync` | run `rebuild.py` then `jekyll build -d _site` |
| `audit_gaps.py` lists a `[GAP]` you believe is excluded | verify it is a قرار/لائحة; if genuinely excluded, do nothing (only SFDA حظر/قائمة are auto-skipped) — otherwise add it |
| arbiter dates look wrong | the parser maps `<bdi>DATE</bdi>` by the following `هـ`/`م`; do not change that logic |
| uqn `api/widget/52/json` ignores `date_range`/`pdfnumber` | expected — it only supports `query` + `pgno`; scan issues via the digital pages instead |
| uqn Arabic text is garbled | expected — render pages to PNG and read the image |
| `pkill -f "jekyll serve"` kills your own shell | run `pkill -f "[j]ekyll serve"` in its own command, then start serve separately |
| server shows old data | it runs with `--no-watch`: `jekyll build -d _site` then restart it |

## Files

- Sources: `_data/window.json`, `_data/arbiter_items.json`, `_data/manual_items.json`, `_data/uqn_issues.json`, `_data/overrides.json`
- Generated: `_data/circulars.json`, `_data/groups.json`, `_data/meta.json`, `assets/data/circulars.json`, `_site/`
- Site: `index.html` (search, entity/recent filters, permalinks, dark mode, JSON link), `_config.yml`
- Scripts: `scripts/{expand,harvest_arbiter,sync_originals,update_arbiter_data,rebuild,verify,audit_gaps}.py`
- Details: `references/sources-playbook.md` (every source + per-agency fixes), `references/site-and-data.md`
