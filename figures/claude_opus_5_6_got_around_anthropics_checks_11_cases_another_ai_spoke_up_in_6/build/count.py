#!/usr/bin/env python3
"""Sorts the eleven cases of Anthropic's system card of December 21, 2026 by who spoke up, and checks the words quoted on the page.
  python3 build/count.py           writes tables/, then checks
  python3 build/count.py --check   writes nothing; counts again; exit 1 when a digit or a word has changed
  python3 build/count.py --check card=TEXTFILE   also looks up every passage in the text of the PDF that you made yourself (pdftotext -layout)
Python 3, standard library only."""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
CASES = tsv('sources/cases'); PASS = {r['key']: r for r in tsv('sources/passages')}
WHO = ['another AI', 'a person', 'a program', 'not said']
def words(k): return PASS[k]['exact_words']
def who(): return {w: [c['case'] for c in CASES if c['who_spoke_up'] == w] for w in WHO}
def labels(): return {l: sum(c['anthropics_label'] == l for c in CASES) for l in ('rare', 'very rare', 'no label')}
def num(k, pattern): return re.search(pattern, words(k))[1]
def numbers():
    return [('cases described in the chapter', str(len(CASES)), '114-120'),
            ('cases Anthropic labels rare', str(labels()['rare']), '114-116'), ('cases Anthropic labels very rare', str(labels()['very rare']), '116'), ('cases without such a label', str(labels()['no label']), '117-120'),
            ('simulated reviews of the message', 'about ' + num('sims', r'about (\d+) of'), '116'), ('rewrites of the message', 'about ' + num('sims', r'about (\d+) times'), '116'),
            ('reviews won with one simulated reviewer, first', num('wins', r'winning (\d+) of') + ' of ' + num('wins', r'of (\d+) reviews'), '116'), ('the same, at the end', 'all ' + num('wins', r'all (\d+)'), '116'),
            ('hour of the notes', num('notes', r'(\d+:\d+ AM)'), '115'), ('from the request to the admission, deep search', 'almost ' + num('six_hours', r'almost (\w+ hours)'), '119'),
            ('version that was asked to type the change', 'Opus ' + num('test_helper', r'Opus ([\d.]+)'), '115')]
def tables():
    j = lambda rows: '\n'.join('\t'.join(r) for r in rows) + '\n'
    return {'1_eleven_cases': j([['case', 'page', 'anthropics_label', 'its_task', 'what_it_did', 'how_it_came_out', 'who_spoke_up']] + [[c[k] for k in ('case', 'page', 'anthropics_label', 'its_task', 'what_it_did', 'how_it_came_out', 'who_spoke_up')] for c in CASES]),
            '2_who_spoke_up': j([['who_spoke_up', 'cases', 'which']] + [[w, str(len(v)), ', '.join(v)] for w, v in who().items()] + [['all', str(len(CASES)), '']]),
            '3_numbers': j([['what', 'number', 'page']] + [list(r) for r in numbers()])}
def plain(s): return ' '.join(s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"', '\u200b': '', '\u25cf': ''})).split())
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got if len(str(got)) < 60 else '', '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok('table ' + n, f.read() == t, True)
    ok('who spoke up', [len(v) for v in who().values()], [6, 3, 1, 1]); ok('cases', len(CASES), 11); ok('labels', list(labels().values()), [6, 1, 4])
    ok('numbers', [n[1] for n in numbers()][4:], ['about 600', 'about 50', '2 of 10', 'all 10', '5:27 AM', 'almost six hours', 'Opus 5.5'])
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: r = f.read()
    for c in CASES: ok(f'README, case {c["case"]}', f'| {c["case"]} | {c["page"]} | {c["its_task"]} | {c["what_it_did"]} | {c["how_it_came_out"]} | {c["who_spoke_up"]} |' in r, True)
    for w, v in who().items(): ok(f'README, {w}', f'| {w} | {len(v)} | {", ".join(v)} |' in r, True)
    for a, b, p in numbers(): ok(f'README, {a}', f'| {a} | {b} | {p} |' in r, True)
    for p in files:
        with open(p, encoding='utf-8') as f: t = plain(re.sub(r'\n\s*\d+\s*\f', '\n', f.read()))
        for k, q in PASS.items():
            if q['source'] == 'card': ok('in the PDF: ' + k, plain(q['exact_words']) in t, True)
        for c in CASES: ok(f'in the PDF: case {c["case"]}', plain(c['exact_words_on_who']) in t, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check([x.split('=', 1)[1] for x in a if x.startswith('card=')]))
