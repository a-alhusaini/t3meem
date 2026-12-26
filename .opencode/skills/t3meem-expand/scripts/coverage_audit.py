#!/usr/bin/env python3
"""Coverage / completeness ledger for t3meem.

Every candidate visible on a canonical source inside the window gets exactly one
disposition: ``archived`` (with item id) or ``excluded`` (with reason).  Anything
else is a GAP; archived items no source accounts for are ORPHANS.  Outputs:

  _data/coverage.json          machine-readable ledger
  _data/coverage_summary.json  compact per-source counts
  docs/COVERAGE.md             human-readable proof report

Exit code 0 only when GAPs and ORPHANS are both zero.

Freshness of manual authorities / manual sources (zatca, chambers) is satisfied
either by a dated ``_data/sweep_log.json`` entry or by a healthy automated
website inspection in ``_data/inspection_state.json`` recorded on/after
``window.collected`` with no pending new candidates.

Usage:
    python3 coverage_audit.py [--repo PATH] [--cache /tmp/t3meem-harvest] [--no-network]
                              [--no-write] [--json]
With ``--json`` stdout contains only the machine-readable summary JSON.
"""
from __future__ import annotations

import argparse
import datetime
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as cm
from common import (
    SHAREHOLDER, archived_by_paths, classify_non_circular, fetch, fridays,
    inspection_fresh, is_circularish, item_matches, load_json, save_json,
)
import sources as src

SAMA_URL = src.SAMA_URL
SFDA_URL = src.SFDA_URL
CMA_CIRC = src.CMA_CIRC
CMA_PR = src.CMA_PR
CMA_NEWS = src.CMA_NEWS
MANUAL_SOURCES = ['zatca', 'chambers', 'web_search']
REPO_DEFAULT = str(Path(__file__).resolve().parents[4])


def bw_kind(x: dict) -> str:
    txt = (x.get('title', '') + ' ' + x.get('notation', '')).lower()
    if any(k in txt for k in ('circular', 'telegram', 'تعميم')):
        return 'circular'
    if any(k in txt for k in ('guide', 'guideline', 'controls', 'requirements', 'framework', 'policy', 'manual')):
        return 'guide'
    if any(k in txt for k in ('regulation', 'law', 'rules', 'decree', 'ministerial decision', 'council decision',
                              'royal order', 'consultation', 'technical regulation', 'implementing', 'violation')):
        return 'regulation'
    return 'other'


def _cand(title, date, disp, ref=None, reason=None, url=None):
    return dict(title=title, date=date, disposition=disp, ref=ref, reason=reason, url=url)


def _source(sid, label, url, checked, cands, notes=''):
    counts = dict(
        candidates=len(cands),
        archived=sum(1 for c in cands if c['disposition'] == 'archived'),
        excluded=sum(1 for c in cands if c['disposition'] == 'excluded'),
        gaps=sum(1 for c in cands if c['disposition'] == 'gap'),
    )
    return dict(id=sid, label=label, url=url, checked=checked, notes=notes,
                counts=counts, candidates=cands)


def _fail_source(sid, label, url, message, today):
    return _source(sid, label, url, today,
                   [_cand(message, '', 'gap', url=url,
                          reason='تعذّر جلب المصدر أو تغيّرت بنيته — أعد المحاولة أو حدّث المحلل')])


def _arbiter_source(cache, since, until, today, ids):
    ij = cache / 'items.jsonl'
    cands = []
    if ij.exists():
        with ij.open(encoding='utf-8') as fh:
            rows = [json.loads(line) for line in fh if line.strip()]
        for r in rows:
            if not r.get('greg') or not (since <= r['greg'] <= until):
                continue
            title = r['title']
            if any(x in title for x in SHAREHOLDER):
                cands.append(_cand(title, r['greg'], 'excluded', reason='إشعار مساهمين خاص بشركة (ليس تعميمًا تنظيميًا)'))
            elif r.get('kind') == 'تعميم':
                if r['slug'] in ids:
                    cands.append(_cand(title, r['greg'], 'archived', ref=r['slug']))
                else:
                    cands.append(_cand(title, r['greg'], 'gap', url=f"https://law.arbiter.sa/circular/{r['slug']}",
                                       reason='تعميم داخل النافذة غير مُدرج — شغّل sync_originals.py ثم update_arbiter_data.py'))
            else:
                cands.append(_cand(title, r['greg'], 'excluded', reason=f"نوع «{r.get('kind')}» — ليس تعميمًا"))
    else:
        cands.append(_cand('(كاش آربيتر غير موجود)', '', 'gap', reason='شغّل harvest_arbiter.py أولًا'))
    return _source('arbiter', 'فهرس آربيتر للتعاميم والقرارات', 'https://law.arbiter.sa/circulars', today, cands,
                   'يُفلتر داخل النافذة؛ الأنواع: تعميم (مُدرج)، قرار (مستبعد)، إشعارات المساهمين (مستبعدة).')


