#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/passages.tsv (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words, number
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe066'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i', a='la'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def head(s, kick, title, z=236):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.05)
        return y + 60
    def passage(s, y, who, text, mark, size):
        """the passage word for word, the key words marked"""
        if who: s.t(L, y, who, 92, INK, 650); y += 145
        top = y; x0 = L + 75; text = '"' + text + '"'; a = text.index(mark); b = a + len(mark)
        f, g = font('n', size, 500), font('n', size, 700); sp = s.d.textlength(' ', font=f); rows = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p + (w[0] == '"') < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > R: rows.append([]); x = x0
            rows[-1].append((x, w, n, hot)); x += n + sp
        for l in rows:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 10, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 10), y + size * 1.1], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.28)
        s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y + 60
    def foot(s, y, src, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 40)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card1():
    c = Card(); y = c.head('Gemini, Google\'s AI, connected to your Gmail', ["Connect Gmail to Google's AI, and", 'strangers may read your mail'])
    y = c.passage(y, "Google's own help page:", words(1), 'human reviewers may also review some of your Gmail inbox', 186)
    n = number(3).replace('up to ', ''); c.t(L, y + 40, 'up to', 92, INK2, 600); b = c.t(L - 10, y + 130, n, 330, ACCT, 700); x = b[2] + 110
    for j, l in enumerate(('is how long Google keeps', 'chats that a reviewer', 'has seen, even if you', 'delete them')): c.t(x, y + 60 + 115 * j, l, 96, INK, 500)
    c.foot(y + 590, ['The 3 years are for reviewed chats, not for the inbox. Connecting Gmail is your choice.', 'Google says it takes privacy steps before reviews, except to address abuse or harm.', 'Source: Google, "About personalization with Connected Apps" and "Gemini Apps', 'Privacy Hub", as of January 1, 2027.'], 'CARD.png')
def card2():
    c = Card(); y = c.head('Gemini, Google\'s AI, connected to your Gmail', ["Google's own warning: don't connect", 'apps with confidential information'])
    y = c.passage(y, 'The warning:', words(5), "Please don't connect your apps to Gemini Apps if they contain confidential information", 138)
    y = c.passage(y, 'What reviewers can see even without feedback:', words(4), 'the summary may just be the email or file', 116)
    y = c.passage(y, 'What Google says it does first:', words(6), 'disconnecting interactions from your Google Account and reducing personal information', 100)
    c.foot(y, ['Reviewers see a part of the data from connected apps, not all of it. The user chooses', 'which apps to connect. Source: Google, "About personalization with Connected Apps",', 'as of January 1, 2027.'], 'CARD_2.png')
card1(); card2()
