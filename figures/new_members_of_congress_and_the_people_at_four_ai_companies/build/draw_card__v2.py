"""Draws CARD__v2.png and three previews: all 118 new members of Congress with the gifts of people at four AI companies."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, GREEN = '#faf9f5', '#141413', '#4a4843', '#77736a', '#dcd6c8', '#b23a14', '#2f6b4a'
FOUR = 'the four companies'
SAFE = 'people at AI safety groups and their funders'


def table(n):
    with (ROOT/'tables'/(n+'.tsv')).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def need(ok, what):
    if not ok:
        raise ValueError(what)


@lru_cache(None)
def font(s, w=550, serif=False):
    f = ImageFont.truetype(str(ROOT/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2')), s)
    f.set_variation_by_axes([w, 48] if serif else [26, w])
    return f


def usd(v):
    return f'${float(v):,.0f}'


def draw():
    im = Image.new('RGB', (W, H), PAPER)
    d = ImageDraw.Draw(im)

    def t(x, y, s, size=54, w=550, c=INK, a='l', serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 40, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return d.textlength(s, font=font(size, w, serif))

    def para(x, y, s, size, width, w=450, c=INK, lh=1.26):
        f, line = font(size, w), ''
        for z in s.split():
            if line and d.textlength(line+' '+z, font=f) > width:
                d.text((x, y), line, fill=c, font=f, anchor='ls')
                y, line = y+size*lh, ''
            line = (line+' '+z).strip()
        d.text((x, y), line, fill=c, font=f, anchor='ls')
        return y+size*lh

    def mark(x, y, c=GREEN):
        d.polygon(((x, y-6), (x+36, y-6), (x+18, y-40)), fill=c)

    R, S, A = [table(n) for n in ('the_118', 'sums_by_employer', 'ads')]
    dem, rep = [[r for r in R if r['party'] == p] for p in ('Democrat', 'Republican')]
    tot = {(r['employer'], r['party of the members']): r for r in S}
    need((len(dem), len(rep)) == (84, 34), 'the number of members')
    for p, rows in (('Democrat', dem), ('Republican', rep)):
        need(abs(sum(float(r[FOUR]) for r in rows)-float(tot[FOUR, p]['dollars'])) < .01, 'the sum '+p)
        need([float(r[FOUR]) for r in rows] == sorted((float(r[FOUR]) for r in rows), reverse=True), 'the order '+p)
    td, tr = float(tot[FOUR, 'Democrat']['dollars']), float(tot[FOUR, 'Republican']['dollars'])
    zero = sum(float(r[FOUR]) == 0 for r in rep)
    need((round(td/1e6, 1), 6000 < tr < 7000, zero) == (4.3, True, 26), 'the title')

    t(L, 222, 'AI company staff gave new Democrats', 174, 600, serif=True, width=RR-L)
    w = t(L, 420, '$4.3 million, ', 174, 600, RUST, serif=True)
    t(L+w, 420, 'new Republicans under $7,000.', 174, 600, serif=True, width=RR-L-w)
    para(L, 540, 'All 118 people who join Congress for the first time on January 3, 2027, and what each one’s campaign got from people who list Anthropic, OpenAI, Google or Meta as their employer', 66, RR-L, 500, SEC, 1.22)

    gap, cw = 76, (RR-L-3*76)/4
    xs = [L+i*(cw+gap) for i in range(4)]
    top, rh = 966, 74
    x3 = xs[3]
    t(L, 800, '84 new Democrats', 84, 760)
    lw = t(L, 874, 'All 84 got money from the four companies’ staff', 60, 620, RUST)
    kw = t(xs[2]+cw, 874, 'a super PAC in the AI fight paid for ads', 52, 580, GREEN, a='r')
    need(L+lw+60 < xs[2]+cw-kw-52, 'the two lines over the list touch')
    mark(xs[2]+cw-kw-52, 874)
    t(x3, 800, '34 new Republicans', 84, 760, width=cw)
    t(x3, 874, '26 campaigns got $0 from them', 60, 620, SEC, width=cw)
    d.line((L, 900, xs[2]+cw, 900), fill=RUST, width=8)
    d.line((x3, 900, RR, 900), fill=INK, width=8)
    paid = {r['member'] for r in A if r['side'] == 'for'}
    need(paid == {r['member'] for r in R if float(r['ads for the member']) > 0}, 'the ads')

    def row(x, y, r, big):
        v = float(r[FOUR])
        c = MUTE if v == 0 else INK
        m = usd(v)
        mw = t(x+cw, y, m, 56, 760 if v else 500, (RUST if big else INK) if v else MUTE, a='r')
        room = cw-mw-44-(48 if r['member'] in paid else 0)
        place = r['seat'].replace(' Senate', ' Sen.').replace(' at large', '')
        pw = d.textlength(place, font=font(42, 500))
        name = r['on the card as']
        size = 56
        while d.textlength(name, font=font(size, 620))+16+pw > room:
            size -= 1
        need(size >= 42, 'name '+name)
        nw = t(x, y, name, size, 620, c)
        t(x+nw+16, y, place, 42, 500, MUTE)
        if r['member'] in paid:
            mark(x+nw+16+pw+12, y)
        d.line((x, y+19, x+cw, y+19), fill=RULE, width=2)

    for i, r in enumerate(dem):
        row(xs[i//28], top+(i % 28)*rh, r, True)
    for i, r in enumerate(rep):
        row(x3, top+i*rh, r, False)

    # the sums by company, under the Democrats
    y = top+28*rh+6
    x2 = xs[2]+cw
    d.rectangle((L, y-40, x2, top+33*rh+22), fill='#f1ede3')
    c1, c2 = L+1960, x2-60
    t(L+40, y+26, 'By employer of the givers', 52, 700)
    t(c1, y+26, '84 Democrats', 52, 700, RUST, a='r')
    t(c2, y+26, '34 Republicans', 52, 700, a='r')
    safe = 'AI safety groups and their funders'
    for i, (k, s) in enumerate((('Google', 'Google'), ('Anthropic', 'Anthropic'), ('Meta', 'Meta'), ('OpenAI', 'OpenAI'), (safe, 'Not in the sums above: '+safe))):
        yy = y+26+(i+1)*65
        t(L+40, yy, s, 54, 560 if k != safe else 500, INK if k != safe else SEC)
        for x, q, c in ((c1, 'Democrat', RUST), (c2, 'Republican', INK)):
            v = float(tot[k, q]['dollars'])
            t(x, yy, usd(v), 54, 760 if v else 500, c if v else MUTE, a='r')

    y = top+34*rh+66
    d.line((L, y-46, RR, y-46), fill=INK, width=4)
    ad = {p: (len({r['member'] for r in A if r['party'] == p and r['side'] == 'for'}), sum(float(r['dollars, final reports']) for r in A if r['party'] == p and r['side'] == 'for')) for p in ('Democrat', 'Republican')}
    need(all(6e6 > v[1] > 5e6 for v in ad.values()), 'the ads')
    mark(L, y+32)
    y = para(L+56, y+30, f'Two camps of super PACs, one for rules for AI companies and one “pro-AI”, paid for ads for this member: ${ad["Republican"][1]/1e6:.1f} million for {ad["Republican"][0]} new Republicans, ${ad["Democrat"][1]/1e6:.1f} million for {ad["Democrat"][0]} new Democrats. That isn’t in the sums above.', 62, RR-L-56, 540, INK)
    y = para(L, y+24, 'It’s the employees’ own money, not the companies’. Google and Meta do much more than AI. One researcher at Anthropic gave 73 of the Democrats $7,000 each ten days after the election; without those gifts 80 of the 84 would still have money from the four companies’ people. Only newcomers are counted: 30 Republicans who sat in the Senate in 2026 had money from people at Anthropic.', 62, RR-L, 540, INK)
    y = para(L, y+20, 'Gifts to the member’s own campaign and leadership PAC, January 1, 2025 to November 23, 2026, minus what was sent back. Without shares of joint funds; Steinmann and McKinney of Washington State got $500 more each that way. Later gifts aren’t public yet; the reports of Lamb end on September 30 and of Womack on October 14. AI safety groups study how AI could do great harm; some of them push for laws. Sources: reports to the Federal Election Commission; Clerk of the House.', 50, RR-L, 470, SEC)
    return im.crop((0, 0, W, int(y+10)))


def pictures():
    p = draw()
    yield 'CARD__v2.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}__v2.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size, round(p.height/p.width, 3))
