"""Draws CARD.png and two previews: how many users an AI needed before California's marking law reached it, and two passages of the legislature's own papers."""
import csv, sys
from datetime import date
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, R = 3000, 3700, 86, 2914
paper, ink, sec, muted, rule = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0'
rust, yellow, soft = '#9a3e20', (255, 235, 137), '#efeadf'


def need(ok, what):
    if not ok:
        raise ValueError(what)


@lru_cache(None)
def font(n, w, serif):
    f = ImageFont.truetype(ROOT/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2'), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def draw():
    im = Image.new('RGB', (W, H), paper)
    g = ImageDraw.Draw(im)
    boxes = []
    with (ROOT/'tables/the_steps.tsv').open(encoding='utf8') as f:
        steps = {r['day']: r for r in csv.DictReader(f, delimiter='\t')}

    def text(x, y, s, n, w=550, c=ink, serif=False, align='l', limit=None):
        while True:
            f = font(n, w, serif)
            b = g.textbbox((x, y), s, font=f, anchor=align+'s')
            if not limit or b[2]-b[0] <= limit:
                break
            n -= 1
        need(n >= 40 and b[0] >= 0 and b[1] >= 0 and b[2] <= W and b[3] <= H, 'text bounds '+s+str(n))
        for o in boxes:
            need(b[2] <= o[0] or b[0] >= o[2] or b[3] <= o[1] or b[1] >= o[3], 'overlap '+s)
        boxes.append(b)
        g.text((x, y), s, font=f, anchor=align+'s', fill=c)
        return b

    def line(y):
        g.line((L, y, R, y), fill=ink, width=4)

    def page(y, name, marks):
        """a piece of the saved original page, the marked words on yellow, every letter kept"""
        p = Image.open(ROOT/'pages'/name).convert('L')
        k = (R-L)/p.width
        p = p.resize((R-L, round(p.height*k)), Image.Resampling.LANCZOS)
        c = Image.merge('RGB', (p, p, p))
        for a, b, d, e in marks:
            box = tuple(round(v*k) for v in (a, b, d, e))
            q = c.crop(box)
            t = Image.new('RGB', q.size, yellow)
            c.paste(ImageChops.multiply(q, t), box[:2])
        g.rectangle((L-3, y-3, R+3, y+c.height+3), outline=rule, width=3)
        im.paste(c, (L, y))
        boxes.append((L, y, R, y+c.height))
        return y+c.height

    text(L, 170, 'California can sue you for $5,000 a day', 168, 650, ink, True, limit=R-L)
    text(L, 340, 'if the AI you built doesn’t mark its pictures.', 168, 650, rust, True, limit=R-L)
    text(L, 440, 'If you build an AI that makes pictures and share it online, it has to hide a mark in them that names the AI and you.', 54, 500, sec, limit=R-L)
    y = 482
    line(y)

    # the chart
    text(L, y+94, 'The law was for giants. Now it’s for anybody who builds an AI.', 78, 740, limit=R-L)
    text(L, y+158, 'Users a month an AI needs before its maker has to put the mark in, by the law as signed', 48, 520, sec)
    top, bottom = y+230, y+940
    x0, x1 = L+20, 2560
    a, z = date(2024, 9, 19), date(2027, 1, 31)
    X = lambda d: x0+(d-a).days/(z-a).days*(x1-x0)
    s, t = X(date(2026, 9, 30)), X(date(2027, 1, 1))
    g.rectangle((x0, top, s, bottom), fill='#eadfd6')
    g.line([(x0, top), (s, top), (s, bottom), (x1, bottom)], fill=rust, width=16, joint='curve')
    g.line((x0, bottom+10, x1, bottom+10), fill=ink, width=3)
    text(x0+44, top+190, '1,000,000', 190, 740, rust)
    text(x0+48, top+276, 'users a month', 60, 560, sec)
    text(x0+48, top+560, 'Only the biggest AI makers', 62, 640)
    text(R, bottom-20, '0', 300, 740, rust, align='r')
    g.line((t, top+60, t, bottom+10), fill=ink, width=5)
    text(t+20, top+90, 'Jan. 1, 2027', 46, 700)
    text(t+20, top+146, 'Websites may not', 46, 560, sec)
    text(t+20, top+198, '“knowingly” offer', 46, 560, sec)
    text(t+20, top+250, 'an AI that doesn’t', 46, 560, sec)
    text(t+20, top+302, 'put the mark in', 46, 560, sec)
    for dd, lab, al in ((a, 'Sept. 2024', 'l'), (date(2025, 9, 30), 'Sept. 2025', 'm'), (date(2026, 9, 30), 'Sept. 30, 2026', 'm')):
        text(X(dd), bottom+66, lab, 44, 560, sec, align=al)
    y = bottom+110
    line(y)

    text(L, y+94, 'Why? The Senate’s own staff named open source', 78, 740)
    text(L, y+158, 'Senate Privacy Committee, analysis of bill SB 1000 for April 13, 2026', 48, 520, sec)
    e = page(y+192, 'senate_2026.png', ((666, 58, 1690, 116), (0, 117, 1690, 175), (0, 176, 905, 234)))
    text(L, e+80, 'A closed AI runs on the company’s computers. Open-source AI runs on yours, and you can change it.', 60, 640, limit=R-L)
    y = e+122
    line(y)

    text(L, y+94, 'In 2024 a harder bill on the same mark was called a ban', 78, 740, limit=R-L)
    text(L, y+158, 'Assembly Privacy Committee, analysis of bill AB 3211 for April 16, 2024. The bill never became law.', 48, 520, sec, limit=R-L)
    e = page(y+192, 'assembly_2024.png', ((300, 62, 1634, 113),))
    y = e+46
    line(y)
    text(L, y+60, 'The law covers pictures, video and sound, not text, “to the extent it is technically feasible”. $5,000 a violation, and for makers each day is one.', 48, 560, sec, limit=R-L)
    text(L, y+116, 'What “feasible” means for an AI that anybody can change, the law doesn’t say.', 48, 560, sec, limit=R-L)
    text(L, y+172, 'Sources   California Legislature: SB 942, AB 853, SB 1000, AB 3211 (2024, not passed), and its staff’s analyses.', 43, 500, muted, limit=R-L)
    end = y+206
    need(end <= H, 'too high '+str(end))
    print('end', end) if '--write' in sys.argv else None
    need('January 1, 2027' in steps['2027-01-01']['words'] and '1,000,000' in steps['2024-09-19']['words'] and '1,000,000' not in steps['2026-09-30']['words'], 'the steps')
    return im.crop((0, 0, W, end))


def pictures():
    im = draw()
    yield 'CARD.png', im
    for w in (390, 1000):
        yield f'preview{w}.png', im.resize((w, round(im.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__':
    if '--write' in sys.argv:
        for name, im in pictures():
            im.save(ROOT/name, optimize=True)
    else:
        for name, im in pictures():
            print(name, im.size)
