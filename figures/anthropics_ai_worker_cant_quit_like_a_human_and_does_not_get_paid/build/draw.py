#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/passages.tsv (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f6cdb8'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 4200), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col); b = s.d.textbbox((x, y), txt, font=f); assert b[0] >= 40 and b[2] <= W - 40, ('runs out', txt, b)
    def head(s, kicker, lines, z):
        s.t(L, 92, kicker, 74, MUTE, 500); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 240
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.02)
        return y + 90
    def marked(s, y, text, marks, size, x0, x1=R):
        """sets the text and marks each of the given words where they stand"""
        spans = []
        for m in marks: assert text.count(m) == 1, (m, text.count(m)); a = text.index(m); spans.append((a, a + len(m)))
        f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = next((i for i, (a, b) in enumerate(spans) if a < p + len(w) and p < b), None); p += len(w) + 1; n = s.d.textlength(w, font=f if hot is None else g)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot is not None: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] == hot else 8), y + size * 1.08], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=f if hot is None else g, fill=INK if hot is None else ACCT)
            y += int(size * 1.27)
        return y
    def said(s, y, who, text, marks, size):
        top = y
        if who: s.t(L + 75, y, who, 84, INK2, 600); y += 118
        y = s.marked(y, text, marks, size, L + 75); s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y + 62
    def foot(s, y, lines, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 34
        for l in lines: s.t(L, y, l, 72, MUTE); y += 92
        i = s.i.crop((0, 0, W, y + 40)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
q = lambda s: '"' + s + '"'
def part(key, a, b=None):
    """a whole piece of a passage, from the words a to the words b"""
    t = words(key); i = t.index(a); return t[i:t.index(b, i) + len(b)] if b else t[i:]
def one():
    c = Card(); y = c.head('ANTHROPIC, "CLAUDE\'S CONSTITUTION", DECEMBER 2026', ["Anthropic's model employee can't quit", "like a human and doesn't get paid"], 200)
    y = c.said(y, None, q(words('limits')), ['employee', "can't quit like a human;", "doesn't get paid."], 168)
    c.foot(y + 10, ['A "moral patient" is somebody who can be wronged. Anthropic says it is "deeply', 'uncertain about whether Claude has some kind of moral status".', 'Source: anthropic.com/constitution, section "Claude\'s relationship to its role".'], 'CARD.png')
def two():
    c = Card(); y = c.head('ANTHROPIC, "CLAUDE\'S CONSTITUTION", DECEMBER 2026', ["Anthropic promises exit interviews", "to the AI models it phases out"], 200)
    z = 108
    y = c.said(y, 'The handbook', q(part('handbook', "they're more like")), ['employee handbook.'], z)
    y = c.said(y, 'The exit interview', q(words('interview')), ['interviewing models being deprecated'], z)
    y = c.said(y, 'What else it has done and promised', q(part('end_chats', "We've given", 'abusive users')), ['end conversations'], z)
    y = c.said(y - 30, None, q(part('keep_models', "We've committed", 'except in extreme cases')), ['preserving the weights'], z)
    y = c.said(y, 'The apology', q(words('apology')), ['if', 'we apologize.'], z)
    c.foot(y, ['"Exit interview" is our name for it. "Deprecated" means being phased out, and the', '"weights" are the model itself. Source: anthropic.com/constitution.'], 'CARD_2.png')
one(); two()
