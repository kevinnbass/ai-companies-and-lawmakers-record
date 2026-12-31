"""draw_card.py OUT : draws CARD.png with preview1000.png and preview390.png from build/crops and build/fonts. No network."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
HERE = Path(__file__).resolve().parent
W, L, R = 3000, 110, 2890
PAPER, INK, SEC, RULE, RUST = '#faf9f5', '#141413', '#4a4843', '#cfc9bb', '#9a3e20'
TITLE = [[('Four AI laws: what Washington', INK)], [('lawfully does ', INK), ('isn’t a “catastrophic risk”', RUST)]]
SUB = 'The four state laws on catastrophes from the strongest AI, in their own words'
LAWS = [('california', 'California', 'SB 53, signed September 29, 2025'), ('new_york', 'New York', 'S 8828, signed March 27, 2026'),
        ('connecticut', 'Connecticut', 'SB 5, signed May 27, 2026'), ('illinois', 'Illinois', 'SB 315, signed July 6, 2026')]
FOOT = ['A catastrophe in all four: more than 50 people dead or badly hurt, or over $1 billion in damage.',
        'The first cut of each pair opens the list of what doesn’t count, the second is from that list. The yellow is ours. California’s text is cut from the CalCompute Research Library. The Supreme Court says that states can’t regulate the federal government directly.']


def font(n, w, serif=False):
    f = ImageFont.truetype(str(HERE/'fonts'/('newsreader.woff2' if serif else 'inter.woff2')), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def wrap(s, f, width):
    rows = ['']
    for w in s.split():
        t = (rows[-1]+' '+w).strip()
        if f.getlength(t) > width:
            rows.append(w)
        else:
            rows[-1] = t
    return rows


def draw():
    im = Image.new('RGB', (W, 4200), PAPER)
    g = ImageDraw.Draw(im)
    n = 200
    while max(sum(font(n, 650, True).getlength(s) for s, _ in r) for r in TITLE) > R-L:
        n -= 2
    f, y = font(n, 650, True), 60
    for r in TITLE:
        y += round(n*1.04)
        x = L
        for s, c in r:
            g.text((x, y), s, font=f, fill=c, anchor='ls')
            x += f.getlength(s)
    y += 118
    g.text((L, y), SUB, font=font(68, 520), fill=SEC, anchor='ls')
    y += 66
    for key, state, law in LAWS:
        a, b = (Image.open(HERE/'crops'/f'{key}_{p}.png') for p in 'ab')
        wa, wb = 1980, 2560
        a = a.resize((wa, round(a.height*wa/a.width)), Image.Resampling.LANCZOS)
        b = b.resize((wb, round(b.height*wb/b.width)), Image.Resampling.LANCZOS)
        h = 40+a.height+34+b.height+40
        y += 74
        fs = font(84, 680)
        g.text((L, y), state, font=fs, fill=INK, anchor='ls')
        g.text((L+fs.getlength(state)+36, y), law, font=font(58, 500), fill=SEC, anchor='ls')
        y += 30
        g.rectangle((L, y, R, y+h), fill='white', outline=RULE, width=4)
        im.paste(a, (L+60, y+40))
        im.paste(b, (L+60, y+40+a.height+34))
        y += h+34
    y += 24
    for i, s in enumerate(FOOT):
        f = font(60, 620) if i == 0 else font(50, 500)
        for r in wrap(s, f, R-L):
            y += 80 if i == 0 else 66
            g.text((L, y), r, font=f, fill=INK if i == 0 else SEC, anchor='ls')
    return im.crop((0, 0, W, y+74))


if __name__ == '__main__':
    out = Path(sys.argv[1])
    im = draw()
    im.save(out/'CARD.png')
    for w in (1000, 390):
        im.resize((w, round(im.height*w/W)), Image.Resampling.LANCZOS).save(out/f'preview{w}.png')
    print('ok', im.size, round(im.height/W, 3))
