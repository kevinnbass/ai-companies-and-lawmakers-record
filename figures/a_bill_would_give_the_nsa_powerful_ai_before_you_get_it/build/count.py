"""Counts again: the seven steps, the six bills, the words shared with the law of 1978. Fails on a changed number or word.
count.py --check [--papers FOLDER]   FOLDER holds the saved papers that sources.tsv lists"""
import argparse
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent


def need(ok, what):
    if not ok:
        raise ValueError(what)


def rows(name):
    with (ROOT/name).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def plain(s):
    """the letters and digits of a paper, one blank between words"""
    s = re.sub(r'<[^>]+>', ' ', s)
    s = re.sub(r'(\w)-\s*\n\s*(\w)', r'\1\2', s)
    return ' '.join(re.findall(r'[a-z0-9]+', s.lower()))


def check(a):
    page, limits = (ROOT/'README.md').read_text(encoding='utf-8'), (ROOT/'LIMITS.md').read_text(encoding='utf-8')
    steps, bills, same = rows('tables/seven_steps.tsv'), rows('tables/six_bills.tsv'), rows('tables/same_words_as_the_law_of_1978.tsv')
    public = sum(r['public_by_the_bill'] != 'no' for r in steps)
    need((len(steps), public, len(bills)) == (7, 0, 6), f'seven steps, none public, six bills: {len(steps)}, {public}, {len(bills)}')
    need(sum(r['who_looks'] == 'the NSA' for r in bills) == 2, 'two bills that send it to the NSA')
    for r in same:
        need(len(r['the_words'].split()) == int(r['words_in_a_row']), 'words in a row: '+r['the_words'])
    card = json.loads((ROOT/'build/card.json').read_text(encoding='utf-8'))
    need(card['number']['big'] == f'{public} of {len(steps)}', 'the number on the card')
    for s in ('seven steps', 'At least six bills', f"{same[0]['words_in_a_row']} words in a row", 'renewed 41 times'):
        need(s in page, 'README lacks: '+s)
    for r in steps+bills:
        need(r['words_of_the_bill'] in page, 'README lacks the words: '+r['words_of_the_bill'])
    if a.papers:
        src = {r['file']: r for r in rows('sources.tsv')}
        for n, r in src.items():
            need(digest(a.papers/n) == r['sha256'], 'paper changed: '+n)
        text = {n: plain((a.papers/n).read_text(encoding='utf-8')) for n in src if n.endswith(('.xml', '.txt'))}
        bill, old = text['BILLS-119hr10981ih.xml'], text['STATUTE-92-Pg1783.txt']
        for r in steps+rows('tables/around_the_seven_steps.tsv'):
            need(plain(r['words_of_the_bill']) in bill, 'not in the bill: '+r['words_of_the_bill'])
        for r in bills:
            need(plain(r['words_of_the_bill']) in text[r['file']], r['bill']+' lacks: '+r['words_of_the_bill'])
            status = (a.papers/r['file'].replace('BILLS-', 'BILLSTATUS-').replace('is.xml', '.xml').replace('ih.xml', '.xml')).read_text(encoding='utf-8')
            need(f"<introducedDate>{r['introduced']}</introducedDate>" in status, r['bill']+' day')
        for r in same:
            need(r['the_words'] in bill and r['the_words'] in old, 'not in both: '+r['the_words'])
        b, top = bill.split(), 0
        for i in range(len(b)):                                    # the longest run of words that stands in both
            while i+top < len(b) and f" {' '.join(b[i:i+top+1])} " in f' {old} ':
                top += 1
        need(top == int(same[0]['words_in_a_row']), f'longest run is {top}')
        for p in card['passage']:
            for part in re.split(r'\[[^\]]*\]', p['text'].replace('==', '')):
                need(plain(part) in bill, 'card, not in the bill: '+part)
        said = len(re.findall(r'\bpublicly designated?\b', bill))
        need(said == 2, 'the judges, publicly: '+str(said))
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        h, n = line.split('  ', 1)
        need(digest(ROOT/n) == h, 'manifest '+n)
    print(f'{len(steps)} steps, {public} public by the bill. {len(bills)} bills, 2 send it to the NSA. Longest run shared with 1978: {same[0]["words_in_a_row"]} words.')
    print('count: PASS'+(' with the papers' if a.papers else ''))


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true', help='the same as no option')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args())
    except (ValueError, KeyError, IndexError, OSError) as e:
        sys.exit('count: FAIL: '+str(e))
