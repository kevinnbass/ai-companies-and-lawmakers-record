"""Check the tables, the quotations, the page and all image pixels. With --papers FOLDER every quoted passage is looked up in the saved draft, on its page, and in the summary (needs pdftotext)."""
import argparse
import csv
import hashlib
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parent.parent
SUMMARY = ('The default notice period is 30 days, with bounded extensions.', 'Developers must wait out the applicable period, but deployment does not require CAISI approval.')
# what the page says in its own words: page of the draft, the draft's words
MORE = [(6, 'or to the manner in which it is deployed, that the framework of the covered developer or the minimum Federal safety requirements identify as requiring a new evaluation'),
        (37, 'the capability thresholds beyond which the covered developer will not release the model weights'),
        (59, 'the Director may issue a written adequacy notice'),
        (60, 'the covered developer shall halt the development, evaluation, internal deployment, and external deployment of the identified model'),
        (60, 'may remain in or reenter effect after the date that is 90 days after the first issuance of such a notice or objection, except pursuant to a court order under title VII'),
        (84, 'the covered developer may not release the model weights of that model'),
        (8, 'a quantity of computing power of not less than 10^26 integer or floating-point operations'),
        (8, 'spent not less than $100,000,000 in the aggregate on the training of artificial intelligence models'),
        (9, 'has spent not less than $10,000,000'),
        (45, 'A covered developer shall notify CAISI, and provide the access described in subsection (e), not less than the applicable notice period before'),
        (45, 'Subsection (a) applies to the external deployment of a new frontier model or of a frontier model that includes a substantial modification.'),
        (47, 'This paragraph does not apply to a notice under subsection (d).'),
        (47, 'During a notice period under this section, CAISI shall evaluate a new frontier model'),
        (104, 'CAISI begins the first examinations.'),
        (105, 'Title III shall apply beginning on the date on which examinations begin')]
PERIODS = ('first_period_days', 'first_extension_days', 'second_extension_days')


def need(ok, what):
    if not ok:
        raise ValueError(what)


def rows(p):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def letters(s):
    return re.sub('[^a-z0-9$]', '', s.lower())


def check(args):
    waits, rules = rows(ROOT/'tables/longest_wait.tsv'), rows(ROOT/'tables/the_rules.tsv')
    need(len(waits) == 2 and len(rules) == 6, 'rows')
    words = {r['rule']: r['words'] for r in rules}
    # the days are read out of the draft's own words
    days = [int(re.search(p, words[k])[1]) for k, p in (('First period', r'is (\d+) days'), ('First extension', r'not more than (\d+) days'), ('Second extension', r'not more than (\d+) days'))]
    server, file = [[int(r[k]) for k in PERIODS] for r in waits]
    need(file == days and server == days[:2]+[0], 'days differ from the draft')
    need([int(r['longest_days']) for r in waits] == [sum(server), sum(file)] == [45, 60], '45 and 60')
    print(f'Longest wait: {sum(server)} days for access, {sum(file)} days for the file, {sum(file)-sum(server)} days apart.')
    page, limits, alt = [(ROOT/x).read_text(encoding='utf-8') for x in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# Under a draft law, the most powerful AI could have to wait longer if you can download it than if you rent it\n') and limits.startswith('# What this page does not show\n') and len(alt) < 1000, 'page, limits or alt')
    need(words['Second extension'] in alt and all(s in page for s in SUMMARY) and all('> '+r['words']+'\n' in page for r in rules), 'a passage is missing')
    for r in waits:
        need('| '+' | '.join([r['launch']]+[r[k] for k in PERIODS]+[r['longest_days']+' days'])+' |' in page, 'table on the page')
    if args.papers:
        for r in rows(ROOT/'sources.tsv'):
            need(not r['saved_as'] or digest(args.papers/r['saved_as']) == r['sha256'], 'other bytes: '+r['what'])
        t = subprocess.run(['pdftotext', '-layout', str(args.papers/'safe_ai_act.pdf'), '-'], check=True, capture_output=True).stdout.decode('utf-8')
        sheets = []
        for i, s in enumerate(t.split('\f')[:-1], 1):          # the number at the foot is the number of the sheet
            s = s.rstrip()
            need(s.endswith(str(i)), f'number of sheet {i}')
            sheets.append(letters(s[:-len(str(i))]))
        need(len(sheets) == 108, '108 pages')
        passages = [(int(r['page']), r['words']) for r in rules]+MORE
        for n, s in passages:
            here, after = sheets[n-1], sheets[n] if n < 108 else ''
            at = (here+after).find(letters(s))
            need(0 <= at < len(here), f'not on page {n}: '+s[:60])
        x = ET.fromstring(zipfile.ZipFile(args.papers/'safe_ai_act_section_by_section.docx').read('word/document.xml'))
        need(all(letters(s) in letters(''.join(x.itertext())) for s in SUMMARY), 'the summary')
        print(f'{len(passages)} passages stand on their pages of the draft, {len(SUMMARY)} in the summary.')
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    from PIL import Image, ImageChops
    import draw_card
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as old:
            need(old.size == im.size and ImageChops.difference(old.convert('RGB'), im).getbbox() is None, 'picture '+name)
    listed = set()
    for line in (ROOT/'MANIFEST.sha256').read_text(encoding='utf-8').splitlines():
        s, name = line.split('  ')
        listed.add(name)
        need(digest(ROOT/name) == s, 'manifest '+name)
    need(listed == {str(p.relative_to(ROOT)) for p in ROOT.rglob('*') if p.is_file()}-{'MANIFEST.sha256'}, 'files and manifest')
    print('count: PASS')


if __name__ == '__main__':
    a = argparse.ArgumentParser()
    a.add_argument('--check', action='store_true')
    a.add_argument('--papers', type=Path)
    a = a.parse_args()
    try:
        check(a)
    except (ValueError, OSError, KeyError) as e:
        print('count: FAIL', e)
        sys.exit(1)
