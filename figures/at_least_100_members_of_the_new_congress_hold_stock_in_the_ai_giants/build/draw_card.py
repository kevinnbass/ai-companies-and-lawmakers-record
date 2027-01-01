"""Draws the card from tables/the_100_members.tsv: one row a member, one column a company."""
import csv
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
PAPER, INK, SEC, RULE, RUST, PALE, DARK = '#faf9f5', '#141413', '#4a4843', '#cfc9bb', '#9a3e20', '#ebe7dc', '#8d877a'
W, L, R = 3000, 110, 2890
C = ['Microsoft', 'Apple', 'Alphabet', 'Amazon', 'Nvidia', 'Meta']
SHORT = {'Gilbert Ray Cisneros, Jr.': 'Cisneros'}


def font(n, w, serif=False):
    f = ImageFont.truetype(str(ROOT/'build'/'fonts'/('newsreader.woff2' if serif else 'inter.woff2')), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def members():
    with (ROOT/'tables'/'the_100_members.tsv').open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def draw():
    M = members()
    top = {m['member'] for m in sorted(M, key=lambda m: -float(m['low_end'] or 0))[:10]}
    im = Image.new('RGB', (W, 3640), PAPER)
    g = ImageDraw.Draw(im)
    t = font(184, 650, True)
    g.text((L, 226), 'At least 100 in the new Congress', font=t, fill=INK, anchor='ls')
    g.text((L, 428), 'hold stock in AI giants', font=t, fill=RUST, anchor='ls')
    s = font(64, 520)
    g.text((L, 548), 'Each row is one member’s household. Red is Microsoft: 63 of the 100.', font=s, fill=SEC, anchor='ls')
    y0, h, nv, w, name = 990, 42, 250, 152, 290
    for p, x, label in (('R', L, 'Republicans'), ('D', L+1450, 'Democrats')):
        P = [m for m in M if m['party'] == p]
        P.sort(key=lambda m: (m['Microsoft'] != 'yes', -float(m['low_end'] or 0), m['member']))
        x0 = x+name
        g.text((x0, 716), f'{len(P)} {label}', font=font(96, 650, True), fill=INK, anchor='ls')
        X = [x0]+[x0+nv+14+i*w for i in range(5)]
        D = [nv]+[w-10]*5
        for c, a, d in zip(C, X, D):
            k = sum(m[c] == 'yes' for m in P)
            on = c == 'Microsoft'
            if on:
                g.text((a+d/2, 888), c, font=font(58, 700), fill=RUST, anchor='ms')
            else:
                up = C.index(c) % 2 == 1
                g.text((a+d/2, 832 if up else 888), c, font=font(44, 600), fill=SEC, anchor='ms')
            g.text((a+d/2, 966), str(k), font=font(88 if on else 58, 700), fill=RUST if on else SEC, anchor='ms')
        for i, m in enumerate(P):
            y = y0+i*h
            if m['member'] in top:
                n = SHORT.get(m['member'], m['member'].split()[-1])
                g.text((x0-22, y+h/2-2), n, font=font(45, 600), fill=INK, anchor='rm')
            for c, a, d in zip(C, X, D):
                g.rectangle((a, y+3, a+d, y+h-4), fill=(RUST if c == 'Microsoft' else DARK) if m[c] == 'yes' else PALE)
    y = y0+56*h+78
    f = font(47, 500)
    for q in ('The member’s own stock, joint, a spouse’s or a child’s. Funds don’t count. Named: the ten largest holdings.',
              '“At least”: most senators’ forms aren’t in it. Nothing here shows that stock moved a vote.',
              'Source: House financial disclosures filed in 2026, with trades reported through December.'):
        g.text((L, y), q, font=f, fill=SEC, anchor='ls')
        assert g.textlength(q, font=f) <= R-L, q
        y += 64
    return im.crop((0, 0, W, y+10))


def pictures():
    im = draw()
    yield 'CARD.png', im
    for n in (1000, 390):
        yield f'CARD_{n}.png', im.resize((n, round(im.height*n/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__':
    for n, im in pictures():
        im.save(ROOT/n)
        print(n, im.size)
