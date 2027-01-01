#!/usr/bin/env python3
"""Draws CARD.png (Ring's clause on shared videos) and CARD_2.png (five makers, one passage each) from sources/. Python 3 and Pillow."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, WHO, words
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#9a3e20', '#ffe27a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 4200), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40, ('runs out', txt, b); return b
    def head(s, kick, title, z):
        s.t(L, 85, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 185, R, 188], fill=LINE); y = 225
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.02)
        return y + 50
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 30
        for l in src: s.t(L, y, l, 70, MUTE); y += 84
        s.i = s.i.crop((0, 0, W, y + 30))
    def passage(s, x, y, text, marked, size, right):
        ws = text.split(' '); hot = {}
        for k, m in enumerate(marked):
            q = m.split(' '); i = next(i for i in range(len(ws)) if ws[i:i + len(q)] == q); hot.update({j: k for j in range(i, i + len(q))})
        f = font('n', size, 480); sp = s.d.textlength(' ', font=f); rows = [[]]; cx = x
        for i, w in enumerate(ws):
            n = s.d.textlength(w, font=f)
            if cx + n > right: rows.append([]); cx = x
            rows[-1].append((i, w, cx, n)); cx += n + sp
        for row in rows:
            for i, w, a, n in row:
                if i in hot: s.d.rectangle([a - 10, y - size * .02, a + n + (sp if hot.get(i + 1) == hot[i] and i != row[-1][0] else 10), y + size * 1.06], fill=MARK)
            for i, w, a, n in row: s.d.text((a, y), w, font=f, fill=INK)
            y += int(size * 1.3)
        return y
    def save(s, n): assert s.i.height <= 1.25 * W, s.i.height; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def pieces(text, *parts):
    """the parts of one passage in their order, joined by dots; each must stand in the passage word for word"""
    at = 0
    for p in parts: at = text.index(p, at) + len(p)
    return ' ... '.join(parts)
def card1():
    c = Card(); y = c.head('Ring, Terms of Service, November 6, 2025', ['Send a doorbell video', 'by link, and Ring may', 'use it forever'], 270)
    q = words('ring', 'shared video')
    y = c.passage(L + 30, y + 20, '... ' + pieces(q, 'via a share link, you grant Ring an unlimited, nonexclusive, royalty-free, perpetual, irrevocable,', 'right to use,', 'modify, adapt, publish,', 'such Content throughout the world for any purpose in any media.'), ['via a share link,', 'perpetual, irrevocable,', 'for any purpose in any media.'], 158, R) + 50
    c.foot(y, ['This is for videos that you share through Ring, not for every recording. It is what the', "terms allow, not proof of what Ring did. The right is not exclusive.", 'Source: Ring, Terms of Service, section 2(d). The dots and the yellow are ours.']); c.save('CARD.png')
def card2():
    c = Card(); y = c.head("Five makers' own terms, 2025 and 2026", ['You agree once.', "These five makers' terms reach", 'the people around you.'], 212)
    show = {'ring': ('if you use it', lambda q: pieces(q, 'on behalf of yourself, all members of your household, and all other people'), 'all members of your household,'),
            'vizio': ('if Viewing Data is turned on', lambda q: pieces(q, 'the data partner may identify another device that shares an IP address'), 'another device that shares an IP address'),
            'gm': ('if it is enrolled in OnStar', lambda q: q, 'passenger seatbelts'),
            'miko': ('when somebody talks to it', lambda q: pieces(q, 'including the voices of other nearby persons'), 'the voices of other nearby persons'),
            'owlet': ('if you use it', lambda q: q.rstrip('.'), 'and your baby')}
    for w in WHO:
        cond, cut, mark = show[w['key']]; c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 34
        b = c.t(L, y, w['product'], 96, ACCT, 700); c.t(b[2] + 40, y + 17, cond, 76, INK2); y += 132
        y = c.passage(L + 30, y, '... ' + cut(words(w['key'], w['passage'])) + ' ...', [mark], 112, R) + 34
    c.foot(y, ["IP address: here, the home's internet connection. This is what the terms allow or", 'describe, not proof of what was done. Other makers were not compared.', 'Sources: Ring, VIZIO, GM, Miko and Owlet, terms and privacy policies.']); c.save('CARD_2.png')
card1(); card2()
