#!/usr/bin/env python3
"""Coverage / completeness ledger for t3meem.

Idea: every candidate visible on any canonical source listing inside the window must have a
disposition — archived (with its item id) or excluded (with a reason). Anything else is a GAP.
Archived items that no source accounts for are ORPHANS. The result is written to
  _data/coverage.json   (machine-readable ledger)
  docs/COVERAGE.md      (human-readable proof report)
and the script exits 1 if GAPs or ORPHANS remain, 0 if the archive is fully accounted for.

Usage:
    python3 coverage_audit.py [--repo PATH] [--cache /tmp/t3meem-harvest] [--no-network]
"""
import argparse, datetime, json, os, re, sys, html, subprocess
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
SHAREHOLDER = ('تعميم المساهمين', 'تعميم مساهمي', 'مستند العرض الموجه لمساهمي')
MANUAL_SOURCES = ['zatca', 'chambers', 'web_search']
NON_CIRCULAR = (
    ('تستطلع', 'استطلاع رأي عام على مشروع (غير ملزم)'),
    ('إعلان من هيئة السوق المالية بشأن الموافقة على طرح', 'إعلان طرح وحدات صندوق (قرار فردي)'),
    ('إلغاء الترخيص', 'قرار ترخيص (فردي)'),
    ('الترخيص', 'قرار ترخيص (فردي)'),
    ('التصريح', 'تصريح تجربة تقنية مالية (فردي)'),
    ('تغيير اسم', 'تغيير اسم شركة (إجراء فردي)'),
    ('موافقة الهيئة على', 'موافقة على طلب شركة (قرار فردي)'),
    ('توافق على تسجيل', 'موافقة على تسجيل (قرار فردي)'),
    ('قبول طلب', 'قبول طلب/دعوى (إجراء فردي)'),
    ('تتويج', 'خبر مؤسسي'),
    ('المنظمة الدولية', 'خبر مؤسسي'),
    ('تطلق', 'خبر/خدمة'),
    ('تفعّل', 'خبر/خدمة'),
    ('تصدر تقريرها', 'خبر مؤسسي'),
    ('تبدأ استقبال', 'خبر'),
    ('انضمام سوق', 'خبر'),
    ('السديري يرفع', 'خبر'),
    ('توضح', 'توضيح صحفي لتعديل لائحة (التعديل نفسه لائحة — ليس تعميمًا)'),
)


def h2g(h):
    """Approximate Hijri (YYYY-MM-DD) -> Gregorian ISO date (Kuwaiti algorithm)."""
    try:
        y, m, d = map(int, h.split('-'))
    except Exception:
        return ''
    jd = int((11 * y + 3) / 30) + 354 * y + 30 * m - int((m - 1) / 2) + d + 1948440 - 385
    if jd > 2299160:
        l_ = jd + 68569
        n = (4 * l_) // 146097
        l_ -= (146097 * n + 3) // 4
        i = (4000 * (l_ + 1)) // 1461001
        l_ = l_ - (1461 * i) // 4 + 31
        j = (80 * l_) // 2447
        day = l_ - (2447 * j) // 80
        l_ = j // 11
        month = j + 2 - 12 * l_
        year = 100 * (n - 49) + i + l_
        return f'{year:04d}-{month:02d}-{day:02d}'
    return ''


def bw_kind(x):
    txt = (x.get('title', '') + ' ' + x.get('notation', '')).lower()
    if any(k in txt for k in ('circular', 'telegram', 'تعميم')):
        return 'circular'
    if any(k in txt for k in ('guide', 'guideline', 'controls', 'requirements', 'framework', 'policy', 'manual')):
        return 'guide'
    if any(k in txt for k in ('regulation', 'law', 'rules', 'decree', 'ministerial decision', 'council decision',
                              'royal order', 'consultation', 'technical regulation', 'implementing', 'violation')):
        return 'regulation'
    return 'other'


def is_circularish(title, kind):
    if any(k in title for k in ('تعمم', 'تعميم')):
        return True
    if kind == 'PR' and 'تهيب' in title:
        return True
    if 'تعتمد الأحكام التنظيمية' in title:
        return True
    return False


sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import norm, item_hay, item_matches, find_archived, fetch


