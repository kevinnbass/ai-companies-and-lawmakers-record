"""Counts everything on this page again and stops on the first difference.
python3 -IB build/count.py --check                  tables, days, page, card, manifest
python3 -IB build/count.py --check --papers FOLDER  also every quotation in its paper, and the papers' sums"""
import argparse
import csv
import datetime
import hashlib
import html
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT/'build'))


def need(ok, what):
    if not ok:
        raise SystemExit('count: FAIL '+what)


def rows(n):
    with (ROOT/n).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def flat(s):
    return re.sub(r'\s+', ' ', s.replace('\u2019', "'").replace('\u201c', '"').replace('\u201d', '"')).lower()


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


a = argparse.ArgumentParser()
a.add_argument('--check', action='store_true')
a.add_argument('--papers', type=Path)
a = a.parse_args()
page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
three = rows('tables/three_days.tsv')
days = [datetime.date.fromisoformat(r['day']) for r in three]
need((days[1]-days[0]).days == 63 and (days[2]-days[1]).days == 35, 'the days between')
need('63 days later' in page and '63 days later' in alt and '35 days after the letter' in page, 'the days on the page')
MONTH = {9: 'Sept.', 11: 'Nov.', 12: 'Dec.'}
need([r['card_day'] for r in three] == [f'{MONTH[d.month]} {d.day}, {d.year}' for d in days], 'the days on the card')

al, s = rows('tables/all_81_bodies.tsv'), rows('tables/the_20_sellers.tsv')
k = [sum(r['sells_a_check'] == v for r in al) for v in ('yes', 'unclear', 'no')]
need(len({r['body'] for r in al}) == 81 and k == [20, 16, 45], 'the 81: '+str(k))
need({r['body'] for r in s} == {r['body'] for r in al if r['sells_a_check'] == 'yes'}, 'the sellers')
n = {c: sum(r[c] == 'yes' for r in s) for c in ('warned', 'safety_money', 'asked_for_a_law', 'own_standard', 'member_of_pact_ai')}
need(n == {'warned': 5, 'safety_money': 8, 'asked_for_a_law': 2, 'own_standard': 2, 'member_of_pact_ai': 7}, str(n))
need([r['body'] for r in s if r['warned'] == r['safety_money'] == r['asked_for_a_law'] == 'yes'] == ['AIUC', 'Apollo Research'], 'all marks')
need(next(r for r in s if r['body'] == 'AIUC')['member_of_pact_ai'] == 'no', 'AIUC is no member')
for w in ('Of the 20: 5 warned', '8 got money', '2 asked themselves', '7 are members', '20 sell a check', '16 stayed unclear', "45 aren't sellers"):
    need(w in page, 'not on the page: '+w)
for r in s:
    need('| '+' | '.join([r['body'], r['what_it_sells'], r['warned'], r['safety_money'], r['asked_for_a_law'], r['member_of_pact_ai']])+' |' in page, 'row '+r['body'])

q = rows('tables/quotations.tsv')
have = [flat(r['words']) for r in q]
for w in ('mandates create the market.', 'certainty of demand', "voluntary approaches haven't produced enough demand", 'helps build a real market'):
    need(any(w in h for h in have) and w in flat(alt), 'the card says '+w)
for line in re.findall(r'^> (?!\*\*Who)(.+)$', page, re.M):
    for part in re.split(r'(?<=market\.) (?=as regulatory)', flat(line.replace('**', ''))):
        need(any(part in h for h in have), 'quoted without its row: '+part[:60])

if a.papers:
    text = {}
    for r in q:
        if r['file'] not in text:
            raw = (a.papers/r['file']).read_text(encoding='utf-8', errors='replace')
            if r['file'].endswith('.html'):
                raw = html.unescape(re.sub(r'<[^>]*>', '', re.sub(r'(?s)<(script|style)\b.*?</\1>', ' ', raw)))
            text[r['file']] = flat(raw)
        need(flat(r['words']) in text[r['file']], 'not in its paper: '+r['words'][:70])
    for r in rows('sources.tsv'):
        need(digest(a.papers/r['file']) == r['sha256'], 'another paper: '+r['file'])
    h = (a.papers/'CAH2025.tsv').read_text(encoding='utf-8', errors='replace')
    need(re.search(r'`202520260SB813`\t\d+\t2026-09-09 00:00:00\t`Approved by the Governor', h), 'the day of the law')
    for f, y in (('cais990_202511609349300741.xml', '2023'), ('cais990_202503219349323615.xml', '2024')):
        x = (a.papers/f).read_text(encoding='utf-8', errors='replace')
        need('<TaxYr>'+y+'</TaxYr>' in x and '<TitleTxt>COO</TitleTxt>' in x and 'Center for AI Safety' in x, 'the return for '+y)
    print(len(q), 'quotations stand in their papers.')

for link in re.findall(r'\]\((?!https?:|\.\./)([^)#]+)\)', page+limits):
    need((ROOT/link).is_file(), 'local link '+link)
from PIL import Image, ImageChops
import draw_card
im = draw_card.draw()
with Image.open(ROOT/'CARD.png') as c:
    need(c.size == im.size and ImageChops.difference(c.convert('RGB'), im).getbbox() is None, 'the card differs')
listed = set()
for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
    h, f = line.split('  ', 1)
    listed.add(f)
    need(digest(ROOT/f) == h, 'manifest: '+f)
need(listed == {str(p.relative_to(ROOT)) for p in ROOT.rglob('*') if p.is_file()}-{'MANIFEST.sha256'}, 'manifest: a file more or less')
print('count: PASS')
