"""Cuts the two passages out of the print of the Congressional Record: python3 -IB build/crop_print.py FOLDER_WITH_THE_PDF [--write]. Needs pdftoppm. Without --write it compares the cut with the saved one."""
import subprocess
import sys
import tempfile
from pathlib import Path
from PIL import Image, ImageChops
CROPS = Path(__file__).resolve().parent/'crops'
PDF, PAGE, DPI, WIDTH = 'CREC-2026-09-16-pt1-PgS4747.pdf', 6, 1152, 172     # page 6 of the file is S4752, 1152 dots an inch are 16 a point
# left edge, top, bottom in points; the first passage runs over a column break, its two pieces are joined there
PIECES = {'the_reason.png': [(43.0, 708.8, 736.2), (220.0, 38.2, 109.0)], 'the_objection.png': [(397.0, 404.6, 431.2)]}


def cut(folder):
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(['pdftoppm', '-gray', '-r', str(DPI), '-f', str(PAGE), '-l', str(PAGE), str(Path(folder)/PDF), t+'/p'], check=True, stderr=subprocess.DEVNULL)
        Image.MAX_IMAGE_PIXELS = None
        with Image.open(next(Path(t).glob('p*'))) as page:
            for name, pieces in PIECES.items():
                parts = [page.crop([round(v*16) for v in (x, a, x+WIDTH, b)]) for x, a, b in pieces]
                im = Image.new('L', (WIDTH*16, sum(p.height for p in parts)), 255)
                y = 0
                for p in parts:
                    im.paste(p, (0, y))
                    y += p.height
                yield name, im


def same(folder):
    """The same print: in no block of one point by one point does the mean gray differ by 80 of 255 or more. A letter that is changed, moved or wiped out does."""
    for name, im in cut(folder):
        with Image.open(CROPS/name) as old:
            if old.size != im.size or ImageChops.difference(old.convert('L'), im).reduce(16).getextrema()[1] >= 80:
                return False
    return True


if __name__ == '__main__':
    if '--write' in sys.argv:
        for name, im in cut(sys.argv[1]):
            im.save(CROPS/name, optimize=True)
            print(name, im.size)
    else:
        print('the same print' if same(sys.argv[1]) else 'NOT the same print')
