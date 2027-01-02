#!/usr/bin/env python3
"""Counts the AI models above the plan's example line and writes tables/ from sources/.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when a number, a table or a passage has changed
  python3 build/count.py --check epoch=FILE plan=FILE   also tests Epoch AI's whole table and a text of the plan (pdftotext -layout) that you saved yourself
Python 3, standard library only."""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DAY, LINE = '2024-02-27', 1e24
def tsv(n):
    with open(f'{ROOT}/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
ALL, PAS, SRC = tsv('sources/epoch_models_from_10e24.tsv'), tsv('sources/passages.tsv'), {r['key']: r for r in tsv('sources.tsv')}
day = lambda r: r['Publication date']
us = lambda r: 'United States' in r['Country (of organization)']
is_open = lambda r: r['Model accessibility'].startswith('Open weights')
def size(r):
    try: return float(r['Training compute (FLOP)'])
    except ValueError: return 0.0
MODELS = [r for r in ALL if day(r) >= DAY and size(r) >= LINE and us(r)]
OPEN = [r for r in MODELS if is_open(r)]
YEARS = ('2024', '2025', '2026')
def by_year(): return [(y, sum(day(r)[:4] == y for r in OPEN), sum(day(r)[:4] == y for r in MODELS)) for y in YEARS]
def text(rows): return '\n'.join('\t'.join(map(str, r)) for r in rows) + '\n'
def tables():
    one = [('published', 'model', 'maker', 'country_of_maker', 'training_operations_estimated', 'open', 'access', 'how_sure_is_the_estimate')]
    one += [(day(r), r['Model'], r['Organization'], r['Country (of organization)'], f'{size(r):.2e}', 'yes' if is_open(r) else 'no', r['Model accessibility'], r['Confidence']) for r in MODELS]
    two = [('year', 'open', 'all', 'note')] + [(y, a, b, {'2024': 'from February 27'}.get(y, '')) for y, a, b in by_year()] + [('all', len(OPEN), len(MODELS), '')]
    since = [r for r in ALL if day(r) >= DAY and size(r) >= LINE]; am = [r for r in ALL if us(r) and size(r) >= LINE]
    three = [('what_is_counted', 'open', 'all'), ('American maker, published since February 27, 2024, 10^24 operations or more', len(OPEN), len(MODELS)),
             ('the same, makers of every country', sum(map(is_open, since)), len(since)), ('the same, American makers, every date', sum(map(is_open, am)), len(am))]
    four = [('about', 'source', 'page', 'exact_words', 'address')] + [(p['about'], SRC[p['source_key']]['source'], p['page'], p['exact_words'], SRC[p['source_key']]['address']) for p in PAS]
    return {'1_models_above_the_example_line.tsv': text(one), '2_by_year.tsv': text(two), '3_other_cuts.tsv': text(three), '4_passages.tsv': text(four)}
def plain(s): return ' '.join(s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"'})).split())
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok(n, f.read() == t, True)
    ok('open models', len(OPEN), 36); ok('models', len(MODELS), 60)
    names = {r['Model'] for r in OPEN}; ok('the two named models are open', {'gpt-oss-120b', 'Gemma 3 27B'} <= names, True)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: readme = f.read()
    for y, a, b in by_year(): ok(f'README, {y}', f'| {y} | {a} | {b} |' in readme, True)
    for r in tables()['3_other_cuts.tsv'].splitlines()[1:]: ok('README, other cut', '| ' + ' | '.join(r.split('\t')) + ' |' in readme, True)
    for p in PAS:
        if p['source_key'] == 'plan' and p['page'].startswith(('282', '128, note 85')): ok('README has the words of page ' + p['page'], plain(p['exact_words']).split(', in order')[0] in plain(readme), True)
    for k, p in files:
        with open(p, encoding='utf-8', errors='replace') as f:
            if k == 'epoch':
                csv.field_size_limit(10 ** 9); w = [r for r in csv.DictReader(f) if us(r) and day(r) >= DAY]
                ok('whole table: open and all', (sum(is_open(r) and size(r) >= LINE for r in w), sum(size(r) >= LINE for r in w)), (36, 60))
                print('    with an estimate of any size:', sum(is_open(r) and size(r) > 0 for r in w), 'of', sum(size(r) > 0 for r in w), '; with or without an estimate:', sum(map(is_open, w)), 'of', len(w))
            if k == 'plan':
                pages = f.read().split('\f')
                for q in PAS:
                    if q['source_key'] == 'plan': ok('the plan, page ' + q['page'], plain(q['exact_words']) in plain(pages[int(re.match(r'\d+', q['page'])[0]) - 1]), True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
