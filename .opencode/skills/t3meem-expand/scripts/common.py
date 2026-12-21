#!/usr/bin/env python3
"""Shared helpers for t3meem scripts: cached HTTP fetch, Arabic normalisation, candidate matching.

Env knobs:
  T3MEEM_HTTP_CACHE  cache directory (default /tmp/t3meem-harvest/http)
  T3MEEM_HTTP_TTL    seconds a cached response stays fresh (default 900; 0 disables reading cache)
"""
import hashlib, html, os, re, subprocess, time
from pathlib import Path

UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36'
HDRS = ['-H', 'Accept: text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        '-H', 'Accept-Language: ar,en;q=0.9', '-H', 'Upgrade-Insecure-Requests: 1']
CACHE_DIR = Path(os.environ.get('T3MEEM_HTTP_CACHE', '/tmp/t3meem-harvest/http'))
TTL = int(os.environ.get('T3MEEM_HTTP_TTL', '900'))


def cache_path(url):
    return CACHE_DIR / (hashlib.sha1(url.encode('utf-8')).hexdigest() + '.html')


def fetch(url, ttl=None, force=False):
    """GET a URL with curl and cache the body. Falls back to a stale cached copy if the network fails."""
    ttl = TTL if ttl is None else ttl
    p = cache_path(url)
    if not force and ttl > 0 and p.exists() and time.time() - p.stat().st_mtime < ttl:
        return p.read_text(encoding='utf-8', errors='ignore')
    cmd = ['curl', '-sS', '-L', '--max-time', '35', '-A', UA] + HDRS + [url]
    out = ''
    for attempt in range(2):
        try:
            out = subprocess.run(cmd, capture_output=True, text=True, timeout=50).stdout or ''
        except Exception as e:
            print(f'[WARN] fetch failed {url}: {e}')
            out = ''
        if out:
            break
        time.sleep(1.5)
    if out:
        CACHE_DIR.mkdir(parents=True, exist_ok=True)
        p.write_text(out, encoding='utf-8')
        return out
    if p.exists():
        return p.read_text(encoding='utf-8', errors='ignore')
    return ''


def norm(s):
    s = re.sub(r'[\u064B-\u0652\u0670\u0640]', '', s or '')
    for a, b in (('أ', 'ا'), ('إ', 'ا'), ('آ', 'ا'), ('ى', 'ي'), ('ة', 'ه'), ('ؤ', 'و'), ('ئ', 'ي')):
        s = s.replace(a, b)
    return re.sub(r'\s+', ' ', s).strip().lower()


def item_hay(it):
    return norm(' '.join(str(it.get(k) or '') for k in ('title', 'note', 'source', 'num', 'entity')))


def item_matches(it, title, extra_nums=()):
    """Does archived item `it` correspond to candidate `title` (or number)?"""
    for n in extra_nums:
        if n and (n == str(it.get('num') or '') or n in str(it.get('num') or '')):
            return True
    hay = item_hay(it)
    for n in extra_nums:
        if n and n in hay:
            return True
    t = norm(title)
    if not t:
        return False
    if t[:45] in hay or (len(t) > 30 and t[:30] in hay):
        return True
    ih = norm(it.get('title') or '')
    if len(ih) > 25 and (ih[:30] in t or ih[:45] in t):
        return True
    words = [w for w in re.findall(r'[\w\u0600-\u06FF]+', t) if len(w) >= 4]
    if len(words) >= 3:
        hit = sum(1 for w in words if w in hay)
        if hit / len(words) >= 0.6:
            return True
    return False


def find_archived(items, title, extra_nums=()):
    for it in items:
        if item_matches(it, title, extra_nums):
            return it['id']
    return None
