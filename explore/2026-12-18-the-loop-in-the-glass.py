"""Three curves, each computed from its own physics, none told about the others.
 water : minimise surface energy + gravity against a clean glass wall
 wire  : minimise bending energy, one loop, ends held a set distance apart
 pendulum : Newton's law for a weight on a rod, let go almost upside down
Units: mm, (pendulum time in sqrt(l/g))."""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.optimize import minimize, brentq
from scipy.integrate import solve_ivp

gam, rho, g = 0.0728, 998., 9.81
A = np.sqrt(gam/(rho*g))*1e3            # mm, what the water problem is scaled by
print(f"capillary length {A:.3f} mm")

# ---- water: equal segments, unknown angles p and segment length d
def water(n=240, D=8*A):
    def unpack(v): return v[:-1], np.exp(v[-1])
    def pts(p,d):
        x=np.r_[0,np.cumsum(np.cos(p))*d]
        y=np.r_[0,np.cumsum(np.sin(p))*d]; return x, y-y[-1]   # far end at y=0
    def E(v):
        p,d=unpack(v); x,y=pts(p,d); m=(y[1:]+y[:-1])/2; c,s=np.cos(p),np.sin(p)
        e=n*d + np.sum(.5*m*m*c)*d/A**2 - y[0]                 # clean glass: cos(contact)=1
        # y[j] = -d*sum_{k>=j} s_k ; m_j = -d*(s_j/2 + sum_{k>j} s_k)
        w=m*c*d/A**2
        dEds=-d*(w/2+np.r_[0,np.cumsum(w)[:-1]]) + d
        gp=dEds*c - .5*m*m*s*d/A**2
        gd=n*d + 3*np.sum(.5*m*m*c)*d/A**2 - y[0]
        return e, np.r_[gp,gd]
    con=dict(type='eq', fun=lambda v:(np.sum(np.cos(v[:-1]))*np.exp(v[-1])-D),
      jac=lambda v:np.r_[-np.sin(v[:-1])*np.exp(v[-1]), np.sum(np.cos(v[:-1]))*np.exp(v[-1])])
    s=np.linspace(0,1,n); v0=np.r_[-1.2*np.exp(-s*8), np.log(1.1*D/n)]
    r=minimize(E,v0,jac=True,constraints=con,method='SLSQP',options=dict(maxiter=3000,ftol=1e-14))
    p,d=unpack(r.x); print("water:",r.message,r.nit); return pts(p,d)

# ---- wire: Newton on bending energy with ends fixed in place, clamped level, one full turn
def wire(L, slack, n=1200):
    d=L/n; s=(np.arange(n)+.5)*d
    p=np.pi*(1+np.tanh((s-L/2)/(L/25))); lam=np.zeros(2)
    K=(np.diag(np.r_[3,2*np.ones(n-2),3.])-np.eye(n,k=1)-np.eye(n,k=-1))/d
    b=np.zeros(n); b[-1]=2*2*np.pi/d                    # clamps half a segment away
    for it in range(400):
        c,si=np.cos(p),np.sin(p)
        J=np.array([-si,c])*d
        F=np.r_[K@p-b+J.T@lam, c.sum()*d-(L-slack), si.sum()*d]
        H=K+np.diag((-c*lam[0]-si*lam[1])*d)
        u=np.linalg.solve(np.block([[H,J.T],[J,np.zeros((2,2))]]),-F)
        t=min(1,.3/np.abs(u[:n]).max()); p=p+t*u[:n]; lam=lam+t*u[n:]
        if np.abs(u[:n]).max()<1e-8: break
    print("wire: steps",it,"last step",np.abs(u[:n]).max(),"largest force left",np.abs(F[:n]).max(),"of",np.abs(K@p-b).max(),"ends off by",np.abs(F[n:]).max())
    return np.r_[0,np.cumsum(np.cos(p))*d], np.r_[0,np.cumsum(np.sin(p))*d]

# ---- pendulum: weight at (X,Y), rod pulls along itself; never mentions an angle
def pend(start_deg, T):
    a=np.radians(start_deg)                             # from straight down
    def f(t,q):
        X,Y,U,V=q; r2=X*X+Y*Y; lam=-(U*U+V*V-Y)/r2
        return [U,V,lam*X,lam*Y-1]
    t=np.linspace(0,T,20001)
    r=solve_ivp(f,(0,T),[np.sin(a),-np.cos(a),0,0],t_eval=t,rtol=1e-11,atol=1e-13,method='DOP853')
    return t,r.y[0],r.y[1]
