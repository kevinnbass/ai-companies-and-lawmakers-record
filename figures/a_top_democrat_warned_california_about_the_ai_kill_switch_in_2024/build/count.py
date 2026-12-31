"""Check the quotations, the versions, the page and all image pixels."""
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
    s = html.unescape(re.sub('<[^>]*>', ' ', s))
    for a, b in ('’', "'"), ('“', "'"), ('”', "'"), ('"', "'"):
        s = s.replace(a, b)
    return re.sub(r"\s+([.,;'])", r'\1', ' '.join(s.split()))


def check(args):
    words, versions = rows(T/'the_words.tsv'), rows(T/'the_shutdown_in_seven_versions.tsv')
    need([r['day'] for r in versions] == ['2024-02-07', '2024-06-05', '2024-07-03', '2024-08-19', '2024-08-22', '2024-09-03', '2026-12-07'], 'versions')
    for r in versions:
        # the answer in the table follows from the words of the version
        w = r['words']
        want = ('it does not say' if 'control' not in w else
                'the model and its copies only if the developer controls them' if 'A covered model controlled by a developer' in w else
                'copies only if the developer controls them; no such limit on the model itself' if 'derivatives controlled by a developer' in w else
                'copies in the control of the developer or of a computing center' if 'computing cluster' in w else
                'copies in the control of a person')
        need(r['which_copies'] == want, 'which copies, '+r['day'])
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# A top Democrat warned California about AI kill switches. Now they’re back.\n') and limits.startswith('# What this page does not show\n') and len(alt) < 1000, 'page, limits or alt')
    known = plain(' '.join(r['words'] for r in words+versions)+' to promptly enact a full shutdown.')
    for text in (page, limits, alt):
        for line in text.splitlines():
            need(line.count('"') % 2 == 0, 'an open quotation mark: '+line[:60])
        for q in (q for line in text.splitlines() for q in line.split('"')[1::2] if len(q) >= 20):
            need(plain(q).rstrip('.,') in known, 'quotation not in the tables: '+q[:60])
    if args.papers:
        for r in words+versions:
            need(plain(r['words']) in plain((args.papers/r['file']).read_text(encoding='utf-8', errors='replace')), 'not in its document: '+r['words'][:50])
        need('open-weight' not in plain(' '.join(r['words'] for r in versions)), 'versions')
        for r in rows(ROOT/'sources.tsv'):
            if not r['address'].startswith('tables/'):
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
        print('Every quotation stands in its document.')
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
    print(f'{len(words)} quotations, {len(versions)} versions of the shutdown, one without a word on whose copies.')
    print('Card, previews and manifest match.')
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args())
    except (ValueError, KeyError, OSError) as exc:
        sys.exit('count: FAIL — '+str(exc))
