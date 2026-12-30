# Jupiter and Mars around Regulus, Oct 2026 - Aug 2027. Reuses the orbit code from
# 2026-12-29-three-meetings.py with JPL (Standish) short-span elements, 1800-2050.
import importlib.util, numpy as np
from PIL import Image, ImageDraw, ImageFont
s=importlib.util.spec_from_file_location('m','art/2026-12-29-three-meetings.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
m.EL.update({
 'earth':([1.00000261,0.01671123,-0.00001531,100.46457166,102.93768193,0.0],[0.00000562,-0.00004392,-0.01294668,35999.37244981,0.32327364,0.0],None),
 'jup':([5.20288700,0.04838624,1.30439695,34.39644051,14.72847983,100.47390909],[-0.00011607,-0.00013253,-0.00183714,3034.74612775,0.21252668,0.20469106],None),
 'mars':([1.52371034,0.09339410,1.84969142,-4.55343205,-23.94362959,49.55953891],[0.00001847,0.00007882,-0.00813131,19140.30268499,0.44441088,-0.29257343],None)})
RL,RB=149.829,0.465     # Regulus, J2000 ecliptic, from RA 10h08m22.3s Dec +11 58 02
def greg(j):
    Z=int(j+0.5);a=int((Z-1867216.25)/36524.25);A=Z+1+a-a//4;B=A+1524;C=int((B-122.1)/365.25);D=int(365.25*C);E=int((B-D)/30.6001)
    d=B-D-int(30.6001*E);mo=E-1 if E<14 else E-13;y=C-4716 if mo>2 else C-4715;return y,mo,d
J0=2461314.5; J1=2461619.5   # 2026 Oct 1 .. 2027 Aug 2
TODAY=2461403.5
S=3; W,H=1800,1000
im=Image.new('RGB',(W*S,H*S),(9,11,19)); d=ImageDraw.Draw(im)
L0,L1=126.0,174.0; B0,B1=-1.2,6.2
def P(l,b): return ((L1-l)/(L1-L0)*(W-200)+100)*S, ((B1-b)/(B1-B0)*(H-300)+110)*S
def font(n):
    for f in ('/System/Library/Fonts/Supplemental/Georgia.ttf','/System/Library/Fonts/Helvetica.ttc'):
        try: return ImageFont.truetype(f,n*S)
        except Exception: pass
    return ImageFont.load_default()
F=font(22); F2=font(17)
for l in range(128,174,2):
    x,_=P(l,0); d.line([(x,100*S),(x,(H-180)*S)],fill=(21,25,37),width=S)
for b in range(0,7):
    _,y=P(0,b); d.line([(100*S,y),((W-100)*S,y)],fill=(21,25,37),width=S)
_,y=P(0,0); d.line([(100*S,y),((W-100)*S,y)],fill=(34,38,52),width=S)
d.text(((W-104)*S,y-6*S),'ecliptic',font=F2,fill=(60,66,84),anchor='rb')
jd=np.arange(J0,J1,1.0)
MO='Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
cols={'mars':(225,120,85),'jup':(235,225,200)}
for p,r in (('jup',4.4),('mars',3.6)):
    l,b=m.geo(p,jd)
    for k in range(len(jd)):
        y,mo,dd=greg(jd[k]); x,yy=P(l[k],b[k]); c=cols[p]
        if not (100*S<x<(W-100)*S): continue
        big=dd==1; rr=r*S*(1.7 if big else 1)
        d.ellipse([x-rr,yy-rr,x+rr,yy+rr],fill=c if big else tuple(int(v*.5) for v in c))
        if big and (p=='mars' or mo in (10,2,8)):
            off=-16*S if p=='mars' else 16*S
            if p=='mars' and mo in (4,): off=0
            if p=='jup' and mo==2: off=-16*S
            if off: d.text((x,yy+off),MO[mo-1],font=F2,fill=tuple(int(v*.8) for v in c),anchor='lm' if off==0 else ('ms' if off<0 else 'mt'))
            if off==0: d.text((x+14*S,yy),MO[mo-1],font=F2,fill=tuple(int(v*.8) for v in c),anchor='lm')
    # tonight
    lt,bt=m.geo(p,TODAY); x,yy=P(lt,bt)
    d.ellipse([x-11*S,yy-11*S,x+11*S,yy+11*S],outline=(120,170,210),width=2*S)
# Regulus
x,y=P(RL,RB)
for rr,c in ((16,(40,50,80)),(10,(90,110,170)),(6,(190,205,255))):
    d.ellipse([x-rr*S,y-rr*S,x+rr*S,y+rr*S],fill=c)
d.text((x,y+26*S),'Regulus',font=F,fill=(160,175,225),anchor='mt')
x,y=P(*m.geo('mars',2461420.5+0.0)); 
d.text(P(161.5,4.6),'Mars',font=F,fill=cols['mars'],anchor='lm')
d.text(P(140.5,-0.15),'Jupiter',font=F,fill=cols['jup'],anchor='lm')
x,y=P(*m.geo('mars',TODAY)); d.text((x-14*S,y+18*S),'tonight',font=F2,fill=(120,170,210),anchor='rt')
d.text((100*S,(H-130)*S),'October 2026 to August 2027, one dot a day (larger: the first of each month). East is left, as the sky looks facing south. Ecliptic latitude stretched about 3.4x.',font=F2,fill=(110,115,132))
d.text((100*S,(H-100)*S),'Grid: two degrees of longitude, one of latitude. Blue rings: where each planet is tonight, Dec 29, with Regulus between them.',font=F2,fill=(110,115,132))
d.text((100*S,(H-70)*S),'Mars passes Regulus three times: Nov 26, Feb 21 (two days after opposition, 4 degrees north), May 15. Jupiter turns back on Dec 13 and only reaches the star in late July.',font=F2,fill=(110,115,132))
im.resize((W,H),Image.LANCZOS).save('art/2026-12-29-either-side-of-regulus.png')
