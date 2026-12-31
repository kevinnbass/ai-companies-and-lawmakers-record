"""python3 -IB build/draw_card.py : draws CARD.png, preview1000.png and preview390.png out of build/crops and build/fonts."""
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT, C = HERE.parent, HERE/'crops'
W, L, R = 3000, 110, 2890
PAPER, INK, SEC, RULE, RUST, YELLOW = '#faf9f5', '#141413', '#4a4843', '#cfc9bb', '#9a3e20', '#ffe27a'
TITLE = (('8 members of the new Congress', INK), ('are married to a tech paycheck', RUST))
# crop, member, party and state, note at the right
ROWS = (('riley', 'Josh Riley', 'Democrat, New York', ''),
        ('pappas', 'Chris Pappas', 'Democrat, New Hampshire', ''),
        ('menefee', 'Christian Menefee', 'Democrat, Texas', 'in 2024:'),
        ('powell', 'Denise Powell', 'Democrat, Nebraska', ''),
        ('gaines', 'Houston Gaines', 'Republican, Georgia', 'data centers'),
        ('obernolte', 'Jay Obernolte', 'Republican, California', 'the member\u2019s own company'),
        ('koh', 'Dan Koh', 'Democrat, Massachusetts', 'AI training data'),
        ('menendez', 'Robert Menendez', 'Democrat, New Jersey', 'shopping platform'))
FOOT = ('It\u2019s legal, and they reported it themselves. At least 8: Senate forms only in part.',
        'Rule: newest form of 2025 or 2026 lists a spouse\u2019s salary from a tech company.',
        'Cut from forms at the House Clerk, disclosures-clerk.house.gov. Amount: form of 2025.')


@lru_cache(None)
def font(n, w, serif=False):
    f = ImageFont.truetype(str(HERE/'fonts'/('newsreader.woff2' if serif else 'inter.woff2')), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def crop(name, k):
    """A row of the form. The grey of every second line of the form becomes white."""
    im = Image.open(C/(name+'.png')).convert('L').point(lambda v: 255 if v > 235 else v)
    return im.resize((round(im.width*k), round(im.height*k)), Image.Resampling.LANCZOS).convert('RGB')


def draw():
    im = Image.new('RGB', (W, 4200), PAPER)
    d = ImageDraw.Draw(im)
    y = 60
    f = font(next(n for n in range(230, 100, -1) if max(font(n, 650, True).getlength(s) for s, c in TITLE) <= R-L), 650, True)
    for s, c in TITLE:
        y += 190
        d.text((L, y), s, font=f, fill=c, anchor='ls')
        assert f.getlength(s) <= R-L, s
    y += 80
    top, k, S, E = y, 1.2, L+50, R-50
    step = 316
    d.rectangle((L, top, R, top+step*len(ROWS)+14), fill='white', outline=RULE, width=4)
    for i, (key, name, who, note) in enumerate(ROWS):
        y = top+14+i*step
        if i:
            d.line((S, y-7, E, y-7), fill=RULE, width=4)
        base = y+100
        d.text((S, base), name, font=font(82, 700), fill=INK, anchor='ls')
        x = S+font(82, 700).getlength(name+'  ')
        d.text((x, base), who, font=font(74, 480), fill=SEC, anchor='ls')
        x += font(74, 480).getlength(who)
        a, b = crop(key+'_co', k), crop(key+'_ty', k)
        cy = y+134
        im.paste(a, (S-20, cy))
        im.paste(b, (1800, cy))
        assert S-20+a.width < 1800 and 1800+b.width < E+20, key
        if key == 'menefee':
            m = crop('menefee_am', 1.12)
            m = m.crop((0, 14, m.width, m.height-14))
            m = ImageChops.multiply(m, Image.new('RGB', m.size, YELLOW))
            im.paste(m, (E-m.width, y+8))
            d.text((E-m.width-24, base), note, font=font(74, 480), fill=SEC, anchor='rs')
            assert E-m.width-24-font(74, 480).getlength(note) > x+30
        elif note:
            d.text((E, base), note, font=font(74, 600), fill=RUST, anchor='rs')
            assert E-font(74, 600).getlength(note) > x+30, (key, note)
    y = top+step*len(ROWS)+14+30
    for s in FOOT:
        y += 84
        d.text((L, y), s, font=font(68, 500), fill=SEC, anchor='ls')
        assert font(68, 500).getlength(s) <= R-L, (s, font(68, 500).getlength(s))
    return im.crop((0, 0, W, y+64))


def pictures():
    im = draw()
    yield 'CARD.png', im
    for w in (1000, 390):
        yield f'preview{w}.png', im.resize((w, round(im.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__':
    for name, im in pictures():
        im.save(ROOT/name, optimize=True)
        print(name, im.size)