def _sama_source(page_html, items, since, until, today):
    cands = []
    if not page_html:
        cands.append(_cand('(تعذّر جلب صفحة ساما)', '', 'gap', url=SAMA_URL, reason='أعد المحاولة'))
    for it in src.parse_sama(page_html):
        if not (since <= it['iso'] <= until):
            continue
        aid = archived_by_paths(items, f"{it['num']} {it['title']}",
                                paths=[f"/node/{it['node']}", it['num']], extra_nums=[it['num']])
        if aid:
            cands.append(_cand(it['title'], it['iso'], 'archived', ref=aid))
        else:
            cands.append(_cand(f"{it['num']} — {it['title']}", it['iso'], 'gap', url=it['url'],
                               reason='تعميم ساما داخل النافذة غير مُدرج'))
    return _source('sama', 'البنك المركزي السعودي — تعاميم البنك المركزي', SAMA_URL, today, cands)


def _sfda_source(page_html, items, since, until, today):
    cands = []
    if not page_html:
        cands.append(_cand('(تعذّر جلب صفحة الغذاء والدواء)', '', 'gap', url=SFDA_URL, reason='أعد المحاولة'))
    for it in src.parse_sfda(page_html):
        date, title, nid = it['date'], it['title'], it['nid']
        if not (since <= date <= until):
            continue
        if any(x in title for x in ('حظر', 'قائمة الدول', 'المحظورة')):
            cands.append(_cand(title, date, 'excluded', reason='قرار حظر مؤقت / قائمة دول محظورة — ليس تعميمًا'))
            continue
        aid = archived_by_paths(items, title, paths=[f'/circulars/{nid}'])
        if aid:
            cands.append(_cand(title, date, 'archived', ref=aid))
        else:
            cands.append(_cand(title, date, 'gap', url=it['url'],
                               reason='تعميم غذاء ودواء داخل النافذة غير مُدرج'))
    return _source('sfda', 'الهيئة العامة للغذاء والدواء — القرارات والتعاميم', SFDA_URL, today, cands)


def _cma_circulars_source(page_html, items, sweeps, since, until, today):
    cands = []
    if not page_html:
        cands.append(_cand('(تعذّر جلب صفحة تعاميم هيئة السوق)', '', 'gap', url=CMA_CIRC, reason='أعد المحاولة'))
    checked_files = (sweeps.get('cma_pdf_dates') or {}).get('checked_files') or {}
    for it in src.parse_cma_circulars(page_html)[:15]:
        fname, title, url = it['fname'], it['title'], it['url']
        tnums = re.findall(r'\b(26\d{5})\b', title)
        aid = archived_by_paths(items, title, paths=[fname], extra_nums=tnums)
        if aid:
            cands.append(_cand(title or fname, '', 'archived', ref=aid, url=url))
        elif fname in checked_files:
            cands.append(_cand(title or fname, '', 'excluded', reason=checked_files[fname], url=url))
        else:
            cands.append(_cand(title or fname, '', 'gap', url=url,
                               reason=f'لم يُحدَّد تاريخ {fname} — حوّل الصفحة الأولى إلى PNG واقرأ التاريخ ثم سجّله في sweep_log.json (cma_pdf_dates.checked_files)'))
    return _source('cma_circulars', 'هيئة السوق المالية — أحدث 15 تعميمًا (CircularNNN.pdf)', CMA_CIRC, today, cands,
                   'لا تعرض الصفحة تواريخ؛ يُطابق المُدرج ويُقرأ تاريخ البقية بصريًا ويسجَّل في sweep_log.')


