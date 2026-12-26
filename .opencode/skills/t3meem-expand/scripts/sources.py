#!/usr/bin/env python3
"""Canonical parsers for the official sources checked by the ledger and monitor.

Keeping the HTML parsing in one place means ``audit_gaps.py``,
``coverage_audit.py`` and ``monitor.py`` cannot drift apart in how they
interpret SAMA, SFDA, CMA or SOCPA pages.
"""
from __future__ import annotations

import html
import re
from typing import Any

from common import AR_MONTHS, h2g, strip_tags

CMA_BASE = 'https://cma.gov.sa'
SAMA_URL = (
    'https://rulebook.sama.gov.sa/ar/'
    '%D8%AA%D8%B9%D8%A7%D9%85%D9%8A%D9%85-%D8%A7%D9%84%D8%A8%D9%86%D9%83-%D8%A7%D9%84%D9%85%D8%B1%D9%83%D8%B2%D9%8A'
)
SFDA_URL = 'https://www.sfda.gov.sa/ar/circulars'
CMA_CIRC = f'{CMA_BASE}/RulesRegulations/circulars/Pages/default.aspx'
CMA_PR = f'{CMA_BASE}/MediaCenter/PR/Pages/default.aspx'
CMA_NEWS = f'{CMA_BASE}/MediaCenter/NEWS/Pages/default.aspx'
SOCPA_URL = 'https://socpa.org.sa/Socpa/LQ/2028.aspx'

_SAMA_ROW = re.compile(
    r'<tr>\s*<td>\s*<a href="/ar/node/(\d+)">(\d+)</a></td>\s*<td>\s*'
    r'<a[^>]*>([\s\S]*?)</a></td>\s*<td>([^<]*)</td>\s*<td>([^<]*)</td>'
)


def parse_sama(page_html: str) -> list[dict[str, Any]]:
    out = []
    for m in _SAMA_ROW.finditer(page_html or ''):
        node, num, raw_title, hijri, greg = m.groups()
        title = strip_tags(raw_title)
        dm = re.match(r'(\d{2})/(\d{2})/(\d{4})', greg.strip())
        if not dm:
            continue
        iso = f'{dm.group(3)}-{dm.group(2)}-{dm.group(1)}'
        out.append(dict(node=node, num=num, title=title, hijri=hijri.strip(), iso=iso,
                        url=f'https://rulebook.sama.gov.sa/ar/node/{node}'))
    return out


def parse_sfda(page_html: str) -> list[dict[str, Any]]:
    out = []
    for block in (page_html or '').split('data-history-node-id="')[1:]:
        nid = block.split('"', 1)[0]
        dm = re.search(r'<span class="mb-0">(\d{4}-\d{2}-\d{2})</span>', block)
        tm = re.search(r'head-subtitle[^>]*>([\s\S]*?)</p>', block)
        if not dm or not tm:
            continue
        out.append(dict(nid=nid, date=dm.group(1), title=strip_tags(tm.group(1)),
                        url=f'https://www.sfda.gov.sa/ar/circulars/{nid}'))
    return out


def parse_cma_circulars(page_html: str) -> list[dict[str, Any]]:
    """Latest CMA numbered circular PDFs, newest first."""
    found = []
    for part in re.split(r'(?=<h3[^>]*title=")', page_html or '')[1:]:
        tm = re.match(r'<h3[^>]*title="([^"]+)"', part)
        if not tm:
            continue
        title = html.unescape(tm.group(1)).replace('\xa0', ' ').strip()
        lm = re.search(r'href="([^"]*/Documents/(Circular\d+\.pdf))"', part[:9000])
        if not lm:
            continue
        href, fname = lm.group(1), lm.group(2)
        nm = re.search(r'(\d+)', fname)
        if not nm:
            continue
        url = href if href.startswith('http') else CMA_BASE + href
        found.append(dict(n=int(nm.group(1)), fname=fname, title=title, href=href, url=url))
    found.sort(key=lambda x: x['n'], reverse=True)
    return found


def _cma_date(seg: str) -> str:
    dm = re.search(r'class="text">\s*(\d{2})-([^-<]+)-(\d{4})', seg)
    if not dm:
        dm = re.search(r'(\d{2})-([^-<]+)-(\d{4})', seg)
    if not dm:
        return ''
    mon = AR_MONTHS.get(dm.group(2).strip())
    if not mon:
        return ''
    return f'{dm.group(3)}-{mon:02d}-{int(dm.group(1)):02d}'


def parse_cma_pr(page_html: str) -> list[dict[str, Any]]:
    out = []
    for part in re.split(r'(?=<h3[^>]*title=")', page_html or '')[1:]:
        tm = re.match(r'<h3[^>]*title="([^"]+)"', part)
        if not tm:
            continue
        title = html.unescape(tm.group(1)).strip()
        seg = part[:9000]
        lm = re.search(r'href="(/MediaCenter/PR/Pages/[^"]+\.aspx)"', seg)
        iso = _cma_date(seg)
        if not lm or not iso:
            continue
        path = lm.group(1)
        out.append(dict(title=title, path=path, url=CMA_BASE + path, iso=iso))
    return out


def parse_cma_news(page_html: str) -> list[dict[str, Any]]:
    out = []
    for chunk in re.split(r'<span class="date">', page_html or '')[1:]:
        dm = re.match(r'\s*(\d{2})-([^-<]+)-(\d{4})', chunk)
        tm = re.search(r'<h3[^>]*>([\s\S]*?)</h3>', chunk)
        if not dm or not tm:
            continue
        mon = AR_MONTHS.get(dm.group(2).strip())
        if not mon:
            continue
        iso = f'{dm.group(3)}-{mon:02d}-{int(dm.group(1)):02d}'
        hm = re.search(r'href="(/MediaCenter/NEWS/Pages/[^"]+)"', chunk)
        path = hm.group(1) if hm else None
        out.append(dict(title=strip_tags(tm.group(1)), path=path,
                        url=(CMA_BASE + path) if path else '', iso=iso))
    return out


def parse_socpa(page_html: str) -> list[dict[str, Any]]:
    # Compliance/accuracy: strip HTML comments first — the live page embeds an
    # old archived table (pre-1436) inside a comment that must not be parsed.
    page_html = re.sub(r'<!--[\s\S]*?-->', '', page_html or '')
    out = []
    for row in re.findall(r'<tr[\s\S]*?</tr>', page_html):
        t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' | ', row)))
        cells = [c.strip() for c in t.split('|') if c.strip()]
        hb = re.search(r'(14\d\d/\d{1,2}/\d{1,2})', t)
        if not hb or 'تفاصيل' not in t or not cells:
            continue
        iso = h2g(hb.group(1).replace('/', '-'))
        if not iso:
            continue
        hm = re.search(r'href="([^"]+)"', row)
        href = ('https://socpa.org.sa' + hm.group(1)
                if hm and hm.group(1).startswith('/') else (hm.group(1) if hm else ''))
        out.append(dict(title=cells[0], hijri=hb.group(1), iso=iso, href=href))
    return out
