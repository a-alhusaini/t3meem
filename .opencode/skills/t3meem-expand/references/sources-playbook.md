# Sources playbook — where Saudi circulars live and how to get them

All findings below were learned while building the Sep–Dec 2026 window (17 fresh finds beyond the first pass).
Dates are Gregorian; Hijri is shown when the source provides it.

## 1. arbiter.sa — the richest catalogue (تعاميم + قرارات)

- Listing: `https://law.arbiter.sa/circulars?page=N` (server-rendered HTML, ~30 items/page, 195 pages as of Dec 2026).
- Item page: `https://law.arbiter.sa/circular/<slug>` — contains «المصدر الرسمي» link (agency page),
  «الملفّ» link (direct PDF/image), and sometimes extracted text.
- Kinds: `تعميم` (in scope), `قرار`, `قرار تركز اقتصادي` (out of scope). Entities covered: وزارة العدل (monthly report v91),
  هيئة السوق المالية (shareholder circulars), الهيئة العامة للغذاء والدواء, الهيئة العامة للموانئ,
  وزارة السياحة, البنك المركزي السعودي, الهيئة السعودية للمراجعين والمحاسبين, أمانة محافظة جدة, etc.
- **Lag:** snapshot stopped at 2026-11-18. Everything after that came from agencies/gazette directly.
- **Parser gotcha:** dates render as `<bdi>GREG</bdi>م · <bdi>HIJRI</bdi>هـ` **or** the reverse order.
  Match `<bdi>(\d{4}-\d{2}-\d{2})</bdi>\s*(هـ|م)` and assign by the suffix. Hijri years start `14`.
- Coverage value: arbiter had 27 in-window تعميم vs 9 caught by the naive positional parser.

## 2. Umm Al-Qura (الجريدة الرسمية) — uqn.gov.sa

- Site is an SPA; weekly issues are loaded from `https://portal.uqn.gov.sa/digital?date=YYYY-MM-DD` (Fridays:
  25 Sep, 2, 9, 16, 23, 30 Oct, 6, 13, 20, 27 Nov, 4, 11, 18 Dec 2026 → issues 5186–5201).
- Each digital page embeds `pdf-download/<id>`; download the full issue:
  `https://www.uqn.gov.sa/pdf-download/<id>` (UA needed; about 1–8 MB per issue).
- **Do not trust extracted text**: multi-column Arabic mixes lines and numbers. Render hot pages to PNG:
  `uv run --with pypdfium2 --with pillow python ...` then read the images.
  Locate candidate pages by listing pages whose extracted text contains تعميم/برقية/آليات, then inspect them.
- **API:** `https://www.uqn.gov.sa/api/widget/52/json?query=...&pgno=N` — `query_title`, `date_range`,
  `pdfnumber` are all ignored. Full-text search for "تعميم" is noisy; scan issues instead.
- **No تعميم category exists** in the menu (القرارات / أخبار / إنفوغرافيك / إعلانات).
- **What we found:**
  - تعميم الهيئة الوطنية للأمن السيبراني (تسجيل مزاولي خدمات الأمن السيبراني وخدمات «حصين») — issue 5187 (2 Oct), p36, under الإعلانات.
  - برقية تعميمية 44896 (1448/05/20) — إنشاء مؤسسة مدينة الرياض الصحية — issue 5193 (6 Nov), p4.
  - برقية تعميمية 82241 (1447/10/16) — الاعتراض على المخالفات المرحّلة لمنصة التنفيذ الإدارية — issue 5196 (20 Nov), p4.
  - برقية تعميمية 40725 (1448/05/08) — لائحة شؤون القضاة الوظيفية — issue 5198 (27 Nov); article `uqn-4002504`.
  - أمر ملكي تعميمي 53156 (1448/06/16) — تحويل صندوق دارة الملك عبدالعزيز إلى مؤسسة — issue 5199 (4 Dec), p8.
  - قرار وزير المالية + «الآليات والترتيبات والإجراءات لإنفاذ المادة (11)» — issue 5201 (18 Dec); article `uqn-4002647`.
