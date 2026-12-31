"""draw_card.py : draws the card from tables/all_1347_duties.tsv, one square for each duty. python3 -B build/draw_card.py writes CARD.png and the two previews."""
import csv
from collections import Counter
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, L, R = 3000, 110, 2890
PAPER, INK, SEC, RUST, AMBER, GRAY, BLUE = '#faf9f5', '#141413', '#4a4843', '#9a3e20', '#d9a441', '#c4beb0', '#2f6690'
TITLE = [[('243 of 1,347 AI duties hit open', INK)], [('models harder. ', INK), ('79 go easier.', BLUE)]]
SUB = ['Every duty I counted in AI laws, bills, drafts, proposals and company practices,', 'by what it does to an AI that you can download and own. One square is one duty.']
FOOT = ['A duty is one thing that a rule asks of somebody. The 10 are proposals, positions and drafts, each with conditions. None is law.',
        "Counted by one reader. The 66 turn on words that a text leaves open. Source: table of all 1,347 duties."]
COLS, STEP, GAP = 55, 50, 8


@lru_cache(None)
def font(n, w, serif=False):
    f = ImageFont.truetype(str(ROOT/'build'/'fonts'/('newsreader.woff2' if serif else 'inter.woff2')), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def counts():
    with (ROOT/'tables'/'all_1347_duties.tsv').open(encoding='utf-8', newline='') as f:
        c = Counter(r['result'] for r in csv.DictReader(f, delimiter='\t'))
    return c['could stop a release'], c['harder'], c['lighter']+c['exempt'], c['no difference'], c['unclear']


def card():
    stop, harder, easier, no, unclear = counts()
    blocks = [(stop, 'could stop a release, and say so', RUST, True), (harder, 'harder for open models', AMBER, True),
              (easier, 'easier on open models, or exempt them', BLUE, True), (no, 'no difference', GRAY, True), (unclear, 'unclear', GRAY, False)]
    ops, y = [], 60
    for line in TITLE:
        y += 196
        x = L
        for s, c in line:
            ops.append(('t', (x, y), s, font(188, 650, True), c))
            x += font(188, 650, True).getlength(s)
    y += 50
    for s in SUB:
        y += 86
        ops.append(('t', (L, y), s, font(66, 520), SEC))
    y += 60
    for n, what, c, full in blocks:
        y += 116
        big = font(120, 650, True)
        ops.append(('t', (L, y), f'{n:,}', big, INK))
        ops.append(('t', (L+big.getlength(f'{n:,}')+30, y), what, font(80, 600), INK))
        y += 34
        for i in range(n):
            a, b = L+(i % COLS)*STEP, y+(i//COLS)*STEP
            ops.append(('s', (a, b, a+STEP-GAP, b+STEP-GAP), c, full))
        y += ((n-1)//COLS+1)*STEP+24
    y += 10
    for s in FOOT:
        y += 66
        ops.append(('t', (L, y), s, font(48, 500), SEC))
    y += 74
    im = Image.new('RGB', (W, y), PAPER)
    g = ImageDraw.Draw(im)
    for o in ops:
        if o[0] == 't':
            assert o[1][0]+o[3].getlength(o[2]) <= R+4, 'too wide: '+o[2]
            g.text(o[1], o[2], font=o[3], fill=o[4], anchor='ls')
        elif o[3]:
            g.rectangle(o[1], fill=o[2])
        else:
            g.rectangle(o[1], fill=PAPER, outline='#8d8778', width=5)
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
