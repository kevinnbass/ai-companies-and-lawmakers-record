"""Check the quotations, the count of open models in the framework, the page and all image pixels."""
import argparse
import csv
import hashlib
import html
import re
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parent.parent
T = ROOT/'tables'
OPEN = r'open[- ]weights?|open[- ]source (?:ai|(?:ai )?models?)|open (?:ai )?models?|publicly released weights'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def rows(p):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def plain(s):
    s = html.unescape(re.sub(r'<[^>]*>', ' ', s)).replace('’', "'").replace('“', '"').replace('”', '"')
    s = re.sub(r'(\w)-\s+(\w)', r'\1-\2', s)          # a word broken at the end of a line
    return re.sub(r'\s+([,.;:)])', r'\1', ' '.join(s.split()))


def text(p):
    if p.suffix == '.pdf':
        s = subprocess.run(['pdftotext', '-layout', str(p), '-'], check=True, capture_output=True).stdout.decode()
        s = re.sub(r"\n\f?Anthropic’s Advanced AI Framework — June 2026 +\d+", '\n', s)
        return plain(s)
    return plain(p.read_text(encoding='utf-8'))


def check(args):
    words = rows(T/'the_words.tsv')
    need(len(words) == 16, 'quotations '+str(len(words)))
    need(len(rows(T/'who_has_the_switch.tsv')) == 4, 'the four questions')
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# Claude can be taken from you. An AI that you own cannot.\n') and len(alt) < 1000, 'page or alt '+str(len(alt)))
    said = plain(page)
    for r in words:
        need(plain(r['words']).rstrip('.') in said or r['words'].startswith('Earn'), 'not on the page: '+r['words'][:50])
    for r in rows(T/'who_has_the_switch.tsv'):
        need(all(v in page for k, v in r.items() if k != 'where it comes from'), 'row not on the page: '+r['question'])
    if args.papers:
        for r in rows(ROOT/'sources.tsv'):
            need(digest(args.papers/r['file']) == r['sha256'], r['file'])
        got = {f: text(args.papers/f) for f in {r['file'] for r in words}}
        for r in words:
            need(plain(r['words']) in got[r['file']], 'not in its document: '+r['words'][:50])
        n = len(re.findall(OPEN, got['ADVF.pdf'], re.I))
        control = len(re.findall(OPEN, got['DARIO.html'], re.I))
        software = len(re.findall(r'open-\s?source', got['ADVF.pdf'], re.I))
        need(n == 0 and control > 10 and software == 3, f'open models {n}, control {control}, open-source software {software}')
        print(f'Every quotation is in its document. The framework names open models {n} times; the same search finds {control} in the essay of July.')
        print(f'"Open-source" is in the framework {software} times, each time for ordinary software.')
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    import draw_card
    need(plain(' '.join(draw_card.QUOTE)).strip('"') in ' '.join(plain(r['words']) for r in words), 'the quotation on the card')
    for line in draw_card.PASSAGE:
        need(any(r['words'] == line and r['place'] == 'page 11' for r in words), 'the passage on the card: '+line[:50])
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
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
    except (ValueError, KeyError) as exc:
        sys.exit('count: FAIL — '+str(exc))
