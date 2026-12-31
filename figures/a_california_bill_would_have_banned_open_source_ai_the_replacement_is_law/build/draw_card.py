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

    text(L, 170, 'A California bill would have banned open-source AI.', 168, 650, ink, True, limit=R-L)
    text(L, 340, 'The replacement is law.', 168, 650, rust, True)
    text(L, 440, 'Open-source AI is AI that anybody can download, change and run at home.', 54, 500, sec, limit=R-L)
    line(482)

    text(L, 578, 'First, the legislature’s own staff called it a ban', 78, 740)
    text(L, 642, 'Assembly Privacy Committee, analysis of bill AB 3211 for April 16, 2024', 48, 520, sec)
    e = page(676, 'assembly_2024.png', ((300, 62, 1634, 113),))
    text(L, e+76, 'Two days later the sentence was out of the bill, and a rule for download sites was in.', 54, 640, limit=R-L)
    y = e+122
    line(y)

    # the chart
    text(L, y+94, 'Then the law came for the small ones', 78, 740)
    text(L, y+158, 'Users a month an AI needs before its maker has to mark what it makes, by the law as signed', 48, 520, sec)
    top, bottom = y+270, y+980
    x0, x1 = L+20, 2560
    a, z = date(2024, 9, 19), date(2027, 1, 31)
    X = lambda d: x0+(d-a).days/(z-a).days*(x1-x0)
    s, t = X(date(2026, 9, 30)), X(date(2027, 1, 1))
    g.rectangle((x0, top, s, bottom), fill='#eadfd6')
    g.line([(x0, top), (s, top), (s, bottom), (x1, bottom)], fill=rust, width=16, joint='curve')
    g.line((x0, bottom+10, x1, bottom+10), fill=ink, width=3)
    text(x0+44, top+150, '1,000,000', 150, 740, rust)
    text(x0+48, top+226, 'users a month', 54, 560, sec)
    text(x0+48, top+380, 'Only the biggest makers', 58, 640)
    text(R, bottom-20, '0', 300, 740, rust, align='r')
    d = X(date(2025, 10, 13))
    for xx, yy in ((d, top+300), (t, top+60)):
        g.line((xx, yy, xx, bottom+10), fill=ink, width=5)
    text(d+22, top+500, 'Oct. 13, 2025', 46, 700)
    text(d+22, top+556, 'The rule for download', 46, 560, sec)
    text(d+22, top+608, 'sites becomes law', 46, 560, sec)
    text(t+20, top+90, 'Jan. 1, 2027', 46, 700)
    text(t+20, top+146, 'Download sites may', 46, 560, sec)
    text(t+20, top+198, 'not “knowingly”', 46, 560, sec)
    text(t+20, top+250, 'offer an AI', 46, 560, sec)
    text(t+20, top+302, 'without the mark', 46, 560, sec)
    for dd, lab, al in ((a, 'Sept. 2024', 'l'), (date(2025, 9, 30), 'Sept. 2025', 'm'), (date(2026, 9, 30), 'Sept. 30, 2026', 'm')):
        text(X(dd), bottom+66, lab, 44, 560, sec, align=al)
    y = bottom+110
    line(y)

    text(L, y+94, 'And the staff wrote down whom that should reach', 78, 740)
    text(L, y+158, 'Senate Privacy Committee, analysis of bill SB 1000 for April 13, 2026', 48, 520, sec)
    e = page(y+192, 'senate_2026.png', ((666, 58, 1690, 116), (0, 117, 1690, 175), (0, 176, 905, 234)))
    text(L, e+84, 'A closed company puts the mark in on its own computers. An open model runs on yours.', 60, 640, limit=R-L)
    y = e+124
    line(y)
    text(L, y+60, 'It covers pictures, video and sound, not text, “to the extent it is technically feasible”. $5,000 a violation, for makers every day. In force since Aug. 2, 2026.', 48, 560, sec, limit=R-L)
    text(L, y+116, 'What “feasible” means for a model that anybody can change, the law doesn’t say.', 48, 560, sec, limit=R-L)
    text(L, y+172, 'Sources   California Legislature: AB 3211 (2024, not passed), SB 942, AB 853, SB 1000, and its staff’s analyses.', 43, 500, muted, limit=R-L)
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
