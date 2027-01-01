"""Draws CARD.png, its two small copies and ALT.txt from build/card.json, with the letters and colors of bigcard.py.
This card has one number and three passages of the same bill, which bigcard.py's own rules don't allow."""
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bigcard
from PIL import Image

d = json.loads((HERE/'card.json').read_text(encoding='utf-8'))
assert len(d['title'].replace('*', '').split()) <= 12 and sum(map(len, d['foot'])) <= 420
im, n = bigcard.Card(bigcard.curl(d)).draw(HERE)
assert im.height <= 1.25*im.width, im.size
out = HERE.parent/'CARD.png'
im.save(out)
for w in (390, 1000):
    im.resize((w, round(im.height*w/im.width)), Image.Resampling.LANCZOS).save(out.with_name(f'CARD_{w}.png'))
out.with_name('ALT.txt').write_text(bigcard.alt(d), encoding='utf-8')
print('ok', im.size, n)
