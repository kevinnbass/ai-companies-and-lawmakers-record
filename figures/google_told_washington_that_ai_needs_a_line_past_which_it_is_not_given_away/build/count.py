"""Check the comments, the quotations, the page and all image pixels."""
import argparse
import csv
import hashlib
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
ORDER = ('leave them open', 'a binding limit', 'wait, or be ready for limits', 'no clear side')
WANT = {'person': [165, 19, 6, 49], 'company': [19, 4, 7, 12], 'group': [13, 11, 2, 17], 'letter of experts in their own names': [1, 0, 1, 0], 'government': [0, 0, 1, 0]}


def need(ok, what):
    if not ok:
        raise ValueError(what)


def rows(p):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def plain(s):
    return ' '.join(s.replace('’', "'").replace('**', '').replace('\n> ', ' ').split())


def bare(s):
    """letters and digits only: the PDFs break lines and set odd spaces"""
    return re.sub(r'[^a-z0-9]', '', s.lower())


def check(args):
    import draw_card
    words, comments = rows(T/'the_words.tsv'), rows(T/'the_334_comments.tsv')
    kinds = Counter(r['from'].split(':')[0] for r in comments)
    c = Counter((r['from'].split(':')[0], r['answer']) for r in comments)
    need(len(comments) == len({r['number'] for r in comments}) == 327, 'comments '+str(len(comments)))
    need(set(kinds) == set(WANT), 'kinds '+str(kinds))
    for k, v in WANT.items():
        need([c[k, a] for a in ORDER] == v and kinds[k] == sum(v), k+' '+str([c[k, a] for a in ORDER]))
    side = {r['number']: r['answer'] for r in comments}
    need([side[n] for n in ('N0255', 'N0211', 'N0233')] == [ORDER[2], ORDER[2], ORDER[1]], 'the three letters')
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith("# Google wanted a line: past it, AI isn't given away.\n") and limits.startswith('# What this page does not show\n') and len(alt) < 1000, 'page, limits or alt')
    need(draw_card.PEOPLE in alt and '239 people' not in page+limits+alt, 'the 239 are comments, not persons')
    said = plain(page)
    for r in words:
        need(plain(r['words']).rstrip('.') in said, 'not on the page: '+r['id'])
    for name, v in (('People', WANT['person']), ('Companies', WANT['company']), ('Groups and research centers', WANT['group'])):
        row = re.search(r'^\| '+name+r' \|(.*)\|$', page, re.M)
        need(row and [int(x.strip(' *')) for x in row[1].split('|')] == [sum(v)]+v, 'row on the page: '+name)
    if args.papers:
        file = {'Google': 'N0255.pdf', 'OpenAI': 'N0211.pdf', 'Anthropic': 'N0233.pdf'}
        for r in words:
            t = subprocess.run(['pdftotext', '-f', r['page'], '-l', r['page'], str(args.papers/file[r['who']]), '-'], capture_output=True, text=True, check=True).stdout
            need(bare(r['words']) in bare(t), 'not on its page of the letter: '+r['id'])
        for r in rows(ROOT/'sources.tsv'):
            if not r['address'].startswith('tables/'):
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
        print('Every quotation stands on its page of the letter.')
    for r in rows(ROOT/'sources.tsv'):
        if r['address'].startswith('tables/'):
            need(digest(T/r['file']) == r['sha256'], r['file'])
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
    for ln in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        h, n = ln.split('  ', 1)
        need(digest(ROOT/n) == h, n)
    print('327 different comments, 239 from people: 165 for open models, 19 for a binding limit.')
    print('Card, previews and manifest match.')
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args())
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError) as exc:
        sys.exit('count: FAIL — '+str(exc))
