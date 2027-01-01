"""count.py --check : counts the duties again and compares them with the page, the tables and the card. Ends with count: PASS or count: FAIL."""
import csv, hashlib, json, re, sys
from collections import Counter
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parent.parent
T = ROOT/'tables'
ORDER = ['a government office', 'an auditor or tester', 'chosen others', 'everybody, a text', 'everybody, can check themselves']
WANT = dict(zip(ORDER+['nobody outside'], (220, 107, 31, 140, 15, 834)))


def need(ok, what):
    if not ok:
        raise ValueError(what)


def rows(n):
    with (T/n).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def check():
    d = rows('all_1347_duties_who_gets_to_look.tsv'); ids = {r['id']: r for r in d}
    c = Counter(r['who_gets_to_look'] for r in d)
    need(len(d) == len(ids) == 1347 and dict(c) == WANT, 'the count: '+str(dict(c)))
    need(sum(c[n] for n in ORDER) == 513, '513')
    w = Counter(r['who_writes_the_text'] for r in d if r['who_gets_to_look'] == 'everybody, a text')
    need(dict(w) == {'the company': 123, 'the outside auditor': 14, 'the government': 3}, 'who writes: '+str(dict(w)))
    s = [r for r in d if r['second_sort']]
    need(len(s) == 714 and sum(r['first_sort'] == r['second_sort'] for r in s) == 712, 'the two sorts')
    f = rows('the_15.tsv'); g = Counter(r['group'] for r in f)
    need({r['id'] for r in f} == {i for i, r in ids.items() if r['who_gets_to_look'] == ORDER[4]} and sorted(g.values()) == [3, 4, 8], 'the 15')
    h = Counter(r['who_picks'] for r in rows('who_hires_the_auditor.tsv'))
    need(dict(h) == {'the company': 7, 'the government': 3}, 'who picks')
    page = (ROOT/'README.md').read_text(encoding='utf-8')
    k = Counter((r['kind'], r['who_gets_to_look']) for r in d); al = Counter(r['kind'] for r in d)
    for r in rows('counts_by_kind.tsv'):
        q = r['kind']; v = [c[n] if q == 'All' else k[q, n] for n in ORDER]; t = 1347 if q == 'All' else al[q]
        need([int(x) for x in list(r.values())[1:]] == [t, sum(v)]+v, 'counts_by_kind '+q)
        need('| '+' | '.join([q]+[f'{x:,}' for x in [t, sum(v)]+v])+' |' in page, 'on the page: '+q)
    for n, label in zip(ORDER, ('A government office', 'An auditor or tester from outside', 'Chosen others', 'Everybody, but only a text', 'Everybody, with the means')):
        need(re.search(re.escape('| '+label)+r'[^|]*\| '+f'{c[n]} \\| {round(100*c[n]/513)}% \\|', page), 'table on the page: '+label)
    card = json.loads((ROOT/'build/card.json').read_text(encoding='utf-8'))
    need(sorted(b['value'] for b in card['bars']['rows']) == sorted(c[n] for n in ORDER) and all(str(b['value']) == b['label'] for b in card['bars']['rows']), 'the card')
    for link in re.findall(r'\]\((?!https?:|ftp:|\.\./)([^)#]+)[^)]*\)', page):
        need((ROOT/link).exists(), 'local link '+link)
    from PIL import Image, ImageChops
    import draw_card
    im, _ = draw_card.Card(draw_card.curl(card)).draw(ROOT/'build')
    with Image.open(ROOT/'CARD.png') as saved:
        need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im.convert('RGB')).getbbox() is None, 'Image differs')
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        x, n = line.split('  ', 1)
        need(hashlib.sha256((ROOT/n).read_bytes()).hexdigest() == x, n)
    print('1,347 duties, 513 let an outsider look: '+', '.join(f'{c[n]} {n}' for n in ORDER)+'.')
    print('count: PASS')


if __name__ == '__main__':
    try:
        check()
    except (ValueError, KeyError, OSError) as e:
        sys.exit('count: FAIL, '+str(e))
