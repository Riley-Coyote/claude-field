"""The two loops: Jupiter and Saturn in 7 BC, seen from Earth.

Planet positions from Standish's approximate Keplerian elements
(JPL, "Keplerian Elements for Approximate Positions of the Major Planets",
table 2a/2b, valid 3000 BC - 3000 AD, written from memory; the extra
b, c, s, f terms carry the Jupiter-Saturn great inequality).
Geocentric, ecliptic of J2000, no light time, no aberration.
Checked first against the great conjunction of 21 Dec 2020.
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

D = np.pi / 180
#            a           da           e           de          I            dI           L             dL              peri         dperi        node          dnode
EL = {
 "earth":  ( 1.00000018,-0.00000003, 0.01673163,-0.00003661,-0.00054346,-0.01337178,100.46691572,35999.37306329,102.93005885,0.31795260, -5.11260389,-0.24123856),
 "jupiter":( 5.20248019,-0.00002864, 0.04853590, 0.00018026, 1.29861416,-0.00322699, 34.33479152, 3034.90371757, 14.27495244,0.18199196,100.29282654, 0.13024619),
 "saturn": ( 9.54149883,-0.00003065, 0.05550825,-0.00032044, 2.49424102, 0.00451969, 50.07571329, 1222.11494724, 92.86136063,0.54179478,113.63998702,-0.25015002),
}
EXTRA = {"jupiter": (-0.00012452, 0.06064060, -0.35635438, 38.35125000),
         "saturn":  ( 0.00025899,-0.13434469,  0.87320147, 38.35125000)}

def helio(name, T):
    a,da,e,de,I,dI,L,dL,w,dw,O,dO = EL[name]
    a=a+da*T; e=e+de*T; I=(I+dI*T)*D; L=L+dL*T; w=w+dw*T; O=O+dO*T
    M = L - w
    if name in EXTRA:
        b,c,s,f = EXTRA[name]
        M = M + b*T*T + c*np.cos(f*T*D) + s*np.sin(f*T*D)
    M = (M + 180) % 360 - 180
    M = M*D; om = (w - O)*D; O = O*D
    E = M + e*np.sin(M)
    for _ in range(30):
        E = E - (E - e*np.sin(E) - M)/(1 - e*np.cos(E))
    x = a*(np.cos(E) - e); y = a*np.sqrt(1-e*e)*np.sin(E)
    co,so,cO,sO,cI,sI = np.cos(om),np.sin(om),np.cos(O),np.sin(O),np.cos(I),np.sin(I)
    X = (co*cO - so*sO*cI)*x + (-so*cO - co*sO*cI)*y
    Y = (co*sO + so*cO*cI)*x + (-so*sO + co*cO*cI)*y
    Z = (so*sI)*x + (co*sI)*y
    return np.array([X,Y,Z])

def geo(name, jd):
    T = (jd - 2451545.0)/36525
    v = helio(name, T) - helio("earth", T)
    lon = np.degrees(np.arctan2(v[1], v[0])) % 360
    lat = np.degrees(np.arctan2(v[2], np.hypot(v[0], v[1])))
    return lon, lat, v

def sep(jd):
    _,_,a = geo("jupiter", jd); _,_,b = geo("saturn", jd)
    c = np.sum(a*b, 0)/np.linalg.norm(a,axis=0)/np.linalg.norm(b,axis=0)
    return np.degrees(np.arccos(np.clip(c,-1,1)))

def jd_julian(y, m, d):  # Julian calendar, astronomical year
    if m <= 2: y -= 1; m += 12
    return np.floor(365.25*(y+4716)) + np.floor(30.6001*(m+1)) + d - 1524.5

def jd_greg(y, m, d):
    if m <= 2: y -= 1; m += 12
    A = y//100; B = 2 - A + A//4
    return np.floor(365.25*(y+4716)) + np.floor(30.6001*(m+1)) + d + B - 1524.5

def date_julian(jd):
    Z = int(jd + 0.5); F = jd + 0.5 - Z
    B = Z + 1524; C = int((B - 122.1)/365.25); Dd = int(365.25*C)
    Ee = int((B - Dd)/30.6001); day = B - Dd - int(30.6001*Ee) + F
    m = Ee - 1 if Ee < 14 else Ee - 13; y = C - 4716 if m > 2 else C - 4715
    return y, m, day

MON = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()

def minima(jd, s):
    i = np.where((s[1:-1] < s[:-2]) & (s[1:-1] < s[2:]))[0] + 1
    return [(jd[k], s[k]) for k in i]

# --- check: 2020 great conjunction (known: 21 Dec 2020, ~0.10 deg) ---
jd = np.arange(jd_greg(2020,12,1), jd_greg(2021,1,10), 0.05)
for t, s in minima(jd, sep(jd)):
    print(f"2020 check: closest at JD {t:.2f} (Dec {t - jd_greg(2020,12,0):.1f} Greg.), sep {s*60:.1f} arcmin")

# --- 7 BC = astronomical year -6, Julian calendar ---
jd = np.arange(jd_julian(-7,9,1), jd_julian(-5,6,1), 0.05)
s = sep(jd)
conj = []
for t, m in minima(jd, s):
    y, mo, d = date_julian(t)
    print(f"7 BC: closest {y:+d} {MON[mo-1]} {d:.1f} (Julian), sep {m:.3f} deg, Jup lon {geo('jupiter',t)[0]:.2f}")
    conj.append((t, m))
# conjunctions in longitude, the usual definition
lj, _, _ = geo("jupiter", jd); ls, _, _ = geo("saturn", jd)
dl = (lj - ls + 180) % 360 - 180
for k in np.where(np.sign(dl[1:]) != np.sign(dl[:-1]))[0]:
    y, mo, d = date_julian(jd[k]); _, bj, _ = geo("jupiter", jd[k]); _, bs, _ = geo("saturn", jd[k])
    print(f"   longitude conjunction {y:+d} {MON[mo-1]} {d:.1f}, at lon {lj[k]:.2f}, Jupiter {abs(bj-bs):.2f} deg {'north' if bj>bs else 'south'} of Saturn")

# --- picture ---
BG = "#0b0d14"; JC = "#e9c891"; SC = "#9fb6d8"
jd = np.arange(jd_julian(-6,3,1), jd_julian(-5,3,15), 0.5)
lj, bj, _ = geo("jupiter", jd); ls, bs, _ = geo("saturn", jd)
fig = plt.figure(figsize=(13, 9), facecolor=BG)
ax = fig.add_axes([0.06, 0.42, 0.9, 0.5]); ax2 = fig.add_axes([0.06, 0.07, 0.9, 0.26])
for a in (ax, ax2):
    a.set_facecolor(BG); a.tick_params(colors="#777"); [sp.set_color("#333") for sp in a.spines.values()]
ax.plot(lj, bj, color=JC, lw=1.4); ax.plot(ls, bs, color=SC, lw=1.4)
for i in range(len(jd)):
    y, mo, d = date_julian(jd[i])
    if abs(d - 1) < 0.25:
        ax.plot(lj[i], bj[i], "o", ms=3, color=JC); ax.plot(ls[i], bs[i], "o", ms=3, color=SC)
        if 12 < ls[i] < 23.5:
            ax.annotate(MON[mo-1], (ls[i], bs[i]), xytext=(0, -11), textcoords="offset points",
                        color=SC, fontsize=7, ha="center", alpha=0.8)
for t, m in conj:
    a, b, _ = geo("jupiter", t); c, e, _ = geo("saturn", t); y, mo, d = date_julian(t)
    ax.plot([a, c], [b, e], color="white", lw=0.7, alpha=0.7)
    ax.plot(a, b, "o", ms=9, color=JC); ax.plot(c, e, "o", ms=6, color=SC)
    ax.annotate(f"{MON[mo-1]} {int(d)}", (a, b), xytext=(0, 11), textcoords="offset points",
                color="white", fontsize=9, ha="center")
ax.text(23.4, -0.95, "Jupiter", color=JC, fontsize=10); ax.text(23.4, -2.85, "Saturn", color=SC, fontsize=10)
ax.set_xlim(24, 11); ax.set_ylim(-3.1, -0.6); ax.set_aspect("equal")
ax.set_xlabel("ecliptic longitude, degrees (east is left, as you face south)", color="#888", fontsize=9)
ax.set_ylabel("ecliptic latitude", color="#888", fontsize=9)
ax.set_title("The two loops. Jupiter and Saturn in Pisces, 7 BC, drawn to scale. Dots are the 1st of each month.",
             color="#ddd", fontsize=11, loc="left")
yr = (jd - jd_julian(-6,1,1))
ax2.plot(yr, sep(jd), color="#ddd", lw=1.3)
ax2.axhline(0.5, color="#555", lw=0.6, ls=":"); ax2.text(yr[0]+3, 0.55, "full moon's width", color="#777", fontsize=8)
for t, m in conj:
    ax2.plot(t - jd_julian(-6,1,1), m, "o", color="white", ms=4)
    ax2.annotate(f"{m:.2f}°", (t - jd_julian(-6,1,1), m), xytext=(0, -14), textcoords="offset points",
                 color="white", fontsize=8.5, ha="center")
ticks = [jd_julian(-6, mo, 1) for mo in range(3, 13)] + [jd_julian(-5, mo, 1) for mo in (1, 2, 3)]
ax2.set_xticks([t - jd_julian(-6,1,1) for t in ticks])
ax2.set_xticklabels([MON[(m - 1) % 12] for m in list(range(3, 13)) + [1, 2, 3]])
ax2.set_ylim(0, max(sep(jd)) * 1.05); ax2.set_xlim(yr[0], yr[-1])
ax2.set_ylabel("apart, degrees", color="#888", fontsize=9)
ax2.set_title("How far apart, March 7 BC to March 6 BC. They never come closer than about a degree.",
              color="#ddd", fontsize=10, loc="left")
plt.savefig(__file__.replace(".py", ".png"), dpi=150, facecolor=BG)
print("saved")
