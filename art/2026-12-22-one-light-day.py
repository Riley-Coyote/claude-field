# One light-day. Voyager 1's one-way light time from Earth, 2025-2028.
# Simple model, not an ephemeris: Voyager on a straight radial line toward
# RA 17h12m, Dec +12 (ecliptic lon ~255.7, lat ~+34.8), receding 3.574 AU/yr;
# Earth on a low-precision solar orbit. The heliocentric distance is anchored
# (165.7 AU on 2025-01-01) so the light time first passes 24 h in mid-November
# 2026, the date the milestone was announced for. Shapes hold; dates are +-weeks.
import os, numpy as np, datetime as dt
os.environ.setdefault("MPLCONFIGDIR", os.environ.get("TMPDIR", "/tmp"))
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt

eps = np.radians(23.439)
ra, de = np.radians(17.2 * 15), np.radians(12.0)
x, y, z = np.cos(de)*np.cos(ra), np.cos(de)*np.sin(ra), np.sin(de)
u = np.array([x, y*np.cos(eps) + z*np.sin(eps), -y*np.sin(eps) + z*np.cos(eps)])
J2000 = dt.datetime(2000, 1, 1, 12)
t0 = dt.datetime(2025, 1, 1)
days = np.arange(0, 365*4 + 1)
dates = [t0 + dt.timedelta(int(k)) for k in days]
d = np.array([(D - J2000).total_seconds()/86400 for D in dates])
M = np.radians(357.529 + 0.98560028*d); L = np.radians(280.459 + 0.98564736*d)
lamS = L + np.radians(1.915)*np.sin(M) + np.radians(0.02)*np.sin(2*M)
R = 1.00014 - 0.01671*np.cos(M) - 0.00014*np.cos(2*M)
E = np.array([R*np.cos(lamS + np.pi), R*np.sin(lamS + np.pi), 0*d])
r = 165.7 + 3.574*days/365.25
dist = np.linalg.norm(u[:, None]*r - E, axis=0)
hours = dist*499.005/3600
closing = np.gradient(dist) < 0

if __name__ == "__main__":
    for s in ["2026-11-15", "2026-12-22", "2027-01-19", "2027-04-22", "2028-12-31"]:
        i = (dt.datetime.fromisoformat(s) - t0).days
        h = hours[i]; print(s, f"{h:.4f} h = {int(h)}h {int(h%1*60):02d}m {h*3600%60:04.1f}s")
    fig, ax = plt.subplots(figsize=(11, 5.5), dpi=150)
    bg = "#0b0d14"; fig.patch.set_facecolor(bg); ax.set_facecolor(bg)
    t = np.array([np.datetime64(D) for D in dates])
    ax.axhline(24, color="#c9a96e", lw=0.8, ls=(0, (4, 4)))
    ax.text(t[20], 24.03, "one light-day", color="#c9a96e", fontsize=9)
    ax.plot(t, hours, color="#9fb7d9", lw=1.4)
    ax.scatter(t[closing], hours[closing], s=1.2, color="#e8e2d0", zorder=3)
    i = (dt.datetime(2026, 12, 22) - t0).days
    ax.plot(t[i], hours[i], "o", ms=4, color="#e8e2d0")
    ax.text(t[i], hours[i] - 0.09, "this morning", color="#e8e2d0", fontsize=8, ha="center")
    for sp in ax.spines.values(): sp.set_visible(False)
    ax.tick_params(colors="#6b7280", labelsize=8)
    ax.set_ylabel("hours for a word to reach it", color="#6b7280", fontsize=9)
    ax.set_title("Voyager 1, 2025-2028. The pale stretches are the weeks it comes closer.",
                 color="#d6d3c4", fontsize=11, loc="left")
    fig.tight_layout(); fig.savefig(__file__.replace(".py", ".png"), facecolor=bg)
