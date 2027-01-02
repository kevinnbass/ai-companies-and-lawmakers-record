"""Checks the page against its table, and both cards against a fresh drawing.
count.py --check                   needs this folder alone
count.py --check --papers FOLDER   FOLDER holds OpenAI's seven PDFs under the file names of sources.tsv; needs pdftotext
count.py --write --papers FOLDER   writes the table from the PDFs"""
import argparse
import csv
import hashlib
import re
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from PIL import Image, ImageChops
import draw

KINDS = ('Non-Content', 'Content', 'Emergency')
MONTHS = {'h1': ('January', 'June'), 'h2': ('July', 'December')}


def need(ok, what):
    if not ok:
        raise ValueError(what)


def tsv(name):
    with (ROOT/name).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def plain(s):
    for a, b in (('’', "'"), ('“', '"'), ('”', '"')):
        s = s.replace(a, b)
    return ' '.join(re.sub('[\u202a-\u202e\u200b]', '', s).split())


def run(*a):
    return subprocess.run(['pdftotext', *a, '-'], check=True, capture_output=True).stdout.decode()


def by_line(f):
    """the three rows of the printed table, from the text laid out in lines"""
    t, out = re.sub('[\u202a-\u202e\u200b]', '', run('-layout', '-f', '1', '-l', '1', str(f))), {}
    for k in KINDS:
        m = re.findall(rf'(?m)^\s*{k} Requests\s+(\d+)\s+(\d+)\s+(\d+)\s*$', t)
        need(len(m) == 1, f'{f.name}: row {k}')
        out[k] = tuple(map(int, m[0]))
    return out


def by_place(f):
    """the same rows from the place of each word on the page; the columns are told apart by their x"""
    w = [(float(x), float(y), t) for x, y, t in re.findall(r'<word xMin="([\d.-]+)" yMin="([\d.-]+)"[^>]*>(.*?)</word>', run('-bbox', '-f', '1', '-l', '1', str(f)))]
    out = {}
    for x, y, t in w:
        line = sorted(q for q in w if abs(q[1]-y) < 4)
        n = [int(q[2]) for q in line if q[2].isdigit() and q[0] > x]
        if t in KINDS and len(n) == 3:
            need(t not in out, f'{f.name}: {t} twice')
            out[t] = tuple(n)
    return out


def read(papers):
    """the table of this page, out of the seven reports"""
    out = []
    for s in tsv('sources.tsv'):
        f = papers/s['file']
        need(digest(f) == s['sha256'], 'paper changed: '+s['file'])
        a, t = by_line(f), plain(run('-layout', str(f)))
        need(a == by_place(f), 'the two readings differ: '+s['file'])
        first, last = MONTHS[s['file'][11:13]]
        year = s['file'][7:11]
        need(f'{first} - {last} {year}' in t and f'between {first} {year} and {last} {year}' in t, 'half-year: '+s['file'])
        m = re.findall(rf'For the period of {first} {year} through {last} {year}, the total number of all national security process \(including NSLs and requests under FISA\) that OpenAI received was (\d+-\d+)\.', t)
        need(len(m) == 1, 'national security: '+s['file'])
        n, c, e = (a[k] for k in KINDS)
        out.append({'half_year': f'{first} to {last} {year}', 'requests': n[0]+c[0]+e[0], 'non_content_requests': n[0], 'content_requests': c[0], 'emergency_requests': e[0],
                    'data_disclosed': n[1]+c[1]+e[1], 'non_content_data_disclosed': n[1], 'content_data_disclosed': c[1], 'emergency_data_disclosed': e[1],
                    'non_content_accounts': n[2], 'content_accounts': c[2], 'emergency_accounts': e[2], 'us_national_security_requests': m[0], 'file': s['file'], 'address': s['address']})
    return [{k: str(v) for k, v in r.items()} for r in out]


