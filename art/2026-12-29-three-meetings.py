import numpy as np
# Standish (JPL) elements, valid 3000 BC - 3000 AD: a e I L varpi Omega + rates/century, extra b c s f
EL={
'earth':([1.00000018,0.01673163,-0.00054346,100.46691572,102.93005885,-5.11260389],
         [-0.00000003,-0.00003661,-0.01337178,35999.37306329,0.31795260,-0.24123856],None),
'jup':([5.20248019,0.04853590,1.29861416,34.33479152,14.27495244,100.29282654],
       [-0.00002864,0.00018026,-0.00322699,3034.90371757,0.18199196,0.13024619],(-0.00012452,0.06064060,-0.35635438,38.35125000)),
'sat':([9.54149883,0.05550825,2.49424102,50.07571329,92.86136063,113.63998702],
       [-0.00003065,-0.00032044,0.00451969,1222.11494724,0.54179478,-0.25015002],(0.00025899,-0.13434469,0.87320147,38.35125000)),
}
def helio(p,T):
    e0,r,x=EL[p]; a,e,I,L,w,O=[e0[i]+r[i]*T for i in range(6)]
    M=L-w
    if x: b,c,s,f=x; M=M+b*T*T+c*np.cos(np.radians(f*T))+s*np.sin(np.radians(f*T))
    M=np.radians((M+180)%360-180); om=np.radians(w-O); I=np.radians(I); O=np.radians(O)
    E=M+e*np.sin(M)
    for _ in range(30): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    xp=a*(np.cos(E)-e); yp=a*np.sqrt(1-e*e)*np.sin(E)
    co,so,cO,sO,cI,sI=np.cos(om),np.sin(om),np.cos(O),np.sin(O),np.cos(I),np.sin(I)
    X=(co*cO-so*sO*cI)*xp+(-so*cO-co*sO*cI)*yp
    Y=(co*sO+so*cO*cI)*xp+(-so*sO+co*cO*cI)*yp
    Z=(so*sI)*xp+(co*sI)*yp
    return np.array([X,Y,Z])
def geo(p,jd):
    T=(jd-2451545.0)/36525
    v=helio(p,T)-helio('earth',T)
    lon=np.degrees(np.arctan2(v[1],v[0]))%360; lat=np.degrees(np.arcsin(v[2]/np.linalg.norm(v,axis=0)))
    return lon,lat
def jd_julian(y,m,d):  # astronomical year, Julian calendar
    if m<=2: y-=1; m+=12
    return int(365.25*(y+4716))+int(30.6001*(m+1))+d-1524.5
def jd2date(jd):
    Z=int(jd+0.5); A=Z; B=A+1524; C=int((B-122.1)/365.25); D=int(365.25*C); E=int((B-D)/30.6001)
    d=B-D-int(30.6001*E); m=E-1 if E<14 else E-13; y=C-4716 if m>2 else C-4715
    return y,m,d
if __name__=='__main__':
    # sanity: modern great conjunction 2020 Dec 21 (Gregorian) = JD 2459205
    for jd in [2459205.0]:
        print([np.round(geo(p,jd),2) for p in ('jup','sat')])
    jd=np.arange(jd_julian(-7,6,1),jd_julian(-5,6,1),0.5)
    lj,bj=geo('jup',jd); ls,bs=geo('sat',jd)
    dl=(lj-ls+180)%360-180
    sep=np.hypot(dl*np.cos(np.radians(bj)),bj-bs)
    for i in range(1,len(jd)-1):
        if np.sign(dl[i])!=np.sign(dl[i+1]) : 
            y,m,d=jd2date(jd[i]); print('lon conj',(1-y if y<=0 else y),'BC' if y<=0 else 'AD',m,d,'lon',round(lj[i],2),'sep',round(sep[i],2))
        if sep[i]<sep[i-1] and sep[i]<sep[i+1]:
            y,m,d=jd2date(jd[i]); print('min sep',1-y,'BC',m,d,round(sep[i],3))
    np.savez('/tmp/x.npz') if False else None

# ---- the picture -------------------------------------------------------
def draw(out='art/2026-12-29-three-meetings.png'):
    from PIL import Image, ImageDraw, ImageFont
    S=3; W,H=1800,900
    im=Image.new('RGB',(W*S,H*S),(10,12,20)); d=ImageDraw.Draw(im)
    jd=np.arange(jd_julian(-6,2,1),jd_julian(-5,3,1),1.0)
    lj,bj=geo('jup',jd); ls,bs=geo('sat',jd)
    lj=(lj+180)%360-180; ls=(ls+180)%360-180   # keep longitudes continuous across 0
    L0,L1=4.0,26.0; B0,B1=-2.6,-0.2           # window, J2000 ecliptic degrees
    def P(l,b):  # east to the left, as the sky looks facing south
        return ((L1-l)/(L1-L0)*(W-200)+100)*S, ((B1-b)/(B1-B0)*(H-260)+110)*S
    # grid: whole degrees of longitude, faint
    for l in range(5,27):
        x,_=P(l,0); d.line([(x,100*S),(x,(H-140)*S)],fill=(22,26,38),width=S)
    for b in (-2,-1):
        _,y=P(0,b); d.line([(100*S,y),((W-100)*S,y)],fill=(22,26,38),width=S)
    first={}
    def font(n):
        for f in ('/System/Library/Fonts/Supplemental/Georgia.ttf','/System/Library/Fonts/Helvetica.ttc'):
            try: return ImageFont.truetype(f,n*S)
            except Exception: pass
        return ImageFont.load_default()
    F=font(22); F2=font(17)
    for k in range(len(jd)):
        y,m,dd=jd2date(jd[k])
        for (l,b,col,r) in ((ls[k],bs[k],(200,180,140),3.2),(lj[k],bj[k],(235,225,205),4.2)):
            x,yy=P(l,b); rr=r*S*(1.6 if dd==1 else 1.0)
            d.ellipse([x-rr,yy-rr,x+rr,yy+rr],fill=col if dd==1 else tuple(int(c*.55) for c in col))
    # the three meetings
    dl=(lj-ls+180)%360-180
    for k in range(len(jd)-1):
        if np.sign(dl[k])!=np.sign(dl[k+1]):
            a=P(lj[k],bj[k]); b=P(ls[k],bs[k])
            d.line([a,b],fill=(170,70,60),width=2*S)
            y,m,dd=jd2date(jd[k]); mo='Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()[m-1]
            off=(40*S,0,'lm') if m==12 else (0,22*S,'mt')
            d.text((b[0]+off[0],b[1]+off[1]),f"{dd} {mo}",font=F,fill=(170,90,80),anchor=off[2])
    x,y=P(lj[0],bj[0]); d.text((min(x,(W-110)*S),y-26*S),'Jupiter, from February',font=F,fill=(200,192,175),anchor='rs')
    x,y=P(ls[0],bs[0]); d.text((x,y+34*S),'Saturn, from February',font=F,fill=(170,150,115),anchor='rt')
    d.text((100*S,(H-70)*S),'7 BC, February to the next March, one dot a day (larger dot: first of each month). East is left. Vertical scale stretched about 3.7x.',font=F2,fill=(110,115,130))
    d.text((100*S,(H-40)*S),'Grid lines one degree apart. The red lines are the three moments Jupiter passes Saturn in longitude; each time they are about a degree apart, two moon-widths.',font=F2,fill=(110,115,130))
    im=im.resize((W,H),Image.LANCZOS); im.save(out)
if __name__=='__main__': draw()
