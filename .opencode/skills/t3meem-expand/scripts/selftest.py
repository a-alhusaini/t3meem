#!/usr/bin/env python3
"""Fast, dependency-free self-tests for the t3meem scripts.

Run from anywhere:  python3 .opencode/skills/t3meem-expand/scripts/selftest.py
Covers Arabic normalisation/matching, date/Hijri helpers, source parsers
(SAMA/SFDA/CMA/SOCPA), website extraction/diffing, freshness logic and the
cached HTTP fetcher (against a local ephemeral HTTP server, no internet).
"""
from __future__ import annotations

import argparse
import contextlib
import http.server
import io
import json
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import unittest
import urllib.parse as up
from pathlib import Path
from unittest import mock

SCRIPTS = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS))

import auto_ingest as ai
import common as cm
import coverage_audit as ca
import expand as exp
import inspect_websites as iw
import monitor as mon
import rebuild as reb
import sources as src
import verify as ver
import watch_indexes as wi


class TextAndDatesTest(unittest.TestCase):
    def test_norm_arabic(self):
        self.assertEqual(cm.norm('التَّعَامِيمُ الأَكْثَر'), 'التعاميم الاكثر')
        self.assertEqual(cm.norm('إلى هيئة'), 'الي هييه')

    def test_strip_tags(self):
        self.assertEqual(cm.strip_tags('<script>x=1</script><p>أ&nbsp;ب</p><style>a{b}</style>'),
                         'أ ب')

    def test_parse_date_flexible(self):
        self.assertEqual(cm.parse_date_flexible('2026-12-21'), '2026-12-21')
        self.assertEqual(cm.parse_date_flexible('21/12/2026'), '2026-12-21')
        self.assertEqual(cm.parse_date_flexible('12/20/2026'), '2026-12-20')
        self.assertEqual(cm.parse_date_flexible('20 نوفمبر 2026'), '2026-11-20')
        self.assertEqual(cm.parse_date_flexible('not a date'), '')
        self.assertEqual(cm.parse_date_flexible('2026-02-30'), '')

    def test_hijri_conversion(self):
        self.assertEqual(cm.h2g('1448-05-18'), '2026-10-30')

    def test_fridays(self):
        self.assertEqual(cm.fridays('2026-12-04', '2026-12-20'),
                         ['2026-12-04', '2026-12-11', '2026-12-18'])

    def test_item_matching(self):
        items = [dict(id='x', title='تعميم بشأن ضوابط التداول الخوارزمي', num='2613523',
                      entity='هيئة السوق المالية', note='', source='')]
        self.assertEqual(cm.find_archived(items, 'ضوابط التداول الخوارزمي'), 'x')
        self.assertEqual(cm.find_archived(items, '', extra_nums=['2613523']), 'x')
        self.assertIsNone(cm.find_archived(items, 'تعميم آخر تمامًا'))

    def test_inspection_fresh(self):
        e = dict(status='ok', date='2026-12-21', new=[])
        self.assertTrue(cm.inspection_fresh(e, '2026-12-21'))
        self.assertFalse(cm.inspection_fresh(e, '2026-12-22'))
        self.assertFalse(cm.inspection_fresh(dict(e, status='failed'), '2026-12-20'))
        self.assertFalse(cm.inspection_fresh(dict(e, new=[{'title': 'x'}]), '2026-12-20'))

    def test_blocked_page_detection(self):
        self.assertTrue(cm.is_blocked_page('<title>Just a moment...</title>'))
        self.assertTrue(cm.is_blocked_page('<title>Validation request</title>'))
        self.assertFalse(cm.is_blocked_page('<html><body>' + 'محتوى حقيقي ' * 200 + '</body></html>'))


class SourceParsersTest(unittest.TestCase):
    def test_sama(self):
        h = ('<tr><td><a href="/ar/node/999">482034337</a></td>'
             '<td><a href="/x">تعميم بشأن شيء تنظيمي</a></td><td>1448-05-18</td><td>28/10/2026</td></tr>')
        rows = src.parse_sama(h)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]['iso'], '2026-10-28')
        self.assertEqual(rows[0]['url'], 'https://rulebook.sama.gov.sa/ar/node/999')

    def test_sfda(self):
        h = ('<div data-history-node-id="123"><span class="mb-0">2026-11-10</span>'
             '<p class="head-subtitle">تحديث ضوابط المستحضرات</p></div>')
        rows = src.parse_sfda(h)
        self.assertEqual(rows, [dict(nid='123', date='2026-11-10', title='تحديث ضوابط المستحضرات',
                                     url='https://www.sfda.gov.sa/ar/circulars/123')])

    def test_cma(self):
        circ = ('<h3 title="تعميم 2613974 بشأن التعاملات">x</h3>'
                '<a href="/RulesRegulations/circulars/Documents/Circular152.pdf">PDF</a>')
        rows = src.parse_cma_circulars(circ)
        self.assertEqual(rows[0]['n'], 152)
        self.assertEqual(rows[0]['url'], 'https://cma.gov.sa/RulesRegulations/circulars/Documents/Circular152.pdf')
        pr = ('<h3 title="تعمم هيئة السوق المالية شيئًا">x</h3>'
              '<a href="/MediaCenter/PR/Pages/foo.aspx">x</a><div class="text"> 18-نوفمبر-2026</div>')
        rows = src.parse_cma_pr(pr)
        self.assertEqual(rows[0]['iso'], '2026-11-18')
        news = ('<span class="date"> 21-ديسمبر-2026</span><h3>عنوان الخبر</h3>'
                '<a href="/MediaCenter/NEWS/Pages/N.aspx">x</a>')
        rows = src.parse_cma_news(news)
        self.assertEqual(rows[0]['iso'], '2026-12-21')
        self.assertEqual(rows[0]['url'], 'https://cma.gov.sa/MediaCenter/NEWS/Pages/N.aspx')

    def test_socpa(self):
        row = ('<tr><td>تعميم لمكاتب المحاسبة</td><td>1448/05/18</td>'
               '<td><a href="/GetFile.aspx?guid=abc">تفاصيل</a></td></tr>')
        rows = src.parse_socpa(row)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]['iso'], '2026-10-30')
        self.assertEqual(rows[0]['href'], 'https://socpa.org.sa/GetFile.aspx?guid=abc')
        # Comment-embedded legacy rows must be ignored (live table only).
        commented = row + ('<!-- <tr><td>تعميم قديم معلّق</td><td>1436-01-01</td>'
                           '<td><a href="/License-(1)/x.aspx">تفاصيل</a></td></tr> -->')
        rows = src.parse_socpa(commented)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]['iso'], '2026-10-30')


class WebsiteInspectionTest(unittest.TestCase):
    HTML = ('<html><head><title> الجهة </title>'
            '<link rel="alternate" type="application/rss+xml" href="/rss.xml"></head><body>'
            '<nav><a href="/ar/circulars/">التعاميم</a>'
            '<a href="/ar/laws/">الأنظمة واللوائح</a>'
            '<a href="https://other.example/x">external circular</a></nav>'
            '<article><a href="/ar/circulars/1">تعميم رقم 1 بشأن ضوابط</a>'
            '<time datetime="2026-12-20">20 ديسمبر</time></article>'
            '<a href="/ar/circulars/more">عرض الكل</a>'
            '<a href="/files/a.pdf">ملف PDF</a></body></html>')

    def test_extract_and_candidates(self):
        ex = iw.extract_page(self.HTML, 'https://example.gov.sa/ar/')
        self.assertEqual(ex['title'], 'الجهة')
        self.assertIn('https://example.gov.sa/rss.xml', ex['feeds'])
        cands = iw.circular_candidates(ex, 'https://example.gov.sa/ar/')
        titles = [c['title'] for c in cands]
        self.assertIn('تعميم رقم 1 بشأن ضوابط', titles)
        self.assertIn('التعاميم', titles)
        self.assertNotIn('عرض الكل', titles)
        c1 = next(c for c in cands if c['title'] == 'تعميم رقم 1 بشأن ضوابط')
        self.assertEqual(c1['date'], '2026-12-20')
        self.assertEqual(c1['url'], 'https://example.gov.sa/ar/circulars/1')

    def test_discovery_order_and_limits(self):
        ex = iw.extract_page(self.HTML, 'https://example.gov.sa/ar/')
        picks = iw.select_discovery_links(ex, 'https://example.gov.sa/ar/', limit=2)
        self.assertEqual(picks[0], 'https://example.gov.sa/ar/circulars/')
        self.assertEqual(picks[1], 'https://example.gov.sa/ar/laws/')
        self.assertEqual(iw.select_discovery_links(ex, 'https://example.gov.sa/ar/', limit=0), [])
        for p in picks:
            self.assertNotIn('other.example', p)

    def test_diff_lifecycle(self):
        items = [dict(id='known', title='تعميم معروف بشأن ضوابط', num='1', source='', note='')]
        dismissed = [dict(title='تعميم مستبعد قديمًا')]
        c_known = dict(key='k1', title='تعميم معروف بشأن ضوابط', url='https://x/1', date='')
        c_dismissed = dict(key='k2', title='تعميم مستبعد قديمًا', url='https://x/2', date='')
        c_new = dict(key='k3', title='تعميم جديد غير مؤرشف', url='https://x/3', date='2026-12-21')
        keys, pending, stats = iw.diff_candidates([], [c_known, c_new], items, dismissed, first_run=True)
        self.assertEqual(keys, ['k1', 'k3'])
        self.assertEqual(pending, [])
        keys2, pending2, stats2 = iw.diff_candidates(keys, [c_known, c_dismissed, c_new, dict(c_new, key='k4')],
                                                     items, dismissed)
        self.assertEqual([c['key'] for c in pending2], ['k4'])
        self.assertIn('k2', keys2)  # dismissed auto-accepted
        self.assertNotIn('k4', keys2)  # pending is not added to baseline
        keys3, pending3, _ = iw.diff_candidates(['k1'], [c_new], items, dismissed)
        self.assertEqual([c['key'] for c in pending3], ['k3'])
        keys4, pending4, _ = iw.diff_candidates(['k1'], [c_new], items, dismissed, accept_all=True)
        self.assertEqual(pending4, [])
        self.assertEqual(keys4, ['k1', 'k3'])


