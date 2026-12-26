#!/usr/bin/env python3
"""Fast, dependency-free self-tests for the t3meem scripts.

Run from anywhere:  python3 .opencode/skills/t3meem-expand/scripts/selftest.py
Covers Arabic normalisation/matching, date/Hijri helpers, source parsers
(SAMA/SFDA/CMA/SOCPA), website extraction/diffing, freshness logic and the
cached HTTP fetcher (against a local ephemeral HTTP server, no internet).
"""
from __future__ import annotations

import argparse
import http.server
import shutil
import sys
import tempfile
import threading
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS))

import common as cm
import expand as exp
import inspect_websites as iw
import sources as src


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


if __name__ == '__main__':
    unittest.main(verbosity=2)
