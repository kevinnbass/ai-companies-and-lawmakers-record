"""Check the quotations, the page and all image pixels."""
import argparse
import csv
import hashlib
import re
import sys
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
    return ' '.join(s.replace('’', "'").replace('“', '"').replace('”', '"').replace('**', '').split())


def tight(s):
    """letters and digits only, so that a division at the end of a line doesn't count"""
    return re.sub('[^a-z0-9]', '', s.lower())


def column_text(page):
    """a page of the report as pdftotext -layout sets it: the whole, its left column, its right column"""
    lines = page.split('\n')
    out = [tight(page)]
    for cut in range(50, 76):
        out += [tight(' '.join(l[:cut] for l in lines)), tight(' '.join(l[cut:] for l in lines))]
    return out


def on_page(words, page):
    """in one column, or line by line where the columns don't stand exactly above each other"""
    want = tight(words)
    if any(want in c for c in column_text(page)):
        return True
    parts = []
    for l in page.split('\n'):
        parts.append([tight(x) for x in re.split(r'\s{2,}', l.strip()) if tight(x)])
    left = ''.join(p[0] for p in parts if p)
    right = ''.join(p[-1] for p in parts if p)
    return want in left or want in right


def check(args):
    words = rows(T/'the_words.tsv')
    need(len(words) == 12 and all(int(r['page_pdf']) == int(r['page_printed'])+2 for r in words), 'pages of the table')
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith("# Biden's report kept an option open: no more downloads of some AI\n") and limits.startswith('# What this page does not show\n') and len(alt) < 900, 'page, limits or alt')
    said = plain(page)
    for r in words:
        if r['what'] not in ('summary',):
            need(plain(r['words']).rstrip('.') in said, 'not on the page: '+r['words'][:50])
    import draw_card
    cuts = {}
    for r in rows(T/'the_passages.tsv'):
        cuts.setdefault(r['cut'], []).append(r['word'])
    need(sorted(cuts) == ['page36', 'page45'], 'cut-outs')
    for name, marks in draw_card.MARKS.items():
        for m in marks:
            need(tight(m) in tight(' '.join(cuts[name])) and tight(m) in tight(alt), 'marked words: '+m)
            need(any(tight(m) in tight(r['words']) and int(r['page_printed']) == int(name[4:]) for r in words), 'marked words not in the table: '+m)
    if args.papers:
        text = (args.papers/'NTIA.pdf.txt').read_text(encoding='utf-8', errors='replace').split('\f')
        for r in words:
            need(on_page(r['words'], text[int(r['page_pdf'])-1]), 'not on its page of the report: '+r['words'][:50])
        for name, w in cuts.items():
            need(on_page(' '.join(w), text[int(name[4:])+1]), 'cut-out not on its page of the report: '+name)
        need(not on_page('the government should restrict the wide availability', text[37]), 'control')
        order = (args.papers/'EO14148_FR_2025-01901.htm').read_text(encoding='utf-8', errors='replace')
        need('Executive Order 14148 of January 20, 2025' in order and 'Executive Order 14110 of October 30, 2023' in order, 'the order of 2025')
        for r in rows(ROOT/'sources.tsv'):
            need(digest(args.papers/r['file']) == r['sha256'], r['file'])
        print('Every quotation and both cut-outs are on their pages of the report.')
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for q in draw_card.QUOTES:
        need(any(q in r['words'] for r in words) and plain(q).rstrip('.') in plain(alt), 'quotation of the card: '+q)
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        h, n = line.split('  ', 1)
        need(digest(ROOT/n) == h, n)
    print('12 quotations. Card, previews and manifest match.')
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args())
    except (ValueError, KeyError, OSError) as exc:
        sys.exit('count: FAIL — '+str(exc))
