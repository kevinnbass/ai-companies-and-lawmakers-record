"""Draws CARD.png and two previews: Dario Amodei's sentence as a staircase. Needs Pillow: python3 build/draw_card.py"""
import csv
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, R = 3000, 3000, 130, 2870
paper, ink, sec, muted, rule = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0'
rust, wash = '#9a3e20', '#eeebe2'
SENTENCE = 'legislation which ties the amount of available AI R&D compute to clear security milestones or standards'
Y_WORDS, X_WORDS = 'the amount of available AI R&D compute', 'clear security milestones or standards'


@lru_cache(None)
def font(n, w, serif=False, italic=False):
    f = ImageFont.truetype(ROOT/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2'), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def draw():
    with (ROOT/'tables/the_words.tsv').open(encoding='utf-8', newline='') as f:
        words = ' '.join(r['words'] for r in csv.DictReader(f, delimiter='\t'))
    if SENTENCE not in words or Y_WORDS not in SENTENCE or X_WORDS not in SENTENCE:
        raise ValueError('the sentence on the axes is not in the table')
    im = Image.new('RGB', (W, H), paper)
    g = ImageDraw.Draw(im)

    def text(x, y, s, n, w=450, c=ink, serif=False, a='ls'):
        f = font(n, w, serif)
        b = g.textbbox((x, y), s, font=f, anchor=a)
        if b[0] < L-10 or b[2] > R+10 or b[3] > H-40:
            raise ValueError('out of the card: '+s+str(b))
        g.text((x, y), s, font=f, fill=c, anchor=a)
        return b

    text(L, 285, 'Anthropic backs a law that could', 172, 640, ink, True)
    text(L, 480, 'hold back AI you can download.', 172, 640, rust, True)
    text(L, 610, 'CEO Dario Amodei supports tying computing power to security. His sentence, drawn:', 64, 420, sec)

    # the staircase: five equal steps, no numbers, because the sentence has none
    x0, x1, base, top = 300, 2390, 2350, 1010
    n = 5
    sw, sh = (x1-x0)/n, (base-190-top)/(n-1)
    P = []
    for i in range(n):
        y = base-190-i*sh
        P += [(x0+i*sw, y), (x0+(i+1)*sw, y)]
    low = P[0][1]
    g.polygon(P+[(x1+130, P[-1][1]), (x1+130, low), (x0, low)], fill=wash)
    for x in range(int(x0), int(x1)+250, 34):
        g.line([(x, low), (x+16, low)], fill=rust, width=7)
    g.line(P+[(x1+130, P[-1][1])], fill=ink, width=16, joint='curve')
    g.line([(x0, base), (R-120, base)], fill=ink, width=5)
    g.line([(x0, base), (x0, 850)], fill=ink, width=5)
    g.polygon([(R-90, base), (R-128, base-17), (R-128, base+17)], fill=ink)
    g.polygon([(x0, 812), (x0-17, 850), (x0+17, 850)], fill=ink)

    # his words are the axes
    lab = Image.new('RGBA', (1500, 120), (0, 0, 0, 0))
    ImageDraw.Draw(lab).text((750, 85), '\u201c'+Y_WORDS+'\u201d', font=font(66, 520, True), fill=ink, anchor='ms')
    lab = lab.rotate(90, expand=True)
    im.paste(lab, (150, int((base+850)/2-750)), lab)
    text((x0+R-120)/2, base+98, '\u201c'+X_WORDS+'\u201d', 66, 520, ink, True, 'ms')

    # the two kinds of AI
    r = 30
    g.ellipse([x1+130-r, P[-1][1]-r, x1+130+r, P[-1][1]+r], fill=ink)
    text(x1+130+r, P[-1][1]-172, 'AI you rent', 104, 640, ink, True, 'rs')
    text(x1+130+r, P[-1][1]-84, 'The company can lock up its files', 58, 420, sec, False, 'rs')
    g.ellipse([x0+sw/2-r, low-r, x0+sw/2+r, low+r], fill=rust)
    text(x0+sw/2+80, low+112, 'AI you can download', 104, 640, rust, True)
    text(x0+sw/2+80+1010, low+112, 'Its files are public, on purpose', 58, 420, sec)

    # the distance between them
    gx = x1+130
    g.line([(gx, P[-1][1]+80), (gx, low-50)], fill=rust, width=7)
    g.polygon([(gx, P[-1][1]+52), (gx-19, P[-1][1]+94), (gx+19, P[-1][1]+94)], fill=rust)
    g.polygon([(gx, low-22), (gx-19, low-64), (gx+19, low-64)], fill=rust)
    m = (P[-1][1]+low)/2
    for k, s in enumerate(('computing', 'power', 'at stake')):
        text(gx+45, m-60+k*78, s, 62, 620, rust)

    g.line([(L, 2560), (R, 2560)], fill=rule, width=4)
    text(L, 2652, 'He names no bill, and wants such rules only for companies at or near the front.', 58, 600, ink)
    text(L, 2734, 'The stairs, and where each AI stands on them, are ours; his sentence has no numbers. A security test', 50, 420, sec)
    text(L, 2800, 'could also ask for things an open model can meet. Anthropic says it never asked for a ban on open models.', 50, 420, sec)
    text(L, 2894, 'Dario Amodei on X, December 30, 2026; \u201cWe Must Pace the Frontier, Part 2\u201d, November 2026; Anthropic, July 27, 2026', 44, 420, muted)
    return im


def pictures():
    c = draw()
    return [('CARD.png', c)]+[(f'preview{w}.png', c.resize((w, round(H*w/W)), Image.LANCZOS)) for w in (1000, 390)]


if __name__ == '__main__':
    for name, im in pictures():
        im.save(ROOT/name)
