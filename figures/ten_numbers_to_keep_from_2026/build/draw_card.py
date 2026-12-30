"""Draws CARD.png and three previews: ten numbers, one row each, out of tables/the_ten.tsv."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, L, RR = 3600, 110, 3490
PAPER, INK, SEC, MUTE, RULE, RUST, GREEN = '#faf9f5', '#141413', '#4a4843', '#77736a', '#d9d3c5', '#b23a14', '#2f6b4a'
FOOT = '1: gifts from people who list Anthropic as their employer. 3: Facebook co-founder Dustin Moskovitz and Cari Tuna; $1 million went to Republicans for Clinton. 4: dark money comes from nonprofits that don’t have to name donors; large is $20 million or more. 5: signed, not paid. 8 and 9: committed; 8 includes USAID staff who oversaw projects. 10: not binding, at the offering price of $83.'
QUESTION, ANSWER = 'Like, who elected you and Sam Altman?', 'No one, no one. Honestly, no one.'


def table(n):
    with (ROOT/'tables'/(n+'.tsv')).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


@lru_cache(None)
def font(s, w=550, serif=False):
    f = ImageFont.truetype(str(ROOT/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2')), s)
    f.set_variation_by_axes([w, 48] if serif else [26, w])
    return f


def draw():
    im = Image.new('RGB', (W, 5000), PAPER)
    d = ImageDraw.Draw(im)

    def t(x, y, s, size, w=550, c=INK, serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        if size < 56:
            raise ValueError('too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor='ls')
        return d.textlength(s, font=font(size, w, serif))

    def lines(s, size, w, width):
        out, line = [], ''
        for z in s.split():
            if line and d.textlength(line+' '+z, font=font(size, w)) > width:
                out.append(line)
                line = z
            else:
                line = (line+' '+z).strip()
        return out+[line]

    def even(s, size, w, width):
        """two lines of about one length, when it takes two"""
        k = len(lines(s, size, w, width))
        while k == 2 and len(lines(s, size, w, width-20)) == 2:
            width -= 20
        return lines(s, size, w, width)

    x = t(L, 232, 'Ten numbers to keep ', 230, 600, serif=True)
    t(L+x, 232, 'from 2026', 230, 600, RUST, serif=True)
    x = t(L, 366, 'AI companies and AI safety', 88, 700, RUST)
    t(L+x+70, 366, 'USAID and the Gates Foundation', 88, 700, GREEN)
    d.line((L, 408, RR, 408), fill=INK, width=6)
    y, X, N = 408, 1500, 230
    rows = table('the_ten')
    for i, r in enumerate(rows):
        c = GREEN if r['kind'] == 'aid' else RUST
        two = even(r['line'], 94, 650, RR-X)
        if len(two) > 2:
            raise ValueError('three lines: '+r['line'])
        h = 318
        t(L, y+h/2+62, r['place'], 84, 600, MUTE)
        t(N, y+h/2+62, r['number'], 190, 640, c, serif=True, width=X-N-70)
        top = y+(94 if len(two) == 2 else 146)
        for j, s in enumerate(two):
            t(X, top+j*97, s, 94, 650)
        t(X, top+(len(two)-1)*97+87, r['second_line'], 84, 500, SEC, width=RR-X)
        y += h
        if i < len(rows)-1:
            d.line((L, y, RR, y), fill=RULE, width=4)
    d.rectangle((0, y, W, y+306), fill=INK)
    t(L, y+118, '60 Minutes, Nov. 16, 2025, on the decisions on AI: “'+QUESTION+'”', 86, 550, PAPER, width=RR-L)
    t(L, y+246, 'Anthropic’s CEO Dario Amodei: “'+ANSWER+'”', 118, 600, PAPER, serif=True, width=RR-L)
    y += 306+94
    for s in lines(FOOT, 72, 500, RR-L):
        t(L, y, s, 72, 500, SEC)
        y += 88
    return im.crop((0, 0, W, int(y-30)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size)
