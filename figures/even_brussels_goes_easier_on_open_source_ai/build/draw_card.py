"""Draws CARD.png and two previews from the two tables and the fonts beside this file.
The passage is article 53(2) of Europe's AI law, word for word. The two bars count the duties in article 53(1).
python3 -I build/draw_card.py --write"""
import csv
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
W, H, L, R = 3000, 3360, 130, 2870
PAPER, SHEET, INK, SEC, MUTED, RUST = '#faf9f5', '#ffffff', '#141413', '#4a4843', '#6b675f', '#9a3e20'
GRAY, EDGE, YELLOW = '#a39c8d', '#a39c8d', '#ffe27a'
TITLE = ('Even Brussels goes easier', 'on open-source AI.')
UNDER = 'The European Union’s AI law of June 13, 2024. These duties have applied since August 2, 2025.'
BARS = (('closed_model', 4, GRAY, 'What the maker of a closed general-purpose AI model owes'),
        ('free_open_model', 2, RUST, 'What the maker of a free open one owes, below the most powerful'))
DUTY, THICK = 480, 130              # a duty on the bar in pixels, height of a bar
HEAD = 'The law’s words, article 53(2)'
POINTS = 'Points (a) and (b) are technical files: for regulators, and for companies that build on the model.'
MARKED = 'shall not apply to providers of AI models that are released under a free and open-source licence'
SIZE, LEAD, PAD = 110, 170, 64      # the passage: type, line distance, margin inside its frame
FOOT = ('We count the list in article 53(1). The most powerful models, those “with systemic risks,” owe all four and more, open or closed.',
        'Source: European Union, AI Act, Regulation (EU) 2024/1689, articles 53, 55 and 113. The passage is set in our type.')


def need(ok, what):
    if not ok:
        raise ValueError(what)


def rows(name):
    with (ROOT/'tables'/name).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def font(n, w, serif=False):
    f = ImageFont.truetype(ROOT/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2'), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def draw():
    four = [d for d in rows('duties.tsv') if d['article'].startswith('53(1)')]
    passage = next(r['words'] for r in rows('the_words.tsv') if r['where'] == 'article 53(2)')
    need(passage.count(MARKED) == 1, 'marked words')
    im = Image.new('RGB', (W, H), PAPER)
    g = ImageDraw.Draw(im)

    def text(x, y, s, n, w, c, serif=False):
        f = font(n, w, serif)
        b = g.textbbox((x, y), s, font=f, anchor='ls')
        need(n >= 44 and b[0] >= L-20 and b[2] <= R+4 and b[3] <= H-60, f'out of bounds {s} {b}')
        g.text((x, y), s, font=f, anchor='ls', fill=c)

    text(L-7, 270, TITLE[0], 214, 650, INK, True)
    text(L-7, 484, TITLE[1], 214, 650, INK, True)
    text(L, 614, UNDER, 62, 450, SEC)

    y = 762
    for key, n, c, label in BARS:
        need(sum(d[key] == 'owes' for d in four) == n, 'count of '+key)
        text(L, y, label, 68, 650, INK)
        g.rectangle((L, y+36, L+n*DUTY-1, y+36+THICK-1), fill=c)
        text(L+n*DUTY+40, y+36+THICK-24, f'{n} duties', 128, 650, INK, True)
        y += 268

    text(L, 1348, HEAD, 68, 650, INK)
    text(L, 1428, POINTS, 56, 450, SEC)
    f, room = font(SIZE, 500, True), R-L-2*PAD
    lines, start = [], 0                # each line with the place of its first letter in the passage
    for word in passage.split(' '):
        if lines and g.textlength(lines[-1][1]+' '+word, font=f) <= room:
            lines[-1][1] += ' '+word
        else:
            lines.append([start, word])
        start += len(word)+1
    need(' '.join(s for _, s in lines) == passage, 'words of the passage')
    top = 1464
    bottom = top+2*PAD+len(lines)*LEAD-30
    g.rectangle((L, top, R, bottom), fill=SHEET, outline=EDGE, width=4)
    a = passage.index(MARKED)
    for i, (at, s) in enumerate(lines):
        x, base = L+PAD, top+PAD+104+i*LEAD
        p, q = max(a, at)-at, min(a+len(MARKED), at+len(s))-at
        if p < q:
            g.rectangle((x+g.textlength(s[:p], font=f)-10, base-106, x+g.textlength(s[:q], font=f)+10, base+40), fill=YELLOW)
        g.text((x, base), s, font=f, anchor='ls', fill=INK)
    need(bottom < H-200 and bottom-1280 > H/2, f'height of the passage {len(lines)} {bottom}')
    for i, s in enumerate(FOOT):
        text(L, H-146+i*64, s, 44, 450, MUTED)
    return im


def pictures():
    im = draw()
    yield 'CARD.png', im
    for w in (390, 1000):
        yield f'preview{w}.png', im.resize((w, round(im.height*w/im.width)), Image.Resampling.LANCZOS)


if __name__ == '__main__':
    if '--write' in sys.argv:
        for name, im in pictures():
            im.save(ROOT/name, optimize=True)
