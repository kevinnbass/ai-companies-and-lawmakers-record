"""python3 -IB build/count.py --check : counts the numbers of the picture and the page again from the tables and draws the picture a second time."""
import collections,csv,datetime as D,sys
from pathlib import Path
E=Path(__file__).resolve().parent.parent
def tab(n): return list(csv.DictReader(open(E/'tables'/n,newline='')))
def stop(w): print('count: FAIL: '+w); sys.exit(1)
def ck(w,a,b):
    print(w+':',a)
    if a!=b: stop(f'{w}: {a}, the page says {b}')
T=tab('bills_and_sides.csv'); R=tab('reports_read.csv'); am=[r for r in T if r['kind']=='AI bill' and r['client']=='Amazon']; s=collections.Counter(r['status'] for r in am)
ck('bills, with a side',(len(am),sum(r['side_in_reports']!='' for r in am)),(56,0)); ck('law, law without the AI part, vetoed, did not pass',(s['Became law'],s['Became law without its AI part'],s['Vetoed'],s['Did not pass']),(26,3,9,18))
ck('reports, with a side for Amazon',(len(R),sum(r['amazon_given_a_side']!='no' for r in R)),(505,0)); ck("TechNet against, for if amended",(sum(r['technet_side'].startswith('oppose') for r in am),sum(r['technet_side'].startswith('support') for r in am)),(41,1))
c={k:(sum(r['side_in_reports']!='' for r in T if r['kind']=='AI bill' and r['client']==k),sum(r['kind']=='AI bill' and r['client']==k for r in T)) for k in('Meta','Google','Microsoft','OpenAI','IBM','Anthropic','Apple','TechNet','California Nurses Association')}
ck('the others: with a side, bills',c,{'Meta':(0,47),'Google':(3,44),'Microsoft':(3,21),'OpenAI':(2,19),'IBM':(1,13),'Anthropic':(3,9),'Apple':(0,9),'TechNet':(61,81),'California Nurses Association':(15,76)})
ck('other bills that Amazon backed',sum(r['kind']=='other bill' for r in T),7)
WORDS=['all 505','41 of the 56','seven other bills','three of 44 for Google']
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
