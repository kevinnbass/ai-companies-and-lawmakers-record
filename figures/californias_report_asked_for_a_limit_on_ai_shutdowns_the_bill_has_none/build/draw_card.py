"""Draws CARD.png and two previews from the words below, build/report_page10.png and the fonts in build/fonts.
python3 -IB build/draw_card.py --write [folder]
python3 -IB build/draw_card.py --cut REPORT.pdf    cuts build/report_page10.png out of the report again (needs pdftoppm)"""
import csv
import subprocess
import sys
import tempfile
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
W, L, R = 3000, 90, 2910
PAPER, INK, SEC, MUTED, RUST, YELLOW, RULE = '#faf9f5', '#141413', '#4a4843', '#6b6860', '#9a3e20', '#ffe27a', '#cfcabd'
TITLE = ('Makers can’t shut down downloaded AI.', 'A California bill doesn’t say so.')
UNDER = 'The state’s own report did, three weeks before the bill.'
REPORT = ('The report', 'California Government Operations Agency, to the governor, November 16, 2026, page 10')
BILL = ('The bill', 'SB 13 by State Senator Jerry McNerney, December 7, 2026, section 8898.11(a)')
FOOT = ('SB 13 is only a bill and doesn’t say if it means copies that others run. AB 1, another bill, limits its shutdown to what the maker controls.',
        'Sources: “AI Safety in 2026 and Beyond”, cut from the PDF; SB 13 as introduced, set in our type. Yellow marks are ours.')
# the print: six whole lines of the report's page 10 (sheet 11), in points of the page
CUT, SCALE, SHEET = (70, 110.5, 539, 228.2), (R-L)/464.1, 11
MARKS = ((389.2, 480.8, 170.55), (72, 534.2, 190.26), (72, 143.3, 209.97))      # left, right, top of the words marked yellow
SAID = 'shut down and contain its frontier models in an emergency,'


def font(n, w, serif=False):
    f = ImageFont.truetype(HERE/'fonts'/('newsreader.woff2' if serif else 'inter.woff2'), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def cut(pdf):
    """the page at 800 dots an inch, the six lines out of it, brought to the size of the card"""
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(['pdftoppm', '-f', str(SHEET), '-l', str(SHEET), '-r', '800', '-gray', '-png', str(pdf), t+'/p'], check=True)
        page = Image.open(next(Path(t).glob('*.png'))).convert('L')
    x0, y0, x1, y1 = CUT
    box = [v*800/72 for v in CUT]
    size = (round((x1-x0)*SCALE), round((y1-y0)*SCALE))
    page.resize(size, Image.Resampling.LANCZOS, box=box).save(HERE/'report_page10.png', optimize=True)


def draw():
    im = Image.new('RGB', (W, 3600), PAPER)
    g = ImageDraw.Draw(im)

    def text(x, y, s, n, w, c, serif=False):
        f = font(n, w, serif)
        if n < 44 or x+f.getlength(s) > R+4:
            raise ValueError(f'out of bounds: {s} {x+f.getlength(s)}')
        g.text((x, y), s, font=f, anchor='ls', fill=c)
        return x+f.getlength(s)

    def label(y, two):
        end = text(L, y, two[0], 62, 700, INK)
        text(end+34, y, two[1], 54, 450, SEC)

    text(L-4, 180, TITLE[0], 146, 650, INK, True)
    text(L-4, 338, TITLE[1], 146, 650, RUST, True)
    text(L, 440, UNDER, 64, 450, SEC)

    # the report: a strip of its page, from edge to edge
    top = 512
    with Image.open(HERE/'report_page10.png') as p:
        printed = p.convert('RGB')
    at = top+290
    bottom = at+printed.height+166
    g.rectangle((0, top, W, bottom), fill='white')
    g.line((0, top, W, top), fill=RULE, width=4)
    g.line((0, bottom, W, bottom), fill=RULE, width=4)
    label(top+158, REPORT)
    marks = Image.new('RGB', printed.size, 'white')
    for a, b, y in MARKS:
        m = ImageDraw.Draw(marks)
        m.rectangle([round((a-CUT[0]-1)*SCALE), round((y+.6-CUT[1])*SCALE), round((b-CUT[0]+1)*SCALE), round((y+17.4-CUT[1])*SCALE)], fill=YELLOW)
    im.paste(ImageChops.multiply(printed, marks), (L-round(2*SCALE), at))

    # the bill, in our type
    y = bottom+108
    label(y, BILL)
    with (HERE.parent/'tables'/'the_words.tsv').open(encoding='utf-8', newline='') as f:
        words = next(r['words'] for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE) if r['id'] == 'sb13')
    n, step = 67, 96
    f = font(n, 450, True)
    lines, line = [], ''
    for w in words.split():
        if w == 'shut' or f.getlength((line+' '+w).strip()) > R-L:      # the marked words stay on one line
            lines.append(line)
            line = w
        else:
            line = (line+' '+w).strip()
    lines.append(line)
    whole = '\n'.join(lines)
    a = whole.replace('\n', ' ').index(SAID)
    b = a+len(SAID)
    y += 110
    pos = 0
    for line in lines:
        s, e = max(a, pos), min(b, pos+len(line))
        if s < e:
            g.rectangle((L+f.getlength(line[:s-pos])-8, y-61, L+f.getlength(line[:e-pos])+8, y+22), fill=YELLOW)
        text(L, y, line, n, 450, INK, True)
        pos += len(line)+1
        y += step
    y += 22
    text(L, y, FOOT[0], 44, 450, MUTED)
    text(L, y+64, FOOT[1], 44, 450, MUTED)
    if 2*(bottom-top) < y+130:
        raise ValueError(f'the report takes less than half of the card: {bottom-top} of {y+130}')
    return im.crop((0, 0, W, y+64+66))


def pictures():
    im = draw()
    yield 'CARD.png', im
    for w in (390, 1000):
        yield f'preview{w}.png', im.resize((w, round(im.height*w/im.width)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--cut' in sys.argv:
    cut(Path(sys.argv[2]))
elif __name__ == '__main__' and '--write' in sys.argv:
    to = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE.parent if HERE.name == 'build' else HERE
    for name, picture in pictures():
        picture.save(to/name, optimize=True)
