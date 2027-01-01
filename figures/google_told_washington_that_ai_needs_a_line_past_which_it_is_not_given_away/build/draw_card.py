"""Draws CARD.png and two previews.  python3 -IB build/draw_card.py --write
The passage is the print of Google's letter, page 17: build/google_page_17.png holds its four lines as they stand
on the page. This program cuts them between the words and sets the pieces in shorter lines, so that they can be read
on a phone. Everything else is set from the words below and the fonts beside this file.
To cut the four lines out of the letter again:  python3 -IB build/draw_card.py --cut N0255.pdf  (needs pdftoppm)"""
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PRINT = HERE/'google_page_17.png'
W, H, L, R = 3000, 3170, 130, 2870
PAPER, INK, SEC, MUTED, RUST = '#faf9f5', '#141413', '#4a4843', '#6b675f', '#9a3e20'
EDGE, YELLOW = '#a39c8d', (255, 226, 122)
TITLE = ('Google wanted a line:', 'past it, AI isn’t given away.')
UNDER = 'Google’s letter to the Commerce Department, March 27, 2024, page 17'
WEIGHTS = 'The weights are the file that you download.'
PEOPLE = '239 comments came from people writing for themselves, not for a company or a group'
BARS = ((165, 'wanted open models kept open', INK), (19, 'wanted a binding limit on them', RUST))
REST = 'The other 55 asked clearly for neither.'
FOOT = ('The letter puts no number on the line, asks for no ban and warns against early limits (footnote 57).',
        'The passage is the letter’s own print, in shorter lines. Docket NTIA-2023-0009, comments sorted by us.')
# the cut: points on the page, 13 pixels to a point
K, X0, Y0, PITCH, WIDE = 13, 70, 148.8, 13.7717, 470
# each word of the sentence: the word, line of the print, left and right edge in points
WORDS = (('Labs', 0, 410.69, 433.89), ('and', 0, 436.43, 455.06), ('relevant', 0, 457.61, 497.21),
         ('domain', 0, 499.76, 536.82), ('experts', 1, 72.0, 109.8), ('should', 1, 112.34, 145.29),
         ('consult', 1, 147.84, 184.09), ('with', 1, 186.64, 207.88), ('governments', 1, 210.43, 276.3),
         ('to', 1, 278.85, 289.18), ('establish', 1, 291.72, 335.62), ('thresholds', 1, 338.17, 390.39),
         ('on', 1, 392.94, 405.55), ('the', 1, 408.1, 424.56), ('potential', 1, 427.1, 470.61),
         ('risks', 1, 473.16, 495.61), ('of', 1, 498.16, 508.71), ('open', 1, 511.26, 536.73),
         ('models,', 2, 72.0, 111.0), ('in', 2, 113.55, 122.21), ('order', 2, 124.75, 151.86), ('to', 2, 154.41, 164.73),
         ('inform', 2, 167.28, 199.83), ('release', 2, 202.38, 238.1), ('decisions—including', 2, 240.64, 342.02),
         ('thresholds', 2, 344.56, 396.79), ('beyond', 2, 399.34, 436.79), ('which', 2, 439.34, 468.71),
         ('the', 2, 471.26, 487.72), ('model', 2, 490.26, 521.5), ('weights', 3, 72.0, 110.86),
         ('should', 3, 113.41, 146.36), ('not', 3, 148.9, 165.47), ('be', 3, 168.02, 180.83),
         ('openly', 3, 183.37, 216.91), ('shared.', 3, 219.46, 255.91))
LINES = ('Labs and relevant domain experts', 'should consult with governments to', 'establish thresholds on the potential',
         'risks of open models, in order to', 'inform release decisions—including', 'thresholds beyond which the model',
         'weights should not be openly shared.')
MARKED = (5, 6)                         # the marked lines
STEP, PAD, SPACE = 188, 76, 2.7         # line distance and inner edge of the passage in pixels, a word space in points


