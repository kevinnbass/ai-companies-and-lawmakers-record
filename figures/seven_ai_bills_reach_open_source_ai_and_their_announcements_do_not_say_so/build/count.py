"""Check the tables, the counts, the quotations, the page and all image pixels. With --papers FOLDER every saved document is read and counted again (PDF files need pdftotext)."""
import argparse
import csv
import hashlib
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parent.parent
OPEN = re.compile(r'open[\s\-\u2010-\u2013]*(?:source|weight)', re.I)
RULE = 'Open distribution of model weights shall be evaluated in light of the reasonably foreseeable loss of safeguards.'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def rows(p):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


class Lines(HTMLParser):
    """The text of a web page, one line for each block."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.skip = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style', 'noscript', 'svg'):
            self.skip += 1
        if tag in ('p', 'div', 'li', 'br', 'h1', 'h2', 'h3', 'h4', 'tr', 'ul', 'td'):
            self.out.append('\n')

    def handle_endtag(self, tag):
        if tag in ('script', 'style', 'noscript', 'svg'):
            self.skip = max(0, self.skip-1)
        if tag in ('p', 'div', 'li', 'h1', 'h2', 'h3', 'h4'):
            self.out.append('\n')

    def handle_data(self, data):
        if not self.skip:
            self.out.append(data)


def text(p):
    if p.suffix == '.pdf':
        t = subprocess.run(['pdftotext', '-layout', str(p), '-'], check=True, capture_output=True).stdout.decode('utf-8')
    else:
        h = Lines()
        h.feed(p.read_text(encoding='utf-8', errors='replace'))
        t = ''.join(h.out)
    return [x for x in (' '.join(s.split()) for s in t.split('\n')) if x]


def body(p, begins='', ends=''):
    """From the headline to the last line, without the menus of the site."""
    t = text(p)
    if begins:
        a = max(i for i, s in enumerate(t) if s.startswith(begins))
        z = min(i for i, s in enumerate(t) if i > a and s.startswith(ends))
        t = t[a:z+1]
    return ' '.join(t)


def words(s):
    return sum(any(c.isalnum() for c in w) for w in s.split())


def letters(s):
    return re.sub('[^a-z0-9]', '', s.lower())


def check(args):
    bills, docs, wide = [rows(ROOT/'tables'/n) for n in ('the_eight_bills.tsv', 'the_22_documents.tsv', 'the_54_papers.tsv')]
    need(len(bills) == 8 and len({b['bill'] for b in bills}) == 8, 'eight different bills')
    need(len(docs) == 22 and len({d['file'] for d in docs}) == 22, '22 documents')
    one = [d for d in docs if not d['same_release_as']]
    need(all(d['same_release_as'] in {x['file'] for x in one} for d in docs if d['same_release_as']), 'second copies')
    for b in bills:
        mine = [d for d in one if d['bill'] == b['bill']]
        need([len(mine), sum(int(d['words']) for d in mine), sum(int(d['mentions']) for d in mine)] == [int(b[k]) for k in ('documents', 'words', 'mentions')], 'sums of '+b['bill'])
    quiet = [b for b in bills if b['mentions'] == '0']
    need([b['bill'] for b in bills if b['mentions'] != '0'] == ['S. 5471'] and len(quiet) == 7, 'seven of eight')
    need(all(d['mentions'] == '0' for d in docs if d['bill'] != 'S. 5471'), 'a second copy speaks')
    n, w = sum(int(b['documents']) for b in quiet), sum(int(b['words']) for b in quiet)
    alone = [r for r in wide if not r['same_release_as']]
    yes = [r for r in alone if r['mentions_open_source_ai'] == 'yes']
    need([len(wide), len(alone), sum(r['mentions_open_source_ai'] == 'yes' for r in wide), len(yes)] == [54, 49, 7, 6], 'the wider count')
    need(all(bool(r['words']) == (r['mentions_open_source_ai'] == 'yes') for r in wide), 'words of the wider count')
    print(f'Seven of eight bills: {n} documents, {w:,} words, no mention. Wider count: {len(yes)} of {len(alone)}.')
    page, limits, alt = [(ROOT/x).read_text(encoding='utf-8') for x in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith("# Seven AI bills touch open-source AI. Their announcements don't say so.\n") and limits.startswith('# What this page does not show\n') and len(alt) < 1000, 'page, limits or alt')
    need(all(s in page for s in (f'{n} different announcements and summaries', f'{w:,} words', '6 of 49', RULE)), 'numbers of the page')
    need(all(b['short_title'] in alt and b['bill'] in page and b['rule_words'] in page and f"{int(b['words']):,}" in page for b in bills) and RULE in alt, 'a bill is missing')
    need(all(d['address'] in page for d in docs), 'an address is missing')
    need(all(r['words'] in page for r in yes), 'words of the six')
    if args.papers:
        for r in docs+wide+bills:
            need(digest(args.papers/r['file']) == r['sha256'], 'other bytes: '+r['file'])
        for d in docs:
            t = body(args.papers/d['file'], d['begins'], d['ends'])
            need([words(t), len(OPEN.findall(t))] == [int(d['words']), int(d['mentions'])], 'counted again: '+d['file'])
        for r in wide:
            t = ' '.join(text(args.papers/r['file']))
            need(bool(OPEN.search(t)) == (r['mentions_open_source_ai'] == 'yes') and r['words'] in t, 'read again: '+r['file'])
        for b in bills:
            t = letters(' '.join(ET.parse(args.papers/b['file']).getroot().itertext()))
            need(letters(b['rule_words']) in t, 'words not in the bill: '+b['bill'])
            need(b['bill'] != 'H.R. 11453' or letters(RULE+' The Commission shall not issue a categorical ban of open-weight models under this section.') in t, 'the passage')
        print('All documents were read and counted again. Every quotation stands in its document.')
    for r in rows(ROOT/'sources.tsv'):
        need(digest(ROOT/r['file']) == r['sha256'], r['file'])
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    from PIL import Image, ImageChops
    import draw_card
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as old:
            need(old.size == im.size and ImageChops.difference(old.convert('RGB'), im).getbbox() is None, 'picture '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text(encoding='utf-8').splitlines():
        s, name = line.split('  ')
        need(digest(ROOT/name) == s, 'manifest '+name)
    print('count: PASS')


if __name__ == '__main__':
    a = argparse.ArgumentParser()
    a.add_argument('--check', action='store_true')
    a.add_argument('--papers', type=Path)
    a = a.parse_args()
    try:
        check(a)
    except (ValueError, OSError, KeyError) as e:
        print('count: FAIL', e)
        sys.exit(1)
