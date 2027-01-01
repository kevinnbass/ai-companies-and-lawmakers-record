#!/usr/bin/env python3
"""Five gadget makers' own terms: who else is in it when one person agrees.
  python3 build/count.py                          writes the three tables from sources/, then tests
  python3 build/count.py --check                  writes nothing; exit 1 when one digit or word has changed
  python3 build/count.py --check --papers FOLDER  also looks up every quotation in the pages that you saved yourself as KEY.html (keys: sources.tsv)
Python 3, standard library only."""
import csv, html, os, re, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORDS = {'ten': 10}
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources')}; PAS = tsv('sources/passages'); WHO = tsv('sources/who_is_in_it'); NUM = tsv('sources/numbers')
def words(key, about): return next(p['exact_words'] for p in PAS if p['key'] == key and p['about'] == about)
def table(rows): return '\n'.join('\t'.join(r) for r in rows) + '\n'
def tables():
    a = [['product', 'who_else_is_in_it', 'only_if', 'how_to_stop_it', 'exact_words', 'source', 'address']]
    a += [[w['product'], w['who_else'], w['only_if'], w['how_to_stop_it'], words(w['key'], w['passage']), SRC[w['key']]['what_it_is'], SRC[w['key']]['address']] for w in WHO]
    b = [['what', 'number', 'unit', 'exact_words', 'part_of_the_page', 'source', 'address']]
    b += [[n['what'], n['number'], n['unit'], n['exact_words'], n['part_of_the_page'], SRC[n['key']]['what_it_is'], SRC[n['key']]['address']] for n in NUM]
    c = [['source', 'part_of_the_page', 'about', 'exact_words', 'address']]
    c += [[SRC[p['key']]['what_it_is'], p['part_of_the_page'], p['about'], p['exact_words'], SRC[p['key']]['address']] for p in PAS]
    return {'1_who_else_is_in_it': table(a), '2_numbers': table(b), '3_what_the_terms_say': table(c)}
def plain(s): return ' '.join(s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"', '\u2011': '-', '\xa0': ' '})).split())
def page(b): return plain(html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?is)<(script|style|noscript|svg)\b.*?</\1>', ' ', b.decode('utf-8', 'replace')))))
def check(folder):
    bad = []
    def ok(what, good): print('OK ' if good else 'BAD', what); good or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(f'table {n} is what sources/ gives', f.read() == t)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: readme = f.read()
    for n in NUM:
        m = re.search(r'(\d+|ten)[ -](year|month|day|second)', n['exact_words']); v = WORDS.get(m[1]) or int(m[1])
        ok(f"{n['what']}: {v} {m[2]}s stands in the words", v == int(n['number']) and n['unit'] == m[2] + 's')
        ok('   and in the README', f"| {n['what']} | {n['number']} {n['unit']} |" in readme)
    ok('the numbers of the post: 6 years, 10 seconds, 5 makers', (NUM[0]['number'], NUM[3]['number'], len(WHO)) == ('6', '10', 5))
    for w in WHO: ok(f"README has {w['product']}", f"| {w['product']} | {w['who_else']} | {w['only_if']} |" in readme)
    for r in SRC.values(): ok(f"README has {r['address']}", r['address'] in readme)
    if folder:
        for k in SRC:
            with open(os.path.join(folder, k + '.html'), 'rb') as f: t = page(f.read())
            for q in [p['exact_words'] for p in PAS + NUM if p['key'] == k]: ok(f'{k}: "{q[:60]}..." is on the page', plain(q) in t)
            ok(f'{k}: control, a made-up sentence is not on the page', 'on behalf of your neighbors' not in t)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        os.makedirs(f'{ROOT}/tables', exist_ok=True)
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check(a[a.index('--papers') + 1] if '--papers' in a else None))