class _Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/ok':
            body = '<html><title>t</title><body><a href="/x">تعميم تجريبي</a></body></html>'.encode('utf-8')
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b'not found')

    def log_message(self, *args):
        pass


class FetchPageTest(unittest.TestCase):
    def test_fetch_cache_and_failures(self):
        srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), _Handler)
        th = threading.Thread(target=srv.serve_forever, daemon=True)
        th.start()
        old_dir, old_ttl = cm.CACHE_DIR, cm.TTL
        try:
            with tempfile.TemporaryDirectory() as td:
                cm.CACHE_DIR = Path(td)
                cm.TTL = 900
                base = f'http://127.0.0.1:{srv.server_address[1]}'
                p1 = cm.fetch_page(base + '/ok', timeout=5, allow_stale=False)
                self.assertTrue(p1['ok'])
                self.assertEqual(p1['http_status'], 200)
                self.assertIn('تعميم تجريبي', p1['body'])
                self.assertFalse(p1['from_cache'])
                p2 = cm.fetch_page(base + '/ok', timeout=5, allow_stale=False)
                self.assertTrue(p2['from_cache'])
                self.assertEqual(p2['body'], p1['body'])
                p3 = cm.fetch_page(base + '/ok', force=True, timeout=5, allow_stale=False)
                self.assertFalse(p3['from_cache'])
                p4 = cm.fetch_page(base + '/missing', timeout=5, allow_stale=False)
                self.assertFalse(p4['ok'])
                self.assertEqual(p4['http_status'], 404)
                self.assertEqual(p4['error'], 'http_404')
        finally:
            cm.CACHE_DIR, cm.TTL = old_dir, old_ttl
            srv.shutdown()
            srv.server_close()


class ExpandWorkflowTest(unittest.TestCase):
    def _args(self, **kw):
        defaults = dict(since='2026-12-08', until='2026-12-21', recent_start=None,
                        collected='2026-12-22', label=None, skip_harvest=False,
                        refresh=False, no_build=True, no_audit=False)
        defaults.update(kw)
        return argparse.Namespace(**defaults)

    def test_window_config(self):
        win = exp.window_config(self._args())
        self.assertEqual(win['since'], '2026-12-08')
        self.assertEqual(win['until'], '2026-12-21')
        self.assertEqual(win['recent_start'], '2026-12-08')  # until - 13 days
        self.assertEqual(win['collected'], '2026-12-22')
        self.assertIn('2026-12-08', win['label_ar'])
        self.assertEqual(exp.window_config(self._args(recent_start='2026-12-10', label='X'))['label_ar'], 'X')
        self.assertEqual(exp.window_config(self._args(recent_start='2026-12-10'))['recent_start'], '2026-12-10')
        for bad in (dict(recent_start='2026-12-25'), dict(since='2026-12-22'),
                    dict(until='2026-12-07'), dict(collected='invalid'),
                    dict(since='not-a-date'), dict(recent_start='2026-99-99')):
            with self.subTest(bad=bad), self.assertRaises(SystemExit):
                exp.window_config(self._args(**bad))

    def test_step_plan_order_and_fatal_flags(self):
        repo, cache = Path('/tmp/repo'), Path('/tmp/cache')
        steps, audits = exp.pipeline(self._args(), repo, cache)
        self.assertEqual([Path(s.cmd[1]).name for s in steps],
                         ['harvest_arbiter.py', 'sync_originals.py',
                          'update_arbiter_data.py', 'rebuild.py', 'verify.py'])
        self.assertTrue(all(s.fatal for s in steps))
        self.assertEqual([Path(s.cmd[1]).name for s in audits], ['audit_gaps.py', 'coverage_audit.py'])
        self.assertTrue(all(not s.fatal for s in audits))
        steps, _ = exp.pipeline(self._args(skip_harvest=True), repo, cache)
        self.assertEqual(Path(steps[0].cmd[1]).name, 'sync_originals.py')
        if shutil.which('jekyll'):
            jekyll = [s for s in exp.pipeline(self._args(no_build=False), repo, cache)[0]
                      if s.cmd[0] == 'jekyll']
            self.assertEqual(len(jekyll), 1)
            self.assertEqual(jekyll[0].cwd, repo)

    def test_write_sweep(self):
        with tempfile.TemporaryDirectory() as td:
            root, cache = Path(td), Path(td) / 'new-cache'
            data = root / '_data'
            data.mkdir()
            cm.save_json(data / 'circulars.json', [
                dict(greg='2026-12-11', id='cma-1', entity='هيئة السوق المالية', title='تعميم أول'),
            ])
            cm.save_json(data / 'uqn_issues.json', [
                dict(date='2026-12-11', issue='44900', found=[]),
            ])
            cm.save_json(data / 'authorities.json', [
                dict(id='ia', name='هيئة التأمين', method='manual', listing='https://ia.gov.sa', notes=''),
                dict(id='sama', name='البنك المركزي', method='auto'),
            ])
            out = exp.write_sweep(cache, '2026-12-08', '2026-12-21', '2026-12-08', root)
            text = out.read_text(encoding='utf-8')
            self.assertEqual(out, cache / 'SWEEP.md')
            self.assertIn('- [x] 2026-12-11', text)
            self.assertIn('- [ ] 2026-12-18', text)
            self.assertIn('(reviewed: 44900)', text)
            self.assertIn('(NOT REVIEWED)', text)
            self.assertIn('`ia`', text)
            self.assertNotIn('`sama`', text)
            self.assertIn('ديسمبر 2026', text)
            self.assertIn('cma-1', text)
            self.assertIn('RESULT: 0 gap(s)', text)
            self.assertIn('CLEAN', text)


class SharedHelpersTest(unittest.TestCase):
    def test_classify_non_circular(self):
        self.assertIn('استطلاع', cm.classify_non_circular('تستطلع الهيئة رأي العموم'))
        self.assertIsNone(cm.classify_non_circular('تعميم بشأن ضوابط'))

    def test_archived_by_paths_and_numbers(self):
        items = [dict(id='a', title='تعميم أول', num='111', source='https://x/node/1',
                      note='', html='', pdf='')]
        self.assertEqual(cm.archived_by_paths(items, 'غير مطابق', paths=['/node/1']), 'a')
        self.assertEqual(cm.archived_by_paths(items, 'تعميم أول'), 'a')
        self.assertEqual(cm.archived_by_paths(items, '', extra_nums=['111']), 'a')
        self.assertIsNone(cm.archived_by_paths(items, 'غير مطابق', paths=['/node/2']))

    def test_sweep_entry_for_authority(self):
        sweeps = dict(zatca=dict(checked='2026-12-21'),
                      authorities=dict(moj=dict(checked='2026-12-20')))
        self.assertEqual(cm.sweep_entry_for_authority(
            dict(id='zatca', ledger=False, sweep_key='zatca'), sweeps)['checked'], '2026-12-21')
        self.assertEqual(cm.sweep_entry_for_authority(
            dict(id='moj'), sweeps)['checked'], '2026-12-20')
        self.assertEqual(cm.sweep_entry_for_authority(dict(id='none'), sweeps), {})


