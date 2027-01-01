"""python3 -IB build/draw_card.py --write : draws the card out of tables/the_44_aides.tsv and tables/openai_and_three_majority_leaders.tsv."""
import csv
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
W, L, R = 3240, 90, 3150
PAPER, INK, SEC, RULE, RUST, YELLOW, TILE = '#faf9f5', '#141413', '#4a4843', '#cfc9bb', '#9a3e20', '#ffe27a', '#e4dfd2'
TITLE = [[('Seven party leaders, 2019 to 2026:', INK)], [('all had aides ', INK), ('who lobbied for tech', RUST)]]
SUB = 'Former aides on lobbying reports for Google, Amazon, Microsoft, Meta, OpenAI and TikTok or its owner'
FOOT = ['Party leaders in the House and the Senate. Reports for 2007 to 2025, at least one for each person and company. One box is one',
        'person. OpenAI: reports of the law firm Akin Gump, 2023 to 2025, words set in our type. A listing shows who was named for a client,',
        'not who met a leader and not what it changed. Going from Congress to lobbying is legal. Source: lobbying register, lda.gov.',
        'Two years on a box are the first and the last with a report, not every year in between.']


def font(n, w, serif=False):
    f = ImageFont.truetype(str(ROOT/'build'/'fonts'/('newsreader.woff2' if serif else 'inter.woff2')), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def rows(n):
    with (ROOT/'tables'/n).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def years(a, b):
    return a if a == b else '’'+a[2:]+'–’'+b[2:]


def card():
    lead = {}
    for r in rows('the_44_aides.tsv'):
        lead.setdefault((r['leader'], r['party']), {}).setdefault(r['former_aide'], []).append((r['company'], years(r['first_year'], r['last_year'])))
    order = sorted(lead, key=lambda k: -len(lead[k]))
    im = Image.new('RGB', (W, 3800), PAPER)
    g = ImageDraw.Draw(im)
    y = 60
    for line in TITLE:
        y += 204
        x = L
        for s, c in line:
            g.text((x, y), s, font=font(184, 650, True), fill=c, anchor='ls')
            x += font(184, 650, True).getlength(s)
    y += 112
    f = font(62, 520)
    assert f.getlength(SUB) <= R-L, 'sub too wide'
    g.text((L, y), SUB, font=f, fill=SEC, anchor='ls')
    y += 70
    gap, n = 14, len(order)
    cw = (R-L-gap*(n-1))/n
    top, low = y, 0
    for i, k in enumerate(order):
        x = L+i*(cw+gap)
        first, last = k[0].split(' ', 1)
        g.text((x, top+150), str(len(lead[k])), font=font(200, 650, True), fill=INK, anchor='ls')
        nf = font(66, 700)
        assert nf.getlength(last) <= cw, last
        g.text((x, top+240), last, font=nf, fill=INK, anchor='ls')
        g.text((x, top+300), 'Democrat' if k[1] == 'D' else 'Republican', font=font(48, 500), fill=SEC, anchor='ls')
        yy = top+332
        people = sorted(lead[k].values(), key=lambda v: (not any(c == 'OpenAI' for c, _ in v), -len(v), v[0]))
        for v in people:
            h = 20+58*len(v)
            hot = any(c == 'OpenAI' for c, _ in v)
            g.rectangle((x, yy, x+cw, yy+h), fill=RUST if hot else TILE)
            for j, (c, t) in enumerate(sorted(v, key=lambda z: z[0] != 'OpenAI')):
                a, b = font(46, 640), font(44, 470)
                assert a.getlength(c)+b.getlength(t)+30 <= cw, c+t
                col = 'white' if hot else INK
                g.text((x+11, yy+53+58*j), c, font=a, fill=col, anchor='ls')
                g.text((x+cw-11, yy+53+58*j), t, font=b, fill=col, anchor='rs')
            yy += h+10
        low = max(low, yy)
    y = low+40
    t = y
    y += 92
    g.text((L+50, y), 'Named for OpenAI: ex-aides of the last three Senate majority leaders', font=font(68, 700), fill=RUST, anchor='ls')
    frame = []
    for who in ('Mitch McConnell', 'Chuck Schumer', 'John Thune'):
        r = next(r for r in rows('openai_and_three_majority_leaders.tsv') if r['majority_leader'] == who)
        y += 150
        q = font(124, 520, True)
        s = r['old_job_as_the_form_prints_it']
        a, b = q.getmetrics()
        g.rectangle((L+42, y-98, L+62+q.getlength(s), y+34), fill=YELLOW)
        g.text((L+52, y), s, font=q, fill=INK, anchor='ls')
        g.text((R-50, y), {'Registration': 'chief counsel, named December 2023', 'January to March 2025': 'chief of staff, named early 2025', 'October to December 2025': 'legislative director, late 2025 report'}[r['report']], font=font(62, 560), fill=SEC, anchor='rs')
    y += 80
    g.rectangle((L, t, R, y), outline=RULE, width=4)
    y += 30
    for s in FOOT:
        y += 65
        f = font(49, 500)
        assert f.getlength(s) <= R-L, 'foot too wide: '+s
        g.text((L, y), s, font=f, fill=SEC, anchor='ls')
    return im.crop((0, 0, W, y+64))


def pictures():
    im = card()
    yield 'CARD.png', im
    for w in (390, 1000):
        yield f'preview{w}.png', im.resize((w, round(im.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, im in pictures():
        im.save(ROOT/n)
        print(n, im.size)
