"""Checks the page against its tables, both cards against a fresh drawing, and with the saved papers every quotation and number.
count.py --check [--papers FOLDER]   FOLDER holds the papers that sources.tsv lists"""
import argparse
import csv
import hashlib
import html
import re
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
ROOT = HERE.parent
from PIL import Image, ImageChops
import draw


def need(ok, what):
    if not ok:
        raise ValueError(what)


def rows(name):
    with (ROOT/name).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def plain(s):
    """words and numbers with one blank between them; the same marks for the same thing"""
    s = s.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"')
    return ' '.join(s.split())


def sheet(pdf, n):
    return plain(subprocess.run(['pdftotext', '-layout', '-f', str(n), '-l', str(n), str(pdf), '-'], check=True, capture_output=True).stdout.decode())


def web(p):
    return plain(html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?s)<(script|style)\b.*?</\1>', ' ', p.read_text(encoding='utf-8', errors='replace')))))


def check(a):
    page, limits = [plain((ROOT/n).read_text(encoding='utf-8')) for n in ('README.md', 'LIMITS.md')]
    order, acc, src = rows('tables/what_the_order_says.tsv'), rows('tables/accounts.tsv'), {r['file']: r for r in rows('sources.tsv')}
    need(len(order) == 16, f'rows of the order: {len(order)}')
    for r in order:
        for k in ('what', 'what the order says', 'exact words'):
            need(plain(r[k]) in page, 'not on the page: '+r[k])
        need(f"document {r['document']}, page {r['page']} ([PDF {r['page of the PDF']}]" in page, 'place not on the page: '+r['what'])
    n = [int(r['accounts']) for r in acc]
    need(draw.numbers() == (n[0], n[1]), 'the numbers of the second card')
    whole, minors, rest = n[0]//10**6, n[1]//10**6, (n[0]-n[1])//10**6
    alt = plain((ROOT/'ALT__v2.txt').read_text(encoding='utf-8'))
    for s in (f'about {whole} million', f'over {minors} million', f'under about {rest} million'):
        need(s in alt and s in page+limits, 'not on the page: '+s)
    need(f'more than {n[2]/10**6:.1f} million accounts by March 13, 2025, more than {n[3]/10**6:.1f} million' in limits, 'the U.S. count')
    for s in src.values():
        need(s['address'] in page, 'source not on the page: '+s['paper'])
    if a.papers:
        for f, r in src.items():
            need(digest(a.papers/f) == r['sha256'], 'paper changed: '+f)
        pdf = a.papers/'sale_order.pdf'
        for r in order:
            t = sheet(pdf, r['page of the PDF'])
            need(re.search(rf"Doc {r['document']} Filed 12/22/26 Page {r['page']} of ", t), 'page of the court: '+r['what'])
            need(plain(r['exact words']) in t, 'not in the order: '+r['exact words'])
        for r in acc:
            f = a.papers/r['file']
            t = sheet(f, r['place'].split()[-1]) if f.suffix == '.pdf' else web(f)
            t = re.sub(r' \d\d (?=The Debtor collects)', ' ', re.sub(r'(under 18\.) \d+', r'\1', t))
            need(plain(r['exact words']) in t, 'not in its paper: '+r['exact words'])
            need(f"{int(r['accounts'])/10**6:g} million" in plain(r['exact words']), 'number and words differ: '+r['what'])
        t = sheet(pdf, 3)
        m = re.search(r'Attorney General Offices of following states: (.*?)\.', t)
        names = [x.removeprefix('and ') for x in m[1].split(', ')]
        need(len(names) == len(set(names)) == 51 and 'District of Columbia' in names, f'states that agreed: {len(names)}')
        need('Nothing in this paragraph creates a private right of action' in sheet(pdf, 36), 'paragraph 38')
        need('shall be enforceable by any state listed in footnote 3' in sheet(pdf, 36), 'paragraph 38, who can enforce')
        t = web(a.papers/'ppcland_ombudsman_20261212.html')
        for s in ('more than well over 100 million subscribers are thought to be in this category of users', "a large number of them have been flagged as 'unknown' for purposes of age verification"):
            need(s in limits and s in t, 'PPC Land: '+s)
        print(f'{len(order)} passages of the order, {len(acc)} numbers and the 50 states with the District of Columbia are in the papers.')
    for s in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/s).is_file(), 'local link '+s)
    for name, make in draw.CARDS.items():
        im = make()
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'picture differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        h, f = line.split('  ', 1)
        need(digest(ROOT/f) == h, 'manifest '+f)
    print('Both cards, the tables, the page and the manifest match.')
    print('count: PASS'+(' with the papers' if a.papers else ''))


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true', help='the same as no option')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args())
    except (ValueError, KeyError, IndexError, TypeError, OSError) as e:
        sys.exit('count: FAIL: '+str(e))
