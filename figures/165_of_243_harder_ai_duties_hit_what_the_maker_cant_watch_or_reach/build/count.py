"""count.py --check [--papers FOLDER] : counts the 243 duties by reason again, checks the page's numbers, the quotations and every pixel of the card."""
import argparse, csv, hashlib, html, re, sys
from collections import Counter
from pathlib import Path
from PIL import Image, ImageChops
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parent.parent
T = ROOT/'tables'
WANT = {'a': 63, 'b': 102, 'c': 29, 'd': 31, 'e': 18}
NAMES = ["can't watch", "can't reach in", 'others can change it', 'registration, form or label', 'something else']
QUOTES = {'amodei_open_weights_today.html': ['do potentially present a higher risk than closed models, because it is very difficult to apply guardrails to them or monitor their usage, and once weights are released they cannot be withdrawn', 'Anthropic has never advocated for a ban on open-weights models.'],
          'HR9917.xml': ['Suspend access to such technology with respect to an account, user, or use pattern identified by such covered entity or the Secretary as posing a risk of', 'A violation of law or the terms of service of such technology.'],
          'HR11301.xml': ['the name, country, affiliation, and verified email and phone number, and payment information (if applicable)', 'foreign entity of concern'],
          'ADVF.pdf.txt': ['In extreme cases, requirements to restrict usage of, and access to, already-deployed models as needed to reduce catastrophic risks.', 'Possible approaches to establishing authority to block or deter unsafe models']}


def need(ok, what):
    if not ok:
        raise ValueError(what)


def rows(n):
    with (T/n).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def plain(s):
    return re.sub(r'[^a-z0-9]+', '', html.unescape(re.sub(r'<[^>]+>', ' ', s)).lower())


def check(a):
    d = rows('the_243_by_reason.tsv')
    c = Counter(r['reason'] for r in d)
    need(len(d) == 243 and len({r['id'] for r in d}) == 243 and dict(c) == WANT, 'the count: '+str(dict(c)))
    easy = rows('the_79_easier.tsv')
    need(len(easy) == 79 and all(r['result'] in ('lighter', 'exempt') for r in easy), 'the 79')
    same = sum(r['first_sorting'] == r['second_sorting'] for r in d)
    first, second = (sum(r[k] in 'ab' for r in d) for k in ('first_sorting', 'second_sorting'))
    need((same, first, second) == (236, 165, 169), f'the two sortings: {same} {first} {second}')
    need(all(r['reason'] == r['first_sorting'] == r['second_sorting'] or (r['settled_because'] and r['reason'] in (r['first_sorting'], r['second_sorting'])) for r in d), 'a final reason without its ground')
    need(sorted(int(r['place_in_second_sorting']) for r in d) == list(range(1, 244)), 'the order of the second sorting')
    page = (ROOT/'README.md').read_text(encoding='utf-8')
    for key, name in (('kind', 'by_kind.tsv'), ('document', 'by_document.tsv')):
        seen = rows(name)
        need({r[key] for r in seen} == {r[key] for r in d} | {'All'}, name)
        for r in seen:
            k = Counter(x['reason'] for x in d if r[key] in ('All', x[key]))
            n = [sum(k.values())]+[k[q] for q in 'abcde']+[k['a']+k['b']]
            need([int(r[w]) for w in ['harder', *NAMES, 'watch or reach in']] == n, f'{name} {r[key]}')
            need(f'| {r[key]} | '+' | '.join(map(str, n))+' |' in page, 'table on the page: '+r[key])
    fed = {'119th Congress bill', 'federal discussion draft'}
    law = {'EU legislation', 'enacted state text including phased changes'}
    every = {r['kind'] for r in d}
    for kinds, want in ((fed | law | {'state proposal'}, '81 of 119'), (fed, '57 of 87'), (law, '9 of 16'), (every-{'company risk practice'}, '154 of 230')):
        q = [r for r in d if r['kind'] in kinds]
        need(f"{sum(r['reason'] in 'ab' for r in q)} of {len(q)}" == want and want in page, 'share '+want)
    need(f"{c['a']+c['b']} of 243, or {round(100*(c['a']+c['b'])/243)} percent" in page, 'the sum on the page')
    for q in sum(QUOTES.values(), []):
        need(plain(q) in plain(page), 'not on the page: '+q[:60])
    if a.papers:
        for n, qs in QUOTES.items():
            t = plain((a.papers/n).read_text(encoding='utf-8', errors='replace'))
            for q in qs:
                need(plain(q) in t, f'not in {n}: '+q[:60])
        print('The quotations are in their papers.')
    for link in re.findall(r'\]\((?!https?:|\.\./)([^)#]+)[^)]*\)', page):
        need((ROOT/link).exists(), 'local link '+link)
    import draw_card
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        h, n = line.split('  ', 1)
        need(hashlib.sha256((ROOT/n).read_bytes()).hexdigest() == h, 'changed: '+n)
    print("243 duties: 102 can't reach in, 63 can't watch, 31 registration, form or label, 29 others can change it, 18 something else.")
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path, help='a folder with the saved papers')
    try:
        check(p.parse_args())
    except (ValueError, KeyError, OSError) as e:
        sys.exit('count: FAIL, '+str(e))
