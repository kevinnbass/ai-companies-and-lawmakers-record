#!/usr/bin/env python3
"""What Anthropic's school contract lists, and what two federal laws say about consent and lists.
  python3 build/count.py                          writes the three tables from sources/, then tests
  python3 build/count.py --check                  writes nothing; exit 1 when one digit or word has changed
  python3 build/count.py --check --papers FOLDER  also looks up every passage in pages that you saved yourself as KEY.html, or as KEY.txt for the three PDFs (keys: sources.tsv)
Python 3, standard library only."""
import csv, html, os, re, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources')}; PAS = tsv('sources/passages'); NUM = tsv('sources/numbers'); TWO = tsv('sources/two_lists')
def words(key, about): return next(p['exact_words'] for p in PAS if p['key'] == key and p['about'] == about)
def part(key, about): return next(p['part_of_the_page'] for p in PAS if p['key'] == key and p['about'] == about)
def kinds():
    """the contract's own list, cut at its semicolons"""
    t = words('k12_terms', 'what may come in').split('These categories may include: ')[1].rstrip('.')
    return [re.sub(r'^and ', '', x.strip()) for x in t.split(';')]
def table(rows): return '\n'.join('\t'.join(r) for r in rows) + '\n'
def tables():
    a = [['number', 'kind_of_information', 'part_of_the_page', 'source', 'address']]
    a += [[str(i), k, part('k12_terms', 'what may come in'), SRC['k12_terms']['what_it_is'], SRC['k12_terms']['address']] for i, k in enumerate(kinds(), 1)]
    b = [['law', 'covers', 'must_have', 'leaves_out', 'exact_words', 'source', 'address']]
    b += [[t['law'], t['covers'], t['must_have'], t['leaves_out'], words(t['passage_key'], t['passage']), SRC[t['passage_key']]['what_it_is'], SRC[t['passage_key']]['address']] for t in TWO]
    c = [['source', 'part_of_the_page', 'about', 'exact_words', 'address']]
    c += [[SRC[p['key']]['what_it_is'], p['part_of_the_page'], p['about'], p['exact_words'], SRC[p['key']]['address']] for p in PAS]
    return {'1_what_the_contract_lists': table(a), '2_two_lists_two_laws': table(b), '3_all_passages': table(c)}
def plain(s): return ' '.join(s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"', '\u2011': '-', '\xa0': ' '})).split())
def page(b): return plain(html.unescape(re.sub(r'<[^>]+>', '', re.sub(r'(?i)</?(p|div|li|ul|ol|h\d|br|tr|td|section)\b[^>]*>', ' ', re.sub(r'(?is)<(script|style|noscript|svg)\b.*?</\1>', ' ', b.decode('utf-8', 'replace'))))))
def check(folder):
    bad = []
    def ok(what, good): print('OK ' if good else 'BAD', what); good or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(f'table {n} is what sources/ gives', f.read() == t)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: readme = f.read()
    for n in NUM:
        w = words(n['key'], n['passage'])
        ok(f"{n['what']}: {n['number']} {n['unit']}", len(kinds()) == int(n['number']) if n['unit'] == 'kinds' else re.search(rf"\b{n['number']} (calendar )?{n['unit']}\b", w) is not None)
        ok('   and in the README', f"| {n['what']} | {n['number']} {n['unit']} |" in readme)
    ok('the numbers of the post and the page: 8 kinds, 45 days, 48 hours', [n['number'] for n in NUM] == ['8', '45', '48'])
    ok('free through July 30, 2028', 'July 30, 2028' in words('data_and_terms', 'free') and 'July 30, 2028' in readme)
    ok('the rule on the list was last changed in 2008', words('ferpa', 'last change of the rule on the list').endswith('2008') and '2008' in readme)
    for i, k in enumerate(kinds(), 1): ok(f'README has kind {i}', f'| {i} | {plain(k)} |' in readme)
    for r in SRC.values(): ok(f"README has {r['address']}", r['address'] in readme)
    if folder:
        for k in SRC:
            p = os.path.join(folder, k)
            if os.path.exists(p + '.txt'):
                with open(p + '.txt', encoding='utf-8', errors='replace') as f: t = plain(f.read())
            else:
                with open(p + '.html', 'rb') as f: t = page(f.read())
            for q in [p for p in PAS if p['key'] == k]: ok(f"{k}: \"{q['exact_words'][:60]}...\" is on the page", plain(q['exact_words']) in t)
            ok(f'{k}: control, a made-up sentence is not on the page', 'a school must call every parent by name' not in t)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        os.makedirs(f'{ROOT}/tables', exist_ok=True)
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check(a[a.index('--papers') + 1] if '--papers' in a else None))
