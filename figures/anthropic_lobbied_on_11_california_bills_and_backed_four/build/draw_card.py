"""Draws CARD.png and two previews: 11 bills, 4 with Anthropic's printed support, 1 with duties on makers of AI, and Anthropic's own words on that one."""
import csv, sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, L, R = 3000, 130, 2870
paper, ink, sec, rule = '#faf9f5', '#141413', '#4a4843', '#a39c8d'
gray, navy, rust, yellow = '#a39c8d', '#3d4a60', '#9a3e20', '#ffe27a'
TITLE = ('Anthropic lobbied on 11 bills.', 'It backed one that binds AI companies.')
WORDS = 'These requirements would formalize practices that Anthropic and many other frontier AI companies already follow.'
AFTER = 'Now all covered models will be legally held to this standard.'
MARK = 'practices that Anthropic and many other frontier AI companies already follow.'


def table(n):
    with (ROOT/'tables'/(n+'.tsv')).open(encoding='utf8') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def counts():
    b = table('the_11_bills')
    s = [r for r in b if r['what_the_legislatures_reports_print_of_anthropic'] == 'support']
    return len(b), len(s), len([r for r in s if r['duty_on_a_maker_of_ai'].startswith('Yes')])


@lru_cache(None)
def font(n, w, serif):
    f = ImageFont.truetype(ROOT/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2'), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def draw():
    im = Image.new('RGB', (W, 3600), paper)
    g = ImageDraw.Draw(im)

    def text(x, y, s, n, w=550, c=ink, serif=False):
        b = g.textbbox((x, y), s, font=font(n, w, serif), anchor='ls')
        if n < 44 or b[0] < 0 or b[2] > R+20:
            raise ValueError('text bounds '+s+str(b))
        g.text((x, y), s, font=font(n, w, serif), anchor='ls', fill=c)
        return b[2]
    y = 230
    text(L, y, TITLE[0], 150, 680, ink, True)
    text(L, y+168, TITLE[1], 150, 680, rust, True)
    y += 288
    text(L, y, 'California, July 2024 to September 2026', 60, 500, sec)
    n = counts()
    unit = 2300/n[0]
    y += 108
    for k, (v, s, c) in enumerate(((n[0], 'Bills on Anthropic’s lobbying reports', gray), (n[1], 'With its support printed by the state legislature', navy), (n[2], 'And with duties for the companies that make AI', rust))):
        text(L, y+44, s, 58, 640)
        g.rectangle((L, y+72, L+round(unit*v), y+182), fill=c)
        text(L+round(unit*v)+48, y+182, str(v), 150, 680, c if k else ink, True)
        y += 252
    y += 84
    text(L, y, 'What Anthropic wrote about the duties in that one', 66, 700)
    y += 48
    # the passage
    size, lead, pad = 142, 192, 74
    f = font(size, 480, True)
    full = '“'+WORDS+' ... '+AFTER+'”'
    a = full.index(MARK)
    z = a+len(MARK)
    lines, cur, at = [[]], 0, 0
    for w in full.split(' '):
        i = full.index(w, at)
        at = i+len(w)
        q = g.textlength(w, font=f)
        if cur and cur+q > R-L-2*pad:
            lines.append([])
            cur = 0
        lines[-1].append((w, cur, q, a <= i < z))
        cur += q+g.textlength(' ', font=f)
    h = pad*2+lead*len(lines)-24
    g.rectangle((L, y, R, y+h), fill='#ffffff', outline=rule, width=5)
    for k, l in enumerate(lines):
        yy = y+pad+128+k*lead
        for j, (w, x, q, m) in enumerate(l):
            if m:
                e = l[j+1][1] if j+1 < len(l) and l[j+1][3] else x+q+8
                g.rectangle((L+pad+x-8, yy-124, L+pad+e, yy+42), fill=yellow)
        for w, x, q, m in l:
            g.text((L+pad+x, yy), w, font=f, anchor='ls', fill=ink)
    y += h+82
    text(L, y, 'Letter for SB 53, California’s AI safety law, in the Assembly’s report of Sept. 11, 2025, page 4', 52, 640, ink)
    y += 104
    for s in ('SB 53 has real duties: a public safety plan, reports of critical safety incidents, fines up to $1 million.',
              'On the other seven bills the state prints no position of Anthropic’s. That isn’t opposition.',
              'Sources: California Secretary of State; California Legislature. The quotation is set in our type.'):
        text(L, y, s, 48, 480, sec)
        y += 70
    return im.crop((0, 0, W, y+40))


def pictures():
    im = draw()
    yield 'CARD.png', im
    for w in (390, 1000):
        yield f'preview{w}.png', im.resize((w, round(im.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__':
    if '--write' in sys.argv:
        for n, i in pictures():
            i.save(ROOT/n)
            print(n, i.size)
