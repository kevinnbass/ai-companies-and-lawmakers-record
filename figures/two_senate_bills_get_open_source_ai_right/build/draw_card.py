"""Draws CARD.png and two previews: a beam, open-source AI, stands on the solid word "support"; the word "regulate" above it is hollow.
Run python3 -B build/draw_card.py --write. It needs Pillow, build/fonts and tables/the_two_sentences.tsv."""
import csv
import sys
from datetime import date
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, R, SS = 3000, 2800, 130, 2870, 3
paper, ink, sec, muted, rust = '#faf9f5', '#141413', '#4a4843', '#77736a', '#9a3e20'
NO, BEAM0, BEAM1, YES = 1400, 1698, 1908, 2265       # baseline of the hollow word, the beam, baseline of the solid word
BIG = 730                                            # one size for both words


def need(ok, what):
    if not ok:
        raise ValueError(what)


def font(n, w, serif=False):
    f = ImageFont.truetype(ROOT/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2'), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def source(r):
    d = date.fromisoformat(r['day'])
    return f"{r['bill']}, section {r['section']}, {d:%B} {d.day}, {d.year}"


def draw():
    with (ROOT/'tables/the_two_sentences.tsv').open(encoding='utf-8', newline='') as f:
        rows = {r['bill']: r for r in csv.DictReader(f, delimiter='\t')}
    a, b = rows['S. 5953'], rows['S. 5896']
    no, yes = a['marked'].split()[0], b['marked'].split()[0]
    need((no, yes) == ('regulate', 'support') and a['words'].startswith('Nothing in this Act shall') and b['words'].startswith('The Secretary shall'), 'the two sentences')

    big = Image.new('RGB', (W*SS, H*SS), paper)
    d, f = ImageDraw.Draw(big), font(BIG*SS, 640, True)

    def left(s):
        t = Image.new('L', (W*SS, H*SS))                 # the ink itself, not the letter's box, stands on the left edge
        ImageDraw.Draw(t).text((L*SS, NO*SS), s, font=f, fill=255, anchor='ls')
        return 2*L*SS-t.getbbox()[0]
    line = 5*SS
    d.text((left(no)+line, NO*SS), no, font=f, fill=paper, stroke_width=line, stroke_fill=sec, anchor='ls')
    x = left(yes)
    d.text((x, YES*SS), yes, font=f, fill=rust, anchor='ls')
    end = x+d.textlength(yes[:-1], font=f)-4*SS          # the beam lies on six letters; the last one stands up behind it
    d.rectangle([L*SS, BEAM0*SS, round(end), BEAM1*SS-1], fill=ink)
    im = big.resize((W, H), Image.Resampling.LANCZOS)
    g = ImageDraw.Draw(im)

    def text(x, y, s, n, w=450, c=ink, serif=False):
        f = font(n, w, serif)
        q = g.textbbox((x, y), s, font=f, anchor='ls')
        need(n >= 44 and q[0] >= L-12 and q[2] <= R+12 and q[3] <= H-60, 'out of the card: '+s+str(q))
        g.text((x, y), s, font=f, fill=c, anchor='ls')

    text(L, 290, 'Two Senate bills get', 232, 640, ink, True)
    text(L-4, 530, 'open-source AI ', 232, 640, ink, True)
    text(L-4+g.textlength('open-source AI ', font=font(232, 640, True)), 530, 'right.', 232, 640, rust, True)
    text(L, 676, 'What they tell the Commerce Secretary about AI that you can download and own', 68, 430, sec)
    text(1600, NO+165, 'One bill gives no such power.', 96, 600, ink, True)
    text(L+60, BEAM1-58, 'open-source AI', 150, 600, paper, True)
    text(1600, YES+165, 'The other bill orders it.', 96, 600, rust, True)
    text(L, 2640, 'Neither is law; both end with this Congress on January 3, 2027. The order is for American models; the Secretary picks the steps.', 44, 420, muted)
    text(L, 2708, 'Sources: '+source(a)+'; '+source(b)+'.', 44, 420, muted)
    return im


def pictures():
    im = draw()
    yield 'CARD.png', im
    for w in (390, 1000):
        yield f'preview{w}.png', im.resize((w, round(im.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__':
    if '--write' in sys.argv:
        for n, i in pictures():
            i.save(ROOT/n)
            print(n, i.size)