- **Excluded from the gazette:** لوائح/أنظمة (لائحة العمالة المنزلية، نظام المعاملات، مراسيم ملكية، قرارات مجلس الوزراء التأسيسية).

## 3. هيئة السوق المالية (CMA) — cma.gov.sa

- Official circulars page: `https://cma.gov.sa/RulesRegulations/circulars/Pages/default.aspx`
  → PDFs at `https://cma.gov.sa/RulesRegulations/circulars/Documents/Circular<N>.pdf`.
  Dec 2026 snapshot: Circular149–152 map to:
  | File | No. | Date | Subject |
  |---|---|---|---|
  | Circular149.pdf | 2613523 | 2026-10-29 | التداولات الخوارزمية (20 orders cap, Art. 54) |
  | Circular150.pdf | 2613524 | 2026-10-29 | التعامل في الأسواق المالية خارج المملكة (suitability, 50% margin) |
  | Circular151.pdf | 2613583 | 2026-11-02 | الطروحات الأولية — التعهد بتغطية الطرح |
  | Circular152.pdf | 2613974 | 2026-12-06 | التعاملات المشتبه بها / إيداعات الأطراف الثالثة |
- **PR titles to watch:** press releases titled «تعمم على مؤسسات السوق المالية…»، «تهيب بمؤسسات السوق المالية…» or «تعتمد الأحكام التنظيمية…» are circulars/regulatory decisions even without the word تعمم. Example caught only by the coverage ledger: PR of 30 Sep 2026 «تهيب … الالتزام بالمتطلبات التنظيمية لإقراض الأوراق المالية المدرجة» (`MediaCenter/PR/Pages/Compliance_with_regulatory_requirements_ar.aspx`) → item `cma-securities-lending`.
- **CMA NEWS cards:** classify every in-window card; circulars (e.g. 21 Dec MD&A disclosure, 2 Nov IPO-practice regulations), consultations (تستطلع) and individual decisions (ترخيص/طرح صناديق/موافقة على طلب) are not circulars except the regulatory ones. `coverage_audit.py` holds the classification table.
- **CMA circulars listing:** parse `<h3 title=…>` + nearest `Documents/CircularNNN.pdf` link. Only capital-C 3-digit files (`Circular138.pdf`–`Circular152.pdf`) are the recent series; lowercase `circularNN.pdf` files are the old 2-digit/legacy series.
- News/PR circulars (no numbered PDF yet):
  - 18 Nov 2026 — لقاءات مناقشة النتائج المالية (لقاءان سنويًا): `MediaCenter/PR/Pages/Financial_Results_Discussion_Meetings.aspx`
  - 21 Dec 2026 — الإفصاح ضمن «مناقشة وتحليل الأداء المالي»: `MediaCenter/NEWS/Pages/CMA_N_4176.aspx`
- **Excluded:** CMA «تعميم المساهمين – شركة …» and «مستند العرض الموجه لمساهمي شركة …» (`cma.gov.sa/Market/Circulars/Documents/*.pdf`: ALKATHIRI, RETAL, Saudi_Printing_and_Packaging_ar, SaudiVitrifiedClayPipesCompany_ar, Tabuk_ar, knauf_ar). These are company-specific shareholder/offer notices, not regulatory circulars; `update_arbiter_data.py` and `audit_gaps.py` skip them by title.

## 4. الهيئة العامة للغذاء والدواء (SFDA) — sfda.gov.sa

- Listing: `https://www.sfda.gov.sa/ar/circulars` (webfetch works; curl gets a 245-byte WAF page).
- Downloads need a browser UA **and** `-e "https://www.sfda.gov.sa/ar/circulars/<id>"`:
  `/sites/default/files/2026-11/...pdf`.
