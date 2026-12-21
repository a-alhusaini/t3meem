#!/usr/bin/env python3
"""Continuous watch: report circulars that are visible on the canonical sources but NOT yet in the archive.

Designed to be run on a schedule (cron / CI). It changes nothing except docs/INBOX.md.
Default range is from the day after `_data/window.json:collected` ("until") through today.

Usage:
    python3 monitor.py [--since YYYY-MM-DD] [--until YYYY-MM-DD] [--repo PATH]
                       [--cache /tmp/t3meem-harvest] [--no-network]

Exit codes: 0 = nothing new; 1 = new candidates pending (see INBOX.md / output).
Sources watched: arbiter cache (refresh it first with `harvest_arbiter.py --refresh`), SAMA,
SFDA, CMA circular PDFs (new CircularNNN.pdf), CMA PR + NEWS, IA direct circular list (postback), Mawani direct API, Tourism direct page (harvest_mt),
Umm Al-Qura Fridays, and the undated rufof title indexes (baseline diff via watch_state.json; run `watch_indexes.py --update-baseline` after handling).
NOT watched automatically: ZATCA, chambers, web search — run those per SWEEP.md.
"""
import argparse, datetime, json, os, re, subprocess, sys, html
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import coverage_audit as ca
import common as cm


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default=os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..')))
    ap.add_argument('--cache', default='/tmp/t3meem-harvest')
    ap.add_argument('--since'); ap.add_argument('--until')
    ap.add_argument('--no-network', action='store_true')
    ap.add_argument('--json', action='store_true')
    a = ap.parse_args()
    repo, cache = Path(a.repo), Path(a.cache)
    win = json.load(open(repo / '_data/window.json', encoding='utf-8'))
    items = json.load(open(repo / '_data/circulars.json', encoding='utf-8'))
    ids = {i['id'] for i in items}
    sweeps = json.load(open(repo / '_data/sweep_log.json', encoding='utf-8')) if (repo / '_data/sweep_log.json').exists() else {}
    today = datetime.date.today().isoformat()
    until = a.until or today
    since = a.since or (datetime.date.fromisoformat(win['until']) + datetime.timedelta(days=1)).isoformat()
    print(f'=== t3meem monitor | range {since} .. {until} | archived {len(items)} ===')
    news = []

    def add(src, date, title, url, action):
        news.append(dict(source=src, date=date or '', title=title, url=url or '', action=action))

    # undated title-index watcher (rufof agency indexes; baseline in _data/watch_state.json)
    try:
        import watch_indexes as wi
        wnews, wnotes = wi.run(repo, update=False)
        for n in wnotes:
            print('[NOTE]', n)
        news.extend(wnews)
    except Exception as e:
        print('[WARN] watch_indexes failed:', e)

    def archived_id(title, paths=()):
        for it in items:
            blob = (it.get('source') or '') + ' ' + (it.get('note') or '')
            if any(p and p in blob for p in paths) or ca.item_matches(it, title):
                return it['id']
        return None

    # 1) arbiter cache
    ij = cache / 'items.jsonl'
    if ij.exists():
        for r in (json.loads(l) for l in open(ij, encoding='utf-8')):
            if r.get('kind') != 'تعميم' or not r.get('greg'):
                continue
            if not (since <= r['greg'] <= until):
                continue
            if any(x in r['title'] for x in ca.SHAREHOLDER) or r['slug'] in ids:
                continue
            add('arbiter', r['greg'], r['title'], f"https://law.arbiter.sa/circular/{r['slug']}",
                f"python3 .opencode/skills/t3meem-expand/scripts/sync_originals.py --slugs {r['slug']} && "
                f"python3 .opencode/skills/t3meem-expand/scripts/update_arbiter_data.py")
    else:
        print('[WARN] no arbiter cache — run harvest_arbiter.py --refresh to include arbiter in this check')

    if not a.no_network:
        # 2) SAMA
        h = cm.fetch(ca.SAMA_URL)
        for m in re.finditer(r'<tr>\s*<td>\s*<a href="/ar/node/(\d+)">(\d+)</a></td>\s*<td>\s*<a[^>]*>([\s\S]*?)</a></td>\s*<td>([^<]*)</td>\s*<td>([^<]*)</td>', h):
            node, num, title, hij, greg = m.groups()
            title = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', title))).strip()
            dm = re.match(r'(\d{2})/(\d{2})/(\d{4})', greg.strip())
            if not dm:
                continue
            iso = f'{dm.group(3)}-{dm.group(2)}-{dm.group(1)}'
            if since <= iso <= until and not archived_id(f'{num} {title}', [f'/node/{node}', num]):
                add('SAMA', iso, f'{num} — {title}', f'https://rulebook.sama.gov.sa/ar/node/{node}',
                    'save SAMA_AR_<node>_VER1.pdf to assets/pdf/, add manual_item, rebuild')

        # 3) SFDA
        h = cm.fetch(ca.SFDA_URL)
        for b in h.split('data-history-node-id="')[1:]:
            nid = b.split('"', 1)[0]
            dm = re.search(r'<span class="mb-0">(\d{4}-\d{2}-\d{2})</span>', b)
            tm = re.search(r'head-subtitle[^>]*>([\s\S]*?)</p>', b)
            if not dm or not tm:
                continue
            date = dm.group(1)
            title = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', tm.group(1)))).strip()
            if not (since <= date <= until):
                continue
            if any(x in title for x in ('حظر', 'قائمة الدول', 'المحظورة')):
                continue
            if not archived_id(title, [f'/circulars/{nid}']):
                add('SFDA', date, title, f'https://www.sfda.gov.sa/ar/circulars/{nid}',
                    'confirm تعميم/آلية (not قرار), download PDF with browser UA + Referer, add manual_item')

        # 4) CMA circular PDFs: any CircularNNN.pdf among the latest 15 that is neither archived nor visually dated in sweep_log
        checked_files = (sweeps.get('cma_pdf_dates') or {}).get('checked_files') or {}
        h = cm.fetch(ca.CMA_CIRC)
        found = []
        for p in re.split(r'(?=<h3[^>]*title=")', h)[1:]:
            tm = re.match(r'<h3[^>]*title="([^"]+)"', p)
            if not tm:
                continue
            title = html.unescape(tm.group(1)).replace('\xa0', ' ').strip()
            lm = re.search(r'href="([^"]*/Documents/(Circular\d+\.pdf))"', p[:9000])
            if not lm:
                continue
            found.append((int(re.search(r'(\d+)', lm.group(2)).group(1)), lm.group(2), title, lm.group(1)))
        found.sort(reverse=True)
        for n, fname, title, href in found[:15]:
            tnums = re.findall(r'\b(26\d{5})\b', title)
            if archived_id(title, [fname, href]) or fname in checked_files:
                continue
            add('CMA-circular', '', title or fname, 'https://cma.gov.sa' + href if href.startswith('/') else href,
                f'NEW file {fname}: convert page 1 to PNG, read its date; if in the window save assets/pdf/cma-<num>.pdf '
                f'+ add manual_item; else record it in sweep_log.json (cma_pdf_dates.checked_files)')

        # 5) CMA PR + NEWS cards dated in range
        h = cm.fetch(ca.CMA_PR)
        for p in re.split(r'(?=<h3[^>]*title=")', h)[1:]:
            tm = re.match(r'<h3[^>]*title="([^"]+)"', p)
            if not tm:
                continue
            title = html.unescape(tm.group(1)).strip()
            seg = p[:9000]
            lm = re.search(r'href="(/MediaCenter/PR/Pages/[^"]+\.aspx)"', seg)
            dm = re.search(r'class="text">\s*(\d{2})-([^-<]+)-(\d{4})', seg)
            mon = ca.AR_MONTHS.get(dm.group(2).strip()) if dm else None
            if not lm or not dm or not mon:
                continue
            iso = f'{dm.group(3)}-{mon:02d}-{int(dm.group(1)):02d}'
            if not (since <= iso <= until):
                continue
            path = lm.group(1)
            if archived_id(title, [path]):
                continue
            if ca.is_circularish(title, 'PR') or not any(k in title for k, _ in ca.NON_CIRCULAR):
                add('CMA-PR', iso, title, 'https://cma.gov.sa' + path,
                    'circular-like press release — save snapshot to assets/html/, add manual_item, rebuild')
        h = cm.fetch(ca.CMA_NEWS)
        for c in re.split(r'<span class="date">', h)[1:]:
            dm = re.match(r'\s*(\d{2})-([^-<]+)-(\d{4})', c)
            tm = re.search(r'<h3[^>]*>([\s\S]*?)</h3>', c)
            hm = re.search(r'href="(/MediaCenter/NEWS/Pages/[^"]+)"', c)
            mon = ca.AR_MONTHS.get(dm.group(2).strip()) if dm else None
            if not dm or not tm or not mon:
                continue
            iso = f'{dm.group(3)}-{mon:02d}-{int(dm.group(1)):02d}'
            if not (since <= iso <= until):
                continue
            title = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', tm.group(1)))).strip()
            path = hm.group(1) if hm else None
            if archived_id(title, [path]):
                continue
            if ca.is_circularish(title, 'NEWS') or not any(k in title for k, _ in ca.NON_CIRCULAR):
                add('CMA-NEWS', iso, title, ('https://cma.gov.sa' + path) if path else '',
                    'check whether it is a circular/regulatory decision — add manual_item or record dismissal')

    # 5c) Insurance Authority direct list (postback emulation in harvest_ia.py) — page 1 only
    if not a.no_network:
        try:
            r = subprocess.run([sys.executable, str(Path(__file__).resolve().parent / 'harvest_ia.py'),
                                '--repo', str(repo), '--pages', '1', '--since', since, '--until', until],
                               capture_output=True, text=True, timeout=120)
            for line in (r.stdout or '').splitlines():
                if line.startswith('[GAP]'):
                    parts = [x.strip() for x in line[6:].split('|')]
                    add('IA-direct', parts[0] if parts else '', parts[1] if len(parts) > 1 else line,
                        parts[2] if len(parts) > 2 else '', 'تعميم هيئة التأمين ظهر في قائمتها الرسمية وغير مُدرج — نزّل الـPDF وأضفه')
        except Exception as e:
            print('[WARN] harvest_ia failed:', e)

    # 5d) direct RSS/Atom feeds (_data/feeds.json)
    if not a.no_network and (repo / '_data/feeds.json').exists():
        try:
            r = subprocess.run([sys.executable, str(Path(__file__).resolve().parent / 'harvest_feeds.py'),
                                '--repo', str(repo), '--since', since, '--until', until],
                               capture_output=True, text=True, timeout=90)
            for line in (r.stdout or '').splitlines():
                if line.startswith('[GAP]'):
                    parts = [x.strip() for x in line[6:].split('|', 1)]
                    add('feed', parts[0] if parts else '', parts[1] if len(parts) > 1 else line, '', 'عنصر شبيه بالتعميم في خلاصة رسمية — افتح الرابط وأضفه إن كان تعميمًا')
        except Exception as e:
            print('[WARN] harvest_feeds failed:', e)

    # 5e) Mawani direct API (Strapi /api/circulars)
    if not a.no_network:
        try:
            r = subprocess.run([sys.executable, str(Path(__file__).resolve().parent / 'harvest_mawani.py'),
                                '--repo', str(repo), '--cache', str(cache), '--since', since, '--until', until],
                               capture_output=True, text=True, timeout=90)
            for line in (r.stdout or '').splitlines():
                if line.startswith('[GAP]'):
                    parts = [x.strip() for x in line[6:].split('|')]
                    add('Mawani', parts[0] if parts else '', ' | '.join(parts[1:3])[:120] if len(parts) > 2 else line,
                        parts[3] if len(parts) > 3 else '', 'تعميم موانئ في واجهتها الرسمية غير مُدرج — نزّل الـPDF وأضفه')
        except Exception as e:
            print('[WARN] harvest_mawani failed:', e)

    # 5f) MT direct page (guidelines-and-regulations)
    if not a.no_network:
        try:
            r = subprocess.run([sys.executable, str(Path(__file__).resolve().parent / 'harvest_mt.py'),
                                '--repo', str(repo), '--since', since, '--until', until],
                               capture_output=True, text=True, timeout=90)
            for line in (r.stdout or '').splitlines():
                if line.startswith('[GAP]'):
                    parts = [x.strip() for x in line[6:].split('|')]
                    add('MT', parts[0] if parts else '', parts[1] if len(parts) > 1 else line,
                        parts[2] if len(parts) > 2 else '', 'تعميم سياحة في صفحتها الرسمية غير مُدرج — نزّل الأصل وأضفه')
        except Exception as e:
            print('[WARN] harvest_mt failed:', e)

    # 6) Umm Al-Qura Fridays in range not yet reviewed
    reg = json.load(open(repo / '_data/uqn_issues.json', encoding='utf-8')) if (repo / '_data/uqn_issues.json').exists() else []
    seen = {x['date'] for x in reg}
    for fd in ca.fridays(since, until):
        if fd not in seen:
            add('UmmAlQura', fd, f'عدد الجمعة {fd} لم يُراجع', f'https://portal.uqn.gov.sa/digital?date={fd}',
                'download the issue, render hot pages to PNG and READ them, record result in _data/uqn_issues.json')

    # stale manual authorities (sweep older than window.collected or missing)
    authp = repo / '_data/authorities.json'
    manual_auths = [x for x in json.load(open(authp, encoding='utf-8')) if x.get('method') == 'manual'] if authp.exists() else []
    stale_auths = []
    swa = sweeps.get('authorities') or {}
    for au in manual_auths:
        if au.get('ledger') is False:
            continue
        e = swa.get(au['id'])
        if not e or e.get('checked', '') < win['collected']:
            stale_auths.append(dict(id=au['id'], name=au.get('name', au['id']), url=au.get('listing', ''),
                                    checked=(e or {}).get('checked', '')))

    # ---------- report ----------
    lines = [f'# صندوق الوارد — تعاميم جديدة محتملة (آخر فحص: {today})', '',
             f"النطاق المفحوص: {since} → {until} · المؤرشف حاليًا: {len(items)} سندًا", '']
    authp = repo / '_data/authorities.json'
    manual_auths = [x for x in json.load(open(authp, encoding='utf-8')) if x.get('method') == 'manual'] if authp.exists() else []
    if news:
        print(f'NEW CANDIDATES: {len(news)}')
        for i, n in enumerate(news, 1):
            print(f"[NEW] {n['source']:12} {n['date'] or '????-??-??'}  {n['title'][:90]}")
            print(f"      url : {n['url']}")
            print(f"      next: {n['action']}")
            lines += [f"## {i}. {n['title']}", '',
                      f"- المصدر: `{n['source']}` · التاريخ: {n['date'] or '—'}",
                      f"- الرابط: {n['url']}", f"- الخطوة: {n['action']}", '']
        lines += ['', 'بعد المعالجة: أضف السند إلى `_data/manual_items.json` (أو `arbiter_items`)، شغّل `rebuild.py` ثم `coverage_audit.py`.']
        if manual_auths:
            lines += ['', '## جهات يدوية يجب إعادة فحصها وتحديث `sweep_log.authorities`', '']
            for au in manual_auths:
                lines.append(f"- [ ] {au['name']} (`{au['id']}`) — {au.get('listing', '')}")
        (repo / 'docs/INBOX.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
        if a.json:
            print(json.dumps(dict(new=news, manual_to_recheck=stale_auths), ensure_ascii=False, indent=1))
        else:
            print(f'RESULT: {len(news)} pending — see docs/INBOX.md')
            if stale_auths:
                print('MANUAL AUTHORITIES TO RE-CHECK:', ', '.join(x['id'] for x in stale_auths))
        sys.exit(1)
    else:
        lines += ['لا توجد تعاميم جديدة معلّقة ضمن النطاق.', '',
                  'المصادر الآلية: آربيتر (الكاش)، ساما، الغذاء والدواء، ملفات هيئة السوق، PR/NEWS لهيئة السوق، أيام جمعة أم القرى.',
                  'المصادر اليدوية (زاتكا، الغرف، البحث) تتطلب SWEEP.md.']
        (repo / 'docs/INBOX.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
        if a.json:
            print(json.dumps(dict(new=[], manual_to_recheck=stale_auths), ensure_ascii=False, indent=1))
        else:
            print('RESULT: 0 new candidates — inbox is empty (docs/INBOX.md)')
            if stale_auths:
                print('MANUAL AUTHORITIES TO RE-CHECK:', ', '.join(x['id'] for x in stale_auths))
                sys.exit(1)
        sys.exit(0)


if __name__ == '__main__':
    main()
