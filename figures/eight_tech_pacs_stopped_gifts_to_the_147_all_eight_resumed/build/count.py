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
    for r in R: i=per(r['cycle']); v=float(r['kept_usd']); a[i]+=v; b[i]+=v*(r['objector_bioguide'] in O)
    return a,b,tuple(round(max(100*y/x,0),1) for x,y in zip(a,b))
a,b,s=share(P); ck('the eight PACs, percent',s,(17.9,4.0,19.5)); ck('since 2023, dollars for the 147 and for all candidates, in millions',(round(b[2]/1e6,2),round(a[2]/1e6,2)),(1.35,6.92))
net=collections.Counter(); who=collections.Counter()
for r in P:
    if r['objector_bioguide'] and per(r['cycle'])==2: net[r['objector_bioguide']]+=float(r['kept_usd']); who[r['objector']]+=float(r['kept_usd'])
ck('members paid since 2023',sum(v>0 for v in net.values()),91); ck('the most since 2023',who.most_common(1)[0],('Johnson (LA)',80500.0))
fi={}
for r in P:
    if r['objector_bioguide'] and r['date']>='2021-01-07' and float(r['kept_usd'])>0: fi[r['company']]=min(fi.get(r['company'],'9'),r['date'])
ck('first gift after the vote',fi,{'Amazon':'2022-09-22','Cisco':'2023-12-18','Google':'2023-06-30','Intel':'2022-03-21','Meta':'2023-06-28','Microsoft':'2023-04-28','Oracle':'2022-09-15','Texas Instruments':'2023-03-30'})
n=[r for r in T if r['group']=='no announced stop found']; ck('five other tech PACs, percent',(len({r['company'] for r in n})-1,share([r for r in n if r['company']!='SpaceX'])[2]),(5,(11.5,2.5,18.0))); ck('SpaceX, percent',share([r for r in n if r['company']=='SpaceX'])[2],(20.9,27.0,30.7))
ck('all six other tech PACs, percent',share(n)[2],(14.8,12.1,25.3)); ck('HPE, Samsung, Qualcomm: 2019-20 and 2021-22, percent',[share([r for r in n if r['company']==c])[2][:2] for c in('HPE','Samsung','Qualcomm')],[(13.2,4.7),(15.0,0),(3.5,0)])
q=[r for r in P if r['company']=='Intel' and r['cycle']=='2021-2022' and r['objector_bioguide'] in O and float(r['kept_usd'])>0]; ck('Intel in 2021-22, dollars and members',(sum(float(r['kept_usd']) for r in q),len({r['objector_bioguide'] for r in q})),(94500.0,29))
pc=lambda R:', '.join('0%' if v<=0 else f'{v:.1f}%' for v in share(R)[2]); six=[r for r in T if r['company'] in('HPE','Samsung','Qualcomm','SAP','Broadcom','Infineon')]; ck('payments and reports of the six PACs looked up',(len(six),len({r['report_number'] for r in six})),(1940,238)); ck('first gift of SAP to one of the 147',min(r['date'] for r in T if r['company']=='SAP' and r['objector_bioguide'])[:4],'2023'); ck('payments without a report number',sum(not r['report_number'] for r in T),0)
WORDS=['17.9%','4.0%','19.5%','$1.35 million of $6.92 million','91 of the 147','20.9%, 27.0%, 30.7%','14.8%, 12.1%, 25.3%','$94,500 to 29 of them']+[c+', '+D.date.fromisoformat(fi[c]).strftime('%B %-d, %Y')+': '+pc([r for r in P if r['company']==c]) for c in fi]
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
