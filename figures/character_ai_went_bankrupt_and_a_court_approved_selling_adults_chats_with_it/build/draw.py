"""Draws the two cards of this page from the files of this folder.
draw.py OUT.png             CARD.png: the passage of the sale order, from build/passage.png and build/passage_words.json
draw.py OUT.png 2           CARD__v2.png: the accounts, from tables/accounts.tsv
draw.py --cut ORDER.pdf     cuts the passage out of the court's PDF again (needs pdftoppm and pdftotext)"""
import csv
import functools
import html
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PAPER, INK, INK2, MUTED, LINE, ACC, ACCT, YELLOW = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', (255, 226, 122)
W, M, CW = 2000, 90, 1820
PAGE, DPI = 124, 400                                   # the page of the PDF, and how finely it is drawn
FIRST, LAST = 'The Buyer shall hold the chat content', 'permanently deleted.'
MARKED = 'The Buyer shall hold the chat content of adult users in segregated storage once it has custody of such data,'
PASSAGE = dict(
    top='Character.AI bankruptcy, order of December 22, 2026,\nExhibit C (document 405-3), page 5',
    below='The buyer will hold adults’ chats, locked until each user says yes',
    foot='Exception: what applicable law or legal process requires. If the user says no, or nothing for 36 months after closing, the chats are deleted.')
ACCOUNTS = dict(
    top='The chatbot that went bankrupt had about 190 million accounts',
    below='Character.AI user accounts worldwide, as the privacy\nombudsman reported to the bankruptcy court',
    foot='The sale order doesn’t say how many go to the buyer. It leaves out accounts known to be under 18, accounts whose age stays unverified, and accounts unused since January 1, 2023 (document 405-3, page 4). Source of the count: Oregon Department of Justice, December 22, 2026.')


@functools.lru_cache(64)
def font(name, size, *axes):
    f = ImageFont.truetype(str(HERE/'fonts'/name), size)
    f.set_variation_by_axes(list(axes))
    return f


def inter(size, weight=400):
    return font('inter.woff2', size, min(32, max(14, size)), weight)


def serif(size):
    return font('newsreader.woff2', size, 650, 72)


def wrap(text, f, width):
    out = []
    for para in text.split('\n'):
        cur = ''
        for w in para.split():
            t = (cur+' '+w).strip()
            if f.getlength(t) <= width:
                cur = t
            else:
                out.append(cur)
                cur = w
        out.append(cur)
    return out if max(map(f.getlength, out)) <= width else None


def lines(text, f, width):
    """as few lines as fit, and those as even as they get"""
    L, lo, hi = wrap(text, f, width), width*.5, width
    if len(L) > 1 and '\n' not in text:
        for _ in range(10):
            mid = (lo+hi)/2
            q = wrap(text, f, mid)
            if q and len(q) <= len(L):
                hi, L = mid, q
            else:
                lo = mid
    return L


class Card:
    def __init__(self):
        self.im = Image.new('RGB', (W, 9000), PAPER)
        self.d = ImageDraw.Draw(self.im)
        self.y = 78

    def text(self, t, f, fill, lh):
        for l in lines(t, f, CW):
            self.d.text((M, self.y), l, font=f, fill=fill)
            self.y += round(f.size*lh)

    def rule(self):
        self.d.rectangle([M, self.y, W-M, self.y+3], fill=LINE)
        self.y += 4

    def panel(self, im, bar=False, pad=30):
        w = CW-2*pad-(24 if bar else 0)
        im = im if im.width == w else im.resize((w, round(im.height*w/im.width)), Image.LANCZOS)
        h = im.height+2*pad
        self.d.rectangle([M, self.y, W-M, self.y+h], fill='white' if bar else im.getpixel((2, 2)), outline=LINE, width=4)
        if bar:
            self.d.rectangle([M, self.y, M+13, self.y+h], fill=ACC)
        self.im.paste(im, (M+pad+(24 if bar else 0), self.y+pad))
        self.y += h

    def done(self):
        return self.im.crop((0, 0, W, self.y+66))


# ---------- the passage
def same_line(ws):
    out = [[ws[0]]]
    for w in ws[1:]:
        if abs(w[2]-out[-1][-1][2]) < (w[4]-w[2])*.5 and w[1] >= out[-1][-1][1]:
            out[-1].append(w)
        else:
            out.append([w])
    return out


def mark(im, boxes):
    lay = Image.new('RGB', im.size, 'white')
    d = ImageDraw.Draw(lay)
    for b in boxes:
        d.rectangle([round(v) for v in b], fill=YELLOW)
    return ImageChops.multiply(im, lay)


def band(r):
    h = r[0][4]-r[0][2]
    return [r[0][1]-h*.15, min(w[2] for w in r), r[-1][3]+h*.15, max(w[4] for w in r)]


def touches(c, h):
    """a letter stands on the upper or lower border of a cut"""
    g = c.convert('L')
    w, t = g.size
    dark = max(60, g.resize((1, 1), Image.BOX).getpixel((0, 0))*.55)
    for y in (0, t-1):
        run, runs = 0, []
        for v in [g.getpixel((x, y)) for x in range(w)]+[255]:
            if v < dark:
                run += 1
            elif run:
                runs.append(run)
                run = 0
        if any(x < h*2 for x in runs):
            return True
    return False


