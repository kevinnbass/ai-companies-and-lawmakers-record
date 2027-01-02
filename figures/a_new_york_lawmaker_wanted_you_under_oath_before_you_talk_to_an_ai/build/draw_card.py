"""Draws CARD.png and three previews: the oath cut from page 2 of the printed bill, its words put on wider lines."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 4320, 100, 3500
PAPER, INK, SEC, RULE, RUST, MARK = '#faf9f5', '#141413', '#4a4843', '#d9d3c4', '#b23a14', '#ffe27a'
TITLE = ('A lawmaker wanted you under oath', 'before you talk to an AI')
SIZE = 210
# the print, line by line as the card breaks it; * = marked yellow
OATH = ('State of New York County of _______',
        'I, ________ residing at ________,',
        'do *affirm *under *penalty *of *perjury',
        'that I have not used, am not using,',
        'do not intend to use, and will not use',
        'the services provided by this advanced',
        'artificial intelligence system in a',
        'manner that violated or violates any',
        'of the following affirmations:')
POINT3 = ('3. I will not use the platform to',
          'disseminate content that is *defamatory,',
          '*offensive, *harassing, *violent,',
          '*discriminatory, *or *otherwise *harmful',
          'in violation of applicable laws;')
COPY = ('Every operator subject to the provisions of',
        'this section shall *submit *a *copy *of *each *oath',
        'taken pursuant to subdivision two of this',
        'section *to *the *attorney *general within thirty',
        'days of such user making such oath')


def table(n):
    with (ROOT/'tables'/(n+'.tsv')).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def need(ok, what):
    if not ok:
        raise ValueError(what)


def pieces():
    """the printed words in order; a word split at the end of a printed line is one word in two pieces"""
    words, more = [], False
    for r in table('words_of_the_oath'):
        part = r['printed'][:-1] if r['goes on in the next piece'] else r['printed']
        box = [int(r[k]) for k in ('left', 'top', 'right', 'bottom')]
        if more:
            words[-1] = (words[-1][0]+part, words[-1][1]+[box])
        else:
            words.append((part, [box]))
        more = bool(r['goes on in the next piece'])
    return words


@lru_cache(None)
def font(s, w=550, serif=False):
    f = ImageFont.truetype(str(ROOT/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2')), s)
    f.set_variation_by_axes([w, 48] if serif else [26, w])
    return f


def draw():
    im = Image.new('RGB', (W, H), PAPER)
    d = ImageDraw.Draw(im)

    def t(x, y, s, size=54, w=550, c=INK, serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 40, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor='ls')
        return d.textlength(s, font=font(size, w, serif))

    def strips(row, top, bottom, pad=12):
        """one yellow strip under each run of marked words"""
        run = None
        for a, b, yellow in row+[(0, 0, False)]:
            if yellow:
                run = (run[0] if run else a, b)
            elif run:
                d.rectangle((run[0]-pad, top, run[1]+pad, bottom), fill=MARK)
                run = None

    def printed(x, y, lines, words, scale, step, gap):
        for i, line in enumerate(lines):
            row, cuts, at, yy = [], [], x, y+i*step
            for w in line.split():
                word, boxes = words.pop(0)
                need(word == w.lstrip('*'), 'the print has '+word+', the card '+w)
                left = at
                for a, top, b, bottom in boxes:
                    c = page.crop((a, top, b, bottom))
                    c = c.resize((round(c.width*scale), round(c.height*scale)), Image.LANCZOS)
                    cuts.append((c, at))
                    at += c.width
                row.append((left, at, w.startswith('*')))
                at += gap
            need(at-gap <= RR-40, 'the line runs out of its frame: '+line)
            strips(row, yy-4, yy+cuts[0][0].height-2)
            for c, a in cuts:
                box = (a, yy, a+c.width, yy+c.height)
                im.paste(ImageChops.multiply(im.crop(box), c.convert('RGB')), box[:2])

    need(t(L, 270, TITLE[0], SIZE, 600, serif=True) <= RR-L, 'the title runs off the card')
    need(t(L, 508, TITLE[1], SIZE, 600, RUST, serif=True) <= RR-L, 'the title runs off the card')
    t(L, 650, 'From a New York bill by Assemblyman Clyde Vanel, filed in 2023 and again in 2025.', 84, 520, SEC, width=RR-L)
    t(L, 758, 'It never became law. A knowingly false oath would have been a crime.', 84, 520, SEC)
    d.line((L, 812, RR, 812), fill=INK, width=5)

    t(L, 938, 'The oath, as his bill prints it', 96, 760)
    d.rectangle((L, 982, RR, 3226), fill='#ffffff', outline=RULE, width=5)
    with Image.open(ROOT/'build/crops/oath_page_2.png') as z:
        page = z.convert('L')
    words = pieces()
    printed(L+60, 1020, OATH, words, 1.04, 149, 80)
    t(L+60, 1020+9*149+62, 'Promises 1, 2 and 4 are left out here.', 60, 500, SEC)
    printed(L+60, 1020+9*149+108, POINT3, words, 1.04, 149, 80)

    t(L, 3350, 'A copy goes to the attorney general', 96, 760)
    d.rectangle((L, 3392, RR, 4046), fill='#ffffff', outline=RULE, width=5)
    printed(L+60, 3420, COPY, words, .88, 122, 68)
    need(not words, 'words of page 2 left over')

    foot = ('The bill got no vote in the Assembly from 2023 to 2026. The “operator” is whoever distributes the AI and controls its development.',
            'Source: New York Assembly, A 1342, dated January 9, 2025, page 2, in its own print. The last sentence goes on after “such oath”.',
            'Line breaks and yellow are ours.')
    for j, s in enumerate(foot):
        t(L, 4126+j*72, s, 57, 500, SEC, width=RR-L)
    need(4126+(len(foot)-1)*72 < H-36, 'the foot runs off the card')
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
