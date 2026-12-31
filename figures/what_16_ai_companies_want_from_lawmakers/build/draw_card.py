import sys; from pathlib import Path
B=Path(__file__).resolve().parent; sys.path.insert(0,str(B)); import draw27 as d
import csv
R=list(csv.DictReader(open(B.parent/'tables/all_224_cases.csv',newline=''))); C={(r['company'],r['column']):r['answer'] for r in R}; CO=list(dict.fromkeys(r['company'] for r in R)); Q=list(dict.fromkeys(r['column'] for r in R))
K={'for':('for','Yes'),'against':('against','No'),'both or conditional':('mixed','Both'),'lobbied or spoke, side not stated':('only',''),'nothing found':('none','')}
n=sum(v in('for','against','both or conditional') for v in C.values())
g=d.Fig('16 AI companies on 14 kinds of bills',sub=f'Records show a view in at least {n} of {len(C)} cases. Does the company want it?',kicker='AI companies and lawmaking',source='company statements, letters to agencies, hearing records, state registers and lobbying reports. Data to December 17, 2026.',height=1400)
g.grid(CO,Q,lambda r,c:K[C[r,c]],names={'for':'Yes','against':'No','mixed':'Both or conditional','only':'Lobbied or spoke, no side stated','none':'Not in these records'}); sys.exit(0 if g.save(sys.argv[1] if len(sys.argv)>1 else str(B.parent/'CARD.png')) else 1)
