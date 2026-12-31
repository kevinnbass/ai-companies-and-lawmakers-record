"""Draws CARD.png and two previews from the words below and the fonts beside this file.  python3 -IB build/draw_card.py --write
AI models as circles, each riskier than the one before. Up to Google's line they are solid: you could own them. Past it they are hollow: you could only rent them."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent if HERE.name == 'build' else HERE
W, H, L, R = 3000, 2910, 130, 2870
PAPER, INK, SEC, MUTED, RUST = '#faf9f5', '#141413', '#4a4843', '#77736a', '#9a3e20'
TITLE = ('Google wanted a line:', 'past it, AI isn’t given away.')
UNDER = 'It told Washington so in 2024.'
WHO = ('AI labs would help draw this line.', 'Google is one of the labs.')
OWN, RENT = ('You could', 'own it'), ('You could', 'only rent it')
SIZE = 'Each circle: one AI model, drawn larger for more risk.'
FOOT = ('Our drawing. The letter puts no number on the line, asks for no ban and warns against early limits.',
        'Source: Google’s letter to the Commerce Department, March 27, 2024, page 17.')
BASE, TOP = 2430, 960                 # where the circles stand, where the line begins
SAY = 1480                              # the words over the circles, left and right on one line
GROW, GAP, SOLID, HOLLOW, RING = 1.4, 40, 6, 2, 14   # growth, distance, solid and hollow circles, thickness of a hollow one
LINE, SIDE = 16, 64                    # the line: its thickness, the distance to the circles and words beside it


def font(n, w, serif=False):
    f = ImageFont.truetype(HERE/'fonts'/('newsreader.woff2' if serif else 'inter.woff2'), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def circle(im, x, y, r, hollow):
    """a smooth circle, drawn four times as large and brought down"""
    k, m = 4, 4
    n = 2*(r+m)
    t = Image.new('L', (n*k, n*k))
    g = ImageDraw.Draw(t)
    g.ellipse((m*k, m*k, (n-m)*k-1, (n-m)*k-1), fill=255)
    if hollow:
        g.ellipse(((m+RING)*k, (m+RING)*k, (n-m-RING)*k-1, (n-m-RING)*k-1), fill=0)
    im.paste(INK, (x-r-m, y-r-m), t.resize((n, n), Image.Resampling.LANCZOS))


def draw():
    im = Image.new('RGB', (W, H), PAPER)
    g = ImageDraw.Draw(im)
    boxes = []

    def text(x, y, s, n, w, c, serif=False, right=False):
        """the ink, not the box, stands on the edge"""
        f = font(n, w, serif)
        t = Image.new('L', (3400, 500))
        ImageDraw.Draw(t).text((100, 300), s, font=f, anchor='ls', fill=255)
        ink = t.point(lambda v: 255*(v > 100)).getbbox()
        x -= ink[2 if right else 0]-100
        b = g.textbbox((x, y), s, font=f, anchor='ls')
        if n < 44 or b[0] < L-20 or b[2] > R or b[3] > H-60:
            raise ValueError(f'out of bounds {s} {b}')
        if any(b[2] > o[0] and b[0] < o[2] and b[3] > o[1] and b[1] < o[3] for o in boxes):
            raise ValueError('overlap '+s)
        boxes.append(b)
        g.text((x, y), s, font=f, anchor='ls', fill=c)

    text(L, 306, TITLE[0], 226, 650, INK, True)
    text(L, 548, TITLE[1], 226, 650, RUST, True)
    text(L, 696, UNDER, 72, 450, SEC)
    # the circles fill the width from edge to edge; the line stands in the middle of a wider distance
    n = SOLID+HOLLOW
    first = (R-L-(n-2)*GAP-(2*SIDE+LINE))/2/sum(GROW**i for i in range(n))
    x = float(L)
    for i in range(n):
        if i == SOLID:
            line = round(x-GAP+SIDE)
            x += 2*SIDE+LINE-GAP
        q = round(first*GROW**i)
        circle(im, round(x)+q, BASE-q, q, i >= SOLID)
        x += 2*first*GROW**i+GAP
    g.rectangle((line, TOP, line+LINE-1, BASE+60), fill=RUST)
    for k in (0, 1):
        text(line-SIDE, TOP+62+k*112, WHO[k], 84, 600, RUST, True, True)
    for k in (0, 1):
        text(L, SAY+k*142, OWN[k], 132, 650, INK, True)
        text(line+LINE+SIDE, SAY+k*142, RENT[k], 132, 650, INK, True)
    text(L, BASE+130, SIZE, 56, 450, SEC)
    text(L, H-172, FOOT[0], 46, 450, MUTED)
    text(L, H-106, FOOT[1], 46, 450, MUTED)
    return im


def pictures():
    """the card and its two previews, as build/count.py asks for them"""
    im = draw()
    yield 'CARD.png', im
    for w in (390, 1000):
        yield f'preview{w}.png', im.resize((w, round(im.height*w/im.width)), Image.Resampling.LANCZOS)


if __name__ == '__main__':
    if '--write' in sys.argv:
        for n, i in pictures():
            i.save(ROOT/n, optimize=True)
