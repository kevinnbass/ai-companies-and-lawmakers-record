"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its saved paper and counts votes and words again."""
import argparse
import csv
import hashlib
import re
import sys
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
TITLE = "California passed an age check that checks nobody's age"
OS, LI, OP = 'times "operating system"', 'times "Linux"', 'times "open source"'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def flat(t):
    return re.sub(r'\s+', ' ', t.translate(str.maketrans('\u2018\u2019\u201c\u201d\xa0', "'''' "))).replace('"', "'")


def check(args):
    V, N, Q = [draw_card.table(n) for n in ('the_votes', 'the_nine_reports', 'the_passages')]
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    bill = [r for r in V if r['on what'] == 'the bill']
    need([(r['day'], r['yes'], r['no']) for r in bill] == [('2025-04-22', '13', '0'), ('2025-04-29', '12', '0'), ('2025-05-23', '11', '0'), ('2025-06-02', '76', '0'), ('2025-07-15', '12', '0'), ('2025-08-18', '7', '0'), ('2025-08-29', '7', '0'), ('2025-09-12', '38', '0'), ('2025-09-13', '77', '0')], 'the nine votes')
    need([(r['yes'], r['no']) for r in V if r not in bill] == [('51', '16'), ('59', '20')], 'the two votes on deadlines')
    need([r['version of the bill'] for r in bill if r['who voted'].endswith('floor')] == ['2025-05-23', '2025-09-05', '2025-09-05'], 'the versions')
    need(len(N) == 9 and all(r[LI] == r[OP] == '0' for r in N) and sum(int(r['words']) for r in N) == 31120 and sum(r[OS] != '0' for r in N) == 8, 'the nine reports')
    for r in bill:
        need(f"| {r['day']} | {r['who voted']} | {r['version of the bill']} | {r['yes']} | {r['no']} | {r['not voting, as the state lists it']} |" in page, 'the page: vote of '+r['day'])
    for r in N:
        need(f"| {int(r['words']):,} | {r[OS]} | {r[LI]} | {r[OP]} |" in page, 'the page: '+r['written for'])
    need('31,120 words' in page, 'the words on the page')
    need(page.startswith('# '+TITLE+'\n') and alt.startswith('Title: '+TITLE+'.') and len(alt) < 1200, 'headline or ALT')
    need(' '.join(draw_card.TITLE).replace('\u2019', "'") == TITLE, 'the title on the card')
    for w in ('76 yes and 0 no', '38 yes and 0 no', '77 yes and 0 no'):
        need(w in alt, 'missing in the description: '+w)
    said = [flat(r['the words']) for r in Q]
    extra = ['operating system', 'Linux', 'open source', 'computers.']
    for name, words in (('the page', page), ('the description', alt)):
        for quoted in re.findall(r'"([^"\n]+)"', words.replace('# '+TITLE, '')):
            need(any(flat(quoted) in w for w in said) or quoted in extra, name+' quotes what is in no table: '+quoted[:60])
    drawn = (ROOT/'build/draw_card.py').read_text(encoding='utf-8')
    for name, words in (('the page', page), ('the limits', limits), ('the description', alt), ('the card', drawn)):
        for bad in ('banned', 'nobody noticed', 'a day', 'lawsuit', 'never told', 'Android'):
            need(bad not in words, name+' says: '+bad)
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        text = {n: flat((args.papers/n).read_text(encoding='utf-8', errors='replace')) for n in {r['saved file'] for r in V+N+Q}}
        for r in Q:
            w = flat(r['the words'])
            need(w in text[r['saved file']] and w+'zz' not in text[r['saved file']], r['saved file']+': '+r['the words'][:60])
        for r in N:
            t = text[r['saved file']]
            n = [len(re.findall(e, t, re.I)) for e in (r'operating[ -]systems?', 'linux', r'open[- ]?source')]
            need([str(x) for x in n]+[str(len(t.split()))] == [r[OS], r[LI], r[OP], r['words']], 'counted again: '+r['written for'])
        v = (args.papers/'votes_from_state_file.txt').read_text(encoding='utf-8').split('AB1856')[0]
        again = sorted((d, int(a), int(n)) for d, a, n in re.findall(r"SUM \['\w+', '([\d-]+) [\d:]+', '\d+', '\d+', '(\d+)', '(\d+)'", v))
        gone = [int((re.search(r"'ABS': (\d+)", e) or [0, 0])[1]) for d, e in sorted(re.findall(r"DET \('([\d-]+)', '\w+', '\d+'\) (\{[^}]*\})", v))]
        need(gone == [int(r['not voting, as the state lists it']) for r in bill], 'not voting, counted again')
        need(again == [(r['day'], int(r['yes']), int(r['no'])) for r in bill] and "'NOE'" not in v, 'the votes, counted again')
        for a, b, once in (('20250AB104392CHP.txt', 'the law of 2025', 0), ('20250AB185691CHP.txt', 'the law in force', 1)):
            t = (args.papers/a).read_text(encoding='utf-8')
            law = t[t.index('\n1798.500.'):]
            need('birth date' in law and not re.search(r'\bverif|\bproof\b|\bprove\b|identity document|biometric', law, re.I), b+' has a word on checking the age')
            need(len(re.findall(r'\bchang', law, re.I)) == once, b+': the word change')
        print(len(Q), 'passages found in their papers, nine votes and nine reports counted again.')
    for link in re.findall(r'\]\((?!https?:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for n, im in draw_card.pictures():
        with Image.open(ROOT/n) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+n)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        h, n = line.split('  ', 1)
        need(digest(ROOT/n) == h, n)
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