- In-window تعميم/آلية:
  - 10 Dec 2026 — آلية فرض ورفع الحظر المؤقت (PDF).
  - 10 Dec 2026 — آلية فرض ورفع الحظر المؤقت على استيراد الأغذية ذات الأصل الحيواني.
  - 24 Nov 2026 — إلزام مستوردي منتجات التبغ بالتسجيل عبر نظام «غد».
  - 10 Nov 2026 — تحديث إجراءات وضوابط المستحضرات الخاضعة للرقابة (PDF 8 pp).
  - 13 Oct 2026 — الالتزام بتطبيق الأنظمة والتعليمات المنشورة على موقع الهيئة.
- **Out of scope (kind = قرار):** temporary import bans (8, 25, 29 Oct; 29 Nov; 1 Dec), banned-country lists.

## 5. البنك المركزي السعودي (SAMA) — rulebook.sama.gov.sa

- List: `https://rulebook.sama.gov.sa/ar/تعاميم-البنك-المركزي` (latest in window: 482034337 on 28 Oct,
  482028988 on 1 Oct). Node pages: `ar/node/<id>`; PDF: `/sites/default/files/ar_net_file_store/SAMA_AR_<id>_VER1.pdf`.
- No newer circulars were listed through 21 Dec (checked 21 Dec).

## 6. هيئة الزكاة والضريبة والجمارك (ZATCA)

- 19 Nov 2026 — إعلان تطبيق الضريبة التكميلية للحد الأدنى المحلي على الكيانات متعددة الجنسيات (750M EUR) من 1 Jan 2027:
  `zatca.gov.sa/ar/MediaCenter/News/Pages/Domestic-Minimum-Top-Up-Tax-on-MNEs.aspx`
- 18 Nov 2026 — إعلان للجهات الحكومية (الرقابة الميدانية على المستودعات الحكومية):
  `.../Elan/Pages/Government-Announcement-18-Nov-2026.aspx`
- Ignored: routine filing-deadline reminders, service expansions (e.g. advance customs rulings 8 Dec).

## 7. Ministry of Commerce + chambers

- The ministry's telegram 10221 (1 Nov 2026, transferring List-II chemical import permits to SFDA from 1 Dec 2026,
  citing Council of Ministers decision 154) was published by **Asharqia Chamber** as circular 20/45558372 (9 Nov 2026):
  `https://www.chamber.org.sa/chamber-service/isc/memos/...` (PDF `/documents/2931/...pdf`).
- Other chambers (Abha: `abhacci.org.sa/Circulars/Details/534`) republish the same — use them to confirm dates.

## 8. Other entities seen in the window

- **الهيئة العامة للموانئ**: circulars 36–41 (`mawani.gov.sa/regulations/circulars`, PDFs `/uploads/temym_...pdf`).
- **وزارة السياحة**: 4 circulars (`mt.gov.sa/ar/guidelines-and-regulations#circulars`; two are webp images).
- **وزارة العدل**: monthly report No. 91 — one PDF (`laws-gateway.moj.gov.sa/apis/legislations/v1/ExportDocument/pdf?Serial=ruEm3XmyZQySm6gWFMms8w`) carries 5 circulars (13/ت/10038–10050). The TameemPortal itself is a non-queryable SharePoint; arbiter indexes it.
- **ساما** and **CMA** sources above; **هيئة المراجعين والمحاسبين** (SOCPA) via `socpa.org.sa/CMSPages/GetFile.aspx?guid=...`.

## 9. Web search queries that worked (Arabic)

- `"تعميم" "هيئة السوق المالية" نوفمبر 2026 OR ديسمبر 2026`
- `"تعميم" "وزارة العدل" OR "المجلس الأعلى للقضاء" نوفمبر 2026 OR ديسمبر 2026 السعودية`
- `"تعميم" "هيئة تنظيم النقل البري" ...` → surfaced a **Jordanian** item (صدى الشعب/عمون) — reject non-Saudi results.
- Aggregators seen: `sent.sa`, `bawadir.io`, `saudicompliance.com`, `argaam.com`, `okaz.com.sa` — good for leads and cross-checks; always archive the agency original.

