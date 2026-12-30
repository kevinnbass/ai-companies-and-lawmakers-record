"""Counts the ten numbers again from tables/, holds page, ALT and card lines against them and compares all pixels. --papers FOLDER also counts from the source files and finds the quoted words."""
import argparse
import csv
import hashlib
import re
import sys
from decimal import Decimal as D
from pathlib import Path
from PIL import Image, ImageChops
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent


def need(ok, what):
    if not ok:
        raise ValueError(what)


def rows(p):
    with open(p, encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def total(rs, k):
    return sum(D(r[k] or '0') for r in rs)


def dot(s):
    return s if s.endswith('.') else s+'.'


def middle(v):
    return sorted(v)[len(v)//2]


def share(r):
    return 100*D(r['from_nonprofits_without_names'])/D(r['money_from_outside'])


def words(p):
    return re.sub(r'\s+', ' ', p.read_text(encoding='utf-8', errors='replace'))


def count():
    t = {p.stem: rows(p) for p in (ROOT/'tables').glob('*.tsv')}
    h = t['01_new_members_of_the_house']
    dem, rep = [[r for r in h if r['party'] == k] for k in 'DR']
    has = [r for r in dem if D(r['dollars_from_people_at_anthropic']) > 0]
    need((len(has), len(dem), sum(D(r['dollars_from_people_at_anthropic']) > 0 for r in rep), len(rep)) == (74, 74, 0, 33), 'number 1')
    need((sum(r['that_one_person_gave_on_nov_13_2026'] == 'yes' for r in dem), sum(D(r['dollars_without_one_person']) > 0 for r in dem)) == (73, 51), 'number 1, the one person')
    w = [r for r in t['07_water_tests'] if r['conclusion'] != 'N/A']
    need((len(t['07_water_tests']), len(w), sum(r['conclusion'] == 'Unsafe for drinking' for r in w)) == (20, 19, 19), 'number 7')
    need(sum(r['e_coli'] == 'Unacceptable level' for r in w) == 15, 'number 7, E. coli')
    c = {r['day']: sum(D(r[k]) for k in list(r)[1:]) for r in t['05_contracts_for_computing']}
    need((c['December 31, 2025'], c['November 18, 2026']) == (D('104.8'), D('870.7')), 'number 5')
    g = t['03_gifts_of_two_donors']
    by = {s: total([r for r in g if r['side'] == s], 'dollars') for s in {r['side'] for r in g}}
    need(len(g) == 102 and total(g, 'dollars') == 157410830 and by == {'Democratic': 152098100, 'not shown by ads': 5312730}, 'number 3')
    need(total([r for r in g if 'Republicans for Clinton' in r['committee']], 'dollars') == 1000000 or total([r for r in g if r['committee'].startswith('R4C16')], 'dollars') == 1000000, 'number 3, Republicans for Clinton')
    s = t['02_senators']
    need((len(s), sum(int(r['former_aides_ai_and_tech']) > 0 for r in s), sum(int(r['former_aides_drugmakers']) > 0 for r in s)) == (100, 54, 43), 'number 2')
    u = t['08_usaid_by_year']
    need(len(u) == 25 and total(u, 'direct_administrative_costs') == 51653141883 and total(u, 'water_supply_and_sanitation')+total(u, 'basic_education') == 20089635645, 'number 8')
    n = t['04_super_pac_networks']
    pf = [r for r in n if r['network'] == 'Public First'][0]
    big = [r for r in n if D(r['money_from_outside']) >= 20000000]
    need((len(n), round(share(pf), 1), round(middle([share(r) for r in n]), 1), len(big), round(middle([share(r) for r in big]), 1), sum(share(r) > share(pf) for r in n)) == (155, D('84.6'), D('7.3'), 43, D('24.4'), 12), 'number 4')
    b = t['09_gates_grants']
    dc, asia = [[r for r in b if r['group'] == k] for k in ('Washington', 'Asia')]
    need((len(dc), total(dc, 'dollars_committed'), len(asia), total(asia, 'dollars_committed'), len({r['country'] for r in asia})) == (4154, 12352438960, 2779, 7100190197, 31), 'number 9')
    a = t['06_state_laws']
    need((len({(r['state'], r['bill'], r['became_law']) for r in a}), sum(r['state'] == 'California' for r in a), sum(r['state'] == 'Puerto Rico' for r in a), sum(r['times_it_says_artificial_intelligence'] == '1' for r in a)) == (249, 41, 4, 70), 'number 6')
    f = t['10_founders']
    need(len(f) == 7 and total(f, 'shares_after_the_offering') == 1673460594 and round(total(f, 'shares_after_the_offering')*D('0.8')*83) == 111117783442 and round(total(f, 'shares_after_the_offering')*D('0.8')*D('157.05')/10**9) == 210, 'number 10')
    k = t['the_ten']
    say = [('74 of 74', '0 of 33. One person gave to 73'), ('54 of 100', '43'), ('$157 million', '$0'), ('85%', '7%. Typical large one: 24%'), ('$870+ billion', '$105 billion'), ('245+', '41'), ('19 of 19', '$23 million. Jacobabad, Pakistan, Nov. 2024'), ('$52 billion', '$20 billion'), ('$12 billion', '$7 billion'), ('$111 billion', '$92 billion left')]
    need([r['number'] for r in k] == [x for x, _ in say] and all(y in r['second_line'] for r, (_, y) in zip(k, say)), 'a line of the card')
    return k


def pages(k):
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# Ten numbers to keep from 2026\n'), 'headline')
    need(all(f"| **{r['number']}** | {dot(r['line'])} {r['second_line']} |" in page and r['public_page'] in page and f"{r['number']} {dot(r['line'])} {r['second_line']}." in alt for r in k), 'a number on the page or in the description')
    for x in ('$870.7 billion against $104.8 billion', '$157,410,830 in 102', '$51,653,141,883 against $20,089,635,645', '84.6%, 7.3% and 24.4%', '$12,352,438,960 against $7,100,190,197', '245 from the states, 249 with Puerto Rico, 41', '50 of the 74 had', '$900.9 billion', '15 of the 19 had', '$7.67 billion', '$110.9 billion', '50.1% of the votes', '$111,117,783,442', 'it is 51 of 74', '$5,312,730', '70 of the 249', '12 of the 155', 'the close of December 24, 2026 it was $210 billion'):
        need(x in page, 'the page lacks: '+x)
    need(limits.count('\n- **') == 15, 'a limit is missing')
    need(all(x in draw_card.FOOT for x in ('list Anthropic', 'signed, not paid', '$1 million went to Republicans for Clinton', '8 and 9: committed', 'not binding')), 'the foot of the card')
    need(all(x in alt for x in (draw_card.FOOT, draw_card.QUESTION, draw_card.ANSWER)), 'the description of the card')
    need(not re.search(r'/(home|mnt)/', page+limits+alt+(ROOT/'sources.tsv').read_text(encoding='utf-8')), 'a path of a computer')


def papers(folder):
    P = Path(folder)
    for r in rows(ROOT/'sources.tsv'):
        need(hashlib.sha256((P/r['file']).read_bytes()).hexdigest() == r['sha256'], 'changed source: '+r['file'])
    for n, ws in {'02_oig_audit.txt': ('$23 million for the construction of a Jacobabad',), '10_prospectus.txt': ('pledged to dedicate 80% of their personal equity', 'approximately $313.8 billion with terms', '$451.2 billion , respectively', 'approximately $105.7 billion', 'The initial public offering price per share is $83.00', 'voluntary, revocable expressions', 'do not constitute legally binding obligations', 'to philanthropic causes', 'approximately $900.9 billion , substantially all of which is related to compute and infrastructure', 'their voting control through the Founder LLC will remain unchanged', 'equals 50.1% of the total voting power', 'equal to at least 2% of the shares of Class A common stock held by such original co-founder'), '10_gates_fact_sheet.txt': ('Foundation Trust Endowment as of June 30, 2026 : $92 billion', 'Total charitable distributions since inception (through Q4 2025): $110.9 billion'), '05_crs_report.html': ('including when those employees are working to oversee a project activity', 'is considered a project cost'), '10_quotations.tsv': (draw_card.QUESTION, draw_card.ANSWER, "why I've always advocated for responsible and thoughtful regulation of the technology"), '08_page.md': ('$7.67 billion | $7.10 billion | 1.08',), '05_page.md': ()}.items():
        x = words(P/n)
        for w in ws:
            need(w in x, 'not in '+n+': '+w)
    aides = {r['senator'] for r in rows(P/'06_aides.tsv') if r['industry'] == 'tech' and r['office'] != 'committee'}
    need(len(aides) == 54, 'number 2 from the former aides')
    n = rows(P/'01_new_democrats.tsv')
    need((len(n), sum(r['first_gift'] <= '2026-11-03' for r in n)) == (74, 50), 'number 1 by Election Day')
    g = [r for r in rows(P/'01_five_companies.tsv') if D(r['google']) > 0]
    need([sum(r['party'] == k for r in g) for k in ('Democratic', 'Republican')] == [67, 4], 'number 1, Google')
    s = {r['us_sector_name']: D(r['obligations_usd']) for r in rows(P/'05_sectors.tsv')}
    need(s['Direct Administrative Costs'] == 51653141883 and s['Water Supply and Sanitation']+s['Basic Education'] == 20089635645, 'number 8 from the sectors')
    need(sum(D(r['dollars']) for r in rows(P/'04_committees.tsv')) == 157410830, 'number 3 from the committees')
    need(sum(int(r['laws']) for r in rows(P/'09_states_count.tsv')) == 249, 'number 6 from the states')
    _, rest = (P/'08_gates_list_20261215.csv').read_text(encoding='utf-8-sig').split('\n', 1)
    whole = list(csv.DictReader(rest.splitlines()))
    asia = {r['country'] for r in rows(ROOT/'tables/09_gates_grants.tsv') if r['group'] == 'Asia'}
    dc = sum(D(r['AMOUNT COMMITTED'].replace(',', '')) for r in whole if r['GRANTEE STATE'] == 'District of Columbia')
    al = sum(D(r['AMOUNT COMMITTED'].replace(',', '')) for r in whole if r['GRANTEE COUNTRY'] in asia)
    need((len(whole), dc, al) == (42864, 12341998384, 7134408930), 'number 9 from the newer list')
    print('papers: every source unchanged, numbers 2, 3, 6, 8 and 9 counted a second way, the quoted words found')


def manifest():
    for l in (ROOT/'MANIFEST.sha256').read_text(encoding='utf-8').splitlines():
        h, n = l.split('  ', 1)
        need(hashlib.sha256((ROOT/n).read_bytes()).hexdigest() == h, 'changed file: '+n)


def pixels():
    for n, p in draw_card.pictures():
        with Image.open(ROOT/n) as old:
            need(old.size == p.size and ImageChops.difference(old.convert('RGB'), p).getbbox() is None, 'Image differs: '+n)


if __name__ == '__main__':
    a = argparse.ArgumentParser()
    a.add_argument('--check', action='store_true')
    a.add_argument('--papers')
    a.add_argument('--no-pixels', action='store_true', help='tables and words only')
    o = a.parse_args()
    try:
        pages(count())
        if o.papers:
            papers(o.papers)
        if not o.no_pixels:
            pixels()
        manifest()
    except (ValueError, KeyError, IndexError, OSError) as e:
        print('count: FAIL —', e)
        sys.exit(1)
    print('count: PASS')
