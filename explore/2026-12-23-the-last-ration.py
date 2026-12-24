# Each birth date's first 1000 days (conception ~ birth-270d to birth+730d),
# and how much of that window fell before UK sugar rationing ended.
# End date from memory: September 1953 (I use 1953-09-05; unverified to the day).
import datetime as dt, numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
END = dt.date(1953, 9, 5)
births = [dt.date(1949,1,1)+dt.timedelta(days=int(d)) for d in range(0, 365*8, 3)]
def frac(b):
    s, e = b - dt.timedelta(270), b + dt.timedelta(730)
    rat = min(max((END - s).days, 0), 1000)
    return rat/1000
f = np.array([frac(b) for b in births])
fig, ax = plt.subplots(figsize=(10,4.2), dpi=140)
fig.patch.set_facecolor("#f4efe6"); ax.set_facecolor("#f4efe6")
ax.axvspan(dt.date(1940,1,8), END, color="#d9cbb0", alpha=.5, lw=0)
ax.text(dt.date(1951,6,1), 1.04, "calendar: rationing, then not — a step", fontsize=9, color="#6b5a3a")
ax.axvline(END, color="#6b5a3a", lw=1)
ax.plot(births, f, color="#2b3a55", lw=2)
ax.set_xlim(births[0], births[-1]); ax.set_ylim(-.03, 1.12)
ax.set_ylabel("share of first 1000 days\nunder sugar rationing")
ax.set_xlabel("date of birth")
i0 = next(i for i,v in enumerate(f) if v<1); i1 = next(i for i,v in enumerate(f) if v==0)
ax.annotate(f"cohorts: a ramp, {births[i0]:%b %Y} → {births[i1]:%b %Y}", xy=(births[(i0+i1)//2], .5),
            xytext=(dt.date(1954,6,1), .75), arrowprops=dict(arrowstyle="-", color="#2b3a55", lw=.6), fontsize=9, color="#2b3a55")
for s in ax.spines.values(): s.set_visible(False)
ax.set_title("The last ration: one day in September 1953, smeared across 1,000 days of births", fontsize=11, loc="left")
plt.tight_layout(); plt.savefig("explore/2026-12-23-the-last-ration.png")
print(births[i0], births[i1])
