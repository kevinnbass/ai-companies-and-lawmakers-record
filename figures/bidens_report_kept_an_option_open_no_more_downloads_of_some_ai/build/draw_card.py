"""Draws CARD.png and two previews: the option as it stands in print on page 45 of the report, and the report's advice on page 36.
It uses only this page's own folder: build/fonts, build/crops and two tables. python3 -IB build/draw_card.py --write"""
import csv, sys
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, R = 3000, 3600, 130, 2870
paper, ink, sec, muted, rust, yellow, edge = '#faf9f5', '#141413', '#4a4843', '#6b675f', '#9a3e20', '#ffe37a', '#a49c8c'
TITLE = ('Biden’s report kept an option open:', 'no more downloads of some AI')
MARKS = {'page45': ('A less extreme step would involve restricting the open sharing of model weights and allow- ing public access only to hosted models.',),
         'page36': ('should not restrict', 'at this time.')}
# words of the report in our own lines on the card
QUOTES = ('preserves the option to restrict', 'sufficiently outweigh')


def need(ok, what):
    if not ok:
        raise ValueError(what)


def table(n):
    with (ROOT/'tables'/n).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def font(n, w, serif=False):
    f = ImageFont.truetype(ROOT/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2'), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def passage(name):
    """the cut-out with yellow under the marked words, which are found in the table of its words"""
    im = Image.open(ROOT/'build/crops'/(name+'.png')).convert('RGB')
    rows = [r for r in table('the_passages.tsv') if r['cut'] == name]
    said = [r['word'] for r in rows]
    over = Image.new('RGB', im.size, 'white')
    g = ImageDraw.Draw(over)
    for mark in MARKS[name]:
        want = mark.split()
        at = [i for i in range(len(said)) if said[i:i+len(want)] == want]
        need(len(at) == 1, 'the marked words are not in the passage once: '+mark)
        hot = rows[at[0]:at[0]+len(want)]
        for n in sorted({int(r['line']) for r in hot}):
            l = [r for r in hot if int(r['line']) == n]
            high = int(l[0]['y1'])-int(l[0]['y0'])
            g.rectangle((int(l[0]['x0'])-10, int(l[0]['y0'])+round(high*.10), int(l[-1]['x1'])+8, int(l[0]['y1'])-round(high*.06)), fill=yellow)
    return ImageChops.multiply(im, over)


def draw():
    said = ' '.join(r['words'] for r in table('the_words.tsv'))
    for q in QUOTES:
        need(q in said, 'not in the table: '+q)
    im = Image.new('RGB', (W, H), paper)
    g = ImageDraw.Draw(im)

    def text(x, y, s, n, w=450, c=ink, serif=False):
        f = font(n, w, serif)
        q = g.textbbox((x, y), s, font=f, anchor='ls')
        need(n >= 44 and q[0] >= L-14 and q[2] <= R+14, 'out of the card: '+s+str(q))
        g.text((x, y), s, font=f, fill=c, anchor='ls')
        return q[2]

    def print_(name, x, y, wide, pad):
        """the cut-out on white, in a thin frame"""
        cut = passage(name)
        need(cut.width <= wide-2*24, 'cut too wide '+name)
        g.rectangle((x, y, x+wide, y+cut.height+2*pad), fill='white', outline=edge, width=4)
        im.paste(cut, (x+(wide-cut.width)//2, y+pad))
        return y+cut.height+2*pad

    text(L, 236, TITLE[0], 170, 640, ink, True)
    text(L, 420, TITLE[1], 170, 640, rust, True)
    text(L, 526, 'A U.S. Commerce Department report of July 2024 on AI that anybody can download', 64, 450, sec)
    e = text(L, 672, 'The option', 64, 700)
    text(e+28, 672, 'page 45', 64, 450, sec)
    y = print_('page45', L, 706, R-L, 34)
    x, top = 730, y+64
    y = print_('page36', x, top, R-x, 24)
    text(L, top+80, 'The report’s', 64, 700)
    text(L, top+160, 'advice', 64, 700)
    text(L, top+246, 'page 36', 64, 450, sec)
    text(L, y+96, '“Model weights” are the file that you download. “Hosted” models run on somebody else’s computers.', 48, 450, sec)
    text(L, y+166, 'The advice “preserves the option to restrict” some future models if the risks “sufficiently outweigh” the benefits (page 40).', 48, 450, sec)
    text(L, y+242, 'Source: NTIA, “Dual-Use Foundation Models with Widely Available Model Weights.” The yellow is ours.', 48, 450, muted)
    end = y+314
    need(end <= H, 'too high '+str(end))
    return im.crop((0, 0, W, end))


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