def font(n, w, serif=False):
    f = ImageFont.truetype(HERE/'fonts'/('newsreader.woff2' if serif else 'inter.woff2'), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def cut(pdf):
    """four whole lines of page 17, nothing changed"""
    subprocess.run(['pdftoppm', '-r', str(72*K), '-f', '17', '-l', '17', '-x', str(X0*K), '-y', str(round(Y0*K)), '-W', str(WIDE*K),
                    '-H', str(round(4*PITCH*K)), '-gray', '-png', '-singlefile', str(pdf), str(PRINT.with_suffix(''))], check=True)


def passage():
    """the pieces of the print in seven lines, ink as a mask, with the width of each line"""
    with Image.open(PRINT) as im:
        ink = im.convert('L').point(lambda v: 255-v)
    left, out = list(WORDS), []
    for line in LINES:
        t, x = Image.new('L', (R-L, round(PITCH*K)), 0), 0
        for said in line.split():
            word, row, a, b = left.pop(0)
            if word != said:
                raise ValueError('not the words of the print: '+said)
            top = round(row*PITCH*K)
            box = (round((a-X0-.4)*K), top, round((b-X0+.4)*K), top+t.height)
            t.paste(ink.crop(box), (round(x), 0))
            x += (b-a+SPACE)*K
        out.append((t, round(x-SPACE*K)))
    if left:
        raise ValueError('words left over')
    return out


def draw():
    im = Image.new('RGB', (W, H), PAPER)
    g = ImageDraw.Draw(im)
    boxes = []

    def text(x, y, s, n, w, c, serif=False):
        """the ink, not the box, stands on the edge"""
        f = font(n, w, serif)
        t = Image.new('L', (3400, 500))
        ImageDraw.Draw(t).text((100, 300), s, font=f, anchor='ls', fill=255)
        x -= t.point(lambda v: 255*(v > 100)).getbbox()[0]-100
        b = g.textbbox((x, y), s, font=f, anchor='ls')
        if n < 44 or b[0] < L-20 or b[2] > R or b[3] > H-60:
            raise ValueError(f'out of bounds {s} {b}')
        if any(b[2] > o[0] and b[0] < o[2] and b[3] > o[1] and b[1] < o[3] for o in boxes):
            raise ValueError('overlap '+s)
        boxes.append(b)
        g.text((x, y), s, font=f, anchor='ls', fill=c)

    text(L, 290, TITLE[0], 208, 650, INK, True)
    text(L, 516, TITLE[1], 208, 650, INK, True)
    text(L, 668, UNDER, 68, 600, SEC)
    # the passage
    top = 726
    end = top+2*PAD-10+STEP*len(LINES)
    g.rectangle((L, top, R-1, end), fill='white', outline=EDGE, width=4)
    boxes.append((L, top, R, end))
    for i, (t, wide) in enumerate(passage()):
        y = top+PAD-20+i*STEP
        if L+PAD+wide > R-PAD/2:
            raise ValueError('line too wide')
        if i in MARKED:
            g.rectangle((L+PAD-16, y-8, L+PAD+wide+16, y+STEP-9+(12 if i == MARKED[-1] else 0)), fill=YELLOW)
        im.paste(INK, (L+PAD, y), t)
    text(L, end+84, WEIGHTS, 56, 450, SEC)
    # the comparison
    y = end+246
    text(L, y, PEOPLE, 68, 600, INK)
    y += 50
    for n, s, c in BARS:
        x = L+round(n*(1500/165))
        g.rectangle((L, y, x, y+104), fill=c)
        text(x+36, y+92, str(n), 124, 650, c, True)
        text(boxes[-1][2]+30, y+92, s, 60, 500, INK)
        y += 140
    text(L, y+50, REST, 56, 450, SEC)
    for k, s in enumerate(FOOT):
        text(L, H-178+k*68, s, 46, 450, MUTED)
    return im


def pictures():
    """the card and its two previews, as build/count.py asks for them"""
    im = draw()
    yield 'CARD.png', im
    for w in (390, 1000):
        yield f'preview{w}.png', im.resize((w, round(im.height*w/im.width)), Image.Resampling.LANCZOS)


if __name__ == '__main__':
    if '--cut' in sys.argv:
        cut(Path(sys.argv[sys.argv.index('--cut')+1]).resolve())
    if '--write' in sys.argv:
        for n, i in pictures():
            i.save(ROOT/n, optimize=True)
