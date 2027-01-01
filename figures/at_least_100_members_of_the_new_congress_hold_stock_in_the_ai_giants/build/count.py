"""Counts the members again from the single rows, compares page, tables and pictures, and fails on a changed number."""
import argparse
import csv
import hashlib
import re
import sys
from collections import Counter
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parent.parent
T = ROOT/'tables'
SIX = ('Nvidia', 'Apple', 'Microsoft', 'Amazon', 'Alphabet', 'Meta')


def need(ok, what):
    if not ok:
        raise ValueError(what)


def rows(name):
    with (T/name).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def ends(band):
    """Low and high end of a printed value band."""
    if 'statement says' in band:
        x = float(band.split('$')[1].replace(',', ''))
        return x, x
    if '% of an account' in band:
        share, whole = re.search(r'([\d.]+)% of an account of \$([\d,]+)', band).groups()
        x = float(share)/100*int(whole.replace(',', ''))
        return x, x
    n = [int(x.replace(',', '')) for x in re.findall(r'\$([\d,]+)', band)]
    return tuple(n) if len(n) == 2 else (0, 0)


def again():
    """The members, out of the forms' rows and the later trades."""
    M, later = {}, rows('later_trades.tsv')
    sold = [r for r in later if r['what'] == 'sold']
    need(sum(r['later'] != '' for r in rows('every_row.tsv')) == len(sold), 'sold rows')
    for r in rows('every_row.tsv'):
        need(r['company'] in SIX or r['counted'] == 'no', 'company '+r['company'])
        if r['counted'] != 'yes' or r['later']:
            continue
        m = M.setdefault(r['member'], dict(party=r['party'], seat=r['seat'], co=set(), who=set(), low=0, high=0))
        low, high = ends(r['value_band'])
        m['co'].add(r['company'])
        m['who'].add(r['owner'].split(' ')[0])
        m['low'] += low
        m['high'] += high
    for r in later:
        if r['what'] == 'bought':
            m = M.setdefault(r['member'], dict(party=r['party'], seat=r['seat'], co=set(), who=set(), low=0, high=0))
            m['co'].add(r['company'])
            m['who'].add(r['owner'])
    return M


def check(args):
    M, listed = again(), rows('the_100_members.tsv')
    by = lambda test: [sum(test(m) and m['party'] == p for m in M.values()) for p in 'RD']
    need(len(M) == 100 and by(lambda m: True) == [56, 44], 'members '+str(by(lambda m: True)))
    want = dict(Nvidia=[30, 20], Apple=[41, 27], Microsoft=[38, 25], Amazon=[33, 16], Alphabet=[28, 21], Meta=[23, 15])
    for c in SIX:
        need(by(lambda m: c in m['co']) == want[c], c+' '+str(by(lambda m: c in m['co'])))
    need(by(lambda m: '-S' not in m['seat']) == [53, 43], 'House')
    need(by(lambda m: m['low'] >= 1e6) == [7, 8] and by(lambda m: m['low'] >= 1e5) == [26, 27], 'sizes')
    need(sum(len(m['co']) == 6 for m in M.values()) == 17, 'all six')
    need(sum(m['who'] <= {'spouse', 'child'} for m in M.values()) == 22, 'only a spouse or child')
    need(sorted(r['member'] for r in listed) == sorted(M), 'the names in the two tables')
    for r in listed:
        m = M[r['member']]
        need(r['party'] == m['party'] and {c for c in SIX if r[c] == 'yes'} == m['co'], 'companies of '+r['member'])
        need(round(m['low']) == int(r['low_end'] or 0) and round(m['high']) == int(r['high_end'] or 0), 'sum of '+r['member'])
    seats = rows('committee_seats.tsv')
    need({r['member'] for r in seats} <= set(M), 'committee names')
    need(Counter(r['committee_in_the_119th_congress'] for r in seats) == {'Energy and Commerce': 8, 'Foreign Affairs': 7, 'Science, Space, and Technology': 10}, 'committees')
    need(len({r['member'] for r in seats}) == 24, 'members with a seat')
    B = rows('bills_gottheimer_signed_or_introduced.tsv'); need((len([r for r in B if r['what Gottheimer did'] == 'signed']), len(B)) == (26, 28), 'bills')
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# At least 100 members of the new Congress report stock in the AI giants') and limits.startswith('# What this page does not show\n') and len(alt) < 1000, 'page, limits or alt')
    for c in SIX:
        a, b = want[c]
        need(re.search(rf'^\| \**{c}\** \| \**{a}\** \| \**{b}\** \| \**{a+b}\** \|$', page, re.M), 'on the page: '+c)
    body = page.split('## All 100')[1].split('\n## ')[0]
    lines = [[c.strip() for c in x.strip('|').split('|')] for x in body.splitlines() if x.startswith('| ') and not x.startswith(('| Member', '| ---'))]
    need(len(lines) == 100, 'rows on the page')
    for x, r in zip(lines, listed):
        need(x[0] == r['member'] and x[1] == r['party'] and [c == '●' for c in x[3:9]] == [r[c] == 'yes' for c in SIX], 'page row '+r['member'])
        money = [int(n.replace(',', '')) for n in re.findall(r'\$([\d,]+)', x[10])]
        need((money or [0, 0]) == [int(r['low_end'] or 0), int(r['high_end'] or 0)], 'page sum '+r['member'])
        need(r['address'] in x[11], 'page link '+r['member'])
    for r in rows('../sources.tsv'):
        if r['address'].startswith('tables/'):
            need(digest(T/r['file']) == r['sha256'], r['file'])
        elif args.papers:
            need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    from PIL import Image, ImageChops
    import draw_card
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'image differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        h, n = line.split('  ', 1)
        need(digest(ROOT/n) == h, 'manifest '+n)
    print('100 members: 56 Republicans, 44 Democrats. Nvidia 50: 30 and 20.')
    print('Page, tables, pictures and manifest match.'+(' Every saved paper has its hash.' if args.papers else ''))
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true', help='the same as no option')
    p.add_argument('--papers', type=Path, help='folder with the saved papers that sources.tsv lists')
    try:
        check(p.parse_args())
    except (ValueError, KeyError, IndexError, OSError) as exc:
        sys.exit('count: FAIL: '+str(exc))
