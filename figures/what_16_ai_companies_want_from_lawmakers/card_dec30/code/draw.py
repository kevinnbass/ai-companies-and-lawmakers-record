"""draws the card out of the two tables: python3 -I card_dec30/code/draw.py card_dec30 new.png"""
import csv,collections,re,sys
from PIL import Image,ImageChops,ImageDraw,ImageFont
D=sys.argv[1]; F=D+'/code/fonts/'
W,H=3000,3600; M=140
PAPER,INK,SEC,MUT,HAIR='#faf9f5','#141413','#4a4843','#77736a','#e1dcd0'
BLUE,RED,BOTH,NOS='#275a82','#b04130','#b9b3a4','#e1dcd0'
def font(name,size,wt):
    f=ImageFont.truetype(F+name,size); ax=f.get_variation_axes(); v=[]
    for a in ax:
        n=a['name']; n=n.decode() if isinstance(n,bytes) else n
        v.append(wt if 'eight' in n else min(max(size/4,a['minimum']),a['maximum']))
    f.set_variation_by_axes(v); return f
ser=lambda s,w=650:font('newsreader.woff2',s,w); sans=lambda s,w=400:font('inter.woff2',s,w)
# numbers and words: only from the two tables
T=lambda n:list(csv.DictReader(open(D+'/tables/'+n,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE)) if n.startswith('the_five') else list(csv.DictReader(open(D+'/tables/'+n,encoding='utf-8'),delimiter='\t'))
R=T('who_backed_public_money.tsv'); K=['for','both or conditional','lobbied or spoke, side not stated']; col='public money for AI, chips or research'
c=collections.Counter(r[col] for r in R); A=[c[k] for k in K]; assert len(R)==16 and sum(A)==16,A
Q=[(r['company'],r['year'],r['words'],'') for r in T('the_five_quotations.tsv')]; FIVE=[q[0] for q in Q]
assert len(FIVE)==5 and all(r[col]=='for' for r in R if r['company'] in FIVE)
nine=sum(r['signed the letter of Nov. 18, 2024']=='yes' and r[col]=='for' for r in R); assert nine==9,nine
im=Image.new('RGB',(W,H),PAPER); d=ImageDraw.Draw(im)
def wrap(t,f,w):
    out=[];l=''
    for x in t.split():
        n=(l+' '+x).strip()
        if d.textlength(n,font=f)>w and l: out.append(l);l=x
        else:l=n
    return out+[l]
def para(x,y,t,f,fill,w,lh):
    for l in wrap(t,f,w):
        assert d.textlength(l,font=f)<=w; d.text((x,y),l,font=f,fill=fill); y+=lh
    return y
d.text((M,110),'AI COMPANIES AND LAWMAKING',font=sans(72,600),fill=MUT); d.line((M,222,W-M,222),fill=HAIR,width=4)
y=para(M,262,"5 AI giants backed public money and say they need no permission",ser(150),INK,W-2*M,160)
y=para(M,y+22,"No permission to train AI on other people's work, that is. Records to December 17, 2026. One block is one company.",sans(74),SEC,W-2*M,92)
gap=12; bw=(W-2*M-15*gap)/16
def panel(y,big,label,v):
    f=ser(170,700); d.text((M,y),big,font=f,fill=INK); x=M+d.textlength(big,font=f)+50
    para(x,y+20,label,sans(76,600),INK,W-M-x,92)
    y+=222; i=0; v=[5,8,1,2]; cols=[RED,BLUE,BOTH,NOS]; names=['yes, quoted below','more yes','both or conditional','no side stated']; assert v[0]+v[1]==A[0] and v[0]==len(FIVE)
    for n,c in zip(v,cols):
        for _ in range(n):
            x=M+i*(bw+gap); d.rounded_rectangle((x,y,x+bw,y+170),14,fill=c); i+=1
    y+=200; x=M
    for n,c,nm in zip(v,cols,names):
        t=f'{n} {nm}'; f=sans(70,600 if 'yes' in nm else 400)
        d.rounded_rectangle((x,y+18,x+48,y+66),8,fill=c,outline=MUT if c==PAPER else None,width=4); d.text((x+66,y),t,font=f,fill=INK); x+=66+d.textlength(t,font=f)+52
    assert x-52<=W-M,(x,'legend'); return y+100
y=panel(y+80,'13 of 16','have backed public money for AI, chips or research',A)
y=para(M,y+70,"These five argue that they need no permission to train AI on other people's work",ser(104),INK,W-2*M,116)
y+=40; d.line((M,y,W-M,y),fill=HAIR,width=4); y+=44
for c,yr,q,_ in Q:
    d.text((M,y),c,font=sans(72,700),fill=INK); d.text((M+440,y),yr,font=sans(72),fill=MUT)
    y=para(M+670,y,q,sans(72),INK,W-2*M-670,88)+30
d.line((M,y,W-M,y),fill=HAIR,width=4); y+=22
y=para(M,y,'Nine of the 13 signed a letter for a research resource for people outside the big companies. Google also backs a way for creators to opt out. Sources: company letters, hearings, lobbying reports.',sans(70),MUT,W-2*M,84)
print('foot',y); assert y<=H-60
im=im.crop((0,0,W,int(y+90))); H=im.height
out=sys.argv[2]; im.save(out)
same=ImageChops.difference(im,Image.open(D+'/CARD.png').convert('RGB')).getbbox() is None if im.size==Image.open(D+'/CARD.png').size else False
print('card:', 'SAME, pixel by pixel' if same else 'DIFFERENT'); sys.exit(not same)
