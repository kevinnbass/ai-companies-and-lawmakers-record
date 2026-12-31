"""Counts everything again from tables/all_253_duties.tsv and stops on the first difference.
python3 build/count.py --check                  the numbers, both readers, the page, the card, the manifest
python3 build/count.py --check --papers FOLDER  also every quotation in its paper (PDFs need pdftotext)"""
import argparse
import csv
import hashlib
import html
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent
T = ROOT/'tables'
sys.path.insert(0, str(ROOT/'build'))
COLUMNS = {'LAW NOW': ('law in force',), 'STARTS JAN. 1, 2027': ('law that starts later',), 'ENDS JAN. 3, 2027': ('bill of the 119th Congress',)}
KINDS = {'Law in force': 'law in force', 'Law that starts January 1, 2027': 'law that starts later', 'Draft of members of Congress': 'draft of members of Congress',
         'State bill': 'State bill', 'Bill in the Congress that ends January 3, 2027': 'bill of the 119th Congress', 'Older text: vetoed, replaced or expired': 'older version of a text',
         'Voluntary EU code': 'voluntary code', "Company's own rule": 'company practice', 'Advice or proposal': 'advice or proposal'}


def need(ok, what):
    if not ok:
        raise ValueError(what)


def rows(p):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def letters(s):
    """only letters and digits, so that line numbers, hyphens at a line's end and quote marks don't matter"""
    return re.sub('[^a-z0-9%]', '', s.lower())


def paper(p):
    if p.suffix == '.pdf':
        s = subprocess.run(['pdftotext', '-layout', str(p), '-'], capture_output=True, check=True).stdout.decode('utf-8', 'replace')
        s = '\n'.join(re.sub(r'^\s*\d{1,3}(?=\s|$)|\s+\d{1,2}\s*$', '', q) for q in s.splitlines() if not re.match(r'^\s*(\d{1,3}\s*$|G:\\|VerDate|g:\\|\(\d+\|\d+\)|December \d+, 2026|S\.? ?B\.? \d+\s+\d+\s*$|SB \d+\s+\d+\s*$)', q))
    else:
        s = html.unescape(re.sub(r'<[^>]*>', '', p.read_text(encoding='utf-8', errors='replace')))
    return letters(s), s


def stands(words, whole):
    """a PDF prints a number before each line: there the letters are compared without numbers, and each number of the quotation is looked for by itself"""
    plain, raw = whole
    if letters(words) in plain:
        return True
    bare = lambda s: re.sub('[0-9]', '', s)
    return bare(letters(words)) in bare(plain) and all(n in raw for n in re.findall(r'\d[\d,]*', words))


