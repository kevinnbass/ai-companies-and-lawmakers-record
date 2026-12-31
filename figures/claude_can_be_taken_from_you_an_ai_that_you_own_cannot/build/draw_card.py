"""Draws CARD.png and its two previews from the words below and the fonts beside this file.  python3 -IB draw_card.py
Two equal weights. Claude hangs on Anthropic's thread and is lifted off, an empty ring stays with you. The AI you own rests on your ground."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
W, H, L, R = 3000, 3500, 130, 2870
PAPER, INK, SEC, MUTED, RUST = '#faf9f5', '#141413', '#4a4843', '#77736a', '#9a3e20'
RADIUS, GROUND, THICK = 390, 2980, 12       # the two weights, the ground line
X1, X2 = L+RADIUS+200, R-RADIUS-200         # both stand equally far from the edges
LIFT = 900                                  # how far Claude is lifted
TITLE = ('Claude can be taken from you.', 'An AI that you own cannot.')
QUOTE = ('“once weights are released', 'they cannot be withdrawn”')
WHO = ('Dario Amodei, CEO of Anthropic, July 2026', 'Weights: the file that you download')
FOOT = ('A law can still forbid you to use a model, and its maker can end new downloads.',
        'Source: Dario Amodei, “Our position on open-weights models”, Anthropic, July 27, 2026. The drawing is ours.')


def font(n, w, serif=False):
    f = ImageFont.truetype(HERE/'fonts'/('newsreader.woff2' if serif else 'inter.woff2'), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def draw():
    k = 2                                   # shapes are drawn twice as large, for smooth edges
    big = Image.new('RGB', (W*k, H*k), PAPER)
    s = ImageDraw.Draw(big)
    rest = GROUND-RADIUS                    # centre of a weight that rests on the ground

    def disc(x, y, c):
        s.ellipse([v*k for v in (x-RADIUS, y-RADIUS, x+RADIUS, y+RADIUS)], fill=c)

    s.rectangle([v*k for v in (X1-5, 882, X1+5, rest-LIFT)], fill=INK)
    disc(X1, rest-LIFT, INK)
    n = 48
    for i in range(n):
        s.arc([v*k for v in (X1-RADIUS, rest-RADIUS, X1+RADIUS, rest+RADIUS)], (i+.2)*360/n, (i+.75)*360/n, fill=MUTED, width=8*k)
    disc(X2, rest, RUST)
    s.rectangle([v*k for v in (L, GROUND, R, GROUND+THICK)], fill=INK)
    im = big.resize((W, H), Image.Resampling.LANCZOS)
    g = ImageDraw.Draw(im)
    boxes = []

    def text(x, y, t, size, w, c, serif=False, align='l'):
        f = font(size, w, serif)
        if align == 'l':                    # the ink, not the box, stands on the edge
            m = Image.new('L', (3400, 500))
            ImageDraw.Draw(m).text((100, 300), t, font=f, anchor='ls', fill=255)
            x -= m.point(lambda v: 255*(v > 100)).getbbox()[0]-100
        b = g.textbbox((x, y), t, font=f, anchor=align+'s')
        if size < 44 or b[0] < L-20 or b[2] > R+4 or b[3] > H-60:
            raise ValueError(f'out of bounds {t} {b}')
        if any(b[2] > o[0] and b[0] < o[2] and b[3] > o[1] and b[1] < o[3] for o in boxes):
            raise ValueError('overlap '+t)
        boxes.append(b)
        g.text((x, y), t, font=f, anchor=align+'s', fill=c)

    text(L, 300, TITLE[0], 200, 650, INK, True)
    text(L, 520, TITLE[1], 200, 650, RUST, True)
    text(X1, 836, 'Anthropic', 120, 650, INK, True, 'm')
    text(X1, rest-LIFT+30, 'Claude', 172, 650, PAPER, True, 'm')
    text(X1, rest-LIFT+140, 'you rent it', 68, 500, PAPER, False, 'm')
    text(X2, rest-46, 'Open-source', 106, 650, PAPER, True, 'm')
    text(X2, rest+64, 'AI', 106, 650, PAPER, True, 'm')
    text(X2, rest+166, 'you downloaded it', 68, 500, PAPER, False, 'm')
    y = rest-RADIUS-390                     # the quotation stands over the weight that nothing pulls
    text(X2, y, QUOTE[0], 94, 600, RUST, True, 'm')
    text(X2, y+116, QUOTE[1], 94, 600, RUST, True, 'm')
    text(X2, y+212, WHO[0], 54, 450, SEC, False, 'm')
    text(X2, y+284, WHO[1], 54, 450, SEC, False, 'm')
    text(L, GROUND+142, 'You', 120, 650, INK, True)
    text(L, H-174, FOOT[0], 46, 450, MUTED)
    text(L, H-106, FOOT[1], 46, 450, MUTED)
    return im


def pictures():
    im = draw()
    yield 'CARD.png', im
    for w in (390, 1000):
        yield f'preview{w}.png', im.resize((w, round(im.height*w/im.width)), Image.Resampling.LANCZOS)


if __name__ == '__main__':
    to = HERE.parent if HERE.name == 'build' else HERE
    for name, im in pictures():
        im.save(to/name, optimize=True)
