"""python3 -IB build/draw_card.py : draws CARD.png, preview1000.png and preview390.png out of build/crops and build/fonts."""
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT, C = HERE.parent, HERE/'crops'
W, L, R = 3000, 110, 2890
PAPER, INK, SEC, RULE, RUST, YELLOW = '#faf9f5', '#141413', '#4a4843', '#cfc9bb', '#9a3e20', '#ffe27a'
TITLE = (('Schumer asked about conflicts', INK), ('around OpenAI.', INK), ('He left out his daughter\u2019s job.', RUST))
NUMBER = ('0 of 40', 'statements by him and his office on AI, chips or', 'data centers mention her job, Sept. to Dec. 2026.')
FOOT = ('No Senate rule made him tell. The letter is hard on OpenAI: it calls the company \u201cthe perpetrator\u201d of an intrusion.',
        'Letter: the senators\u2019 own print, lines rebroken, cuts marked [\u2026]. The yellow is ours. Profile: LinkedIn, undated.')


@lru_cache(None)
def font(n, w, serif=False):
    f = ImageFont.truetype(str(HERE/'fonts'/('newsreader.woff2' if serif else 'inter.woff2')), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def crop(name, k=1.0):
    im = Image.open(C/(name+'.png')).convert('RGB')
    return im.resize((round(im.width*k), round(im.height*k)), Image.Resampling.LANCZOS)


def draw():
    im = Image.new('RGB', (W, 4000), PAPER)
    d = ImageDraw.Draw(im)
    y = 70
    f = font(196, 650, True)
    a = f.getlength(TITLE[0][0]+' ')
    d.text((L, y+170), TITLE[0][0]+' '+TITLE[1][0] if a+f.getlength(TITLE[1][0]) < R-L else TITLE[0][0], font=f, fill=INK, anchor='ls')
    y += 170
    if a+f.getlength(TITLE[1][0]) >= R-L:
        y += 204
        d.text((L, y), TITLE[1][0], font=f, fill=INK, anchor='ls')
    y += 204
    d.text((L, y), TITLE[2][0], font=f, fill=RUST, anchor='ls')
    y += 96
    # the letter
    top, k = y, 1.22
    S = L+110
    sheet = []
    y += 54
    h = crop('letterhead', 0.58)
    sheet.append((h, ((L+R-h.width)//2, y)))
    y += h.height+48
    h = crop('date', 1.0)
    sheet.append((h, ((L+R-h.width)//2, y)))
    y += h.height+60
    dots, gap = font(150, 420, True), 46
    for row in (('line1',), ('line2a', 'line2b'), ('line3a', None, 'line3b'), ('line4', None)):
        x = S
        for n in row:
            if n is None:
                sheet.append(('dots', (x, y)))
                x += dots.getlength('[\u2026]')+gap
                continue
            h = crop(n, k)
            if n == 'line4':
                h = ImageChops.multiply(h, Image.new('RGB', h.size, YELLOW))
            sheet.append((h, (round(x), y)))
            x += h.width+gap
        y += 216
    y += 44
    h = crop('name', 0.74)
    sheet.append((h, (R-110-h.width, y)))
    sheet.append(('who', (S, y+h.height)))
    y += h.height+56
    d.rectangle((L, top, R, y), fill='white', outline=RULE, width=4)
    for h, at in sheet:
        if h == 'dots':
            d.text((at[0], at[1]+181), '[\u2026]', font=dots, fill=SEC, anchor='ls')
        elif h == 'who':
            d.text((at[0], at[1]-88), 'Signed by Schumer', font=font(68, 520), fill=SEC, anchor='ls')
            d.text((at[0], at[1]-6), 'and three other Democrats', font=font(68, 520), fill=SEC, anchor='ls')
        else:
            box = (at[0], at[1], at[0]+h.width, at[1]+h.height)
            im.paste(ImageChops.darker(im.crop(box), h), at)
    # the profile
    y += 60
    top = y
    ph = crop('photo', 1.6)
    mask = Image.new('L', (ph.width*4, ph.height*4), 0)
    ImageDraw.Draw(mask).ellipse((40, 40, ph.width*4-40, ph.height*4-40), fill=255)
    bottom = top+ph.height+60
    d.rectangle((L, top, R, bottom), fill='white', outline=RULE, width=4)
    im.paste(ph, (L+50, top+30), mask.resize(ph.size, Image.Resampling.LANCZOS))
    x = L+50+ph.width+60
    n, t = crop('profile_name', 2.55), crop('profile_title', 2.55)
    room = bottom-top
    y = top+(room-n.height-t.height-40)//2
    im.paste(n, (x, y))
    im.paste(t, (x, y+n.height+40))
    y = bottom+40
    # the number
    f = font(330, 650, True)
    d.text((L, y+240), NUMBER[0], font=f, fill=RUST, anchor='ls')
    x = L+f.getlength(NUMBER[0])+60
    d.text((x, y+128), NUMBER[1], font=font(66, 560), fill=INK, anchor='ls')
    d.text((x, y+218), NUMBER[2], font=font(66, 560), fill=INK, anchor='ls')
    assert max(font(66, 560).getlength(s) for s in NUMBER[1:]) < R-x
    y += 280
    for s in FOOT:
        y += 66
        d.text((L, y), s, font=font(49, 500), fill=SEC, anchor='ls')
        assert font(49, 500).getlength(s) < R-L, s
    return im.crop((0, 0, W, y+66))


def pictures():
    im = draw()
    yield 'CARD.png', im
    for w in (1000, 390):
        yield f'preview{w}.png', im.resize((w, round(im.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__':
    for name, im in pictures():
        im.save(ROOT/name, optimize=True)
        print(name, im.size)
