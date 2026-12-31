"""count.py --check [--papers FOLDER]: counts the tables again, holds README.md, LIMITS.md and ALT.txt against them, draws the card again and checks MANIFEST.sha256.
--papers also finds every quotation in its saved paper and the words of the 24 in the bills' texts (FOLDER/bills). The last line is "count: PASS"."""
import argparse, csv, hashlib, html, re, sys
from collections import Counter
from datetime import date
from pathlib import Path
from PIL import Image, ImageChops
sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT/'build'))
PROPOSALS = 24                                                       # the one place where the number stands (25 if Massachusetts counts twice)


def need(ok, what):
    if not ok:
        raise ValueError(what)


def rows(n):
    with (ROOT/n).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def plain(s):
    return re.sub(r'[^a-z0-9$]+', '', s.lower())


def letters(s):                                                      # the bills' prints have line numbers between the words
    return re.sub(r'[^a-z]+', '', s.lower())


def check(papers):
    T, B, A, Q, X = (rows('tables/'+n) for n in ('the_24.tsv', 'the_33_other_bills.tsv', 'who_backed_and_who_opposed.tsv', 'quotations.tsv', 'two_texts.tsv'))
    S = {r['id']: r for r in rows('sources.tsv')}
    page, limits, alt = ((ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt'))
    after = sum(r['first_print'] > '2026-07-06' for r in T)
    dec = [r for r in T if r['first_print'] >= '2026-12']
    law = [r for r in T if r['law'] == 'yes']
    gone = sum(r['status'] == 'dead or replaced' for r in T)
    early = sum(r['status'] == 'for the session of 2027' for r in dec)
    states = {r['place'] for r in T}-{'Congress'}
    need(len(T) == PROPOSALS == len({(r['place'], r['bill']) for r in T}), 'the number of proposals')
    need([(r['place'], r['bill']) for r in law] == [('Illinois', 'SB 315')], 'the one law')
    need((after, len(dec), gone, early, len(states)) == (15, 10, 6, 7, 10), f'after, December, gone, early, States: {after, len(dec), gone, early, len(states)}')
    need((date.fromisoformat(X[1]['date'])-date.fromisoformat(X[0]['date'])).days == 89 and X[0]['author'] == X[1]['author'], '89 days, one author')
    need(f'At least {PROPOSALS} proposals' in page and f'At least {PROPOSALS} proposals' in alt and f'{after} of the {PROPOSALS}' in limits and f'{PROPOSALS-1} of the {PROPOSALS} aren' in page, 'the count on the page')
    for r in T:
        need(r['its_words'] in page and r['bill'] in page, 'not on the page: '+r['bill'])
    need(Counter(r['what'].split(' ')[0] for r in B) == {'rewards': 2, 'only': 7, 'outsiders': 3, 'asks': 14, 'a': 7}, 'the other bills')
    need((sum(r['law'] == 'yes' for r in B if r['what'].startswith('only')), sum(r['law'] == 'yes' for r in B if r['what'].startswith('asks'))) == (5, 3), 'laws among the others')
    c = Counter((r['side'], r['business']) for r in A)
    six = c['backed a bill', 'does or sells such checks']+c['backed a bill', 'backs a checker or certifies auditors']
    need((sum(v for (s, _), v in c.items() if s == 'backed a bill'), six, c['backed a bill', 'would have to be checked'], c['backed a bill', 'no such business on paper']) == (36, 6, 3, 27), 'the 36')
    need(sum(r['side'] == 'against a bill' for r in A) == 22, 'the 22')
    need(sum('S 2615' in r['bills'] for r in A if r['side'] == 'backed a bill') == int(re.search(r'(\d+) of the 36 backed', limits).group(1)), 'the federal bill of 2025')
    if papers:
        P = {}
        for i, r in S.items():
            need(digest(papers/r['file']) == r['sha256'], 'another file: '+r['file'])
            t = (papers/r['file']).read_text(encoding='utf-8', errors='replace')
            P[i] = plain(html.unescape(re.sub(r'(?s)<(script|style)[^>]*>.*?</\1>|<[^>]+>', ' ', t)) if r['file'].endswith('.html') else t)
        for r in Q+[dict(source=x['source'], exact_words=w) for x in X for w in x['words_marked'].replace('==', '').split('[...]') if w.strip()]:
            need(plain(r['exact_words']) in P[r['source']], 'not in its paper: '+r['exact_words'][:70])
        for r in T:
            files = sorted((papers/'bills').glob(r['text_file']+'__*'))
            need(any(letters(r['its_words']) in letters(f.read_text(encoding='utf-8', errors='replace')) for f in files), 'not in the bill: '+r['bill'])
        print(f'{len(Q)} quotations and the words of the {len(T)} proposals stand in their papers.')
    for link in re.findall(r'\]\((?!https?:)([^)#]+)\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    import draw_card
    im = draw_card.draw()
    for n, w in (('CARD.png', None), ('preview1000.png', 1000), ('preview390.png', 390)):
        want = im if w is None else im.resize((w, round(im.height*w/im.width)), Image.Resampling.LANCZOS)
        with Image.open(ROOT/n) as saved:
            need(saved.size == want.size and ImageChops.difference(saved.convert('RGB'), want).getbbox() is None, 'the picture differs: '+n)
    for l in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        h, n = l.split('  ', 1)
        need(digest(ROOT/n) == h, 'manifest: '+n)
    print(f'{len(T)} proposals, {len(states)} States and Congress, {len(law)} law, {after} after July 6, 2026, {len(dec)} in December 2026. Backers 36, six with checks.')
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args().papers)
    except (ValueError, KeyError, OSError, IndexError) as e:
        sys.exit('count: FAIL: '+str(e))
