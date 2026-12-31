"""Check the quotations, sponsors, vote, page and all image pixels."""
import argparse
import csv
import hashlib
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parent.parent
T = ROOT/'tables'
STATUS = {'S. 5953': 'BSS5953.xml', 'S. 5896': 'BSS5896.xml', 'H.R. 10152': 'BSHR10152.xml'}
STATE = {'Ind.': 'IN', 'N.J.': 'NJ', 'Ark.': 'AR', 'S.D.': 'SD', 'Colo.': 'CO'}


def need(ok, what):
    if not ok:
        raise ValueError(what)


def rows(p):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def flat(s):
    return ' '.join(s.split())


def bill(p):
    s = re.sub(r'<\?.*?\?>|<!DOCTYPE.*?>', '', p.read_text(encoding='utf-8'), flags=re.S)
    return flat(re.sub('<[^>]*>', ' ', s))


def check(args):
    import draw_card
    import draw_card_v2
    two, more, src = rows(T/'the_two_sentences.tsv'), rows(T/'what_each_bill_would_do.tsv'), rows(ROOT/'sources.tsv')
    need([r['bill'] for r in two] == list(STATUS), 'the three bills')
    need(all(r['marked'] in r['words'] for r in two), 'marked words')
    helps = sum(r['bill'] == 'S5896' and r['section'].startswith('2(') for r in more)
    need(helps == 6, 'six kinds of help, not '+str(helps))
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# Two Senate bills get open-source AI right\n') and limits.startswith('# What this page does not show\n') and len(alt) < 1000, 'page, limits or alt')
    for r in two:
        need(r['bill'].startswith('H.R.') or draw_card.who(r) in alt, 'sponsors not in the alt text: '+r['bill'])
        need(r['words'] in page and r['words'] in alt and r['address'] in page, 'not on the page: '+r['bill'])
    if args.papers:
        text = {f: bill(args.papers/f) for f in {r['file'] for r in two+more}}
        for r in two+more:
            for part in r['words'].split(' ... '):
                need(flat(part) in text[r['file']], 'not in its bill: '+r['bill']+' '+r['section']+' '+part[:50])
        house = (args.papers/'BSHR10152.xml').read_text(encoding='utf-8')
        need(page.count('"') % 2 == 0, 'an open quotation mark')
        for q in page.split('"')[1::2]:
            for part in q.split(' ... '):
                part = flat(part).rstrip('.,')
                need(part in ('Qualified',) or any(part in t for t in [*text.values(), house]), 'quotation in no bill: '+part[:50])
        cut = lambda t, a, b: t[t.index(a):t.index(b, t.index(a))]
        for a, b in (('Adoption and use of qualified open models The Secretary shall', 'Assessment of foreign adversary models (a)'), ('Rule of construction Nothing in this Act', 'Definitions In this Act')):
            need(cut(text['S5896.xml'], a, b) == cut(text['HR10152.xml'], a, b), 'the twin differs in: '+a[:30])
        part = cut(text['S5896.xml'], 'The Secretary shall take any', 'Assessment of foreign adversary models (a)')
        need(len(re.findall(r'\(\d\)', part)) == 6, 'six kinds of help in the bill')
        need('term open-weight' not in text['S5953.xml'] and 'term model weights' in text['S5953.xml'], 'definitions')
        need('authorized to be appropriated' not in text['S5896.xml'], 'money')
        for r in two:
            b = ET.parse(args.papers/STATUS[r['bill']]).getroot()
            got = [(i.findtext('firstName'), i.findtext('lastName'), i.findtext('party'), i.findtext('state')) for i in b.findall('.//sponsors/item')+b.findall('.//cosponsors/item')]
            want = [(a, c, p, STATE[s]) for a, c, p, s in re.findall(r'(\w+) (\w+) \((\w)-([^)]+)\)', r['sponsors'])]
            need([x[1:] for x in got] == [x[1:] for x in want], 'sponsors '+r['bill']+str(got))
            need(b.findtext('.//introducedDate') == r['day'], 'day '+r['bill'])
        need('Ordered to be Reported by the Yeas and Nays: 26 - 21.' in house and 'may take specified act' in house and 'China, Iran, North Korea, or Russia' in house, 'vote or summary')
        need(not any('Reported' in (args.papers/STATUS[b]).read_text(encoding='utf-8') for b in ('S. 5953', 'S. 5896')), 'a Senate bill moved')
        for r in src:
            if not r['address'].startswith('tables/'):
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
        print('Every quotation is in its bill. Sponsors, days and the vote of 26 to 21 match the status files.')
    for r in src:
        if r['address'].startswith('tables/'):
            need(digest(T/r['file']) == r['sha256'], r['file'])
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for name, im in [*draw_card.pictures(), *draw_card_v2.pictures()]:
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        h, n = line.split('  ', 1)
        need(digest(ROOT/n) == h, n)
    print('Two Senate bills, one House twin, six kinds of help.')
    print('Card, other version, previews and manifest match.')
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args())
    except (ValueError, KeyError) as exc:
        sys.exit('count: FAIL — '+str(exc))
