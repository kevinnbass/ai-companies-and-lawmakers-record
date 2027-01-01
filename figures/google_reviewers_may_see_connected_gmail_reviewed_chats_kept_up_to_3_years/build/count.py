#!/usr/bin/env python3
"""What Google's help pages say: makes the tables from sources/passages.tsv and tests the numbers and the quoted words.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when one digit or one quoted word has changed
  python3 build/count.py --check personal=FILE feedback=FILE setup=FILE history=FILE hub=FILE
                                   also looks up each passage in a page of Google's that you saved yourself
Python 3, standard library only."""
import csv, hashlib, os, re, sys
from html.parser import HTMLParser
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
SRC = {r['key']: r for r in tsv('sources')}; PAS = tsv('sources/passages')
def words(n): return next(p['exact_words'] for p in PAS if p['order'] == str(n))
# passage, pattern, what the number is, what it is not
NUM = [(12, r'Be (\d+ or over)', 'Age for connecting Gmail to Gemini', 'personal Google accounts only, where the feature is offered'),
       (15, r'(over \d+)\.', 'Age from which training on chat content is on by default', 'a setting that can be switched off'),
       (16, r'(\d+ months)', 'Gemini history is deleted by itself after', 'can be set to 3 or 36 months or switched off'),
       (17, r'(up to \d+ years)', 'Chats that a reviewer has seen are kept', 'chats and related data, not the Gmail inbox'),
       (18, r'(up to \d+ years)', 'Reviewed feedback and its conversation are kept', 'disconnected from the Google account')]
WANT = ['18 or over', 'over 18', '18 months', 'up to 3 years', 'up to 3 years']
HASH = 'f25d6d4794fae4a0'
def number(i): n, rx = NUM[i][:2]; m = re.findall(rx, words(n)); return m[0] if len(m) == 1 else 'NOT ONE'
def said():
    a = [['order', 'about', 'exact_words', 'page', 'place', 'address']] + [[p['order'], p['about'], p['exact_words'], SRC[p['key']]['title'], p['place'], SRC[p['key']]['address']] for p in PAS]
    return '\n'.join('\t'.join(r) for r in a) + '\n'
def numbers():
    a = [['what', 'number', 'note', 'passage', 'address']] + [[w, number(i), x, str(n), SRC[PAS[n - 1]['key']]['address']] for i, (n, r, w, x) in enumerate(NUM)]
    return '\n'.join('\t'.join(r) for r in a) + '\n'
TABLES = {'1_what_google_says': said, '2_ages_and_periods': numbers}
def plain(s): return ' '.join(s.translate(str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"'})).split()).replace(' .', '.').replace(' ,', ',')
class Article(HTMLParser):
    def __init__(s): super().__init__(convert_charrefs=True); s.a = s.x = 0; s.o = []
    def handle_starttag(s, t, _): s.a += t == 'article'; s.x += t in ('script', 'style')
    def handle_endtag(s, t): s.a -= t == 'article' and s.a > 0; s.x -= t in ('script', 'style') and s.x > 0
    def handle_data(s, d):
        if s.a and not s.x: s.o.append(d)
def article(path):
    p = Article()
    with open(path, encoding='utf-8') as f: p.feed(f.read())
    return ' '.join(' '.join(p.o).split())
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, f in TABLES.items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as h: ok(n, h.read() == f(), True)
    ok('numbers', [number(i) for i in range(len(NUM))], WANT); ok('passages', len(PAS), 19)
    ok('words of the passages', hashlib.sha256('\n'.join(p['exact_words'] for p in PAS).encode()).hexdigest()[:16], HASH)
    with open(f'{ROOT}/README.md', encoding='utf-8') as h: t = h.read()
    for i, (n, r, w, x) in enumerate(NUM): ok(f'README, {w}', f'| {w} | {number(i)} |' in t, True)
    every = plain(' '.join(p['exact_words'] for p in PAS))
    for n in ('README', 'LIMITS'):
        with open(f'{ROOT}/{n}.md', encoding='utf-8') as h: m = re.findall(r'(?:\d+ or )?\d+ (?:years|months|or over)|over \d+', h.read())
        ok(f'{n}, every age and period', sorted({x for x in m if x not in every}), [])
    for q in re.findall(r'(?m)^> (.+)$', t): ok('README quotation ' + q[:40], any(q in p['exact_words'] for p in PAS), True)
    for k, path in files:
        a = article(path); ok(f'{k}: text of the page as on January 1, 2027', hashlib.sha256(a.encode()).hexdigest(), SRC[k]['sha256_of_the_article_text'])
        for p in PAS:
            if p['key'] == k: ok(f"{k}: passage {p['order']}", plain(p['exact_words']) in plain(a), True)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for n, f in TABLES.items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as h: h.write(f())
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
