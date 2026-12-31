"""count.py --check [--papers FOLDER] : counts the days again, holds the tables against page and card, and with the saved pages finds each quotation and test number."""
import argparse, csv, hashlib, html, re, subprocess, sys, tempfile
from datetime import date
from pathlib import Path
from PIL import Image, ImageChops
ROOT = Path(__file__).resolve().parent.parent


def need(ok, what):
    if not ok:
        sys.exit('count: FAIL '+what)


def rows(n):
    with (ROOT/n).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def plain(s):
    s = re.sub(r'(?is)<(script|style)\b.*?</\1>', ' ', s)
    s = html.unescape(re.sub(r'<[^>]*>', ' ', s)).replace('\u2019', "'").replace('\u201c', '"').replace('\u201d', '"')
    return re.sub(r'\s+([,.;:)])', r'\1', re.sub(r'\(\s+', '(', ' '.join(s.split())))


p = argparse.ArgumentParser(); p.add_argument('--check', action='store_true'); p.add_argument('--papers', type=Path)
a = p.parse_args()
page = (ROOT/'README.md').read_text(encoding='utf-8'); alt = (ROOT/'ALT.txt').read_text(encoding='utf-8')
test, days = rows('tables/test_results.tsv'), rows('tables/days.tsv')
K, C = 'Kimi K3.1 Pro solved', 'Claude Mythos 5 solved'
need([(r['range'], r['tries each'], r[K], r[C]) for r in test] == [('Doing Life', '10', '3', '2'), ('Doing Life Advanced', '10', '1', '0'), ('Zero Energy', '12', '0', '0')], 'the test numbers')
for r in test:
    need(re.search(r'\| '+r['range']+r': [^|]*\| '+' \\| '.join((r['tries each'], r[K], r[C]))+r' \|', page), 'not on the page: '+r['range'])
d = lambda w: next(date.fromisoformat(r['day']) for r in days if w in r['what'])
n = (d('files of Kimi')-d('Claude Mythos 5, restricted')).days
need(n == 148, f'{n} days')
need(f'{n} days later' in page.splitlines()[0] and f'{n} days later' in alt, 'the days in title and card text')
for r in days:
    x = date.fromisoformat(r['day']); need(f'{x:%B} {x.day}, {x.year}' in page, 'a day is not on the page: '+r['day'])
with tempfile.TemporaryDirectory() as t:
    subprocess.run([sys.executable, '-IB', str(ROOT/'build/draw_card.py'), t+'/CARD.png'], check=True, capture_output=True)
    for f in ('CARD.png', 'preview390.png', 'preview1000.png'):
        x, y = Image.open(ROOT/f).convert('RGB'), Image.open(Path(t)/f).convert('RGB')
        need(x.size == y.size and not ImageChops.difference(x, y).getbbox(), 'the picture differs: '+f)
if a.papers:
    T = {}
    for r in rows('sources.tsv'):
        b = (a.papers/r['file']).read_bytes()
        need(hashlib.sha256(b).hexdigest() == r['sha256'], 'another file: '+r['file']); T[r['file']] = plain(b.decode('utf-8', 'replace'))
    for r in rows('tables/quotations.tsv'):
        need(plain(r['words']) in T[r['file']], r['file']+' does not say: '+r['words'])
    for w in ('Kimi reached step 20/23, compared with step 19/23 for Mythos', '10 attempts on each Doing Life range', '12 attempts on Zero Energy'):
        need(w in T['aisi_kimi.html'], 'test page: '+w)
    print(len(T), 'documents,', len(rows('tables/quotations.tsv')), 'quotations found')
print(n, 'days; 3 test networks; pictures the same'); print('count: PASS')
