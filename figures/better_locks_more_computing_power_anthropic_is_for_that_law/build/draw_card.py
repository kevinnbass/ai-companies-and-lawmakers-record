"""Draws CARD.png and two previews: Anthropic on a law that ties computing power to security, and what that means for an open model."""
import csv, sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, R = 3000, 3750, 86, 2914
paper, ink, sec, muted, rule = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0'
rust, yellow, soft = '#9a3e20', '#ffeb89', '#efeadf'


def table(n):
    with (ROOT/'tables'/(n+'.tsv')).open(encoding='utf8') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def need(ok, what):
    if not ok:
        raise ValueError(what)


@lru_cache(None)
def font(n, w, serif):
    f = ImageFont.truetype(ROOT/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2'), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def draw():
    im = Image.new('RGB', (W, H), paper)
    g = ImageDraw.Draw(im)
    boxes = []
    words = ' '.join(r['words'] for r in table('the_words'))

    def text(x, y, s, n, w=550, c=ink, serif=False, align='l', limit=None):
        while True:
            f = font(n, w, serif)
            b = g.textbbox((x, y), s, font=f, anchor=align+'s')
            if not limit or b[2]-b[0] <= limit:
                break
            n -= 1
        need(n >= 40 and b[0] >= 0 and b[1] >= 0 and b[2] <= W and b[3] <= H, 'text bounds '+s+str(n))
        for o in boxes:
            need(b[2] <= o[0] or b[0] >= o[2] or b[3] <= o[1] or b[1] >= o[3], 'overlap '+s)
        boxes.append(b)
        g.text((x, y), s, font=f, anchor=align+'s', fill=c)
        return b

    def line(y, c=ink, width=4):
        g.line((L, y, R, y), fill=c, width=width)

    def quote(x, y, s, n, wide, mark=(), gap=1.22):
        """a quotation, checked against the table, set word by word, the marked part on yellow"""
        need(s in words, 'not in the table: '+s)
        f = font(n, 520, True)
        s = '“'+s+'”'
        hot = [(s.index(m), s.index(m)+len(m)) for m in mark]
        lines, at = [[]], 0
        cur = 0
        for w in s.split(' '):
            i = s.index(w, at)
            at = i+len(w)
            z = g.textlength(w, font=f)
            if cur and cur+z > wide:
                lines.append([])
                cur = 0
            lines[-1].append((w, cur, z, any(a <= i < b or a < i+len(w) <= b for a, b in hot)))
            cur += z+g.textlength(' ', font=f)
        for k, l in enumerate(lines):
            yy = y+round(k*n*gap)
            for a, (w, xx, z, h) in enumerate(l):
                if h:
                    to = l[a+1][1] if a+1 < len(l) and l[a+1][3] else xx+z+4
                    g.rectangle((x+xx-4, yy-round(n*.8), x+to, yy+round(n*.27)), fill=yellow)
            box = (x, yy-round(n*.6), x+l[-1][1]+l[-1][2], yy)
            for o in boxes:
                need(box[2] <= o[0] or box[0] >= o[2] or box[3] <= o[1] or box[1] >= o[3], 'overlap '+l[0][0])
            boxes.append(box)
            for w, xx, z, h in l:
                g.text((x+xx, yy), w, font=f, anchor='ls', fill=ink)
        return y+round((len(lines)-1)*n*gap)
    text(L, 166, 'Better locks, more computing power.', 156, 650, ink, True, limit=R-L)
    text(L, 334, 'Anthropic is for that law.', 156, 650, rust, True, limit=R-L)
    text(L, 414, 'Computing power is what AI is built with. An open model is an AI that anybody can download, change and run.', 50, 500, sec, limit=R-L)
    line(452)
    text(L, 556, 'The CEO of Anthropic, on X, December 30, 2026', 78, 740)
    e = quote(L, 664, 'Anthropic is also broadly supportive of legislation which ties the amount of available AI R&D compute to clear security milestones or standards', 84, R-L, ('ties the amount of available AI R&D compute to clear security milestones',))
    text(L, e+100, 'In plain words: a law, and the better your security, the more computing power you may use for AI research.', 54, 640, limit=R-L)
    y = e+146
    line(y)
    text(L, y+100, 'Anthropic is already at work on its own security', 78, 740)
    text(L, y+162, 'What Dario Amodei wrote about his company in November 2026', 48, 520, sec)
    w = (R-L)/3
    for i, (n, one, two) in enumerate((('18,000', 'security problems found', 'and fixed, “over 18,000”'), ('6 weeks', 'its next AI put off, “at least”,', 'mostly for security and alignment'), ('100', 'people being moved to safety and', 'security, “over 100 more”'))):
        x = round(L+i*w)
        text(x, y+350, n, 190, 740, rust)
        text(x, y+430, one, 48, 600)
        text(x, y+490, two, 48, 520, sec)
    y += 540
    line(y)
    text(L, y+100, 'And an open model? Its files are public on purpose', 78, 740)
    ca, cb = 1620, 2400
    text(ca, y+200, 'Closed model', 58, 740, align='m')
    text(cb, y+200, 'Open model', 58, 740, rust, align='m')
    y += 236
    for q, p, r in (('Where are its files?', 'locked up', 'with everybody'), ('Can somebody steal them?', 'yes', 'no need to'), ('What would a lock on them do?', 'keep thieves out', 'end the openness')):
        g.line((L, y, R, y), fill=rule, width=3)
        text(L, y+80, q, 60, 640)
        text(ca, y+80, p, 60, 560, align='m')
        text(cb, y+80, r, 60, 700, rust, align='m')
        y += 118
    line(y)
    text(L, y+66, 'Amodei wants such rules only for companies at or near the front. No bill is named in the post.', 50, 640, limit=R-L)
    text(L, y+126, 'The table is ours. A security test could also ask for other things, which an open maker can meet, too.', 46, 520, sec, limit=R-L)
    text(L, y+182, 'Sources   darioamodei.com, “We Must Pace the Frontier, Part 2”; Dario Amodei on X, December 30, 2026.', 43, 500, muted, limit=R-L)
    end = y+214
    need(end <= H, 'too high '+str(end))
    print('end', end) if '--write' in sys.argv else None
    return im.crop((0, 0, W, end))


def pictures():
    im = draw()
    yield 'CARD.png', im
    for w in (390, 1000):
        yield f'preview{w}.png', im.resize((w, round(im.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__':
    if '--write' in sys.argv:
        for n, i in pictures():
            i.save(ROOT/n)
