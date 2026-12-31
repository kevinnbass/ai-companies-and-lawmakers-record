"""Check the tables, the quotations, the page and all image pixels. With --papers FOLDER every passage is looked up on its page of the saved Congressional Record and in the saved bill, and the two cut-outs of the card are cut again (needs pdftoppm)."""
import argparse
import csv
import hashlib
import html
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parent.parent


def need(ok, what):
    if not ok:
        raise ValueError(what)


def rows(p):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def letters(s):
    return re.sub('[^a-z0-9]', '', s.lower())


def plain(p):
    return html.unescape(re.sub('<[^>]+>', '', p.read_text(encoding='utf-8')))


def check(args):
    words, bill = rows(ROOT/'tables/the_words.tsv'), rows(ROOT/'tables/the_bill.tsv')
    need(len(words) == 18 and len(bill) == 3, 'rows')
    page, limits, alt = [(ROOT/x).read_text(encoding='utf-8') for x in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# Rand Paul stopped a rule for every advanced AI on the day it was introduced\n') and limits.startswith('# What this page does not show\n') and len(alt) < 1100, 'page, limits or alt')
    need(all(r['words'] in page for r in words+bill), 'a passage is missing on the page')
    need(words[11]['words'] in alt, 'the passage of the card in ALT.txt')
    if args.papers:
        for r in rows(ROOT/'sources.tsv'):
            need(digest(args.papers/r['saved_as']) == r['sha256'], 'other bytes: '+r['what'])
        parts = re.split(r'\[\[Page (S\d+)\]\]', plain(args.papers/'CREC-2026-09-16-pt1-PgS4747.htm'))
        sheet = {n: letters(t) for n, t in zip(parts[1::2], parts[2::2])}
        for r in words:
            need(letters(r['words']) in sheet[r['page']], f"not on page {r['page']}: "+r['words'][:60])
        senate, house = [plain(args.papers/n) for n in ('BILLS-119s5417is.xml', 'BILLS-119hr10567ih.xml')]
        for r in bill:
            need(letters(r['words']) in letters(senate), 'not in the bill: '+r['words'][:60])
        need(letters(senate[senate.index('Short title'):]) == letters(house[house.index('Short title'):]), 'the House bill is another one')
        need(not re.search(r'penalt|\bfine[sd]?\b|open.(source|weight|model)', senate, re.I) and senate.lower().count('advanced') == 2, 'penalty, open models or advanced')
        need('2026-09-16' in plain(args.papers/'BILLSTATUS-119s5417.xml') and 'Introduced in Senate' in plain(args.papers/'BILLSTATUS-119s5417.xml'), 'day of the bill')
        import crop_print
        need(crop_print.same(args.papers), 'the cut-outs are not the print')
        print(f'{len(words)} passages stand on their pages of the Record, {len(bill)} in the bill. The House bill has the same text. The cut-outs are the print.')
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