def check(papers):
    page, limits = [plain((ROOT/n).read_text(encoding='utf-8')) for n in ('README.md', 'LIMITS.md')]
    T, Q, S = tsv('tables/openai_requests_by_half_year.tsv'), tsv('tables/exact_words.tsv'), tsv('sources.tsv')
    need(len(T) == len(S) == 7, 'seven half-years')
    for r, s in zip(T, S):
        need(r['file'] == s['file'] and r['address'] == s['address'], 'source of '+r['half_year'])
        for a, b in (('requests', '{}_requests'), ('data_disclosed', '{}_data_disclosed')):
            need(int(r[a]) == sum(int(r[b.format(k)]) for k in ('non_content', 'content', 'emergency')), f"sum {a}, {r['half_year']}")
        row = f"| [{r['half_year']}]({r['address']}) | {r['requests']} | {r['non_content_requests']} | {r['content_requests']} | {r['emergency_requests']} | {r['data_disclosed']} | {r['us_national_security_requests']} |"
        need(row in page, 'row on the page: '+r['half_year'])
    v, new = [int(r['requests']) for r in T], T[-1]
    times = [b/a for a, b in zip(v, v[1:])]
    given, total = int(new['data_disclosed']), v[-1]
    for s in (f'between {min(times):.1f} and {max(times):.1f} times as many as in the half-year before',
              f'{given} of the {total} cases, {100*given/total:.0f}%',
              f"{new['non_content_data_disclosed']} of {new['non_content_requests']} requests for other data, {new['content_data_disclosed']} of {new['content_requests']} requests for content and {new['emergency_data_disclosed']} of {new['emergency_requests']} emergency requests"):
        need(s in page, 'not on the page: '+s)
    low, high = map(int, new['us_national_security_requests'].split('-'))
    low0, high0 = map(int, T[0]['us_national_security_requests'].split('-'))
    need(f'between {v[0]+low0} and {v[0]+high0} for January to June 2023 and between {total+low:,} and {total+high:,} for January to June 2026' in limits, 'with the national security requests')
    need(f"{new['non_content_accounts']}, {new['content_accounts']} and {new['emergency_accounts']}" in limits, 'accounts')
    for q in Q:
        need(plain(q['exact_words']) in page+limits, 'quotation: '+q['what'])
    for name, title in (('ALT.txt', draw.TOP), ('ALT__v2.txt', draw.TOP_V2)):
        alt = plain((ROOT/name).read_text(encoding='utf-8'))
        for s in [*draw.words(new, title), *(f"{r['half_year']}: {r['requests']}" for r in T)]:
            need(plain(s) in alt, name+': '+s)
    need(alt.replace('"', "'") in page.replace('"', "'"), 'the words under the picture')
    for s in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/s).is_file(), 'local link '+s)
    for name, title in (('CARD.png', draw.TOP), ('CARD__v2.png', draw.TOP_V2)):
        with Image.open(ROOT/name) as saved:
            im = draw.card(title)
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, name+' differs from a fresh drawing')
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        h, f = line.split('  ', 1)
        need(digest(ROOT/f) == h, 'manifest: '+f)
    if papers:
        need(read(papers) == T, 'the table differs from the reports')
        for q in Q:
            need(plain(q['exact_words']) in plain(run('-layout', '-f', q['page'], '-l', q['page'], str(papers/q['file']))), 'not in the report: '+q['what'])
        print(f'All {len(T)*10} numbers and ranges and {len(Q)} quotations stand in the seven reports.')
    print('The cards, the table, the page and the manifest match.')
    print('count: PASS'+(' with the papers' if papers else ''))


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--check', action='store_true', help='the same as no option')
    p.add_argument('--write', action='store_true')
    p.add_argument('--papers', type=Path)
    a = p.parse_args()
    try:
        if a.write:
            need(a.papers, '--write needs --papers')
            R = read(a.papers)
            with (ROOT/'tables/openai_requests_by_half_year.tsv').open('w', encoding='utf-8', newline='') as o:
                w = csv.DictWriter(o, R[0], delimiter='\t', lineterminator='\n')
                w.writeheader()
                w.writerows(R)
            print(len(R), 'rows written')
        else:
            check(a.papers)
    except (ValueError, KeyError, IndexError, TypeError, OSError, subprocess.CalledProcessError) as e:
        sys.exit('count: FAIL: '+str(e))
