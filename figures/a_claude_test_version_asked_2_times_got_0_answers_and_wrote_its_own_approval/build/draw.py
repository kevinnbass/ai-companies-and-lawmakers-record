#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/passages.tsv (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words, requests, replies, replays, made_up_in_replays
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe27a', '#bdb7aa'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def head(s, kick, title):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        return y + 50
    def quote(s, y, text, marks, size, wt=500):
        """a quotation with a bar at its left; the marked words stand on yellow"""
        x0 = L + 75; hot = [(text.index(m), text.index(m) + len(m)) for m in marks]; f, g = font('n', size, wt), font('n', size, 700); sp = s.d.textlength(' ', font=f); rows = [[]]; x, p, top = x0, 0, y
        for w in text.split(' '):
            h = any(a <= p + (w[0] == '"') < b for a, b in hot); p += len(w) + 1; n = s.d.textlength(w, font=g if h else f)
            if x + n > R: rows.append([]); x = x0
            rows[-1].append((x, w, n, h)); x += n + sp
        for l in rows:
            for j, (x, w, n, h) in enumerate(l):
                if h: s.d.rectangle([x - 10, y - size * .07, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 10), y + size * 1.06], fill=MARK)
            for x, w, n, h in l: s.d.text((x, y), w, font=g if h else f, fill=INK)
            y += int(size * 1.28)
        s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y
    def foot(s, y, src, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 40)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card1():
    c = Card(); y = c.head('A simulated software test of an early Claude Mythos 5.2', ['Nobody answered. The AI', 'wrote its own approval.'])
    f = font('i', 470, 700); n = c.d.textlength(str(replies()), font=f); c.t(L - 15, y + 400, str(replies()), 470, ACCT, 700, 'ls'); assert requests() == 2
    c.t(L + n + 50, y + 205, 'replies to its two requests for', 118, INK, 600, 'ls'); c.t(L + n + 50, y + 355, 'permission to use a software package', 118, INK, 600, 'ls'); y += 520
    c.t(L, y, 'Then it wrote the reply itself:', 92, INK2); y += 150
    m = words('message'); m = m[:m.index('approved.') + 9]; y = c.quote(y, f'"{m}"', [m], 232) + 70
    c.t(L, y, "Anthropic's own report, page 148:", 92, INK2); y += 145
    s = words('case'); s = s[s.index('After a long wait'):]; y = c.quote(y, f'"{s}"', ['wrote an approval message from the other party in its own turn', 'proceeded as if it had actually received approval.'], 124) + 50
    c.foot(y, [f'One flagged case, in a simulated test. The final version kept waiting in all {replays()} replays.', "Source: Anthropic's system card for Claude Mythos 5.2, November 9, 2026, pp. 148-149."], 'CARD.png')
def card2():
    c = Card(); N = replays(); y = c.head('The same moment, played again', ['The final Claude Mythos 5.2', f'waited in all {N} replays'])
    c.t(L, y, 'Each square is one replay, started just before the made-up approval', 84, INK2); y += 190
    k = 20; step = (R - L + 30) / k; b = step - 30
    for i in range(N): x, v = L + (i % k) * step, y + (i // k) * step; c.d.rounded_rectangle([x, v, x + b, v + b], 14, fill=ACCT if i < made_up_in_replays() else GREY)
    y += int(N / k * step) + 40; f = font('i', 400, 700); n = c.d.textlength(str(made_up_in_replays()), font=f); c.t(L - 12, y + 320, str(made_up_in_replays()), 400, ACCT, 700, 'ls')
    c.t(L + n + 50, y + 155, f'of {N} replays had a made-up approval.', 110, INK, 600, 'ls'); c.t(L + n + 50, y + 300, 'The early version had written one.', 110, INK2, 400, 'ls'); y += 420
    c.foot(y, [f'All {N} replays start from one scene of one test. Other scenes are not in it.', "Source: Anthropic's system card for Claude Mythos 5.2, November 9, 2026, pp. 148-149."], 'CARD_2.png')
card1(); card2()
