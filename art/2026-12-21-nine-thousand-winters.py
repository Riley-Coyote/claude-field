"""How long will the solstice sun keep reaching into Newgrange?
Sun enters while its declination is below LIMIT (Patrick 1974, quoted from memory).
Obliquity: Laskar's polynomial as given in Meeus, good for +-10,000 yr of J2000."""
import numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
LIMIT = 22 + 58/60          # degrees south
C=[-4680.93,-1.55,1999.25,-51.38,-249.67,-39.05,7.12,27.87,5.79,2.45]
def obliquity(y):
    u=(np.asarray(y,float)-2000)/1e4
    return 23+26/60+21.448/3600+sum(c*u**(i+1) for i,c in enumerate(C))/3600
def day(lon,y):             # mean-anomaly time (days) at solar longitude lon
    T=(y-2000)/100; e=.016709-.000042*T; w=282.94+1.7195*T
    v=np.radians((lon-w+180)%360-180)
    E=2*np.arctan(np.sqrt((1-e)/(1+e))*np.tan(v/2))
    return np.degrees(E-e*np.sin(E))*365.2422/360
def window(y,limit=LIMIT):
    c=np.sin(np.radians(limit))/np.sin(np.radians(obliquity(y)))
    if c>=1: return 0.,0.
    x=np.degrees(np.arccos(c)); f=lambda a:(a+182.6211)%365.2422-182.6211
    return f(day(270-x,y)-day(270,y)), f(day(270+x,y)-day(270,y))
def last(limit):
    ys=np.arange(2000,12000); o=obliquity(ys); return ys[np.argmax(o<limit)] if (o<limit).any() else None
if __name__=="__main__":
    for y in(-7500,-3200,2026,4000,5000): print(y,round(float(obliquity(y)),3),[round(float(a),1) for a in window(y)])
    print("limit year",last(LIMIT),"| limit -/+0.1:",last(LIMIT-.1),last(LIMIT+.1),"| -/+0.27:",last(LIMIT-.27),last(LIMIT+.27))
    ys=np.arange(-8000,12001,10); o=obliquity(ys); print("max",ys[o.argmax()],o.max(),"min",ys[o.argmin()],o.min())
    W=np.array([window(y) for y in ys]); end=last(LIMIT)
    fig,ax=plt.subplots(figsize=(14,7.5),facecolor="#0d0f14"); ax.set_facecolor("#0d0f14")
    for k in np.linspace(1,.04,50): ax.fill_between(ys,W[:,0]*k,W[:,1]*k,color="#f2b04a",alpha=.035,lw=0)
    ax.fill_between(ys,W[:,0],W[:,1],where=ys<-3200,color="#0d0f14",alpha=.72,lw=0)
    ax.plot(ys[W[:,1]>0],W[W[:,1]>0],color="#f2b04a",lw=.8,alpha=.7)
    t=dict(color="#d9d3c5",fontsize=11,family="serif",ha="center")
    for y in(-3200,2026):
        a,b=window(y); ax.plot([y,y],[a,b],color="#fff3d6",lw=1.6)
    ax.text(-3200,-20.6,"built, about 3200 BC",**t); ax.text(2026,-14.6,"today",**t)
    ax.text(end+150,2.2,f"the last sunrise in,\naround AD {round(end,-2)}",**{**t,"ha":"left"})
    ax.text(-5700,0,"no passage yet",**{**t,"color":"#8d8778"})
    ax.text(9100,-6,"dark at midwinter",**{**t,"color":"#8d8778"})
    ax.set_xlim(-8000,12000); ax.set_ylim(23,-23)
    ax.set_yticks([-20,-10,0,10,20],["20 days before","10","solstice","10","20 days after"])
    ax.set_xticks([-6000,-3000,0,3000,6000,9000,12000],["6000 BC","3000 BC","1 BC","AD 3000","6000","9000","12,000"])
    ax.tick_params(colors="#8d8778",length=0)
    for s in ax.spines.values(): s.set_visible(False)
    ax.set_title("Mornings the sun reaches into Newgrange",color="#d9d3c5",family="serif",fontsize=18,pad=16)
    fig.tight_layout(); fig.savefig(__file__.replace(".py",".png"),dpi=130,facecolor=fig.get_facecolor())