## 10. Exclusions & judgment calls

- Exclude: SFDA import-ban قرارات; لوائح/أنظمة; royal decrees/مراسيم (except «أمر ملكي تعميمي» flagged as such);
  service/news announcements; appointment decisions; company-specific shareholder notices (تعميم المساهمين / مستند العرض لمساهمي شركة); anything non-Saudi.
- Include with a note when an instrument is borderline (e.g. برقية تعميمية, إعلان هيئة عن تطبيق ضريبي, أمر ملكي تعميمي).


## 11. Future auto-sources (leads found 2026-12-21, not automated yet)

- **ZATCA customs circulars**: `https://eservices.zatca.gov.sa/sites/sc/ar/advices/Pages/Pages/LandingPage.aspx` — SharePoint page, list loaded via JS/postback; titles like «عدم فسح النظارات المزودة بكاميرات». Needs headless/API inspection. Also AEOI circulars at `zatca.gov.sa/ar/RulesRegulations/InformationExchange/Pages/circulars.aspx`.
- **rufof.com** (`/التعاميم/الجهات/<agency>`): 1,754 circulars across SAMA 682, IA 450, MOJ 339, MOMAH 204, HRSD 79. Index is alphabetical (no dates). **Automated**: `watch_indexes.py` keeps hashed title baselines in `_data/watch_state.json` and alerts on new titles (called by `monitor.py`; run `--update-baseline` after handling).
- **rayhanai.com/circulars**: ~205 pages of circulars across SFDA, IA, etc.; pages are JS-rendered for the list — inspect for an API before automating.
- **Insurance Authority** `ia.gov.sa/Regulations` tab «التعاميم»: cards load via postback (`data-categoryid=3`); reachable via browser automation, not plain curl.
- **CHI** `chi.gov.sa/Rules/Pages/DecisionsCirculars.aspx`: parseable HTML (docNN.pdf links + titles), but site TLS chain needs `curl -k`; last updated 2025.
- **Saudi Exchange / Edaa / Tadawul**: Akamai 403 on curl; manual + news mirrors (argaam, maaal) currently.
- **GOSI / IA 2026 circulars** were found only via news/disclosures and have no public circular text; keep them in `authorities.json` as manual and record the source of record in `note`.


## 12. Bawadir.io (cross-regulator cross-check)

- `https://bawadir.io/en/regulators` lists 78 Saudi regulators. Regulator pages are **server-rendered** with
  `?from=YYYY-MM-DD&to=YYYY-MM-DD&sort=newest&page=N`; each item is `<article class="item">` with title,
  notation (`SAMA · Press Release`, `IA · Regulations`, `UQN · Regulation`, …), `Published on Month DD, YYYY`,
  instrument URL and an original `Source` link. `type=guidance` filter exists but is nearly empty.
- `bawadir_probe.py` harvests the whole window into `_data/bawadir_window.json`; `coverage_audit.py` dispositions
  every item (circular → must be archived; guide/controls & regulation/law → excluded; news/licensing/violations
  → aggregated excluded). Window 2026-09-21..12-21: 1,478 items — mostly press releases; only two
  «Circular Telegram» entries (82241, 40725), both already archived. No misses found.
- **Rule:** aggregators (arbiter, rufof, bawadir) are comparison aids only. Always archive the official original.


## 13. Insurance Authority direct harvester (implemented)

