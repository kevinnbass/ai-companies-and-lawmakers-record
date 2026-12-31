"""Draws CARD.png and two previews from the words below and the fonts in build/fonts.  python3 -IB build/draw_card.py --write [folder]
After an emergency shutdown: one "off" for what the maker runs itself, an "on" for every copy that other people run. The number of "on" is no count."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
W, H, L, R = 3000, 2950, 130, 2870
PAPER, INK, SEC, MUTED, RUST = '#faf9f5', '#141413', '#4a4843', '#77736a', '#9a3e20'
TITLE = ('AI makers can’t shut down your copy.', 'A California bill doesn’t say so.')
UNDER = 'The state’s own report did, three weeks before this emergency shutdown bill.'
WHEN = 'After an emergency shutdown'
OWN = 'what the maker runs itself'
COPIES = 'copies that people downloaded'
FOOT = ('A drawing, not a count. SB 13, only a bill, doesn’t say if it means these copies. Another bill, AB 1, draws the line.',
        'Sources: California Government Operations Agency, Nov. 16, 2026, page 10; SB 13 as introduced, Dec. 7, 2026.')
COLS, ROWS, SIZE, STEP = 10, 7, 212, 206      # the field: "off" stands above ROWS rows of "on"
TOP, LAST, LABEL, GAP = 1070, 4, 100, 64       # line of "off", words in the last row, size of the two labels and their distance


def font(n, w, serif=False):
    f = ImageFont.truetype(HERE/'fonts'/('newsreader.woff2' if serif else 'inter.woff2'), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def ink(s, f):
    """left and right edge of the ink of s, seen from its starting point"""
    t = Image.new('L', (3600, 900))
    ImageDraw.Draw(t).text((200, 600), s, font=f, anchor='ls', fill=255)
    b = t.point(lambda v: 255*(v > 100)).getbbox()
    return b[0]-200, b[2]-200


def draw():
    im = Image.new('RGB', (W, H), PAPER)
    g = ImageDraw.Draw(im)
    boxes = []

    def text(x, y, s, n, w, c, serif=False):
        """the ink, not the box, stands on x"""
        f = font(n, w, serif)
        a, b = ink(s, f)
        box = g.textbbox((x-a, y), s, font=f, anchor='ls')
        if n < 44 or x < L or x+b-a > R+1 or box[3] > H-60:
            raise ValueError(f'out of bounds: {s} {x+b-a}')
        if any(box[2] > o[0] and box[0] < o[2] and box[3] > o[1] and box[1] < o[3] for o in boxes):
            raise ValueError('overlap: '+s)
        boxes.append(box)
        g.text((x-a, y), s, font=f, anchor='ls', fill=c)
        return x+b-a

    text(L, 280, TITLE[0], 161, 650, INK, True)
    text(L, 464, TITLE[1], 161, 650, RUST, True)
    text(L, 598, UNDER, 70, 450, SEC)
    text(L, 806, WHEN, 64, 450, SEC)
    a, b = ink('on', font(SIZE, 500, True))
    cell = [L+round(c*(R-L-(b-a))/(COLS-1)) for c in range(COLS)]
    end = text(L, TOP, 'off', SIZE, 700, INK, True)
    text(end+GAP, TOP, OWN, LABEL, 650, INK, True)
    for r in range(1, ROWS+1):
        for x in cell if r < ROWS else cell[:LAST]:
            text(x, TOP+r*STEP, 'on', SIZE, 500, RUST, True)
    text(cell[LAST-1]+b-a+GAP, TOP+ROWS*STEP, COPIES, LABEL, 650, RUST, True)
    text(L, H-172, FOOT[0], 46, 450, MUTED)
    text(L, H-104, FOOT[1], 46, 450, MUTED)
    return im


def pictures():
    im = draw()
    yield 'CARD.png', im
    for w in (390, 1000):
        yield f'preview{w}.png', im.resize((w, round(im.height*w/im.width)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    to = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE.parent if HERE.name == 'build' else HERE
    for name, picture in pictures():
        picture.save(to/name, optimize=True)
