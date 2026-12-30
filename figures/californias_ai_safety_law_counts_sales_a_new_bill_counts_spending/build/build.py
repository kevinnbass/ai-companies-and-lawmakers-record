"""python3 build/build.py : the table and CARD.png from the saved files. --check : makes the table again and counts a second way."""
import sys,os,re,csv,hashlib
sys.dont_write_bytecode=True
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,P+'/build'); T=P+'/tables/bills.tsv'
H=3400   # height of the card
KEY='anthropic_2024_against_the_dollar_line'
rd=lambda f:list(csv.DictReader(open(f,encoding='utf8'),delimiter='\t',quoting=csv.QUOTE_NONE))
txt=lambda n:re.sub(r'\s+',' ',open(P+'/sources/'+n,encoding='utf8').read())
clean=lambda t:re.sub(r'\s+',' ',re.sub(r'(?<![\w$,.^])\d{1,4}(?= )','',t)).strip()   # line numbers of the printed bills
B=[{k:(v or '') for k,v in r.items()} for r in rd(P+'/build/bills.tsv')]
LANE={'SALES':0,'SALES AND SPENDING':0,'SALES OR SPENDING':1,'SPENDING':1,'NO SIZE LINE':1}
A={2023:(41,433),2024:(386,2522),2025:(4585,7326)}   # Anthropic: sales; compute and infrastructure, millions of dollars
VERDICT={(False,True):"Under the law's sales line. Over the bill's spending line.",(True,True):'Over both lines.'}
def table():
    o=['bills\tday\twhat_happened\ttraining_line\twho_bears_the_heavy_duties\t'+KEY+'\twords_of_the_text\tfile']
    for r in B: o.append('\t'.join([r['place'],r['day'],r['what_happened'],r['line'],r['who'],r[KEY],r['words'],f"sources/bills/{r['bill']}.txt"]))
    return '\n'.join(o)+'\n'
def card():
    from look import Card,serif,sans,M,W,INK,INK2,MUTED,PAPER,ACC,ACCT
    c=Card(H); c.kicker("Anthropic's first years, by its own books"); c.y+=50
    c.para("California's AI law waits for your sales. A new bill doesn't.",serif(192),lh=1.06); c.y+=70; c.rule(10)
    x0=M+430; X=lambda v:x0+(W-M-x0)*v/7326
    for y in A:
        s,k=A[y]; c.y+=120; t=c.y; c.text(M,t+112,str(y),serif(150,650))
        for j,(v,cap,cl,lim) in enumerate(((s,'sales',INK,500),(k,'on computing',ACC,100))):
            yy=t+j*178; over=v>lim; c.d.rectangle((x0,yy,X(v),yy+112),fill=cl)
            mark=INK2 if j==0 else ACCT; c.d.rectangle((X(lim)-5,yy-28,X(lim)+5,yy+140),fill=mark)
            if over: c.d.rectangle((X(lim)-5,yy,X(lim)+5,yy+112),fill=PAPER)   # the line stays visible on the bar
            lab=(f'${v/1000:.1f} billion ' if v>=1000 else f'${v} million ')+cap; f=sans(88,700)
            wide=X(v)-x0>c.w(lab,f)+140
            c.text(X(v)-35 if wide else max(X(v),X(lim))+40,yy+84,lab,f,PAPER if wide else (INK if j==0 else ACCT),'rs' if wide else 'ls')
            if y==2023: c.text(W-M,yy+84,("law's line: $500 million" if j==0 else "bill's line: $100 million"),sans(80,500),INK2,'rs')
        c.text(x0,t+178*2+90,VERDICT[(s>500,k>100)],sans(88,700),INK2); c.y=t+178*2+122; c.rule(34)
    c.y+=16; c.para('Neither text was in force then. This runs the two lines over the numbers.',sans(82,700),lh=1.3)
    c.y+=6; c.para("The law counts only models trained with more than 10^26 operations, the bill above 10^25. Epoch AI's estimates put Anthropic above the bill's computing line from 2024; the 2024 figure is speculative. Computing also serves customers.".replace('10^26','10\u00b2\u2076').replace('10^25','10\u00b2\u2075'),sans(80,450),INK2,lh=1.3)
    c.y+=6; c.para('Sources: Anthropic prospectus, November 18, 2026. California SB\u00a053. California AB\u00a01, filed December 7, 2026.',sans(74,450),MUTED,lh=1.3)
    print('height used',c.y,'of',c.h); assert c.y<c.h-60; c.save(P+'/CARD.png')
