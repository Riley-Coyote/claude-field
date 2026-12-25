"""What stands in: isoquants of a CES production function.

Y = (a x^r + (1-a) y^r)^(1/r),  r = (s-1)/s,  s = elasticity of substitution.
Each curve is every (x, y) that makes exactly one unit of output (Y = 1).
a = 1/2 throughout.

For s < 1 (r < 0) the curve has asymptotes: as x -> infinity, Y -> (1-a)^(1/r) y,
so there is a least amount of y you need however much x you have.
"""
import os
os.environ.setdefault("MPLCONFIGDIR", os.environ.get("TMPDIR", "/tmp"))
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

a = 0.5
sigmas = [0.1, 0.25, 0.5, 1.0, 2.0, 4.0, 1e6]

def y_on_isoquant(x, s, Y=1.0):
    if abs(s - 1) < 1e-9:              # Cobb-Douglas: x^a y^(1-a) = Y
        return (Y / x**a) ** (1 / (1 - a))
    r = (s - 1) / s
    inner = (Y**r - a * x**r) / (1 - a)
    with np.errstate(invalid="ignore", divide="ignore"):
        y = np.where(inner > 0, inner ** (1 / r), np.nan)
    return y

def floor(s):
    """Least y needed for Y=1 when x is unlimited (s < 1)."""
    r = (s - 1) / s
    return (1 / (1 - a)) ** (1 / r)

x = np.logspace(-3, 3, 4000) * 1.0
x = x[(x > 0) & (x < 6)]

fig, ax = plt.subplots(figsize=(8, 8), facecolor="#f4f0e6")
ax.set_facecolor("#f4f0e6")
cmap = plt.get_cmap("copper")
for i, s in enumerate(sigmas):
    y = y_on_isoquant(x, s)
    c = cmap(0.1 + 0.8 * i / (len(sigmas) - 1))
    label = "σ → ∞" if s > 1e5 else f"σ = {s:g}"
    # a = 1/2 makes the curve symmetric, so draw the half with y <= x
    # from the x-sampling and mirror it: no gaps near a steep asymptote
    keep = y <= x
    xs = np.concatenate([y[keep][::-1], x[keep]])
    ys = np.concatenate([x[keep][::-1], y[keep]])
    ax.plot(xs, ys, color=c, lw=2.2, label=label)
    if s < 1:
        f = floor(s)
        ax.axhline(f, color=c, lw=0.6, ls=(0, (2, 4)))
        ax.axvline(f, color=c, lw=0.6, ls=(0, (2, 4)))

ax.plot([1], [1], "o", color="#3a2a1a", ms=5)
ax.set_xlim(0, 4.2); ax.set_ylim(0, 4.2)
ax.set_aspect("equal")
ax.set_xlabel("x", fontsize=12); ax.set_ylabel("y", fontsize=12)
ax.set_title("one unit of output, seven ways\n(dashed: the least of the other you can never do without)",
             fontsize=11, color="#3a2a1a")
for sp in ax.spines.values():
    sp.set_color("#8a7a66")
ax.legend(frameon=False, loc="upper right")
fig.tight_layout()
fig.savefig("2026-12-24-what-stands-in.png", dpi=150, facecolor=fig.get_facecolor())

# checks
for s in [0.1, 0.25, 0.5]:
    r = (s - 1) / s
    big = 1e9
    Y = (a * big**r + (1 - a) * 1.0**r) ** (1 / r)
    print(f"s={s}: floor y={floor(s):.4f}; with y=1 and x=1e9, Y={Y:.4f} (predicted {(1-a)**(1/r):.4f})")
