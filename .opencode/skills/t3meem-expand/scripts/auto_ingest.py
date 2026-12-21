#!/usr/bin/env python3
"""Auto-ingest gaps discovered by the DIRECT harvesters (MT, Mawani, IA page 1) into the archive.

Usage: python3 auto_ingest.py --source mt|mawani|ia [--repo PATH] [--since] [--until]
For every in-window circular found on the official source that is not yet archived:
  download the original (PDF/image) to assets/pdf|img/, add a record to _data/manual_items.json,
  then run rebuild.py. Exit 0 always (prints the number added); errors are reported, not fatal.
"""
import argparse, hashlib, json, os, re, subprocess, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import UA, fetch, find_archived

REPO = Path(__file__).resolve().parents[4]


def add_item(repo, iid, title, date, entity, url, source, note, kind='تعميم'):
    man_path = repo / '_data/manual_items.json'
    man = json.load(open(man_path, encoding='utf-8'))
    if any(i['id'] == iid for i in man):
        return False
    fn = url.rsplit('/', 1)[-1]
    ext = (fn.rsplit('.', 1)[-1] if '.' in fn else 'pdf').lower()
    if ext not in ('pdf', 'png', 'webp', 'jpg', 'jpeg'):
        ext = 'pdf'
    sub = 'img' if ext in ('png', 'webp', 'jpg', 'jpeg') else 'pdf'
    dest = repo / 'assets' / sub / f'{iid}.{ext}'
    dest.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(['curl', '-sS', '-L', '--max-time', '90', '-A', UA, url, '-o', str(dest)], capture_output=True)
    if not dest.exists() or dest.stat().st_size < 500:
        if dest.exists():
            dest.unlink()
        print(f'[WARN] download failed for {iid}: {url}')
        return False
    rec = dict(id=iid, kind=kind, entity=entity, issuer=None, num=None, title=title, hijri=None, greg=date,
               pdf=(f'/assets/{sub}/{iid}.{ext}' if sub == 'pdf' else None),
               html=None, source=source, note=note + f' (الملف الأصلي: {fn})')
    if sub == 'img':
        rec['img'] = f'/assets/{sub}/{iid}.{ext}'
    man.append(rec)
    json.dump(man, open(man_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return True


def gap_archived(arch, title, url):
    fn = url.rsplit('/', 1)[-1] if url else ''
    for it in arch:
        blob = (it.get('source') or '') + ' ' + (it.get('note') or '')
        if (url and url in blob) or (fn and fn in blob):
            return it['id']
    return None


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