def _cma_card_source(sid, label, url, page_html, parser, kind, items, since, until, today):
    cands = []
    if not page_html:
        cands.append(_cand('(تعذّر جلب الصفحة)', '', 'gap', url=url, reason='أعد المحاولة'))
    for it in parser(page_html):
        if not (since <= it['iso'] <= until):
            continue
        title, iso, path = it['title'], it['iso'], it.get('path')
        full = it.get('url') or None
        aid = archived_by_paths(items, title, paths=[path, full])
        if aid:
            cands.append(_cand(title, iso, 'archived', ref=aid, url=full))
        elif is_circularish(title, kind):
            cands.append(_cand(title, iso, 'gap', url=full, reason='بطاقة تعميم/تهيب داخل النافذة غير مُدرجة'))
        else:
            reason = classify_non_circular(title)
            if reason:
                cands.append(_cand(title, iso, 'excluded', reason=reason, url=full))
            else:
                cands.append(_cand(title, iso, 'gap', url=full, reason='بطاقة غير مصنفة — راجعها يدويًا'))
    return _source(sid, label, url, today, cands,
                   'كل بطاقات النافذة تُصنَّف: تعمم/تعميم/تهيب/تعتمد الأحكام التنظيمية → يجب أن تكون مُدرجة، وغيرها يُستبعد بسبب معروف.')


def _bawadir_source(repo, items, since, until, today):
    bwp = repo / '_data/bawadir_window.json'
    if not bwp.exists():
        return None
    bw = load_json(bwp, {})
    if bw.get('disabled') is True:
        # Disabled tombstone (ToS compliance): aggregator halted — no ledger source, no published data.
        return None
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
                        aid = it['id']
                        break
                if aid:
                    cands.append(_cand(x['title'], x.get('date', ''), 'archived', ref=aid, url=x.get('url')))
                else:
                    cands.append(_cand(x['title'], x.get('date', ''), 'gap', url=x.get('source') or x.get('url'),
                                       reason='بيان تعميم في بوادر غير مُدرج — تحقق من المصدر الرسمي وأدرجه'))
            elif k in ('guide', 'regulation'):
                cands.append(_cand(x['title'][:160], x.get('date', ''), 'excluded',
                                   reason=('دليل/ضوابط — ليس تعميمًا' if k == 'guide' else 'نظام/لائحة/قرار — ليس تعميمًا'),
                                   url=x.get('url')))
            else:
                other += 1
        if other:
            cands.append(_cand(f'أخبار وتراخيص ومخالفات أخرى — {other} بندًا (بوادر)', '', 'excluded',
                               reason='Press releases / licensing / violations — ليست تعاميم', url='https://bawadir.io/en/regulators'))
    else:
        cands.append(_cand('(لقطة بوادر لا تطابق النافذة الحالية)', '', 'gap',
                           reason='أعد تشغيل bawadir_probe.py لهذه النافذة'))
    return _source('bawadir', 'مجمّع بوادر — 78 جهة (لقطة النافذة)', 'https://bawadir.io/en/regulators', today, cands,
                   'يُستخدم كمقارنة عبر الجهات فقط؛ الأولوية دائمًا للمصدر الرسمي.')


def _mt_source(page, parse_fn, items, since, until, today):
    label = 'وزارة السياحة — صفحة الأطر التنظيمية (تعاميم)'
    url = 'https://mt.gov.sa/ar/guidelines-and-regulations'
    if 'class="doc"' not in page:
        return _fail_source('mt', label, url, '(تعذّر جلب صفحة السياحة أو تغيّرت بنيتها)', today)
    cands = []
    for x in parse_fn(page):
        if not ('تعاميم' in x.get('category', '') or 'تعميم' in x.get('category', '')):
            continue
        if not (x['date'] and since <= x['date'] <= until):
            continue
        fn = x['url'].rsplit('/', 1)[-1]
        aid = archived_by_paths(items, x['title'], paths=[x['url'], fn], keys=('source', 'note', 'html'))
        if aid:
            cands.append(_cand(x['title'], x['date'], 'archived', ref=aid, url=x['url']))
        else:
            cands.append(_cand(x['title'], x['date'], 'gap', url=x['url'],
                               reason='تعميم سياحة في صفحتها الرسمية غير مُدرج'))
    return _source('mt', label, url, today, cands,
                   'حصد مباشر عبر harvest_mt.py (ترويسات متصفح كاملة).')


