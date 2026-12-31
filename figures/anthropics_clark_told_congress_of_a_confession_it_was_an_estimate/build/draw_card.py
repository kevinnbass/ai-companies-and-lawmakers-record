"""Draws CARD.png and two previews. Every quoted word is looked up in tables/the_words.tsv first."""
import csv, sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent
W, L, R = 3000, 130, 2870
PAPER, INK, GRAY, YELLOW = '#faf9f5', '#141413', '#55534c', '#ffe27a'


def table(n):
    with (ROOT/'tables'/(n+'.tsv')).open(encoding='utf8') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def need(ok, what):
    if not ok:
        raise ValueError(what)


@lru_cache(None)
def font(n, w, serif=False):
    f = ImageFont.truetype(ROOT/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2'), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


class Card:
    def __init__(self):
        self.im = Image.new('RGB', (W, 3700), PAPER)
        self.g = ImageDraw.Draw(self.im)
        self.words = ' | '.join(r['words'] for r in table('the_words'))

    def text(self, x, y, s, n, w=500, c=INK, serif=False, wide=R-L, gap=1.3):
        """type in lines, y is the first base line; gives back the last one"""
        need(n >= 44, 'type too small: '+s[:30])
        f, line, first = font(n, w, serif), '', True
        for q in s.split(' ')+[None]:
            if q is not None and self.g.textlength((line+' '+q).strip(), font=f) <= wide:
                line = (line+' '+q).strip()
                continue
            if not first:
                y += round(n*gap)
            need(self.g.textlength(line, font=f) <= wide and x+wide <= W, 'too wide: '+line)
            self.g.text((x, y), line, font=f, anchor='ls', fill=c)
            first, line = False, q
        return y

    def quote(self, x, y, s, n, wide, mark, w=440, gap=1.36):
        """a passage word for word, the marked words on yellow"""
        need(s in self.words, 'not in the table: '+s[:60])
        f = font(n, w, True)
        need(all(s.count(m) == 1 for m in mark), 'a mark is not there once')
        hot = [(s.index(m), s.index(m)+len(m)) for m in mark]
        lines, cur, at = [[]], 0, 0
        for q in s.split(' '):
            i = s.index(q, at)
            at = i+len(q)
            z = self.g.textlength(q, font=f)
            if cur and cur+z > wide:
                lines.append([])
                cur = 0
            lines[-1].append((q, cur, z, any(a <= i < b for a, b in hot)))
            cur += z+self.g.textlength(' ', font=f)
        for k, l in enumerate(lines):
            yy = y+round(k*n*gap)
            for a, (q, xx, z, h) in enumerate(l):
                if h:
                    to = l[a+1][1] if a+1 < len(l) and l[a+1][3] else xx+z+8
                    self.g.rectangle((x+xx-8, yy-round(n*.84), x+to, yy+round(n*.3)), fill=YELLOW)
            for q, xx, z, h in l:
                self.g.text((x+xx, yy), q, font=f, anchor='ls', fill=INK)
        return y+round((len(lines)-1)*n*gap)


def draw():
    c = Card()
    y = c.text(L, 250, 'Anthropic’s Clark told Congress of a confession. It was an estimate.', 142, 650, serif=True, gap=1.1)
    y = c.text(L, y+140, 'Jack Clark of Anthropic to a House committee, September 10, 2025', 58, 620)
    crop = Image.open(ROOT/'build/crops/clark_page3.png').convert('RGB')
    s = (R-L-90)/crop.width
    crop = crop.resize((R-L-90, round(crop.height*s)), Image.Resampling.LANCZOS)
    top = y+44
    box = (L, top, R, top+crop.height+90)
    c.g.rectangle(box, fill='white', outline='#a39c8c', width=4)
    # yellow under the print: the darker of the two at each point
    boxes = [tuple(float(v) for v in r['box'].split(',')) for r in table('the_marks')]
    lay = Image.new('RGB', crop.size, 'white')
    d = ImageDraw.Draw(lay)
    for x0, y0, x1, y1 in boxes:
        d.rectangle((round(x0*crop.width), round(y0*crop.height), round(x1*crop.width), round(y1*crop.height)), fill=YELLOW)
    from PIL import ImageChops
    c.im.paste(ImageChops.multiply(crop, lay), (L+45, top+45))
    y = c.text(L, box[3]+150, 'The interview that Clark linked to: DeepSeek’s founder Liang Wenfeng, July 17, 2024', 58, 620)
    top = y+44
    e = c.quote(L+60, top+130, 'First of all, there’s a training efficiency gap. We estimate that compared to the best international levels, China’s best capabilities might have a twofold gap in model structure and training dynamics — meaning we have to consume twice the computing power to achieve the same results. In addition, there may also be a twofold gap in data efficiency, that is, we have to consume twice the training data and computing power to achieve the same results. Combined, that’s four times more computing power needed.', 90, R-L-120, ('a training efficiency gap', 'We estimate', 'four times more computing power needed'))
    c.g.rectangle((L, top, R, e+80), fill=None, outline='#a39c8c', width=4)
    y = c.text(L, e+80+110, 'Later on Liang did complain about chips: “bans on shipments of advanced chips are the problem.” There is no number in that answer.', 52, 480, GRAY, gap=1.36)
    y = c.text(L, y+74, 'Above, page 3 of the House’s copy, with Clark’s link. Below, ChinaTalk’s English, set in our type. The yellow is ours.', 46, 480, GRAY, gap=1.36)
    need(y+90 <= 3600, 'too high')
    return c.im.crop((0, 0, W, y+90))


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
