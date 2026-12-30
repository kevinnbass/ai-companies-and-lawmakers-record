"""python3 -IB build/count.py --check : counts the numbers of the picture and the page again from the tables and draws the picture a second time."""
import collections,csv,datetime as D,sys
from pathlib import Path
E=Path(__file__).resolve().parent.parent
def tab(n): return list(csv.DictReader(open(E/'tables'/n,newline='')))
def stop(w): print('count: FAIL: '+w); sys.exit(1)
def ck(w,a,b):
    print(w+':',a)
    if a!=b: stop(f'{w}: {a}, the page says {b}')
T=tab('pac_payments.csv'); O={r['bioguide'] for r in tab('the_147.csv')}; ck('the 147',len(O),147); P=[r for r in T if r['group']=='promise naming the vote']; per=lambda c:{'2019-2020':0,'2021-2022':1}.get(c,2)
def share(R):
    a=[0,0,0]; b=[0,0,0]
    for r in R: i=per(r['cycle']); v=float(r['amount_usd']); a[i]+=v; b[i]+=v*(r['objector_bioguide'] in O)
    return a,b,tuple(round(max(100*y/x,0),1) for x,y in zip(a,b))
a,b,s=share(P); ck('the eight PACs, percent',s,(18.0,3.9,19.5)); ck('since 2023, dollars for the 147 and for all candidates, in millions',(round(b[2]/1e6,2),round(a[2]/1e6,2)),(1.35,6.95))
net=collections.Counter(); who=collections.Counter()
for r in P:
    if r['objector_bioguide'] and per(r['cycle'])==2: net[r['objector_bioguide']]+=float(r['amount_usd']); who[r['objector']]+=float(r['amount_usd'])
ck('members paid since 2023',sum(v>0 for v in net.values()),90); ck('the most since 2023',who.most_common(1)[0],('Johnson (LA)',80500.0))
fi={}
for r in P:
    if r['objector_bioguide'] and r['date']>='2021-01-07' and float(r['amount_usd'])>0: fi[r['company']]=min(fi.get(r['company'],'9'),r['date'])
ck('first gift after the vote',fi,{'Amazon':'2022-09-22','Cisco':'2023-12-18','Google':'2023-06-30','Intel':'2022-03-21','Meta':'2023-06-28','Microsoft':'2023-04-28','Oracle':'2022-09-15','Texas Instruments':'2023-03-30'})
n=[r for r in T if r['group']=='no announced stop found']; ck('six other tech PACs, percent',(len({r['company'] for r in n})-1,share([r for r in n if r['company']!='SpaceX'])[2]),(6,(11.1,2.4,17.7))); ck('SpaceX, percent',share([r for r in n if r['company']=='SpaceX'])[2],(22.1,26.9,30.8))
WORDS=['18.0%','3.9%','19.5%','90 of the 147','22.1%, 26.9%, 30.8%']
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
