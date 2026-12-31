"""Check the example, the quotations, the page and all image pixels."""
import argparse, csv, hashlib, html, re, sys
from pathlib import Path
from PIL import Image, ImageChops
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parent.parent


def need(ok, what):
    if not ok:
        raise ValueError(what)


def rows(p):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def plain(s):
    """without tags and spaces, one kind of quotation mark"""
    s = html.unescape(re.sub('<[^>]*>', ' ', s))
    for a, b in (('’', "'"), ('‘', "'"), ('“', '"'), ('”', '"')):
        s = s.replace(a, b)
    return re.sub(r'\s+', '', s)


def quoted(page):
    """every quotation of the page: what stands in quotation marks or behind >"""
    page = re.sub(r'!\[.*?\]\(CARD\.png\)', '', page)
    found = [m for m in re.findall(r'"([^"\n]+)"', page)]
    return found+[l[2:] for l in page.splitlines() if l.startswith('> ')]


def words_of(path):
    if path.suffix == '.pdf':
        import subprocess
        return plain(subprocess.run(['pdftotext', '-layout', str(path), '-'], capture_output=True, text=True, check=True).stdout)
    return plain(re.sub(r'<(script|style).*?</\1>', ' ', path.read_text(encoding='utf-8', errors='replace'), flags=re.S))


def check(args):
    words = rows(ROOT/'tables/the_words.tsv')
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    pool = ' '.join(plain(r['words']) for r in words)
    for q in quoted(page):
        if q != 'earlier this year':
            need(plain(q).rstrip('.,') in pool, 'not in the table: '+q[:60])
    links = rows(ROOT/'tables/the_links.tsv')
    if args.papers:
        text = {}
        for r in words:
            f = r['file']
            if f not in text:
                text[f] = words_of(args.papers/f)
            need(plain(r['words']) in text[f], 'not in its document: '+r['words'][:50])
        pdf = (args.papers/'qfr_clark_house.pdf').read_bytes()
        for r in links:
            need(('('+r['address']+')').encode() in pdf, 'link not in the PDF: '+r['address'])
        print(len(words), 'quotations, each found in its document, and both links in the PDF.')
    for r in rows(ROOT/'sources.tsv'):
        if args.papers:
            need(digest(args.papers/r['file']) == r['sha256'], 'another file: '+r['file'])
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    import draw_card
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'image differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        h, n = line.split('  ', 1)
        need(digest(ROOT/n) == h, 'manifest: '+n)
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
