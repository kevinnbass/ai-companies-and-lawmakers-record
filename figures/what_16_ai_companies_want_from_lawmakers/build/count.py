"""python3 -IB build/count.py --check : counts the numbers of the picture and the page again from the tables and draws the picture a second time."""
import collections,csv,datetime as D,sys
from pathlib import Path
E=Path(__file__).resolve().parent.parent
def tab(n): return list(csv.DictReader(open(E/'tables'/n,newline='')))
def stop(w): print('count: FAIL: '+w); sys.exit(1)
def ck(w,a,b):
    print(w+':',a)
    if a!=b: stop(f'{w}: {a}, the page says {b}')
R=tab('all_224_cases.csv'); a=collections.Counter(r['answer'] for r in R); m=collections.defaultdict(collections.Counter)
for r in R: m[r['column']][r['answer']]+=1
v=lambda c:tuple(m[c][k] for k in('for','both or conditional','against'))
ck('companies, kinds, cases',(len({r['company'] for r in R}),len(m),len(R)),(16,14,224))
ck('a view, a flat no, no side found',(a['for']+a['both or conditional']+a['against'],a['against'],a['lobbied or spoke, side not stated']),(139,22,52))
ck('public money: yes, both, no',v('Public money'),(13,1,0)); ck('job training, visas',v('Job training, visas'),(12,2,0)); ck('duties to rights holders',v('Duties to rights holders'),(0,1,7))
ck('tighter chip export controls',v('Tighter chip export controls'),(2,8,3)); ck('federal bar on state AI laws',v('Federal bar on state AI laws'),(6,3,0))
WORDS=['Thirteen of the 16','52 more cases','Seven are against duties to rights holders']
def same():
    import subprocess,sys,tempfile
    from PIL import Image,ImageChops
    with tempfile.TemporaryDirectory() as t:
        z=subprocess.run([sys.executable,'-IB',str(E/'build/draw_card.py'),t+'/x.png'],capture_output=True,text=True)
        if z.returncode: stop('the picture was not drawn: '+z.stderr[-300:])
        a=Image.open(E/'CARD.png').convert('RGB'); b=Image.open(t+'/x.png').convert('RGB')
        if a.size!=b.size: stop('the size of the picture')
        d=ImageChops.difference(a,b).convert('L').histogram()
        if sum(d[40:])>a.size[0]*a.size[1]*.002: stop('the picture drawn again is another one')
page=(E/'README.md').read_text()+(E/'ALT.txt').read_text()
for w in WORDS:
    if w not in page: stop('not on the page: '+w)
if '--check' in sys.argv: same()
print('count: PASS')
