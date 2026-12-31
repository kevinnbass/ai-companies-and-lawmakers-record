"""Draws CARD.png and two previews: section 703 of the draft, whole and word for word from tables/the_section.tsv, with the key words marked. Needs Pillow: python3 -B build/draw_card.py --write"""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, L, R = 3000, 130, 2870
paper, ink, sec, muted = '#faf9f5', '#141413', '#4a4843', '#66625a'
rust, yellow = '#b3311a', '#ffe27a'
MARKED = ('may not release the model weights', 'until the Director has accepted a remediation plan')


@lru_cache(None)
def font(n, w, serif=False):
    f = ImageFont.truetype(ROOT/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2'), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def section():
    with (ROOT/'tables/the_section.tsv').open(encoding='utf-8', newline='') as f:
        return next(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))['words']


def draw():
    im = Image.new('RGB', (W, 3600), paper)
    g = ImageDraw.Draw(im)

    def text(x, y, s, n, w=450, c=ink, serif=False):
        f = font(n, w, serif)
        b = g.textbbox((x, y), s, font=f, anchor='ls')
        if n < 44 or b[0] < L-10 or b[2] > R+10:
            raise ValueError('out of the card: '+s+str(b))
        g.text((x, y), s, font=f, fill=c, anchor='ls')

    text(L, 270, 'Flagged AI could still be sold,', 196, 640, ink, True)
    text(L, 482, 'but not given away.', 196, 640, rust, True)
    text(L, 620, 'What one letter about a broken safety plan would do under a draft AI law', 66, 480, sec)

    s = section()
    marked = [False]*len(s)
    for m in MARKED:
        if s.count(m) != 1:
            raise ValueError('marked words: '+m)
        marked[s.index(m):s.index(m)+len(m)] = [True]*len(m)
    n, step, pad = 112, 158, 66
    f = font(n, 520, True)
    lines, at, start = [], 0, 0
    for word in s.split(' '):                     # our line breaks, the words are the draft's
        end = at+len(word)
        if g.textlength(s[start:end], font=f) > R-L-2*pad:
            lines.append((start, at-1))
            start = at
        at = end+1
    lines.append((start, len(s)))
    top = 706
    low = top+2*pad+step*len(lines)-30
    g.rectangle((L, top, R, low), fill='#ffffff', outline='#a39c8c', width=4)
    for i, (a, z) in enumerate(lines):
        x0, base = L+pad, top+pad+100+i*step
        k = a
        while k < z:
            e = k
            while e < z and marked[e] == marked[k]:
                e += 1
            if marked[k]:
                p, q = [x0+g.textlength(s[a:j], font=f) for j in (k, e)]
                g.rectangle((p-10, base-98, q+10, base+36), fill=yellow)
            k = e
        g.text((x0, base), s[a:z], font=f, fill=ink, anchor='ls')
    y = low+134
    text(L, y, 'This section doesn’t say a word about selling access.', 88, 680, rust)
    y += 104
    text(L, y, 'Findings letter: sent when a company broke its safety plan, or when the plan falls short.', 56, 480, sec)
    y += 76
    text(L, y, 'Model weights: the file that you download.', 56, 480, sec)
    y += 112
    for t in ('A draft, not a law. It covers makers of the most powerful AI. Other orders, or the company’s own plan, could stop both.',
              'SAFE AI Act, draft by Reps. Jacobs, Maloy and Beyer, Dec. 2, 2026, section 703, page 84, whole, set in our type.'):
        text(L, y, t, 48, 420, muted)
        y += 68
    return im.crop((0, 0, W, y+24))


def pictures():
    c = draw()
    return [('CARD.png', c)]+[(f'preview{w}.png', c.resize((w, round(c.height*w/W)), Image.Resampling.LANCZOS)) for w in (1000, 390)]


if __name__ == '__main__' and '--write' in sys.argv:
    for name, im in pictures():
        im.save(ROOT/name)
        print(name, im.size)
