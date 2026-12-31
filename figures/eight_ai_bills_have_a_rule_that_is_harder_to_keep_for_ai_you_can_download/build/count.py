"""Check the count, the quotations, the sponsors, the page and all image pixels."""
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
PARTY = {'Coons': 'D', 'Foushee': 'D', 'Kelly': 'D', 'Menendez': 'D', 'Schiff': 'D', 'Obernolte': 'R', 'Durbin': 'D', 'Sanders': 'I'}


def need(ok, what):
    if not ok:
        raise ValueError(what)


def rows(p):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def plain(s):
    for a, b in (('\u2019', "'"), ('\u201c', '"'), ('\u201d', '"')):
        s = s.replace(a, b)
    return ' '.join(s.split())


def letters(s):
    """Only letters and digits: the XML has no blank between some of its parts."""
    return re.sub('[^a-z0-9]', '', plain(s).lower())


def bill(p):
    return letters(' '.join(ET.parse(p).getroot().itertext()))


def check(args):
    import draw_card
    b = rows(ROOT/'tables/the_bills.tsv')
    need(len(b) == 8 and len({r['bill'] for r in b}) == 8, 'eight different bills')
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# Eight AI bills get harder to obey once people download the AI\n') and limits.startswith('# What this page does not show\n') and len(alt) < 1000, 'page, limits or alt')
    for r in b:
        need(len(r['words'].split()) <= 25, 'more than 25 words: '+r['bill'])
        need(all(r[k] in page for k in ('bill', 'words', 'who_rents_out', 'who_lets_you_download', 'the_other_reading', 'who_is_covered')), 'not on the page: '+r['bill'])
        # the alt text gives the words of the card at least from the first yellow word to the end
        said = re.search(re.escape(r['bill']+', '+r['sponsor_and_party'])+': "([^"]+)"', alt)
        words = draw_card.WORDS[r['bill']]
        need(said and draw_card.quoted(r['bill']).endswith(said.group(1)) and len(said.group(1)) >= len(' '.join(re.sub('[][]', '', words[words.index('['):]).replace('|', ' ').split())), 'not in the alt text: '+r['bill'])
        need(any(n in r['sponsor_and_party'] and '('+p+')' in r['sponsor_and_party'] for n, p in PARTY.items()), 'party: '+r['bill'])
    for r in rows(ROOT/'sources.tsv'):
        if r['address'].startswith('tables/'):
            need(digest(ROOT/r['address']) == r['sha256'], r['file'])
        elif args.papers:
            need(digest(args.papers/r['file']) == r['sha256'], 'other bytes: '+r['file'])
    if args.papers:
        text = {r['bill']: bill(args.papers/r['file']) for r in b}
        for r in b:
            need(letters(r['words']) in text[r['bill']], 'words not in the bill: '+r['bill'])
            # the words on the card: every piece between two dots, in this order, close together
            parts = [re.escape(letters(s)) for s in draw_card.quoted(r['bill']).split('...')]
            need(re.search('.{1,120}?'.join(parts), text[r['bill']]), 'words of the card not in the bill: '+r['bill'])
            for q in re.findall('"([^"]{12,})"', r['what_the_bill_says_for_open_models']):
                need(letters(q) in text[r['bill']], 'quotation not in the bill: '+q)
            s = ET.parse(args.papers/('BS'+r['file'])).getroot().find('bill')
            who = s.find('sponsors')[0]
            need(who.findtext('lastName').lower() in r['sponsor_and_party'].lower() and '('+who.findtext('party')+')' in r['sponsor_and_party'], 'sponsor: '+r['bill'])
            need(s.findtext('introducedDate') == r['day'] == s.find('latestAction').findtext('actionDate'), 'day or status: '+r['bill'])
            need(s.find('laws') is None, 'a law: '+r['bill'])
            co = s.find('cosponsors')
            for c in co if co is not None else ():
                n = c.findtext('lastName')
                need(n.lower() in r['cosponsors'].lower() or c.findtext('sponsorshipDate') != r['day'], 'cosponsor '+n)
        twins = [bill(args.papers/n) for n in ('S5493.xml', 'HR10538.xml')]
        a, z = [t[t.index('findingscongressfinds'):].replace('1025', '#') for t in twins]
        need(a == z, 'S. 5493 and H.R. 10538 differ')
        other = {n: bill(args.papers/(n+'.xml')) for n in ('S5953', 'S5896', 'HR10152')}
        need(letters('regulate the development, release, distribution, modification, or use of open-weight models') in other['S5953'], 'S. 5953')
        need(all(letters('support the adoption and use of qualified open models') in other[n] for n in ('S5896', 'HR10152')), 'S. 5896')
        uk = letters(re.sub('<[^>]*>', ' ', (args.papers/'UK.html').read_text(encoding='utf-8')))
        need(letters(re.search('"(The same openness[^"]*)"', page).group(1)) in uk, 'UK')
        print('Every quotation stands in its bill. Sponsors, parties, days and status match the status files.')
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        h, n = line.split('  ', 1)
        need(digest(ROOT/n) == h, 'manifest '+n)
    print('8 bills, one rule each. Card, previews and manifest match.')
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args())
    except (ValueError, KeyError, OSError) as exc:
        sys.exit('count: FAIL, '+str(exc))
