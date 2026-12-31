"""Check the quotations, the counts in the bills, the page and all image pixels."""
import argparse
import csv
import hashlib
import html
import re
import sys
from datetime import date
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parent.parent
T = ROOT/'tables'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def rows(p):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def plain(s):
    s = html.unescape(re.sub('<[^>]*>', ' ', s))
    for a, b in (('’', "'"), ('“', '"'), ('”', '"'), ('●', ' '), ('\u200b', ' '), ('\f', ' ')):
        s = s.replace(a, b)
    return ' '.join(s.split())


def printed(s, n):
    """the text of the report's printed page n: the cover has no number, so page n is sheet n+1"""
    t = s.split('\f')[n]
    need(t.split()[-1] == str(n), 'page number '+str(n))
    return plain(t)


def check(args):
    words = {r['id']: r for r in rows(T/'the_words.tsv')}
    table = rows(T/'the_comparison.tsv')
    need(len(words) == 18, 'rows '+str(len(words)))
    need((date.fromisoformat(words['sb13']['day'])-date.fromisoformat(words['cannot']['day'])).days == 21, 'three weeks')
    need([(r['asks for an emergency stop'], r['limits it to what the maker controls']) for r in table] == [('yes', 'yes'), ('yes', 'yes'), ('yes', 'not in the text')], 'comparison')
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# California’s own report asked for a limit. The bill has none.\n') and limits.startswith('# What this page does not show\n') and len(alt) < 1000, 'page, limits or alt')
    said = plain(page+limits)
    for r in words.values():
        need(plain(r['words']) in said, 'not on the page: '+r['id'])
    if args.papers:
        for r in rows(ROOT/'sources.tsv'):
            need(digest(args.papers/r['file']) == r['sha256'], 'other bytes: '+r['file'])
        for r in words.values():
            raw = (args.papers/r['file']).read_text(encoding='utf-8')
            where = printed(raw, int(r['place'].split()[1])) if r['place'].startswith('page ') else plain(raw)
            need(plain(r['words']).strip() in where, 'not in its document: '+r['id'])
        bill = plain((args.papers/'CASB13.lob').read_text(encoding='utf-8')).lower()
        n = [len(re.findall(w, bill)) for w in ('open-weight', 'open model|open weight|open source|open-source', r'\bcop(?:y|ies)\b', 'third part|downstream|derivative', 'shut down|shutdown', 'developer.s control')]
        need(n == [1, 0, 0, 0, 3, 0], 'words in SB 13 '+str(n))
        other = plain((args.papers/'CAAB1.lob').read_text(encoding='utf-8')).lower()
        need(len(re.findall('developer.s control', other)) > 3, 'control case AB 1')
        need(len({m for m in re.findall(r'`202720280SB13`\t\d+\t(\S+)', (args.papers/'CAH2027.tsv').read_text(encoding='utf-8'))}) == 2, 'history')
        print('Every quotation stands in its document, on its page.')
        print('SB 13: "open-weight" once, "shut down" or "shutdown" three times, no word on copies, third parties or the developer\'s control.')
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    import draw_card
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        h, n = line.split('  ', 1)
        need(digest(ROOT/n) == h, 'manifest '+n)
    print('Card, previews and manifest match.')
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args())
    except (ValueError, KeyError, OSError) as exc:
        sys.exit('count: FAIL, '+str(exc))
