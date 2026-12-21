#!/usr/bin/env python3
"""Audit the sources for in-window circulars that are NOT yet in the archive.

Usage:
    python3 audit_gaps.py [--repo PATH] [--cache /tmp/t3meem-harvest] [--no-network]

Prints [GAP] lines for candidates that need action and exits 1 if any exist, 0 when clean.
Sources checked automatically:
  arbiter.sa catalogue (from harvest cache), SAMA Rulebook circulars, SFDA circulars listing,
  CMA circulars PDFs (most recent 15), CMA PR + NEWS pages, Umm Al-Qura Friday issues.
NOT checked automatically: ZATCA announcements, chambers, web search — see SWEEP.md / SKILL.md step 3.
"""
import json, os, re, sys, html, argparse, subprocess, datetime
from pathlib import Path

UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36'
HDRS = ['-H', 'Accept: text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        '-H', 'Accept-Language: ar,en;q=0.9', '-H', 'Upgrade-Insecure-Requests: 1']
SAMA_URL = 'https://rulebook.sama.gov.sa/ar/%D8%AA%D8%B9%D8%A7%D9%85%D9%8A%D9%85-%D8%A7%D9%84%D8%A8%D9%86%D9%83-%D8%A7%D9%84%D9%85%D8%B1%D9%83%D8%B2%D9%8A'
SFDA_URL = 'https://www.sfda.gov.sa/ar/circulars'
CMA_CIRC = 'https://cma.gov.sa/RulesRegulations/circulars/Pages/default.aspx'
CMA_PR = 'https://cma.gov.sa/MediaCenter/PR/Pages/default.aspx'
CMA_NEWS = 'https://cma.gov.sa/MediaCenter/NEWS/Pages/default.aspx'
AR_MONTHS = {'يناير': 1, 'فبراير': 2, 'مارس': 3, 'أبريل': 4, 'ابريل': 4, 'مايو': 5, 'يونيو': 6, 'يوليو': 7,
             'أغسطس': 8, 'اغسطس': 8, 'سبتمبر': 9, 'أكتوبر': 10, 'اكتوبر': 10, 'نوفمبر': 11, 'ديسمبر': 12}


def norm(s):
    s = re.sub(r'[\u064B-\u0652\u0670\u0640]', '', s or '')
    for a, b in (('أ', 'ا'), ('إ', 'ا'), ('آ', 'ا'), ('ى', 'ي'), ('ة', 'ه'), ('ؤ', 'و'), ('ئ', 'ي')):
        s = s.replace(a, b)
    return re.sub(r'\s+', ' ', s).strip().lower()


def fetch(url, cache=None):
    cmd = ['curl', '-sS', '-L', '--max-time', '35', '-A', UA] + HDRS + [url]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=45)
        return r.stdout or ''
    except Exception as e:
        print(f'[WARN] fetch failed {url}: {e}')
        return ''


def covered_index(items):
    hay = ' || '.join(norm(' '.join(str(i.get(k) or '') for k in ('title', 'note', 'source', 'num'))) for i in items)
    nums = {str(i['num']) for i in items if i.get('num')}
    ids = {i['id'] for i in items}
    return hay, nums, ids


