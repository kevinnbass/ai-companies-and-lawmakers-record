"""count.py --check [--papers FOLDER] : counts the 1,347 duties again, checks the page's numbers, the ten passages and every pixel of the card."""
import argparse, csv, hashlib, re, sys
from collections import Counter
from pathlib import Path
from PIL import Image, ImageChops
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parent.parent
T = ROOT/'tables'
WANT = {'could stop a release': 10, 'harder': 243, 'no difference': 949, 'lighter': 25, 'exempt': 54, 'unclear': 66}


def need(ok, what):
    if not ok:
        raise ValueError(what)


def rows(p):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def plain(s):
    return re.sub(r'[^a-z0-9]+', '', s.lower())


def check(a):
    d, ten, kinds = rows(T/'all_1347_duties.tsv'), rows(T/'the_10_in_full.tsv'), rows(T/'counts_by_kind.tsv')
    c = Counter(r['result'] for r in d)
    need(len(d) == 1347 and len({r['id'] for r in d}) == 1347 and dict(c) == WANT, 'the count: '+str(dict(c)))
    k = Counter((r['kind'], r['result']) for r in d)
    for r in kinds:
        for w in WANT:
            need(int(r[w]) == (c[w] if r['kind'] == 'All' else k[r['kind'], w]), f'counts_by_kind {r["kind"]} {w}')
        need(int(r['duties']) == sum(int(r[w]) for w in WANT), 'sum of '+r['kind'])
    need({r['id'] for r in ten} == {r['id'] for r in d if r['result'] == 'could stop a release'}, 'the ten')
    law = {'enacted state text including phased changes', 'EU legislation', '119th Congress bill'}
    need(not any(r['kind'] in law for r in d if r['result'] == 'could stop a release'), 'one of the ten is a law or a bill')
    need(max(len(r['words'].replace('[...]', '').split()) for r in d) <= 60 and all(r['words'] and r['address'] for r in d), 'words or address')
    page = (ROOT/'README.md').read_text(encoding='utf-8')
    said = re.sub(r'[^a-z0-9]+', '', page.lower())
    for r in ten:
        need(plain(r['words']) in said, 'not on the page: '+r['id'])
    for r in kinds:
        need(f"| {r['kind']} | {int(r['duties']):,} | "+' | '.join(f'{int(r[w]):,}' for w in WANT)+' |' in page, 'table on the page: '+r['kind'])
    if a.papers:
        for r in ten:
            need(plain(r['words']) in plain((a.papers/(r['paper']+'.txt')).read_text(encoding='utf-8', errors='replace')), 'not in its paper: '+r['id'])
        print('The ten passages are in their papers.')
    easier, live = c['lighter']+c['exempt'], law | {'federal discussion draft', 'state proposal'}
    now = Counter(r['result'] for r in d if r['kind'] in live)
    hard = c['harder']+c['could stop a release']
    for s in (f"# {c['harder']} of {len(d):,} AI duties hit open models harder. {easier} go easier.", f"({hard} of {hard+easier})",
              f"it is {now['harder']+now['could stop a release']} against {now['lighter']+now['exempt']}."):
        need(s in page, 'not on the page: '+s)
    for link in re.findall(r'\]\((?!https?:|ftp:)([^)#]+)[^)]*\)', page+(ROOT/'LIMITS.md').read_text(encoding='utf-8')):
        need((ROOT/link).exists(), 'local link '+link)
    import draw_card
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        h, n = line.split('  ', 1)
        need(digest(ROOT/n) == h, n)
    print('1,347 duties: '+', '.join(f'{v:,} {w}' for w, v in WANT.items())+'.')
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path, help='a folder with the text of the papers as PAPER.txt, PAPER as in the_10_in_full.tsv')
    try:
        check(p.parse_args())
    except (ValueError, KeyError, OSError) as e:
        sys.exit('count: FAIL, '+str(e))
