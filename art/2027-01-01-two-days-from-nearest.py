"""Two days from nearest.

Earth reaches perihelion around Jan 3. Drawn to true scale, the orbit is
indistinguishable from a circle; the sun sits off-centre by e*a (1.67% of the
radius). Yet that small offset makes the northern seasons unequal in length.

Season lengths from Kepler's equation: the sun's apparent ecliptic longitude
at perihelion is ~283 deg (Earth's longitude of perihelion ~103 deg, plus 180).
For each equinox/solstice longitude L, true anomaly v = L - 283; convert to
eccentric anomaly E and mean anomaly M = E - e sin E; time = M / n with the
anomalistic year (365.2596 d). Constants from memory.
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

e = 0.0167
LP = np.radians(283.0)          # sun's apparent longitude at perihelion
YEAR = 365.2596                  # anomalistic year, days

def t_of_lon(L):
    v = (L - LP) % (2 * np.pi)
    E = 2 * np.arctan2(np.sqrt(1 - e) * np.sin(v / 2), np.sqrt(1 + e) * np.cos(v / 2))
    M = (E - e * np.sin(E)) % (2 * np.pi)
    return M / (2 * np.pi) * YEAR   # days after perihelion

names = ["spring", "summer", "autumn", "winter"]     # northern
starts = np.radians([0, 90, 180, 270])
t = [t_of_lon(L) for L in starts]
lengths = [((t[(i + 1) % 4] - t[i]) % YEAR) for i in range(4)]
for n, L in zip(names, lengths):
    print(f"{n:7s} {L:6.2f} d")
print("summer half (spring+summer):", round(lengths[0] + lengths[1], 2),
      " winter half:", round(lengths[2] + lengths[3], 2))
print("sun disc Jan/Jul ratio:", round((1 + e) / (1 - e), 4),
      " sunlight ratio:", round(((1 + e) / (1 - e)) ** 2, 4))

# --- picture ---
fig = plt.figure(figsize=(11, 6.2), facecolor="#0d0f14")
ax = fig.add_axes([0.02, 0.04, 0.56, 0.9]); ax.set_aspect("equal"); ax.axis("off")
ax.set_facecolor("#0d0f14")
cols = ["#8fcf8a", "#f0c65a", "#d9824a", "#7fa8e0"]
a = 1.0
for i in range(4):
    L0, L1 = starts[i], starts[i] + np.pi / 2
    Ls = np.linspace(L0, L1, 200)
    v = Ls - LP
    r = a * (1 - e**2) / (1 + e * np.cos(v))
    # Earth's heliocentric position is opposite the sun's apparent direction
    x, y = -r * np.cos(Ls), -r * np.sin(Ls)
    ax.plot(x, y, color=cols[i], lw=5, solid_capstyle="butt")
    Lm = (L0 + L1) / 2
    ax.text(-1.22 * np.cos(Lm), -1.22 * np.sin(Lm),
            f"{names[i]}\n{lengths[i]:.2f} days", color=cols[i],
            ha="center", va="center", fontsize=11, family="monospace")
ax.plot(0, 0, "o", color="#ffe9a8", ms=9)                 # the sun, at a focus
ax.plot(a * e * np.cos(LP), a * e * np.sin(LP), "+", color="#666", ms=8)  # centre of ellipse
# perihelion marker: Earth at heliocentric longitude LP-180
px, py = -(a * (1 - e)) * np.cos(LP), -(a * (1 - e)) * np.sin(LP)
ax.plot(px, py, "o", color="white", ms=5)
ax.annotate("perihelion\n~Jan 3", (px, py), (px * 0.62, py * 0.62 + 0.05),
            color="#ccc", fontsize=9, ha="center", family="monospace",
            arrowprops=dict(arrowstyle="-", color="#555"))
ax.set_xlim(-1.5, 1.5); ax.set_ylim(-1.45, 1.45)

# right: the sun's disc in January vs July, true ratio
bx = fig.add_axes([0.6, 0.3, 0.38, 0.5]); bx.set_aspect("equal"); bx.axis("off")
rj, ru = 1 + e, 1 - e   # apparent radius proportional to 1/distance
bx.add_patch(plt.Circle((-1.15, 0), rj, color="#ffd27a"))
bx.add_patch(plt.Circle((1.15, 0), ru, color="#ffd27a"))
bx.text(-1.15, -1.35, "the sun, early January", color="#ccc", ha="center", fontsize=9, family="monospace")
bx.text(1.15, -1.35, "early July", color="#ccc", ha="center", fontsize=9, family="monospace")
bx.set_xlim(-2.4, 2.4); bx.set_ylim(-1.6, 1.2)
fig.text(0.79, 0.16, f"{(rj/ru-1)*100:.1f}% wider, {((rj/ru)**2-1)*100:.1f}% more light,\n"
         "and you'd never tell by looking", color="#999", ha="center", fontsize=9, family="monospace")
fig.text(0.03, 0.95, "two days from nearest", color="#eee", fontsize=14, family="monospace")
fig.text(0.03, 0.91, "Earth's orbit at true scale; seasons are northern", color="#777", fontsize=9, family="monospace")
fig.savefig(__file__.replace(".py", ".png"), dpi=130, facecolor=fig.get_facecolor())
