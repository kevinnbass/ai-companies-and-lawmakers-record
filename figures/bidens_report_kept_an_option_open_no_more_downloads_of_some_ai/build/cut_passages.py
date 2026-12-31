"""Cuts the two passages of the card out of the report and writes down where each word stands.
python3 -IB build/cut_passages.py NTIA.pdf   (needs pdftoppm and pdftotext of poppler)
Whole lines of the print, nothing changed in them. The lines beside and above are not in the cut."""
import csv, html, re, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image
ROOT = Path(__file__).resolve().parent.parent
# name, page of the PDF, dots an inch, left and right edge of the column in points, first and last words of the cut
CUTS = (('page45', 47, 742, 304, 562, 'One broad category', 'of risk. There are'),
        ('page36', 38, 576, 34, 293, 'This Report analyzes', 'models at this time.'))


def main(pdf):
    out = []
    for name, page, dpi, x0, x1, first, last in CUTS:
        s = subprocess.run(['pdftotext', '-bbox-layout', '-f', str(page), '-l', str(page), pdf, '-'], check=True, capture_output=True, text=True).stdout
        lines = []
        for body in re.findall(r'<line [^>]*>(.*?)</line>', s, re.S):
            w = [(*map(float, m[:4]), html.unescape(m[4])) for m in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)</word>', body)]
            if x0 <= w[0][0] and w[-1][2] <= x1:
                lines.append(w)
        lines.sort(key=lambda l: l[0][1])
        said = [' '.join(w[4] for w in l) for l in lines]
        a, = [i for i, t in enumerate(said) if t.startswith(first)]
        b, = [i for i, t in enumerate(said) if t.startswith(last)]
        lines = lines[a:b+1]
        k = dpi/72
        left, top = round(x0*k), round((lines[0][0][1]+.6)*k)
        size = round((x1-x0)*k), round((lines[-1][0][3]-.6)*k)-top
        with tempfile.TemporaryDirectory() as d:
            subprocess.run(['pdftoppm', '-r', str(dpi), '-f', str(page), '-l', str(page), '-x', str(left), '-y', str(top), '-W', str(size[0]), '-H', str(size[1]), '-gray', '-png', '-singlefile', pdf, d+'/c'], check=True)
            Image.open(d+'/c.png').convert('L').save(ROOT/'build/crops'/(name+'.png'), optimize=True)
        for n, l in enumerate(lines, 1):
            for w in l:
                out.append([name, n, round(w[0]*k)-left, round(w[1]*k)-top, round(w[2]*k)-left, round(w[3]*k)-top, w[4]])
    with (ROOT/'tables/the_passages.tsv').open('w', encoding='utf-8', newline='') as f:
        c = csv.writer(f, delimiter='\t', quoting=csv.QUOTE_NONE, lineterminator='\n')
        c.writerow(['cut', 'line', 'x0', 'y0', 'x1', 'y1', 'word'])
        c.writerows(out)


if __name__ == '__main__':
    main(sys.argv[1])
