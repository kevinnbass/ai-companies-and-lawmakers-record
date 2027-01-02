"""Draws CARD.png and three previews: the printed passage of page 8, its words put on wider lines, and the law's own words in type."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 3870, 100, 3500
PAPER, INK, SEC, RULE, RUST, MARK = '#faf9f5', '#141413', '#4a4843', '#d9d3c4', '#b23a14', '#ffe27a'
TITLE = ('California’s law to catch AI fakes', 'can be beaten with a screenshot')
SIZE = 232
# the print, line by line as the card breaks it; * = marked yellow
STAFF = ('As a technology, watermarking is in its',
         'infancy. Watermarks can be *stripped',
         '*from *content *relatively *easily *by',
         '*common *screenshotting *tools, file',
         'compression software, and image',
         'editing programs like Photoshop.')
LAW = ('To the extent it is technically feasible, a covered provider',
       'shall include a latent disclosure ... The disclosure is *permanent',
       '*or *extraordinarily *difficult *to *remove *or *tamper *with.')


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


def draw():
    im = Image.new('RGB', (W, H), PAPER)
    d = ImageDraw.Draw(im)

    def t(x, y, s, size=54, w=550, c=INK, a='l', serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 40, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return d.textlength(s, font=font(size, w, serif))

    def marked(words, y, top, bottom, put, pad=12):
        """words: (text, left, right, yellow); one yellow strip under each run of marked words"""
        run = None
        for _, a, b, yellow in words+[('', 0, 0, False)]:
            if yellow:
                run = (run[0] if run else a, b)
            elif run:
                d.rectangle((run[0]-pad, y+top, run[1]+pad, y+bottom), fill=MARK)
                run = None
        for k, (_, a, _, _) in enumerate(words):
            put(k, a)

    def printed(x, y, scale, step, gap):
        """the words cut out of the printed page, in their order, on lines of our own"""
        T = table('words_on_page_8')
        need([r['word'] for r in T] == ' '.join(STAFF).replace('*', '').split(), 'the words of page 8')
        with Image.open(ROOT/'build/crops/assembly_report_page_8.png') as z:
            page = z.convert('L')
        n = 0
        for i, line in enumerate(STAFF):
            row, cuts, at = [], [], x
            for w in line.split():
                r = T[n]
                n += 1
                box = [int(r[k]) for k in ('left', 'top', 'right', 'bottom')]
                c = page.crop((box[0]-6, box[1], box[2]+6, box[3]))
                c = c.resize((round(c.width*scale), round(c.height*scale)), Image.LANCZOS)
                row.append((w, at, at+c.width, w.startswith('*')))
                cuts.append(c)
                at += c.width+gap
            need(at-gap <= RR-40, 'the line runs out of its frame: '+line)
            yy = y+i*step

            def put(k, a):
                c = cuts[k].convert('RGB')
                back = im.crop((a, yy, a+c.width, yy+c.height))
                im.paste(ImageChops.multiply(back, c), (a, yy))
            marked(row, yy, 0, cuts[0].height+6, put)
        need(n == len(T), 'words of page 8 left over')

    def typed(x, y, lines, size, step):
        f = font(size, 430, True)
        for i, line in enumerate(lines):
            row, at = [], x
            for w in line.split():
                s = w.lstrip('*')
                row.append((s, at, at+d.textlength(s, font=f), w.startswith('*')))
                at += d.textlength(s+' ', font=f)
            need(row[-1][2] <= RR-40, 'the line runs out of its frame: '+line)
            yy = y+i*step
            marked(row, yy, -round(size*.80), round(size*.30), lambda k, a: d.text((a, yy), row[k][0], fill=INK, font=f, anchor='ls'))

    need(t(L, 270, TITLE[0], SIZE, 600, serif=True) <= RR-L, 'the title runs off the card')
    need(t(L, 508, TITLE[1], SIZE, 600, RUST, serif=True) <= RR-L, 'the title runs off the card')
    t(L, 650, 'If Californians can use your picture AI, you have to hide a mark in its pictures.', 84, 520, SEC)
    t(L, 758, 'Leave it out, and California can sue you for $5,000 a day.', 84, 520, SEC)
    d.line((L, 812, RR, 812), fill=INK, width=5)

    t(L, 938, 'The lawmakers’ staff on the bill, June 2026', 96, 760)
    y = 982
    d.rectangle((L, y, RR, y+1610), fill='#ffffff', outline=RULE, width=5)
    printed(L+50, y+54, 1.0, 252, 45)

    t(L, 2738, 'The law on the hidden mark, signed in September 2026', 96, 760)
    y = 2780
    d.rectangle((L, y, RR, y+494), fill='#ffffff', outline=RULE, width=5)
    typed(L+54, y+138, LAW, 120, 146)

    foot = ('“Latent disclosure” is the law’s name for the hidden mark. The law asks for it as far as that’s technically possible. The builder owes the $5,000',
            'for leaving it out, not for a mark that somebody else strips. Staff wrote of watermarks in general, visible and hidden. Some marks hold up better:',
            'Google says that its own can still be found after filters, new colors and compression, and its help page tells people how to check a screenshot.',
            'The same committee’s staff had written the screenshot sentence in April 2024, about another bill on marking AI pictures, which didn’t pass.',
            'Sources: Assembly privacy committee, report on SB 1000, June 16, 2026, page 8, in its own print; SB 1000, chapter 861 of 2026, sections 4 and',
            '5, set in our type; the same committee on AB 3211, April 16, 2024, page 9; Google DeepMind, August 29, 2023; Google, Gemini Apps Help,',
            '“Verify AI-generated images, videos, and audio”. Line breaks and yellow are ours.')
    for j, s in enumerate(foot):
        t(L, 3390+j*70, s, 52, 500, SEC, width=RR-L)
    need(3390+(len(foot)-1)*70 < H-36, 'the foot runs off the card')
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
