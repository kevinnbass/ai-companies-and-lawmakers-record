import sys; from pathlib import Path
B=Path(__file__).resolve().parent; sys.path.insert(0,str(B)); import draw27 as d
import csv,collections
n=collections.Counter(); s=collections.Counter()
for r in csv.DictReader(open(B.parent/'tables/bills_and_sides.csv',newline='')):
    if r['kind']=='AI bill': n[r['client']]+=1; s[r['client']]+=r['side_in_reports']!=''
W=[(x,x) for x in('Amazon','Meta','Google','Microsoft','OpenAI','IBM','Anthropic','Apple')]+[('TechNet (trade group)','TechNet'),('California Chamber of Commerce',)*2,('California Nurses Association',)*2,('SEIU California (union)','SEIU California')]
g=d.Fig('Amazon lobbied on 56 California AI bills. The legislature’s reports give its side on none',sub='Its lobbying reports name bills, not sides. Committee and floor reports often list who is for and against.',kicker='State AI bills',source='California lobbying reports through Sept. 30, 2026; committee and floor reports of the California Legislature.',height=1500)
g.groups([(l,[s[k],n[k]],[str(s[k]),str(n[k])]) for l,k in W],names=['Bills where a report gives its side','California AI bills it lobbied on']); sys.exit(0 if g.save(sys.argv[1] if len(sys.argv)>1 else str(B.parent/'CARD.png')) else 1)
