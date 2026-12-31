"""Draws CARD.png and two previews: the longest wait for each kind of release (tables/the_clock.tsv) and the draft's own print (build/crops). Needs Pillow: python3 -B build/draw_card.py --write"""
import csv
import json
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, L, R = 3000, 110, 2890
PAPER, INK, SEC, RULE, RUST, YELLOW, GRAY = '#faf9f5', '#141413', '#4a4843', '#cfc9bb', '#9a3e20', '#ffe27a', '#8d877a'
DAY = 34                                          # pixels a day, one scale for both lines
X0 = L+14


@lru_cache(None)
def font(n, w, serif=False):
    f = ImageFont.truetype(str(ROOT/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2')), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def draw():
    im = Image.new('RGB', (W, 3600), PAPER)
    g = ImageDraw.Draw(im)

    def text(x, y, s, n, w=500, c=INK, serif=False, anchor='ls'):
        f = font(n, w, serif)
        b = g.textbbox((x, y), s, font=f, anchor=anchor)
        if n < 48 or b[0] < L-12 or b[2] > R+12:
            raise ValueError(f'out of the card: {s} {b}')
        g.text((x, y), s, font=f, fill=c, anchor=anchor)

    text(L, 240, 'AI you can download could', 208, 650, serif=True)
    a = 'have to '
    text(L, 456, a, 208, 650, serif=True)
    text(L+g.textlength(a, font=font(208, 650, True)), 456, 'wait 15 days longer.', 208, 650, RUST, True)
    text(L, 580, 'Longest wait before release under section 301 of the SAFE AI Act, a discussion draft', 66, 520, SEC)

    with (ROOT/'tables/the_clock.tsv').open(encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f, delimiter='\t'))
    y = 760
    for r in rows:
        first, one, two = [int(r[k]) for k in ('first_period_days', 'first_extension_days', 'second_extension_days')]
        c = RUST if two else INK
        text(L, y, r['card_label'], 88, 650, c)
        mid = y+110
        x30, x45, x60 = [X0+DAY*d for d in (first, first+one, first+one+two)]
        g.rectangle((X0, mid-15, x45, mid+15), fill=INK)
        if two:
            g.rectangle((x45, mid-15, x60, mid+15), fill=RUST)
        for x in [X0, x30, x45]+([x60] if two else []):
            g.rectangle((x-7, mid-48, x+7, mid+48), fill=RUST if two and x == x60 else INK)
        text(x30, mid+128, f'{first}', 84, 560, SEC, anchor='ms')
        if two:
            text(x45, mid+128, f'{first+one}', 84, 560, SEC, anchor='ms')
        text((x60 if two else x45)+44, mid+58, f'{first+one+two} days', 176, 650, c, True)
        if not two:
            text(X0-14, mid+128, 'Notice to the government', 56, 500, SEC)
        y += 400
    y -= 20
    text(L, y, 'What can get the second extension, in the draft\'s own print:'.replace("'", '\u2019'), 66, 620)
    clip = Image.open(ROOT/'build/crops/clause.png').convert('RGB')
    for b in json.loads((ROOT/'build/crops/yellow.json').read_text()):
        part = clip.crop(tuple(b))
        clip.paste(ImageChops.multiply(part, Image.new('RGB', part.size, YELLOW)), tuple(b))
    k = (R-L-90)/clip.width
    clip = clip.resize((round(clip.width*k), round(clip.height*k)), Image.Resampling.LANCZOS)
    top = y+44
    g.rectangle((L, top, R, top+clip.height+80), fill='white', outline=RULE, width=4)
    im.paste(clip, (L+45, top+40))
    y = top+clip.height+80+94
    for s in ('Not a law. Each extension needs written cause, and both kinds of AI could come out on the same day.',
              'The first 30 days hold until a rule sets another period. Other sections could stop either kind for longer.',
              'Model weights: the files that you download. SAFE AI Act, Dec. 2, 2026, pages 46 and 47. The yellow is ours.'):
        text(L, y, s, 50, 500, SEC)
        y += 68
    return im.crop((0, 0, W, y+20))


def pictures():
    c = draw()
    return [('CARD.png', c)]+[(f'preview{w}.png', c.resize((w, round(c.height*w/W)), Image.Resampling.LANCZOS)) for w in (1000, 390)]


if __name__ == '__main__' and '--write' in sys.argv:
    for name, im in pictures():
        im.save(ROOT/name)
        print(name, im.size)
