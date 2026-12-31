"""Draws CARD.png and two previews: what you type goes over to somebody else's computers and comes back as an answer; the AI stays there.
It uses only this page's own folder: build/fonts and tables/the_words.tsv. python3 -IB build/draw_card.py --write"""
import csv, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, R, SS = 3000, 2980, 130, 2870, 3
paper, ink, sec, muted, rust, bright = '#faf9f5', '#141413', '#4a4843', '#77736a', '#9a3e20', '#c8603f'
TITLE = ('Biden’s report kept an option open:', 'no more downloads of some AI')
EDGE, TOP, END = 1190, 720, 2390              # the black field: somebody else's computers, open to the right
OUT, BACK, TURN, THICK = 1190, 2010, 2280, 30  # the line: out, back, where it turns, how thick
QUOTES = ('allowing public access only to hosted models.', 'at this time.', 'certain classes', 'substantially outweigh')


def need(ok, what):
    if not ok:
        raise ValueError(what)


def font(n, w, serif=False):
    f = ImageFont.truetype(ROOT/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2'), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def draw():
    with (ROOT/'tables/the_words.tsv').open(encoding='utf-8', newline='') as f:
        said = [r['words'] for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE)]
    for q in QUOTES:
        need(any(q in s for s in said), 'not in the table: '+q)
    big = Image.new('RGB', (W*SS, H*SS), paper)
    b = ImageDraw.Draw(big)
    b.rectangle((EDGE*SS, TOP*SS, W*SS, END*SS-1), fill=ink)

    def loop(c):
        t, r, m = THICK/2, (BACK-OUT)/2, (OUT+BACK)/2
        for y, x in ((OUT, L), (BACK, L+50)):
            c.rectangle((x*SS, round((y-t)*SS), TURN*SS, round((y+t)*SS)-1), fill=255)
        c.arc([round(v*SS) for v in (TURN-r-t, m-r-t, TURN+r+t-1/SS, m+r+t-1/SS)], -90, 90, fill=255, width=THICK*SS)
        c.polygon([(round(x*SS), round(y*SS)) for x, y in ((L, BACK), (L+70, BACK-40), (L+70, BACK+40))], fill=255)
    mask = Image.new('L', big.size, 0)
    loop(ImageDraw.Draw(mask))
    big.paste(rust, (0, 0, EDGE*SS, H*SS), mask.crop((0, 0, EDGE*SS, H*SS)))
    big.paste(bright, (EDGE*SS, 0, W*SS, H*SS), mask.crop((EDGE*SS, 0, W*SS, H*SS)))
    im = big.resize((W, H), Image.Resampling.LANCZOS)
    g = ImageDraw.Draw(im)

    def text(x, y, s, n, w=450, c=ink, serif=False):
        f = font(n, w, serif)
        q = g.textbbox((x, y), s, font=f, anchor='ls')
        need(n >= 44 and q[0] >= L-14 and q[2] <= R+14 and q[3] <= H-60, 'out of the card: '+s+str(q))
        g.text((x, y), s, font=f, fill=c, anchor='ls')

    text(L, 270, TITLE[0], 170, 640, ink, True)
    text(L, 456, TITLE[1], 170, 640, rust, True)
    text(L, 586, 'U.S. Commerce Department, July 2024. The report advised against limits “at this time.”', 64, 420, sec)
    x = EDGE+100
    text(L, 860, 'Your computer', 64, 600)
    text(x, 860, 'Somebody else’s computers', 64, 600, paper)
    text(L, OUT-82, 'You type', 132, 640, ink, True)
    text(L, 2220, 'It answers', 132, 640, ink, True)
    text(x-10, 1727, 'The AI', 390, 640, paper, True)
    text(x-3, 2220, 'The file stays with them.', 132, 640, paper, True)
    text(L, 2592, 'The report’s words: “allowing public access only to hosted models.”', 82, 560, ink, True)
    text(L, 2768, 'Only for “certain classes” of powerful models, and only if the risks “substantially outweigh” the benefits.', 48, 420, muted)
    text(L, 2838, 'Source: NTIA, “Dual-Use Foundation Models with Widely Available Model Weights,” pages 36, 40 and 45.', 48, 420, muted)
    return im


def pictures():
    im = draw()
    yield 'CARD.png', im
    for w in (390, 1000):
        yield f'preview{w}.png', im.resize((w, round(im.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__':
    if '--write' in sys.argv:
        for n, i in pictures():
            i.save(ROOT/n)