def enlarge(im, ws, letter, width):
    """the marked words once more, out of the same picture of the page; only the line breaks are ours"""
    h0 = sorted(w[4]-w[2] for w in ws)[len(ws)//2]
    k, gap, L, cur, x = letter/h0, letter*.24, [], [], 0
    for w in ws:
        ww = (w[3]-w[1])*k
        if cur and x+gap+ww > width:
            L.append(cur)
            cur, x = [], 0
        cur.append(w)
        x += ww+(gap if x else 0)
    L.append(cur)
    lh = letter*1.22
    out, boxes = Image.new('RGB', (width, round(lh*len(L))), 'white'), []
    for i, l in enumerate(L):
        x, y, e = 8., lh*i+(lh-letter)/2, h0*.10
        for w in l:
            more = 0
            while True:
                c = im.crop([round(w[1]-e/2), round(w[2]-more), round(w[3]+e/2), round(w[4]+more)])
                if more >= h0*.12 or not touches(c, h0):
                    break
                more += max(1, round(h0*.03))
            c = c.resize((max(1, round(c.width*k)), max(1, round(c.height*k))), Image.LANCZOS)
            px, py = round(x-e/2*k), round(y-more*k)
            out.paste(ImageChops.darker(out.crop((px, py, px+c.width, py+c.height)), c), (px, py))
            end = x+(w[3]-w[1])*k
            x = end+gap
        boxes.append([0, lh*i+3, end+8, lh*(i+1)-3])
    return mark(out, boxes)


def passage():
    im = Image.open(HERE/'passage.png').convert('RGB')
    ws = json.loads((HERE/'passage_words.json').read_text(encoding='utf-8'))
    assert ' '.join(w[0] for w in ws) == MARKED
    c = Card()
    c.text(PASSAGE['top'], inter(60, 600), INK2, 1.2)
    c.y += 14
    c.rule()
    c.y += 40
    c.panel(mark(im, [band(r) for r in same_line(ws)]))
    c.y += 26
    c.panel(enlarge(im, ws, 112, CW-84), bar=True)
    c.y += 26+22
    c.text(PASSAGE['below'], serif(84), INK, 1.1)
    c.y += 14
    c.text(PASSAGE['foot'], inter(48), MUTED, 1.35)
    return c.done()


def cut(pdf):
    """writes build/passage.png and build/passage_words.json; the line above and the line below stay out"""
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(['pdftoppm', '-r', str(DPI), '-f', str(PAGE), '-l', str(PAGE), '-singlefile', pdf, t+'/p'], check=True)
        im = Image.open(t+'/p.ppm').convert('RGB')
    raw = subprocess.run(['pdftotext', '-bbox', '-f', str(PAGE), '-l', str(PAGE), pdf, '-'], check=True, capture_output=True, text=True).stdout
    ws = [(html.unescape(m[5]), *(float(v)*DPI/72 for v in m.groups()[:4])) for m in re.finditer(r'<word xMin="([\d.-]+)" yMin="([\d.-]+)" xMax="([\d.-]+)" yMax="([\d.-]+)">(.*?)</word>', raw)]

    def find(phrase):
        want = phrase.split()
        hit = [i for i in range(len(ws)) if [w[0] for w in ws[i:i+len(want)]] == want]
        assert len(hit) == 1, (phrase, hit)
        return hit[0], hit[0]+len(want)
    body = ws[find(FIRST)[0]:find(LAST)[1]]
    got = ws[slice(*find(MARKED))]
    h = sorted(w[4]-w[2] for w in body)[len(body)//2]
    x0, x1, y0, y1 = min(w[1] for w in body), max(w[3] for w in body), body[0][2], body[-1][4]
    above = max(w[4] for w in ws if w[4] <= y0+h*.3)
    under = min(w[2] for w in ws if w[2] >= y1-h*.3)
    h = min(w[4]-w[2] for w in got)
    box = [round(v) for v in (x0-h, max(y0-h*.35, above), x1+h, min(y1+h*.35, under))]
    im.crop(box).save(HERE/'passage.png', optimize=True)
    words = [[w[0], *(round(v-box[i % 2], 6) for i, v in enumerate(w[1:]))] for w in got]
    (HERE/'passage_words.json').write_text('[\n'+',\n'.join(json.dumps(w, ensure_ascii=False) for w in words)+'\n]\n', encoding='utf-8')
    return ' '.join(w[0] for w in body)


# ---------- the accounts
def numbers():
    with (ROOT/'tables/accounts.tsv').open(encoding='utf-8', newline='') as f:
        r = {r['what']: int(r['accounts']) for r in csv.DictReader(f, delimiter='\t')}
    return r['user accounts worldwide (about)'], r['minors (over)']


def accounts():
    whole, minors = numbers()
    rows = [('Thought to be minors', f'over {minors//10**6} million', minors, False), ('All other accounts', f'under about {(whole-minors)//10**6} million', whole-minors, True)]
    c = Card()
    c.text(ACCOUNTS['top'], serif(104), INK, 1.08)
    c.y += 16
    c.text(ACCOUNTS['below'], inter(50), INK2, 1.3)
    c.y += 24
    c.rule()
    c.y += 28
    fv = inter(58, 700)
    room = max(fv.getlength(r[1]) for r in rows)+30
    for label, shown, v, on in rows:
        c.text(label, inter(54, 600 if on else 500), ACCT if on else INK, 1.25)
        w = (CW-room)*v/max(r[2] for r in rows)
        c.y += 4
        c.d.rectangle([M, c.y, M+w, c.y+74], fill=ACC if on else INK2)
        c.d.text((M+w+22, c.y+37), shown, font=fv, fill=INK, anchor='lm')
        c.y += 74+34
    c.rule()
    c.y += 22
    c.text(ACCOUNTS['foot'], inter(48), MUTED, 1.32)
    return c.done()


CARDS = {'CARD.png': passage, 'CARD__v2.png': accounts}

if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1] == '--cut':
        print(cut(sys.argv[2]))
    elif len(sys.argv) in (2, 3) and not sys.argv[1].startswith('-') and sys.argv[2:] in ([], ['2']):
        (accounts if sys.argv[2:] else passage)().save(sys.argv[1])
    else:
        sys.exit(__doc__)