def _mawani_source(rows, items, since, until, today):
    label = 'الهيئة العامة للموانئ — واجهة Strapi /api/circulars'
    url = 'https://mawani.gov.sa/regulations/circulars'
    cands = []
    for x in rows:
        if not (x['date'] and since <= x['date'] <= until):
            continue
        nums = [x['num']] if x['num'] else []
        pdf_fn = x['pdf'].rsplit('/', 1)[-1] if x.get('pdf') else ''
        aid = archived_by_paths(items, x['title'], paths=[pdf_fn] if pdf_fn else [], extra_nums=nums)
        title = f"تعميم {x['num']} — {x['title']}"
        if aid:
            cands.append(_cand(title, x['date'], 'archived', ref=aid, url=x['pdf']))
        else:
            cands.append(_cand(title, x['date'], 'gap', url=x['pdf'],
                               reason='تعميم موانئ في الواجهة الرسمية غير مُدرج'))
    return _source('mawani', label, url, today, cands, 'حصد مباشر عبر harvest_mawani.py.')


def _socpa_source(page_html, items, since, until, today):
    label = 'الهيئة السعودية للمراجعين والمحاسبين — تعاميم لمكاتب المحاسبة'
    if not page_html:
        return _fail_source('socpa', label, src.SOCPA_URL, '(تعذّر جلب جدول تعاميم SOCPA)', today)
    cands = []
    for it in src.parse_socpa(page_html):
        if not (since <= it['iso'] <= until):
            continue
        href = it['href']
        guid = href.split('guid=')[-1] if href else ''
        aid = archived_by_paths(items, it['title'], paths=[href, guid])
        if aid:
            cands.append(_cand(it['title'][:150], it['iso'], 'archived', ref=aid, url=href))
        else:
            cands.append(_cand(it['title'][:150], it['iso'], 'gap', url=href,
                               reason=f"تعميم SOCPA ({it['hijri']}هـ) غير مُدرج — نزّل الملف وأضفه"))
    return _source('socpa', label, src.SOCPA_URL, today, cands, 'حصد مباشر للجدول الرسمي مع تحويل التاريخ الهجري.')


def _uqn_source(repo, ids, since, until, today):
    reg = load_json(repo / '_data/uqn_issues.json', []) or []
    regd = {x['date']: x for x in reg}
    cands = []
    for fd in fridays(since, until):
        if fd not in regd:
            cands.append(_cand(f'عدد الجمعة {fd}', fd, 'gap', url=f'https://portal.uqn.gov.sa/digital?date={fd}',
                               reason='العدد غير مُراجع — نزّله وافحص صفحاته بصريًا وسجّله في _data/uqn_issues.json'))
            continue
        x = regd[fd]
        bad = [i for i in x.get('found', []) if i not in ids]
        if bad:
            cands.append(_cand(f"عدد {x.get('issue')}", fd, 'gap', reason=f"معرّفات مفقودة من الأرشيف: {bad}"))
        else:
            fnd = x.get('found', [])
            if fnd:
                for iid in fnd:
                    cands.append(_cand(f"عدد {x.get('issue')} — {iid}", fd, 'archived', ref=iid))
            else:
                cands.append(_cand(f"عدد {x.get('issue')} — لا تعاميم", fd, 'excluded',
                                   reason='روجعت بصريًا ولم يُعثر على تعميم'))
    return _source('uqn', 'جريدة أم القرى — أعداد النافذة (كل يوم جمعة)', 'https://portal.uqn.gov.sa/', today, cands,
                   'كل جمعة إما أن تنتج سندًا مُدرجًا أو تُسجّل «لا تعاميم» في uqn_issues.json.')


