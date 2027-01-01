"""Draws CARD.png and three previews: two printed passages on one law, and its three floor votes from tables/the_votes.tsv."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 3398, 100, 3500
PAPER, INK, SEC, RULE, RUST, GRAY, MARK = '#faf9f5', '#141413', '#4a4843', '#d9d3c4', '#b23a14', '#b9b3a6', '#ffe27a'
SIZE = 248
TITLE = ('California passed an age check', 'that checks nobody’s age')
# the marks: left, top, right, bottom in the crop
CROPS = {
    'senate_report_page_15.png': ((3313, 254), [(611, 0, 3160, 126), (0, 126, 905, 250)], None),
    'senate_report_page_16.png': ((3296, 130), [], None),
    'newsom_message_page_11.png': ((3290, 419), [(2642, 0, 3056, 140), (0, 140, 1612, 276)], (552, 277, 3290, 419)),
}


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


def floor_votes():
    V = [r for r in table('the_votes') if r['on what'] == 'the bill' and r['who voted'].endswith('floor')]
    need([r['day'] for r in V] == ['2025-06-02', '2025-09-12', '2025-09-13'], 'the three floor votes')
    need(all(r['no'] == '0' for r in table('the_votes') if r['on what'] == 'the bill'), 'a no on the bill')
    return [(a, int(r['yes']), int(r['no']), int(r['not voting, as the state lists it'])) for a, r in zip(('Assembly, June 2025, early version', 'Senate, September 2025, final version', 'Assembly, September 2025, final version'), V)]


def draw():
    im = Image.new('RGB', (W, H), PAPER)
    d = ImageDraw.Draw(im)

    def t(x, y, s, size=54, w=550, c=INK, a='l', serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 40, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return d.textlength(s, font=font(size, w, serif))

    def passage(name):
        size, marks, cover = CROPS[name]
        with Image.open(ROOT/'build/crops'/name) as z:
            c = z.convert('RGB')
        need(c.size == size, 'the crop '+name)
        if cover:
            ImageDraw.Draw(c).rectangle(cover, fill='white')
        hl = Image.new('RGB', c.size, 'white')
        for m in marks:
            ImageDraw.Draw(hl).rectangle(m, fill=MARK)
        return ImageChops.multiply(c, hl)

    need(t(L, 282, TITLE[0], SIZE, 600, serif=True) <= RR-L, 'the title runs off the card')
    t(L, 530, TITLE[1], SIZE, 600, RUST, serif=True)
    t(L, 672, 'Since January 1, 2027, systems like iOS and Windows have to ask for an age. The law asks for no proof.', 74, 520, SEC, width=RR-L)
    d.line((L, 724, RR, 724), fill=INK, width=5)

    # the two passages
    t(L, 850, 'State staff on the bill, 2025', 96, 760)
    y = 894
    d.rectangle((L, y, RR, y+462), fill='#ffffff', outline=RULE, width=5)
    im.paste(passage('senate_report_page_15.png'), (L+44, y+40))
    im.paste(passage('senate_report_page_16.png'), (L+44, y+288))
    t(L, 1546, 'Governor Newsom, signing it, October 2025', 96, 760)
    y = 1590
    d.rectangle((L, y, RR, y+500), fill='#ffffff', outline=RULE, width=5)
    im.paste(passage('newsom_message_page_11.png'), (L+44, y+40))

    # one dot a member
    t(L, 2264, 'On the floor, nobody voted no', 96, 760)
    t(RR, 2264, 'one dot = one lawmaker, hollow = didn’t vote', 60, 520, SEC, a='r')
    step, r0 = 41.5, 17
    for i, (name, yes, no, out) in enumerate(floor_votes()):
        y = 2372+i*202
        t(L, y, name, 62, 600)
        t(RR, y, f'{yes} yes, {no} no', 74, 780, RUST, a='r')
        for k in range(yes+out):
            x, yy = L+r0+2+k*step, y+62
            box = (x-r0, yy-r0, x+r0, yy+r0)
            d.ellipse(box, fill=RUST if k < yes else PAPER, outline=RUST if k < yes else GRAY, width=6)
    y = 2936
    d.line((L, y, RR, y), fill=INK, width=4)
    foot = ('The law counts on a parent to type in a child’s age, and staff wrote that the user can’t change it later. The law asks nobody for an ID.',
            'Apple goes further: on a child’s new account in California, an adult has to confirm being 18 or older, and then the child’s birthday.',
            'A system that anybody may copy, change and pass on, like Linux, is exempt since a law signed in September 2026.',
            'Two votes that only waived a deadline had noes. The staff’s words come from the Assembly’s report of April 2025.',
            'Sources: Senate judiciary report for July 15, 2025, pages 15 and 16; Newsom’s message as the Senate privacy report for June 29, 2026 prints it,',
            'page 11; the legislature’s votes on AB 1043; Apple’s support page of December 29, 2026. Yellow added.')
    for j, s in enumerate(foot):
        t(L, y+76+j*68, s, 52, 500, SEC, width=RR-L)
    need(y+76+(len(foot)-1)*68 < H-24, 'the foot runs off the card')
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
