"""Draws CARD.png and its two previews from the words below, the two cuts of page 11 and the fonts beside this file.  python3 -IB draw_card.py
With --cut FRAMEWORK.pdf it first cuts the two pieces out of the PDF again (needs pdftoppm)."""
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
W, H, L, R = 3000, 2990, 100, 2900
PAPER, PRINT, INK, SEC, MUTED, RUST, YELLOW = '#faf9f5', (240, 238, 230), '#141413', '#4a4843', '#6b675f', '#9a3e20', (255, 224, 102)
TITLE = ('Claude can be taken from you.', 'An AI that you own cannot.')
UNDER = 'Anthropic, the maker of Claude, lists options for lawmakers: Advanced AI Framework, June 2026, page 11'
PASSAGE = ('POSSIBLE APPROACHES TO ESTABLISHING AUTHORITY TO BLOCK OR DETER UNSAFE MODELS',
           'Where a violation has occurred, the Agency may pursue remedies including:',
           'Fines for deployment of models with inadequately mitigated risks.',
           'Prohibitions on deployment of further covered models until the developer corrects the violations.',
           'In extreme cases, requirements to restrict usage of, and access to, already-deployed models as needed to reduce catastrophic risks.')
WHO = 'Dario Amodei, CEO of Anthropic, July 27, 2026, on a risk of open models'
QUOTE = ('“once weights are released they cannot be withdrawn”',)
WEIGHTS = 'Weights: the file of an open-source AI, which you download and run on your own computer'
FOOT = ('An option for extreme cases, not a law. A law can still forbid you to use a model, and its maker can end new downloads.',
        'The framework doesn’t mention open models. Amodei: “Our position on open-weights models”, set in our type. Yellow is ours.')

DOTS = 490                                  # dots an inch: the print stands on the card in the size in which it was cut
S = DOTS/72
X0 = 93.4                                   # left edge of both cuts on page 11, in points; 3000 dots wide
CUTS = {'page11_heading.png': (231.5, 262.5), 'page11_remedies.png': (591.5, 730.5)}      # top and bottom, whole lines
MARKS = ((315.3, 696.4, 519.0, 711.6), (138.4, 714.4, 229.0, 729.6))                      # the yellow, in points of page 11


def font(n, w, serif=False):
    f = ImageFont.truetype(HERE/'fonts'/('newsreader.woff2' if serif else 'inter.woff2'), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def cut(pdf):
    for name, (top, end) in CUTS.items():
        subprocess.run(['pdftoppm', '-r', str(DOTS), '-f', '11', '-l', '11', '-singlefile', '-png', '-x', str(round(X0*S)), '-y', str(round(top*S)),
                        '-W', str(W), '-H', str(round((end-top)*S)), str(pdf), str(HERE/name[:-4])], check=True)


def marked(im, top):
    """Yellow instead of the page's own color under the key words; the letters stay as printed."""
    for a, b, c, d in MARKS:
        box = [round(v) for v in ((a-X0)*S, (b-top)*S, (c-X0)*S, (d-top)*S)]
        g = im.crop(box).convert('L')
        full = Image.new('RGB', (1, 1), PRINT).convert('L').getpixel((0, 0))
        im.paste(Image.merge('RGB', [g.point(lambda v, y=y: min(y, round(v*y/full))) for y in YELLOW]), box)
    return im


def draw():
    im = Image.new('RGB', (W, H), PAPER)
    g = ImageDraw.Draw(im)
    boxes = []

    def text(y, t, size, w, c, serif=False):
        f = font(size, w, serif)
        m = Image.new('L', (3600, 500))     # the ink, not the box, stands on the edge
        ImageDraw.Draw(m).text((100, 300), t, font=f, anchor='ls', fill=255)
        x = L-(m.point(lambda v: 255*(v > 100)).getbbox()[0]-100)
        b = g.textbbox((x, y), t, font=f, anchor='ls')
        if size < 44 or b[0] < L-20 or b[2] > R+4 or b[3] > H-50:
            raise ValueError(f'out of bounds {t} {b}')
        if any(b[2] > o[0] and b[0] < o[2] and b[3] > o[1] and b[1] < o[3] for o in boxes):
            raise ValueError('overlap '+t)
        boxes.append(b)
        g.text((x, y), t, font=f, anchor='ls', fill=c)

    text(262, TITLE[0], 204, 650, INK, True)
    text(482, TITLE[1], 204, 650, RUST, True)
    text(636, UNDER, 56, 500, SEC)
    top, end = 706, 2212
    g.rectangle((0, top, W, end), fill=PRINT)
    a, b = [Image.open(HERE/n).convert('RGB') for n in CUTS]
    y = top+64
    im.paste(a, (0, y))
    text(y+a.height+76, '[…]', 60, 500, MUTED)
    im.paste(marked(b, CUTS['page11_remedies.png'][0]), (0, end-60-b.height))
    text(2352, WHO, 56, 500, SEC)
    f = font(116, 560, True)
    x = L+f.getlength('“')                  # yellow under the words, not under the quotation marks
    g.rectangle((x-8, 2404, x+f.getlength(QUOTE[0][1:-1])-8, 2552), fill=YELLOW)
    text(2514, QUOTE[0], 116, 560, INK, True)
    text(2662, WEIGHTS, 56, 500, SEC)
    text(H-150, FOOT[0], 47, 450, MUTED)
    text(H-80, FOOT[1], 47, 450, MUTED)
    return im


def pictures():
    im = draw()
    yield 'CARD.png', im
    for w in (390, 1000):
        yield f'preview{w}.png', im.resize((w, round(im.height*w/im.width)), Image.Resampling.LANCZOS)


if __name__ == '__main__':
    if sys.argv[1:2] == ['--cut']:
        cut(Path(sys.argv[2]))
    for name, im in pictures():
        im.save(HERE.parent/name, optimize=True)
