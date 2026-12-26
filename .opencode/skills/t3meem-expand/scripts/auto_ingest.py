#!/usr/bin/env python3
"""Auto-ingest gaps discovered by the DIRECT harvesters (MT, Mawani, IA page 1) into the archive.

Usage: python3 auto_ingest.py --source mt|mawani|ia [--repo PATH] [--since] [--until]
For every in-window circular found on the official source that is not yet archived:
  add a LINK-ONLY record (metadata + official source URL; pdf/html/img=null, never re-hosted —
  required by site ToS e.g. وزارة السياحة's written-permission rule) to _data/manual_items.json,
  then run rebuild.py. Exit 0 always (prints the number added); errors are reported, not fatal.
"""
import argparse, hashlib, json, os, subprocess, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import UA, archived_by_paths, check_url_compliance, fetch, find_archived

REPO = Path(__file__).resolve().parents[4]


def add_item(repo, iid, title, date, entity, url, source, note, kind='تعميم'):
    man_path = repo / '_data/manual_items.json'
    man = json.load(open(man_path, encoding='utf-8'))
    if any(i['id'] == iid for i in man):
        return False
    ok, why = check_url_compliance(url)
    if not ok:
        print(f'[SKIP] {iid}: {why} ({url})')
        return False
    # Link-only: keep metadata + official source URL; never re-host PDFs/images.
    rec = dict(id=iid, kind=kind, entity=entity, issuer=None, num=None, title=title, hijri=None, greg=date,
               pdf=None, html=None, img=None, source=source, link_only=True,
               note=note + f' (رابط الملف الأصلي: {url})')
    man.append(rec)
    json.dump(man, open(man_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return True

def gap_archived(arch, title, url):
    # Path/filename match only; callers separately check title/number via find_archived.
    fn = url.rsplit('/', 1)[-1] if url else ''
    return archived_by_paths(arch, '', [url, fn])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--source', required=True, choices=['mt', 'mawani', 'ia'])
    ap.add_argument('--repo', default=str(REPO))
    ap.add_argument('--since'); ap.add_argument('--until')
    a = ap.parse_args()
    repo = Path(a.repo)
    win = json.load(open(repo / '_data/window.json', encoding='utf-8'))
    since, until = a.since or win['since'], a.until or win['until']
    arch = json.load(open(repo / '_data/circulars.json', encoding='utf-8'))
    added = 0

    if a.source == 'mt':
        import harvest_mt as hm
        for x in hm.parse(hm.fetch_mt()):
            if not ('تعاميم' in x.get('category', '') or 'تعميم' in x.get('category', '')):
                continue
            if not (x['date'] and since <= x['date'] <= until):
                continue
            if gap_archived(arch, x['title'], x['url']) or find_archived(arch, x['title']):
                continue
            iid = 'mt-' + x['date'] + '-' + hashlib.sha1(x['url'].encode()).hexdigest()[:6]
            if add_item(repo, iid, x['title'], x['date'], 'وزارة السياحة', x['url'],
                        'https://mt.gov.sa/ar/guidelines-and-regulations#circulars',
                        'من قائمة «التعاميم» الرسمية بوزارة السياحة (حصد مباشر آلي من mt.gov.sa).'):
                added += 1
                print('added', iid, x['date'], x['title'][:60])

    elif a.source == 'mawani':
        import harvest_mawani as hw
        for x in hw.collect(since, until):
            if not (x['date'] and since <= x['date'] <= until):
                continue
            nums = [x['num']] if x['num'] else []
            if gap_archived(arch, x['title'], x.get('pdf', '')) or find_archived(arch, x['title'], extra_nums=nums):
                continue
            if not x.get('pdf'):
                continue
            iid = 'mawani-' + x['date'] + '-' + (x['num'] or hashlib.sha1(x['pdf'].encode()).hexdigest()[:4])
            if add_item(repo, iid, x['title'], x['date'], 'الهيئة العامة للموانئ', x['pdf'],
                        'https://mawani.gov.sa/regulations/circulars',
                        f"من واجهة الموانئ الرسمية /api/circulars — تعميم رقم ({x['num']}) (حصد مباشر آلي)."):
                added += 1
                print('added', iid, x['date'], x['title'][:60])

    elif a.source == 'ia':
        r = subprocess.run([sys.executable, str(Path(__file__).resolve().parent / 'harvest_ia.py'),
                            '--repo', str(repo), '--pages', '1', '--since', since, '--until', until],
                           capture_output=True, text=True, timeout=150)
        for line in (r.stdout or '').splitlines():
            if not line.startswith('[GAP]'):
                continue
            parts = [p.strip() for p in line[6:].split('|')]
            if len(parts) < 3:
                continue
            date, title, url = parts[0], parts[1], parts[2]
            if gap_archived(arch, title, url) or find_archived(arch, title):
                continue
            iid = 'ia-' + date + '-' + hashlib.sha1(url.encode()).hexdigest()[:6]
            if add_item(repo, iid, title, date, 'هيئة التأمين', url,
                        'https://www.ia.gov.sa/ar/Regulations',
                        'من قائمة «التعاميم» الرسمية بهيئة التأمين (حصد مباشر آلي عبر ASP.NET postback).'):
                added += 1
                print('added', iid, date, title[:60])

    print(f'auto_ingest[{a.source}]: added {added} item(s)')
    if added:
        subprocess.run([sys.executable, str(Path(__file__).resolve().parent / 'rebuild.py'), '--repo', str(repo)])
    sys.exit(0)


if __name__ == '__main__':
    main()
