"""draw_card__v2.py OUT.png : CARD__v2.png from tables/steps.tsv, and its two small copies beside it. The same files give the same picture."""
import csv, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
H = Path(__file__).resolve().parent
PAPER, INK, INK2, MUTED, LINE, RUST, RUST_TEXT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, M, CW = 2000, 90, 1820

TOP = 'Anthropic restricted its hacking AI. A Chinese download got about as far.'
BELOW = 'Average step reached in a 23-step simulated attack on a small company network, run by the UK government’s AI Security Institute'
FOOT = '10 tries each, starting inside the network, no live defenders. Claude’s safeguards were off; Kimi ran as released, through an API. On a second network they were comparable, too; neither got through the hardest. Modest differences can’t be ruled out. Sources: UK AI Security Institute, December 8, 2026; Anthropic, June 9, 2026; RuntimeWire, November 4, 2026.'
# who in the table, its label, how its number is written, in rust or not
ROWS = [
    ('Claude Mythos 5', 'Claude Mythos 5 (Anthropic): approved partners only on June 9, 2026', 'step {:.0f}', False),
    ('Kimi K3.1 Pro', 'Kimi K3.1 Pro (Beijing): anybody can download it from Nov. 4, 2026', 'step {:.0f}', True),
    ('the whole network', 'The whole attack', '{:.0f} steps', False),
]


def font(name, size, *axes):
    f = ImageFont.truetype(str(H/'fonts'/name), size); f.set_variation_by_axes(list(axes)); return f


def inter(size, weight=400):
    return font('inter.woff2', size, min(32, max(14, size)), weight)


def wrap(text, f, width):
    """None if a word is wider than the line"""
    out, cur = [], ''
    for w in text.split():
        t = (cur+' '+w).strip()
        if f.getlength(t) <= width: cur = t
        else: out.append(cur); cur = w
    out.append(cur)
    return out if max(f.getlength(x) for x in out) <= width else None


def lines(text, f, width):
    """as few lines as fit, and those as even as they get"""
    best = wrap(text, f, width); lo, hi = width*.5, width
    if len(best) > 1:
        for _ in range(10):
            mid = (lo+hi)/2; q = wrap(text, f, mid)
            if q and len(q) <= len(best): hi, best = mid, q
            else: lo = mid
    return best


def main(out):
    with (H.parent/'tables/steps.tsv').open(encoding='utf-8', newline='') as f:
        step = {r['who']: float(r['average_step']) for r in csv.DictReader(f, delimiter='\t')}
    im = Image.new('RGB', (W, 3000), PAPER); g = ImageDraw.Draw(im); y = 78

    def text(s, f, fill, lh):
        nonlocal y
        for x in lines(s, f, CW): g.text((M, y), x, font=f, fill=fill); y += round(f.size*lh)

    def rule():
        nonlocal y
        g.rectangle([M, y, W-M, y+3], fill=LINE); y += 4

    text(TOP, font('newsreader.woff2', 104, 650, 72), INK, 1.08); y += 16
    text(BELOW, inter(50), INK2, 1.3); y += 24; rule(); y += 28
    fv = inter(58, 700); shown = [s.format(step[who]) for who, _, s, _ in ROWS]
    room = max(fv.getlength(s) for s in shown)+30
    for (who, label, _, on), s in zip(ROWS, shown):
        text(label, inter(54, 600 if on else 500), RUST_TEXT if on else INK, 1.25); y += 4
        w = (CW-room)*step[who]/max(step.values())
        g.rectangle([M, y, M+w, y+74], fill=RUST if on else INK2); g.text((M+w+22, y+37), s, font=fv, fill=INK, anchor='lm'); y += 108
    rule(); y += 22; text(FOOT, inter(48), MUTED, 1.32)
    im = im.crop((0, 0, W, y+66)); im.save(out)
    for k in (390, 1000):
        im.resize((k, round(im.height*k/W)), Image.LANCZOS).save(Path(out).parent/f'preview{k}__v2.png')


if __name__ == '__main__':
    main(sys.argv[1])
