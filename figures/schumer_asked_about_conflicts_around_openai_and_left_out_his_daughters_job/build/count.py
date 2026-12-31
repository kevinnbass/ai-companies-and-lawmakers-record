"""python3 -IB build/count.py --check [--papers FOLDER] : counts the tables again, reads the page's numbers and quotations, draws the card again."""
import argparse
import csv
import hashlib
import html
import re
import sys
from collections import Counter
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
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def plain(s):
    s = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?s)<(script|style).*?</\1>', ' ', s)))
    s = s.translate({0x2019: "'", 0x2018: "'", 0x201c: '"', 0x201d: '"', 0xa0: ' '})
    return ' '.join(s.split())


def his_turns(t):
    p = re.split(r"\n\s*((?:Mr|Mrs|Ms|Miss)\. [A-Z][A-Za-z'-]+(?: of [A-Za-z ]+)?\.|The (?:PRESIDING OFFICER|PRESIDENT)[^.]*\.)", t)
    return ' '.join(b for a, b in zip(p[1::2], p[2::2]) if 'SCHUMER' in a.upper())


def check(args):
    s, out, reg = rows(T/'the_40_statements.tsv'), rows(T/'left_out_of_the_count.tsv'), rows(T/'amazon_in_the_city_register.tsv')
    floor = sum(r['kind'].startswith('Senate floor') for r in s)
    ai, job = [sum(r[k] == 'yes' for r in s) for k in ('names OpenAI', 'names her job')]
    need((len(s), floor, ai, job) == (40, 19, 1, 0), f'statements {len(s)}, floor {floor}, OpenAI {ai}, job {job}')
    need((min(r['day'] for r in s), max(r['day'] for r in s)) == ('2026-09-09', '2026-12-23'), 'days')
    votes = sum(r['kind'].startswith('roll call') for r in out)
    need((len(out)-votes, votes) == (4, 10), 'bills and votes')
    need(len({r['address'] for r in s}) == 40, 'an address twice')
    reports = Counter(r['year'] for r in reg if 'periodic_id=' in r['record'])
    need(reports == {str(y): 6 for y in range(2020, 2026)} and len({re.search(r'periodic_id=(\d+)', r['record'])[1] for r in reg if 'periodic_id=' in r['record']}) == 36, 'reports '+str(reports))
    need(sum(r['year'] == '2026' for r in reg) == 1 and all('Jessica Schumer' in r['named for Amazon'] and r['client'] == 'Amazon.com Services LLC' for r in reg), 'register')
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    for w in ("# Schumer asked about conflicts around OpenAI. He left out his daughter's job.\n", '| **Together** | **40** |', '| Name her job | **0** |', '| 19 |', '| 21 |', '36 reports'):
        need(w in page, 'not on the page: '+w)
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    if args.papers:
        P = args.papers
        read = lambda n: (P/n).read_text(encoding='utf-8', errors='replace')
        letter = re.sub(r'(?<=[a-z."\]])\d\d?(?= )', '', plain(read('letter_doj_20261220.txt')))
        for q in ("would also be a major investor in the perpetrator—OpenAI. NVIDIA invested $30 billion in a March 2026 OpenAI financing round", 'also may distort incentives for companies', 'pose a conflict of interest impeding serious incident investigation'):
            need(q in letter and q in plain(page), 'letter: '+q)
        for n in ('letter_doj_20261220.txt', 'release_20261221.html'):
            need(not re.search(r'(?i)jessica|daughter|\brelatives?\b', plain(read(n))), 'she stands in '+n)
        for n, q in (('press_conference_20261218.html', 'Of these, putting guardrails on AI must be our highest priority.'), ('prospect_20261218.html', 'who in October left Amazon and began working as a New York–based lobbyist for OpenAI'), ('prospect_20260911.html', 'Schumer was hired for Northeast operations at the state level'), ('prospect_20260911.html', 'oversee policy and partnerships across the Northeast'), ('prospect_20260811.html', 'has worked at Amazon since 2020'), ('examiner_20260907.html', "is said to be joining OpenAI to handle the company's government outreach and partnerships in the Northeast"), ('senate_disclosure_instructions_2026.txt', 'You are not required to report earned income for your dependent children.')):
            need(q in plain(read(n)), n+': '+q)
        for r in rows(P/'files_of_the_40.tsv'):
            t = read('statements/'+r['file'])
            t = his_turns(t) if r['file'].startswith('C') else t
            need(len(t) > 900, 'nearly empty: '+r['file'])
            row = s[int(r['number'])-1]
            need(bool(re.search(r'\bOpen ?AI\b', t)) == (row['names OpenAI'] == 'yes'), 'OpenAI: '+r['file'])
            need(not re.search(r'(?i)\bjessica\b|\bdaughters?\b', t) or row['day'] == '2026-12-06', 'her name: '+r['file'])
        for r in rows(ROOT/'sources.tsv'):
            if r['file']:
                need(digest(P/r['file']) == r['sha256'], r['file'])
        print('Every quotation stands in its paper. No text of the 40 names the job.')
    import draw_card
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        h, n = line.split('  ', 1)
        need(digest(ROOT/n) == h, n)
    print('40 statements, 19 of them on the Senate floor; 1 names OpenAI, 0 name the job. Register: 36 reports, 2020 to 2025.')
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args())
    except (ValueError, KeyError) as exc:
        sys.exit('count: FAIL: '+str(exc))
