"""count.py [--check] [--papers FOLDER] : counts the 55 bills again, holds the page, the limits and the card in words against tables/, and stops at the first thing that changed. With --papers it also checks the sum of every saved paper and looks for every quotation in it (needs pdftotext)."""
import argparse
import csv
import hashlib
import html
import re
import subprocess
import zipfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent


def need(ok, what):
    if not ok:
        raise SystemExit('count: FAIL '+what)


def rows(n):
    with (ROOT/n).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def words(p):
    if p.suffix == '.pdf':
        s = subprocess.run(['pdftotext', str(p), '-'], capture_output=True, text=True, check=True).stdout
    elif p.suffix == '.docx':
        s = html.unescape(re.sub(r'<[^>]+>', '', zipfile.ZipFile(p).read('word/document.xml').decode().replace('</w:p>', ' ')))
    else:
        s = html.unescape(re.sub(r'<[^>]+>', '', p.read_text(encoding='utf-8', errors='replace')))
    return re.sub(r'\s+', ' ', s)


def main():
    a = argparse.ArgumentParser()
    a.add_argument('--papers', type=Path)
    a.add_argument('--check', action='store_true')
    papers = a.parse_args().papers
    page, limits, alt = ((ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt'))
    B = rows('tables/the_55_bills.tsv')
    yes = [r for r in B if r['leaves_out_lawful_federal_activity'] == 'yes']
    law = [r for r in yes if r['what_became_of_it'] == 'Became law']
    got = (len(B), len({r['state'] for r in B}), len(yes), len({r['state'] for r in yes}), len(law))
    need(got == (55, 19, 27, 12, 4), str(got))
    need({r['state'] for r in law} == {'California', 'New York', 'Connecticut', 'Illinois'}, 'the four laws')
    need(all(bool(re.fullmatch(r'(any )?lawful activity of the (state or )?federal government', r['the_words'], re.I)) == (r in yes) for r in B), 'words of a bill')
    need(len({(r['state'], r['bill']) for r in B}) == 55, 'a bill is in it twice')
    V = {r['day']: int(r['times_the_line_is_in_it']) for r in rows('tables/california_versions.tsv')}
    need(len(V) == 10 and all((n == 2) == (d >= '2025-09-05') and n in (0, 2) for d, n in V.items()), 'versions of the California bill')
    need('27 of 55 state bills, in 12 states' in page and 'eight days before' in page, 'numbers on the page')
    need(sum(x.startswith('| ') and x.rstrip().endswith('| yes |') for x in page.splitlines()) == 27, 'bills on the page')
    need('California, New York, Connecticut and Illinois' in alt, 'the card in words')
    for link in re.findall(r'\]\((?!https?:)([^)#]+)\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    Q, S = rows('tables/quotations.tsv'), {r['file']: r for r in rows('sources.tsv')}
    need({r['file'] for r in Q} <= set(S), 'a quotation without its source')
    if papers:
        T = {}
        for f, r in S.items():
            need(hashlib.sha256((papers/f).read_bytes()).hexdigest() == r['sha256'], 'changed: '+f)
            T[f] = words(papers/f)
        for r in Q:
            t = re.sub(r' \d{1,2} (?=[a-z(])', ' ', T[r['file']]) if r['file'].endswith('.txt') else T[r['file']]
            need(r['exact_words'] in t, f"not in {r['file']}: {r['exact_words']}")
    m = ROOT/'MANIFEST.sha256'
    for x in m.read_text().splitlines() if m.is_file() else ():
        h, f = x.split('  ')
        need(hashlib.sha256((ROOT/f).read_bytes()).hexdigest() == h, 'manifest: '+f)
    print('count: PASS 27 of 55 bills in 12 of 19 states, 4 laws'+(f', {len(Q)} quotations found in {len(S)} papers' if papers else ''))


if __name__ == '__main__':
    main()
