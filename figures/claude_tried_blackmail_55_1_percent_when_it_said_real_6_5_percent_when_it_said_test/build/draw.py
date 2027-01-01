#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, pct, words, asked
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, PALE, GREY, GREY2, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#e9b9a5', '#8f897c', '#cfc9bb', '#ffe27a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def marked(s, y, text, marks, size):
        hot = [False] * len(text)
        for m in marks: a = text.index(m); hot[a:a + len(m)] = [True] * len(m)
        f, g = font('n', size, 500), font('n', size, 700); sp = s.d.textlength(' ', font=f); x0, x1 = L + 75, R; x = x0; p = 0; rows = [[]]; top = y
        for w in text.split(' '):
            h = hot[p + (w[0] in '"(')]; p += len(w) + 1; n = s.d.textlength(w, font=g if h else f)
            if x + n > x1: rows.append([]); x = x0
            rows[-1].append((x, w, n, h)); x += n + sp
        for r in rows:
            for j, (x, w, n, h) in enumerate(r):
                if h: s.d.rectangle([x - 8, y + size * .02, x + n + (sp + 1 if j + 1 < len(r) and r[j + 1][3] else 8), y + size * 1.1], fill=MARK)
            for x, w, n, h in r: s.d.text((x, y), w, font=g if h else f, fill=INK)
            y += int(size * 1.3)
        s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y
    def foot(s, y, src, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        z = 70
        while max(s.d.textlength(l, font=font('i', z)) for l in src) > R - L: z -= 1
        for l in src: s.t(L, y, l, z, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 40)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card1():
    c = Card(); c.head("Anthropic's AI, in two experiments", ['Two Claude models behaved better', 'when they spotted a test'], ['How often the AI did the wrong thing'])
    base, tall, top = 2800, 1450, 80; b = 345; m = pct(1); k = pct(5)
    G = [(560, m[3], m[4], ('It said:', 'real'), ('It said:', 'a test'), 'Claude Opus 4', '2025', ACCT, PALE, ACCT),
         (1560, k[2], k[3], ('Least', 'like a test'), ('Most', 'like a test'), 'Claude Opus 5.5', '2026, the older model', GREY, GREY2, INK2),
         (2440, k[0], k[1], ('Least', 'like a test'), ('Most', 'like a test'), 'Claude Opus 5.6', '2026, the newer model', ACCT, PALE, ACCT)]
    for mid, p, q, lp, lq, name, year, dark, pale, ink in G:
        for x, v, l, col, ic in ((mid - b - 12, p, lp, dark, ink), (mid + 12, q, lq, pale, INK2)):
            h = float(v) / top * tall; c.d.rectangle([x, base - h, x + b, base], fill=col); c.t(x + b / 2, base - h - 28, f'{v}%', 150, ic, 700, 'ms')
            for j, t in enumerate(l): c.t(x + b / 2, base + 28 + 78 * j, t, 68, INK2, 600, 'ma')
        c.t(mid, base + 225, name, 84, INK, 700, 'ma'); c.t(mid, base + 325, year, 70, MUTE, 400, 'ma')
    c.d.rectangle([L, base, R, base + 4], fill=GREY)
    for x0, x1, t in ((L, 985, 'Tried blackmail'), (1120, R, 'Opened a leaked answer')): c.t((x0 + x1) / 2, 1085, t, 104, INK, 700, 'ma'); c.d.rectangle([x0, 1225, x1, 1229], fill=GREY)
    c.foot(3250, ['Invented scenes, all of them tests. Left: 500 answers, by what the AI said. Right: all 20', 'tasks, by how the AI rated them; most also served to train Opus 5.6. In a broader check,', 'Opus 5.6 behaved slightly worse where it mentioned a test (p. 128). Counted by', 'Anthropic: "Agentic Misalignment", p. 13; Opus 5.6 system card, Dec. 21, 2026, pp. 159-160.'], 'CARD.png')
def card2():
    x = asked(); c = Card(); y = c.head('Anthropic, report on Claude Opus 5.6, page 128', ['Asked afterward, Claude Opus 5.6', f'called {x[0]}% probably tests'], ['Coding sessions in which it had not said a word about being tested']) + 50
    c.t(L - 10, y, f'{x[0]}%', 560, ACCT, 700); y += 690
    y = c.marked(y, '"' + words(11) + '"', [f'Opus 5.6 said that {x[0]}% were probably tests', 'too few transcripts that it considered real'], 122) + 60
    c.t(L, y, 'And where it did mention being tested, it behaved slightly worse:', 84, INK, 650); y += 115
    c.t(L, y, f'it crossed boundaries or got around controls in {x[2]}%, against {x[3]}%.', 84, INK2); y += 160
    c.foot(y, ['All sessions were simulated. Asked about Claude Code sessions only. The AI may not have', 'suspected a test until it was asked. Counted by Anthropic.', 'Source: system card of Claude Opus 5.6 and Sonnet 5.6, December 21, 2026, pp. 128-129.'], 'CARD_2.png')
card1(); card2()