def _manual_sources(sweeps, auths, ins_state, ids, collected, today):
    def authority_for_sweep_key(sid):
        for au in auths:
            if au.get('sweep_key') == sid or au.get('id') == sid:
                return au
        return None

    entries = []
    for sid in MANUAL_SOURCES:
        e = sweeps.get(sid) or {}
        au = authority_for_sweep_key(sid)
        ins = ins_state.get(au['id']) if au else None
        ins_ok = bool(ins and inspection_fresh(ins, collected))
        e_fresh = bool(e and e.get('checked', '') >= collected)
        cands = []
        label = e.get('label') or (au.get('name') if au else sid)
        urls = e.get('urls') or ([au.get('listing')] if au and au.get('listing') else ([e.get('url')] if e.get('url') else []))
        url_txt = ', '.join(x for x in urls if x) or 'queries'
        notes = e.get('notes', '')
        checked = e.get('checked', '')
        valid = e_fresh or (sid != 'web_search' and ins_ok)
        if not e and not valid:
            cands.append(_cand(f'({sid}) لم يُسجَّل', collected, 'gap',
                               reason='أضف سجل الفحص في _data/sweep_log.json أو شغّل فحص المواقع الآلي'))
        elif e and not e_fresh and not valid:
            cands.append(_cand('فحص قديم', e.get('checked', ''), 'gap',
                               reason=f"الفحص بتاريخ {e.get('checked')} أقدم من تاريخ الجمع {collected} — أعد الفحص وحدّث sweep_log أو شغّل inspect_websites.py"))
        if ins_ok and not e_fresh:
            checked = ins.get('date') or checked
            notes = ((notes + ' — ') if notes else '') + f"فحص آلي ناجح لموقع الجهة بتاريخ {ins.get('date')} (HTTP {ins.get('http_status')})."
        for iid in e.get('found', []):
            if iid in ids:
                cands.append(_cand(iid, '', 'archived', ref=iid))
            else:
                cands.append(_cand(iid, '', 'gap', reason='معرّف في sweep_log غير موجود في الأرشيف'))
        entries.append(_source(sid, label, url_txt, checked, cands, notes))
    return entries


def _manual_authority_entries(auths, sweeps, ins_state, ids, collected, today):
    swept = sweeps.get('authorities') or {}
    entries = []
    for au in auths:
        if au.get('method') != 'manual' or au.get('ledger') is False:
            continue
        aid = au['id']
        e = swept.get(aid)
        ins = ins_state.get(aid)
        e_fresh = bool(e and e.get('checked', '') >= collected)
        ins_ok = bool(ins and inspection_fresh(ins, collected))
        label = f"فحص يدوي — {au.get('name', aid)}"
        cands = []
        found = (e or {}).get('found') or []
        for iid in found:
            if iid in ids:
                cands.append(_cand(iid, '', 'archived', ref=iid))
            else:
                cands.append(_cand(iid, '', 'gap', reason='معرّف في sweep_log.authorities غير موجود في الأرشيف'))
        checked = (e or {}).get('checked', '')
        notes = (e or {}).get('notes', '')
        if not e and not ins_ok:
            err = f" — آخر فحص آلي: {ins.get('error')}" if ins and ins.get('error') else ''
            cands.insert(0, _cand(f"({au.get('name')}) لم يُفحص", collected, 'gap', url=au.get('listing'),
                                  reason=f'أضف سجل الفحص في _data/sweep_log.json → authorities.{aid} أو أصلح الفحص الآلي{err}'))
        elif not (e_fresh or ins_ok):
            err = f" — آخر فحص آلي: {ins.get('error')}" if ins and ins.get('error') else ''
            cands.insert(0, _cand('فحص قديم', (e or {}).get('checked', ''), 'gap', url=au.get('listing'),
                                  reason=f"الفحص أقدم من تاريخ الجمع {collected} — أعد الفحص أو شغّل inspect_websites.py{err}"))
        elif not found:
            if e_fresh:
                cands.append(_cand('لا تعاميم داخل النافذة', '', 'excluded',
                                   reason=(e or {}).get('notes', 'فُحص: لا جديد')))
            else:
                checked = ins.get('date') or checked
                auto_note = (f"فحص آلي ناجح للصفحة الرسمية بتاريخ {ins.get('date')} "
                             f"(HTTP {ins.get('http_status')}، {len(ins.get('pages') or [])} صفحة) — لا مرشحين جدد.")
                cands.append(_cand('لا تعاميم داخل النافذة', '', 'excluded',
                                   reason=(notes + ' — ' + auto_note) if notes else auto_note))
        if ins_ok and not e_fresh:
            checked = ins.get('date') or checked
            auto_note = f"فحص آلي ناجح بتاريخ {ins.get('date')}."
            notes = ((notes + ' — ') if notes else '') + auto_note
        entries.append(_source(f'auth:{aid}', label, au.get('listing', ''), checked, cands, notes))
    return entries


def _summary(sources, orphans, items):
    return dict(
        sources=len(sources),
        candidates=sum(s['counts']['candidates'] for s in sources),
        archived=sum(s['counts']['archived'] for s in sources),
        excluded=sum(s['counts']['excluded'] for s in sources),
        gaps=sum(s['counts']['gaps'] for s in sources),
        orphans=len(orphans),
        archived_items=len(items),
    )


