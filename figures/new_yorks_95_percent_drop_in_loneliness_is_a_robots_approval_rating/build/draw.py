#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, PAS, words
from PIL import Image, ImageChops, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe36e'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i', a='la'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def title(s, y, lines, z=236):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.05)
        return y + 75
    def said(s, y, lines, marks, size):
        top = y; f = font('n', size, 500); x0 = L + 75
        for l in lines:
            for m in marks:
                if m in l:
                    a = x0 + s.d.textlength(l[:l.index(m)], font=f); s.d.rectangle([a - 10, y + size * .02, a + s.d.textlength(m, font=f) + 10, y + size * 1.1], fill=MARK)
            b = s.t(x0, y, l, size, INK, 500, 'n'); assert b[2] <= R + 20, l; y += int(size * 1.27)
        s.d.rectangle([L, top + 10, L + 16, y - 15], fill=ACC); return y
    def foot(s, y, lines, n):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 36
        for l in lines: s.t(L, y, l, 70, MUTE); y += 88
        i = s.i.crop((0, 0, W, y + 36)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{n}', optimize=True); print(n, i.size)
def whole(lines, k): assert ' '.join(lines).strip('"') == words(k), k; return lines
def card1():
    c = Card(); y = c.title(75, ["New York's 95% drop in loneliness", "is a robot's approval rating"])
    c.t(L, y, "New York State Office for the Aging (NYSOFA), August 1, 2023", 90, INK, 650); y += 155
    y = c.said(y, whole(['"NYSOFA\'s Rollout of AI', 'Companion Robot ElliQ Shows', '95% Reduction in Loneliness"'], 'headline'), ['95% Reduction in Loneliness'], 180) + 80
    c.t(L, y, 'The report attached to it', 96, INK, 650); y += 150
    im = Image.open(f'{ROOT}/sources/report_2023_caption.png').convert('RGB'); m = Image.new('RGB', im.size, 'white'); d = ImageDraw.Draw(m)
    for b in ((42, 18, 908, 150), (2012, 18, 2432, 168)): d.rectangle(b, fill=MARK)
    im = ImageChops.multiply(im, m); w = R - L - 75 - 60; im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    c.d.rectangle([L, y, R, y + im.height + 80], fill='white', outline=LINE, width=4); c.i.paste(im, (L + 60, y + 50)); y += im.height + 80 + 130
    b = c.t(L - 15, y + 400, '95%', 560, ACCT, 700, 'i', 'ls'); x = b[2] + 90
    c.t(x, y + 55, 'of users called it helpful.', 116, INK, 650); c.t(x, y + 205, 'How far their loneliness fell', 104, INK2); c.t(x, y + 330, "isn't in the report.", 104, INK2); y += 530
    c.foot(y, ["Percentages by the state and the robot's maker. The report doesn't say how many", 'people answered. In its chart, 96% rate the robot helpful for loneliness, 95% for', 'wellness. ElliQ is a talking AI companion for old people at home.', 'Source: New York State Office for the Aging, release and report of 2023.'], 'CARD.png')
def card2():
    c = Card(); y = c.title(75, ["The robot maker's 93% drop in", 'loneliness became 93% of clients'])
    c.t(L, y, "The maker's report with data to July 2024", 96, INK, 650); y += 145
    y = c.said(y, whole(['"The latest data reveals a sustained', '93% reduction in loneliness among', 'participants, maintaining the initial', 'success rate reported two years ago."'], 'year_two'), ['93% reduction in loneliness'], 150) + 90
    c.t(L, y, 'Its next report, February 2026', 96, INK, 650); y += 145
    y = c.said(y, whole(['"94% of clients say they feel less', "lonely. That's an improvement over", "last year's already strong", 'result of 93%."'], 'year_three'), ['94% of clients', "last year's", '93%'], 150) + 110
    b = c.t(L - 10, y + 300, '93%', 420, ACCT, 700, 'i', 'ls'); x = b[2] + 90
    c.t(x, y + 40, 'First the size of a drop,', 112, INK2); c.t(x, y + 180, 'then a share of people.', 112, INK, 650); y += 420
    c.foot(y, ['ElliQ is an AI companion for old people. New York State runs the program with its maker.', "Neither report says how many people answered.", 'Source: Intuition Robotics, reports on two and three years in New York, pages 1 and 3.'], 'CARD_2.png')
if __name__ == '__main__': card1(); card2()
