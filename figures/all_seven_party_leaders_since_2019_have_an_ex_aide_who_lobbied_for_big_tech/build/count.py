"""python3 -IB build/count.py --check [--papers FOLDER] : counts the tables again, reads the page's numbers, draws the card again."""
import argparse
import csv
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parent.parent
T = ROOT/'tables'
SAYS = {'Chuck Schumer': r'schumer|shumer', 'Mitch McConnell': r'mcc?onn?ell', 'Nancy Pelosi': 'pelosi', 'Kevin McCarthy': 'mccarthy', 'John Thune': 'thune', 'Hakeem Jeffries': 'jeffries', 'Mike Johnson': 'mike johnson'}
WANT = {'Chuck Schumer': 11, 'Mitch McConnell': 11, 'Nancy Pelosi': 9, 'Kevin McCarthy': 7, 'John Thune': 3, 'Hakeem Jeffries': 2, 'Mike Johnson': 1}


def need(ok, what):
    if not ok:
        raise ValueError(what)


def rows(p):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def check(args):
    a, e, o = rows(T/'the_44_aides.tsv'), rows(T/'every_report.tsv'), rows(T/'openai_and_three_majority_leaders.tsv')
    people = {(r['leader'], r['former_aide']) for r in a}
    n = Counter(k for k, _ in people)
    need(n == WANT and len({p for _, p in people}) == 44, 'people '+str(dict(n)))
    side = Counter({(r['party'], r['former_aide']) for r in a} and [p for p, _ in {(r['party'], r['former_aide']) for r in a}])
    need(side == {'D': 22, 'R': 22}, 'parties '+str(side))
    for r in a:
        need(re.search(SAYS[r['leader']], r['old_job_as_the_form_prints_it'], re.I), 'leader not in the job: '+r['former_aide'])
        v = [x for x in e if (x['leader'], x['former_aide'], x['company']) == (r['leader'], r['former_aide'], r['company'])]
        need((len(v), min(x['year'] for x in v), max(x['year'] for x in v)) == (int(r['reports']), r['first_year'], r['last_year']), 'years: '+r['former_aide'])
    need(len({(x['former_aide'], x['company'], x['address']) for x in e}) == len(e) == sum(int(r['reports']) for r in a), 'reports')
    need(min(x['year'] for x in e) == '2007' and max(x['year'] for x in e) == '2025', 'first and last year')
    c = defaultdict(set)
    for r in a:
        c['TikTok or ByteDance' if r['company'] in ('TikTok', 'ByteDance') else r['company']].add(r['former_aide'])
    page, limits = [(ROOT/x).read_text(encoding='utf-8') for x in ('README.md', 'LIMITS.md')]
    need('By company, each person once: '+', '.join(f'{k} {len(v)}' for k, v in sorted(c.items(), key=lambda z: -len(z[1])))+'.' in page, 'companies '+str({k: len(v) for k, v in c.items()}))
    for k, v in WANT.items():
        need(re.search(rf'\| {k} \| \w+ \| \w+ \| \*\*{v}\*\* \|', page), 'not on the page: '+k)
    need('| **44** |' in page and '22 had worked for Democrats and 22 for Republicans' in page, 'sums on the page')
    for r in o:
        if r['report'] in ('Registration', 'January to March 2025', 'October to December 2025') and not r['old_job_as_the_form_prints_it'].startswith('('):
            need(r['old_job_as_the_form_prints_it'] in page and r['subject_line_beside_the_name'] in page and r['address'] in page, 'OpenAI: '+r['majority_leader'])
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    if args.papers:
        P = args.papers
        jobs, sat = rows(P/'old_jobs_in_the_register.tsv'), rows(P/'reports_in_the_register.tsv')
        said = {(r['lobbyist_id'], r['cp']) for r in jobs}
        num = defaultdict(set)
        for x in e:
            num[x['former_aide']].add(x['register_number_of_the_lobbyist'])
        for r in a:
            need(any((i, r['old_job_as_the_form_prints_it']) in said for i in num[r['former_aide']]), 'job not in the register: '+r['former_aide'])
        there = {(r['lobbyist_id'], r['filing_uuid']) for r in sat}
        for x in e:
            need((x['register_number_of_the_lobbyist'], x['address'].split('/')[-3]) in there, 'report not in the register: '+x['address'])
        act = (P/'openai_reports_in_the_register.txt').read_text(encoding='utf-8')+''.join(json.dumps(json.loads(z), ensure_ascii=False) for z in (P/'two_reports_of_akin_2026_q3.jsonl').read_text(encoding='utf-8').splitlines())
        for r in o:
            need(r['subject_line_beside_the_name'] in act and r['address'].split('/')[-3] in act and (r['old_job_as_the_form_prints_it'].startswith('(') or r['old_job_as_the_form_prints_it'] in act), 'OpenAI paper: '+r['report'])
        road = ' '.join((P/'roadmap_20240515.txt').read_text(encoding='utf-8').split())
        need('nine bipartisan AI Insight Forums in the fall of 2023' in road, 'roadmap')
        for r in rows(ROOT/'sources.tsv'):
            need(digest(P/r['file']) == r['sha256'], r['file'])
        print('Every job and every report stands in the copy of the register.')
    import draw_card
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        h, f = line.split('  ', 1)
        need(digest(ROOT/f) == h, f)
    print(f'{len(people)} people, 22 and 22, {len(a)} pairs of a person and a company, {len(e)} reports.')
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args())
    except (ValueError, KeyError) as exc:
        sys.exit('count: FAIL: '+str(exc))
