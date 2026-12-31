"""Draws CARD.png and two previews: eight bills, each with its number, its sponsor and its own words. Needs Pillow: python3 -B build/draw_card.py --write"""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, L, R, Q = 3000, 130, 2870, 800
paper, ink, sec, muted, rule, yellow = '#faf9f5', '#141413', '#4a4843', '#77736a', '#d9d4c7', '#ffe27a'

# The words of each bill in its own order. " ... " marks words left out, [ ] marks the yellow, | ends a line.
WORDS = {
    'S. 5471': 'an overview of [how often the model refuses]|[a prohibited prompt]',
    'H.R. 9619': 'assess the artificial intelligence chatbot for|the risk of any covered harm, [emotional]|[dependence], or compulsive usage',
    'S. 6004': 'submit and [carry out a plan] ... to [remediate the]|[risk] that was the basis for the directive',
    'H.R. 11453': '[monitor] relevant capabilities, [misuse], and|incidents, and safeguard performance',
    'S. 5856': 'comply with the frontier ... safety compliance|plan ... including each ... [pause condition]',
    'H.R. 9925': 'ongoing assessment of the adequacy of the very|large frontier developer’s ... [mitigation of]|[detected risks]',
    'S. 2937': 'any deliberate change ... that ... [was not authorized]|[or reasonably anticipated by the developer]',
    'S. 5493': 'No person may ... release ... an artificial|intelligence system ... that [may be foreseeably]|[modified] to produce artificial superintelligence',
}
# Ours, small and gray, where the bill's words alone don't say what they are about.
NOTES = {
    'S. 6004': 'The directive is a temporary halt over national security.',
    'S. 2937': 'If only such a change causes the harm, the developer isn’t strictly liable.',
}


@lru_cache(None)
def font(n, w, serif=False):
    f = ImageFont.truetype(ROOT/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2'), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def bills():
    with (ROOT/'tables/the_bills.tsv').open(encoding='utf-8', newline='') as f:
        b = list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
    if [r['bill'] for r in b] != list(WORDS):
        raise ValueError('the title says eight, in the order of the table')
    return b


def quoted(bill):
    """The words on the card without the marks, for the check and the alt text."""
    return ' '.join(WORDS[bill].replace('[', '').replace(']', '').replace('|', ' ').split())


def draw():
    im = Image.new('RGB', (W, 3600), paper)
    g = ImageDraw.Draw(im)

    def text(x, y, s, n, w=450, c=ink, serif=False):
        f = font(n, w, serif)
        b = g.textbbox((x, y), s, font=f, anchor='ls')
        if n < 44 or b[0] < L-14 or b[2] > R+6:
            raise ValueError('out of the card: '+s+str(b))
        g.text((x, y), s, font=f, fill=c, anchor='ls')
        return x+f.getlength(s)

    def passage(x, y, line, n):
        f = font(n, 500, True)
        parts, on = [], False
        for piece in line.replace(']', '[').split('['):
            parts.append((piece.replace(' ... ', ' … ').replace(' ...', ' …'), on))
            on = not on
        at = x
        for i, (s, on) in enumerate(parts):
            if on:
                gap = 0 if parts[i+1][0].startswith(',') else 8
                g.rectangle((at-8, y-round(n*.76), at+f.getlength(s)+gap, y+round(n*.27)), fill=yellow)
            at += f.getlength(s)
        at = x
        for s, on in parts:
            if s:
                text(at, y, s, n, 500, ink, True)
            at += f.getlength(s)

    text(L, 270, 'Eight AI bills get harder to obey', 172, 640, ink, True)
    text(L, 450, 'once people download the AI.', 172, 640, ink, True)
    text(L, 572, 'On your computer, you can change the AI, and its maker can’t watch, fix or stop it without you.', 64, 450, sec)

    n, lead, y = 92, 108, 650
    for b in bills():
        lines = WORDS[b['bill']].split('|')
        g.line((L, y, R, y), fill=rule, width=4)
        y += 108
        text(L, y, b['bill'], 92, 700)
        text(L, y+78, b['sponsor_and_party'], 56, 450, sec)
        for i, s in enumerate(lines):
            passage(Q, y+i*lead, s, n)
        y += (len(lines)-1)*lead+66
        if b['bill'] in NOTES:
            text(Q, y+22, NOTES[b['bill']], 52, 430, sec)
            y += 62
    g.line((L, y, R, y), fill=rule, width=4)
    text(L, y+92, 'None of the eight is a ban on open-source AI, and none is law. What counts as harder is our reading.', 52, 560, ink)
    text(L, y+162, 'One rule from each bill, as introduced, September 29, 2025, to December 16, 2026. Words from congressional bills, set in our type.', 44, 430, muted)
    if y+230 > W*1.2:
        raise ValueError('too tall: '+str(y+230))
    return im.crop((0, 0, W, y+230))


def pictures():
    c = draw()
    return [('CARD.png', c)]+[(f'preview{w}.png', c.resize((w, round(c.height*w/W)), Image.Resampling.LANCZOS)) for w in (1000, 390)]


if __name__ == '__main__' and '--write' in sys.argv:
    for name, im in pictures():
        im.save(ROOT/name)
