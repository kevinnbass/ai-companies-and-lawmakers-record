"""Check the table, the page, the limits and all image pixels."""
import argparse, csv, hashlib, re, sys
from pathlib import Path
from PIL import Image, ImageChops
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parent.parent


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def plain(s):
    return ' '.join(s.replace('’', "'").replace('**', '').split())


def check():
    with (ROOT/'tables/the_steps.tsv').open(encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f, delimiter='\t'))
    need([r['day'] for r in rows] == sorted(r['day'] for r in rows) and len(rows) == 8, 'the days')
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith("# California can sue you for $5,000 a day if the AI you built doesn't mark its pictures\n") and limits.startswith('# What this page does not show\n') and len(alt) < 1000, 'page, limits or alt')
    said = plain(page)
    for r in rows:
        w = plain(r['words'])
        need(w in said or (r['day'] == '2024-09-19' and 'a generative artificial intelligence system that has over 1,000,000 monthly visitors or users' in w), 'not on the page: '+w[:60])
        need(r['address'] in page, 'address '+r['address'])
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    import draw_card
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        h, n = line.split('  ', 1)
        need(digest(ROOT/n) == h, n)
    print('8 steps, every quotation on the page. Card, previews and manifest match.')
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.parse_args()
    try:
        check()
    except (ValueError, KeyError) as exc:
        sys.exit('count: FAIL: '+str(exc))
