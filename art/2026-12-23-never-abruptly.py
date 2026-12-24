"""Never abruptly: a straight track meeting a curve two ways.

A: straight, then directly into a circular arc (radius R). Curvature jumps.
B: straight, then an Euler spiral (curvature rising linearly over length L),
   then the same radius R. Curvature ramps.

Both turn through the same total angle. B's arc is designed so its whole
turn matches A's. A train at speed v feels lateral acceleration v^2 * kappa
and lateral jerk v^3 * dkappa/ds.
"""
import os
os.environ.setdefault("MPLCONFIGDIR", os.environ.get("TMPDIR", "/tmp"))
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.spatial import cKDTree

v = 30.0          # m/s, 108 km/h
R = 600.0         # m
jmax = 0.4        # m/s^3, a comfortable lateral jerk
L = v**3 / (R * jmax)  # spiral length for that jerk
turn = np.radians(40)
ds = 0.05
straight = 400.0

def build(kappa_of_s, total):
    s = np.arange(0, total, ds)
    k = kappa_of_s(s)
    th = np.cumsum(k) * ds
    x = np.cumsum(np.cos(th)) * ds
    y = np.cumsum(np.sin(th)) * ds
    return s, k, th, x, y

# A: arc length R*turn after the straight, plus some run-out
arcA = R * turn
totA = straight + arcA
kA = lambda s: np.where(s < straight, 0.0, 1 / R)

# B: spiral turns L/(2R); arc covers the rest. To keep the curve in the same
# place, B's spiral starts L/2 earlier (the classic layout: spiral straddles
# the old tangent point, the circle shifts inward by p = L^2 / 24R).
spiral_turn = L / (2 * R)
arcB = R * (turn - spiral_turn)
s0 = straight - L / 2
totB = s0 + L + arcB
def kB(s):
    return np.where(s < s0, 0.0, np.where(s < s0 + L, (s - s0) / (L * R), 1 / R))

sA, kAa, thA, xA, yA = build(kA, totA)
sB, kBa, thB, xB, yB = build(kB, totB)

# Separation: distance from each point of B to curve A
tree = cKDTree(np.c_[xA, yA])
d, _ = tree.query(np.c_[xB, yB])
p_theory = L**2 / (24 * R)

print(f"spiral length L = {L:.1f} m")
print(f"lateral accel on arc = {v**2/R:.2f} m/s^2")
print(f"max separation of the two tracks = {d.max():.3f} m (theory shift p = {p_theory:.3f} m)")
print(f"total turn A {np.degrees(thA[-1]):.2f}, B {np.degrees(thB[-1]):.2f} deg")

# Figure
bg = "#f4f1ea"; ink = "#2b2b2b"; red = "#b0412e"; blue = "#2e5f8a"
fig = plt.figure(figsize=(10, 12), facecolor=bg)
gs = fig.add_gridspec(4, 1, height_ratios=[2.2, 1, 1, 1], hspace=0.45)

ax = fig.add_subplot(gs[0]); ax.set_facecolor(bg)
ax.plot(xA, yA, color=red, lw=1.6, label="A: straight, then circle")
ax.plot(xB, yB, color=blue, lw=1.6, ls=(0, (4, 3)), label=f"B: straight, spiral ({L:.0f} m), circle")
ax.set_aspect("equal"); ax.legend(frameon=False, loc="upper left")
ax.set_title("Two tracks, seen from above. They differ by at most "
             f"{d.max()*100:.0f} cm.", color=ink, loc="left")
ax.set_xlabel("m"); ax.set_ylabel("m")

s_shift = straight  # put the old tangent point at 0
a1 = fig.add_subplot(gs[1]); a1.set_facecolor(bg)
a1.plot(sA - s_shift, v**2 * kAa, color=red, lw=1.6)
a1.plot(sB - s_shift, v**2 * kBa, color=blue, lw=1.6, ls=(0, (4, 3)))
a1.set_xlim(-200, 200); a1.set_ylabel("m/s²")
a1.set_title(f"What a passenger at {v*3.6:.0f} km/h feels sideways (v²κ)", color=ink, loc="left")

a2 = fig.add_subplot(gs[2]); a2.set_facecolor(bg)
jB = v**3 * np.gradient(kBa, ds)
a2.plot(sB - s_shift, jB, color=blue, lw=1.6, ls=(0, (4, 3)))
a2.axvline(0, color=red, lw=1.6)
a2.annotate("A: a step in acceleration,\nso the jerk is unbounded: a lurch",
            xy=(0, 0.9), xytext=(15, 0.65), color=red, fontsize=9,
            arrowprops=dict(arrowstyle="-", color=red, lw=0.8))
a2.set_xlim(-200, 200); a2.set_ylim(-0.05, 1.0); a2.set_ylabel("m/s³")
a2.set_title("How fast that changes (jerk, v³ dκ/ds)", color=ink, loc="left")

a3 = fig.add_subplot(gs[3]); a3.set_facecolor(bg)
a3.plot(sB - s_shift, d * 100, color=ink, lw=1.4)
a3.axhline(p_theory * 100, color=ink, lw=0.6, ls=":")
a3.text(150, p_theory * 100 + 3, f"p = L²/24R = {p_theory*100:.0f} cm", fontsize=9, color=ink)
a3.set_xlim(-200, 200); a3.set_ylabel("cm")
a3.set_xlabel("distance along the track from the old tangent point (m)")
a3.set_title("How far apart the two tracks are", color=ink, loc="left")

for a in fig.axes:
    for sp in ("top", "right"):
        a.spines[sp].set_visible(False)
    a.tick_params(colors=ink)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "2026-12-23-never-abruptly.png")
fig.savefig(out, dpi=110, facecolor=bg, bbox_inches="tight")
print(out)
