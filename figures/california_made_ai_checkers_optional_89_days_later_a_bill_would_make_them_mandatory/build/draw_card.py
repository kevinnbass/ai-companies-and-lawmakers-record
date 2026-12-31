"""draw_card.py CARD.png: draws the card from tables/two_texts.tsv and tables/the_24.tsv. The same files always give the same picture."""
import csv, sys
from pathlib import Path
from PIL import Image, ImageDraw
sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT/'build'))
from bigcard import font, words, lines, curl, W, L, R, PAPER, INK, SEC, RULE, RUST, YELLOW
TITLE = ['California made AI checkers optional.', '*89 days later, a bill: mandatory.*']
FOOT = ['Both texts are by Senator Jerry McNerney. IVO: independent verification organization, a checker approved by the State.',
        'Maker: of frontier AI, the most advanced kind. Set in our type, the yellow and [...] are ours. Dots: first print of the duty.',
        "Seven of December's ten are early filings for 2027. Sources: SB 813, section 8898.4(a); SB 13, section 8898.8(a);",
        'bills of Congress and all States as of December 28, 2026.']


def rows(n):
    with (ROOT/'tables'/n).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def quote(g, y, text, f, step):
    """the words of the paper, the marked ones on yellow"""
    for row in lines(words(curl(text), '=='), f, R-L-120):
        run = None
        for x, w, on, n in row+[(0, '', False, 0)]:                 # one yellow bar for each run of marked words
            if on:
                run = [x if run is None else run[0], x+n]
            elif run:
                g.rectangle((L+60+run[0]-10, y+18, L+60+run[1]+10, y+step-14), fill=YELLOW)
                run = None
        for x, w, on, n in row:
            g.text((L+60+x, y+step*0.74), w, font=f, fill=INK, anchor='ls')
        y += step
    return y


def draw():
    im = Image.new('RGB', (W, 3700), PAPER)
    g = ImageDraw.Draw(im)
    y = 60
    f = font(150, 650, True)
    for s in TITLE:
        y += 166
        red = s.startswith('*')
        s = curl(s.strip('*'))
        assert f.getlength(s) <= R-L, s
        g.text((L, y), s, font=f, fill=RUST if red else INK, anchor='ls')
    y += 70
    f = font(116, 520, True)
    for r in rows('two_texts.tsv'):
        top = y
        y += 134
        h = font(100, 700)
        g.text((L+60, y), r['day']+': ', font=h, fill=INK, anchor='ls')
        g.text((L+60+h.getlength(r['day']+': '), y), r['in_short'], font=h, fill=RUST, anchor='ls')
        y = quote(g, y+34, r['words_marked'], f, 150)+44
        g.rectangle((L, top, R, y), outline=RULE, width=4)
        y += 46
    D = rows('the_24.tsv')
    y += 110
    g.text((L, y), f'At least {len(D)} proposals would force outside checks of advanced AI.', font=font(80, 650), fill=INK, anchor='ls')
    y += 100
    law = [i for i, r in enumerate(D) if r['law'] == 'yes']
    assert len(law) == 1
    f, s = font(80, 650), 'They come from Congress and ten States. '
    g.text((L, y), s, font=f, fill=INK, anchor='ls')
    g.text((L+f.getlength(s), y), 'One is law: Illinois.', font=f, fill=RUST, anchor='ls')
    y += 105
    group = [('2025' if r['first_print'] < '2026' else 'January to October 2026' if r['first_print'] < '2026-12' else 'December 2026') for r in D]
    gap, d = 70, 88
    step = (R-L-2*gap-d)/(len(D)-1)
    x, last, spans = L, group[0], {}
    for i, k in enumerate(group):
        if i:
            x += step+(gap if k != last else 0)
        last = k
        box = (x, y-d/2, x+d, y+d/2)
        g.ellipse(box, fill=RUST if i in law else 'white', outline=RUST if i in law else INK, width=9)
        spans[k] = (spans.get(k, (x,))[0], x+d)
    for k, (a, b) in spans.items():
        g.line((a, y+82, b, y+82), fill=INK, width=6)
        n = group.count(k)
        g.text((a, y+162), f'{k}: {n}', font=font(68, 620), fill=INK, anchor='ls')
    y += 200
    f = font(48, 500)
    for s in FOOT:
        y += 64
        assert f.getlength(s) <= R-L, s
        g.text((L, y), curl(s), font=f, fill=SEC, anchor='ls')
    return im.crop((0, 0, W, round(y+74)))


if __name__ == '__main__':
    im = draw()
    out = Path(sys.argv[1])
    im.save(out)
    for w in (1000, 390):
        im.resize((w, round(im.height*w/W)), Image.Resampling.LANCZOS).save(out.with_name(f'preview{w}.png'))
    print('ok', im.size)