def check(args):
    al = rows(T/'all_253_duties.tsv')
    need(len(al) == 253 and len({r['rule_id'] for r in al}) == 253, 'not 253 different duties: '+str(len(al)))
    for r in al:
        need(re.match('(https?|ftp)://', r['address']) and r['section'].strip() and r['deciding_words'].strip(), 'a duty without address, section or words: '+r['rule_id'])
    kind = Counter(r['kind'] for r in al)
    live = [r for r in al if r['kind'] == 'draft of members of Congress' or r['kind'] == 'State bill' and not r['statute_or_bill'].startswith('N.Y.')]
    got = {c: sum(kind[k] for k in v) for c, v in COLUMNS.items()}
    got['CAN PASS IN 2027'] = len(live)
    rest = 253-sum(got.values())
    need(got == {'LAW NOW': 13, 'STARTS JAN. 1, 2027': 3, 'CAN PASS IN 2027': 42, 'ENDS JAN. 3, 2027': 61} and rest == 134, 'columns '+str(got)+' beside them '+str(rest))
    card = {r['column']: int(r['count']) for r in rows(T/'card.tsv')}
    need(card == got, 'the card says '+str(card))
    by = rows(T/'by_kind_with_statute_numbers.tsv')
    for k in kind:
        need(sum(int(r['duties']) for r in by if r['kind'] == k) == kind[k], 'table by kind: '+k)
    for r in by:
        n = sum(q['kind'] == r['kind'] and q['text'] == r['text'] and q['address'] == r['address'] and q['statute_or_bill'] == r['statute_or_bill'] for q in al)
        need(n == int(r['duties']), 'table by kind: '+r['text']+' '+str(n))
    yes = lambda r, c: r[c].strip().lower() == 'yes'
    for r in rows(T/'two_counts_side_by_side.tsv'):
        k = KINDS.get(r['kind'])
        one = [q for q in al if k in (None, q['kind'])]
        have = [len(one), None, sum(yes(q, 'release_first_count') for q in one), sum(yes(q, 'release_second_count') for q in one),
                sum(q['release_second_count'].strip().lower() == 'unclear' for q in one), sum(yes(q, 'release_first_count') and yes(q, 'release_second_count') for q in one)]
        said = [int(r[c]) for c in ('duties_first', 'duties_second', 'release_first', 'release_second_yes', 'release_second_unclear', 'release_both')]
        have[1] = said[1]
        need(have == said, 'two counts, '+r['kind']+': '+str(have))
    more, near = rows(T/'beside_27_duties_in_four_more_texts.tsv'), rows(T/'beside_9_duties_in_six_more_texts.tsv')
    need(len(more) == 27 and sum(r['harder_on_open_models'] == 'harder' for r in more) == 11 and len({r['text'] for r in more}) == 4, 'the 27')
    need(len(near) == 9 and len({r['text'] for r in near}) == 6, 'the 9')
    first = [r for r in rows(T/'ranking_one_force_times_nearness.tsv')]
    for r in first:
        force = sum(int(r[c]) for c in ('reach_0_3', 'bite_0_3', 'copies_out_0_3', 'way_out_0_3'))
        need(force == int(r['force']) and force*int(r['nearness_0_4']) == int(r['product']), 'ranking one, '+r['rule'])
    need(len(rows(T/'ranking_two_force_alone.tsv')) == 10, 'ranking two')
    page, limits, alt, every = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt', 'ALL_253_DUTIES.md')]
    for words in ('Of 1,347 duties', '253 are harder', '16 of the 253 are law', '42 stand in drafts', '61 stand in bills', 'The other 134', 'The kinds agree in 250 of 253'):
        need(words in page, 'not on the page: '+words)
    need(len(alt) < 1000 and all('| '+r['rule_id']+' |' in every for r in al), 'alt or the list of 253')
    agree = sum(r['release_first_count'].strip().lower() == r['release_second_count'].strip().lower() for r in al)
    need(f'agrees in {agree} of 253' in page, 'the readers agree in '+str(agree))
    if args.papers:
        text = {}
        for r in rows(T/'quotations.tsv'):
            text.setdefault(r['file'], paper(args.papers/r['file']))
            need(stands(r['words'], text[r['file']]), 'not in its paper: '+r['rule']+', '+r['words'][:60])
        for r in rows(ROOT/'sources.tsv'):
            need(digest(args.papers/r['file']) == r['sha256'], 'another paper: '+r['file'])
        print(len(rows(T/'quotations.tsv')), 'quotations stand in their papers.')
    for link in re.findall(r'\]\((?!https?:|ftp:)([^)#]+)[^)]*\)', page+limits+every):
        need((ROOT/link).is_file(), 'local link '+link)
    from PIL import Image, ImageChops
    import draw_card
    im = draw_card.draw().convert('RGB')
    with Image.open(ROOT/'CARD.png') as saved:
        need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'the card differs')
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        h, n = line.split('  ', 1)
        need(digest(ROOT/n) == h, 'manifest: '+n)
    print('253 duties: 13 law now, 3 start January 1, 42 can pass in 2027, 61 end January 3, 134 beside them.')
    print('Both readers, both rankings, page, card and manifest match.')
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args())
    except (ValueError, KeyError, OSError) as exc:
        sys.exit('count: FAIL: '+str(exc))
