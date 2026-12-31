"""cut.py PAGE.png : cuts lines 15 to 22 out of page 120 of the FRONTIER Act 2.0 print, drawn at 600 dots an inch (pdftoppm -f 120 -l 120 -r 600 -png)."""
import sys
from pathlib import Path
from PIL import Image
D = Path(__file__).resolve().parent/'crops'
k, X, Y = 600/72, 120, 437
r = lambda v, o: round((v-o)*k)
Image.open(sys.argv[1]).convert('RGB').crop((round(X*k), round(Y*k), round(492*k), round(637*k))).save(D/'frontier_2_0_p120.png', optimize=True)
B = [(321, 464.5, 488, 479), (204, 490.5, 445, 505)]
(D/'yellow.tsv').write_text(''.join('\t'.join(map(str, (r(a, X), r(b, Y), r(c, X), r(d, Y))))+'\n' for a, b, c, d in B))
