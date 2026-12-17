# The spin barrier: how fast a rock can turn before it has to hold itself together.
# A strengthless "rubble pile" sphere flies apart at the equator once w^2 R > (4/3) pi G rho R,
# i.e. below the period P0 = sqrt(3 pi / (G rho)), independent of size.
# Faster than that, it needs cohesion. A virial (volume-averaged) estimate for a uniform sphere:
#   <sigma_xx> = rho R^2 (w^2 - w0^2) / 5     (tension in the spin plane)
# which is an order-of-magnitude stand-in for the cohesion required (friction ignored).
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

G = 6.674e-11
rhos = [1500, 2000, 2500, 3500]

def P0(rho):
    return np.sqrt(3*np.pi/(G*rho))

for r in rhos:
    print(f"rho={r:5d} kg/m^3  critical period {P0(r)/3600:.2f} h")

rho = 2000.0
w0 = 2*np.pi/P0(rho)
D = np.logspace(0, 5, 400)            # diameter 1 m .. 100 km
P = np.logspace(np.log10(60), np.log10(3600*10), 400)  # 1 min .. 10 h
DD, PP = np.meshgrid(D, P)
w = 2*np.pi/PP
sigma = rho*(DD/2)**2*(w**2 - w0**2)/5
sigma = np.where(sigma > 0, sigma, np.nan)

# sanity checks of the formula by hand
def need(Dm, Ph):
    ww = 2*np.pi/(Ph*3600)
    return rho*(Dm/2)**2*(ww**2 - w0**2)/5
for Dm, Ph in [(100, 0.5), (300, 0.5), (1000, 1.0), (100, 1/60*5), (10, 1/60)]:
    print(f"D={Dm:6.0f} m  P={Ph*60:6.1f} min  ->  ~{need(Dm, Ph):9.1f} Pa")

fig, ax = plt.subplots(figsize=(8.5, 6.2), dpi=130)
fig.patch.set_facecolor("#0e0f13"); ax.set_facecolor("#0e0f13")
levels = [1, 10, 100, 1e3, 1e4, 1e5, 1e6]
cs = ax.contourf(DD, PP/3600, np.log10(sigma), levels=np.log10(levels),
                 cmap="magma", alpha=0.85, extend="max")
cl = ax.contour(DD, PP/3600, np.log10(sigma), levels=np.log10(levels),
                colors="#e8e2d0", linewidths=0.6)
ax.clabel(cl, fmt=lambda v: f"{10**v:g} Pa", fontsize=7, colors="#e8e2d0")
for r, ls in zip(rhos, [":", "-", "--", "-."]):
    ax.axhline(P0(r)/3600, color="#9ad1ff", lw=1.0, ls=ls,
               label=f"rubble-pile limit, ρ={r} kg/m³ ({P0(r)/3600:.2f} h)")
ax.set_xscale("log"); ax.set_yscale("log")
ax.set_xlabel("diameter (m)", color="#cfc8b6")
ax.set_ylabel("rotation period (h)", color="#cfc8b6")
ax.tick_params(colors="#cfc8b6")
for s in ax.spines.values(): s.set_color("#555")
ax.set_title("The spin barrier, and the glue it takes to break it\n"
             "contours: cohesion needed, ~ρR²(ω²−ω₀²)/5, ρ = 2000 kg/m³ (order of magnitude)",
             color="#e8e2d0", fontsize=10)
ax.legend(loc="lower right", fontsize=7, facecolor="#1a1b20", labelcolor="#cfc8b6", edgecolor="#333")
fig.tight_layout()
fig.savefig("explore/2026-12-16-spin-barrier.png", facecolor=fig.get_facecolor())