class WatchIndexesTest(unittest.TestCase):
    def _page(self, titles):
        lis = ''.join(f'<li><a href="/c/{i}">{t}</a></li>' for i, t in enumerate(titles))
        return f'<html><ul id="idx-agency">{lis}</ul></html>'

    def test_parse_agency_and_keys(self):
        html = ('<ul id="idx-agency"><li><a href="/c/1"> تعميم&nbsp;أول </a></li>'
                '<li><a href="https://other.example/x">تعميم ثان</a></li>'
                '<li><a href="/c/3"> </a></li></ul>')
        items = wi.parse_agency(html, 'https://rufof.com/base/')
        self.assertEqual([i['title'] for i in items], ['تعميم أول', 'تعميم ثان'])
        self.assertEqual(items[0]['url'], 'https://rufof.com/c/1')
        self.assertEqual(items[1]['url'], 'https://other.example/x')
        self.assertIsNone(wi.parse_agency('<html>no list</html>', 'https://x/'))
        self.assertEqual(wi.key_of('تعميم   جديد'), wi.key_of('تعميم جديد'))
        self.assertEqual(len(wi.key_of('عنوان')), 12)

    def test_run_lifecycle_baseline_and_reset(self):
        pages = {aid: self._page(['تعميم قديم']) for aid, _ in wi.AGENCIES}

        def fake_fetch(url):
            for aid, ar in wi.AGENCIES:
                if url == wi.BASE + up.quote(ar):
                    return pages[aid]
            return ''

        with tempfile.TemporaryDirectory() as td, mock.patch.object(wi, 'fetch', side_effect=fake_fetch), \
                mock.patch.object(wi, 'compliance_block_reason', return_value=''):
            root = Path(td)
            (root / '_data').mkdir()
            news, notes = wi.run(root)
            self.assertEqual(news, [])
            self.assertEqual(len(notes), 5)
            self.assertTrue(all('أُنشئ خط الأساس' in n for n in notes))
            state = json.loads((root / '_data/watch_state.json').read_text(encoding='utf-8'))
            self.assertTrue(all(len(state['rufof'][aid]['keys']) == 1 for aid, _ in wi.AGENCIES))

            pages['ia'] = self._page(['تعميم قديم', 'تعميم جديد'])
            news, notes = wi.run(root)
            self.assertEqual(len(news), 1)
            self.assertEqual(news[0]['source'], 'rufof:ia')
            self.assertEqual(news[0]['title'], 'تعميم جديد')
            state = json.loads((root / '_data/watch_state.json').read_text(encoding='utf-8'))
            self.assertEqual(len(state['rufof']['ia']['keys']), 1)  # pending not accepted yet

            news, notes = wi.run(root, update=True)
            self.assertEqual(news, [])
            state = json.loads((root / '_data/watch_state.json').read_text(encoding='utf-8'))
            self.assertEqual(len(state['rufof']['ia']['keys']), 2)

            pages['sama'] = '<html>broken index</html>'
            news, notes = wi.run(root)
            self.assertEqual(news, [])
            self.assertTrue(any('rufof/sama' in n and 'تعذّر جلب الفهرس' in n for n in notes))
            state = json.loads((root / '_data/watch_state.json').read_text(encoding='utf-8'))
            self.assertEqual(len(state['rufof']['sama']['keys']), 1)

            pages['hrsd'] = self._page(['تعميم قديم'] + [f'تعميم جديد {i}' for i in range(201)])
            news, notes = wi.run(root)
            self.assertFalse(any(n['source'] == 'rufof:hrsd' for n in news))
            self.assertTrue(any('rufof/hrsd' in n and 'قفزة كبيرة' in n for n in notes))
            state = json.loads((root / '_data/watch_state.json').read_text(encoding='utf-8'))
            self.assertEqual(len(state['rufof']['hrsd']['keys']), 202)


class _DynamicHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        body = getattr(self.server, 'pages', {}).get(self.path)
        if body is None:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b'not found')
            return
        data = body.encode('utf-8')
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *args):
        pass


class InspectWebsitesRunTest(unittest.TestCase):
    def _setup(self, root, base, auths):
        data = root / '_data'
        (root / 'docs').mkdir(parents=True)
        data.mkdir()
        cm.save_json(data / 'authorities.json', auths)
        cm.save_json(data / 'circulars.json', [])
        cm.save_json(data / 'sweep_log.json', {})

    def test_run_baseline_diff_update_and_failure(self):
        srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), _DynamicHandler)
        srv.pages = {'/': '<html><body><a href="/c1">تعميم قديم بشأن ضوابط</a></body></html>'}
        th = threading.Thread(target=srv.serve_forever, daemon=True)
        th.start()
        old_cache = cm.CACHE_DIR
        try:
            with tempfile.TemporaryDirectory() as td:
                root, cache = Path(td) / 'repo', Path(td) / 'cache'
                self._setup(root, '', [dict(id='a1', name='الجهة التجريبية', method='manual',
                                            listing=f'http://127.0.0.1:{srv.server_address[1]}/')])
                res = iw.run(root, cache=cache, threads=1, follow=1, force=True)
                self.assertEqual(res['news'], [])
                self.assertEqual(res['summary'], dict(total=1, ok=1, failed=0, pages=1, new_candidates=0))
                state = json.loads((root / '_data/inspection_state.json').read_text(encoding='utf-8'))
                self.assertEqual(len(state['authorities']['a1']['keys']), 1)
                report = (root / 'docs/WEBSITE_INSPECTIONS.md').read_text(encoding='utf-8')
                self.assertIn('الجهة التجريبية', report)
                self.assertIn('✅ OK', report)

                srv.pages['/'] = ('<html><body><a href="/c1">تعميم قديم بشأن ضوابط</a>'
                                  '<a href="/c2">تعميم جديد بشأن ضوابط</a></body></html>')
                res = iw.run(root, cache=cache, threads=1, follow=1, force=True)
                self.assertEqual(len(res['news']), 1)
                self.assertEqual(res['news'][0]['source'], 'web:a1')
                self.assertEqual(res['news'][0]['title'], 'تعميم جديد بشأن ضوابط')
                state = json.loads((root / '_data/inspection_state.json').read_text(encoding='utf-8'))
                self.assertEqual(len(state['authorities']['a1']['keys']), 1)
                self.assertEqual(len(state['authorities']['a1']['new']), 1)
                self.assertEqual(res['summary']['new_candidates'], 1)

                res = iw.run(root, cache=cache, threads=1, follow=1, force=True, update_baseline=True)
                self.assertEqual(res['news'], [])
                state = json.loads((root / '_data/inspection_state.json').read_text(encoding='utf-8'))
                self.assertEqual(len(state['authorities']['a1']['keys']), 2)
                self.assertEqual(state['authorities']['a1']['new'], [])

                base = f'http://127.0.0.1:{srv.server_address[1]}'
                cm.save_json(root / '_data/authorities.json', [
                    dict(id='a1', name='الجهة التجريبية', method='manual', listing=base + '/'),
                    dict(id='bad', name='جهة محجوبة', method='manual', listing=base + '/missing'),
                ])
                res = iw.run(root, cache=cache, threads=1, follow=1, force=True)
                self.assertEqual(res['summary']['total'], 2)
                self.assertEqual(res['summary']['failed'], 1)
                self.assertEqual([f['id'] for f in res['failures']], ['bad'])
                state = json.loads((root / '_data/inspection_state.json').read_text(encoding='utf-8'))
                self.assertEqual(state['authorities']['bad']['status'], 'failed')
                self.assertEqual(state['authorities']['bad']['error'], 'http_404')
                report = (root / 'docs/WEBSITE_INSPECTIONS.md').read_text(encoding='utf-8')
                self.assertIn('مواقع تحتاج فحصًا يدويًا', report)

                res_off = iw.run(root, cache=cache, no_network=True)
                self.assertEqual(res_off['news'], [])
                self.assertIn('تم تخطي الشبكة', res_off['notes'][0])
                self.assertEqual(res_off['summary']['total'], 2)
        finally:
            cm.CACHE_DIR = old_cache
            srv.shutdown()
            srv.server_close()