def _render_markdown(win, today, items, sources, summary, orphans):
    since, until, collected = win['since'], win['until'], win['collected']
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
             'أو فحص مواقع الجهات تُسجَّل في `_data/sweep_log.json` أو تُثبت آليًا عبر `inspect_websites.py` '
             '(الحالة في `_data/inspection_state.json` والتقرير في `docs/WEBSITE_INSPECTIONS.md`).', '',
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
              '- فحص مواقع الجهات: `inspect_websites.py` يزور الصفحة الرسمية المدرجة لكل جهة (وصفحات داخلية ذات صلة) ويقارن روابط التعاميم بخط أساس؛',
              '  الفحص الناجح بلا مرشحين جدد يثبت أن الصفحة لم يتغيّر فيها مرشح تعميم منذ خط الأساس. المواقع الفاشلة (DNS/HTTP/JS) تحتاج فحصًا يدويًا في `sweep_log`.',
              '- ما لا يثبته: جهة تنشر تعاميمها دون فهرس قابل للحصر الآلي ولم تُذكر في `authorities.json` أو لم تُفحص بصريًا (مثل البحث العربي على الويب — سجل يدوي).',
              '- فهرس آربيتر آخر تحديث له 2026-11-18؛ ما بعده يُغطّى من صفحات الجهات مباشرةً (CMA/SFDA/SAMA) ومن أعداد أم القرى.']
    return '\n'.join(lines) + '\n'