- `https://www.ia.gov.sa/ar/Regulations` is an ASP.NET page; the «التعاميم» tab = `data-categoryid=3`.
  Switch with `__doPostBack("ctl00$ctl36$g_5f4221a9_c9f2_4a67_b580_7f432999ee85$ctl00$paginationContainer", "categoryChanged")`
  after setting hidden `…$ctl00$hfSelectedCategoryId=3` & `…$hfResetPage=1`; keep `__VIEWSTATE`/`__EVENTVALIDATION`;
  pages = `__doPostBack("…$ctl00$rptPager$ctlNN$lnkPagerPage", "")` (link label = page number).
- Cards: `<div class="nds-card …" data-categoryid='3'>` with `<h3 class="…nds-card-title…">TITLE</h3>`,
  `<span class="nds-label">DD/MM/YYYY</span>` and PDF `/Regulations/<title>.pdf`.
- `harvest_ia.py` pages through everything (293 circulars in 33 pages, 2007-12-30 → 2026-08-13) → `<cache>/ia_catalogue.json`;
  `monitor.py` re-checks page 1. The Nov 15 2026 reinsurance circular is NOT on the website list (latest listed = 2026-08-13) —
  it exists only via the Saudi Exchange disclosure, which is why manual `sweep_log.authorities.ia` remains required.


## 14. Direct RSS feeds of authorities

Probed 16 authorities for `/rss.xml` (2026-12-22): working feeds found at
`https://www.hrsd.gov.sa/ar/rss.xml` (HRSD news, 50 latest items, titles contain a real news URL, dates like `12/20/2026`)
and `https://www.sfda.gov.sa/ar/rss.xml` (mixed FAQ/drug-warning items — SFDA circulars are covered better by its /ar/circulars listing).
Feed config lives in `_data/feeds.json`; `harvest_feeds.py` parses RSS/Atom, normalises dates, flags circular-like titles
in the window (not matched to the archive), and `monitor.py` calls it each run. Add new feeds by appending
`{"id","authority","url","note"}` to `_data/feeds.json` (no code change needed).


## 15. Mawani direct API (implemented)

- The site is a Vite SPA; chunk `assets/Circulars-*.js` calls Strapi: `GET https://mawani.gov.sa/api/circulars`
  with `populate=*&locale=ar&pagination[pageSize]=100&pagination[page]=N&sort=ReleaseDate:desc` and optional
  `filters[$and][0][ReleaseDate][$gte]=YYYY-MM-DD` / `[$lte]`. Fields: `CircularNumber`, `Description`,
  `ReleaseDate`, `File.data.attributes.url`. URL-encode the bracketed params (or curl `-g`).
- `harvest_mawani.py` harvests the window (or all pages) → `<cache>/mawani_catalogue.json`, matches to archive
  by circular number/title/PDF, exits 1 on gaps. Window check: 6 circulars (28 Sep–26 Oct) all matched, 0 gaps.
- `monitor.py` calls it each run. To find similar APIs: fetch the SPA's lazy JS chunks and grep for `/api/`.


## 16. Ministry of Tourism (MT) direct page (implemented)

- `https://mt.gov.sa/ar/guidelines-and-regulations` returns **403 to plain curl** — send full browser headers
  (Accept, Accept-Language, Upgrade-Insecure-Requests, sec-ch-ua, sec-fetch-*) as `harvest_mt.py` does.
- Angular page; each document is `<li class="doc"><h3>title</h3><p><time datetime="YYYY-MM-DD">…</time> · التعاميم</p><a href="https://cdn.mt.gov.sa/mtweb/prod/uploads/...">`.
  Filter `التعاميم` = circulars. The page reported 171 documents total, 10 rendered docs (8 circulars in window).
- `harvest_mt.py` found **6 in-window circulars that arbiter missed** (11/16/23 Nov; 9/11/14 Dec 2026) — all
  archived (`mt-2026-*` items; one is a PNG `img` original). `monitor.py` runs it each check; the coverage
  ledger has an `mt` source fed by it directly.
- Lesson: a single authority can be indexed only partially by aggregators — always hit the authority's own list.
