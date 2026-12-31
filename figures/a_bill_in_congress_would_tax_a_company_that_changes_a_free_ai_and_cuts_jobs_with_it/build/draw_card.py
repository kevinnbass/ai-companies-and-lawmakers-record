"""Draws CARD.png and two previews: the bill's tax rate against unemployment, as one solid shape. Needs Pillow: python3 build/draw_card.py --write"""
import csv, sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, R = 3200, 3300, 140, 3060
paper, ink, sec, muted, rust = '#faf9f5', '#141413', '#4a4843', '#6f6b62', '#9a3e20'
BASE, POINT, FROM, STEP = 2860, 126, 3, 335      # y of 0%, pixels for one point of the rate, first unemployment on the card, pixels for one point of it


def need(ok, what):
    if not ok:
        raise ValueError(what)


def rate(u):
    """section 4491(b)(3): 2 percent, from 5 percent one for one up to 7, then twice the distance from 5"""
    return 2 if u <= 5 else 2+u-5 if u <= 7 else 2+2*(u-5)


def table():
    with (ROOT/'tables/the_rates.tsv').open(encoding='utf-8', newline='') as f:
        t = {float(r['unemployment_percent']): (float(r['rate_on_token_value_percent']), float(r['rate_on_sales_percent'])) for r in csv.DictReader(f, delimiter='\t')}
    for u, (tokens, sales) in t.items():
        need(abs(tokens-rate(u)) < 1e-6 and abs(sales-rate(u)-1) < 1e-6, f'rate at {u}')
    return t


@lru_cache(None)
def font(n, w, serif=False):
    f = ImageFont.truetype(ROOT/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2'), n)
    f.set_variation_by_axes([w, 72] if serif else [32, w])
    return f


def draw():
    t = table()
    X, Y = lambda u: L+(u-FROM)*STEP, lambda r: BASE-r*POINT
    S = 2                                         # the shape is drawn twice as large, for clean slopes
    big = Image.new('RGB', (W*S, H*S), paper)
    edge = FROM+(W-L)/STEP                        # the unemployment at the right edge of the paper
    shape = [(0, Y(0)), (0, Y(rate(FROM))), (X(5), Y(t[5][0])), (X(7), Y(t[7][0])), (X(7), Y(2+2*(7-5))), (X(10), Y(t[10][0])), (W, Y(rate(edge))), (W, Y(0))]
    ImageDraw.Draw(big).polygon([(x*S, y*S) for x, y in shape], fill=rust)
    im = big.resize((W, H), Image.Resampling.LANCZOS)
    g = ImageDraw.Draw(im)

    def text(x, y, s, f, c=ink, right=False, middle=False):
        """the ink itself starts (or ends, or has its middle) at x; y is the line it stands on"""
        b = g.textbbox((0, 0), s, font=f, anchor='ls')
        x0 = x-b[2] if right else x-(b[0]+b[2])/2 if middle else x-b[0]
        need(x0+b[0] >= L-2 and x0+b[2] <= R+2 and y+b[3] <= H-60, 'out of the card: '+s)
        g.text((x0, y), s, font=f, fill=c, anchor='ls')

    head = font(208, 600, True)
    text(L, 320, 'Change a free AI and cut jobs:', head)
    text(L, 552, 'a bill would tax you.', head, rust)
    text(L, 738, 'The more people are out of work, the higher the rate.', font(78, 420), sec)

    for u, n in ((5, 230), (10, 400)):
        y = Y(t[u][0])
        g.line((X(u), y+10, X(u), BASE), fill=paper, width=6)
        text(X(u), y-60, f'{t[u][0]:g}%', font(n, 600, True), rust, right=True)
    small = font(66, 560)
    text(X(5), BASE+104, '5% unemployment', small, middle=True)
    text(X(7), BASE+104, '7%', small, middle=True)
    text(X(10), BASE+104, '10% unemployment', small, middle=True)
    for k, s in enumerate(('The tax: a share', 'of the value of', 'what your AI', 'reads and writes')):
        text(X(7)+70, BASE-448+k*122, s, font(104, 520, True), paper)

    foot = font(47, 420)
    text(L, H-168, 'Closed AI pays the same rates. A free AI here is one that you download. The Treasury would set the value.', foot, muted)
    text(L, H-100, f'If {t[5][1]:g}% of your AI sales ({t[10][1]:g}% at 10% unemployment) is more, you would owe that instead. H.R. 10044, August 6, 2026, section 101.', foot, muted)
    return im


def pictures():
    im = draw()
    yield 'CARD.png', im
    for w in (390, 1000):
        yield f'preview{w}.png', im.resize((w, round(im.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__':
    if '--write' in sys.argv:
        for n, i in pictures():
            i.save(ROOT/n, optimize=True)
