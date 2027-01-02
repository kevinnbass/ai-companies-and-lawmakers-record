"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its saved paper and counts the cases again."""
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
TITLE = 'Big AI wants to own the alphabet'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def flat(t):
    return re.sub(r'\s+', ' ', t.translate(str.maketrans('\u2018\u2019\u201c\u201d\xa0', "'''' "))).replace('"', "'")


def check(args):
    C, P = draw_card.table('the_98_cases'), draw_card.table('the_passages')
    Q = {r['what']: flat(r['the words']) for r in P}
    need(len(Q) == len(P) == 30, 'the 30 passages')
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# '+TITLE+'\n') and alt.startswith('Title: '+TITLE+'.') and len(alt) < 1200, 'headline or ALT')
    need(' '.join(draw_card.TITLE) == TITLE and flat(' '.join(draw_card.LINES).replace('*', '')) == Q['kept free'], 'the words on the card')
    # count the table
    over = [r for r in C if r['case'] == 'over']
    after = [r for r in C if r['filed'] > '2026-03-04']
    n = {'all': len(C), 'gpt': sum('GPT' in r['name'] or r['name'].startswith('(') for r in C), 'over': len(over), 'after': len(after),
         'dead': sum(r["the other side's application"] == 'abandoned' for r in over), 'no answer': sum(r['answer on the docket'] == 'no' for r in over),
         'default': sum(r['notice of default on the docket'] == 'yes' for r in over), 'sustained': sum(r['result'] == 'sustained' for r in over)}
    need(n == {'all': 98, 'gpt': 95, 'over': 74, 'after': 16, 'dead': 74, 'no answer': 62, 'default': 45, 'sustained': 61}, f'the counts: {n}')
    need([r['filed'] for r in C] == sorted(r['filed'] for r in C) and (C[0]['filed'], C[-1]['filed']) == ('2024-04-09', '2026-11-23'), 'the days')
    need(all((r['before or after the ruling of March 4, 2026'] == 'after') == (r in after) for r in C), 'before and after')
    for line in ('| filed by OpenAI OpCo, LLC | 98 |', '| in 2024, 2025, 2026 | 46, 29, 23 |', '| with GPT in the name | 95 |', '| filed before the ruling of March 4, 2026 | 82 |', '| filed after it | 16 |', '| over | 74 |',
                 "| over, and the other side's application is abandoned | 74 |", '| over, without an answer from the other side on the docket | 62 |', '| over, with a notice of default on the docket | 45 |', '| over: sustained, dismissed | 61, 13 |', '| still open | 24 |'):
        need(line in page, 'missing on the page: '+line)
    for w, name in ((page, 'the page'), (alt, 'the description')):
        need('All 98 names' in w and '74 are struck through' in w and '24 are black' in w and 'the 16 cases filed after it' in w, 'a number in '+name)
    need('In 62 of the 74 finished cases' in limits and '47.5%' in page and '47.5%' in Q['how often cases end by default'], 'a number in the limits')
    said = list(Q.values())
    small = {flat(x) for x in ('Wants to own the alphabet', 'inherently distinctive', 'have become distinctive')}
    for name, w in (('the page', page), ('the limits', limits), ('the description', alt)):
        for quoted in re.findall(r'"([^"\n]+)"', w):
            need(flat(quoted) in small or any(flat(quoted) in s for s in said), name+' quotes what is in no table: '+quoted[:60])
        need("'"+Q['kept free']+"'" in flat(w) or name == 'the limits', 'the sentence of the judges in '+name)
        for bad in ('lawsuit', ' sued', 'bullied', ' lied', 'banned', 'forced to', 'belongs to nobody', 'cleared out', 'beef jerky'):
            need(bad not in w, name+' says: '+bad)
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        text = {f: flat((args.papers/f).read_text(encoding='utf-8', errors='replace')) for f in {r['saved file'] for r in P}}
        for r in P:
            need(flat(r['the words']) in text[r['saved file']], r['saved file']+': '+r['the words'][:60])
        print(len(P), 'passages found in their papers.')
        seen = 0
        for p in sorted((args.papers/'dockets').glob('9*.html')):
            t = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', p.read_text(encoding='utf-8', errors='replace')))
            day = re.search(r'Filing Date: (\d\d)/(\d\d)/(\d{4})', t.replace('&nbsp;', ' '))
            state = 'Status: Terminated' in t.replace('&nbsp;', ' ')
            row = [r for r in C if r['case number'] == p.stem]
            need(day and 'OpenAI OpCo, LLC' in t and len(row) <= 1, 'docket '+p.stem)
            if row:
                need(row[0]['filed'] == f'{day[3]}-{day[1]}-{day[2]}' and (row[0]['case'] == 'over') == state, 'the table against docket '+p.stem)
            seen += 1
        need(seen == len(C) and sum(r['case number'] == '' for r in C) == 2, 'the number of dockets')
        print(seen, 'dockets read again.')
    for link in re.findall(r'\]\((?!https?:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        h, name = line.split('  ', 1)
        need(digest(ROOT/name) == h, name)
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
