"""Draws CARD.png and two previews: nine printed lines of a letter of 2024, one sentence marked, and under them a line of the new bill.
python3 -IB build/draw_card.py --write   The letter is build/crops/letter_page2.png, cut from page 2 of the PDF; the bill's words come from tables/the_words.tsv."""
import csv, sys
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, L, R = 3000, 87, 2913
PAPER, INK, SEC, MUTED, EDGE, YELLOW = '#faf9f5', '#141413', '#4a4843', '#706c64', '#a39b8b', '#ffe27a'
TITLE = ('A top Democrat warned California', 'about AI kill switches. Now they’re back.')
UNDER = 'Rep. Zoe Lofgren, top Democrat on the House science committee, letter of August 7, 2024'
LAW = 'The new bill, SB 13, by State Senator Jerry McNerney, a Democrat, December 7, 2026'
BILL = ('A frontier developer shall create and maintain a risk containment protocol that', 'enables it to shut down and contain its frontier models in an emergency')
HOT = 'shut down and contain'
FOOT = ('The letter is about SB 1047, vetoed in 2024, not about SB 13. SB 13 doesn’t say if it means copies that others run.',
        'Letter to State Senator Scott Wiener, page 2. SB 13, section 8898.11(a), set in our type.')
# the cut: its left and top edge on the page in points of the PDF, and pixels a point
X0, Y0, K = 70, 216.4, 6
SENTENCE = 'No entrepreneur would want to build a product around an AI system if the developer could pull the plug at any time.'
MARKS = ((288.6, 291.0, 518, 305.3), (70.4, 305.3, 402.2, 319.6))   # where that sentence stands: left, top, right, bottom


def font(n, w, serif=False):
    f = ImageFont.truetype(ROOT/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2'), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def draw():
    with (ROOT/'tables/the_words.tsv').open(encoding='utf8', newline='') as f:
        words = [(r['place'], r['words']) for r in csv.DictReader(f, delimiter='\t')]
    for place, s in (('page 2', SENTENCE), ('8898.11(a)', ' '.join(BILL))):
        if not any(place in p and s in w for p, w in words):
            raise ValueError('not in the table: '+s)
    im = Image.new('RGB', (W, 3600), PAPER)
    g = ImageDraw.Draw(im)

    def text(y, s, n, w, c, serif=False):
        f = font(n, w, serif)
        if n < 44 or g.textbbox((L, y), s, font=f, anchor='ls')[2] > R:
            raise ValueError('too small or too wide: '+s)
        g.text((L, y), s, font=f, anchor='ls', fill=c)

    text(178, TITLE[0], 150, 650, INK, True)
    text(344, TITLE[1], 150, 650, INK, True)
    text(444, UNDER, 58, 560, SEC)
    # the printed letter, a strip of the page from edge to edge
    with Image.open(ROOT/'build/crops/letter_page2.png') as c:
        c = c.convert('RGB')
    m = Image.new('RGB', c.size, 'white')
    d = ImageDraw.Draw(m)
    for a, t, b, u in MARKS:
        d.rectangle([round(v) for v in ((a-X0)*K, (t-Y0)*K, (b-X0)*K, (u-Y0)*K-1)], fill=YELLOW)
    y, pad = 490, 96
    end = y+c.height+2*pad
    g.rectangle((0, y, W, end), fill='white')
    im.paste(ImageChops.multiply(c, m), (L-12, y+pad))
    for z in (y, end):
        g.line((0, z, W, z), fill=EDGE, width=4)
    y = end+94
    text(y, LAW, 54, 720, INK)
    f = font(74, 480, True)
    at = L+g.textlength(BILL[1][:BILL[1].index(HOT)], font=f)
    g.rectangle((at-8, y+184-62, at+g.textlength(HOT, font=f)+8, y+184+22), fill=YELLOW)
    text(y+92, '“'+BILL[0], 74, 480, INK, True)
    text(y+184, BILL[1]+' …”', 74, 480, INK, True)
    text(y+288, FOOT[0], 46, 450, MUTED)
    text(y+348, FOOT[1], 46, 450, MUTED)
    return im.crop((0, 0, W, y+406))


def pictures():
    im = draw()
    yield 'CARD.png', im
    for w in (390, 1000):
        yield f'preview{w}.png', im.resize((w, round(im.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__':
    if '--write' in sys.argv:
        for n, i in pictures():
            i.save(ROOT/n, optimize=True)