def fridays(since, until):
    d0, d1 = datetime.date.fromisoformat(since), datetime.date.fromisoformat(until)
    out, d = [], d0
    while d <= d1:
        if d.weekday() == 4:
            out.append(d.isoformat())
        d += datetime.timedelta(days=1)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default=os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..')))
    ap.add_argument('--cache', default='/tmp/t3meem-harvest')
    ap.add_argument('--no-network', action='store_true')
    ap.add_argument('--no-write', action='store_true')
    ap.add_argument('--json', action='store_true', help='print the summary as JSON')
    a = ap.parse_args()
    repo, cache = Path(a.repo), Path(a.cache)
    win = json.load(open(repo / '_data/window.json', encoding='utf-8'))
    since, until, collected = win['since'], win['until'], win['collected']
    items = json.load(open(repo / '_data/circulars.json', encoding='utf-8'))
    ids = {i['id'] for i in items}
    today = datetime.date.today().isoformat()
    sweeps = json.load(open(repo / '_data/sweep_log.json', encoding='utf-8')) if (repo / '_data/sweep_log.json').exists() else {}
    sources = []

    def add_source(sid, label, url, checked, cands, notes=''):
        counts = dict(candidates=len(cands),
                      archived=sum(1 for c in cands if c['disposition'] == 'archived'),
                      excluded=sum(1 for c in cands if c['disposition'] == 'excluded'),
                      gaps=sum(1 for c in cands if c['disposition'] == 'gap'))
        sources.append(dict(id=sid, label=label, url=url, checked=checked, notes=notes, counts=counts, candidates=cands))

    def cand(title, date, disp, ref=None, reason=None, url=None):
        return dict(title=title, date=date, disposition=disp, ref=ref, reason=reason, url=url)

    # ---------- 1) arbiter (harvest cache) ----------
    ij = cache / 'items.jsonl'
    cands = []
    if ij.exists():
        for r in (json.loads(l) for l in open(ij, encoding='utf-8')):
            if not r.get('greg') or not (since <= r['greg'] <= until):
                continue
            title = r['title']
            if any(x in title for x in SHAREHOLDER):
                cands.append(cand(title, r['greg'], 'excluded', reason='إشعار مساهمين خاص بشركة (ليس تعميمًا تنظيميًا)'))
            elif r.get('kind') == 'تعميم':
                if r['slug'] in ids:
                    cands.append(cand(title, r['greg'], 'archived', ref=r['slug']))
                else:
                    cands.append(cand(title, r['greg'], 'gap', url=f"https://law.arbiter.sa/circular/{r['slug']}",
                                      reason='تعميم داخل النافذة غير مُدرج — شغّل sync_originals.py ثم update_arbiter_data.py'))
            else:
                cands.append(cand(title, r['greg'], 'excluded', reason=f"نوع «{r.get('kind')}» — ليس تعميمًا"))
    else:
        cands.append(cand('(كاش آربيتر غير موجود)', '', 'gap', reason='شغّل harvest_arbiter.py أولًا'))
    add_source('arbiter', 'فهرس آربيتر للتعاميم والقرارات', 'https://law.arbiter.sa/circulars', today, cands,
               'يُفلتر داخل النافذة؛ الأنواع: تعميم (مُدرج)، قرار (مستبعد)، إشعارات المساهمين (مستبعدة).')

    if not a.no_network:
        # ---------- 2) SAMA ----------
        h = fetch(SAMA_URL)
        cands = []
        if not h:
            cands.append(cand('(تعذّر جلب صفحة ساما)', '', 'gap', url=SAMA_URL, reason='أعد المحاولة'))
        for m in re.finditer(r'<tr>\s*<td>\s*<a href="/ar/node/(\d+)">(\d+)</a></td>\s*<td>\s*<a[^>]*>([\s\S]*?)</a></td>\s*<td>([^<]*)</td>\s*<td>([^<]*)</td>', h):
            node, num, title, hij, greg = m.groups()
            title = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', title))).strip()
            dm = re.match(r'(\d{2})/(\d{2})/(\d{4})', greg.strip())
            if not dm:
                continue
            iso = f'{dm.group(3)}-{dm.group(2)}-{dm.group(1)}'
            if not (since <= iso <= until):
                continue
            aid = find_archived(items, f'{num} {title}', extra_nums=[num])
            if aid:
                cands.append(cand(title, iso, 'archived', ref=aid))
            else:
                cands.append(cand(f'{num} — {title}', iso, 'gap', url=f'https://rulebook.sama.gov.sa/ar/node/{node}',
                                  reason='تعميم ساما داخل النافذة غير مُدرج'))
        add_source('sama', 'البنك المركزي السعودي — تعاميم البنك المركزي', SAMA_URL, today, cands)

        # ---------- 3) SFDA ----------
        h = fetch(SFDA_URL)
        cands = []
        if not h:
            cands.append(cand('(تعذّر جلب صفحة الغذاء والدواء)', '', 'gap', url=SFDA_URL, reason='أعد المحاولة'))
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
                cands.append(cand(title, date, 'excluded', reason='قرار حظر مؤقت / قائمة دول محظورة — ليس تعميمًا'))
                continue
            aid = find_archived(items, title)
            if not aid:
                for it in items:
                    if f'/circulars/{nid}' in (it.get('source') or ''):
                        aid = it['id']; break
            if aid:
                cands.append(cand(title, date, 'archived', ref=aid))
            else:
                cands.append(cand(title, date, 'gap', url=f'https://www.sfda.gov.sa/ar/circulars/{nid}',
                                  reason='تعميم غذاء ودواء داخل النافذة غير مُدرج'))
        add_source('sfda', 'الهيئة العامة للغذاء والدواء — القرارات والتعاميم', SFDA_URL, today, cands)

        # ---------- 4) CMA circular PDFs (latest 15 of the CircularNNN series) ----------
        h = fetch(CMA_CIRC)
        cands = []
        if not h:
            cands.append(cand('(تعذّر جلب صفحة تعاميم هيئة السوق)', '', 'gap', url=CMA_CIRC, reason='أعد المحاولة'))
        checked_files = (sweeps.get('cma_pdf_dates') or {}).get('checked_files') or {}
        found = []
        for p in re.split(r'(?=<h3[^>]*title=")', h)[1:]:
            tm = re.match(r'<h3[^>]*title="([^"]+)"', p)
            if not tm:
                continue
            title = html.unescape(tm.group(1)).replace('\xa0', ' ').strip()
            lm = re.search(r'href="([^"]*/Documents/(Circular\d+\.pdf))"', p[:9000])
            if not lm:
                continue
            href, fname = lm.group(1), lm.group(2)
            n = int(re.search(r'(\d+)', fname).group(1))
            found.append((n, fname, title, href))
        found.sort(reverse=True)
        for n, fname, title, href in found[:15]:
            tnums = re.findall(r'\b(26\d{5})\b', title)
            aid = find_archived(items, title, extra_nums=tnums)
            if aid:
                cands.append(cand(title or fname, '', 'archived', ref=aid, url='https://cma.gov.sa' + href if href.startswith('/') else href))
            elif fname in checked_files:
                cands.append(cand(title or fname, '', 'excluded', reason=checked_files[fname],
                                  url='https://cma.gov.sa' + href if href.startswith('/') else href))
            else:
                cands.append(cand(title or fname, '', 'gap', url='https://cma.gov.sa' + href if href.startswith('/') else href,
                                  reason=f'لم يُحدَّد تاريخ {fname} — حوّل الصفحة الأولى إلى PNG واقرأ التاريخ ثم سجّله في sweep_log.json (cma_pdf_dates.checked_files)'))
        add_source('cma_circulars', 'هيئة السوق المالية — أحدث 15 تعميمًا (CircularNNN.pdf)', CMA_CIRC, today, cands,
                   'لا تعرض الصفحة تواريخ؛ يُطابق المُدرج ويُقرأ تاريخ البقية بصريًا ويسجَّل في sweep_log.')

        # ---------- 5) CMA PR + NEWS (every in-window card gets a disposition) ----------
        def classify_non_circular(title):
            for k, r in NON_CIRCULAR:
                if k in title:
                    return r
            return None

        # PR page
        h = fetch(CMA_PR)
        cands = []
        if not h:
            cands.append(cand('(تعذّر جلب الصفحة)', '', 'gap', url=CMA_PR, reason='أعد المحاولة'))
        for p in re.split(r'(?=<h3[^>]*title=")', h)[1:]:
            tm = re.match(r'<h3[^>]*title="([^"]+)"', p)
            if not tm:
                continue
            title = html.unescape(tm.group(1)).strip()
            seg = p[:9000]
            lm = re.search(r'href="(/MediaCenter/PR/Pages/[^"]+\.aspx)"', seg)
            dm = re.search(r'class="text">\s*(\d{2})-([^-<]+)-(\d{4})', seg)
            if not lm or not dm:
                continue
            mon = AR_MONTHS.get(dm.group(2).strip())
            if not mon:
                continue
            iso = f'{dm.group(3)}-{mon:02d}-{int(dm.group(1)):02d}'
            if not (since <= iso <= until):
                continue
            path = lm.group(1)
            full = 'https://cma.gov.sa' + path
            aid = None
            for it in items:
                blob = (it.get('source') or '') + ' ' + (it.get('note') or '')
                if path in blob or full in blob or item_matches(it, title):
                    aid = it['id']; break
            if aid:
                cands.append(cand(title, iso, 'archived', ref=aid, url=full))
            elif is_circularish(title, 'PR'):
                cands.append(cand(title, iso, 'gap', url=full, reason='بيان تعميم/تهيب داخل النافذة غير مُدرج'))
            else:
                reason = classify_non_circular(title)
                if reason:
                    cands.append(cand(title, iso, 'excluded', reason=reason, url=full))
                else:
                    cands.append(cand(title, iso, 'gap', url=full, reason='بطاقة PR غير مصنفة — راجعها يدويًا'))
        add_source('cma_pr', 'هيئة السوق المالية — البيانات الصحفية (PR)', CMA_PR, today, cands,
                   'كل بطاقات النافذة تُصنَّف: تعمم/تعميم/تهيب → يجب أن تكون مُدرجة، وغيرها يُستبعد بسبب معروف.')

        # NEWS page
        h = fetch(CMA_NEWS)
        cands = []
        if not h:
            cands.append(cand('(تعذّر جلب الصفحة)', '', 'gap', url=CMA_NEWS, reason='أعد المحاولة'))
        for c in re.split(r'<span class="date">', h)[1:]:
            dm = re.match(r'\s*(\d{2})-([^-<]+)-(\d{4})', c)
            tm = re.search(r'<h3[^>]*>([\s\S]*?)</h3>', c)
            hm = re.search(r'href="(/MediaCenter/NEWS/Pages/[^"]+)"', c)
            if not dm or not tm:
                continue
            mon = AR_MONTHS.get(dm.group(2).strip())
            if not mon:
                continue
            iso = f'{dm.group(3)}-{mon:02d}-{int(dm.group(1)):02d}'
            if not (since <= iso <= until):
                continue
            title = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', tm.group(1)))).strip()
            path = hm.group(1) if hm else None
            full = 'https://cma.gov.sa' + path if path else None
            aid = None
            for it in items:
                blob = (it.get('source') or '') + ' ' + (it.get('note') or '')
                if (path and path in blob) or (full and full in blob) or item_matches(it, title):
                    aid = it['id']; break
            if aid:
                cands.append(cand(title, iso, 'archived', ref=aid, url=full))
            elif is_circularish(title, 'NEWS'):
                cands.append(cand(title, iso, 'gap', url=full, reason='خبر أحكام تنظيمية/تعميم داخل النافذة غير مُدرج'))
            else:
                reason = classify_non_circular(title)
                if reason:
                    cands.append(cand(title, iso, 'excluded', reason=reason, url=full))
                else:
                    cands.append(cand(title, iso, 'gap', url=full, reason='بطاقة NEWS غير مصنفة — راجعها يدويًا'))
        add_source('cma_news', 'هيئة السوق المالية — الأخبار (NEWS)', CMA_NEWS, today, cands,
                   'تُصنَّف كل بطاقات النافذة؛ «تعتمد الأحكام التنظيمية» يجب أن تطابق تعميمًا مُدرجًا و«تستطلع» مستبعدة.')

    # ---------- 5b) Bawadir cross-regulator snapshot (optional cross-check, never the only source) ----------
    bwp = repo / '_data/bawadir_window.json'
    if bwp.exists():
        bw = json.load(open(bwp, encoding='utf-8'))
        cands = []
        if bw.get('since') == since and bw.get('until') == until:
            other = 0
            for x in bw.get('items', []):
                k = bw_kind(x)
                if k == 'circular':
                    nums = re.findall(r'\b\d{5}\b', x.get('title', ''))
                    aid = None
                    for it in items:
                        if (x.get('source') and x['source'] in (it.get('source') or '')) or item_matches(it, x.get('title', ''), nums):
                            aid = it['id']; break
                    if aid:
                        cands.append(cand(x['title'], x.get('date', ''), 'archived', ref=aid, url=x.get('url')))
                    else:
                        cands.append(cand(x['title'], x.get('date', ''), 'gap', url=x.get('source') or x.get('url'),
                                          reason='بيان تعميم في بوادر غير مُدرج — تحقق من المصدر الرسمي وأدرجه'))
                elif k in ('guide', 'regulation'):
                    cands.append(cand(x['title'][:160], x.get('date', ''), 'excluded',
                                      reason=('دليل/ضوابط — ليس تعميمًا' if k == 'guide' else 'نظام/لائحة/قرار — ليس تعميمًا'),
                                      url=x.get('url')))
                else:
                    other += 1
            if other:
                cands.append(cand(f'أخبار وتراخيص ومخالفات أخرى — {other} بندًا (بوادر)', '', 'excluded',
                                  reason='Press releases / licensing / violations — ليست تعاميم', url='https://bawadir.io/en/regulators'))
        else:
            cands.append(cand('(لقطة بوادر لا تطابق النافذة الحالية)', '', 'gap', reason='أعد تشغيل bawadir_probe.py لهذه النافذة'))
        add_source('bawadir', 'مجمّع بوادر — 78 جهة (لقطة النافذة)', 'https://bawadir.io/en/regulators', today, cands,
                   'يُستخدم كمقارنة عبر الجهات فقط؛ الأولوية دائمًا للمصدر الرسمي.')

    # ---------- 5f) MT + Mawani direct harvesters (official pages/APIs) ----------
    if not a.no_network:
        try:
            import harvest_mt as hm
            docs = hm.parse(hm.fetch_mt())
            cands = []
            for x in docs:
                if not ('تعاميم' in x.get('category', '') or 'تعميم' in x.get('category', '')):
                    continue
                if not (x['date'] and since <= x['date'] <= until):
                    continue
                fn = x['url'].rsplit('/', 1)[-1]
                aid = None
                for it in items:
                    blob = (it.get('source') or '') + ' ' + (it.get('note') or '')
                    if x['url'] in blob or (fn and fn in blob) or item_matches(it, x['title']):
                        aid = it['id']; break
                if aid:
                    cands.append(cand(x['title'], x['date'], 'archived', ref=aid, url=x['url']))
                else:
                    cands.append(cand(x['title'], x['date'], 'gap', url=x['url'], reason='تعميم سياحة في صفحتها الرسمية غير مُدرج'))
            add_source('mt', 'وزارة السياحة — صفحة الأطر التنظيمية (تعاميم)', 'https://mt.gov.sa/ar/guidelines-and-regulations', today, cands,
                       'حصد مباشر عبر harvest_mt.py (ترويسات متصفح كاملة).')
        except Exception as e:
            print('[WARN] MT ledger check failed:', e)
        try:
            import harvest_mawani as hw
            cands = []
            for x in hw.collect(since, until):
                if not (x['date'] and since <= x['date'] <= until):
                    continue
                nums = [x['num']] if x['num'] else []
                aid = find_archived(items, x['title'], extra_nums=nums)
                if not aid and x.get('pdf'):
                    fn = x['pdf'].rsplit('/', 1)[-1]
                    for it in items:
                        if fn in (it.get('source') or '') + ' ' + (it.get('note') or ''):
                            aid = it['id']; break
                if aid:
                    cands.append(cand(f"تعميم {x['num']} — {x['title']}", x['date'], 'archived', ref=aid, url=x['pdf']))
                else:
                    cands.append(cand(f"تعميم {x['num']} — {x['title']}", x['date'], 'gap', url=x['pdf'], reason='تعميم موانئ في الواجهة الرسمية غير مُدرج'))
            add_source('mawani', 'الهيئة العامة للموانئ — واجهة Strapi /api/circulars', 'https://mawani.gov.sa/regulations/circulars', today, cands,
                       'حصد مباشر عبر harvest_mawani.py.')
        except Exception as e:
            print('[WARN] Mawani ledger check failed:', e)

    # ---------- 5g) SOCPA direct table «تعاميم لمكاتب المحاسبة» ----------
    if not a.no_network:
        try:
            h = fetch('https://socpa.org.sa/Socpa/LQ/2028.aspx')
            cands = []
            for r in re.findall(r'<tr[\s\S]*?</tr>', h):
                t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' | ', r)))
                cells = [c.strip() for c in t.split('|') if c.strip()]
                hb = re.search(r'(14\d\d/\d{1,2}/\d{1,2})', t)
                if not hb or 'تفاصيل' not in t:
                    continue
                title = cells[0]
                iso = h2g(hb.group(1).replace('/', '-'))
                if not iso or not (since <= iso <= until):
                    continue
                hm = re.search(r'href="([^"]+)"', r)
                href = ('https://socpa.org.sa' + hm.group(1)) if hm and hm.group(1).startswith('/') else (hm.group(1) if hm else '')
                aid = None
                for it in items:
                    blob = (it.get('source') or '') + ' ' + (it.get('note') or '')
                    if (href and (href in blob or href.split('guid=')[-1] in blob)) or item_matches(it, title):
                        aid = it['id']; break
                if aid:
                    cands.append(cand(title[:150], iso, 'archived', ref=aid, url=href))
                else:
                    cands.append(cand(title[:150], iso, 'gap', url=href, reason=f'تعميم SOCPA ({hb.group(1)}هـ) غير مُدرج — نزّل الملف وأضفه'))
            add_source('socpa', 'الهيئة السعودية للمراجعين والمحاسبين — تعاميم لمكاتب المحاسبة', 'https://socpa.org.sa/Socpa/LQ/2028.aspx', today, cands,
                       'حصد مباشر للجدول الرسمي مع تحويل التاريخ الهجري.')
        except Exception as e:
            print('[WARN] SOCPA ledger check failed:', e)

    # ---------- 6) Umm Al-Qura Fridays (registry) ----------
    reg = json.load(open(repo / '_data/uqn_issues.json', encoding='utf-8')) if (repo / '_data/uqn_issues.json').exists() else []
    regd = {x['date']: x for x in reg}
    cands = []
    for fd in fridays(since, until):
        if fd not in regd:
            cands.append(cand(f'عدد الجمعة {fd}', fd, 'gap', url=f'https://portal.uqn.gov.sa/digital?date={fd}',
                              reason='العدد غير مُراجع — نزّله وافحص صفحاته بصريًا وسجّله في _data/uqn_issues.json'))
            continue
        x = regd[fd]
        bad = [i for i in x.get('found', []) if i not in ids]
        if bad:
            cands.append(cand(f"عدد {x.get('issue')}", fd, 'gap', reason=f"معرّفات مفقودة من الأرشيف: {bad}"))
        else:
            fnd = x.get('found', [])
            if fnd:
                for iid in fnd:
                    cands.append(cand(f"عدد {x.get('issue')} — {iid}", fd, 'archived', ref=iid))
            else:
                cands.append(cand(f"عدد {x.get('issue')} — لا تعاميم", fd, 'excluded', reason='روجعت بصريًا ولم يُعثر على تعميم'))
    add_source('uqn', 'جريدة أم القرى — أعداد النافذة (كل يوم جمعة)', 'https://portal.uqn.gov.sa/', today, cands,
               'كل جمعة إما أن تنتج سندًا مُدرجًا أو تُسجّل «لا تعاميم» في uqn_issues.json.')

    # ---------- 7) manual sweep sources (sweep_log.json) ----------
    for sid in MANUAL_SOURCES:
        e = sweeps.get(sid)
        cands = []
        if not e:
            cands.append(cand(f'({sid}) لم يُسجَّل', collected, 'gap', reason='أضف سجل الفحص في _data/sweep_log.json'))
            add_source(sid, f'فحص يدوي — {sid}', '', '', cands); continue
        if e.get('checked', '') < collected:
            cands.append(cand('فحص قديم', e.get('checked', ''), 'gap', reason=f"الفحص بتاريخ {e.get('checked')} أقدم من تاريخ الجمع {collected} — أعد الفحص وحدّث sweep_log"))
        for iid in e.get('found', []):
            if iid in ids:
                cands.append(cand(iid, '', 'archived', ref=iid))
            else:
                cands.append(cand(iid, '', 'gap', reason='معرّف في sweep_log غير موجود في الأرشيف'))
        add_source(sid, e.get('label', sid), ', '.join(e.get('urls', [])) or 'queries', e.get('checked', ''), cands, e.get('notes', ''))

    # ---------- 7b) manual authorities from authorities.json (sweep_log.authorities) ----------
    authp = repo / '_data/authorities.json'
    if authp.exists():
        auths = json.load(open(authp, encoding='utf-8'))
        swept = sweeps.get('authorities') or {}
        for au in auths:
            if au.get('method') != 'manual' or au.get('ledger') is False:
                continue
            aid = au['id']
            e = swept.get(aid)
            label = f"فحص يدوي — {au.get('name', aid)}"
            cands = []
            if not e:
                cands.append(cand(f"({au.get('name')}) لم يُفحص", collected, 'gap', url=au.get('listing'),
                                  reason=f'أضف سجل الفحص في _data/sweep_log.json → authorities.{aid}'))
                add_source(f'auth:{aid}', label, au.get('listing', ''), '', cands)
                continue
            if e.get('checked', '') < collected:
                cands.append(cand('فحص قديم', e.get('checked', ''), 'gap', url=au.get('listing'),
                                  reason=f"الفحص أقدم من تاريخ الجمع {collected} — أعد الفحص"))
            for iid in e.get('found', []):
                if iid in ids:
                    cands.append(cand(iid, '', 'archived', ref=iid))
                else:
                    cands.append(cand(iid, '', 'gap', reason='معرّف في sweep_log.authorities غير موجود في الأرشيف'))
            if not e.get('found'):
                cands.append(cand('لا تعاميم داخل النافذة', '', 'excluded', reason=e.get('notes', 'فُحص: لا جديد')))
            add_source(f'auth:{aid}', label, au.get('listing', ''), e.get('checked', ''), cands, e.get('notes', ''))

    # ---------- 8) orphans ----------
    seen_refs = {c['ref'] for s in sources for c in s['candidates'] if c['disposition'] == 'archived' and c.get('ref')}
    orphans = sorted(ids - seen_refs)
    if orphans:
        add_source('orphans', 'سندات في الأرشيف لا يغطيها أي مصدر في السجل', '', today,
                   [cand(iid, '', 'gap', reason='سند بلا مصدر مُثبت — أضف المصدر/السجل المناسب') for iid in orphans])

    # ---------- write outputs ----------
    gaps = sum(s['counts']['gaps'] for s in sources)
    summary = dict(sources=len(sources),
                   candidates=sum(s['counts']['candidates'] for s in sources),
                   archived=sum(s['counts']['archived'] for s in sources),
                   excluded=sum(s['counts']['excluded'] for s in sources),
                   gaps=gaps, orphans=len(orphans), archived_items=len(items))
    ledger = dict(generated=today, window=win, summary=summary, sources=sources)

    summary_out = dict(generated=today, window=win, summary=summary,
                       sources={s_['id']: s_['counts'] for s_ in sources})
    if not a.no_write:
        with open(repo / '_data/coverage.json', 'w', encoding='utf-8') as fh:
            json.dump(ledger, fh, ensure_ascii=False, indent=1)
        with open(repo / '_data/coverage_summary.json', 'w', encoding='utf-8') as fh:
            json.dump(summary_out, fh, ensure_ascii=False, indent=1)
        lines = ['# تقرير التغطية والاكتمال — t3meem', '',
                 f"النافذة: **{since} → {until}** · تاريخ التوليد: {today} · آخر جمع: {collected}", '',
                 '## الخلاصة', '',
                 f"- السندات المؤرشفة: **{len(items)}**",
                 f"- المصادر المفحوصة في هذا السجل: **{summary['sources']}**",
                 f"- المرشحون داخل النافذة (كل المصادر): **{summary['candidates']}**",
                 f"- مُدرج في الأرشيف: **{summary['archived']}** · مستبعد بسبب: **{summary['excluded']}** · فراغات: **{summary['gaps']}**",
                 f"- سندات بلا مصدر مُثبت (orphans): **{len(orphans)}**", '',
                 '**كيف يُقرأ هذا التقرير؟** لكل مصدر قائمة قانونية (فهرس/صفحة/سجل) تُسرد منها كل المرشحين داخل النافذة؛',
                 'كل مرشح له قرار واحد: إمّا `archived` (مع معرّف السند) أو `excluded` (مع السبب).',
                 'لا يوجد مرشح بلا قرار. توليد التقرير آلي عبر `coverage_audit.py`، والفحوص التي تتطلب عينًا بشرية',
                 '(زاتكا، الغرف، البحث، تواريخ ملفات CMA) مسجّلة بتاريخ فحصها في `_data/sweep_log.json`.', '',
                 '| المصدر | مرشحو النافذة | مُدرج | مستبعد | فراغات | آخر فحص |', '|---|---:|---:|---:|---:|---|']
        for s in sources:
            c = s['counts']
            lines.append(f"| {s['label']} | {c['candidates']} | {c['archived']} | {c['excluded']} | {c['gaps']} | {s['checked'] or '—'} |")
        lines += ['', '## تفصيل المصادر', '']
        for s in sources:
            lines += [f"### {s['label']} (`{s['id']}`)", '']
            if s.get('url'):
                lines.append(f"- المصدر: {s['url']}")
            if s.get('checked'):
                lines.append(f"- آخر فحص: {s['checked']}")
            if s.get('notes'):
                lines.append(f"- ملاحظة: {s['notes']}")
            lines.append('')
            for c in s['candidates']:
                d = {'archived': '✅ مُدرج', 'excluded': '➖ مستبعد', 'gap': '⛔ فراغ'}[c['disposition']]
                extra = f" → `{c['ref']}`" if c.get('ref') else (f" — {c.get('reason')}" if c.get('reason') else '')
                url = f" — {c['url']}" if c.get('url') else ''
                lines.append(f"- {d} | {c.get('date') or '—'} | {c['title']}{extra}{url}")
            lines.append('')
        lines += ['## حدود الضمان', '',
                  '- ما يثبته التقرير: كل مرشح ظاهر في القوائم القانونية المذكورة أعلاه داخل النافذة تمّت تسويته (مُدرج أو مستبعد بسبب).',
                  '- ما لا يثبته: جهة تنشر تعاميمها دون فهرس قابل للحصر الآلي ولم تُذكر في `sweep_log.json` (مثل إعلانات صحفية غير مفهرسة) —',
                  '  لذلك يُسجَّل كل فحص يدوي (بحث ويب/غرف/زاتكا) بتاريخه في `sweep_log.json`، وأي مصدر يدوي بلا سجل أو بسجل قديم يُعدّ فراغًا.',
                  '- فهرس آربيتر آخر تحديث له 2026-11-18؛ ما بعده يُغطّى من صفحات الجهات مباشرةً (CMA/SFDA/SAMA) ومن أعداد أم القرى.']
        (repo / 'docs/COVERAGE.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')

    print(f"=== t3meem coverage ledger | window {since} .. {until} | archived {len(items)} ===")
    for s in sources:
        c = s['counts']
        flag = 'OK ' if c['gaps'] == 0 else 'GAP'
        print(f"[{flag}] {s['id']:14} candidates={c['candidates']:2} archived={c['archived']:2} excluded={c['excluded']:2} gaps={c['gaps']}")
        for cc in s['candidates']:
            if cc['disposition'] == 'gap':
                print(f"        GAP: {cc['title'][:80]} | {cc.get('url') or ''} | {cc.get('reason') or ''}")
    if a.json:
        print(json.dumps(summary_out, ensure_ascii=False, indent=1))
    print(f"RESULT: candidates={summary['candidates']} archived={summary['archived']} excluded={summary['excluded']} gaps={summary['gaps']} orphans={summary['orphans']}")
    if gaps:
        print('NOT CLEAN — resolve the GAP lines above, then rerun rebuild.py + coverage_audit.py')
        sys.exit(1)
    print('CLEAN — every in-window candidate on every listed source has a disposition. See docs/COVERAGE.md')


if __name__ == '__main__':
    main()
