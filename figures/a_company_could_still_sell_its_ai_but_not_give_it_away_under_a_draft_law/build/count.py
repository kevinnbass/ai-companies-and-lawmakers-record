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
SUMMARY = 'Prevents irreversible release of model weights after a relevant findings letter until the Director accepts a remediation plan or determines that the findings do not bear on release risks.'
# what the page says in its own words: page of the draft, the draft's words
MORE = [(8, 'a quantity of computing power of not less than 10^26 integer or floating-point operations'),
        (8, 'spent not less than $100,000,000 in the aggregate on the training of artificial intelligence models'),
        (9, 'has spent not less than $10,000,000'),
        (10, 'does not require a covered developer to recall, disable, or retrieve model weights from a person outside its control where it cannot reasonably do so'),
        (20, 'the submission is not approved and no determination is deemed made'),
        (20, 'not later than 15 days after the demand'),
        (32, 'Nothing in this subsection authorizes a restriction on the release of model weights that is not based on the capabilities of the model within a covered risk domain.'),
        (43, 'Neither the review nor its result conditions publication, the effectiveness of a framework or modification otherwise effective under this Act, or deployment'),
        (46, 'Until a rule under paragraph (1) first takes effect, the applicable notice period is 30 days.'),
        (60, 'after the date that is 90 days after the first issuance of such a notice or objection'),
        (80, 'identifies a failure of a covered developer to adhere to its framework'),
        (80, 'fail to comply with any other requirement of this Act, any rule or order issued under this Act, or its framework as filed'),
        (81, '$1,000,000 for each day of a violation consisting of a failure to adhere to its framework'),
        (82, 'a failure to conduct an evaluation, or to take an action or mitigation, that the framework or the minimum Federal safety requirements require before the internal deployment or external deployment of a frontier model, and a penalty for such a violation accrues from the date of the violation'),
        (84, 'the covered developer has failed to adhere to its framework or the minimum Federal safety requirements with respect to the model'),
        (81, 'Not later than 30 days after receipt, the Director shall accept or reject the plan in writing'),
        (89, 'An emergency order lapses 72 hours after issuance unless'),
        (99, 'the following are confidential and may not be disclosed by CAISI or by any person who obtains them under this Act'),
        (100, 'Findings letters and remediation plans under section 702'),
        (104, 'CAISI begins the first examinations.'),
        (107, 'shall cease to have effect on the date that is 10 years after the date of enactment of this Act')]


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
    section, stops, notice = [rows(ROOT/'tables'/n) for n in ('the_section.tsv', 'what_could_stop_an_ai.tsv', 'longest_notice.tsv')]
    need(len(section) == 1 and len(stops) == 11 and len(notice) == 2, 'rows')
    words = section[0]['words']
    need(not re.search(r'\b(sell|sale|access|server|deploy)', words, re.I), 'the section says something about access')
    file_only = [r['section'] for r in stops if (r['could_stop_selling_access'], r['could_stop_giving_out_the_file']) == ('no', 'yes')]
    both = [r for r in stops if (r['could_stop_selling_access'], r['could_stop_giving_out_the_file']) == ('yes', 'yes')]
    need(file_only == ['703', '205(b)(8)'] and len(both) == 6, 'two reach the file alone, six reach both')
    for r in notice:
        need(sum(int(r[k]) for k in ('first_period_days', 'first_extension_days', 'second_extension_days')) == int(r['longest_days']), 'days')
    need([r['longest_days'] for r in notice] == ['45', '60'], '45 and 60')
    print('Two of eleven stop the file and leave access alone, six could stop both. Longest notice: 45 and 60 days.')
    page, limits, alt = [(ROOT/x).read_text(encoding='utf-8') for x in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# Under a draft law, a company could still sell its AI but not give it away\n') and limits.startswith('# What this page does not show\n') and len(alt) < 1000, 'page, limits or alt')
    need(words in page and words in alt and SUMMARY in page and all(r['words'] in page for r in stops), 'a passage is missing')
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

        def on(n, s):
            need(letters(s) in sheets[n-1]+(sheets[n] if n < 108 else ''), f'not on page {n}: '+s[:60])
        on(84, 'SEC. 703. RELEASE OF MODEL WEIGHTS PENDING REMEDIATION. '+words+' SEC. 704. CIVIL ACTIONS.')
        for r in stops:
            on(int(r['page'].split()[0]), r['words']) if r['section'] != '301' else on(47, r['words'])
        for r in notice:
            on(46, r['words'])
        for n, s in MORE:
            on(n, s)
        x = ET.fromstring(zipfile.ZipFile(args.papers/'safe_ai_act_section_by_section.docx').read('word/document.xml'))
        need(letters(SUMMARY) in letters(''.join(x.itertext())), 'the summary')
        print(f'{len(stops)+len(notice)+len(MORE)+1} passages stand on their pages of the draft, one in the summary.')
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    from PIL import Image, ImageChops
    import draw_card
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as old:
            need(old.size == im.size and ImageChops.difference(old.convert('RGB'), im).getbbox() is None, 'picture '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text(encoding='utf-8').splitlines():
        s, name = line.split('  ')
        need(digest(ROOT/name) == s, 'manifest '+name)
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