def is_covered_text(title, hay):
    t = norm(title)
    if not t:
        return True
    return t[:45] in hay or (len(t) > 30 and t[:30] in hay)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default=os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..')))
    ap.add_argument('--cache', default='/tmp/t3meem-harvest')
    ap.add_argument('--no-network', action='store_true')
    a = ap.parse_args()
    repo, cache = Path(a.repo), Path(a.cache)
    win = json.load(open(repo / '_data/window.json', encoding='utf-8'))
    since, until = win['since'], win['until']
    items = json.load(open(repo / '_data/circulars.json', encoding='utf-8'))
    hay, nums, ids = covered_index(items)
    gaps, infos = [], []

    def gap(src, date, title, url, hint):
        gaps.append(dict(src=src, date=date, title=title, url=url, hint=hint))

    # 1) arbiter (harvest cache)
    ij = cache / 'items.jsonl'
    if ij.exists():
        rows = [json.loads(l) for l in open(ij, encoding='utf-8')]
        EXCLUDE_TITLE = ('تعميم المساهمين', 'تعميم مساهمي', 'مستند العرض الموجه لمساهمي')
        for r in rows:
            if any(x in (r.get('title') or '') for x in EXCLUDE_TITLE):
                continue  # company-specific shareholder notice — not a regulatory circular
            if r.get('kind') == 'تعميم' and r.get('greg') and since <= r['greg'] <= until and r['slug'] not in ids:
                gap('arbiter', r['greg'], r['title'], f"https://law.arbiter.sa/circular/{r['slug']}",
                    f"run: sync_originals.py --slugs {r['slug']}  then  update_arbiter_data.py")
    else:
        infos.append('arbiter: no harvest cache (run harvest_arbiter.py first)')

    if not a.no_network:
        # 2) SAMA
        h = fetch(SAMA_URL)
        if not h:
            infos.append('SAMA: page fetch failed (check manually)')
        for m in re.finditer(r'<tr>\s*<td>\s*<a href="/ar/node/(\d+)">(\d+)</a></td>\s*<td>\s*<a[^>]*>([\s\S]*?)</a></td>\s*<td>([^<]*)</td>\s*<td>([^<]*)</td>', h):
            node, num, title, hij, greg = m.groups()
            title = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', title))).strip()
            dm = re.match(r'(\d{2})/(\d{2})/(\d{4})', greg.strip())
            if not dm:
                continue
            iso = f'{dm.group(3)}-{dm.group(2)}-{dm.group(1)}'
            if since <= iso <= until and num not in nums and f'node/{node}' not in hay and not is_covered_text(title, hay):
                gap('SAMA', iso, f'{num} — {title}', f'https://rulebook.sama.gov.sa/ar/node/{node}',
                    f'add manual item; PDF: https://rulebook.sama.gov.sa/sites/default/files/ar_net_file_store/SAMA_AR_{node}_VER1.pdf')

        # 3) SFDA listing (skip import-ban decisions)
        h = fetch(SFDA_URL)
        if not h:
            infos.append('SFDA: page fetch failed (check manually)')
        blocks = h.split('data-history-node-id="')[1:]
        for b in blocks:
            nid = b.split('"', 1)[0]
            dm = re.search(r'<span class="mb-0">(\d{4}-\d{2}-\d{2})</span>', b)
            tm = re.search(r'head-subtitle[^>]*>([\s\S]*?)</p>', b)
            if not dm or not tm:
                continue
            date = dm.group(1)
            title = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', tm.group(1)))).strip()
            if not (since <= date <= until):
                continue
            if 'حظر' in title or 'قائمة الدول' in title or 'المحظورة' in title:
                continue  # قرار/قائمة حظر — out of scope
            if f'/circulars/{nid}' in hay or is_covered_text(title, hay):
                continue
            gap('SFDA', date, title, f'https://www.sfda.gov.sa/ar/circulars/{nid}',
                'confirm it is a تعميم/آلية (not قرار), download PDF with Referer header, add to manual_items.json')

        # 4) CMA circular PDFs (most recent 15 by numeric suffix)
        h = fetch(CMA_CIRC)
        if not h:
            infos.append('CMA circulars: page fetch failed (check manually)')
        found = []
        for m in re.finditer(r'<a[^>]+href="([^"]*/Documents/([^"/]+)\.pdf)"[^>]*>([\s\S]*?)</a>', h):
            href, fname, title = m.group(1), m.group(2), re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', m.group(3)))).strip()
            nm = re.search(r'(\d+)\s*$', fname)
            if nm and title:
                found.append((int(nm.group(1)), fname, title, href))
        found.sort(reverse=True)
        for n, fname, title, href in found[:15]:
            tnums = re.findall(r'\b(26\d{5})\b', title)
            if any(x in nums for x in tnums) or any(x in hay for x in tnums) or is_covered_text(title, hay) or fname.lower() in hay:
                continue
            gap('CMA-circular', '', title or fname, 'https://cma.gov.sa' + href if href.startswith('/') else href,
                'open the PDF, read the date on page 1; if within window, save as assets/pdf/cma-<num>.pdf and add to manual_items.json')

        # 5) CMA PR + NEWS pages (circulars announced via press releases)
        for label, url in (('CMA-PR', CMA_PR), ('CMA-NEWS', CMA_NEWS)):
            h = fetch(url)
            if not h:
                continue
            for m in re.finditer(r'<h3[^>]*title="([^"]+)"[^>]*>', h):
                title = html.unescape(m.group(1)).strip()
                tail = h[m.end():m.end() + 2500]
                lm = re.search(r'href="(/MediaCenter/(?:PR|NEWS)/Pages/[^"]+\.aspx)"', tail)
                dm = re.search(r'(\d{2})-([^-<]+)-(\d{4})', tail)
                if not lm or not dm:
                    continue
                if not ('تعمم' in title or 'تعميم' in title):
                    continue
                mon = AR_MONTHS.get(dm.group(2).strip())
                if not mon:
                    continue
                iso = f'{dm.group(3)}-{mon:02d}-{int(dm.group(1)):02d}'
                if not (since <= iso <= until):
                    continue
                full = 'https://cma.gov.sa' + lm.group(1)
                if full in hay or is_covered_text(title, hay):
                    continue
                gap(label, iso, title, full, 'save HTML snapshot to assets/html/, add manual item with source=this URL')

    # 6) Umm Al-Qura Fridays
    d0 = datetime.date.fromisoformat(since)
    d1 = datetime.date.fromisoformat(until)
    fridays = []
    d = d0
    while d <= d1:
        if d.weekday() == 4:
            fridays.append(d.isoformat())
        d += datetime.timedelta(days=1)
    dates_with_items = {i['greg'] for i in items}
    reviewed = set()
    reg = repo / '_data/uqn_issues.json'
    if reg.exists():
        reviewed = {x['date'] for x in json.load(open(reg, encoding='utf-8'))}
    for fd in fridays:
        pdf = repo / 'assets/pdf' / f'uqn-issue-{fd}.pdf'
        if pdf.exists() or fd in dates_with_items or fd in reviewed:
            continue
        # not reviewed, no saved issue PDF, no item published that day -> needs processing
        gap('UmmAlQura', fd, f'عدد أم القرى ليوم الجمعة {fd} لم يُعالَج بعد',
            f'https://portal.uqn.gov.sa/digital?date={fd}',
            'extract pdf-download id, save assets/pdf/uqn-issue-<date>.pdf, render pages to PNG and read them (see SKILL.md step 3)')

    print(f"=== t3meem audit | window {since} .. {until} | archived {len(items)} ===")
    for g in sorted(gaps, key=lambda x: (x['date'], x['src'])):
        print(f"[GAP] {g['src']:13} {g['date'] or '????-??-??'}  {g['title'][:95]}")
        print(f"      url : {g['url']}")
        print(f"      next: {g['hint']}")
    for i in infos:
        print('[INFO]', i)
    print(f"RESULT: {len(gaps)} gap(s)")
    if gaps:
        print('ACTION: add each GAP to _data/manual_items.json (or run the suggested command), then:')
        print('        python3 .opencode/skills/t3meem-expand/scripts/rebuild.py && jekyll build -d _site && python3 .opencode/skills/t3meem-expand/scripts/verify.py')
        sys.exit(1)
    print('CLEAN: every auto-checked source has no in-window candidates left to add.')


if __name__ == '__main__':
    main()
