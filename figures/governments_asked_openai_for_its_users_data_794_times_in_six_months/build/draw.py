"""Draws the cards from tables/openai_requests_by_half_year.tsv
draw.py OUT.png v2   the card of the page, CARD__v2.png
draw.py OUT.png      the earlier card, CARD.png"""
import csv
import functools
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
TABLE = HERE.parent/'tables/openai_requests_by_half_year.tsv'
PAPER, INK, INK2, MUTED, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, M, CW = 2000, 90, 1820
TOP = 'Governments asked OpenAI for its users’ data {total} times in six months'
TOP_V2 = 'Governments sought OpenAI users’ data at least {total} times in six months'
BELOW = 'Requests from police and other government agencies, by half-year.\nOpenAI handed over data in {data} of the {total} cases.'
FOOT = ('{non} of the {total} asked for data such as a name or email address, {content} for content such as what users typed, '
        '{emergency} were emergency requests. U.S. national security requests are not in the bars: OpenAI prints only a range, '
        '{range} in the newest half-year. The reports don’t say how many people use OpenAI. '
        'Source: OpenAI’s seven reports on government requests for user data.')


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
    best, lo, hi = wrap(text, f, width), width*.5, width
    if len(best) > 1 and '\n' not in text:
        for _ in range(10):
            mid = (lo+hi)/2
            q = wrap(text, f, mid)
            if q and len(q) <= len(best):
                hi, best = mid, q
            else:
                lo = mid
    return best


def rows():
    with TABLE.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def words(new, top=TOP):
    """the sentences of the card, their numbers taken from the newest row"""
    n = dict(total=new['requests'], data=new['data_disclosed'], non=new['non_content_requests'], content=new['content_requests'],
             emergency=new['emergency_requests'], range=new['us_national_security_requests'])
    return [s.format(**n) for s in (top, BELOW, FOOT)]


def card(title=TOP):
    R = rows()
    top, below, foot = words(R[-1], title)
    values = [int(r['requests']) for r in R]
    im = Image.new('RGB', (W, 9000), PAPER)
    d = ImageDraw.Draw(im)
    y = 78

    def text(t, f, fill, lh):
        nonlocal y
        for l in lines(t, f, CW):
            d.text((M, y), l, font=f, fill=fill)
            y += round(f.size*lh)

    def rule():
        nonlocal y
        d.rectangle([M, y, W-M, y+3], fill=LINE)
        y += 4

    text(top, serif(104), INK, 1.08)
    y += 16
    text(below, inter(50), INK2, 1.3)
    y += 24
    rule()
    y += 28
    bold = inter(58, 700)
    room = max(bold.getlength(str(v)) for v in values)+30
    for r, v in zip(R, values):
        new = r is R[-1]
        text(r['half_year'], inter(54, 600 if new else 500), ACCT if new else INK, 1.25)
        w = (CW-room)*v/max(values)
        y += 4
        d.rectangle([M, y, M+w, y+74], fill=ACC if new else INK2)
        d.text((M+w+22, y+37), str(v), font=bold, fill=INK, anchor='lm')
        y += 74+34
    rule()
    y += 22
    text(foot, inter(48), MUTED, 1.32)
    return im.crop((0, 0, W, y+66))


if __name__ == '__main__':
    if sys.argv[2:] not in ([], ['v2']) or len(sys.argv) < 2 or sys.argv[1].startswith('-'):
        sys.exit(__doc__)
    card(TOP_V2 if sys.argv[2:] else TOP).save(sys.argv[1])
