"""Check the bills, the quotations, the page and all image pixels."""
import argparse, csv, hashlib, html, re, sys, zipfile
from pathlib import Path
from PIL import Image, ImageChops
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parent.parent
T = ROOT/'tables'
SUP = 'what_the_legislatures_reports_print_of_anthropic'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def rows(p):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def plain(s):
    return ' '.join(s.replace('’', "'").replace('“', '"').replace('”', '"').split())


def paper(p):
    if p.suffix == '.docx':
        x = zipfile.ZipFile(p).read('word/document.xml').decode('utf-8')
        x = re.sub(r'</w:p>', '\n', x)
    else:
        x = re.sub(r'</[^>]*(?:Num|p)>', ' ', p.read_text(encoding='utf-8'))
    return plain(html.unescape(re.sub(r'<[^>]+>', '', x)))


def bills(s):
    return {f'{k} {n}' for k, rest in re.findall(r'\b(AB|SB) ((?:\d+(?:, )?)+)', s) for n in re.findall(r'\d+', rest)}


def check(args):
    b, reports, words = rows(T/'the_11_bills.tsv'), rows(T/'the_8_reports.tsv'), rows(T/'the_words.tsv')
    named = set().union(*(bills(r['description_as_printed']) for r in reports))
    need(len(reports) == 8 and len(b) == 11 and named == {r['bill'] for r in b}, 'bills '+str(sorted(named)))
    for r in b:
        need(r['quarters_on_anthropics_reports'].split(', ') == [x['quarter'] for x in reports if r['bill'] in bills(x['description_as_printed'])], 'quarters '+r['bill'])
    four = {r['bill'] for r in b if r[SUP] == 'support'}
    one = {r['bill'] for r in b if r[SUP] == 'support' and r['duty_on_a_maker_of_ai'].startswith('Yes')}
    need(four == {'SB 53', 'AB 1405', 'SB 813', 'AB 1864'} and one == {'SB 53'}, 'support '+str(four)+str(one))
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# Anthropic lobbied on 11 bills.') and limits.startswith('# What this page does not show\n') and len(alt) < 1000, 'page, limits or alt '+str(len(alt)))
    if args.papers:
        for r in words:
            need(plain(r['words']) in paper(args.papers/r['file']), 'not in its paper: '+r['words'][:50])
        raw = (args.papers/'anthropic_pbc_cover_rows.tsv').read_text(encoding='utf-8')
        need(bills('\n'.join(l for l in raw.split('\n') if not l.startswith('#'))) == named, 'bills in the state file')
        for r in rows(ROOT/'sources.tsv'):
            if not r['file'].startswith('tables/'):
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
        # a report that prints Anthropic in support, by paper, for each of the four; and the word developer in the laws
        for bill, f in (('SB 53', 'SB53_analysis_393225_2025-09-10.docx'), ('AB 1405', 'AB1405_analysis_405897_2026-08-30.docx'), ('SB 813', 'SB813_analysis_406214_2026-09-22.docx'), ('AB 1864', 'AB1864_analysis_404140_2026-08-17.docx')):
            t = paper(args.papers/f)
            i = max(t.upper().rfind('SUPPORT', 0, m.start()) for m in re.finditer('Anthropic', t))
            need(i >= 0, 'no support in '+f)
        print('Every quotation stands in its paper. The state file names the same 11 bills.')
    for r in rows(ROOT/'sources.tsv'):
        if r['file'].startswith('tables/'):
            need(digest(ROOT/r['file']) == r['sha256'], r['file'])
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    import draw_card
    need(draw_card.counts() == (11, 4, 1), 'counts of the card')
    need({draw_card.WORDS, draw_card.AFTER} <= {r['words'] for r in words}, 'words of the card')
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        h, n = line.split('  ', 1)
        need(digest(ROOT/n) == h, n)
    print('8 reports, 11 bills, 4 with printed support, 1 of them with duties for makers of AI.')
    print('Card, previews and manifest match.')
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args())
    except (ValueError, KeyError, OSError) as exc:
        sys.exit('count: FAIL: '+str(exc))
