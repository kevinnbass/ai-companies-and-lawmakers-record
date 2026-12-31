"""Draws CARD.png and two previews from tables/duties.tsv and the fonts beside this file.
Two piles of paper: one sheaf is one duty in article 53(1) of Europe's AI law. The pile of a free open model lacks the two spared ones.
python3 -I build/draw_card.py --write"""
import csv
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
W, H, L, R = 3000, 3120, 130, 2870
PAPER, SHEET, INK, SEC, MUTED, RUST = '#faf9f5', '#ffffff', '#141413', '#4a4843', '#77736a', '#9a3e20'
GROUND = 2470                       # the lowest edge of both piles
WIDE, DEEP, SHIFT = 1110, 390, 150  # a sheet: width, depth and slant in pixels
SHEETS, THIN, STEP = 5, 16, 342     # lines under the top sheet, their distance, distance of the sheaves
SCALE = 2                           # shapes are drawn larger and made smaller, for clean edges
TITLE = ('Even Brussels goes easier', 'on open-source AI.')
UNDER = 'What Europe’s AI law asks of the maker of a general-purpose AI model'
LABELS = (('A technical file', 'for regulators'), ('Documentation for', 'companies that build on it'),
          ('A policy to follow', 'copyright law'), ('A public summary', 'of the training data'))
PILES = ((L, 'closed_model', INK, 'AI you rent', 4, ('Owes all four duties.',)),
         (R-WIDE-SHIFT, 'free_open_model', RUST, 'AI you can download', 2, ('Owes two, if it’s free and open', 'and not one of the most powerful.')))
FOOT = 'Each sheaf is a duty, not a measure of work. The most powerful owe all four and more, open or closed. EU AI Act, articles 53 and 55.'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def font(n, w, serif=False):
    f = ImageFont.truetype(ROOT/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2'), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def draw():
    with (ROOT/'tables/duties.tsv').open(encoding='utf-8', newline='') as f:
        four = [d for d in csv.DictReader(f, delimiter='\t') if d['article'].startswith('53(1)')]
    need([d['duty'] for d in four] == [' '.join(t) for t in LABELS], 'names of the duties')

    big = Image.new('RGB', (W*SCALE, H*SCALE), PAPER)
    g = ImageDraw.Draw(big)

    def sheet(x, y, c, thick):
        p = [(a*SCALE, b*SCALE) for a, b in ((x, y), (x+WIDE, y), (x+WIDE+SHIFT, y-DEEP), (x+SHIFT, y-DEEP))]
        g.polygon(p, fill=SHEET)
        g.line(p+p[:2], fill=c, width=round(thick*SCALE), joint='curve')

    names = []
    for x, key, c, _, n, _ in PILES:
        owed = [i for i, d in enumerate(four) if d[key] == 'owes']
        need(len(owed) == n, 'count of the pile '+key)
        for level, i in enumerate(reversed(owed)):
            low = GROUND-level*STEP
            for j in range(SHEETS):
                sheet(x, low-j*THIN, c, 2.5)
            sheet(x, low-SHEETS*THIN, c, 6)
            names.append((x, low-SHEETS*THIN, c, LABELS[i]))
    im = big.resize((W, H), Image.Resampling.LANCZOS)
    g = ImageDraw.Draw(im)

    f, k = font(84, 600, True), SHIFT/DEEP
    for x, y, c, two in names:          # the name lies on its sheet, with the slant of the sheet
        m = Image.new('L', (1300, 300))
        q = ImageDraw.Draw(m)
        for a, s in enumerate(two):
            need(q.textlength(s, font=f) < WIDE-80, 'too wide '+s)
            q.text((4, 170+a*90), s, font=f, fill=255, anchor='ls')
        m = m.transform((1500, 300), Image.Transform.AFFINE, (1, k, -k*300, 0, 1, 0), Image.Resampling.BICUBIC)
        im.paste(c, (x+48, y-310), m)

    boxes = []

    def text(x, y, s, n, w, c, serif=False):
        f = font(n, w, serif)
        t = Image.new('L', (3400, 500))  # the ink, not the box, stands on the edge
        ImageDraw.Draw(t).text((100, 300), s, font=f, anchor='ls', fill=255)
        x -= t.point(lambda v: 255*(v > 100)).getbbox()[0]-100
        b = g.textbbox((x, y), s, font=f, anchor='ls')
        need(n >= 44 and b[0] >= L-20 and b[2] <= R+4 and b[3] <= H-60, f'out of bounds {s} {b}')
        need(not any(b[2] > o[0] and b[0] < o[2] and b[3] > o[1] and b[1] < o[3] for o in boxes), 'overlap '+s)
        boxes.append(b)
        g.text((x, y), s, font=f, anchor='ls', fill=c)

    text(L, 306, TITLE[0], 236, 650, INK, True)
    text(L, 550, TITLE[1], 236, 650, RUST, True)
    text(L, 704, UNDER, 74, 450, SEC)
    for x, _, c, name, _, under in PILES:
        text(x, GROUND+178, name, 128, 650, c, True)
        for a, s in enumerate(under):
            text(x, GROUND+284+a*90, s, 70, 450, SEC)
    text(L, H-104, FOOT, 44, 450, MUTED)
    return im


def pictures():
    im = draw()
    yield 'CARD.png', im
    for w in (390, 1000):
        yield f'preview{w}.png', im.resize((w, round(im.height*w/im.width)), Image.Resampling.LANCZOS)


if __name__ == '__main__':
    if '--write' in sys.argv:
        for name, im in pictures():
            im.save(ROOT/name, optimize=True)
