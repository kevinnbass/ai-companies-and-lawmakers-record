"""draw_card.py OUT.png [OUT_390.png] : draws the card from tables/card.tsv and build/crops. The same files always give the same picture."""
import csv, sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont
H = Path(__file__).resolve().parent
W, L, R = 3000, 110, 2890
PAPER, INK, SEC, RULE, RUST, YELLOW = '#faf9f5', '#141413', '#4a4843', '#cfc9bb', '#9a3e20', '#ffe27a'
TITLE = [('Of 253 AI rules harder on open models, ', INK), ('16 are law', RUST)]
SUB = 'Open models are AI you can download and run yourself. Counted December 31, 2026.'
LABEL = 'FRONTIER Act 2.0, a House draft, not law, section 15(d)(3), page 120'
FOOT = ['The other 134 are old texts, codes, company rules and advice. A rule here is one duty in one text.',
        '+ Not among the 253. The yellow is ours. Source: the texts themselves, listed on the page of this card.']


@lru_cache(None)
def font(n, w, serif=False):
    f = ImageFont.truetype(str(H/'fonts'/('newsreader.woff2' if serif else 'inter.woff2')), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def draw():
    rows = list(csv.DictReader(open(H.parent/'tables'/'card.tsv', encoding='utf8'), delimiter='\t'))
    im = Image.new('RGB', (W, 3400), PAPER)
    g = ImageDraw.Draw(im)
    y, f, x = 250, font(200, 650, True), L
    for part, c in TITLE:
        for w in part.split():
            n = f.getlength(w)
            if x+n > R:
                x, y = L, y+206
            g.text((x, y), w, font=f, fill=c, anchor='ls')
            x += n+f.getlength(' ')
    y += 110
    g.text((L, y), SUB, font=font(66, 520), fill=SEC, anchor='ls')
    y += 80
    top, cw, gap = y, (R-L-3*50)/4, 50
    low = top
    for i, r in enumerate(rows):
        x = round(L+i*(cw+gap))
        c = RUST if i < 2 else INK
        g.line((x, top, x+cw, top), fill=c, width=10)
        for k, s in enumerate(r['column'].split('|')):
            g.text((x, top+88+k*68), s, font=font(60, 700), fill=c, anchor='ls')
        g.text((x-8, top+470), r['count'], font=font(400, 650, True), fill=c, anchor='ls')
        z = top+590
        for n in r['names'].split('|'):
            f = font(54, 560)
            if f.getlength(n) > cw+30:
                raise SystemExit('A NAME IS TOO LONG: '+n)
            g.text((x, z), n, font=f, fill=INK, anchor='ls')
            z += 76
        low = max(low, z)
    y = low+70
    g.text((L, y), LABEL, font=font(66, 620), fill=INK, anchor='ls')
    y += 40
    crop = Image.open(H/'crops'/'frontier_2_0_p120.png').convert('RGB')
    for b in csv.reader(open(H/'crops'/'yellow.tsv'), delimiter='\t'):
        b = tuple(map(int, b))
        part = crop.crop(b)
        crop.paste(ImageChops.multiply(part, Image.new('RGB', part.size, YELLOW)), b)
    k = 2300/crop.width
    crop = crop.resize((2300, round(crop.height*k)), Image.Resampling.LANCZOS)
    g.rectangle((L, y, R, y+crop.height+60), fill='white', outline=RULE, width=4)
    im.paste(crop, (L+(R-L-2300)//2, y+30))
    y += crop.height+60+80
    for s in FOOT:
        f = font(50, 500)
        if f.getlength(s) > R-L:
            raise SystemExit('FOOT TOO LONG')
        g.text((L, y), s, font=f, fill=SEC, anchor='ls')
        y += 66
    return im.crop((0, 0, W, y+20))


if __name__ == '__main__':
    im = draw()
    im.save(sys.argv[1])
    if len(sys.argv) > 2:
        im.resize((390, round(im.height*390/W)), Image.Resampling.LANCZOS).save(sys.argv[2])
        im.resize((1000, round(im.height*1000/W)), Image.Resampling.LANCZOS).save(sys.argv[2].replace('390', '1000'))
    print(im.size)
