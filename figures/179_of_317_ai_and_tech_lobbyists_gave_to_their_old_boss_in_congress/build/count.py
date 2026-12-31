"""python3 -IB build/count.py --check : counts the numbers of the picture and the page again from the tables and draws the picture a second time."""
import collections,csv,datetime as D,sys
from pathlib import Path
E=Path(__file__).resolve().parent.parent
def tab(n): return list(csv.DictReader(open(E/'tables'/n,newline='')))
def stop(w): print('count: FAIL: '+w); sys.exit(1)
def ck(w,a,b):
    print(w+':',a)
    if a!=b: stop(f'{w}: {a}, the page says {b}')
import statistics
T=[r for r in tab('lobbyists_and_old_bosses.csv') if r['internship_only']!='yes']; y=[r for r in T if r['gave']=='yes']; who={r['lobbyist'] for r in T}; gave={r['lobbyist'] for r in y}
ck('lobbyists, gave, ties, ties with a gift, dollars',(len(who),len(gave),len(T),len(y),round(sum(float(r['total_usd']) for r in y))),(347,199,432,225,1485116))
b=lambda n:(sum(r['former_boss']==n for r in T),sum(r['former_boss']==n for r in y),round(sum(float(r['total_usd']) for r in y if r['former_boss']==n)))
ck('McConnell, Scalise, Cornyn, Schumer',(b('Mitch McConnell'),b('Steve Scalise'),b('John Cornyn'),b('Charles E. Schumer')[:2]),((12,12,75700),(12,9,204600),(5,5,93650),(13,5)))
ck('most former aides',collections.Counter(r['former_boss'] for r in T).most_common(1)[0],('Charles E. Schumer',13)); ck('by party',tuple((sum(r['party']==p for r in y),sum(r['party']==p for r in T)) for p in 'RD'),((117,207),(108,223)))
c=lambda n:(len({r['lobbyist'] for r in y if n in r['companies'].split('; ')}),len({r['lobbyist'] for r in T if n in r['companies'].split('; ')}))
ck('Amazon, Google, Meta, OpenAI, Anthropic',tuple(map(c,('Amazon','Google','Meta','OpenAI','Anthropic'))),((29,59),(34,54),(25,44),(10,13),(7,14))); ck('middle sum of a tie',round(statistics.median(float(r['total_usd']) for r in y)),3500)
F=tab('former_bosses.csv'); M={r['bioguide']:(r['party'],r['chamber']) for r in tab('members.csv')}; G={(r['person'],r['bioguide']) for r in tab('gifts_to_members.csv')}; al=collections.defaultdict(set); gr=collections.defaultdict(list)
for r in F: al[r['person']].add(r['bioguide'])
for q,v in M.items(): gr[v].append(q)
o=[]
for r in F:
    if r['internship_only']=='no': L=[q for q in gr[M[r['bioguide']]] if q not in al[r['person']]]; o.append(sum((r['person'],q) in G for q in L)/len(L))
ck('gifts to the other members of the same party and chamber, percent',(len(o),round(100*sum(o)/len(o),1)),(432,10.5))
WORDS=['199 of them','$1,485,116','10.5%','$204,600','$93,650']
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
