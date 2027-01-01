#!/usr/bin/env python3
"""Draws CARD.png (the contract's list, the title, the federal rule) and CARD_2.png (the list in special education) from sources/. Python 3 and Pillow."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#cfcabb', '#9a3e20', '#ffe27a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 4200), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col); b = s.d.textbbox((x, y), txt, font=f); assert b[0] >= 40 and b[2] <= W - 40, ('runs out', txt, b); return b
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.04)
        return y + 50
    def rows(s, text, marked, size, x, right):
        ws = text.split(' '); hot = {}
        for k, m in enumerate(marked):
            q = m.split(' '); i = next(i for i in range(len(ws)) if ws[i:i + len(q)] == q); hot.update({j: k for j in range(i, i + len(q))})
        f = font('n', size, 480); sp = s.d.textlength(' ', font=f); rows = [[]]; cx = x
        for i, w in enumerate(ws):
            n = s.d.textlength(w, font=f)
            if cx + n > right: rows.append([]); cx = x
            rows[-1].append((i, w, cx, n)); cx += n + sp
        return rows, hot, f, sp
    def box(s, y, head, text, marked, size):
        """a white box with a passage in it, the key words in yellow"""
        s.t(L, y, head, 88, INK, 650); y += 125
        rows, hot, f, sp = s.rows(text, marked, size, L + 65, R - 50); step = int(size * 1.3); h = step * len(rows) + 72
        s.d.rectangle([L, y, R, y + h], fill='#ffffff', outline=LINE, width=4); ty = y + 50
        for row in rows:
            for i, w, a, n in row:
                if i in hot: s.d.rectangle([a - 10, ty - size * .01, a + n + (sp if hot.get(i + 1) == hot[i] and i != row[-1][0] else 10), ty + size * 1.06], fill=MARK)
            for i, w, a, n in row: s.d.text((a, ty), w, font=f, fill=INK)
            ty += step
        return y + h + 65
    def foot(s, y, src):
        for l in src: s.t(L, y, l, 68, MUTE); y += 84
        s.i = s.i.crop((0, 0, W, y + 50))
    def save(s, n): assert s.i.height <= 1.25 * W, s.i.height; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def pieces(text, *parts):
    """the parts of one passage in their order, joined by dots; each must stand in the passage word for word"""
    at = 0
    for p in parts: at = text.index(p, at) + len(p)
    return ' ... '.join(parts)
def card1():
    c = Card(); y = c.title(85, ['Schools can give AI companies', "children's records", 'without asking parents'], 222)
    q = words('k12_terms', 'what may come in')
    y = c.box(y, "What may come in, by Anthropic's contract for schools", '... ' + pieces(q, 'first and last name;', 'grades, evaluations, and test results; discipline records; special education data;') + ' ...', ['discipline records;', 'special education data;'], 136)
    y = c.box(y, 'The title that the contract gives Anthropic', '... ' + pieces(words('k12_terms', 'school official'), 'Anthropic will act as a School Official.'), ['School Official.'], 136)
    a, b = words('ferpa', 'no consent needed'), words('ferpa', 'outside company as school official')
    y = c.box(y, 'The federal rule on giving records to a school official', pieces(a, 'An educational agency or institution may disclose', 'without the consent required by §99.30') + ' ...', ['without the consent'], 136)
    c.foot(y, ['Only if the school keeps direct control of the records, has the authority, and meets the', 'other conditions. This is what may be given, not proof that it was. The yellow is ours.', 'Sources: Anthropic, U.S. K-12 Terms, August 28, 2026; 34 CFR 99.31(a), FERPA.']); c.save('CARD.png')
def card2():
    c = Card(); y = c.title(85, ['In special education', 'the school must write down', 'who got the records'], 236)
    q = words('crosswalk', 'list in special education')
    y = c.box(y, 'Special education records: the rule', pieces(q, 'Each participating agency must keep a record of parties obtaining access', 'including the name of the party, the date access was given, and the purpose'), ['the name of the party,', 'the date access was given,', 'the purpose'], 136)
    y = c.box(y, 'Other school records: who can stay off the list', pieces(words('ferpa', 'exceptions from the list'), 'Paragraph (a) of this section does not apply if', 'the disclosure was to:') + ' ... A school official ...', ['A school official'], 136)
    assert words('ferpa', 'school officials are an exception from the list').startswith('A school official')
    c.foot(y, ['Paragraph (a) is the duty to keep a list. The special education list leaves out parents and', "the school's authorized employees. An AI company can count as a school official.", 'Sources: 34 CFR 300.614, IDEA; 34 CFR 99.32, FERPA. The dots and the yellow are ours.']); c.save('CARD_2.png')
card1(); card2()