class CoverageAuditTest(unittest.TestCase):
    def _make_repo(self, root):
        data = root / '_data'
        (root / 'docs').mkdir(parents=True)
        data.mkdir()
        cm.save_json(data / 'window.json', dict(
            since='2026-12-01', until='2026-12-10', collected='2026-12-11',
            recent_start='2026-12-01', label_ar='نافذة', recent_label_ar='أخيرة'))
        cm.save_json(data / 'circulars.json', [
            dict(id='c1', title='تعميم أول بشأن ضوابط', num='111',
                 source='https://sama.example/node/1', note='', entity='جهة',
                 greg='2026-12-02', kind='تعميم', issuer=None, hijri=None,
                 pdf='/assets/pdf/c1.pdf', html=None),
            dict(id='c2', title='تعميم ثان بشأن إجراءات', num='222',
                 source='https://zatca.example/a', note='', entity='جهة',
                 greg='2026-12-03', kind='تعميم', issuer=None, hijri=None,
                 pdf='/assets/pdf/c2.pdf', html=None),
        ])
        cm.save_json(data / 'bawadir_window.json', dict(
            since='2026-12-01', until='2026-12-10', items=[
                dict(title='تعميم أول بشأن ضوابط', date='2026-12-02',
                     source='https://sama.example/node/1', url='https://sama.example/node/1', notation=''),
                dict(title='دليل إرشادي', date='2026-12-03', notation='guide', url='https://b/1'),
                dict(title='قرار تنظيمي', date='2026-12-04', notation='regulation', url='https://b/2'),
                dict(title='خبر صحفي', date='2026-12-05', notation='', url='https://b/3'),
            ]))
        cm.save_json(data / 'uqn_issues.json', [
            dict(date='2026-12-04', issue='44900', found=[])])
        cm.save_json(data / 'sweep_log.json', dict(
            zatca=dict(label='هيئة الزكاة', urls=['https://zatca.example'],
                       checked='2026-12-11', found=['c2'], notes='ok'),
            chambers=dict(label='الغرف', urls=['https://chambers.example'],
                          checked='2026-12-11', found=[], notes='no new'),
            web_search=dict(label='بحث', queries=['q'], checked='2026-12-11',
                            found=[], notes='no new'),
            cma_pdf_dates=dict(checked_files={}),
            authorities=dict(moj=dict(checked='2026-12-11', found=[], notes='manual ok')),
            dismissed=[]))
        cm.save_json(data / 'authorities.json', [
            dict(id='zatca', name='الزكاة', method='manual', ledger=False,
                 sweep_key='zatca', listing='https://zatca.example'),
            dict(id='chambers', name='الغرف', method='manual', ledger=False,
                 sweep_key='chambers', listing='https://chambers.example'),
            dict(id='ia', name='هيئة التأمين', method='manual', listing='https://ia.example'),
            dict(id='moj', name='وزارة العدل', method='manual', listing='https://moj.example'),
            dict(id='cma', name='هيئة السوق', method='auto', listing='https://cma.example'),
        ])
        cm.save_json(data / 'inspection_state.json', dict(authorities=dict(
            ia=dict(status='ok', date='2026-12-11', http_status=200, new=[],
                    pages=[dict(status='ok')]),
            cma=dict(status='ok', date='2026-12-11', new=[], pages=[]),
        )))
        cache = root / 'cache'
        cache.mkdir()
        (cache / 'items.jsonl').write_text('\n'.join(json.dumps(x, ensure_ascii=False) for x in [
            dict(slug='c1', title='تعميم أول بشأن ضوابط', kind='تعميم', greg='2026-12-02'),
            dict(slug='d1', title='قرار وزاري', kind='قرار', greg='2026-12-04'),
            dict(slug='s1', title='تعميم المساهمين – شركة', kind='تعميم', greg='2026-12-05'),
        ]) + '\n', encoding='utf-8')
        return cache

    def test_offline_ledger_clean_and_outputs(self):
        old_cache = cm.CACHE_DIR
        try:
            with tempfile.TemporaryDirectory() as td:
                root = Path(td)
                cache = self._make_repo(root)
                res = ca.run(root, cache=cache, no_network=True, write=True)
                s = res['summary']
                self.assertEqual(s['gaps'], 0)
                self.assertEqual(s['orphans'], 0)
                self.assertEqual(s['archived_items'], 2)
                self.assertEqual(s['sources'], 8)
                self.assertEqual(s['archived'], 3)
                self.assertEqual(s['excluded'], 8)
                self.assertEqual([x['id'] for x in res['sources']], [
                    'arbiter', 'bawadir', 'uqn', 'zatca', 'chambers', 'web_search',
                    'auth:ia', 'auth:moj'])
                self.assertTrue((root / '_data/coverage.json').exists())
                summary_file = json.loads((root / '_data/coverage_summary.json').read_text(encoding='utf-8'))
                self.assertEqual(summary_file['summary'], s)
                self.assertEqual(summary_file['sources']['arbiter'],
                                 dict(candidates=3, archived=1, excluded=2, gaps=0))
                report = (root / 'docs/COVERAGE.md').read_text(encoding='utf-8')
                self.assertIn('# تقرير التغطية والاكتمال', report)
                self.assertIn('فراغات: **0**', report)
                self.assertIn('auth:ia', report)
        finally:
            cm.CACHE_DIR = old_cache

    def test_orphans_and_stale_authority_are_gaps(self):
        old_cache = cm.CACHE_DIR
        try:
            with tempfile.TemporaryDirectory() as td:
                root = Path(td)
                cache = self._make_repo(root)
                circ = json.loads((root / '_data/circulars.json').read_text(encoding='utf-8'))
                circ.append(dict(id='orphan1', title='سند بلا مصدر', num=None,
                                 source='', note='', entity='جهة', greg='2026-12-05',
                                 kind='تعميم', issuer=None, hijri=None, pdf=None, html=None))
                cm.save_json(root / '_data/circulars.json', circ)
                sweeps = json.loads((root / '_data/sweep_log.json').read_text(encoding='utf-8'))
                sweeps['authorities']['stale'] = dict(checked='2026-11-01', found=[], notes='old')
                cm.save_json(root / '_data/sweep_log.json', sweeps)
                auths = json.loads((root / '_data/authorities.json').read_text(encoding='utf-8'))
                auths.append(dict(id='stale', name='جهة قديمة', method='manual', listing='https://old.example'))
                cm.save_json(root / '_data/authorities.json', auths)
                res = ca.run(root, cache=cache, no_network=True, write=False)
                self.assertEqual(res['summary']['orphans'], 1)
                self.assertEqual(res['summary']['gaps'], 2)  # orphan + stale authority
                by_id = {x['id']: x for x in res['sources']}
                self.assertEqual(by_id['orphans']['candidates'][0]['title'], 'orphan1')
                stale_gaps = [c for c in by_id['auth:stale']['candidates'] if c['disposition'] == 'gap']
                self.assertEqual(stale_gaps[0]['title'], 'فحص قديم')
        finally:
            cm.CACHE_DIR = old_cache

    def test_source_entry_classification(self):
        items = [dict(id='c1', title='تعميم أول بشأن ضوابط', num='111',
                      source='https://sama.example/node/1', note='', html='', pdf='')]
        empty = ca._sama_source('', items, '2026-12-01', '2026-12-10', '2026-12-11')
        self.assertEqual(empty['counts']['gaps'], 1)
        sama_html = ('<tr><td><a href="/ar/node/1">111</a></td>'
                     '<td><a href="/x">تعميم أول بشأن ضوابط</a></td>'
                     '<td>1448-05-18</td><td>02/12/2026</td></tr>')
        sama = ca._sama_source(sama_html, items, '2026-12-01', '2026-12-10', '2026-12-11')
        self.assertEqual(sama['counts'], dict(candidates=1, archived=1, excluded=0, gaps=0))

        pr_html = ('<h3 title="تعمم هيئة السوق المالية شيئًا">x</h3>'
                   '<a href="/MediaCenter/PR/Pages/foo.aspx">x</a><div class="text"> 03-ديسمبر-2026</div>')
        gap = ca._cma_card_source('cma_pr', 'PR', 'u', pr_html, src.parse_cma_pr, 'PR',
                                  [], '2026-12-01', '2026-12-10', '2026-12-11')
        self.assertEqual(gap['candidates'][0]['disposition'], 'gap')
        archived = ca._cma_card_source('cma_pr', 'PR', 'u', pr_html, src.parse_cma_pr, 'PR',
                                       [dict(id='c1', title='تعمم هيئة السوق المالية شيئًا',
                                             source='/MediaCenter/PR/Pages/foo.aspx', note='')],
                                       '2026-12-01', '2026-12-10', '2026-12-11')
        self.assertEqual(archived['candidates'][0]['ref'], 'c1')
        noncirc = ca._cma_card_source(
            'cma_pr', 'PR', 'u',
            ('<h3 title="إعلان من هيئة السوق المالية بشأن الموافقة على طرح">x</h3>'
             '<a href="/MediaCenter/PR/Pages/bar.aspx">x</a><div class="text"> 03-ديسمبر-2026</div>'),
            src.parse_cma_pr, 'PR', [], '2026-12-01', '2026-12-10', '2026-12-11')
        self.assertEqual(noncirc['candidates'][0]['disposition'], 'excluded')

        cma_html = ('<h3 title="تعميم 2613974 بشأن التعاملات">x</h3>'
                    '<a href="/RulesRegulations/circulars/Documents/Circular152.pdf">PDF</a>')
        cma_gap = ca._cma_circulars_source(cma_html, [], {}, '2026-12-01', '2026-12-10', '2026-12-11')
        self.assertEqual(cma_gap['candidates'][0]['disposition'], 'gap')
        cma_excl = ca._cma_circulars_source(
            cma_html, [], dict(cma_pdf_dates=dict(checked_files={'Circular152.pdf': 'قديم'})),
            '2026-12-01', '2026-12-10', '2026-12-11')
        self.assertEqual(cma_excl['candidates'][0]['disposition'], 'excluded')

    def test_cli_json_only(self):
        old_cache = cm.CACHE_DIR
        try:
            with tempfile.TemporaryDirectory() as td:
                root = Path(td)
                cache = self._make_repo(root)
                out = io.StringIO()
                with mock.patch.object(sys, 'argv', [
                        'coverage_audit.py', '--repo', str(root), '--cache', str(cache),
                        '--no-network', '--no-write', '--json']), contextlib.redirect_stdout(out):
                    with self.assertRaises(SystemExit) as cmx:
                        ca.main()
                self.assertEqual(cmx.exception.code, 0)
                payload = json.loads(out.getvalue())
                self.assertEqual(payload['summary']['gaps'], 0)
        finally:
            cm.CACHE_DIR = old_cache


