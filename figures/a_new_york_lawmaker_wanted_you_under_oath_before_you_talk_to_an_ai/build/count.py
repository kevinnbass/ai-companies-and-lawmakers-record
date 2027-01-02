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
TITLE = 'A lawmaker wanted you under oath before you talk to an AI'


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
    need(len(Q) == len(rows) == 64, 'the 64 passages')
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# '+TITLE+'\n') and alt.startswith('Title: '+TITLE+'.') and len(alt) < 1200, 'headline or ALT')
    need(' '.join(draw_card.TITLE) == TITLE, 'the title on the card')
    # the card's passages, word for word
    drawn = [' '.join(x).replace('*', '') for x in (draw_card.OATH, draw_card.POINT3, draw_card.COPY)]
    need(drawn[0] == Q['the oath'] and drawn[1] == Q['promise 3'], 'the oath on the card')
    need(' '.join(w for w, _ in draw_card.pieces()) == ' '.join(drawn), 'the words cut from page 2')
    need(drawn[2] == Q['the attorney general'], 'the copy on the card')
    # the numbers
    need('three thousand dollars, whichever is greater' in Q['the $3,000'] and 'knowingly fails' in Q['the $3,000'], 'the $3,000')
    need('within thirty days' in Q['the attorney general'] and 'three hundred sixty-four days' in Q['364 days'] and '364 days is the maximum' in page, 'the days')
    need('shall not exceed fifteen years' in Q['15 years'] and 'class C felony' in Q['robbery'] and 'class C felony' in Q['the felony'], 'the felony')
    need('shall annually file a report' in Q['the yearly report'] and 'under the penalties of perjury' in Q['the yearly report'], 'the yearly report')
    need('stock trading, credit scoring' in Q['high-risk: paragraph (f)'], 'paragraph (f)')
    need(sum(Q['promise '+k].endswith('in violation of applicable laws;') for k in '1234') == 3, 'three of the four promises')
    need(all(Q[k] == 'There are no Assembly votes for this bill in this legislative session.' for k in Q if k.startswith('no vote')) and sum(k.startswith('no vote') for k in Q) == 4, 'no votes')
    MON = dict(zip(('01', '05', '10'), ('January', 'May', 'October')))
    for k, bill in (('filed in May 2023', 'A 6896'), ('filed 2023', 'A 8105'), ('license filed 2023', 'A 8195'), ('filed 2025', 'A 1342'), ('A 211 on January 1, 2027', 'A 211')):
        m, d, y = Q[k][:10].split('/')
        need(any(x.startswith(f'| {MON[m]} {int(d)}, {y} |') and bill in x for x in page.split('\n')), 'the day of '+bill)
    said = list(Q.values())+[flat(TITLE)]
    words = {'the page': page, 'the limits': limits, 'the description': alt}
    small = {'State', 'high-risk', 'offensive', 'knowingly fails'}
    for name, w in words.items():
        for quoted in re.findall(r'"([^"\n]+)"', w):
            for piece in flat(quoted).split(' ... '):
                need(piece in small or any(piece in s for s in said), name+' quotes what is in no table: '+quoted[:60])
    for k in ('the oath', 'promise 1', 'promise 2', 'promise 3', 'promise 4', 'the attorney general', 'the operator', 'the $3,000', 'the felony', 'the host', 'the yearly report', '15 years', 'written by AI', 'not again', 'uncontained'):
        need(Q[k] in flat(page), 'missing on the page: '+k)
    words['the card'] = (ROOT/'build/draw_card.py').read_text(encoding='utf-8')
    for name, w in words.items():
        for bad in ('hypocri', 'lied', ' hid ', 'dropped', 'secretly', 'GitHub', 'Hugging Face', 'ChatGPT', 'Claude', 'every 90 days', 'sufficiently thwart', 'first to report', 'exempted'):
            need(bad not in w, name+' says: '+bad)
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
