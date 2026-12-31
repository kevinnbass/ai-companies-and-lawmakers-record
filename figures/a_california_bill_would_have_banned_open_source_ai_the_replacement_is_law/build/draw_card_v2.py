"""Draws CARD.png: the sentence of California's law on who has to mark AI pictures, with the words that went out in 2026 struck.
The struck words are not typed here: they are the difference between the law of 2024 and the law of 2026 in the_steps.tsv.
Needs Pillow: python3 -B draw_card.py"""
import csv, difflib
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
D = Path(__file__).resolve().parent
PAGE = (D.parent/'tables/the_steps.tsv').is_file()   # in the page's folder: build/draw_card.py, table in tables/, pictures one up
TABLE, OUT = (D.parent/'tables/the_steps.tsv', D.parent) if PAGE else (D/'the_steps.tsv', D)
W, H, L, R = 3000, 3020, 130, 2870
paper, ink, dark, sec, muted, rule, rust = '#faf9f5', '#141413', '#33312d', '#4a4843', '#77736a', '#d9d3c5', '#a83a1c'
LINES = ['a person that creates, codes, or', 'otherwise produces a generative', 'artificial intelligence system that',
         'has over 1,000,000', 'monthly visitors or users and', 'is publicly accessible within the', 'geographic boundaries of the state']


def font(n, w, serif=True):
    f = ImageFont.truetype(D/'fonts'/('newsreader.woff2' if serif else 'inter.woff2'), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def struck():
    """the law of 2024, word by word, and for each word whether the law of 2026 lost it"""
    with TABLE.open(encoding='utf-8', newline='') as f:
        law = {r['day']: r['words'].split() for r in csv.DictReader(f, delimiter='\t')}
    old, new = law['2024-09-19'], law['2026-09-30']
    ops = [o for o in difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes() if o[0] != 'equal']
    if len(ops) != 1 or ops[0][0] != 'delete':
        raise ValueError('the two laws differ by more than one deletion: '+str(ops))
    a, b = ops[0][1:3]
    if ' '.join(old[:a]+old[b:]) != ' '.join(new) or ' '.join(LINES).split() != old:
        raise ValueError('the sentence on the card is not the sentence of the law')
    return [a <= i < b for i in range(len(old))]


def draw():
    gone = struck()
    im = Image.new('RGB', (W, H), paper)
    g = ImageDraw.Draw(im)

    def text(x, y, s, f, c):
        b = g.textbbox((x, y), s, font=f, anchor='ls')
        if b[0] < L-14 or b[2] > R+14 or b[3] > H-50:
            raise ValueError('out of the card: '+s+str(b))
        g.text((x, y), s, font=f, fill=c, anchor='ls')
        return b

    text(L-6, 300, 'California can now sue', font(224, 680), ink)
    f = font(224, 680)
    b = text(L-6, 536, 'a student for $', f, ink)
    text(b[2]-16, 536, '5,000 a day', f, ink)   # the font leaves too wide a gap after the dollar sign
    text(L, 706, 'if a homemade AI doesn’t mark its pictures.', font(104, 460), sec)
    g.line((L, 830, R, 830), fill=rule, width=4)
    text(L, 942, 'Who must add the mark, in the law’s words. The struck ones went out on Sept. 30, 2026.', font(60, 480, False), sec)

    y, i = 1190, 0
    for s in LINES:
        n = len(s.split())
        out = gone[i:i+n]
        if len(set(out)) != 1:
            raise ValueError('a line is half struck: '+s)
        big = '1,000,000' in s
        size = 318 if big else 164
        y += 122 if big else 0
        b = text(L-(8 if big else 0), y, s, font(size, 560 if big else 420), rust if out[0] else dark)
        if out[0]:
            m = y-round(size*.235)
            g.line((L-24, m, b[2]+24, m), fill=rust, width=22 if big else 14)
        y += 212
        i += n
    text(L, H-110, 'The mark is due only “to the extent it is technically feasible”. California laws SB 942 (Sept. 19, 2024), SB 1000 (Sept. 30, 2026).',
         font(46, 430, False), muted)
    return im


def pictures():
    im = draw()
    yield 'CARD.png', im
    for w in (390, 1000):
        yield f'preview{w}.png', im.resize((w, round(H*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__':
    for name, im in pictures():
        im.save(OUT/name, optimize=True)
