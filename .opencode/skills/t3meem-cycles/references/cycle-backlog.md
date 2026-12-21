# t3meem cycle backlog (20 → 100)

Each line is a candidate cycle. Prefer cycles that add a **direct-from-source** harvester or a
real correctness/source finding over tooling. A cycle is done when its code/data/finding is
committed and the whole-project reconciliation (step 4 in SKILL.md) is green.

## A. Direct-source harvesters still missing (priority)
20. Direct harvester for **الهيئة العامة للموانئ (Mawani)** — `mawani.gov.sa/regulations/circulars` (titles/dates/PDFs) instead of relying on arbiter.
21. Direct harvester for **وزارة السياحة (MT)** — `mt.gov.sa/ar/guidelines-and-regulations#circulars` (PDF + webp circulars).
22. Direct harvester for **CHI** `chi.gov.sa/Rules/Pages/DecisionsCirculars.aspx` — find the SharePoint list/REST or JS data source the page uses; parse titles + doc PDFs.
23. Direct harvester for **ZATCA «التعاميم الجمركية»** (`eservices.zatca.gov.sa/sites/sc/ar/advices/Pages/Pages/LandingPage.aspx`) — find its SharePoint list name/view or API and page through it.
24. Direct harvester for **ZATCA tax/AEOI circulars** (`zatca.gov.sa/ar/RulesRegulations/InformationExchange/Pages/circulars.aspx`) — parse list.
25. Direct feed for **MOMAH** news/دليل announcements (find working RSS/JSON endpoint; `/ar/rss.xml` 404, `/rss.xml` is HTML).
26. Direct feed/harvester for **وزارة التجارة** (mc.gov.sa) — find its regulations/circulars/news endpoint (site blocks plain curl TLS; try API/UA/cookies).
27. Direct harvester for **GOSI** circulars/news (`gosi.gov.sa` — news list / possible RSS/JSON).
28. Direct harvester for **SASO** technical-regulation updates (`saso.gov.sa` postbacks / listing).
29. Direct harvester for **Saudi Exchange / Edaa** circulars (Akamai 403 on curl — try RSS/API/mirror endpoints).
30. Direct harvester for **هيئة الزكاة/التأمين** already done; next: **WERA, GSAS/سدايا, NCA** publications pages if parseable.

## B. Source discovery sweeps (each sweep = 1 cycle, record findings in authorities.json + playbook)
31. Probe `/rss.xml`, `/feed`, `/sitemap.xml` across all 59 registry bodies; add every working feed to `_data/feeds.json`.
32. Probe SharePoint `/_api/web/lists` reachable lists for bodies whose sites are SharePoint (CHI, ZATCA, IA, others).
33. Arabic web-search sweep: `"تعميم" + <each manual body>` for the current window; record anything new in sweep_log.
34. Chambers sweep: all Saudi chambers' «التعاميم» pages (Asharqia, Abha, Riyadh, Dammam, Jeddah, Makkah…) — find others like abhacci.
35. `"تعميم" site:uqn.gov.sa` + gazette «إعلانات» pages for the window: catch agency circulars printed in the gazette.
36. Ministry-of-Commerce/other ministry telegram republished by chambers (like the chemical-permits one) — systematic chamber listing scan.
37. Cross-check **bawadir** regulator-by-regulator for bodies absent from our registry; add missing bodies.
38. Cross-check **rufof** titles for in-window circulars not surfaced by date filters (manual sampling of recent titles).
39. Probe **rayhanai.com** pagination/API; if workable add as a cross-check probe (not primary).
40. Probe **qanoniah.com / mediatameen.com / mutabiqalerts / sent.sa** for circular feeds or RSS; add working ones.
41. Search for official **LinkedIn/X** announcement accounts of agencies for circular links (mirror only, archive original).
42. Look for **Umm Al-Qura** older «الديوان الملكي/قرارات» streams to be sure no «برقية تعميمية» is missed (e.g. «تعميم» inside council-decisions pages).

## C. Correctness / verification cycles
43. Re-verify **all Umm Al-Qura issues in window** page-by-page (render + read) against `uqn_issues.json` found lists; log pages checked.
44. Visual re-check of every archived PDF first page vs title (same as earlier audit) after any data change; store result in `docs/VERIFICATION.md`.
45. Check every `source` URL live (HTTP status + title match) → `_data/link_check.json`, fix dead links.
46. Verify every archived item's `greg`/`hijri` against the source document; correct via `overrides.json`.
47. Audit `sweep_log` notes vs registry: every manual body must have a specific finding note (not generic).
48. Confirm coverage ledger has no ambiguous matches: list every `archived` match whose title similarity < 1.0 for manual review.
49. Re-run date logic checks: window boundaries, `recent_start` chip, month grouping for all items.
50. Check that every `excluded` candidate in bawadir has a plausible reason (regulation/guide/news vs circular) and none was wrongly excluded.
51. Verify assets integrity: opens in PDF reader, non-zero size, no WAF HTML saved as PDF; dedupe identical PDFs.
52. Validate all JSON files against schema in `verify.py`; add CSV export test.

