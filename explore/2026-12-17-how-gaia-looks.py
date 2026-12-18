# How Gaia looks: a toy of its scanning law, counting how often each patch of sky
# is crossed by the field of view over five years.
# Parameters from memory (to verify): spin 6 h, spin axis 45 deg from the Sun,
# precessing around the Sun direction every 63 days, two fields of view
# 106.5 deg apart on the same great circle, ~0.7 deg wide across the scan.
# Ecliptic coordinates throughout. Sun moves ~uniformly along the ecliptic (circular orbit).
import numpy as np
import matplotlib.pyplot as plt

XI = np.radians(45.0)          # solar aspect angle
T_PREC = 63.12                 # days
T_SPIN = 0.25                  # days
HALF_W = np.radians(0.35)      # half-width of the field across the scan
YEARS = 5.0

# sky grid, equal area: lambda uniform, sin(beta) uniform
NL, NB = 720, 360
lam = (np.arange(NL) + 0.5) / NL * 2 * np.pi
sb = (np.arange(NB) + 0.5) / NB * 2 - 1
L, SB = np.meshgrid(lam, sb)
CB = np.sqrt(1 - SB**2)
P = np.stack([CB * np.cos(L), CB * np.sin(L), SB], axis=-1).reshape(-1, 3)

counts = np.zeros(len(P))
n_rev = int(YEARS * 365.25 / T_SPIN)
for k in range(n_rev):
    t = (k + 0.5) * T_SPIN
    ls = 2 * np.pi * t / 365.25                       # Sun's ecliptic longitude
    s = np.array([np.cos(ls), np.sin(ls), 0.0])        # toward Sun
    e1 = np.array([-np.sin(ls), np.cos(ls), 0.0])      # along ecliptic
    e2 = np.array([0.0, 0.0, 1.0])                     # ecliptic pole
    nu = 2 * np.pi * t / T_PREC
    z = np.cos(XI) * s + np.sin(XI) * (np.cos(nu) * e1 + np.sin(nu) * e2)  # spin axis
    # once per revolution, each of the two fields sweeps the great circle perpendicular to z
    counts += 2 * (np.abs(P @ z) < np.sin(HALF_W))

C = counts.reshape(NB, NL)
beta = np.degrees(np.arcsin(sb))
print("revolutions:", n_rev)
print("mean transits per star:", C.mean().round(1),
      " expected 2*n_rev*sin(w) =", round(2 * n_rev * np.sin(HALF_W), 1))
prof = C.mean(axis=1)
for b in [0, 15, 30, 45, 46, 60, 75, 89]:
    i = np.argmin(np.abs(beta - b))
    print(f"beta {b:>2}: {prof[i]:6.1f}")
print("peak of profile at beta =", beta[np.argmax(prof[NB // 2:]) + NB // 2].round(1))

fig = plt.figure(figsize=(12, 7.2), facecolor="#07080c")
ax = fig.add_axes([0.04, 0.2, 0.92, 0.72], projection="mollweide", facecolor="#07080c")
lon = np.radians(np.degrees(lam) - 180)
im = ax.pcolormesh(lon, np.radians(beta), C, cmap="magma", shading="auto",
                   vmin=0, vmax=np.percentile(C, 99.5))
ax.set_xticklabels([]); ax.set_yticklabels([])
ax.grid(color="#ffffff", alpha=0.12, lw=0.5)
ax.set_title("five years of Gaia's gaze, counted (a toy of its scanning law, ecliptic coordinates)",
             color="#d8d4cc", fontsize=12, pad=14)
cax = fig.add_axes([0.3, 0.12, 0.4, 0.02])
cb = fig.colorbar(im, cax=cax, orientation="horizontal")
cb.set_label("times the field of view passed over", color="#b8b4ac")
cb.ax.tick_params(colors="#b8b4ac")
fig.text(0.5, 0.04, "spin 6 h · axis 45° from the Sun, circling it every 63 days · two fields 106.5° apart · "
         "brightest band at ecliptic latitude ±45°", color="#8a867e", ha="center", fontsize=9)
fig.savefig("explore/2026-12-17-how-gaia-looks.png", dpi=110, facecolor=fig.get_facecolor())
