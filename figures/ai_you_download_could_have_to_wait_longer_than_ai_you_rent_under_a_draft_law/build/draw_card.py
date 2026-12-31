"""Draws CARD.png and two previews from tables/longest_wait.tsv and tables/the_rules.tsv. Needs Pillow: python3 -B build/draw_card.py --write"""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, L, R = 3000, 130, 2870
paper, ink, sec, muted = '#faf9f5', '#141413', '#4a4843', '#66625a'
rust, yellow = '#b3311a', '#ffe27a'
FILL = {'first_period_days': '#3c4a5f', 'first_extension_days': '#6d7d94', 'second_extension_days': rust}
DAY = 35                                          # pixels a day, one scale for both bars
MARKED = ('release the model weights', 'a second time, by not more than 15 days,')


@lru_cache(None)
def font(n, w, serif=False):
    f = ImageFont.truetype(ROOT/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2'), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def table(name):
    with (ROOT/'tables'/name).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def draw():
    im = Image.new('RGB', (W, 3600), paper)
    g = ImageDraw.Draw(im)

    def text(x, y, s, n, w=450, c=ink, serif=False, anchor='ls'):
        f = font(n, w, serif)
        b = g.textbbox((x, y), s, font=f, anchor=anchor)
        if n < 44 or b[0] < L-10 or b[2] > R+10:
            raise ValueError('out of the card: '+s+str(b))
        g.text((x, y), s, font=f, fill=c, anchor=anchor)

    text(L, 262, 'Downloads of the most powerful AI', 168, 640, ink, True)
    text(L, 460, 'could wait 15 days longer.', 168, 640, rust, True)
    text(L, 606, 'The longest wait after telling the government, under section 301 of a draft law', 70, 480, sec)

    y = 770
    for r in table('longest_wait.tsv'):
        text(L, y, r['card_label'], 84, 680)
        x, top, low = L, y+38, y+258
        for k, c in FILL.items():
            d = int(r[k])
            if not d:
                continue
            g.rectangle((x, top, x+d*DAY-7, low), fill=c)
            label = f'{d} days' if x == L else f'+{d}'+(' more' if k.startswith('second') else '')
            text(x+d*DAY//2-3, (top+low)//2, label, 84, 680, '#ffffff', anchor='mm')
            x += d*DAY
        text(x+36, low-52, r['longest_days']+' days', 168, 640, rust if int(r['second_extension_days']) else ink, True)
        y += 420

    s = next(r['words'] for r in table('the_rules.tsv') if r['rule'] == 'Second extension')
    y += -30
    text(L, y, 'The draft’s rule on the last 15 days', 70, 680)
    marked = [False]*len(s)
    for m in MARKED:
        if s.count(m) != 1:
            raise ValueError('marked words: '+m)
        marked[s.index(m):s.index(m)+len(m)] = [True]*len(m)
    n, step, pad = 104, 146, 62
    f = font(n, 520, True)
    lines, at, start = [], 0, 0
    for word in s.split(' '):                     # our line breaks, the words are the draft's
        end = at+len(word)
        if g.textlength(s[start:end], font=f) > R-L-2*pad:
            lines.append((start, at-1))
            start = at
        at = end+1
    lines.append((start, len(s)))
    top = y+44
    low = top+2*pad+step*len(lines)-26
    g.rectangle((L, top, R, low), fill='#ffffff', outline='#a39c8c', width=4)
    for i, (a, z) in enumerate(lines):
        x0, base = L+pad, top+pad+92+i*step
        k = a
        while k < z:
            e = k
            while e < z and marked[e] == marked[k]:
                e += 1
            if marked[k]:
                p, q = [x0+g.textlength(s[a:j], font=f) for j in (k, e)]
                g.rectangle((p-10, base-90, q+10, base+34), fill=yellow)
            k = e
        g.text((x0, base), s[a:z], font=f, fill=ink, anchor='ls')
    y = low+104
    text(L, y, 'Model weights: the file that you download.', 60, 560, sec)
    y += 104
    for t in ('A draft, not a law. It covers only the makers of the most powerful AI. Each extra 15 days would need a written reason.',
              'No approval would be needed under this section. Other sections could stop a launch for longer.',
              'The first 30 days would hold until a rule sets another period.',
              'SAFE AI Act, draft by Reps. Jacobs, Maloy and Beyer, Dec. 2, 2026, section 301, pages 46 and 47, set in our type.'):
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
