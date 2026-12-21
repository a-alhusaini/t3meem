---
name: T3meem Expand
description: Expand, refresh, verify or fix the t3meem archive of Saudi administrative circulars (تعاميم) — harvest new windows of time from arbiter.sa, Umm Al-Qura and agency sites, download originals, rebuild the Jekyll data, verify links, and update the docs. Use for any work on the t3meem project.
---

# T3meem Expand

Project repo: the `t3meem` directory (this skill lives at `<repo>/.opencode/skills/t3meem-expand/`).
It is a Jekyll site whose source of truth is JSON in `_data/`, with saved originals under `assets/`.

**Inclusion rule (the whole point):** include anything a Saudi legal professional would file under *تعاميم* —
an instrument that changes, clarifies, or unifies **how** laws/regulations are applied **without being a law itself**:
تعميم، برقية تعميمية، توجيه، آليات وإجراءات تنفيذية، إعلان توجيهي للجهات الحكومية، أمر ملكي تعميمي (flagged).
**Exclude:** أنظمة، لوائح تنفيذية، قرارات مجلس وزراء التأسيسية، قرارات فردية (e.g. SFDA import bans), news/service announcements that change no rule.

Read before acting:
- `references/sources-playbook.md` — every source, endpoint, quirk, and the pitfalls that already bit us.
- `references/site-and-data.md` — data schema, files, site features, manual item recipe.

## Workflow — new window or refresh

1. **Set the window** in `_data/window.json`:
   `since`, `until` (Gregorian, inclusive), `recent_start` (first day of the "آخر أسبوعين" chip),
   `label_ar`, `recent_label_ar`, `collected`. `greg` dates are publication dates.

2. **Harvest the arbiter catalogue** (all pages, cached under `/tmp/t3meem-harvest`):
   ```sh
   python3 .opencode/skills/t3meem-expand/scripts/harvest_arbiter.py --since 2026-09-21 --until 2026-12-21
   ```
   Only `kind == "تعميم"` is in scope. Confirm the printed in-window count.

3. **Sync originals for in-window arbiter items** (detail page snapshot + official PDF/image):
   ```sh
   python3 .opencode/skills/t3meem-expand/scripts/sync_originals.py --since 2026-09-21 --until 2026-12-21
   python3 .opencode/skills/t3meem-expand/scripts/update_arbiter_data.py
   ```
   If a file shows `NO-FILE`, apply the per-agency fixes in the playbook (SFDA Referer, SOCPA, MOJ, …)
   and re-run `update_arbiter_data.py` (it reads `originals.json` in the cache).

4. **Sweep the sources arbiter does not cover or lags behind** (see playbook for URLs):
   - **Umm Al-Qura** — weekly Fridays via `portal.uqn.gov.sa/digital?date=YYYY-MM-DD` → `/pdf-download/<id>`.
     Render hot pages to PNG with `pypdfium2` and **read the images**; never trust extracted Arabic text.
     Add NCA circulars, برقيات تعميمية, and anything in the إعلانات/قرارات وأنظمة pages.
   - **CMA** — `RulesRegulations/circulars/Pages/default.aspx` (Circular14x–15x PDFs) + MediaCenter PR/NEWS.
   - **SFDA** — `sfda.gov.sa/ar/circulars` listing (look at the "تعميم" entries, skip "قرار" bans).
   - **SAMA Rulebook**, **ZATCA announcements**, **chambers** (e.g. Asharqia) for ministerial circulars.
   - **Arabic web search**: `"تعميم" + agency + month/2026`.
   Add each find to `_data/manual_items.json` (copy the shape of an existing record; download the original
   into `assets/pdf/` or `assets/html/`; use kebab-case `id`, `greg` = publication date, optional `note`).

5. **Rebuild + verify + restart**:
   ```sh
   python3 .opencode/skills/t3meem-expand/scripts/rebuild.py
   jekyll build -d _site
   python3 .opencode/skills/t3meem-expand/scripts/verify.py     # must print OK
   pkill -f "[j]ekyll serve"; jekyll serve -H 0.0.0.0 -P 4000 --no-watch   # serve runs with --no-watch
   ```

6. **Update docs**: README counts/table, `docs/how-to-expand.md`, and this skill if a new quirk was learned.

## Hard-won rules (do not regress)

- **Arbiter dates**: each chip is `<bdi>YYYY-MM-DD</bdi>` followed by `هـ` or `م`. Map by the suffix,
  not by position — a positional parser silently dropped 23 in-window items.
- **uqn.gov.sa API** (`/api/widget/52/json`): only `query` and `pgno` work; `date_range` and `pdfnumber` are ignored.
  There is no تعميم category; full-text "تعميم" returns noise.
- **PDF text extraction** on gazette issues is garbled/mixed-column: render to images
  (`uv run --with pypdfium2 --with pillow`) and inspect with the read tool.
- **SFDA** downloads return a 245-byte WAF rejection unless the request carries a browser UA **and** a
  `Referer` from the circular page.
- **MOJ** five monthly-report items all point to one PDF (`moj-monthly-report-91.pdf`); copy the snapshot to
  `assets/html/moj-monthly-report-91.html` and link it from each item.
- **Don't include**: SFDA import-ban `قرار`s, لوائح/أنظمة from the gazette, news/service announcements,
  and beware non-Saudi lookalikes (the "هيئة تنظيم النقل البري" invoice circular is Jordanian).
- **Site invariants**: every source link has `target="_blank" rel="noopener"`; dark mode toggle must stay;
  the page must keep working without a build step beyond `jekyll build`.