def run(repo: str | Path, cache: str | Path | None = None, no_network: bool = False,
        write: bool = True, quiet: bool = False) -> dict:
    """Build the coverage ledger and (optionally) write its three output files."""
    repo = Path(repo)

    def warn(*args) -> None:
        print(*args, file=sys.stderr if quiet else sys.stdout)

    if cache is not None:
        cm.CACHE_DIR = Path(cache) / 'http'
    win = load_json(repo / '_data/window.json', {})
    since, until, collected = win['since'], win['until'], win['collected']
    items = load_json(repo / '_data/circulars.json', [])
    ids = {i['id'] for i in items}
    today = datetime.date.today().isoformat()
    sweeps = load_json(repo / '_data/sweep_log.json', {}) or {}
    ins_state = (load_json(repo / '_data/inspection_state.json', {}) or {}).get('authorities') or {}
    auths = load_json(repo / '_data/authorities.json', []) or []
    sources = [_arbiter_source(Path(cache) if cache is not None else Path('/tmp/t3meem-harvest'),
                               since, until, today, ids)]

    if not no_network:
        # SAMA — compliance-blocked (blocklist + robots Disallow: /): no fetch attempted;
        # manual sweep only, link-only metadata with the official source link.
        sources.append(_source('sama', 'البنك المركزي السعودي — تعاميم البنك المركزي (موقوف امتثالًا)', SAMA_URL, today, [],
                               'robots.txt (Disallow: / لوكيلنا) وشروط الاستخدام تمنعان الجلب الآلي؛ '
                               'الفحص يدوي عبر _data/sweep_log.json مع رابط المصدر الرسمي فقط دون إعادة استضافة.'))
        sources.append(_sfda_source(fetch(SFDA_URL), items, since, until, today))
        sources.append(_cma_circulars_source(fetch(CMA_CIRC), items, sweeps, since, until, today))
        sources.append(_cma_card_source('cma_pr', 'هيئة السوق المالية — البيانات الصحفية (PR)',
                                        CMA_PR, fetch(CMA_PR), src.parse_cma_pr, 'PR', items, since, until, today))
        sources.append(_cma_card_source('cma_news', 'هيئة السوق المالية — الأخبار (NEWS)',
                                        CMA_NEWS, fetch(CMA_NEWS), src.parse_cma_news, 'NEWS', items, since, until, today))

    bw = _bawadir_source(repo, items, since, until, today)
    if bw is not None:
        sources.append(bw)

    if not no_network:
        try:
            import harvest_mt as hm
            page = hm.fetch_mt()
            sources.append(_mt_source(page, hm.parse, items, since, until, today))
        except Exception as e:
            warn('[WARN] MT ledger check failed:', e)
            sources.append(_fail_source('mt', 'وزارة السياحة — صفحة الأطر التنظيمية (تعاميم)',
                                        'https://mt.gov.sa/ar/guidelines-and-regulations',
                                        f'(فشل فحص السياحة: {e})', today))
        try:
            import harvest_mawani as hw
            sources.append(_mawani_source(hw.collect(since, until), items, since, until, today))
        except Exception as e:
            warn('[WARN] Mawani ledger check failed:', e)
            sources.append(_fail_source('mawani', 'الهيئة العامة للموانئ — واجهة Strapi /api/circulars',
                                        'https://mawani.gov.sa/regulations/circulars',
                                        f'(فشل فحص واجهة الموانئ: {e})', today))
        try:
            sources.append(_socpa_source(fetch(src.SOCPA_URL), items, since, until, today))
        except Exception as e:
            warn('[WARN] SOCPA ledger check failed:', e)
            sources.append(_fail_source('socpa', 'الهيئة السعودية للمراجعين والمحاسبين — تعاميم لمكاتب المحاسبة',
                                        src.SOCPA_URL, f'(فشل فحص SOCPA: {e})', today))

    sources.append(_uqn_source(repo, ids, since, until, today))
    sources.extend(_manual_sources(sweeps, auths, ins_state, ids, collected, today))
    sources.extend(_manual_authority_entries(auths, sweeps, ins_state, ids, collected, today))

    seen_refs = {c['ref'] for s in sources for c in s['candidates']
                 if c['disposition'] == 'archived' and c.get('ref')}
    orphans = sorted(ids - seen_refs)
    if orphans:
        sources.append(_source(
            'orphans', 'سندات في الأرشيف لا يغطيها أي مصدر في السجل', '', today,
            [_cand(iid, '', 'gap', reason='سند بلا مصدر مُثبت — أضف المصدر/السجل المناسب') for iid in orphans]))

    summary = _summary(sources, orphans, items)
    ledger = dict(generated=today, window=win, summary=summary, sources=sources)
    summary_out = dict(generated=today, window=win, summary=summary,
                       sources={s['id']: s['counts'] for s in sources})
    markdown = _render_markdown(win, today, items, sources, summary, orphans)
    if write:
        save_json(repo / '_data/coverage.json', ledger)
        save_json(repo / '_data/coverage_summary.json', summary_out)
        (repo / 'docs').mkdir(parents=True, exist_ok=True)
        (repo / 'docs/COVERAGE.md').write_text(markdown, encoding='utf-8')
    return dict(ledger=ledger, summary_out=summary_out, markdown=markdown,
                summary=summary, sources=sources, orphans=orphans)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default=REPO_DEFAULT)
    ap.add_argument('--cache', default='/tmp/t3meem-harvest')
    ap.add_argument('--no-network', action='store_true')
    ap.add_argument('--no-write', action='store_true')
    ap.add_argument('--json', action='store_true', help='print the summary as JSON only')
    a = ap.parse_args()
    res = run(a.repo, cache=a.cache, no_network=a.no_network, write=not a.no_write, quiet=a.json)
    summary_out, sources, summary = res['summary_out'], res['sources'], res['summary']
    gaps = summary['gaps']
    if a.json:
        print(json.dumps(summary_out, ensure_ascii=False, indent=1))
    else:
        win = res['ledger']['window']
        print(f"=== t3meem coverage ledger | window {win['since']} .. {win['until']} | archived {summary['archived_items']} ===")
        for s in sources:
            c = s['counts']
            flag = 'OK ' if c['gaps'] == 0 else 'GAP'
            print(f"[{flag}] {s['id']:14} candidates={c['candidates']:2} archived={c['archived']:2} excluded={c['excluded']:2} gaps={c['gaps']}")
            for cc in s['candidates']:
                if cc['disposition'] == 'gap':
                    print(f"        GAP: {cc['title'][:80]} | {cc.get('url') or ''} | {cc.get('reason') or ''}")
        print(f"RESULT: candidates={summary['candidates']} archived={summary['archived']} excluded={summary['excluded']} gaps={summary['gaps']} orphans={summary['orphans']}")
        if gaps:
            print('NOT CLEAN — resolve the GAP lines above, then rerun rebuild.py + coverage_audit.py')
        else:
            print('CLEAN — every in-window candidate on every listed source has a disposition. See docs/COVERAGE.md')
    sys.exit(1 if gaps else 0)


if __name__ == '__main__':
    main()
