"""Draws CARD.png and two previews: the two sentences of the two bills, word for word, with the key words marked yellow.
Run python3 -B build/draw_card.py --write. It needs Pillow, build/fonts and tables/the_two_sentences.tsv."""
import csv
import re
import sys
from datetime import date
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, R = 3000, 2930, 130, 2870
PAD, SIZE, LEAD = 56, 122, 172                       # room inside a box, size of the passage, line to line
paper, ink, sec, line, yellow = '#faf9f5', '#141413', '#4a4843', '#a39b8b', '#ffe27a'
PARTY = {'R': 'Republican', 'D': 'Democrat'}
# The line breaks are ours. The words are checked against the table.
BREAKS = {
    'S. 5953': ['Nothing in this Act shall be construed to— ...',
                'authorize the Secretary to regulate the',
                'development, release, distribution, modification,',
                'or use of open-weight models'],
    'S. 5896': ['The Secretary shall take any of the following',
                'actions as appropriate to support the adoption',
                'and use of qualified open models in interstate',
                'and foreign commerce']}
# "Nothing in this Act" is marked too: without it the yellow words alone would say the opposite.
ALSO = {'S. 5953': 'Nothing in this Act'}


def need(ok, what):
    if not ok:
        raise ValueError(what)


def font(n, w, serif=False):
    f = ImageFont.truetype(ROOT/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2'), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def who(r):
    p = [(n, PARTY[a]) for n, a in re.findall(r'([^,(]+) \((\w)-[^)]+\)', r['sponsors'].replace('), ', '),'))]
    (a, x), (b, y) = p
    return f'{a} and {b}, both {x}s' if x == y else f'{a}, {x}, and {b}, {y}'


def where(r):
    d = date.fromisoformat(r['day'])
    return f"{r['bill']}, section {r['section']}, {d:%B} {d.day}, {d.year}"


def draw():
    with (ROOT/'tables/the_two_sentences.tsv').open(encoding='utf-8', newline='') as f:
        rows = {r['bill']: r for r in csv.DictReader(f, delimiter='\t')}
    im = Image.new('RGB', (W, H), paper)
    g = ImageDraw.Draw(im)

    def text(x, y, s, n, w=450, c=ink, serif=False):
        f = font(n, w, serif)
        q = g.textbbox((x, y), s, font=f, anchor='ls')
        need(n >= 44 and q[0] >= L-12 and q[2] <= R+6 and q[3] <= H-60, 'out of the card: '+s+str(q))
        g.text((x, y), s, font=f, fill=c, anchor='ls')

    def passage(r, y, says):
        """What it says, who, where, and the sentence in a white box; y is the baseline of the first line. Gives the lower edge."""
        text(L, y, says, 80, 690)
        text(L, y+86, who(r), 58, 560)
        text(R-g.textlength(where(r), font=font(50, 430)), y+86, where(r), 50, 430, sec)
        lines, top = BREAKS[r['bill']], y+126
        whole = ' '.join(lines)
        need(whole == r['words'], 'the passage is not the sentence in the table: '+r['bill'])
        end = top+2*PAD+LEAD*(len(lines)-1)+110
        g.rectangle([L, top, R, end], fill='#ffffff', outline=line, width=4)
        spans = [(whole.index(m), whole.index(m)+len(m)) for m in (r['marked'], ALSO.get(r['bill'])) if m]
        f, x0, at = font(SIZE, 480, True), L+PAD, 0
        quote = g.textlength('“', font=f)
        for i, s in enumerate(lines):
            base = top+PAD+92+i*LEAD
            x = x0+quote
            for a, b in spans:
                a, b = max(a, at), min(b, at+len(s))
                if a < b:
                    u, v = x+g.textlength(s[:a-at], font=f), x+g.textlength(s[:b-at], font=f)
                    g.rectangle([round(u)-12, base-102, round(v)+12, base+38], fill=yellow)
            if i == 0:
                g.text((x0-12, base), '“', font=f, fill=ink, anchor='ls')
            stop = x+g.textlength(s, font=f)
            need(stop <= R-PAD+20, 'line too long: '+s)
            g.text((x, base), s, font=f, fill=ink, anchor='ls')
            if i == len(lines)-1:
                g.text((stop+(14 if whole.endswith(r['marked']) else 0), base), '”', font=f, fill=ink, anchor='ls')
            at += len(s)+1
        return end

    text(L-4, 250, 'Two Senate bills get', 210, 640, ink, True)
    text(L-4, 466, 'open-source AI right.', 210, 640, ink, True)
    text(L, 606, 'Neither is law. Both end with this Congress on January 3, 2027.', 68, 450, sec)
    e = passage(rows['S. 5953'], 800, 'One gives the Commerce Secretary no power to regulate it.')
    e = passage(rows['S. 5896'], e+150, 'The other tells the Secretary to support it.')
    text(L, e+104, 'The first sentence limits only its own bill. The second is for American models, and the Secretary picks the steps.', 48, 430, sec)
    text(L, e+172, 'Source: the two bills as introduced, govinfo.gov. Their words, set in our type.', 48, 430, sec)
    return im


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
