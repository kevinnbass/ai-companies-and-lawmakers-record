#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/passages.tsv (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words, years, days
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe168'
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
    def passage(s, y, text, marks, size, x0=L + 75, x1=R):
        """The words of the page; each word inside one of the marks gets the yellow."""
        top = y; f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); spans = []
        for m in marks: a = text.index(m); spans.append((a, a + len(m)))
        lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = any(a < p + len(w) and p < b for a, b in spans); p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .07, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.03], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.28)
        s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40))
    def save(s, n): assert s.i.height <= 1.25 * W, s.i.height; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def quote(i): return '"' + words(i).replace('\u2019', "'") + '"'
def card1():
    c = Card(); y = c.head("Claude, Anthropic's privacy page", ['Rate one Claude answer, and', 'Anthropic keeps the whole chat'], ['Thumbs up or thumbs down under a single answer. Its privacy page says:']) + 50
    y = c.passage(y, quote('rate_store'), ['thumbs up/down button', 'the entire related conversation', f'up to {years()} years'], 152) + 70
    z = 420; n = f'Up to {years()} years'
    while c.d.textlength(n, font=font('i', z, 700)) > R - L: z -= 2
    c.t(L, y + 330, n, z, ACCT, 700, 'ls'); c.t(L, y + 530, 'is how long the whole conversation can be stored', 100, INK2, 500, 'ls')
    c.foot(y + 610, ['Free, Pro and Max accounts. Anthropic says it de-links the rating from your user ID', 'before use. This is what Anthropic stores, not what an employer can read.', 'Source: Anthropic Privacy Center, "Is my data used for model training?", March 16, 2026.']); c.save('CARD.png')
def card2():
    c = Card(); y = c.head('Claude, personal accounts on a work email', ['Your employer can claim a Claude', 'account on your work email'], [f"If it has Claude's Enterprise plan. The deadline is at least {days()} days out,", 'and what you choose decides what it can access.']) + 50
    c.t(L, y, '"Will my organization be able to see my old conversations?"', 92, INK, 650); y += 145
    y = c.passage(y, '"Yes. Your organization can access what moves, the same way it can access the rest of its data."', ['Yes.', 'can access what moves'], 138) + 60
    assert quote('claim_see').startswith('"Yes. Your organization can access what moves, the same way it can access the rest of its data.')
    for a, b, col in (('You choose "Bring what you can"', 'Employer gets most chats', ACCT), ('You choose "Start fresh"', 'Nothing moves', INK), ('You miss the deadline', 'Nothing moves', INK)):
        c.d.rectangle([L, y, R, y + 3], fill=LINE); c.t(L, y + 100, a, 88, INK2, 400, 'lm'); c.t(R, y + 100, b, 88, col, 700, 'rm'); y += 195
    c.foot(y, ["In all three cases your personal account closes. An account on a private address isn't", 'affected. Sources: Claude Help Center, "Respond to an Enterprise domain claim on your', 'Claude account", Dec. 23, 2026, and its guide to moving an account, Dec. 19, 2026.']); c.save('CARD_2.png')
card1(); card2()
