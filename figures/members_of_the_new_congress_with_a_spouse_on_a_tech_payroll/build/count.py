"""python3 -IB build/count.py --check [--papers FOLDER] : counts the tables again, compares the page with them, draws the card again.
With --papers it also looks for each row in the saved forms (needs pdftotext)."""
import argparse
import csv
import hashlib
import html
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parent.parent
T = ROOT/'tables'
KINDS = {'internet platform', 'software', 'chips', 'data centers', 'AI'}


def need(ok, what):
    if not ok:
        raise ValueError(what)


def rows(p):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def flat(s):
    return ' '.join(s.split())


def form(papers, address, page=None):
    f = papers/('form_'+address.rsplit('/', 1)[1])
    need(f.is_file(), 'no paper '+f.name)
    p = ['-f', page, '-l', page] if page else []
    return [flat(x) for x in subprocess.run(['pdftotext', '-layout', *p, str(f), '-'], capture_output=True, text=True, check=True).stdout.splitlines()]


def check(args):
    c, out, house, src = rows(T/'counted.tsv'), rows(T/'left_out.tsv'), rows(T/'house_forms_read.tsv'), rows(ROOT/'sources.tsv')
    party = Counter(r['party'] for r in c)
    need(len(c) == len({r['member'] for r in c}) == 8 and party == {'Democrat': 6, 'Republican': 2}, f'counted {len(c)}, {dict(party)}')
    for r in c:
        need(r['main business'] in KINDS, r['member']+': business')
        need(re.search(r"(?i)\| spouse('s)? salary \|", r['words of the form']), r['member']+': no salary')
        need('2025-01-01' <= r['day of the form'] <= '2026-12-31', r['member']+': day')
    seats = {r['seat']: r for r in house}
    need(len(house) == len(seats) == 435, 'House seats')
    for r in c:
        if r['seat'] in seats:
            need((seats[r['seat']]['address'], seats[r['seat']]['day of the newest form']) == (r['address'], r['day of the form']), r['member']+': not the newest form')
    how = Counter(r['how read'].split(',')[0] for r in house)
    need(how == {'electronic': 409, 'scan': 25, 'no form found': 1}, 'how read '+str(dict(how)))
    page, limits = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md')]
    for w in ('# At least eight members of the new Congress report a spouse on a tech payroll\n', 'Six are Democrats, two are Republicans.', '| House, electronic form | 409 |', '| House, scan only, read by eye | 25 |', '**Pinterest, \\$629,428.**', '"\\$629,428.00" for the preceding year, 2024'):
        need(w in page, 'not on the page: '+w)
    for r in c+out:
        need(r['words of the form'].replace(' | ', ' \u00b7 ').replace('$', '\\$') in page and r['address'] in page, 'row differs from the page: '+r['member'])
    for link in re.findall(r'\]\((?!https:|\.\./)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    if args.papers:
        for r in src:
            need(digest(args.papers/r['file']) == r['sha256'], r['file'])
        for r in c:
            lines = form(args.papers, r['address'], r['page'].split()[1])
            need(flat(r['words of the form'].replace(' | ', ' ')) in lines, 'form: '+r['member'])
        old = 'https://disclosures-clerk.house.gov/public_disc/financial-pdfs/2025/10068368.pdf'
        need('Pinterest Spouse Salary $356,769.00 $629,428.00' in form(args.papers, old, '3'), 'form of August 11, 2025')
        ob = ' '.join(form(args.papers, next(r['address'] for r in c if r['member'] == 'Jay Obernolte')))
        for w in ('FarSight Studios, Inc., 100% Interest', 'FarSight Technologies, Inc., 100% Interest', 'FarSight Studios, Inc. Spouse salary $10,700.00', 'President FarSight Studios, Inc.', 'President FarSight Technologies, Inc.'):
            need(w in ob, w)
        for r in out:
            if 'house.gov' in r['address'] and r['member'] not in ('Mike Quigley', 'Suhas Subramanyam'):
                t = ' '.join(form(args.papers, r['address']))
                need(r['words of the form'].split(' | ')[0].split(' (')[0] in t, 'form: '+r['member'])
        read = lambda n: flat(html.unescape(re.sub(r'<[^>]+>', ' ', (args.papers/n).read_text(encoding='utf-8', errors='replace'))))
        for n, w in (('sal.html', '2024 $174,000 per annum'), ('clkpappas.html', 'Highways and Transit'), ('uberav.html', 'autonomous trucking'), ('micro1.html', 'Data lab to train frontier models & evaluate agents'), ('oksiwiki.html', 'provider of carrier-neutral data centers'), ('farsight.html', 'videogames'), ('shopterms.html', 'Shop My Shelf, Inc.'), ('tf1.html', 'Co-Chair Ted Lieu')):
            need(w in read(n), n+': '+w)
        need({r['party'][0] for r in c} == {'D', 'R'}, 'both parties')
        print('Each of the eight rows stands on its page of the saved form.')
    import draw_card
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        h, n = line.split('  ', 1)
        need(digest(ROOT/n) == h, n)
    print(f'{len(c)} members: {party["Democrat"]} Democrats, {party["Republican"]} Republicans. Left out: {len(out)}. House seats: {len(house)}.')
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args())
    except (ValueError, KeyError, StopIteration) as exc:
        sys.exit('count: FAIL: '+str(exc))
