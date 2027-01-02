"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its saved paper again."""
import argparse
import csv
import hashlib
import re
import sys
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
TITLE = "California's law to catch AI fakes can be beaten with a screenshot"


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def flat(t):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', t).translate(str.maketrans('\u2018\u2019\u201c\u201d\xa0', "'''' "))).replace('"', "'")


def check(args):
    rows = draw_card.table('the_passages')
    Q = {r['what']: flat(r['the words']) for r in rows}
    need(len(Q) == len(rows) == 43, 'the 43 passages')
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# '+TITLE+'\n') and alt.startswith('Title: '+TITLE+'.') and len(alt) < 1200, 'headline or ALT')
    need(' '.join(draw_card.TITLE).replace('\u2019', "'") == TITLE, 'the title on the card')
    # the card's two passages, word for word
    need(' '.join(draw_card.STAFF).replace('*', '') == Q['staff, June 2026'], "the staff's words on the card")
    need(' '.join(r['word'] for r in draw_card.table('words_on_page_8')) == Q['staff, June 2026'], 'the words of page 8')
    for part, k in zip(' '.join(draw_card.LAW).replace('*', '').split(' ... '), ('the duty', 'how strong the mark has to be')):
        need(Q[k].startswith(part), "the law's words on the card: "+part[:40])
    # one sentence in two reports
    need(Q['staff, June 2026'].split('. ', 1)[1] == Q['staff, April 2024'].split('. ', 1)[1], 'the same sentence in 2024 and 2026')
    need(Q['staff, April 2025'] == Q['staff, April 2026'] == Q['staff, June 2026'], 'the same sentence in 2025 and 2026')
    need('knowingly strip any system provenance data' in Q['large platforms and the mark'] and 'January 1, 2027' in Q['large platforms, from when'] and 'from January 1, 2027, the same chapter' in page, 'the duty of large platforms')
    need('screenshot' in Q['Google on a screenshot'], "Google's help page")
    need('($5,000) per violation' in Q['the penalty'] and 'over 1,000,000 monthly' in Q['the first law, who was covered'] and '1,000,000' not in Q['who is covered'], 'the sums')
    said = list(Q.values())
    for name, words in (('the page', page), ('the description', alt)):
        for quoted in re.findall(r'"([^"\n]+)"', words.replace('# '+TITLE, '')):
            for piece in flat(quoted).split(' ... '):
                need(any(piece in w for w in said), name+' quotes what is in no table: '+quoted[:60])
    for r in rows:
        if r['what'] in ('staff, June 2026', 'staff, April 2024', 'the penalty', 'each day', 'Becker', 'the duty'):
            need(flat(r['the words']) in flat(page), 'missing on the page: '+r['what'])
    need('$5,000 for each day' in page and '33 to 1' in page and '$5,000 a day' in alt, 'the numbers on the page')
    drawn = (ROOT/'build/draw_card.py').read_text(encoding='utf-8')
    for name, words in (('the page', page), ('the limits', limits), ('the description', alt), ('the card', drawn)):
        for bad in ('banned', 'nobody noticed', 'impossible', 'admitted', 'ignored', 'any screenshot', 'first to report', '1,825,000', '39 to 0'):
            need(bad not in words, name+' says: '+bad)
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        text = {n: flat((args.papers/n).read_text(encoding='utf-8', errors='replace')) for n in {r['saved file'] for r in rows}}
        for r in rows:
            w = flat(r['the words'])
            need(w in text[r['saved file']] and w+'zz' not in text[r['saved file']], r['saved file']+': '+r['the words'][:60])
        need("generative artificial intelligence system that is publicly" in text['SB1000_chaptered_20260930.xml'] and '1,000,000' not in text['SB1000_chaptered_20260930.xml'].split('SEC. 2.')[1], 'the limit of 1,000,000 users is gone')
        print(len(rows), 'passages found in their papers.')
    for link in re.findall(r'\]\((?!https?:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for n, im in draw_card.pictures():
        with Image.open(ROOT/n) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+n)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        h, n = line.split('  ', 1)
        need(digest(ROOT/n) == h, n)
    print('Card, previews and manifest match.')
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args())
    except (ValueError, KeyError, IndexError) as exc:
        sys.exit('count: FAIL — '+str(exc))
