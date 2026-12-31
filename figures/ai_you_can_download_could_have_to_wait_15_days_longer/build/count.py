"""count.py --check [--papers FOLDER] : reads the days out of the draft's words, checks table, page and every pixel of the card; with the papers it finds each passage on its page."""
import argparse, csv, hashlib, re, subprocess, sys, zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parent.parent
KEYS = ('first_period_days', 'first_extension_days', 'second_extension_days')


def need(ok, what):
    if not ok:
        raise ValueError(what)


def rows(p):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def plain(s):
    return re.sub('[^a-z0-9$]', '', s.lower())


def papers(folder, passages):
    for s in rows(ROOT/'sources.tsv'):
        need(digest(folder/s['saved_as']) == s['sha256'], 'other bytes: '+s['saved_as'])
    sheets = {}
    for name in ('safe_ai_act.pdf', 'bonn.pdf'):
        t = subprocess.run(['pdftotext', str(folder/name), '-'], check=True, capture_output=True).stdout.decode('utf-8')
        sheets[name] = [plain(re.sub(r'\s*\d+\s*$', '', s)) for s in t.split('\f')]
    x = ET.fromstring(zipfile.ZipFile(folder/'safe_ai_act_section_by_section.docx').read('word/document.xml'))
    guide = ''.join(x.itertext())
    for r in passages:
        words = plain(r['words'])
        if r['page']:
            n = int(r['page'])
            here, after = sheets[r['paper']][n-1:n+1]
            need(0 <= (here+after).find(words) < len(here), f"not on page {n}: {r['what']}")
        else:
            need(words in plain(guide), 'not in the guide: '+r['what'])
    # the guide's part on section 301 names neither a second extension nor its condition
    part = guide[guide.index('Sec. 301. Notice before deployment.'):guide.index('Sec. 302. Transparency documents.')]
    need('bounded extensions' in part and not re.search(r'second|weights|irrevers|45|60|15 days', part), 'the guide on section 301')
    print(f'{len(passages)} passages stand in their papers. The guide on section 301 names no second extension.')


def check(a):
    clock, passages = rows(ROOT/'tables/the_clock.tsv'), rows(ROOT/'tables/passages.tsv')
    w = {r['what']: r['words'] for r in passages}
    days = [int(re.search(p, w[k])[1]) for k, p in (('First period', r'is (\d+) days'), ('First extension', r'not more than (\d+) days'), ('Second extension', r'not more than (\d+) days'))]
    online, file = [[int(r[k]) for k in KEYS] for r in clock]
    need(file == days and online == days[:2]+[0] and [int(r['longest_days']) for r in clock] == [sum(online), sum(file)], 'the days')
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    title = f'wait {sum(file)-sum(online)} days longer'
    need(title in page.splitlines()[0] and title in alt.splitlines()[0], 'the title')
    for r in clock:
        need('| '+' | '.join([r['launch']]+[r[k] for k in KEYS]+[r['longest_days']+' days'])+' |' in page, 'table on the page')
    for r in passages:
        need(r['what'].startswith('Limit') or r['words'] in page, 'not on the page: '+r['what'])
    need(w['Second extension'] in alt, 'ALT.txt')
    if a.papers:
        papers(a.papers, passages)
    for link in re.findall(r'\]\((?!https?:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).exists(), 'local link '+link)
    from PIL import Image, ImageChops
    import draw_card
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as old:
            need(old.size == im.size and ImageChops.difference(old.convert('RGB'), im).getbbox() is None, 'picture '+name)
    listed = {}
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        h, n = line.split('  ', 1)
        listed[n] = h
        need(digest(ROOT/n) == h, 'manifest '+n)
    need(set(listed) == {str(p.relative_to(ROOT)) for p in ROOT.rglob('*') if p.is_file()}-{'MANIFEST.sha256'}, 'files and manifest')
    print(f'Online {sum(online)} days, download {sum(file)} days, {sum(file)-sum(online)} apart.\ncount: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args())
    except (ValueError, KeyError, OSError, AttributeError) as e:
        sys.exit(f'count: FAIL, {e}')