## D. Product-of-data / searchability improvements that directly help finding circulars
53. Build `docs/INDEX_BY_BODY.md` (auto) — per-body list of archived circulars with links.
54. Build full-text search over archived HTML snapshots (client-side or static index) so the site can find circulars by content.
55. Add per-item "related circulars" links by entity tags.
56. Generate a per-month `docs/DIGEST.md` listing new circulars and sources checked.
57. Provide `assets/data/circulars.csv` for spreadsheet use.
58. Add keyword/topic tags (e.g. taxes, insurance, labor, customs) generated from title entities for filtering.
59. Add a machine-readable `assets/data/sources.json` (authorities + coverage sources + checked dates).
60. Build `docs/SOURCE_HEALTH.md` (auto) from sweep_log + last fetch timestamps: which direct sources are stale.

## E. Automation / monitoring hardening
61. Move `bawadir_probe`, `harvest_feeds`, `harvest_ia` into `monitor.py` runs as `ci.sh` steps (ensure exit codes correct).
62. Add `monitor --json` consumption example script for cron alerts.
63. Add per-authority newest-item date to `docs/AUTHORITIES.md` (auto from harvesters).
64. Add rufof baseline refresh after each accepted batch (document + test).
65. Add GitHub Action caching for /tmp/t3meem-harvest? (harvest cache across runs).
66. Add `harvest_arbiter` incremental update (fetch only first pages until reaching known slugs) to speed refreshes.
67. Add unit self-tests (`selftest.py`) for normalisation/matching/date parsing/window logic.
68. Add CI failure assertions: coverage CLEAN + verify OK + reconcile OK + monitor no pending (or expected exit code).
69. Add `--window` parameter validation & safe rollover script (`new_window.py --since --until` updates window.json, resets uqn_issues entries beyond? etc.).
70. Add weekly auto-report to `docs/WEEKLY.md` (items added per body, gaps resolved).

## F. Deeper direct-source reverse engineering
71. Reverse-engineer IA paging for pages beyond 1 in monitor check (currently page 1 only) — detect re-listing of older circulars.
72. Find ZATCA's SharePoint list GUIDs / REST endpoints by inspecting network calls in `attachments.js`/`main.js`.
73. Find CHI's data endpoint (JS-rendered list) by inspecting inline scripts; implement CHI harvester.
74. Investigate Mawani/MoT/Tourism sites for JSON APIs behind their listing pages.
75. Investigate **Umm Al-Qura** article API parameters (try `widget_id`, category ids, `pdfnumber`) to enumerate «قرارات وأنظمة» by issue directly.
76. Check whether `uqn.gov.sa` has an RSS/Atom feed (discover via page source) and add to feeds.
77. Look into **Saudi Business Center / Invest Saudi** circular feeds.
78. Explore **GACA AIC / AIM** publications, **SASO technical regulations**, **SFDA drug circulars withdrawal** pages.
79. Check **Saudi Exchange** issuer disclosures via alternate official API endpoints for IA/GOSI-type circular news.
80. Explore **HRSD** «قرارات الوزير» / «الأدلة» pages for circular lists (beyond news RSS).

## G. Expansion of registry & governance
81. Add remaining bodies: universities? royal commissions? development authorities (RCRC, RCU, Qiddiya…)? — add any with circulars.
82. Add `category` field (regulator/ministry/court/professional body) and render in docs/site.
83. Add per-authority "direct_harvester" field linking to script, shown in COVERAGE/AUTHORITIES docs.
84. Add a `last_new_item` field per authority in registry (auto from circulars.json).
85. Prune registry bodies with no circulars ever and no listing (document why, keep list).

## H. Quality passes & formal proof
86. Re-generate COVERAGE.md with a short methodology header + summary per category (auto/manual).
87. Reconcile all counts across README/docs after every future cycle (script does it; ensure run).
88. Audit and rewrite `docs/sources.md` to be generated partly from authorities.json.
89. Re-run full verification of all PDFs with PNG inspection; fix anything found.
90. Write a `docs/METHODOLOGY.md` explaining inclusion/exclusion criteria with citations from the owner's brief.
91. Add a "how to verify we didn't miss a circular" one-pager (docs/how-to-prove-coverage.md) referencing the ledger.
92. Check the archive against the previous window (e.g. extend backwards to 3 months before Sep 21) to validate the process on a second window.

## I. Final stretch (93–100)
93. Second-window validation run (expand.py on an older 3-month window in a scratch copy) to prove reproducibility.
94. Consolidate backlog outcomes into playbook + skill; remove dead leads.
95. Performance pass: cached fetch TTL tuning, parallelize discover/audit probes in harvesters.
96. Code cleanup: remove dead functions/duplicated parse code; docstrings for every script.
97. Final reconcile: run reconcile.py / verify.py / coverage_audit.py / monitor.py / ci.sh; commit.
98. Update README summary and skill index; bump cycle.json to 98.
99. Final coverage report review (every source line meaningful, no stale excludes).
100. Close-out: full status report (items, candidates, sources, bodies, open leads), tag release, stop.
