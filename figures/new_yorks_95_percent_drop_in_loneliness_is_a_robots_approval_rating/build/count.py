#!/usr/bin/env python3
"""The 95% and the ratings behind it: writes tables/ from sources/, adds up the bars and tests the numbers of the page.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when one digit has changed
Python 3, standard library only."""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
PAS = {r['key']: r for r in tsv('passages')}; RAT = tsv('ratings'); BARS = ('very_helpful', 'helpful', 'not_helpful')
def words(k): return PAS[k]['exact_words'].replace('\u2019', "'")
def text(rows): return '\n'.join('\t'.join(map(str, r)) for r in rows) + '\n'
def tables():
    a = [['question_in_the_chart', 'very_helpful_percent', 'helpful_percent', 'not_helpful_percent', 'helpful_or_very_helpful_percent', 'printed_over_the_bars', 'all_three']]
    a += [[r['question_in_the_chart'], *(r[b] for b in BARS), int(r['very_helpful']) + int(r['helpful']), r['printed_over_the_bars'], sum(int(r[b]) for b in BARS)] for r in RAT]
    b = [['date', 'who', 'percent', 'said_of', 'exact_words', 'place', 'address']] + [[r[k] for k in ('date', 'who', 'percent', 'said_of', 'exact_words', 'place', 'address')] for r in PAS.values()]
    return {'1_ratings_in_the_2023_report.tsv': text(a), '2_what_each_percent_was_said_of.tsv': text(b)}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok(n, f.read() == t, True)
    ok('bars', [[int(r[b]) for b in BARS] for r in RAT], [[59, 37, 4], [76, 19, 5]])
    for r in RAT:
        ok(r['question_in_the_chart'] + ': sum is the printed number', int(r['very_helpful']) + int(r['helpful']), int(r['printed_over_the_bars']))
        ok(r['question_in_the_chart'] + ': all three', sum(int(r[b]) for b in BARS), 100)
    for k, p in (('headline', 95), ('caption', 95), ('year_two', 93), ('year_three', 94), ('extension', 94), ('website', 95)):
        ok(f'{k}: percent', int(PAS[k]['percent']), p); ok(f'{k}: percent stands in the words', f'{p}%' in words(k), True)
    ok('the next report names the 93%', words('year_three').endswith('result of 93%.'), True)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    for r in RAT: ok('row in README', '| {} | {}% | {}% | {}% | {}% |'.format(r['question_in_the_chart'], *(r[b] for b in BARS), r['printed_over_the_bars']) in page, True)
    for k in PAS: ok(f'{k}: words in README', f'| {PAS[k]["percent"]}% | {PAS[k]["said_of"]} | "{words(k)}" |' in page, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' not in sys.argv[1:]:
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check())
