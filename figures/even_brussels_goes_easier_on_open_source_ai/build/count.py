"""Count the duties, check the quotations, the page and all image pixels."""
import argparse
import csv
import hashlib
import html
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
        return list(csv.DictReader(f, delimiter='\t'))


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def plain(s):
    return ' '.join(html.unescape(re.sub('<[^>]*>', ' ', s)).replace('’', "'").split())


def article(law, n):
    """the text of one article of the law"""
    body = law[law.index('HAVE ADOPTED THIS REGULATION'):]
    # a heading is followed by a capital letter, a mention in a sentence isn't
    a, b = (re.search(rf' Article {k} (?=[A-Z])', body) for k in (n, n+1))
    need(a and b and a.start() < b.start(), f'article {n}')
    return body[a.start():b.start()]


def from_the_law(law, duties):
    """counts the points of article 53(1), takes the spared ones from 53(2) and 54(6)"""
    a53 = article(law, 53)
    p1, p2 = a53[a53.index(' 1. '):a53.index(' 2. The obligations')], a53[a53.index(' 2. The obligations'):a53.index(' 3. Providers')]
    points = re.findall(r'\(([a-h])\) (?=draw|put)', p1)
    need(points == ['a', 'b', 'c', 'd'], 'points of 53(1) '+str(points))
    m = re.search(r'paragraph 1, points \((\w)\) and \((\w)\), shall not apply', p2)
    need(m, 'exception of 53(2)')
    spared = {f'53(1)({x})' for x in m.groups()}
    a54 = article(law, 54)
    if ' 6. The obligation set out in this Article shall not apply to providers of general-purpose AI models that are released under a free and open-source licence' in a54:
        spared.add('54(1)')
    want = [f'53(1)({x})' for x in points]+['54(1)']
    need([d['article'] for d in duties] == want, 'rows of the table')
    for d in duties:
        need(d['closed_model'] == 'owes' and d['free_open_model'] == ('spared' if d['article'] in spared else 'owes'), 'not as in the law: '+d['article'])
        need(plain(d['words']) in (a54 if d['article'] == '54(1)' else p1), 'words of '+d['article'])


def check(args):
    duties, words = rows(T/'duties.tsv'), rows(T/'the_words.tsv')
    four = [d for d in duties if d['article'].startswith('53(1)')]
    closed, opened = (sum(d[k] == 'owes' for d in four) for k in ('closed_model', 'free_open_model'))
    need((len(four), closed, opened) == (4, 4, 2), f'count {len(four)} {closed} {opened}')
    need([d['free_open_model'] for d in duties if d['article'] == '54(1)'] == ['spared'], 'article 54')
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# Even Brussels goes easier on open-source AI.\n') and limits.startswith('# What this page does not show\n') and len(alt) < 1000, 'page, limits or alt')
    for d in duties:
        need(re.search(re.escape(f"| {d['article']} | {d['duty']}")+r'[^|]*\| '+d['closed_model']+r' \| \**'+d['free_open_model'], page), 'row on the page '+d['article'])
    need(f'| **{closed}** | **{opened}** |' in page and f'owes {closed} of 4, a free open model {opened} of 4' in alt, 'sum on the page or in the alt text')
    for r in words[:2]:
        need(r['words'] in page, 'not on the page: '+r['where'])
    if args.papers:
        law = plain((args.papers/'EUA.html').read_text(encoding='utf-8'))
        from_the_law(law, duties)
        for r in words:
            need(plain(r['words']) in plain((args.papers/r['file']).read_text(encoding='utf-8')), 'not in the law: '+r['where'])
        for q in re.findall(r'"([^"]{12,}?)"', re.sub(r'\*\*.*?\*\*', '', page+limits)):  # bold headings are our words
            need(plain(q).rstrip('.') in law, 'quotation not in the law: '+q[:60])
        need(words[0]['words'] in plain((args.papers/'EU53.html').read_text(encoding='utf-8')), "the Commission's page has other words")
        new = plain((args.papers/'EUAM.html').read_text(encoding='utf-8'))
        new = new[new.index('HAVE ADOPTED THIS REGULATION'):new.index('Amendments to Regulation (EU) 2018/1139')]
        changed = {int(n) for n in re.findall(r'\(\d+\) (?:in )?Article (\d+)\w*(?:\(\d+\))*,? [^‘]{0,90}?(?:amended|replaced|inserted|added)', new)}
        need({50, 56, 113} <= changed and not changed & {51, 53, 54, 55}, 'amended articles '+str(sorted(changed)))
        for r in rows(ROOT/'sources.tsv'):
            if not r['address'].startswith('tables/'):
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
        print('Counted again in article 53 itself. Every quotation is in the law. Articles 51, 53, 54 and 55 are not amended.')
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
    print(f'Article 53: {len(four)} duties. A closed model owes {closed}, a free open one {opened}.')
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
