"""Check the tables, the page, the card and all pixels. --papers FOLDER compares with the saved sources: the Clerk's list, Wikipedia, the notices of the PACs."""
import argparse
import csv
import hashlib
import html
import re
import sys
import unicodedata
import xml.etree.ElementTree as X
from collections import defaultdict
from datetime import date
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
import draw_card__v3
ROOT = Path(__file__).resolve().parent.parent
TITLE = 'AI company staff gave new Democrats $4.3 million, new Republicans under $7,000.'
COL = {'anthropic': 'people at Anthropic', 'openai': 'people at OpenAI', 'google': 'people at Google', 'meta': 'people at Meta'}
SAFE = draw_card.SAFE
FOUR = draw_card.FOUR


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def plain(t):
    return unicodedata.normalize('NFKD', html.unescape(t)).encode('ascii', 'ignore').decode().lower()


def rows(p):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def near(a, b):
    return abs(a-b) < .006


def check(args):
    R, S, A, G, Z, Q = [draw_card.table(n) for n in ('the_118', 'sums_by_employer', 'ads', 'gift_lines', 'gift_sums_safety_groups', 'safety_groups')]
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT__v3.txt')]
    m = {r['member']: r for r in R}
    kind = defaultdict(int)
    for r in R:
        kind[r['party'], r['chamber']] += 1
    need(dict(kind) == {('Democrat', 'House'): 74, ('Republican', 'House'): 33, ('Democrat', 'Senate'): 10, ('Republican', 'Senate'): 1} and len(m) == 118, 'the members')
    # every line again
    g, seen = defaultdict(float), set()
    for r in G:
        k = (r['file number'], r['line id'], r['date'], r['dollars'], r['member'], r['company'], r['basis'])
        need(k not in seen or r['basis'].startswith('REFUND'), 'a line stands twice: '+' '.join(k))
        seen.add(k)
        need('2025-01-01' <= r['date'] <= '2026-11-23', 'a day outside the count')
        need(r['member'] in m, 'a line of somebody else')
        g[r['member'], r['company']] += float(r['dollars'])
    safe, ads = defaultdict(float), defaultdict(float)
    for r in Z:
        need(near(max(float(r['in the campaign reports']), float(r['in the reports of the platforms']))-float(r['sent back']), float(r['counted'])), 'a safety line')
        safe[r['member']] += float(r['counted'])
    for r in A:
        ads[r['member'], r['side']] += float(r['dollars, final reports'])
    for n, r in m.items():
        for c, h in COL.items():
            need(near(g[n, c], float(r[h])), f'the lines give another sum: {n}, {c}')
        need(near(sum(float(r[h]) for h in COL.values()), float(r[FOUR])), 'the four: '+n)
        need(near(safe[n], float(r[SAFE])), 'safety groups: '+n)
        for z in ('for', 'against'):
            need(near(ads[n, z], float(r[f'ads {z} the member'])), f'ads {z}: {n}')
        usd = [draw_card.usd(r[h]) for h in [*COL.values(), FOUR, SAFE, 'ads for the member', 'ads against the member']]
        need(f"| {n} | {r['seat']} | {usd[0]} | {usd[1]} | {usd[2]} | {usd[3]} | **{usd[4]}** | {usd[5]} | {usd[6]} | {usd[7]} |" in page, 'the row on the page: '+n)
    for r in S:
        h = {'Anthropic': COL['anthropic'], 'OpenAI': COL['openai'], 'Google': COL['google'], 'Meta': COL['meta'], FOUR: FOUR}.get(r['employer'], SAFE)
        q = [float(x[h]) for x in R if x['party'] == r['party of the members']]
        need(abs(sum(q)-float(r['dollars'])) < .02 and sum(v > 0 for v in q) == int(r['with gifts']) and len(q) == int(r['new members']), 'the sums: '+r['employer'])
        need(draw_card.usd(r['dollars']) in page, 'a sum on the page: '+r['employer'])
    need(near(sum(float(r['dollars']) for r in Q), sum(safe.values())) or abs(sum(float(r['dollars']) for r in Q)-sum(safe.values())) < .1, 'the safety groups')
    tot = {p: sum(float(r[FOUR]) for r in R if r['party'] == p) for p in ('Democrat', 'Republican')}
    need(round(tot['Democrat']/1e6, 1) == 4.3 and 0 < tot['Republican'] < 7000, 'the title')
    need(round(100*tot['Democrat']/sum(tot.values()), 1) == 99.8, 'the share of the Democrats')
    for v in tot.values():
        need(f'**{draw_card.usd(v)}**' in page, 'a total on the page')
    who = {p: {r['giver'] for r in G if m[r['member']]['party'] == p} for p in tot}
    need(len(who['Republican']) == 8 and 4800 < len(who['Democrat']) < 4900 and f"{len(who['Democrat']):,} people gave to the Democrats, 8 to the Republicans" in page, 'the givers')
    way = [r for r in G if 'WAYMO' in r['employer as written'].upper()]
    alph = [r for r in G if 'ALPHABET' in r['employer as written'].upper()]
    need(all(r['company'] == 'google' for r in way+alph) and f"Alphabet ({draw_card.usd(sum(float(r['dollars']) for r in alph))}) and Waymo ({draw_card.usd(sum(float(r['dollars']) for r in way))})" in page, 'Alphabet and Waymo')
    left = {r['giver'] for r in G if m[r['member']]['party'] == 'Democrat' and 'WAYMO' not in r['employer as written'].upper()}
    need(f'Without Waymo {len(left):,} people gave to the Democrats' in page and len(left) > 4700, 'the givers without Waymo')
    first = defaultdict(float)
    for r in G:
        if r['date'] <= '2026-11-03':
            first[r['member']] += float(r['dollars'])
    need(sum(first[r['member']] > .01 for r in R if r['party'] == 'Democrat') == 80, 'by Election Day')
    rep = sorted((float(r[FOUR]), r['member']) for r in R if r['party'] == 'Republican')
    need(sum(v == 0 for v, n in rep) == 26 and rep[-1][1] == 'Marty J. Jackley' and rep[-2][0] == 500 and min(v for v, n in rep if v) == 5, 'the Republicans')
    lead = sum(safe[n] for n in ('Scott Wiener', 'Manny Rutinel'))/sum(safe.values())
    need(round(lead*100) == 79 and '79% of their money' in page, 'the two sponsors')
    big = sum(float(r[COL[c]]) for r in R for c in ('google', 'meta'))/sum(tot.values())
    need(.5 < big < .53, 'Google and Meta')
    need('30 of the Republicans who sat in the Senate' in page and '30 senators' in limits and '29 ' not in limits, 'the 30 senators in words')
    old = draw_card.table('republicans_already_in_the_senate')
    need(len({r['senator'] for r in old}) == 30 and all(float(r['dollars from people at Anthropic']) > 0 for r in old), 'the 30 senators')
    late = defaultdict(float)
    for r in G:
        if r['date'] == '2026-11-13' and r['company'] == 'anthropic':
            late[r['giver'], r['member']] += float(r['dollars'])
    one = max({a for a, b in late}, key=lambda x: sum(1 for a, b in late if a == x))
    need([v for (a, b), v in late.items() if a == one] == [7000.0]*73 and '73 of these Democrats, $511,000' in page, 'the 73')
    his = defaultdict(float)
    for r in G:
        if r['giver'] == one:
            his[r['member']] += float(r['dollars'])
    need(sum(float(r[FOUR])-his[r['member']] > .01 for r in R if r['party'] == 'Democrat') == 80 and '80 of the 84 would' in page, 'without the one person')
    need(sum(g[r['member'], 'anthropic']-his[r['member']] > .01 for r in R if r['party'] == 'Democrat') == 60 and 'only 60 of the 84' in page and sum(his.values()) == 588000 and sum(v > .01 for v in his.values()) == 81 and '$588,000 to 81' in page, 'without the one person, Anthropic')
    two = {p: sum(float(r[COL[c]]) for r in R if r['party'] == p for c in ('anthropic', 'openai')) for p in tot}
    need(draw_card.usd(two['Democrat']) in page and two['Republican'] == 0, 'Anthropic and OpenAI alone')
    house = {p: sum(float(r[FOUR]) for r in R if r['party'] == p and r['chamber'] == 'House') for p in tot}
    need(all(draw_card.usd(v) in page for v in house.values()), 'the House alone')
    need(page.startswith('# '+TITLE+'\n') and alt.startswith('Title: '+TITLE), 'headline or ALT')
    known = {draw_card.usd(r[h]) for r in R for h in [*COL.values(), FOUR, SAFE]} | {draw_card.usd(r['dollars']) for r in S} | {'$500'}
    for x in re.findall(r'\$[\d,]*\d(?![\d.]| million)', alt.replace(TITLE, '')):
        need(x in known, 'the description has a sum that is in no table: '+x)
    pfa = "Anthropic announced $20 million for Public First Action on Feb. 12, 2026, and another $20 million on July 21. It says that its money can't be used to influence elections."
    need(pfa in page and 'Public First' not in alt+limits, 'the two sentences on Public First Action')
    for w in (page, limits, alt):
        need(not re.search(r'\b(bought|bribed|coordinated|lied|(?<!at )Anthropic gave)\b', w), 'says too much')
    for w in ("It's the money of the people who work there, not of the companies", 'Only newcomers are counted', '$59,500', '$63,000', 'joint fund', 'November 23, 2026'):
        need(w in page, 'a limit is missing: '+w)
    for r in rows(ROOT/'sources.tsv'):
        if r['address'].startswith('tables/'):
            need(digest(ROOT/r['address']) == r['sha256'], r['file'])
        elif args.papers:
            need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        new = {}
        for x in X.parse(args.papers/'clerk_members_elect_20261217.xml').getroot().find('members'):
            i, d = x.find('member-info'), x.findtext('statedistrict')
            if (i.findtext('prior-congress') or '').strip() in ('', '0') and d[:2] not in ('AS', 'DC', 'GU', 'MP', 'PR', 'VI'):
                new[d[:2]+('-'+str(int(d[2:])) if d[2:] != '00' else ' at large')] = ({'D': 'Democrat', 'R': 'Republican'}[i.findtext('party')], i.findtext('lastname'))
        need(new == {r['seat']: (r['party'], r['on the card as']) for r in R if r['chamber'] == 'House'}, 'the list of the Clerk')
        w = plain((args.papers/'wikipedia_new_members_120th.html').read_text(encoding='utf-8'))
        out = [n for n, r in m.items() if plain(r['on the card as'].split()[-1]) not in w]
        need(out == ['Mark Tedford'] and 'mark tedford' in plain((args.papers/'wikipedia_120th_congress.html').read_text(encoding='utf-8')), 'Wikipedia lacks '+str(out))
        two = rows(args.papers/'second_search.tsv')
        need(sum(r['what became of it'] == 'added' for r in two) == 6 and sum(r['party'] == 'R' for r in two) > 10, 'the second search')
        for r in two:
            ours = [x for x in G if x['member'] == r['member'] and int(float(x['dollars'])) == int(r['whole dollars']) and abs((date.fromisoformat(x['date'])-date.fromisoformat(r['date'])).days) <= 10]
            need(ours or r['what became of it'].startswith('left out'), 'a gift of the second search is missing: '+r['member']+' '+r['date'])
        sen = {r['senator']: r['dollars'] for r in rows(args.papers/'the_100_senators_december_2026.tsv') if r['party'] == 'R' and float(r['dollars']) > 0}
        need(sen == {r['senator']: r['dollars from people at Anthropic'] for r in old}, 'the 30 senators')
        need('The act repeals and reenacts those provisions' in (args.papers/'colorado_sb26_189.html').read_text(encoding='utf-8', errors='replace'), 'Colorado 2026')
        three = rows(args.papers/'third_search.tsv')
        add = [r for r in three if r['what became of it'].startswith('added')]
        ours = {(r['file number'], r['line id'], r['member'], r['company'], r['dollars']) for r in G}
        need(len(add) == 80 and all((r['file number'], r['line id'], r['member'], r['company'], r['dollars']) in ours for r in add), 'the third search')
        plus = [float(r['dollars']) for r in add if float(r['dollars']) > 0]
        need(f'{len(plus)} more gifts, ${sum(plus):,.0f}' in page, 'the third search on the page')
        need({r['party'] for r in three} == {'D'} and {r['company'] for r in three} == {'google', 'meta'} and len({r['member'] for r in add}) == 11, 'who is in the third search')
        nt = defaultdict(float)
        for r in rows(args.papers/'ads_first_notices.tsv'):
            nt[r['member'], r['side'], r['committee'].lower()] += float(r['dollars'])
        same = 0
        for r in A:
            v = nt[r['member'], r['side'], r['committee'].lower()]
            need(near(v, float(r['dollars, first notices'])), 'the notices: '+r['member'])
            same += abs(v-float(r['dollars, final reports'])) < 1
        need(f'for {same} of the {len(A)} lines' in page, 'how many notices agree')
        print(f'{len(new)} new House members as on the list of the Clerk; Wikipedia has {len(m)-len(out)} of 118 on its list and the last on its page of the Congress; {same} of {len(A)} ad sums are the same in the first notices.')
    print(f'{len(G):,} lines add up to {draw_card.usd(tot["Democrat"])} and {draw_card.usd(tot["Republican"])}.')
    for link in re.findall(r'\]\((?!https?:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for n, im in [*draw_card.pictures(), *draw_card__v3.pictures()]:
        with Image.open(ROOT/n) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+n)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        a, n = line.split('  ', 1)
        need(digest(ROOT/n) == a, n)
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
