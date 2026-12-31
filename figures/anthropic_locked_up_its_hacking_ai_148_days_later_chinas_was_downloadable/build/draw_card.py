"""draw_card.py [OUT.png] : the card from tables/test_results.tsv, tables/days.tsv and one quotation. The same files give the same picture."""
import csv, sys
from datetime import date
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
H = Path(__file__).resolve().parent; T = H.parent/'tables'
W, L, R = 3000, 110, 2890
PAPER, INK, SEC, RULE, RUST, YELLOW, GRAY = '#faf9f5', '#141413', '#4a4843', '#cfc9bb', '#9a3e20', '#ffe27a', '#8d877a'


def font(n, w, serif=False):
    f = ImageFont.truetype(str(H/'fonts'/('newsreader.woff2' if serif else 'inter.woff2')), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def rows(n):
    with (T/n).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def main(out):
    r = next(x for x in rows('test_results.tsv') if x['range'] == 'Doing Life')
    day = {x['what'].split(',')[0]: date.fromisoformat(x['day']) for x in rows('days.tsv')}
    a, b = day['Claude Mythos 5'], day['The files of Kimi K3.1 Pro can be downloaded']
    n = (b-a).days
    im = Image.new('RGB', (W, 2700), PAPER); g = ImageDraw.Draw(im)
    t = lambda x, y, s, f, c=INK, k='ls': g.text((x, y), s, font=f, fill=c, anchor=k)
    n1, n2 = 'Most Americans couldn\u2019t get Claude\u2019s hacking AI.', 'Anybody can download China\u2019s.'
    f = next(font(k, 650, True) for k in range(188, 120, -2) if max(font(k, 650, True).getlength(z) for z in (n1, n2)) <= R-L)
    t(L, 225, n1, f)
    t(L, 405, n2, f, RUST)
    t(L, 600, f'Got all the way through a British test network, {r["tries each"]} tries each', font(72, 620))
    y = 660
    for name, key, c in (('Claude Mythos 5', 'Claude Mythos 5 solved', INK), ('Kimi K3.1 Pro', 'Kimi K3.1 Pro solved', RUST)):
        t(L, y+72, name, font(80, 600), c, 'lm')
        for i in range(int(r['tries each'])):
            x = 900+i*152
            on = i < int(r[key])
            g.rectangle((x, y, x+128, y+128), fill=c if on else 'white', outline=c if on else RULE, width=5)
        t(2470, y+70, f'{r[key]} of {r["tries each"]}', font(120, 650, True), c, 'lm')
        y += 176
    # the time line: its length is the time between the two days
    y = 1480
    t(W/2, y-90, f'{n} days', font(380, 650, True), RUST, 'ms')
    g.rectangle((L+30, y+22, R-30, y+38), fill=RUST)
    for x, c in ((L+30, INK), (R-30, RUST)):
        g.ellipse((x-34, y-4, x+34, y+64), fill=c)
    d = lambda q: q.strftime('%B ')+str(q.day)+q.strftime(', %Y')
    t(L, y+165, d(a), font(80, 650)); t(L, y+255, 'Claude: approved partners only', font(72, 520))
    t(R, y+165, d(b), font(80, 650), RUST, 'rs'); t(R, y+255, 'Kimi: anybody can download it', font(72, 520), RUST, 'rs')
    # the testers' sentence
    y = 1850
    g.rectangle((L, y, R, y+390), fill='white', outline=RULE, width=4)
    q = font(118, 480, True)
    x0 = L+70
    one, two, three = '\u201cOur results indicate that ', 'the capabilities at', 'the frontier in June 2026 are now openly available'
    x1 = x0+q.getlength(one)
    assert max(x1+q.getlength(two), x0+q.getlength(three+'.\u201d')) <= R-50
    g.rectangle((x1-10, y+62, x1+q.getlength(two)+12, y+184), fill=YELLOW)
    g.rectangle((x0-10, y+212, x0+q.getlength(three)+4, y+334), fill=YELLOW)
    t(x0, y+155, one, q); t(x1, y+155, two, q)
    t(x0, y+305, three, q); t(x0+q.getlength(three), y+305, '.\u201d', q)
    s = font(54, 500); y += 480
    for z in ('UK AI Security Institute, December 8, 2026. Set in our type, the yellow is ours. Claude\u2019s safety filters were off.',
              'Neither AI got through the hardest of the three networks. The test networks had no live defenders.',
              'Days: Anthropic, June 9, 2026; Runtime Wire, November 4, 2026.'):
        assert s.getlength(z) <= R-L, z
        t(L, y, z, s, SEC); y += 74
    im = im.crop((0, 0, W, y+10)); im.save(out)
    for w in (390, 1000):
        im.resize((w, round(im.height*w/W)), Image.Resampling.LANCZOS).save(Path(out).with_name(f'preview{w}.png'))
    print('ok', im.size)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else str(H.parent/'CARD.png'))
