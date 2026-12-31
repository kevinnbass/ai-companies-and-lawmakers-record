"""Draws CARD.png and two previews: an arch, the product built around an AI, whose keystone, the AI, is pulled out.
python3 -IB build/draw_card.py --write   The sentence in the arch comes from tables/the_words.tsv, the fonts from build/fonts."""
import csv, math, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, R = 3000, 3300, 130, 2870
PAPER, INK, SEC, MUTED, RUST = '#faf9f5', '#141413', '#4a4843', '#77736a', '#9a3e20'
TITLE = ('A top Democrat warned California', 'about AI kill switches.', 'Now they’re back.')
UNDER = ('In December 2026 another Democrat, State Senator Jerry McNerney,',
         'brought a bill: makers of the biggest AI models would need an emergency shutdown plan.')
SENTENCE = ('No entrepreneur', 'would want to build', 'a product around', 'an AI system', 'if the developer could', 'pull the plug', 'at any time.')
HOT = 5                              # from this line on the sentence is rust, like the stone
WHO = 'Rep. Zoe Lofgren, letter of August 7, 2024'
STONE = 'the AI'
FOOT = 'The letter is about SB 1047, vetoed in 2024, and not about SB 13, the new bill. SB 13 doesn’t say if it means copies that others run.'
CX, CY = W//2, 2700                  # middle of the arch, height of its spring line
OUT, IN, N, LIFT = R-W//2, 980, 13, 330  # outer and inner radius, stones, how far the keystone is out
PIER, JOINT = 262, 14                # height of the two feet, width of the joints


def font(n, w, serif=False):
    f = ImageFont.truetype(ROOT/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2'), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def stones(k=4):
    """the arch, drawn k times as large and made small again for clean edges"""
    im = Image.new('RGB', (W, H), PAPER)
    for color in (INK, RUST):
        m = Image.new('L', (W*k, H*k), 0)
        g = ImageDraw.Draw(m)
        for i in range(N):
            key = i == N//2
            if key != (color == RUST):
                continue
            up = LIFT if key else 0
            a, b = math.pi*i/N, math.pi*(i+1)/N
            p = []
            for r, back in ((OUT, False), (IN, True)):
                d = math.asin(JOINT/2/r)     # joints of one width from the inside to the outside
                arc = [a+d+(b-a-2*d)*j/180 for j in range(181)]
                p += [(k*(CX-r*math.cos(t)), k*(CY-up-r*math.sin(t))) for t in (arc[::-1] if back else arc)]
            g.polygon(p, fill=255)
        if color == INK:
            for x in (CX-OUT, CX+IN):
                g.rectangle((k*x, k*(CY+JOINT//2), k*(x+OUT-IN)-1, k*(CY+PIER)-1), fill=255)
        im.paste(color, (0, 0), m.resize((W, H), Image.Resampling.LANCZOS))
    return im


def draw():
    with (ROOT/'tables/the_words.tsv').open(encoding='utf8', newline='') as f:
        if ' '.join(SENTENCE) not in [r['words'] for r in csv.DictReader(f, delimiter='\t') if 'page 2' in r['place']]:
            raise ValueError('the sentence is not in the table')
    im = stones()
    g = ImageDraw.Draw(im)
    boxes = []

    def text(x, y, s, n, w, c, serif=False, align='l'):
        f = font(n, w, serif)
        b = g.textbbox((x, y), s, font=f, anchor=align+'s')
        if n < 44 or b[0] < L-20 or b[2] > R+4 or b[3] > H-60:
            raise ValueError(f'out of bounds {s} {b}')
        if any(b[2] > o[0] and b[0] < o[2] and b[3] > o[1] and b[1] < o[3] for o in boxes):
            raise ValueError('overlap '+s)
        boxes.append(b)
        g.text((x, y), s, font=f, anchor=align+'s', fill=c)

    text(L, 270, TITLE[0], 172, 650, INK, True)
    text(L, 460, TITLE[1], 172, 650, INK, True)
    text(L, 650, TITLE[2], 172, 650, RUST, True)
    for i, s in enumerate(UNDER):
        text(L, 780+i*88, s, 66, 450, SEC)
    for i, s in enumerate(SENTENCE):
        s = ('“' if i == 0 else '')+s+('”' if i == len(SENTENCE)-1 else '')
        text(CX, 2010+i*135, s, 132, 540, RUST if i >= HOT else INK, True, 'm')
    text(CX, CY+PIER, WHO, 54, 450, SEC, align='m')
    text(L, H-110, FOOT, 46, 450, MUTED)
    text(CX+230, CY-LIFT-OUT+225, STONE, 132, 600, RUST, True)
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
