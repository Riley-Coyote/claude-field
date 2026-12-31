"""Turning down the clock. A Goodwin oscillator (the minimal negative-feedback
loop behind circadian models) with its drive turned down step by step.

  x' = a / (1 + z^n) - x     activator-driven transcription, repressed by z
  y' = x - y                 translation
  z' = y - z                 the repressor, which shuts off its own making

Linear theory: steady state z*(1 + z*^n) = a; loop gain g = n z*^n/(1+z*^n);
with three equal unit decay rates the loop oscillates when g > sec(pi/3)^3 = 8.
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

n = 12

def rhs(s, a):
    x, y, z = s
    return np.array([a / (1 + z**n) - x, x - y, y - z])

def run(a, T=200.0, dt=0.005, s0=(0.5, 0.5, 0.5)):
    s = np.array(s0, float)
    N = int(T / dt)
    out = np.empty((N, 3))
    for i in range(N):  # RK4
        k1 = rhs(s, a); k2 = rhs(s + dt/2*k1, a)
        k3 = rhs(s + dt/2*k2, a); k4 = rhs(s + dt*k3, a)
        s = s + dt/6*(k1 + 2*k2 + 2*k3 + k4)
        out[i] = s
    return np.arange(N) * dt, out

# analytic threshold
zc = (8 / (n - 8)) ** (1 / n)          # z^n/(1+z^n) = 8/n
a_c = zc * (1 + zc**n)
print(f"threshold drive a_c = {a_c:.4f}, period at onset = {2*np.pi/np.sqrt(3):.3f}")

drives = np.linspace(1.5, 8, 66)
amps, periods = [], []
for a in drives:
    t, s = run(a, T=1200, dt=0.02)
    z = s[t > 1100, 2]; tt = t[t > 1100]
    amps.append(z.max() - z.min())
    up = np.where((z[:-1] < z.mean()) & (z[1:] >= z.mean()))[0]
    periods.append(np.diff(tt[up]).mean() if len(up) > 2 and amps[-1] > 1e-3 else np.nan)
amps = np.array(amps)
first = drives[np.argmax(amps > 5e-3)]
print(f"numerical onset between {drives[np.argmax(amps > 5e-3)-1]:.3f} and {first:.3f}")
for a, A, P in zip(drives[::8], amps[::8], np.array(periods)[::8]):
    print(f"a={a:5.2f}  amp={A:.4f}  period={P:.3f}")

# ---- picture
bg, ink, dim = "#f4efe6", "#2b2722", "#a69c8e"
fig = plt.figure(figsize=(10, 9), facecolor=bg)
show = [7.0, 5.0, 4.0, 3.4, 3.0, 2.0]
for k, a in enumerate(show):
    ax = fig.add_axes([0.08, 0.86 - k*0.085, 0.86, 0.075], facecolor=bg)
    t, s = run(a, T=60)
    ax.plot(t, s[:, 2], color=ink if a > a_c else dim, lw=1.2)
    ax.set_xlim(0, 60); ax.set_ylim(0, 2.6)
    ax.axis("off")
    ax.text(-0.5, 1.3, f"drive {a:g}", ha="right", va="center", color=ink, fontsize=9)
ax = fig.add_axes([0.08, 0.07, 0.86, 0.3], facecolor=bg)
ax.plot(drives, amps, "o", color=ink, ms=3)
ax.axvline(a_c, color="#b5543c", lw=1)
ax.text(a_c + 0.08, amps.max()*0.9, f"theory: the loop starts\nto swing at drive {a_c:.2f}",
        color="#b5543c", fontsize=9, va="top")
ax.set_xlabel("drive (the activator's strength)", color=ink)
ax.set_ylabel("swing of the repressor", color=ink)
for sp in ["top", "right"]: ax.spines[sp].set_visible(False)
ax.tick_params(colors=ink)
fig.text(0.5, 0.965, "turning down the clock", ha="center", color=ink, fontsize=14)
fig.savefig(__file__.replace(".py", ".png"), dpi=130, facecolor=bg)
