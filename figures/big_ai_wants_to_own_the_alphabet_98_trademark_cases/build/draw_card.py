"""Draws CARD.png and three previews: all 98 names by the day of their case, and the judges' sentence cut from page 33."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 3560, 110, 3490
PAPER, INK, SEC, RULE, RUST, MARK = '#faf9f5', '#141413', '#4a4843', '#d9d3c4', '#b23a14', '#ffe27a'
TITLE = ('Big AI wants to own', 'the alphabet')
SIZE = 226
LINES = ('Third-party use of this sort illustrates how descriptive',
         'terms *must *be *kept *free *for *use *by *competitors',
         '*and *the *public.')
COLS, PITCH, ROWS = 5, 79, 22


def table(n):
    with (ROOT/'tables'/(n+'.tsv')).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def need(ok, what):
    if not ok:
        raise ValueError(what)


@lru_cache(None)
def font(s, w=550, serif=False):
    f = ImageFont.truetype(str(ROOT/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2')), s)
    f.set_variation_by_axes([w, 48] if serif else [26, w])
    return f


def shown(r):
    names = r['name'].split(', ')
    return r['name'] if len(r['name']) < 24 else f'{names[0]} and {len(names)-1} more'


def draw():
    im = Image.new('RGB', (W, H), PAPER)
    d = ImageDraw.Draw(im)
    rows = table('the_98_cases')
    over = [r for r in rows if r['case'] == 'over']
    dead = [r for r in over if r["the other side's application"] == 'abandoned']
    after = [r for r in rows if r['before or after the ruling of March 4, 2026'] == 'after']
    before = rows[:len(rows)-len(after)]
    need(before+after == rows and len(dead) == len(over), 'the order of the cases')

    def t(x, y, s, size=54, w=550, c=INK, serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 40, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor='ls')
        return d.textlength(s, font=font(size, w, serif)), size

    a, _ = t(L, 268, TITLE[0]+' ', SIZE, 620, serif=True)
    b, _ = t(L+a, 268, TITLE[1], SIZE, 620, RUST, serif=True)
    need(L+a+b <= RR, 'the title runs off the card')
    t(L, 398, f'The {len(rows)} cases in which OpenAI asked the U.S. trademark office to refuse somebody else’s name', 76, 520, SEC, width=RR-L)
    t(L, 494, 'April 2024 to November 2026, in the order they were filed', 62, 480, SEC)
    d.line((L, 540, RR, 540), fill=INK, width=5)

    def name(x, y, r, width):
        gone, s = r['case'] == 'over', shown(r)
        quiet = s.startswith('(')
        s = '(name left out)' if quiet else s
        if s == 'JERKYGPT':
            n = d.textlength(s, font=font(54, 640))
            d.rectangle((x-12, y-52, x+n+12, y+14), fill=MARK)
        n, size = t(x, y, s, 54, 460 if quiet else 640, RUST if gone else INK, width=width)
        if gone:
            d.line((x-6, y-size*.35, x+n+6, y-size*.35), fill=RUST, width=4)

    # a key that is itself drawn like the names
    y = 636
    n, _ = t(L, y, 'NAME', 54, 640, RUST)
    d.line((L-6, y-19, L+n+6, y-19), fill=RUST, width=4)
    n, _ = t(L+n+30, y, f'case over, the other side’s application is dead: {len(over)} of {len(over)}', 54, 520, SEC)
    x = L+1830
    n, _ = t(x, y, 'NAME', 54, 640, INK)
    t(x+n+30, y, f'case still open: {len(rows)-len(over)}', 54, 520, SEC)

    top, step = 800, (RR-L+40)/COLS
    cells, year = [], ''
    for r in before:
        if r['filed'][:4] != year:
            year = r['filed'][:4]
            n = sum(z['filed'][:4] == year for z in before)
            cells.append((year, f'{n} cases' if year < '2026' else f'the first {n} cases'))
        cells.append(r)
    need(len(cells) <= ROWS*(COLS-1), 'the names run out of their columns')
    for i, r in enumerate(cells):
        x, y = L+(i//ROWS)*step, top+(i % ROWS)*PITCH
        if isinstance(r, tuple):
            n, _ = t(x, y+4, r[0], 74, 680, serif=True)
            t(x+n+22, y+2, r[1], 50, 500, SEC)
        else:
            name(x, y, r, step-84)
    x = L+(COLS-1)*step
    d.line((x-34, top-70, x-34, top+(ROWS-1)*PITCH+22), fill=INK, width=5)
    t(x, top+4, 'March 4, 2026', 74, 680, serif=True, width=step-40)
    t(x, top+PITCH+2, 'The judges rule.', 54, 560, SEC)
    t(x, top+2*PITCH+2, f'OpenAI files {len(after)} more:', 54, 560, SEC, width=step-40)
    for i, r in enumerate(after):
        name(x, top+(i+3)*PITCH+22, r, step-44)

    # the sentence, cut from the print
    y = top+(ROWS-1)*PITCH+80
    d.line((L, y, RR, y), fill=INK, width=5)
    t(L, y+104, 'The judges, on other companies’ AI products with GPT in the name', 76, 740, width=RR-L)
    with Image.open(ROOT/'build/crops/ruling_page_33.png') as z:
        page = z.convert('L')
    words = table('words_of_the_ruling')
    need([w['word'] for w in words] == ' '.join(LINES).replace('*', '').split(), 'the words of page 33')
    k, step, gap, yy = 1.84, 182, 58, y+150
    d.rectangle((L, yy, RR, yy+step*len(LINES)+40), fill='#ffffff')
    words = iter(words)
    for i, line in enumerate(LINES):
        x, cuts, yellow = L+44, [], []
        for z in line.split():
            box = [int(next_word[j]) for next_word in (next(words),) for j in ('left', 'top', 'right', 'bottom')]
            c = page.crop((box[0]-3, box[1], box[2]+3, box[3]))
            c = c.resize((round(c.width*k), round(c.height*k)), Image.LANCZOS)
            cuts.append((c, x))
            if z.startswith('*'):
                yellow += [x, x+c.width]
            x += c.width+gap-12
        need(x-gap <= RR-30, 'the line runs out of its frame: '+line)
        top = yy+26+i*step
        if yellow:
            d.rectangle((min(yellow)-10, top, max(yellow)+10, top+cuts[0][0].height+6), fill=MARK)
        for c, x in cuts:
            box = (x, top, x+c.width, top+c.height)
            im.paste(ImageChops.multiply(im.crop(box), c.convert('RGB')), box[:2])
    y = yy+step*len(LINES)+40

    foot = ('The ruling is about OpenAI’s own request for the name ChatGPT, which can still be granted. It isn’t about any of these 98 cases.',
            'A dead application doesn’t ban a name. Ending without an answer is common in such cases. 95 of the 98 cases are about names with GPT.',
            'Source: U.S. trademark office, docket of OpenAI OpCo, LLC on January 2, 2027; In re OpenAI OpCo, LLC, page 33. Line breaks and yellow are ours.')
    for j, s in enumerate(foot):
        t(L, y+84+j*68, s, 54, 480, SEC, width=RR-L)
    need(y+84+(len(foot)-1)*68 < H-40, f'the foot runs off the card: {y+84+(len(foot)-1)*68}')
    return im


def pictures():
    im = draw()
    yield 'CARD.png', im
    for w in (1000, 430, 390):
        yield f'preview{w}.png', im.resize((w, round(H*w/W)), Image.LANCZOS)


if __name__ == '__main__':
    need(sys.argv[1:] == ['--write'], 'use --write')
    for n, p in pictures():
        p.save(ROOT/n, optimize=False)
