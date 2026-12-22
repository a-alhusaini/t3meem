---
name: T3meem Cycles
description: Run and govern the iterative improvement cycles for the t3meem Saudi circulars archive (cycles 1→100). Use when continuing, planning, executing or reconciling any t3meem cycle.
---

# T3meem Cycles

Project: the `t3meem` repo (this skill lives at `<repo>/.opencode/skills/t3meem-cycles/`).
Companion skill: `t3meem-expand` (how to harvest, sync originals, add items, coverage ledger).
This skill encodes the **cycle laws and logic** the owner set. Follow them literally.

## The cycle loop

1. **Pick the next cycle** from `references/cycle-backlog.md` (or devise a new better one;
   keep the counter in `_data/cycle.json` → `{"cycle": N, "done": [...]}`).
2. **Do the cycle work** — focused on data: uncovering new sources, harvesting them, inspecting
   results, checking correctness.
3. **Verify what the cycle produced** (run the relevant script; look at the rendered PNGs when a
   PDF is involved; never trust extracted Arabic text).
4. **Reconcile the WHOLE project at the end of every cycle** — not just this cycle's files:
   - update docs/skill/replay notes affected by what you learned;
   - `python3 .opencode/skills/t3meem-expand/scripts/reconcile.py` (docs/scripts/counts),
   - `python3 .opencode/skills/t3meem-expand/scripts/verify.py`,
   - `python3 .opencode/skills/t3meem-expand/scripts/coverage_audit.py`,
   - `python3 .opencode/skills/t3meem-expand/scripts/monitor.py` (or `./ci.sh`),
   - fix anything drifting even if it came from earlier cycles (counts in README, stale docs,
     missing script references, lint failures);
   - commit with a message naming the cycle(s).
5. **Bump `_data/cycle.json`**, then immediately move to the next cycle.

Do not pause for permission between cycles, and do not stop before **cycle 100**
unless the owner says stop or the stop condition below is literally met.

### Auto-triggering (owner's law, 2026-12-22)

At the end of a cycle a new one must trigger **automatically, without approval**. The mechanism is
`scripts/cycle_runner.py` in this skill:
- loop until cycle 100 / `ops/STOP` exists / `--max-cycles`: pick job from the rotation
  (`arbiter → mt → mawani → ia → roll → feeds → bawadir → rufof`), run it (includes `auto_ingest.py`
  so newly discovered direct-source circulars are downloaded and added automatically), reconcile the
  whole project (rebuild → gen_authorities_doc → verify → coverage_audit → reconcile → jekyll → monitor),
  update `_data/cycle.json`, `git commit`, then **immediately trigger the next cycle**.
- start: `python3 .opencode/skills/t3meem-cycles/scripts/cycle_runner.py --sleep 3 &` (log `/tmp/t3meem-cycle-runner.log`);
  stop gracefully: `touch ops/STOP`.

## Cycle laws (from the owner — do not drift)

1. **Focus = data sources, harvesting, inspection, correctness.** Cycles must uncover new KSA
   circular sources, harvest them, inspect results, or prove correctness. Things that directly or
   indirectly help that count. UI polish, SEO, cosmetics, CI-for-its-own-sake are NOT cycle goals
   (only acceptable as part of reconciliation if they unblock data work).
2. **Aggregators are fine — but never the only capability.** Using aggregators (arbiter, rufof,
   bawadir, rayhanai…) for cross-checks is good. Always also build/maintain the **capacity to
   harvest from the official source itself** (agency site, official gazette). When an aggregator
   shows a circular, archive the official original and put the agency URL in `source`.
3. **Provenance rule:** every item keeps its original file under `assets/pdf|html/` + a direct
   `source` URL. Never rely on a live link as the only copy.
4. **Disposition rule:** every candidate visible on any monitored source in the window must end
   `archived` or `excluded` with a written reason; anything else is a GAP. Never silence a GAP.
5. **Visual verification:** for Arabic government PDFs, render pages to PNG (`render_pdf.py`,
   `uqn_issue.py`) and read the images; never trust extracted text for dates/titles/numbers.
6. **Reconcile beyond the cycle:** at the end of each cycle reconcile the whole project (scripts,
   skills, docs, counts, CI gate), not only the files touched in that cycle. Fix pre-existing drift.
7. **No fluff cycles:** prefer one more direct-source harvester / one more verified circular over
   any cosmetic change.
8. **Evidence in repo:** every cycle leaves a trace — code, data, or a documented finding
   (playbook/docs), committed, with `./ci.sh` green.
9. **Stop condition:** only when literally every resource has been read and every government
   body's updates can be tracked; otherwise keep cycling.

## Hard technical rules (learned — see t3meem-expand skill for details)

- Direct harvesters that exist: CMA (circular PDFs + PR/NEWS), SAMA rulebook, SFDA cards,
  Umm Al-Qura issues (`uqn_issue.py`), IA «التعاميم» postback (`harvest_ia.py`), HRSD RSS
  (`harvest_feeds.py` + `_data/feeds.json`). Aggregators: arbiter cache, rufof baseline
  (`watch_indexes.py`), bawadir snapshot (`bawadir_probe.py`).
- Undated indexes need a hashed baseline (`_data/watch_state.json`) and `--update-baseline`.
- Manual bodies are tracked in `_data/authorities.json`; a missing/stale `sweep_log.authorities.<id>`
  AND a missing/failed/stale automated website inspection (`_data/inspection_state.json`) is a GAP.
  `inspect_websites.py` runs in `monitor.py` and `ci.sh`; failed sites still need a dated manual fallback.
- Cached HTTP lives in `common.py` (`T3MEEM_HTTP_TTL`, default 900s); use it for new harvesters.
- Never edit generated files (`_data/circulars.json`, `groups.json`, `meta.json`, `coverage.json`,
  `assets/data/*`, `_site/`); edit sources/overrides and re-run `rebuild.py`.
- When a PDF contradicts stored metadata → `_data/overrides.json`.
- Company shareholder notices, import-ban decisions, regulations/laws/guides are excluded with
  reasons (don't re-litigate them each cycle).

## Cycle log / state

`_data/cycle.json`:
```json
{"cycle": 20, "last_done": "…", "notes": "…"}
```
Update it each cycle. The backlog file lists candidate cycles 20–100; replace, reorder or invent
better ones freely as long as the laws above hold and data-source coverage keeps growing.
