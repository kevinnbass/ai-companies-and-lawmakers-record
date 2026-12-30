import sys; from pathlib import Path
B=Path(__file__).resolve().parent; sys.path.insert(0,str(B)); import draw27 as d
import csv
T=list(csv.DictReader(open(B.parent/'tables/pac_payments.csv',newline=''))); per=lambda c:{'2019-2020':0,'2021-2022':1}.get(c,2); M=['Jan.','Feb.','March','April','May','June','July','Aug.','Sept.','Oct.','Nov.','Dec.']
def row(l,R):
    a=[0,0,0]; b=[0,0,0]
    for r in R: i=per(r['cycle']); v=float(r['amount_usd']); a[i]+=v; b[i]+=v*bool(r['objector_bioguide'])
    p=[max(100*y/x,0) for x,y in zip(a,b)]; return l,p,['0%' if v<=0 else f'{v:.1f}%' for v in p]
fi={}
for r in T:
    if r['group']=='promise naming the vote' and r['objector_bioguide'] and r['date']>='2021-01-07' and float(r['amount_usd'])>0: fi[r['company']]=min(fi.get(r['company'],'9'),r['date'])
rows=[]
for c in sorted(fi,key=fi.get): y,m,q=fi[c].split('-'); rows.append(row(f'{c}: {M[int(m)-1]} {int(q)}, {y}',[r for r in T if r['company']==c]))
n=[r for r in T if r['group']=='no announced stop found']; rows+=[row('Compared: six tech PACs, no announced stop found',[r for r in n if r['company']!='SpaceX']),row('SpaceX: no announced stop found',[r for r in n if r['company']=='SpaceX'])]
g=d.Fig('Eight tech PACs stopped gifts to the 147 who voted against certifying the 2020 election. All eight resumed','Share of each PAC’s money for candidates that went to the 147. The date is the PAC’s first gift to one of them after the vote.','Company PACs','the PACs’ reports to the Federal Election Commission, filed to Nov. 23, 2026; House and Senate votes of Jan. 6–7, 2021',1500)
g.groups(rows,['2019–20','2021–22','Since 2023']); sys.exit(0 if g.save(sys.argv[1] if len(sys.argv)>1 else str(B.parent/'CARD.png')) else 1)
