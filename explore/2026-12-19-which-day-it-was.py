"""One cross-stitch per woman, Vienna General Hospital, 1841-46.
Yearly counts are Semmelweis's (from memory). The placing of each woman on a
day is random: the yearly totals are exact, the days are invented."""
import datetime as dt, numpy as np
from PIL import Image, ImageDraw, ImageFont
Y={1841:(3036,237,2442,86),1842:(3287,518,2659,202),1843:(3060,274,2739,164),
   1844:(3157,260,2956,68),1845:(3492,241,3241,66),1846:(4010,459,3754,105)}
FIRST={0,2,4,5}   # Mon, Wed, Fri, Sat (4pm to 4pm); the others go to the second clinic
rng=np.random.default_rng(1847)
tot=np.array(list(Y.values())).sum(0); nd=[0,0]
cloth={}
for y,(b1,d1,b2,d2) in Y.items():
    days=[dt.date(y,1,1)+dt.timedelta(i) for i in range((dt.date(y+1,1,1)-dt.date(y,1,1)).days)]
    c=np.array([0 if d.weekday() in FIRST else 1 for d in days])
    cols=[None]*len(days)
    for k,(b,d) in enumerate(((b1,d1),(b2,d2))):
        idx=np.flatnonzero(c==k); nd[k]+=len(idx)
        dead=np.zeros(b,bool); dead[rng.choice(b,d,replace=False)]=True
        where=rng.integers(0,len(idx),b)
        for j,i in enumerate(idx): cols[i]=(k,dead[where==j])
    cloth[y]=cols
r1,r2=tot[1]/tot[0],tot[3]/tot[2]
print("totals",tot,"rates %.4f %.4f ratio %.2f"%(r1,r2,r1/r2))
print("excess deaths, first clinic at second's rate: %.0f"%(tot[1]-tot[0]*r2))
print("admission days",nd,"women per day %.2f %.2f"%(tot[0]/nd[0],tot[2]/nd[1]))
for y,(a,b,c,d) in Y.items():
    k=[sum(1 for q in cloth[y] if q[0]==z) for z in(0,1)]
    print(y,"%.1f%% %.1f%%  per day %.1f %.1f"%(100*b/a,100*d/c,a/k[0],c/k[1]))
print("stitches",sum(len(q[1]) for v in cloth.values() for q in v),"red",sum(q[1].sum() for v in cloth.values() for q in v))
S=7; M=150; H=max(len(q[1]) for v in cloth.values() for q in v)+3
GAP=14; W=2*M+(366+GAP)*S; BH=H*S; T=150; MID=170
im=Image.new("RGB",(W,T+12*BH+MID+110),(236,228,211)); D=ImageDraw.Draw(im)
a=np.asarray(im).astype(int)           # linen weave
a=a+rng.normal(0,3,a.shape[:2])[...,None]; a[::S]-=7; a[:,::S]-=7
im=Image.fromarray(a.clip(0,255).astype("uint8")); D=ImageDraw.Draw(im)
def font(s,i=False):
    for p in ("/System/Library/Fonts/Supplemental/Georgia%s.ttf"%(" Italic" if i else ""),):
        try: return ImageFont.truetype(p,s)
        except OSError: pass
    return ImageFont.load_default(s)
INK=(70,62,54); BLUE=(142,158,172); RED=(168,24,32)
def col(x,base,dead):
    for j,r in enumerate(dead):
        y=base-(j+1)*S; c=RED if r else BLUE; w=2
        D.line((x+1,y+1,x+S-2,y+S-2),fill=c,width=w); D.line((x+1,y+S-2,x+S-2,y+1),fill=c,width=w)
def panel(top,sort):
    for n,(y,cols) in enumerate(cloth.items()):
        base=top+(n+1)*BH; i=0; last=0
        for k,dead in (sorted(cols,key=lambda q:q[0]) if sort else cols):
            if sort and k!=last: i+=GAP
            last=k if sort else last
            col(M+i*S,base,dead); i+=1
        D.text((M-20,base-S),str(y),font=font(34),fill=INK,anchor="rs")
D.text((M,T-60),"as it was lived, day by day",font=font(46,True),fill=INK,anchor="ls")
panel(T-30,False)
t2=T+6*BH+MID
D.text((M,t2-60),"the same days, unpicked: the first clinic\u2019s, then the second\u2019s",font=font(46,True),fill=INK,anchor="ls")
panel(t2-30,True)
im.save(__file__.replace(".py",".png")); print(im.size)
w=im.resize((W//2,im.size[1]//2),Image.LANCZOS); import os; w.save(os.environ["TMPDIR"]+"/small.png")
im.crop((0,100,1100,800)).save(os.environ["TMPDIR"]+"/crop.png"); print(os.environ["TMPDIR"])
