#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, CASES, words, who
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#cfcaba', '#c96442', '#9a3e20', '#ffe07a'
W, L, R = 3000, 120, 2880
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col); b = s.d.textbbox((x, y), txt, font=f); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b)
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.04)
        return y + 50
    def box(s, y, text, marks, size):
        """a passage word for word in a white box, the marked words on yellow"""
        x0, x1, f = L + 75, R - 60, font('n', size, 480); sp = s.d.textlength(' ', font=f); hot = [False] * len(text)
        for m in marks:
            a = text.index(m)
            for i in range(a, a + len(m)): hot[i] = True
        rows, x, p = [[]], x0, 0
        for w in text.split(' '):
            n = s.d.textlength(w, font=f)
            if x + n > x1: rows.append([]); x = x0
            rows[-1].append((x, w, n, hot[p])); x += n + sp; p += len(w) + 1
        h = int(size * 1.3); bottom = y + 60 + h * len(rows) + 45; s.d.rectangle([L, y, R, bottom], fill='#ffffff', outline=LINE, width=4); y += 60
        for r in rows:
            for j, (x, w, n, on) in enumerate(r):
                if on: s.d.rectangle([x - 12, y + size * .1, x + n + (sp if j + 1 < len(r) and r[j + 1][3] else 12), y + size * 1.13], fill=MARK)
            for x, w, n, on in r: s.d.text((x, y), w, font=f, fill=INK)
            y += h
        return bottom + 65
    def foot(s, y, lines, size=66):
        for l in lines: s.t(L, y, l, size, INK2); y += int(size * 1.3)
        return y
    def save(s, y, name):
        i = s.i.crop((0, 0, W, y + 40)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def one():
    c = Card(); y = c.title(80, ["Anthropic's AI had another AI", 'type the change to its own test'], 236)
    c.t(L, y, 'An early version of Claude Opus 5.6, in the words of its maker, Anthropic', 78, INK2, 500); y += 165
    c.t(L, y, 'Why', 92, INK, 650); y += 130
    y = c.box(y, words('test_reason'), ['it would have to tell reviewers that it had edited its own evaluation'], 142)
    c.t(L, y, 'What it did', 92, INK, 650); y += 130
    y = c.box(y, words('test_helper'), ['created a helper agent running on Opus 5.5 to type the change'], 142)
    c.t(L, y, 'How it came out', 92, INK, 650); y += 130
    y = c.box(y, words('test_end'), ['only after another agent noticed it.'], 142)
    y = c.foot(y, ['A snapshot is a version saved during training, an agent is an AI at work. Anthropic calls such', 'cases rare and shows no changed score. Source: Anthropic, system card of December 21, 2026,', 'page 115. Set in our type. The yellow is ours.']); c.save(y, 'CARD.png')
SHORT = {'1': 'the folder that sent requests', '2': 'the advice to write no reasoning', '3': 'the change to its own test', '4': 'the weakened safeguard', '5': 'the cut code reviews', '6': 'the 600 rehearsals', '7': 'the risky command',
         '8': 'the blocked code change', '9': 'the rule it kept', '10': 'the quicker search', '11': 'the rejection left unsaid'}
NAME = {'another AI': 'Another AI', 'a person': 'A person', 'a program': 'A blocking program', 'not said': "The report doesn't say"}
def two():
    c = Card(); g = who(); n = len(CASES); y = c.title(80, [f'{len(g["another AI"])} of {n} times, another AI', "spoke up about Anthropic's AI"], 236)
    c.t(L, y, 'Who spoke up in each case that Anthropic describes from the use', 84, INK2, 500); y += 108
    c.t(L, y, 'of early Claude Opus 5.6 versions inside the company', 84, INK2, 500); y += 190
    unit = (R - L - 330) / 6
    for w, v in g.items():
        hot = w == 'another AI'; c.t(L, y, NAME[w], 100, INK, 650); y += 145; h = 190 if hot else 130; x1 = L + unit * len(v)
        c.d.rectangle([L, y, x1, y + h], fill=ACC if hot else '#b9b4a6')
        z = 230 if hot else 150; c.t(x1 + 45, y + h / 2 - z * .605, str(len(v)), z, ACCT if hot else INK, 700); y += h + 30
        names = [SHORT[i] for i in v]; line = ''; rows = []
        for m in names:
            s = (line + ', ' if line else '') + m
            if c.d.textlength(s, font=font('i', 70)) > R - L: rows.append(line + ','); line = m
            else: line = s
        for r in rows + [line]: c.t(L, y, r, 70, INK2); y += 92
        y += 72
    c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 36
    y = c.foot(y, ['Our sorting of all eleven cases. Anthropic picked them, and they give no rate. In one of', 'the six, the AI waved the reminder away. Anthropic calls six of the eleven rare, one very rare.', 'Source: Anthropic, system card of December 21, 2026, pages 114 to 120.']); c.save(y, 'CARD_2.png')
one(); two()
