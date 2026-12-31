"""Work out the rates again and check the quotations, the page and all image pixels."""
import argparse, csv, hashlib, re, sys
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
        return list(csv.DictReader(f, delimiter='\t'))


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def bare(s):
    """no tags, no spaces: the bill's file breaks its sentences into numbered parts"""
    s = re.sub(r'<superscript>', '^', s)
    return re.sub(r'\s+', '', re.sub('<[^>]*>', '', s))


def check(args):
    words, rates = rows(T/'the_words.tsv'), rows(T/'the_rates.tsv')
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# Change a free AI and cut jobs: a bill would tax you\n') and limits.startswith('# What this page does not show\n') and len(alt) < 1000, 'page, limits or alt')
    need(len(rates) == 13, 'steps of the rate')
    for r in rates:
        u = float(r['unemployment_percent'])
        over = 0 if u <= 5 else u-5 if u <= 7 else 2*(u-5)
        for base, k in ((2, 'rate_on_token_value_percent'), (3, 'rate_on_sales_percent')):
            need(abs(float(r[k])-base-over) < 1e-6, f'rate at {u}: {r[k]}')
        if u in (6, 7, 8, 9, 10):
            need(f'| {u:g}% | {2+over:g}% | {3+over:g}% |' in page, f'table of the page at {u}')
    all_words = bare(' '.join(r['words'] for r in words))
    quoted = [q for line in (page+limits+alt).splitlines() for q in re.findall(r'"([^"]*)"', line) if len(q) >= 25]
    need(len(quoted) >= 6, 'too few quotations found: '+str(len(quoted)))
    for q in quoted:
        need(bare(q).rstrip(',') in all_words, 'quotation not in the table: '+q[:60])
    if args.papers:
        bill = bare((args.papers/'HR10044.xml').read_text(encoding='utf-8'))
        for r in words:
            need(bare(r['words']) in bill, 'not in the bill: '+r['words'][:60])
        need(bill.count('open-weightfoundationmodel') >= 1 and bill.count('modifies') == 1, 'the word modifies')
        status = (args.papers/'BSHR10044.xml').read_text(encoding='utf-8')
        names = re.findall(r'<fullName>([^<]*)</fullName>', status)
        need(len(names) == 7 and all('[D-' in n for n in names), 'sponsor and six more Democrats '+str(names))
        for r in rows(ROOT/'sources.tsv'):
            if not r['address'].startswith('tables/'):
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
        print('Every quotation stands in the bill. "modifies" stands there once, without a definition.')
    for r in rows(ROOT/'sources.tsv'):
        if r['address'].startswith('tables/'):
            need(digest(T/r['file']) == r['sha256'], r['file'])
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    import draw_card
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        h, n = line.split('  ', 1)
        need(digest(ROOT/n) == h, n)
    print('At 10% unemployment: 12% of the value of the tokens, 13% of the sales.')
    print('Card, previews and manifest match.')
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args())
    except (ValueError, KeyError) as exc:
        sys.exit('count: FAIL — '+str(exc))
