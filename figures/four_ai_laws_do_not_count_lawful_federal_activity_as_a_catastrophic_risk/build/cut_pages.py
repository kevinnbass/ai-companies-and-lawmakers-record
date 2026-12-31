"""cut_pages.py PAPERS OUT : cuts the lines out of the four laws and marks the same words yellow. PAPERS holds the files named in sources.tsv; needs pdftoppm and, for California's web page, Playwright with Chromium."""
import json
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageChops
Z = 600/72
# state, part, file, page, the cut in points, the marked words in points
CUTS = [('new_york', 'a', 'NY_S8828.pdf', 3, (77, 138.1, 537, 161), (243.8, 138.1, 344.6, 148)),
        ('new_york', 'b', 'NY_S8828.pdf', 3, (89, 193, 411, 207.4), (124.1, 194.9, 382.6, 206.2)),
        ('illinois', 'a', 'IL_PA104-0538.pdf', 2, (86, 338, 534, 378), (269.3, 339.6, 390.8, 353.6)),
        ('illinois', 'b', 'IL_PA104-0538.pdf', 2, (144, 477.6, 494, 493.6), (175, 479, 463.4, 492.7)),
        ('connecticut', 'a', 'CT_PA26-15.pdf', 3, (113, 674.6, 499, 691.6), (242.9, 676, 333.5, 690.6)),
        ('connecticut', 'b', 'CT_PA26-15.pdf', 4, (113, 160.6, 358.5, 178.4), (117, 162.2, 337.8, 177))]


def mark(im, box):
    b = tuple(round(v) for v in box)
    im.paste(ImageChops.multiply(im.crop(b), Image.new('RGB', (b[2]-b[0], b[3]-b[1]), '#ffe27a')), b)
    return im


def california(page, out):
    from playwright.sync_api import sync_playwright
    find = '''t=>{const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){const i=n.data.indexOf(t);if(i>=0){
      const r=document.createRange();r.setStart(n,i);r.setEnd(n,i+t.length);const q=r.getBoundingClientRect(),p=document.createRange();p.selectNodeContents(n);const s=p.getBoundingClientRect();
      return {q:[q.left,q.top+scrollY,q.right,q.bottom+scrollY],p:[s.left,s.top+scrollY,s.right,s.bottom+scrollY]}}}}'''
    with sync_playwright() as pw:
        b = pw.chromium.launch(args=['--no-sandbox'])
        g = b.new_context(viewport={'width': 560, 'height': 1200}, device_scale_factor=8, offline=True).new_page()
        g.goto(page.resolve().as_uri())
        for part, words in (('a', 'does not include'), ('b', 'Lawful activity of the federal government')):
            k = next(x for x in [g.evaluate(find, ('(2) “Catastrophic risk” ' if part == 'a' else '')+words)] if x)
            q = g.evaluate(find.replace('indexOf(t);if(i>=0){', "indexOf(t);if(i>=0&&n.data.includes('Catastrophic risk” does')){") if part == 'a' else find, words)['q']
            x0, y0, x1, y1 = k['p']
            c = dict(x=x0-5, y=y0-2, width=x1-x0+10, height=y1-y0+4)
            g.screenshot(path=out/f'california_{part}.png', full_page=True, clip=c)
            im = Image.open(out/f'california_{part}.png').convert('RGB')
            mark(im, [8*(q[0]-c['x']-1), 8*(q[1]-c['y']), 8*(q[2]-c['x']+1), 8*(q[3]-c['y'])]).save(out/f'california_{part}.png')
        b.close()


if __name__ == '__main__':
    papers, out = Path(sys.argv[1]), Path(sys.argv[2])
    for state, part, f, n, c, m in CUTS:
        raw = subprocess.run(['pdftoppm', '-r', '600', '-f', str(n), '-l', str(n), '-png', str(papers/f)], capture_output=True, check=True).stdout
        import io
        im = Image.open(io.BytesIO(raw)).convert('RGB').crop(tuple(round(v*Z) for v in c))
        mark(im, [(m[0]-c[0]-1)*Z, (m[1]-c[1])*Z, (m[2]-c[0]+1)*Z, (m[3]-c[1])*Z]).save(out/f'{state}_{part}.png')
    california(papers/'CA_SB53.html', out)
