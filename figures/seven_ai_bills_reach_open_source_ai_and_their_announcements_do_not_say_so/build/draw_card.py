"""Draws CARD.png and two previews from tables/the_eight_bills.tsv: the words that were read for each bill, and how often they mention open-source AI. Needs Pillow: python3 -B build/draw_card.py --write"""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, R = 3000, 3600, 130, 2870
paper, ink, sec, muted, line = '#faf9f5', '#141413', '#4a4843', '#77736a', '#dcd6c8'
rust, sand, slate, yellow = '#b3311a', '#c9c1b0', '#3d4b60', '#ffe27a'


@lru_cache(None)
def font(n, w, serif=False):
    f = ImageFont.truetype(ROOT/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2'), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def draw():
    with (ROOT/'tables/the_eight_bills.tsv').open(encoding='utf-8', newline='') as f:
        bills = list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
    quiet = [b for b in bills if b['mentions'] == '0']
    if len(bills) != 8 or len(quiet) != 7:
        raise ValueError('the title says seven')
    im = Image.new('RGB', (W, H), paper)
    g = ImageDraw.Draw(im)

    def text(x, y, s, n, w=450, c=ink, serif=False, a='ls', to=R):
        f = font(n, w, serif)
        b = g.textbbox((x, y), s, font=f, anchor=a)
        if n < 44 or b[0] < L-10 or b[2] > to+10 or b[3] > H-40:
            raise ValueError('out of the card: '+s+str(b))
        g.text((x, y), s, font=f, fill=c, anchor=a)
        return b[2]

    text(L, 260, 'Seven AI bills touch open-source AI.', 164, 640, ink, True)
    text(L, 446, 'Their announcements don’t say so.', 164, 640, rust, True)

    x0, x1 = 1270, 2280
    text(L, 610, 'Words in the announcements and summaries that we read', 58, 480, sec)
    text(R, 610, 'Mentions of', 58, 640, ink, a='rs')
    text(R, 676, 'open-source AI', 58, 640, ink, a='rs')
    g.line((L, 712, R, 712), fill=ink, width=5)
    order = sorted(quiet, key=lambda b: -int(b['words']))+[b for b in bills if b['mentions'] != '0']
    most = max(int(b['words']) for b in bills)
    y, step = 760, 170
    names = {'Independent Artificial Intelligence Examiner Act': 'Independent AI Examiner Act'}
    for b in order:
        talks = b['mentions'] != '0'
        if talks:
            g.line((L, y-4, R, y-4), fill=line, width=4)
            y += 28
        c = slate if talks else ink
        text(L, y+62, names.get(b['short_title'], b['short_title']), 62, 600, c, to=x0-20)
        text(L, y+122, b['bill'], 46, 420, muted)
        far = x0+round((x1-x0)*int(b['words'])/most)
        g.rectangle((x0, y+14, far, y+120), fill=slate if talks else sand)
        text(far+26, y+89, f"{int(b['words']):,}", 60, 520, sec)
        text(R, y+118, b['mentions'], 132, 700, slate if talks else rust, a='rs')
        y += step
    y += 24

    g.line((L, y, R, y), fill=ink, width=5)
    text(L, y+100, 'What one of the seven bills says about AI that you can download', 66, 640)
    y += 140
    lines = [[('Open distribution of model weights', 1), (' shall be evaluated in', 0)],
             [('light of the ', 0), ('reasonably foreseeable loss of safeguards.', 1)]]
    f = font(104, 540, True)
    g.rectangle((L, y, R, y+344), fill='#ffffff', outline='#a39c8c', width=4)
    for i, parts in enumerate(lines):
        x, base = L+56, y+142+i*140
        for s, mark in parts:
            z = x+g.textlength(s, font=f)
            if mark:
                g.rectangle((x-10, base-92, z+10, base+32), fill=yellow)
            g.text((x, base), s, font=f, fill=ink, anchor='ls')
            x = z
        if x > R-40:
            raise ValueError('passage too wide')
    y += 344
    text(L, y+76, 'AI Safety Commission Act, section 204, for the riskiest AI. The weights are the file that you download.', 52, 480, sec)
    foot = ['None of the eight bills is a ban on open-source AI. Each has a rule that’s harder on AI that you download.',
            'What the lawmakers said elsewhere isn’t counted. Words of supporters count, second copies of a release don’t.',
            'Sources: press releases and summaries of the authors’ offices, 2025 and 2026; H.R. 11453, set in our type.']
    for i, s in enumerate(foot):
        text(L, y+184+i*64, s, 46, 420, muted)
    return im.crop((0, 0, W, y+184+2*64+80))


def pictures():
    c = draw()
    return [('CARD.png', c)]+[(f'preview{w}.png', c.resize((w, round(c.height*w/W)), Image.Resampling.LANCZOS)) for w in (1000, 390)]


if __name__ == '__main__' and '--write' in sys.argv:
    for name, im in pictures():
        im.save(ROOT/name)
        print(name, im.size)
