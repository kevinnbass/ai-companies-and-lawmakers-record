import sys; from pathlib import Path
B=Path(__file__).resolve().parent; sys.path.insert(0,str(B)); import draw27 as d
import csv
T=[r for r in csv.DictReader(open(B.parent/'tables/lobbyists_and_old_bosses.csv',newline='')) if r['internship_only']!='yes']; y=[r for r in T if r['gave']=='yes']; N,n=len({r['lobbyist'] for r in T}),len({r['lobbyist'] for r in y}); p=round(100*len(y)/len(T)); q=10.5   # 10.5: count.py works it out from former_bosses, gifts_to_members and members
g=d.Fig(f'At least {n} of {N} AI and tech lobbyists gave money to their old boss in Congress',sub='People who once worked for a member of the 2025-2026 Congress. Own campaign gifts since January 2021, as reported',kicker='Lobbyists and former bosses',source='Lobbying reports to September 2026 and gift reports to June 2026, at lda.gov',height=1200)
g.dots(N,n,'Gave to a former boss','No such gift on record',height=.56); g.bars([('A former boss',p,f'{p}%',True),('Another member of the same party and chamber',q,f'{q}%',False)],title='How often these lobbyists gave to …'); sys.exit(0 if g.save(sys.argv[1] if len(sys.argv)>1 else str(B.parent/'CARD.png')) else 1)
