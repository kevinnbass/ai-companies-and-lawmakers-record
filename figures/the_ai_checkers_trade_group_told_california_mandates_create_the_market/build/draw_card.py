"""draw_card.py OUT.png [OUT_390.png OUT_1000.png] : draws the card from build/crops (three cuts of the letter's page, as a browser shows it) and tables/three_days.tsv.
The same files always give the same picture."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont
H = Path(__file__).resolve().parent
W, L, R = 3000, 110, 2890
PAPER, INK, SEC, RULE, RUST, YELLOW = '#faf9f5', '#141413', '#4a4843', '#cfc9bb', '#9a3e20', '#ffe27a'
TITLE = [[('The AI checkers\u2019 own letter:', INK)], [('\u201cMandates create the market.\u201d', RUST)]]
SUB = 'PACT AI, their trade group, to California\u2019s governor. An IVO is an outside AI checker.'
FOOT = ['Cut from the letter\u2019s recommendations on the most advanced AI. The yellow is ours.',
        'Companies that use AI are members of the group, too. Source: pactai.org']


@lru_cache(None)
def font(n, w, serif=False):
    f = ImageFont.truetype(str(H/'fonts'/('newsreader.woff2' if serif else 'inter.woff2')), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def wrap(s, f, width):
    out = ['']
    for w in s.split():
        t = (out[-1]+' '+w).strip()
        if f.getlength(t) > width and out[-1]:
            out.append(w)
        else:
            out[-1] = t
    return out


def crop(name):
    im = Image.open(H/'crops'/name).convert('RGB')
    for r in csv.DictReader(open(H/'crops'/'yellow.tsv', encoding='utf8'), delimiter='\t'):
        if r['crop'] == name:
            b = tuple(int(r[k]) for k in ('left', 'top', 'right', 'bottom'))
            part = im.crop(b)
            im.paste(ImageChops.multiply(part, Image.new('RGB', part.size, YELLOW)), b)
    return im


def draw():
    im = Image.new('RGB', (W, 3700), PAPER)
    g = ImageDraw.Draw(im)
    y = 90
    for row in TITLE:
        y += 205
        x, f = L, font(196, 650, True)
        for part, c in row:
            if x+f.getlength(part) > R:
                raise SystemExit('TITLE TOO LONG')
            g.text((x, y), part, font=f, fill=c, anchor='ls')
            x += f.getlength(part)
    y += 134
    f = font(66, 520)
    if f.getlength(SUB) > R-L:
        raise SystemExit('SUB TOO LONG')
    g.text((L, y), SUB, font=f, fill=SEC, anchor='ls')
    y += 62
    top = y
    head, one, two = crop('head.png'), crop('mandates.png'), crop('certainty.png')
    back = head.getpixel((2, 2))
    hw = 1760
    head = head.resize((hw, round(head.height*hw/head.width)), Image.Resampling.LANCZOS)
    g.rectangle((L, top, R, top+head.height+50), fill=back)
    im.paste(head, (L+(R-L-hw)//2, top+30))
    y = top+head.height+50
    low = y+50+one.height+100+two.height+40
    g.rectangle((L, y, R, low), fill='white')
    im.paste(one, (L+10, y+50))
    y += 50+one.height
    g.line((L+30, y+50, L+330, y+50), fill=RULE, width=6)
    im.paste(two, (L+10, y+100))
    g.rectangle((L, top, R, low), outline=RULE, width=4)
    y = low+90
    days = list(csv.DictReader(open(H.parent/'tables'/'three_days.tsv', encoding='utf8'), delimiter='\t'))
    xs = [L, L+870, L+1690]
    ws = [800, 760, R-L-1690]
    g.line((L, y, R, y), fill=INK, width=6)
    last = y
    for i, (r, x, w) in enumerate(zip(days, xs, ws)):
        c = RUST if i == 1 else INK
        g.ellipse((x, y-17, x+34, y+17), fill=c)
        g.text((x, y+92), r['card_day'], font=font(64, 720), fill=c, anchor='ls')
        z = y+92
        for s in wrap(r['card_words'], font(58, 520), w):
            z += 72
            g.text((x, z), s, font=font(58, 520), fill=INK, anchor='ls')
        last = max(last, z)
    y = last+96
    for s in FOOT:
        f = font(48, 500)
        if f.getlength(s) > R-L:
            raise SystemExit('FOOT TOO LONG')
        g.text((L, y), s, font=f, fill=SEC, anchor='ls')
        y += 62
    return im.crop((0, 0, W, y+10))


if __name__ == '__main__':
    im = draw()
    im.save(sys.argv[1], optimize=True)
    for p in sys.argv[2:]:
        n = int(''.join(ch for ch in Path(p).stem if ch.isdigit()))
        im.resize((n, round(im.height*n/W)), Image.Resampling.LANCZOS).save(p, optimize=True)
    print(im.size)