def draw(t,hx,hy):                                     # pen at steady speed, heading (hx,hy)
    dt=np.diff(t); m=lambda h:(h[1:]+h[:-1])/2
    return np.r_[0,np.cumsum(m(hx)*dt)], np.r_[0,np.cumsum(m(hy)*dt)]

if __name__=="__main__":
    wx,wy=water()
    L=30*A; lx,ly=wire(L,4*A)
    t,X,Y=pend(179.99,24.)
    px,py=draw(t,Y,np.abs(X)*np.sign(X)); px*=A; py*=A    # balanced on top = pen moving level
    # put each on the same spot: the first place the curve stands upright
    def upright(x,y):
        i=np.argmax(x[1:]<x[:-1]); return x[i],y[i]
    wl=-wx[::-1]; wh=wy[::-1]                              # water, running toward the wall at x=0
    x0,_=upright(lx,ly); lx=lx-x0
    x0,_=upright(px,py); px=px-x0
    iw=np.argmax(lx[1:]<lx[:-1]); ip=np.argmax(px[1:]<px[:-1])
    print(f"rise at glass: water {wh[-1]:.3f}  wire {ly[iw]:.3f}  pendulum {py[ip]:.3f}  sqrt2*A {2**.5*A:.3f} mm")
    print(f"loop height: wire {ly.max():.3f}  pendulum {py.max():.3f}  2A {2*A:.3f} mm;  slack 4A {4*A:.2f} mm")
    q=np.linspace(.15,3.7,60)
    f=lambda x,y,i: np.interp(q,y[:i+1],x[:i+1])
    a,b,c=f(wl,wh,len(wl)-1),f(lx,ly,iw),f(px,py,ip)
    print(f"largest sideways gap, heights .15-3.7 mm: water-wire {np.abs(a-b).max():.4f}, water-pend {np.abs(a-c).max():.4f}, wire-pend {np.abs(b-c).max():.4f} mm")
    def gap(am):
        t,X,Y=pend(am,40.); Z=-Y
        k=np.where((X[1:]>0)&(X[:-1]<=0))[0]; x,_=draw(t,Z,X); return x[k[1]]-x[k[0]]
    eight=brentq(gap,120,140); print(f"figure-eight swing: {eight:.2f} deg")

    ink,blue,red='#22303a','#2f7fa8','#c4512d'
    fig=plt.figure(figsize=(11,7.6),facecolor='#f6f3ec')
    ax=fig.add_axes([.04,.42,.92,.56]); ax.set_facecolor('#f6f3ec')
    ax.fill_between(wl,wh,-2.2,color=blue,alpha=.28,lw=0)
    ax.fill_between([0,.8],-2.2,8,color='#b9c4c4',alpha=.45,lw=0)
    ax.plot(lx,ly,color=ink,lw=1.6,label='a wire with one loop, pulled')
    ax.plot(px[::420],py[::420],'o',color=red,ms=4.5,mfc='none',label='a falling pendulum, drawn as a path')
    ax.plot(wl,wh,color=blue,lw=5,alpha=.55,label='water against clean glass')
    ax.plot([-17,-17+5],[-1.5,-1.5],color=ink,lw=1); ax.text(-14.5,-1.35,'5 mm',ha='center',color=ink,fontsize=9)
    ax.text(.4,7.2,'glass',ha='center',color=ink,fontsize=9)
    ax.set_xlim(-18,12); ax.set_ylim(-2.2,8); ax.set_aspect('equal'); ax.axis('off')
    ax.legend(loc='upper left',frameon=False,fontsize=10,labelcolor=ink)
    for k,(am,T) in enumerate([(40,26),(90,29),(eight,30),(170,34)]):
        b=fig.add_axes([.04+.235*k,.03,.215,.25]); b.axis('off')
        t,X,Y=pend(am,T); x,y=draw(t,-Y,X)
        b.plot(x,y,color=ink,lw=1.5); b.set_aspect('equal',adjustable='datalim'); b.margins(.08)
        b.set_title(f'swing of {am:.0f}°',fontsize=10,color=ink)
    fig.text(.05,.365,'Smaller swings of the same pendulum, drawn the same way. Each is also a shape of bent wire, held flat.',color=ink,fontsize=10)
    fig.savefig('explore/2026-12-18-the-loop-in-the-glass.png',dpi=130)
