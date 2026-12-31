"""draw_card.py OUT.png : the card. The cut is the essay's own page; the line is a real scale of days, read from tables/the_steps.tsv."""
import csv, sys
from datetime import date
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont
B = Path(__file__).resolve().parent
W, L, R = 3000, 110, 2890
PAPER, INK, SEC, RULE, RUST, YELLOW, GRAY = '#faf9f5', '#141413', '#4a4843', '#cfc9bb', '#9a3e20', '#ffe27a', '#c4beb0'
X0, X1 = 150, 2290                                            # Sept. 12 and Dec. 15
YEL = [(676, 128, 2184, 248), (32, 250, 696, 370)]            # "calls on ... frontier" and "companies to match" on the cut


def font(n, w, serif=False):
    f = ImageFont.truetype(str(B/'fonts'/('newsreader.woff2' if serif else 'inter.woff2')), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def draw():
    with (B.parent/'tables'/'the_steps.tsv').open(encoding='utf-8', newline='') as f:
        S = {r['card']: r for r in csv.DictReader(f, delimiter='\t') if r['card']}
    day = lambda k: date.fromisoformat(S[k]['day'])
    first, last = day('promise'), day('law_2027')
    x = lambda d: X0+(X1-X0)*(d-first).days/(last-first).days
    big = lambda k: day(k).strftime('%b. ').replace('Sep.', 'Sept.')+str(day(k).day)
    im = Image.new('RGB', (W, 2560), PAPER)
    g = ImageDraw.Draw(im)
    t = lambda p, s, f, c=INK, a='ls': g.text(p, s, font=f, fill=c, anchor=a)
    T = font(166, 650, True)
    t((L, 230), 'Anthropic let checkers in', T)
    t((L, 410), 'and wants ', T)
    t((L+g.textlength('and wants ', font=T), 410), 'a law making others do it', T, RUST)
    t((L, 530), 'From the essay by its CEO, Dario Amodei, September 12, 2026', font(66, 520), SEC)
    c = Image.open(B/'crops'/'essay_2026_09_12.png').convert('RGB')
    for b in YEL:
        p = c.crop(b)
        c.paste(ImageChops.multiply(p, Image.new('RGB', p.size, YELLOW)), b)
    k = (R-L-80)/c.width
    c = c.resize((round(c.width*k), round(c.height*k)), Image.Resampling.LANCZOS)
    y = 610
    g.rectangle((L, y, R, y+c.height+80), fill='#f5f3ee', outline=RULE, width=4)
    im.paste(c, (L+40, y+40))
    y += c.height+80
    D, C = font(150, 650, True), font(62, 540)
    # what it did
    a, b = x(day('in')), x(day('out'))
    y += 250
    t((a, y), big('in'), D)
    t((a+g.textlength(big('in'), font=D)+40, y), 'The checkers move in, with badges and desks', C)
    g.rectangle((a, y+50, b, y+150), fill=GRAY)
    t((a+36, y+100), 'Checkers from METR inside Anthropic, to '+big('out'), font(58, 600), INK, 'lm')
    # what it wants
    ax = y+250
    g.rectangle((X0, ax-6, x(last), ax+6), fill=RUST)
    for k in ('promise', 'required', 'law_2027'):
        g.ellipse((x(day(k))-34, ax-34, x(day(k))+34, ax+34), fill=RUST)
    yd = ax+190
    t((L, yd), big('promise'), D, RUST)
    for i, s in enumerate(('Promises checkers and asks', 'for a law, in one sentence')):
        t((L, yd+90+i*78), s, C)
    xr = x(day('required'))+50
    t((xr, yd), big('required'), D, RUST, 'rs')
    for i, s in enumerate(('All such companies', '"should be required"')):
        t((xr, yd+90+i*78), s.replace('"s', '\u201cs').replace('"', '\u201d'), C, INK, 'rs')
    xl = x(last)-34
    t((xl, yd), big('law_2027'), D, RUST)
    for i, s in enumerate(('Asks lawmakers', 'for it \u201cin 2027\u201d')):
        t((xl, yd+90+i*78), s, C)
    y = yd+90+78+150
    F = font(50, 500)
    for s in ('OpenAI had let two outside testers in for three weeks before that, July 21 to August 11, 2026.',
              'Such a law would bind Anthropic, too. All days are in 2026. The yellow is ours.',
              'Sources: Dario Amodei, two essays; METR, reports of October 22 and December 22; Anthropic, December 15.'):
        t((L, y), s, F, SEC)
        y += 68
    return im.crop((0, 0, W, y+10))


if __name__ == '__main__':
    draw().save(sys.argv[1])