class MonitorTest(unittest.TestCase):
    def test_resolve_range(self):
        self.assertEqual(mon.resolve_range({'until': '2026-12-22'}, None, None, '2026-12-26'),
                         ('2026-12-23', '2026-12-26'))
        self.assertEqual(mon.resolve_range({'until': '2026-12-22'}, '2026-12-01', '2026-12-21', '2026-12-26'),
                         ('2026-12-01', '2026-12-21'))
        self.assertEqual(mon.resolve_range({'until': '2026-12-22'}, None, None, '2026-12-22'),
                         ('2026-12-23', '2026-12-22'))

    def test_parse_harvester_gaps(self):
        feed = mon.parse_feed_gaps(
            '[GAP] hrsd       2026-12-21 | تعميم بشأن شيء\n'
            '      url: https://hrsd.example/1\n'
            'RESULT: 1 circular-like feed candidate(s) to review\n')
        self.assertEqual(len(feed), 1)
        self.assertEqual(feed[0]['source'], 'feed')
        self.assertEqual(feed[0]['date'], '2026-12-21')
        self.assertEqual(feed[0]['title'], 'تعميم بشأن شيء')
        self.assertEqual(feed[0]['url'], 'https://hrsd.example/1')
        feed_undated = mon.parse_feed_gaps('[GAP] hrsd        | تعميم بلا تاريخ\n      url: https://hrsd.example/2\n')
        self.assertEqual((feed_undated[0]['date'], feed_undated[0]['title'], feed_undated[0]['url']),
                         ('', 'تعميم بلا تاريخ', 'https://hrsd.example/2'))

        ia = mon.parse_ia_gaps('[GAP] 2026-12-21 | عنوان | https://ia.example/1.pdf\n')
        self.assertEqual((ia[0]['source'], ia[0]['date'], ia[0]['title'], ia[0]['url']),
                         ('IA-direct', '2026-12-21', 'عنوان', 'https://ia.example/1.pdf'))
        mt = mon.parse_mt_gaps('[GAP] 2026-12-21 | عنوان | https://mt.example/1.pdf\n')
        self.assertEqual((mt[0]['source'], mt[0]['url']), ('MT', 'https://mt.example/1.pdf'))
        mw = mon.parse_mawani_gaps('[GAP] 2026-12-21 | رقم 123 | عنوان | https://m.example/1.pdf\n')
        self.assertEqual(mw[0]['title'], 'رقم 123 | عنوان')
        self.assertEqual(mw[0]['url'], 'https://m.example/1.pdf')

    def test_stale_manual_authorities(self):
        auths = [
            dict(id='ia', name='تأمين', method='manual', listing='https://ia'),
            dict(id='moj', name='عدل', method='manual', listing='https://moj'),
            dict(id='muhu', name='حج', method='manual', listing='https://muhu'),
            dict(id='zatca', name='زكاة', method='manual', ledger=False, sweep_key='zatca'),
            dict(id='cma', name='سوق', method='auto'),
        ]
        sweeps = dict(zatca=dict(checked='2026-12-11'), authorities=dict(ia=dict(checked='2026-12-11')))
        ins = dict(
            moj=dict(status='ok', date='2026-12-11', new=[]),
            muhu=dict(status='failed', date='2026-12-11', error='http_403', new=[]),
        )
        stale = mon.stale_manual_authorities(auths, sweeps, ins, '2026-12-11')
        self.assertEqual([x['id'] for x in stale], ['muhu'])
        self.assertEqual(stale[0]['auto_status'], 'failed')
        self.assertEqual(stale[0]['auto_error'], 'http_403')

    def test_inbox_markdown(self):
        news = [dict(source='web:a1', date='2026-12-24', title='عنوان جديد',
                     url='https://x/c2', action='افتح الرابط', page='https://x/list')]
        stale = [dict(id='muhu', name='وزارة الحج', url='https://haj.gov.sa/',
                      auto_status='failed', auto_error='http_403')]
        text = mon.inbox_markdown('2026-12-26', '2026-12-23', '2026-12-26', 50, news, stale)
        self.assertIn('# صندوق الوارد', text)
        self.assertIn('## 1. عنوان جديد', text)
        self.assertIn('- الرابط: https://x/c2', text)
        self.assertIn('- الصفحة: https://x/list', text)
        self.assertIn('- [ ] وزارة الحج (`muhu`)', text)
        self.assertIn('`http_403`', text)
        empty = mon.inbox_markdown('2026-12-26', '2026-12-23', '2026-12-26', 50, [], [])
        self.assertIn('لا توجد تعاميم جديدة معلّقة ضمن النطاق.', empty)
        self.assertNotIn('## جهات تحتاج فحصًا يدويًا', empty)

    def _repo(self, root):
        data = root / '_data'
        (root / 'docs').mkdir(parents=True)
        data.mkdir()
        cm.save_json(data / 'window.json', dict(
            since='2026-12-01', until='2026-12-10', collected='2026-12-11'))
        cm.save_json(data / 'circulars.json', [])
        cm.save_json(data / 'sweep_log.json', {})
        cm.save_json(data / 'uqn_issues.json', [])
        cm.save_json(data / 'authorities.json', [
            dict(id='ia', name='هيئة التأمين', method='manual', listing='https://ia.example')])
        cm.save_json(data / 'inspection_state.json', dict(authorities=dict(
            ia=dict(status='ok', date='2026-12-11', new=[], pages=[dict(status='ok')]))))
        return root / 'cache'

    def _run_monitor(self, root, cache, since, until):
        out, err = io.StringIO(), io.StringIO()
        with mock.patch.object(sys, 'argv', [
                'monitor.py', '--repo', str(root), '--cache', str(cache),
                '--no-network', '--since', since, '--until', until, '--json']), \
                contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            with self.assertRaises(SystemExit) as cmx:
                mon.main()
        return cmx.exception.code, json.loads(out.getvalue()), err.getvalue()

    def test_cli_offline_json_and_inbox(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            cache = self._repo(root)
            code, payload, _err = self._run_monitor(root, cache, '2026-12-05', '2026-12-10')
            self.assertEqual(code, 0)
            self.assertEqual(payload['new'], [])
            self.assertEqual(payload['manual_to_recheck'], [])
            inbox = (root / 'docs/INBOX.md').read_text(encoding='utf-8')
            self.assertIn('لا توجد تعاميم جديدة معلّقة ضمن النطاق.', inbox)

            auths = json.loads((root / '_data/authorities.json').read_text(encoding='utf-8'))
            auths.append(dict(id='muhu', name='وزارة الحج', method='manual', listing='https://haj.gov.sa/'))
            cm.save_json(root / '_data/authorities.json', auths)
            code, payload, _err = self._run_monitor(root, cache, '2026-12-05', '2026-12-10')
            self.assertEqual(code, 1)
            self.assertEqual([x['id'] for x in payload['manual_to_recheck']], ['muhu'])
            inbox = (root / 'docs/INBOX.md').read_text(encoding='utf-8')
            self.assertIn('جهات تحتاج فحصًا يدويًا مؤرّخًا', inbox)

            cm.save_json(root / '_data/authorities.json', auths[:1])
            code, payload, _err = self._run_monitor(root, cache, '2026-12-04', '2026-12-04')
            self.assertEqual(code, 1)
            self.assertEqual(payload['new'][0]['source'], 'UmmAlQura')
            self.assertEqual(payload['new'][0]['date'], '2026-12-04')


class AddOneCircularTest(unittest.TestCase):
    """End-to-end coverage for the 'add one circular / correct one item' process."""

    def _fixture(self):
        td = tempfile.TemporaryDirectory()
        self.addCleanup(td.cleanup)
        root = Path(td.name)
        (root / '_data').mkdir()
        (root / 'assets/pdf').mkdir(parents=True)
        (root / 'assets/data').mkdir(parents=True)
        (root / '_site').mkdir()
        (root / '_config.yml').write_text('baseurl: ""\n', encoding='utf-8')
        (root / 'assets/pdf/arb-1.pdf').write_bytes(b'%PDF-1.4\n')
        (root / 'assets/pdf/man-1.pdf').write_bytes(b'%PDF-1.4\n')
        cm.save_json(root / '_data/window.json', dict(
            since='2026-12-08', until='2026-12-21', recent_start='2026-12-15',
            recent_label_ar='آخر أسبوعين', other_label_ar='آخر 3 أشهر',
            collected='2026-12-22', label_ar='نافذة الاختبار'))
        cm.save_json(root / '_data/arbiter_items.json', [])
        cm.save_json(root / '_data/manual_items.json', [])
        cm.save_json(root / '_data/overrides.json', {})
        cm.save_json(root / '_data/authorities.json', [])
        cm.save_json(root / '_data/sweep_log.json', dict(authorities={}))
        cm.save_json(root / '_data/inspection_state.json', dict(authorities={}))
        cm.save_json(root / '_data/coverage.json', dict(sources=[]))
        return root

    def _item(self, iid, greg='2026-12-18', **kw):
        rec = dict(id=iid, kind='تعميم', entity='هيئة السوق المالية',
                   title='تعميم بشأن ضوابط التداول', greg=greg,
                   pdf=f'/assets/pdf/{iid}.pdf', source='https://example.org/' + iid)
        rec.update(kw)
        return rec

    def _build_site(self, root, items):
        cards = ''.join(f'<div class="item" id="item-{i["id"]}">'
                        f'<a href="{i["pdf"]}">أصل</a></div>' for i in items)
        (root / '_site/index.html').write_text('<html><body>' + cards + '</body></html>',
                                               encoding='utf-8')
        for i in items:
            if i.get('pdf'):
                src = root / i['pdf'].lstrip('/')
                dst = root / '_site' / i['pdf'].lstrip('/')
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy(src, dst)

    def test_valid_iso_shared(self):
        self.assertIs(cm.valid_iso, reb.valid_iso)
        self.assertIs(cm.valid_iso, exp.valid_iso)
        self.assertIs(cm.valid_iso, ver.valid_iso)
        for good in ('2026-12-21', '2024-02-29'):
            self.assertTrue(cm.valid_iso(good))
        for bad in ('2026-02-30', '2026-12-3', '2026-12-31T00:00:00', '٢٠٢٦-١٢-٢١', None, 20261221):
            self.assertFalse(cm.valid_iso(bad))

    def test_clean_item_paths_and_defaults(self):
        root = self._fixture()
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            out = reb.clean_item(dict(id='man-1', title='تعميم', greg='2026-12-18',
                                      pdf='assets/pdf/man-1.pdf', html='/assets/html/absent.html',
                                      extra='kept'), root)
        self.assertEqual(out['pdf'], '/assets/pdf/man-1.pdf')
        self.assertIsNone(out['html'])
        self.assertEqual(out['extra'], 'kept')
        self.assertIsNone(out['num'])
        self.assertIn('WARN missing local file for man-1: /assets/html/absent.html', buf.getvalue())

    def test_apply_overrides_and_build_items(self):
        rows = [self._item('arb-1', greg='2026-12-18', num='111'),
                self._item('arb-1', greg='2026-12-19', num='999'),  # duplicate id
                self._item('man-1', greg='2026-12-01', title='خارج النافذة'),
                self._item('bad-date', greg='2026-02-30'),
                self._item('no-date', greg=None),
                dict(kind='تعميم', greg='2026-12-18')]
        overrides = {'arb-1': dict(num='111-A', hijri='1448-06-08', note='تصحيح من الأصل'),
                     'unknown-id': dict(title='لا شيء')}
        merged = reb.apply_overrides(rows, overrides)
        self.assertEqual(merged[0]['num'], '111-A')
        self.assertEqual(merged[0]['note'], 'تصحيح من الأصل')
        self.assertEqual(merged[1]['num'], '111-A')  # every row with that id gets the override
        root = self._fixture()
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            out = reb.build_items(merged, cm.load_json(root / '_data/window.json'), root)
        self.assertEqual([i['id'] for i in out], ['arb-1'])
        self.assertEqual(out[0]['window'], 'آخر أسبوعين')
        self.assertIn('dup skipped: arb-1', buf.getvalue())
        self.assertIn('WARN invalid greg skipped: bad-date', buf.getvalue())

    def test_add_manual_circular_flow(self):
        root = self._fixture()
        (root / 'assets/pdf/new-1.pdf').write_bytes(b'%PDF-1.4\n')
        man = cm.load_json(root / '_data/manual_items.json')
        man.append(self._item('new-1', greg='2026-12-10', entity='وزارة التجارة',
                              title='تعميم جديد', pdf='/assets/pdf/new-1.pdf'))
        cm.save_json(root / '_data/manual_items.json', man)
        res = reb.run(root)
        self.assertEqual(res['count'], 1)
        self.assertEqual(res['recent'], 0)
        circulars = cm.load_json(root / '_data/circulars.json')
        self.assertEqual(circulars[0]['id'], 'new-1')
        self.assertEqual(circulars[0]['window'], 'آخر 3 أشهر')
        self.assertEqual(cm.load_json(root / 'assets/data/circulars.json'), circulars)
        self.assertEqual(cm.load_json(root / '_data/groups.json')[0]['key'], '2026-12')
        self.assertEqual(cm.load_json(root / '_data/meta.json')['count'], 1)
        self._build_site(root, circulars)
        rep = ver.verify(root)
        self.assertTrue(rep['ok'], rep['fails'])
        self.assertEqual(rep['lines'][-1], 'OK: 1 items | pdf 1 | html 0 | img 0 | recent 0')

    def test_override_survives_arbiter_resync(self):
        root = self._fixture()
        cm.save_json(root / '_data/arbiter_items.json',
                     [self._item('arb-1', greg='2026-12-18', num='wrong')])
        cm.save_json(root / '_data/overrides.json',
                     {'arb-1': dict(num='409', hijri='1448-06-08',
                                    note='صدر بقرار وزير المالية رقم (409)')})
        reb.run(root)
        it = cm.load_json(root / '_data/circulars.json')[0]
        self.assertEqual((it['num'], it['hijri']), ('409', '1448-06-08'))
        # Re-harvesting arbiter restores the wrong number: the override still wins.
        cm.save_json(root / '_data/arbiter_items.json',
                     [self._item('arb-1', greg='2026-12-18', num='wrong')])
        reb.run(root)
        it = cm.load_json(root / '_data/circulars.json')[0]
        self.assertEqual(it['num'], '409')
        self.assertIn('409', it['note'])

    def test_verify_failure_gates_and_json(self):
        root = self._fixture()
        cm.save_json(root / '_data/manual_items.json', [self._item('man-1')])
        reb.run(root)
        circulars = cm.load_json(root / '_data/circulars.json')
        self._build_site(root, circulars)
        self.assertTrue(ver.verify(root)['ok'])

        cases = [
            ('missing local original', lambda: (root / 'assets/pdf/man-1.pdf').unlink(),
             'FAIL missing file: man-1 /assets/pdf/man-1.pdf'),
            ('out of sync public export', lambda: cm.save_json(root / 'assets/data/circulars.json', []),
             'out of sync (run rebuild.py)'),
            ('unknown override id', lambda: cm.save_json(root / '_data/overrides.json', {'ghost': {'num': '1'}}),
             'overrides.json references unknown ids:'),
            ('bad id', lambda: cm.save_json(root / '_data/circulars.json',
                                            [dict(circulars[0], id='Bad_ID')]),
             'bad id (expected kebab-case): Bad_ID'),
            ('out of window', lambda: cm.save_json(root / '_data/circulars.json',
                                                   [dict(circulars[0], greg='2026-01-01')]),
             'out-of-window:'),
            ('built page card count', lambda: (root / '_site/index.html').write_text('<html></html>', encoding='utf-8'),
             'built page has 0 cards, expected 1'),
            ('broken built link', lambda: (root / '_site/index.html').write_text(
                '<div class="item"><a href="/assets/pdf/missing.pdf">x</a></div>', encoding='utf-8'),
             'broken built link: /assets/pdf/missing.pdf'),
            ('stale manual authority', lambda: cm.save_json(root / '_data/authorities.json',
                                                            [dict(id='muhu', method='manual')]),
             'manual authority without sweep_log entry'),
        ]
        for label, mutate, expected in cases:
            with self.subTest(case=label):
                # restore the clean fixture state before each mutation
                cm.save_json(root / '_data/circulars.json', circulars)
                cm.save_json(root / 'assets/data/circulars.json', circulars)
                cm.save_json(root / '_data/overrides.json', {})
                cm.save_json(root / '_data/authorities.json', [])
                (root / 'assets/pdf/man-1.pdf').write_bytes(b'%PDF-1.4\n')
                self._build_site(root, circulars)
                mutate()
                rep = ver.verify(root)
                self.assertFalse(rep['ok'], label)
                self.assertTrue(any(expected in ln for ln in rep['lines']), rep['lines'])
                self.assertFalse(any(ln.startswith('OK:') for ln in rep['lines']))

        # restore clean state after the last subtest
        cm.save_json(root / '_data/authorities.json', [])

        # Pure --json CLI on a failing repo: valid JSON on stdout, exit 1.
        cm.save_json(root / '_data/overrides.json', {'ghost': {'num': '1'}})
        proc = subprocess.run([sys.executable, str(SCRIPTS / 'verify.py'), '--repo', str(root), '--json'],
                              capture_output=True, text=True)
        self.assertEqual(proc.returncode, 1)
        payload = json.loads(proc.stdout)
        self.assertFalse(payload['ok'])
        self.assertTrue(any('unknown ids' in f for f in payload['fails']))

        # Pure --json CLI on a clean repo: exit 0.
        cm.save_json(root / '_data/overrides.json', {})
        proc = subprocess.run([sys.executable, str(SCRIPTS / 'verify.py'), '--repo', str(root), '--json'],
                              capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0)
        self.assertTrue(json.loads(proc.stdout)['ok'])

    def test_rebuild_cli_json(self):
        root = self._fixture()
        cm.save_json(root / '_data/manual_items.json', [self._item('man-1')])
        proc = subprocess.run([sys.executable, str(SCRIPTS / 'rebuild.py'), '--repo', str(root), '--json'],
                              capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0)
        payload = json.loads(proc.stdout)
        self.assertEqual(payload['count'], 1)
        self.assertEqual(payload['recent'], 1)
        self.assertEqual(payload['meta']['count'], 1)

    def test_auto_ingest_gap_archived_uses_common_helper(self):
        arch = [dict(id='a', title='تعميم أول', source='https://x/c/123.pdf', note='')]
        self.assertEqual(ai.gap_archived(arch, 'عنوان آخر', 'https://x/c/123.pdf'), 'a')
        self.assertIsNone(ai.gap_archived(arch, 'تعميم أول', None))
        self.assertIsNone(ai.gap_archived(arch, 'عنوان آخر', 'https://x/c/999.pdf'))


class RunInspectPublishTest(unittest.TestCase):
    """End-to-end coverage for the 'run, inspect and publish the site' process."""

    REPO = SCRIPTS.parents[3]

    def _fixture(self):
        td = tempfile.TemporaryDirectory()
        self.addCleanup(td.cleanup)
        root = Path(td.name)
        (root / '_data').mkdir()
        (root / 'assets/pdf').mkdir(parents=True)
        (root / 'assets/data').mkdir(parents=True)
        (root / '_site/assets/pdf').mkdir(parents=True)
        (root / '_site/assets/data').mkdir(parents=True)
        (root / '_config.yml').write_text('baseurl: "/t3meem"\n', encoding='utf-8')
        (root / 'assets/pdf/man-1.pdf').write_bytes(b'%PDF-1.4\n')
        cm.save_json(root / '_data/window.json', dict(
            since='2026-12-08', until='2026-12-21', recent_start='2026-12-15',
            collected='2026-12-22', label_ar='نافذة الاختبار'))
        cm.save_json(root / '_data/arbiter_items.json', [])
        cm.save_json(root / '_data/overrides.json', {})
        cm.save_json(root / '_data/authorities.json', [])
        cm.save_json(root / '_data/manual_items.json', [dict(
            id='man-1', kind='تعميم', entity='هيئة السوق المالية',
            title='تعميم بشأن ضوابط التداول', greg='2026-12-18',
            pdf='/assets/pdf/man-1.pdf', source='https://example.org/man-1')])
        return root

    def _publish(self, root):
        """Simulate rebuild.py + jekyll build -d _site (with baseurl applied)."""
        res = reb.run(root)
        base = '/t3meem'
        for rel in ('assets/pdf/man-1.pdf', 'assets/data/circulars.json'):
            shutil.copy(root / rel, root / '_site' / rel)
        cards = ''.join(f'<div class="item" id="item-{i["id"]}">'
                        f'<a href="{base}{i["pdf"]}">أصل</a></div>' for i in res['items'])
        (root / '_site/index.html').write_text(
            f'<html><body>{cards}<a href="{base}/assets/data/circulars.json">JSON</a></body></html>',
            encoding='utf-8')
        return res

    def test_publish_gate_checks(self):
        root = self._fixture()
        res = self._publish(root)
        rep = ver.verify(root)
        self.assertTrue(rep['ok'], rep['fails'])
        self.assertEqual(rep['counts']['items'], 1)
        self.assertEqual(rep['lines'][-1], 'OK: 1 items | pdf 1 | html 0 | img 0 | recent 1')

        # Stale JSON copy in the built site must fail the publish gate.
        cm.save_json(root / '_site/assets/data/circulars.json', [])
        rep = ver.verify(root)
        self.assertFalse(rep['ok'])
        self.assertTrue(any('_site/assets/data/circulars.json out of sync' in f for f in rep['fails']))
        shutil.copy(root / 'assets/data/circulars.json', root / '_site/assets/data/circulars.json')

        # Broken baseurl-prefixed asset link must fail the publish gate.
        (root / '_site/index.html').write_text(
            '<div class="item"><a href="/t3meem/assets/pdf/missing.pdf">x</a></div>', encoding='utf-8')
        rep = ver.verify(root)
        self.assertFalse(rep['ok'])
        self.assertIn('broken built link: /t3meem/assets/pdf/missing.pdf', rep['fails'])

        # Missing published JSON export (linked in the footer) must fail too.
        self._publish(root)
        (root / '_site/assets/data/circulars.json').unlink()
        rep = ver.verify(root)
        self.assertFalse(rep['ok'])
        self.assertIn('broken built link: /t3meem/assets/data/circulars.json', rep['fails'])

    def test_publish_cli_json(self):
        root = self._fixture()
        proc = subprocess.run([sys.executable, str(SCRIPTS / 'rebuild.py'), '--repo', str(root), '--json'],
                              capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0)
        self.assertEqual(json.loads(proc.stdout)['count'], 1)
        self._publish(root)
        proc = subprocess.run([sys.executable, str(SCRIPTS / 'verify.py'), '--repo', str(root), '--json'],
                              capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0)
        self.assertTrue(json.loads(proc.stdout)['ok'])
        # Broken built site -> pure JSON report and exit 1.
        (root / '_site/index.html').write_text('<html></html>', encoding='utf-8')
        proc = subprocess.run([sys.executable, str(SCRIPTS / 'verify.py'), '--repo', str(root), '--json'],
                              capture_output=True, text=True)
        self.assertEqual(proc.returncode, 1)
        payload = json.loads(proc.stdout)
        self.assertFalse(payload['ok'])
        self.assertIn('built page has 0 cards, expected 1', payload['fails'])

    def test_baseurl_and_window_label_defaults(self):
        self.assertEqual(ver.baseurl('baseurl: "/t3meem"\n'), '/t3meem')
        self.assertEqual(ver.baseurl("baseurl: '/t3meem/'\n"), '/t3meem')
        self.assertEqual(ver.baseurl('baseurl: ""\n'), '')
        self.assertEqual(ver.baseurl('title: x\n'), '')
        root = self._fixture()
        win = reb.load_window(root)
        self.assertEqual(win['recent_label_ar'], 'آخر أسبوعين')
        self.assertEqual(win['other_label_ar'], 'آخر 3 أشهر')
        self.assertEqual(reb.apply_overrides([{'id': 'a'}], None), [{'id': 'a'}])
        res = reb.run(root)
        self.assertEqual(res['items'][0]['window'], 'آخر أسبوعين')
        # Custom window labels flow through rebuild and verify.
        win['recent_label_ar'] = 'آخر شهر'
        cm.save_json(root / '_data/window.json', win)
        res = reb.run(root)
        self.assertEqual(res['items'][0]['window'], 'آخر شهر')
        self.assertEqual(res['recent'], 1)
        self._publish(root)
        self.assertTrue(ver.verify(root)['ok'])

    def test_config_workflow_and_template_invariants(self):
        cfg = (self.REPO / '_config.yml').read_text(encoding='utf-8')
        self.assertIn('baseurl: "/t3meem"', cfg)
        self.assertIn('url: "https://a-alhusaini.github.io"', cfg)
        self.assertIn('plugins: []', cfg)
        self.assertNotIn('build_site.py', cfg)
        wf = (self.REPO / '.github/workflows/jekyll-gh-pages.yml').read_text(encoding='utf-8')
        self.assertIn('branches: ["main"]', wf)
        self.assertIn('actions/jekyll-build-pages@v1', wf)
        self.assertIn('verify.py', wf)
        self.assertIn('actions/deploy-pages@v5', wf)
        self.assertIn('pages: write', wf)
        self.assertIn('id-token: write', wf)

        html = (self.REPO / 'index.html').read_text(encoding='utf-8')
        self.assertIn('data-recent="{{ site.data.window.recent_label_ar', html)
        self.assertIn("rec.getAttribute('data-recent')", html)
        self.assertIn('function isDark()', html)
        self.assertNotIn("c.getAttribute('data-window')==='آخر أسبوعين'", html)
        self.assertIn("{{ '/assets/data/circulars.json' | relative_url }}", html)
        self.assertIn('target="_blank" rel="noopener"', html)


class ScheduledCITest(unittest.TestCase):
    """End-to-end coverage for the 'automation and scheduled CI' process."""

    REPO = SCRIPTS.parents[3]

    def _repo(self, root):
        data = root / '_data'
        (root / 'docs').mkdir(parents=True)
        data.mkdir()
        cm.save_json(data / 'window.json', dict(
            since='2026-12-01', until='2026-12-10', collected='2026-12-11'))
        cm.save_json(data / 'circulars.json', [])
        cm.save_json(data / 'sweep_log.json', {})
        cm.save_json(data / 'uqn_issues.json', [])
        cm.save_json(data / 'authorities.json', [
            dict(id='ia', name='هيئة التأمين', method='manual', listing='https://ia.example')])
        cm.save_json(data / 'inspection_state.json', dict(authorities=dict(
            ia=dict(status='ok', date='2026-12-11', new=[], pages=[dict(status='ok')]))))
        return root / 'cache'

    def _call_monitor(self, root, cache, extra):
        out, err = io.StringIO(), io.StringIO()
        with mock.patch.object(sys, 'argv', [
                'monitor.py', '--repo', str(root), '--cache', str(cache),
                '--since', '2026-12-07', '--until', '2026-12-10', '--json', *extra]), \
                contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            with self.assertRaises(SystemExit) as cmx:
                mon.main()
        return cmx.exception.code, json.loads(out.getvalue())

    def test_monitor_skip_flags_prevent_duplicate_passes(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            cache = self._repo(root)
            with mock.patch.object(cm, 'CACHE_DIR', cache / 'http'), \
                    mock.patch.object(cm, 'fetch', return_value=''), \
                    mock.patch.object(mon, 'fetch', return_value=''), \
                    mock.patch.object(mon, '_harvest_gaps', return_value=[]), \
                    mock.patch.object(iw, 'run', return_value=dict(summary={}, notes=[], news=[])) as m_iw, \
                    mock.patch.object(wi, 'run', return_value=([], [])) as m_wi:
                code, payload = self._call_monitor(root, cache, ['--skip-inspect', '--skip-watch'])
                self.assertEqual(code, 0)
                self.assertEqual(payload['new'], [])
                m_iw.assert_not_called()
                m_wi.assert_not_called()

                code, payload = self._call_monitor(root, cache, [])
                self.assertEqual(code, 0)
                self.assertEqual(payload['new'], [])
                self.assertEqual(m_iw.call_count, 1)
                self.assertEqual(m_wi.call_count, 1)
            self.assertIn('لا توجد تعاميم جديدة معلّقة', (root / 'docs/INBOX.md').read_text(encoding='utf-8'))

    def test_skip_inspect_keeps_recorded_website_candidates(self):
        recorded = iw.pending_news({'authorities': {'ia': {'new': [
            dict(title='تعميم جديد', url='https://ia.example/1',
                 date='2026-12-09', page='https://ia.example/list')]}}})
        self.assertEqual([n['source'] for n in recorded], ['web:ia'])
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            cache = self._repo(root)
            state = cm.load_json(root / '_data/inspection_state.json', {})
            state['authorities']['ia']['new'] = [
                dict(title='تعميم جديد', url='https://ia.example/1',
                     date='2026-12-09', page='https://ia.example/list')]
            cm.save_json(root / '_data/inspection_state.json', state)
            with mock.patch.object(cm, 'CACHE_DIR', cache / 'http'), \
                    mock.patch.object(cm, 'fetch', return_value=''), \
                    mock.patch.object(mon, 'fetch', return_value=''), \
                    mock.patch.object(mon, '_harvest_gaps', return_value=[]), \
                    mock.patch.object(iw, 'run', return_value=dict(summary={}, notes=[], news=[])) as m_iw, \
                    mock.patch.object(wi, 'run', return_value=([], [])) as m_wi:
                code, payload = self._call_monitor(root, cache, ['--skip-inspect', '--skip-watch'])
            self.assertEqual(code, 1)
            self.assertEqual([n['source'] for n in payload['new']], ['web:ia'])
            self.assertEqual(m_iw.call_count, 0)
            self.assertEqual(m_wi.call_count, 0)
            self.assertIn('تعميم جديد', (root / 'docs/INBOX.md').read_text(encoding='utf-8'))

    def test_ci_single_pass_and_schedule_invariants(self):
        ci = (self.REPO / 'ci.sh').read_text(encoding='utf-8')
        doc = (self.REPO / 'docs/how-to-automate.md').read_text(encoding='utf-8')
        cron = (self.REPO / 'ops/cron.example').read_text(encoding='utf-8')
        wf = (self.REPO / '.github/workflows/t3meem.yml').read_text(encoding='utf-8')

        # Gate order: inspection must be fresh before coverage_audit, monitor last.
        steps = ['compileall', 'selftest.py', 'rebuild.py', 'jekyll build',
                 'verify.py', 'audit_gaps.py', 'inspect_websites.py',
                 'coverage_audit.py', 'monitor.py', 't3meem CI: CLEAN']
        pos = [ci.find(s) for s in steps]
        self.assertNotIn(-1, pos, 'ci.sh is missing a documented gate')
        self.assertEqual(pos, sorted(pos), 'ci.sh gates are out of order')
        for script in ('"$S/inspect_websites.py"', '"$S/monitor.py"'):
            self.assertEqual(ci.count(script), 1, f'ci.sh runs {script} more than once')
        self.assertEqual(ci.count('watch_indexes.py'), 0, 'monitor.py owns the single rufof watch pass')
        self.assertIn('--skip-inspect', ci)
        self.assertIn('--skip-watch', ci)
        self.assertIn('T3MEEM_INSPECT', ci)
        self.assertIn('T3MEEM_WATCH', ci)
        self.assertEqual(subprocess.run(['bash', '-n', str(self.REPO / 'ci.sh')],
                                        capture_output=True).returncode, 0)

        # cron: chained with &&, locked with flock, harvests before CI, single schedule line.
        lines = [l for l in cron.splitlines() if l.strip() and not l.lstrip().startswith('#')]
        jobs = [l for l in lines if re.match(r'^\d+ ', l)]
        self.assertEqual(len(jobs), 1)
        self.assertTrue(jobs[0].startswith('0 3 * * * '))
        self.assertIn('harvest_arbiter.py --refresh && ./ci.sh', jobs[0])
        self.assertIn('flock -n', jobs[0])
        self.assertNotIn(';', jobs[0])
        self.assertEqual(subprocess.run(['bash', '-n'], input=jobs[0].split(' ', 5)[-1],
                                        text=True, capture_output=True).returncode, 0)

        # GitHub Actions: same schedule, least privilege, single CI pass, logs uploaded.
        self.assertIn("cron: '0 3 * * *'", wf)
        self.assertIn('workflow_dispatch:', wf)
        self.assertIn('cancel-in-progress: false', wf)
        self.assertIn('contents: read', wf)
        self.assertIn('harvest_arbiter.py --refresh', wf)
        self.assertIn('tee ci.log', wf)
        self.assertIn('if: always()', wf)
        artifacts = doc.split('**Artifacts في GitHub Actions:**', 1)[1].split('\n', 1)[0]
        for path in re.findall(r'`([^`]+)`', artifacts):
            self.assertIn(path, wf, f'artifact {path} documented but not uploaded')

        # Docs: step map, env vars, exit codes, triage, definition of done.
        self.assertIn('```mermaid', doc)
        self.assertIn('| # | المرحلة |', doc)
        for token in ('T3MEEM_HTTP_TTL', 'T3MEEM_HTTP_CACHE', 'PYTHON',
                      't3meem CI: CLEAN', 'ops/cron.example', 'docs/INBOX.md',
                      '## 4) دورة المعالجة', '## 5) تعريف الإنجاز', '## 6) استكشاف الأخطاء'):
            self.assertIn(token, doc)
        self.assertIn('ops/cron.example', (self.REPO / 'docs/how-to-monitor.md').read_text(encoding='utf-8'))


class SiteFetchProfileTest(unittest.TestCase):
    def test_profile_sources_headers_and_extractors(self):
        au = dict(id='x1', name='جهة', listing='https://x.example/')
        prof = dict(strategy='json-api', headers=['Accept: application/json'],
                    fetch_urls=[dict(url='https://x.example/api/circulars', kind='api',
                                     headers=['X-Test: 1'])])
        src = iw._profile_sources(au, prof)
        self.assertEqual(src[0]['url'], 'https://x.example/api/circulars')
        self.assertEqual(src[0]['headers'], ['Accept: application/json', 'X-Test: 1'])
        # blocked/automated-disabled profiles are never fetched (no fallback to listing)
        self.assertEqual(iw._profile_sources(au, dict(strategy='blocked')), [])
        self.assertEqual(iw._profile_sources(au, dict(strategy='blocked', automated_disabled=True)), [])
        js = json.dumps({'items': [{'title': 'تعميم بشأن ضوابط', 'url': '/c/1.pdf'}]}, ensure_ascii=False)
        parsed = iw.extract_any_page(js, 'https://x.example/api/circulars', kind='api')
        self.assertEqual(parsed['links'][0]['href'], 'https://x.example/c/1.pdf')
        cands = iw.circular_candidates(parsed, 'https://x.example/api/circulars')
        self.assertEqual(len(cands), 1)
        rss = ('<rss><channel><item><title>تعميم جديد</title>'
               '<link>https://x.example/c/2.pdf</link></item></channel></rss>')
        parsed = iw.extract_any_page(rss, 'https://x.example/feed.xml', kind='rss')
        self.assertEqual(parsed['links'][0]['href'], 'https://x.example/c/2.pdf')
        self.assertEqual(len(iw.circular_candidates(parsed, 'https://x.example/feed.xml')), 1)

    def test_verify_site_profile_structure(self):
        import verify_site_profile as vsp
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            cm.save_json(root / '_data/authorities.json', [dict(
                id='x1', name='جهة تجريبية', method='manual', listing='https://x.example/')])
            cm.save_json(root / '_data/fetch_profiles/x1.json', dict(
                id='x1', authority='جهة تجريبية', strategy='html-section',
                summary='official circulars section URL',
                fetch_urls=[dict(url='https://x.example/circulars', kind='section')]))
            (root / 'docs/fetch').mkdir(parents=True)
            (root / 'docs/fetch/x1.md').write_text(
                '# x1 — جهة تجريبية\n\nApproach: official circulars section.\n'
                'Proof: `python3 .opencode/skills/t3meem-expand/scripts/verify_site_profile.py '
                '--repo . --id x1 --live`\n', encoding='utf-8')
            prof, errs = vsp.validate_structure(root, 'x1', vsp._load_auths(root)['x1'])
            self.assertEqual(errs, [])
            self.assertEqual(prof['strategy'], 'html-section')
            cm.save_json(root / '_data/fetch_profiles/x1.json', dict(id='x1', strategy='nope'))
            _prof, errs = vsp.validate_structure(root, 'x1', vsp._load_auths(root)['x1'])
            self.assertTrue(any('strategy must be one of' in e for e in errs))


if __name__ == '__main__':
    unittest.main(verbosity=2)
