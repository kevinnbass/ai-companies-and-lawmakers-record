"""draw_card.py : draws the card from tables/the_243_by_reason.tsv, one square for each duty. python3 -B build/draw_card.py writes CARD.png and the two previews."""
import csv
from collections import Counter
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, L, R = 3000, 110, 2890
PAPER, INK, SEC, RUST, GRAY = '#faf9f5', '#141413', '#4a4843', '#9a3e20', '#c4beb0'
TITLE = [[('Harder rules for the AI that its', INK)], [('maker ', INK), ("can\u2019t watch or stop", RUST)]]
SUB = ['243 duties in AI laws, bills, plans and company rules are harder on an AI that', 'you download. In {ab} of them, this is why. One square is one duty.']
ROWS = [('b', "can\u2019t reach in: no limit, no fix, no recall, no shut-off", RUST), ('a', "can\u2019t watch: no logs, no accounts, unknown users", RUST),
        ('d', 'a registration, form or label comes with the download', GRAY), ('c', 'other people can change it', GRAY), ('e', 'something else', GRAY)]
FOOT = ['Our sorting, done twice by one reader. Of 1,347 duties, 79 are easier on an AI you download, 949 make no difference.', 'Many are proposals, old versions or drafts, not laws in force.']
COLS, STEP, GAP = 34, 82, 12


@lru_cache(None)
def font(n, w, serif=False):
    f = ImageFont.truetype(str(ROOT/'build'/'fonts'/('newsreader.woff2' if serif else 'inter.woff2')), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def counts():
    with (ROOT/'tables'/'the_243_by_reason.tsv').open(encoding='utf-8', newline='') as f:
        return Counter(r['reason'] for r in csv.DictReader(f, delimiter='\t'))


def card():
    n = counts()
    ops, y = [], 50
    for line in TITLE:
        y += 196
        x = L
        for s, c in line:
            ops.append(('t', (x, y), s, font(190, 650, True), c))
            x += font(190, 650, True).getlength(s)
    y += 40
    for s in SUB:
        y += 90
        ops.append(('t', (L, y), s.format(ab=n['a']+n['b']), font(70, 520), SEC))
    y += 40
    for k, what, c in ROWS:
        y += 132
        big = font(136, 650, True)
        ops.append(('t', (L, y), str(n[k]), big, c if c == RUST else INK))
        ops.append(('t', (L+big.getlength(str(n[k]))+30, y), what, font(84, 620), INK))
        y += 34
        for i in range(n[k]):
            a, b = L+(i % COLS)*STEP, y+(i//COLS)*STEP
            ops.append(('s', (a, b, a+STEP-GAP, b+STEP-GAP), c))
        y += ((n[k]-1)//COLS+1)*STEP+14
    y += 10
    for s in FOOT:
        y += 66
        ops.append(('t', (L, y), s, font(50, 500), SEC))
    y += 70
    im = Image.new('RGB', (W, y), PAPER)
    g = ImageDraw.Draw(im)
    for o in ops:
        if o[0] == 't':
            assert o[1][0]+o[3].getlength(o[2]) <= R+4, 'too wide: '+o[2]
            g.text(o[1], o[2], font=o[3], fill=o[4], anchor='ls')
        else:
            g.rectangle(o[1], fill=o[2])
    return im


def pictures():
    im = card()
    yield 'CARD.png', im
    for w in (1000, 390):
        yield f'preview{w}.png', im.resize((w, round(im.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__':
    for name, im in pictures():
        im.save(ROOT/name)
        print(name, im.size)
