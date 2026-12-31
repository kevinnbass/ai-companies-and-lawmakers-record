"""Draws CARD.png and two previews: two passages cut out of the print of the Congressional Record, page S4752, with the key words marked. Needs Pillow: python3 -B build/draw_card.py --write"""
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, L, R = 3000, 124, 2876                       # the cut-outs are 2752 wide
paper, ink, sec, muted = '#faf9f5', '#141413', '#4a4843', '#66625a'
rust, yellow = '#b3311a', '#ffe27a'
# marks in points of the print, counted from the left edge and the top of each cut-out: left, top, right, bottom
MARKS = {'the_reason.png': [(147.5, 36.7, 171.2, 45.6), (1.0, 45.6, 171.2, 54.5), (1.0, 54.5, 132.8, 63.3)], 'the_objection.png': [(57.0, 0.3, 94.9, 9.0)]}


@lru_cache(None)
def font(n, w, serif=False):
    f = ImageFont.truetype(ROOT/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2'), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def passage(name):
    with Image.open(ROOT/'build/crops'/name) as im:
        im = im.convert('RGB')
    under = Image.new('RGB', im.size, '#ffffff')
    g = ImageDraw.Draw(under)
    for m in MARKS[name]:
        g.rectangle([round(v*16) for v in m], fill=yellow)
    return ImageChops.multiply(im, under)        # the print stays black on the yellow


def draw():
    im = Image.new('RGB', (W, 3700), paper)
    g = ImageDraw.Draw(im)

    def text(y, s, n, w=450, c=ink, serif=False):
        f = font(n, w, serif)
        b = g.textbbox((L-34, y), s, font=f, anchor='ls')
        if n < 44 or b[2] > R+10:
            raise ValueError('out of the card: '+s+str(b))
        g.text((L-34, y), s, font=f, fill=c, anchor='ls')

    def box(y, name):
        p = passage(name)
        h = p.height+88
        g.rectangle((L-34, y, R+34, y+h), fill='#ffffff', outline='#a39c8c', width=4)
        im.paste(p, (L, y+44))
        return y+h

    text(262, 'It took one senator to stop', 214, 640, ink, True)
    text(490, 'a rule for every advanced AI', 214, 640, rust, True)
    text(626, 'Rand Paul in the Senate, September 16, 2026, on the day the bill was introduced', 70, 560, sec)
    y = box(694, 'the_reason.png')
    text(y+110, 'A little later, on the same page', 70, 560, sec)
    y = box(y+152, 'the_objection.png')
    y += 100
    for t in ('One objection stops only the quick way, by unanimous consent. The usual way, through a committee, stayed open.',
              'The bill, S. 5417 by Senator John Kennedy, would require a way for a human to shut down every advanced AI system.',
              'Congressional Record, page S4752. The first passage runs over a column break, joined here.'):
        text(y, t, 49, 430, muted)
        y += 70
    return im.crop((0, 0, W, y+16))


def pictures():
    c = draw()
    return [('CARD.png', c)]+[(f'preview{w}.png', c.resize((w, round(c.height*w/W)), Image.Resampling.LANCZOS)) for w in (1000, 390)]


if __name__ == '__main__' and '--write' in sys.argv:
    for name, im in pictures():
        im.save(ROOT/name)
        print(name, im.size)
