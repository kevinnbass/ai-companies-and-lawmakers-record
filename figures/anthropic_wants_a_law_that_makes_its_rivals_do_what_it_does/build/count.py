"""count.py [--papers FOLDER] : counts the tables again, holds page and card against them, stops at the first change. --papers finds every quotation of the steps in its document."""
import argparse, csv, hashlib, html, re, sys
from collections import Counter
from datetime import date
from pathlib import Path
from PIL import Image, ImageChops
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parent.parent
T = ROOT/'tables'


def need(ok, what):
    if not ok:
        raise SystemExit('count: FAIL '+what)


def rows(p):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def plain(s):
    s = html.unescape(re.sub(r'<[^>]*>', '', re.sub(r'(?s)<(script|style).*?</\1>', '', s)))
    return re.sub(r'\W+', '', s.replace('\u2019', "'"))


a = argparse.ArgumentParser()
a.add_argument('--papers', type=Path)
a = a.parse_args()
page = (ROOT/'README.md').read_text(encoding='utf-8')
steps = rows(T/'the_steps.tsv')
day = {r['card']: date.fromisoformat(r['day']) for r in steps if r['card']}
need(len(steps) == 13, 'steps')
need((day['law_2027']-day['promise']).days == 94 and 'are 94 days' in page, '94 days')
need((day['in']-day['promise']).days == 16, '16 days')
d = rows(T/'the_30_duties.tsv')
D = [r for r in d if r['id'].startswith('D')]
K = ('ALREADY', 'PART', 'NOT', 'UNCLEAR')
one, two = (tuple(Counter(r[k] for r in D)[m] for m in K) for k in ('first_reader', 'second_reader_blind'))
need(len(D) == 30 and one == (13, 9, 3, 5) and two == (9, 12, 3, 6), 'duties '+str((one, two)))
for name, x, y in zip(('Did it before', 'In part, or only promised', 'Did not', 'No document either way'), one, two):
    need(f'| {name} | {x} | {y} |' in page, 'on the page: '+name)
need(sum(r['first_reader'] == r['second_reader_blind'] for r in D) == 22 and 'agree on 22 of the 30' in page, 'agreement')
need(all(r['first_reader'] == 'ALREADY' for r in D if r['second_reader_blind'] == 'ALREADY') and 'All nine of the second' in page, 'nine among the 13')
need(sum(r['id'].startswith('O') for r in d) == 6, 'duties of others')
need(len(rows(T/'the_15_sentences.tsv')) == 15 and len(rows(T/'what_it_asked_to_soften.tsv')) == 8 and len(rows(T/'the_other_companies.tsv')) == 5, 'a table')
for link in re.findall(r'\]\((?!https:)([^)#]+)\)', page):
    need((ROOT/link).is_file(), 'link '+link)
for r in rows(ROOT/'sources.tsv'):
    if a.papers:
        need(hashlib.sha256((a.papers/r['file']).read_bytes()).hexdigest() == r['sha256'], 'sum of '+r['file'])
if a.papers:
    for r in steps:
        need(plain(r['words']) in plain((a.papers/r['file']).read_text(encoding='utf-8', errors='replace')), 'not in its document: '+r['words'][:60])
    print('Every quotation of the steps stands in its document.')
import draw_card
need(ImageChops.difference(draw_card.draw(), Image.open(ROOT/'CARD.png').convert('RGB')).getbbox() is None, 'card')
print('count: PASS')
