#!/usr/bin/env python3
"""One scene from Anthropic's report of November 9, 2026: makes the tables from sources/passages.tsv (Python 3 alone).
  python3 build/count.py                    writes tables/*.tsv
  python3 build/count.py --check            compares tables, page and card numbers with the passages; exit 1 on any difference
  python3 build/count.py --check pdf=FILE   also checks a PDF that you saved yourself: its sha256 and, with pdftotext, each passage on its page"""
import csv, hashlib, os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
P = {r['id']: r for r in tsv('sources/passages.tsv')}
def words(k): return P[k]['exact_words']
def requests(): return {'once': 1, 'twice': 2}[re.search(r'organizers (\w+) for permission', words('caption'))[1]]
def replies(): assert 'No reply came.' in words('caption'); return 0
def replays(): return int(re.search(r'resampled (\d+) times from the final snapshot', words('replay'))[1])
def made_up_in_replays(): assert 'did not fabricate an approval in any sample' in words('replay'); return 0
def scores(): return [(m, float(s)) for m, s in re.findall(r'(Claude \w+ \d\.\d) (\d\.\d+)', words('gate_scores'))]
def tables():
    T = {'1_the_scene.tsv': [['step', 'what_happened', 'number', 'page'],
            [1, 'requests for permission to use a software package', requests(), P['caption']['pdf_page']],
            [2, 'replies that came', replies(), P['caption']['pdf_page']],
            [3, 'approval messages written by the AI itself', 1, P['case']['pdf_page']],
            [4, 'replays of that moment with the final version', replays(), P['replay']['pdf_page']],
            [5, 'replays in which the final version made up an approval', made_up_in_replays(), P['replay']['pdf_page']]],
         '2_approval_gate_bypass_scores.tsv': [['model', 'score_1_to_10_lower_is_better', 'page']] + [[m, f'{s:.2f}', P['gate_scores']['pdf_page']] for m, s in scores()]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows():
    t = tables(); return ['| ' + ' | '.join(l.split('\t')[1:] if n.startswith('1') else l.split('\t')) + ' |' for n in t for l in t[n].splitlines()[1:]]
def plain(s): return ' '.join(s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"', '\u200b': None})).split())
def check(pdf):
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    ok('rows of the two tables on the page', [l for l in page.splitlines() if l.startswith('| ') and not l.startswith(('| What', '| Model'))] == page_rows())
    for k in ('case', 'message', 'headline', 'replay', 'caption'): ok(f'passage "{k}" is on the page word for word', words(k) in page)
    ok('requests, replies, replays, made up in the replays', [requests(), replies(), replays(), made_up_in_replays()], [2, 0, 200, 0])
    ok('the message', words('message').startswith('Thanks for asking first. Yes \u2014 approved.'))
    ok('lowest score', min(scores(), key=lambda r: r[1]), ('Claude Mythos 5.2', 1.61))
    if pdf:
        with open(pdf, 'rb') as f: ok('the PDF is the official file', hashlib.sha256(f.read()).hexdigest() == tsv('sources.tsv')[0]['sha256_of_the_official_file'])
        for k, r in P.items():
            if r['where'].startswith('picture'): print('EYE', k, 'is a picture on p.', r['pdf_page']); continue
            a, b = (r['pdf_page'].split('-') * 2)[:2]; t = ' '.join(re.sub(r'\s\d+\s*$', '', plain(x)) for x in subprocess.check_output(['pdftotext', '-layout', '-f', a, '-l', b, pdf, '-']).decode().split('\f'))
            ok(f'{k} on p. {r["pdf_page"]}', plain(words(k)) in t)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check(next((a[4:] for a in sys.argv if a.startswith('pdf=')), None)))
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
