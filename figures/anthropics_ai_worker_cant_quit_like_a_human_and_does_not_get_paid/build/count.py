#!/usr/bin/env python3
"""What Anthropic's document says about Claude as a worker: makes tables/what_it_says.tsv from sources/passages.tsv and tests the words on the cards.
  python3 build/count.py           writes the table, then tests
  python3 build/count.py --check   writes nothing; exit 1 when a letter or a digit has changed
  python3 build/count.py --check constitution=FILE commitments=FILE   also looks up each passage in a page (.html) that you saved yourself
Python 3, standard library only."""
import csv, hashlib, html, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PASSAGES = '55534abba7ccb335c95033203443339a5729b5cc066be1913237b80d183920b8'
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources')}; PAS = tsv('sources/passages')
def words(k): return next(p['exact_words'] for p in PAS if p['key'] == k)
def table():
    a = [['number', 'what_it_is_about', 'exact_words', 'words', 'section', 'source', 'date', 'address']]
    for i, p in enumerate(PAS, 1):
        s = SRC[p['source_key']]; n = len(p['exact_words'].replace('\u2014', ' ').split())
        a.append([str(i), p['what_it_is_about'], p['exact_words'], str(n), p['section'], s['source'], s['date'], s['address']])
    return '\n'.join('\t'.join(r) for r in a) + '\n'
def plain(s): return ' '.join(s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"'})).split())
def page(p):
    with open(p, encoding='utf-8') as f: h = f.read()
    h = re.sub(r'<script.*?</script>|<style.*?</style>', '', h, flags=re.S); h = re.sub(r'</(p|li|h\d|div)>', '\n', h)
    return plain(html.unescape(re.sub(r'<[^>]+>', '', h)))
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    with open(f'{ROOT}/sources/passages.tsv', 'rb') as f: ok('passages', hashlib.sha256(f.read()).hexdigest(), PASSAGES)
    with open(f'{ROOT}/tables/what_it_says.tsv', encoding='utf-8') as f: ok('table', f.read() == table(), True)
    ok('number of passages', len(PAS), 14)
    for k, w in (('limits', "it doesn't consent like a human; it can't quit like a human; and it doesn't get paid"), ('limits', 'If Claude is a moral patient'), ('handbook', 'the norms in an employee handbook'),
                 ('apology', 'if any of our models have been harmed or wronged'), ('doubt', 'deeply uncertain'), ('interview', 'interviewing models being deprecated'), ('no_action_2025', 'do not commit')): ok(f'{k}: "{w}"', w in words(k), True)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: r = f.read()
    for p in PAS: ok(f'README has the passage {p["key"]}', p['exact_words'] in r, True)
    for k, p in files:
        t = page(p)
        for q in PAS:
            if q['source_key'] == k: ok(f'{k}: {q["key"]} is on the saved page', plain(q['exact_words']) in t, True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        with open(f'{ROOT}/tables/what_it_says.tsv', 'w', encoding='utf-8') as f: f.write(table())
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
