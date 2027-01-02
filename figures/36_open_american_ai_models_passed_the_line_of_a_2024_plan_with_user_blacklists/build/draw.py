#!/usr/bin/env python3
"""Draws CARD.png from the cut-out of page 282 and CARD_2.png from the count (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, MODELS, OPEN, YEARS, day, is_open
from PIL import Image, ImageChops, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACCT, PALE, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#9a3e20', '#e3ddcf', '#ffe173'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i', a='la'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y, z = 255, 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.05)
        y += 40
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def done(s, y, foot, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in foot: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card1():
    c = Card(); y = c.head('Gladstone AI, plan of February 2024, page 282', ['A plan Washington ordered had', 'room for a blacklist of AI users'], [])
    p = Image.open(f'{ROOT}/sources/plan_page_282_last_two_points.png').convert('RGB'); q = 427 / 72; ox, oy = 498 / q, 3352 / q
    m = Image.new('RGB', p.size, 'white'); d = ImageDraw.Draw(m)
    for x0, y0, x1, y1 in ((343.5, 573.6, 524.6, 590), (108, 589.6, 293.3, 606), (265.9, 621.6, 518, 638), (108, 637.6, 301, 654)): d.rectangle([(x0 - ox) * q - 8, (y0 - oy) * q + 6, (x1 - ox) * q + 8, (y1 - oy) * q - 2], fill=MARK)
    p = ImageChops.multiply(p, m); y += 25; c.d.rectangle([L - 6, y - 6, L + p.width + 2, y + p.height + 5], fill=LINE); c.i.paste(p, (L - 2, y)); y += p.height + 95
    z = 300; lines = ('"blacklists and whitelists', 'of specific users"')
    while max(c.d.textlength(l, font=font('n', z, 700)) for l in lines) > R - L - 20: z -= 2
    for l in lines:
        n = c.d.textlength(l, font=font('n', z, 700)); c.d.rectangle([L - 12, y + z * .01, L + n + 14, y + z * 1.05], fill=MARK); c.t(L, y, l, z, INK, 700, 'n'); y += int(z * 1.14)
    y += 60
    for l in ('The lists would be kept by a new federal agency.', 'KYC, "know your customer", means checks on who the user is.'): c.t(L, y, l, 84, INK2); y += 112
    c.done(y + 45, ['For AI that the plan calls high-risk. An option ("could") that never became policy.', "Written by a contractor for the State Department. Page 1 says that it isn't the", "department's view. Source: Gladstone AI, \"Defense in Depth\", February 26, 2024."], 'CARD.png')
def card2():
    c = Card(); y = c.head('Gladstone AI, plan of 2024, and the models since', ["36 open American AI models passed", "the plan's example line for permission"], ['Each square is one AI model with an American maker, published since', 'February 27, 2024 and trained with 10^24 calculations or more']) + 60
    for x, col, t in ((L, ACCT, f'Open, you can download it: {len(OPEN)}'), (1560, PALE, f'Not open: {len(MODELS) - len(OPEN)}')): c.d.rectangle([x, y + 8, x + 84, y + 92], fill=col); c.t(x + 120, y, t, 88, INK, 650)
    y += 190; s, g, n = 196, 28, 10
    for yr in YEARS:
        m = sorted((r for r in MODELS if day(r)[:4] == yr), key=lambda r: not is_open(r)); c.t(L, y + s / 2, yr, 120, INK, 700, a='lm')
        for j, r in enumerate(m):
            x, v = 610 + (j % n) * (s + g), y + (j // n) * (s + g); c.d.rectangle([x, v, x + s, v + s], fill=ACCT if is_open(r) else PALE)
        y += ((len(m) - 1) // n + 1) * (s + g) + 75
    c.done(y + 10, ["The line is the plan's own example, not a law, and the plan never became policy.", 'As a rule it spared models trained before its rules. Only models with a size', 'estimate. Source: Epoch AI, table of January 1, 2027; our count.'], 'CARD_2.png')
card1(); card2()
