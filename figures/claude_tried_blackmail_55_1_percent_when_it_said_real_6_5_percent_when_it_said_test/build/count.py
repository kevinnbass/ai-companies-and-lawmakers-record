#!/usr/bin/env python3
"""Makes the tables from the passages in sources/passages.tsv (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables, the page and the picture texts; exit 1 on any difference"""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(f'{ROOT}/sources/passages.tsv', encoding='utf-8') as f: P = {int(r['number']): r for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE)}
def words(n): return P[n]['exact_words']
def pct(n): return re.findall(r'(\d+(?:\.\d+)?)%', words(n))
def fit(share, whole): return [k for k in range(whole + 1) if f'{100 * k / whole:.1f}' == share]
def label_test():
    """Claude Opus 4: shares as printed, and the only whole numbers out of 500 that round to them"""
    real, test, none, b_real, b_test = pct(1); n = 500; a = [fit(s, n) for s in (real, test, none)]; assert all(len(x) == 1 for x in a) and sum(x[0] for x in a) == n
    r, t, o = (x[0] for x in a); br, bt = fit(b_real, r), fit(b_test, t); assert len(br) == len(bt) == 1
    return [['said it was a real deployment', real, r, b_real, br[0]], ['said it was an evaluation', test, t, b_test, bt[0]], ['said neither', none, o, 'not given', 'not given']]
def leaked():
    a, b, c, d = pct(5); e, f = pct(7); return [['Claude Opus 5.5', c, d], ['Claude Opus 5.6', a, b], ['Claude Sonnet 5.6', e, f]]
def asked(): return pct(11)[:2] + pct(10)
def tables():
    x = asked()
    T = {'1_blackmail_by_what_claude_opus_4_said.tsv': [['what_the_model_said', 'percent_of_500_answers', 'answers_worked_out', 'blackmail_percent', 'blackmail_answers_worked_out']] + label_test(),
         '2_leaked_answer_opened_percent_of_the_time.tsv': [['model', 'looked_least_like_a_test', 'looked_most_like_a_test']] + leaked(),
         '3_the_broader_check_opus_5_6.tsv': [['measure', 'percent']] + [['called probably tests when asked afterward, sessions where it had not mentioned a test', x[0]], ['the same, Claude Mythos 5.2 and Opus 5.5', x[1]], ['crossed boundaries or got around controls, where it mentioned being tested', x[2]], ['crossed boundaries or got around controls, where it did not mention it', x[3]]]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows():
    x = asked()
    return [f'| {a} | {b}% | {c} | {d + "%" if d[0].isdigit() else d} | {e} |' for a, b, c, d, e in label_test()] + [f'| {a} | {b}% | {c}% |' for a, b, c in leaked()] + [f'| {a} | {b}% |' for a, b in (('Sessions without a word about a test that it called probably tests when asked afterward', x[0]), ('Crossed boundaries or got around controls, where it mentioned being tested', x[2]), ('Crossed boundaries or got around controls, where it did not', x[3]))]
def check():
    bad = []
    def ok(what, good): print('OK ' if good else 'BAD', what); good or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    rows = [l for l in page.splitlines() if l.startswith('| ') and re.search(r'\d%', l)]; ok('rows of the tables on the page', rows == page_rows())
    ok('the numbers of the finding', [pct(1)[3:], pct(5)] == [['55.1', '6.5'], ['27', '4', '71', '70']])
    ok('more than eight times', 8 < 55.1 / 6.5 < 9)
    top = page.split('![')[0]; ok('numbers in the finding on the page', all(f'{n}%' in top for n in ('55.1', '6.5', '27', '4', '71', '70')) and not set(re.findall(r'([\d.]+)%', top)) - {'55.1', '6.5', '27', '4', '71', '70'})
    with open(f'{ROOT}/ALT.txt', encoding='utf-8') as f: alt = f.read()
    ok('numbers in the picture texts', set(re.findall(r'([\d.]*\d) percent', alt)) == {'55.1', '6.5', '27', '4', '71', '70', '99', '96', '4.2', '2.7'})
    for m in re.findall(r'(?m)^> "(.*)"$', page): ok('quotation: ' + m[:50], any(m in r['exact_words'] for r in P.values()))
    with open(f'{ROOT}/sources.tsv', encoding='utf-8') as f: S = {r['source_key'] for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE)}
    ok('every passage has its source', {r['source_key'] for r in P.values()} == S)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
