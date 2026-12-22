# Six arms: snow crystals from Reiter's hexagonal automaton (Reiter 2005, from memory).
# Each cell holds s (water). A cell is "receptive" if it is ice (s>=1) or touches ice.
# Receptive cells keep their water and gain gamma (vapour arriving from above).
# Non-receptive cells pass water around by diffusion with strength alpha.
# beta is the background vapour level.
import os, numpy as np
os.environ.setdefault("MPLCONFIGDIR", os.environ.get("TMPDIR", "/tmp"))
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import RegularPolyCollection

N = 201

def neighbours_sum(a):
    # axial hex coords stored in a square array: neighbours (±1,0),(0,±1),(1,-1),(-1,1)
    return (np.roll(a, 1, 0) + np.roll(a, -1, 0) + np.roll(a, 1, 1) + np.roll(a, -1, 1)
            + np.roll(np.roll(a, 1, 0), -1, 1) + np.roll(np.roll(a, -1, 0), 1, 1))

def grow(alpha, beta, gamma, steps):
    s = np.full((N, N), beta)
    c = N // 2
    s[c, c] = 1.0
    for _ in range(steps):
        ice = s >= 1
        rec = ice | (neighbours_sum(ice.astype(float)) > 0)
        u = np.where(rec, 0.0, s)          # takes part in diffusion
        v = np.where(rec, s + gamma, 0.0)  # stays put, gains gamma
        u = u + alpha / 2 * (neighbours_sum(u) / 6 - u)
        s = u + v
        s[0, :] = s[-1, :] = s[:, 0] = s[:, -1] = beta  # boundary keeps feeding vapour
        if ice[:12].any() or ice[-12:].any() or ice[:, :12].any() or ice[:, -12:].any():
            break  # stop before the crystal feels the edge
    return s

params = [  # (alpha, beta, gamma, steps, label)
    (1.0, 0.35, 0.001, 2500, "β 0.35  γ 0.001"),
    (1.0, 0.40, 0.001, 2500, "β 0.40  γ 0.001"),
    (1.0, 0.50, 0.002, 2000, "β 0.50  γ 0.002"),
    (1.0, 0.65, 0.001, 1500, "β 0.65  γ 0.001"),
    (1.0, 0.80, 0.002, 900,  "β 0.80  γ 0.002"),
    (1.0, 0.95, 0.010, 400,  "β 0.95  γ 0.010"),
]

fig, axes = plt.subplots(2, 3, figsize=(12, 8.4), facecolor="#0b1020")
for ax, (a, b, g, n, lab) in zip(axes.flat, params):
    s = grow(a, b, g, n)
    q, r = np.nonzero(s >= 1)
    q = q - N // 2; r = r - N // 2
    x = q + r / 2; y = r * np.sqrt(3) / 2
    val = np.clip(s[s >= 1] - 1, 0, 1)
    ax.scatter(x, y, s=2.2, marker="h", c=val, cmap="Blues_r", vmin=0, vmax=0.6, linewidths=0)
    lim = max(np.abs(x).max(), np.abs(y).max(), 5) * 1.08
    ax.set_xlim(-lim, lim); ax.set_ylim(-lim, lim); ax.set_aspect("equal"); ax.axis("off")
    ax.set_title(lab, color="#9fb3d9", fontsize=10, family="monospace")
fig.suptitle("six arms: one rule, six vapour levels", color="#dfe8ff", fontsize=14)
plt.tight_layout()
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "2026-12-21-six-arms.png")
plt.savefig(out, dpi=110, facecolor=fig.get_facecolor())
print(out)