def check():
    assert open(T,encoding='utf8').read()==table(); print('table: same as saved,',len(B),'rows')
    for l in rd(P+'/sources.tsv'): assert hashlib.sha256(open(P+'/'+l['file'],'rb').read()).hexdigest()==l['sha256'],l['file']
    q=0
    for r in B:
        for b in [r['bill']]+r['twins'].split():
            t=txt(f'bills/{b}.txt')
            if r['words']: assert clean(r['words']) in clean(t),b; q+=1
            if r['line'] in('10^25','10^26'):
                e=r['line'][-2:]; assert re.search(rf'10\s*[\^§ˆº. ]\s*(?:\[ 26 \] )?{e}\b|\b10{e}\b|\b1,0{e}\b|10 to the {e}th power',t) or (e=='26' and re.search(r'twenty-sixth power|100(?:,000){{8}}'.replace('{{','{').replace('}}','}'),t)) or (e=='25' and 'septillion' in t),('line',b)
    print('quotations found in the texts of',q,'bills')
    # second count of who pays: from the bills' own words, not from the hand-made column
    for r in B:
        w=r['words']; sales=bool(re.search('revenue',w)); spend=bool(re.search('spent|cost|expend|incurred|investments|in training',w))
        own='SALES AND SPENDING' if sales and spend and '; and (B)' in w else 'SALES OR SPENDING' if (sales and spend) else 'SALES' if sales else 'SPENDING' if spend else 'NO SIZE LINE'
        assert own==r['who'],(r['bill'],own)
    for g in LANE: print(' ',g,sum(r['who']==g for r in B))
    law=[r for r in B if r['what_happened']=='LAW']; assert len(law)==4 and all(r['who']=='SALES' and 'five hundred million' in r['words']+'five hundred million'*('$500,000,000' in r['words']) and r['line']=='10^26' for r in law); print('laws: 4, all by sales above $500 million')
    late=[r for r in B if r['day']>='2026-09-01']; early=[r for r in B if r['day']<'2026-09-01']
    print('since Sept. 2026:',len(late),'bills, by sales only',sum(LANE[r['who']]==0 for r in late),'| at 10^25:',sum(r['line']=='10^25' for r in late),'| before:',len(early),'at 10^25:',sum(r['line']=='10^25' for r in early))
    a=txt('assure_act_text.txt'); assert 'incurred more than one hundred million dollars ($100,000,000) in expenditures that contributed to the research or development of frontier models in the preceding 12 months' in a and 'less than ten million dollars ($10,000,000)' in a and 'compensate its assigned embedded evaluators at a reasonable market rate' in a and 'at least 30 days before first initiating the training' in a
    for t in(a,txt('bills/ca-20272028-AB1.txt')): assert '500,000,000' not in t and 'five hundred million' not in t
    assert '500,000,000' in txt('bills/ca-20252026-SB53.txt'); print('AB 1: $100 million of spending; no $500 million line in either copy (the same search finds it in SB 53)')
    i=a.index('22757.12.3. '); n=a[i:a.index('SEC. 5. Section 22757.12.7')]
    for w in('A frontier developer shall do all of the following','likelihood of a catastrophic risk materializing is negligible before using or releasing','active and continuous human oversight','Retained for at least five years','Suspend the research, development, assessment, use, and release'): assert w in n,w
    assert 'large frontier developer shall' not in n and 'the greater of one million dollars ($1,000,000) or ____ percent' in a and 'per violation per day' in a and 'limit the frontier developers required to publish a transparency report to a large frontier developer' in a; print('AB 1, section 22757.12.3: binds every frontier developer, from $10 million of spending')
    z=txt('bills/ca-20272028-SB27.txt'); assert 'five hundred million dollars ($500,000,000) in the preceding calendar year' in z and 'incurred more than one billion dollars ($1,000,000,000) in expenditures' in z; print('SB 27: $500 million of sales; extra duties above $1 billion of spending')
    p=txt('anthropic_prospectus_extract.txt')
    assert 'Revenue $ 41 $ 386 $ 4,585' in p and 'Compute and infrastructure 433 2,522 7,326' in p
    pc=[int(x.replace(',','')) for x in re.search(r'Compute and infrastructure ([\d,]+) (\d+) (\d+) 172 57',p).groups()]
    for (y,(s,k)),z in zip(A.items(),pc): print(' ',y,'sales',s,'computing',k,'own share',round(100*k/s),'printed',z); assert abs(100*k/s-z)<=6
    assert 41+345==386 and 'increased by $345 million' in p and abs(433*5.82-2522)<4; print('share of the 2024 computing that crosses $100 million:',round(100*100/2522,1),'%')
    s=open(P+'/sources/sb1047_floor_analysis.txt',encoding='utf8').read(); o=[l for l in re.search(r'OPPOSITION:\(Verified10/7/24\)(.*?)ARGUMENTS IN',s,re.S)[1].split('\n') if l.strip()]
    s=open(P+'/sources/sb53_floor_analysis.txt',encoding='utf8').read(); o2=[l for l in re.search(r'OPPOSITION:\(Verified9/9/25\)(.*?)ARGUMENTS IN',s,re.S)[1].split('\n') if l.strip()]
    print('opponents listed: SB 1047',len(o),'(with Y Combinator:',any('Y Combinator' in l for l in o),') | SB 53',len(o2)); assert (len(o),len(o2))==(159,8) and 'It would impose no burden on smaller companies' in s
    x=txt('posts_extract.tsv')
    for w in('most startups will continue to be exempt while Anthropic and other large players will be covered','Opus 5.5 would not have been subject to regulation','too early for us to take a position'): assert w in x,w; print('post:',w)
    f=txt('anthropic_framework_2026-06_extract.txt'); assert 'spend more than $1 billion per year on AI research and development' in f
    b=txt('bis_proposed_rule_2024-20529.txt'); assert '5,000 hours per year' in b and 'between zero and 15 companies' in b
    e=txt('engine_letter_sb1047_extract.txt'); assert 'the threshold should be revised downward to expand the number of entities regulated' in e
    m=rd(P+'/sources/epoch_models_extract.tsv'); h=[r for r in m if float(r['flop'])>1e25]; g={o.strip() for r in h for o in r['organization'].split(',')}; print('Epoch: above 10^25',len(h),'models of',len(g),'organizations; above 10^26',sum(float(r['flop'])>1e26 for r in h))
    c={r['model']:(float(r['flop']),r['confidence']) for r in m if r['organization']=='Anthropic'}; assert c['Claude 2'][0]<1e25<c['Claude 3.5 Sonnet'][0]<c['Claude 3.7 Sonnet'][0]<1e26 and c['Claude 3.5 Sonnet'][1]=='Speculative'; print('Epoch, Anthropic:',c)
    pages()
def pages():
    # every number of the card stands in ALT.txt and README.md, and the card is squarish
    import struct
    alt,rm=(open(P+'/'+f,encoding='utf8').read() for f in('ALT.txt','README.md'))
    for w in('$41 million','$433 million','$386 million','$4.6 billion','$7.3 billion','$500 million','$100 million','10^26','10^25'): assert w in alt and w in rm,w
    w,h=struct.unpack('>II',open(P+'/CARD.png','rb').read(24)[16:]); assert w>=3000 and h<=1.25*w; print('card:',w,'by',h); print('CHECK OK')
if __name__=='__main__':
    if '--check' in sys.argv: check()
    else: open(T,'w',encoding='utf8').write(table()); card()
