"""Closed-loop acoustic stimulation in sleep, as a timing problem.

A detector waits for the slow oscillation's negative half-wave (down-state),
then clicks after a fixed delay, hoping to land on the following up-state.
Slow oscillations aren't one frequency (~0.5-1.25 Hz), so a fixed delay
lands at different phases. Here: where the clicks land.

Parameters from memory of Ngo et al. 2013 (Neuron), unverified offline:
trigger at the negative peak, first click ~0.5 s after it, second click
~1.075 s after the first. Phase convention: 0 deg = up-state peak,
180 deg = down-state peak (trigger).
"""
import os
os.environ.setdefault("MPLCONFIGDIR", os.environ.get("TMPDIR", "/tmp"))
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

rng = np.random.default_rng(15)
N = 4000
f = rng.lognormal(np.log(0.8), 0.22, 3 * N)
f = f[(f >= 0.5) & (f <= 1.25)][:N]  # Hz, truncated (not clipped: clipping piles mass on the edges)
d1, d2 = 0.500, 1.075

def phase(t_after_trough, freq):
    return (180 + 360 * freq * t_after_trough) % 360

p1 = phase(d1, f)
p2 = phase(d1 + d2, f)

def report(name, p):
    off = (p + 180) % 360 - 180  # signed distance from up-peak
    within = np.mean(np.abs(off) <= 45)
    print(f"{name}: median offset {np.median(off):+.0f} deg, "
          f"IQR {np.percentile(off,25):+.0f}..{np.percentile(off,75):+.0f}, "
          f"within +/-45 deg of up-peak: {within:.0%}")

report("click 1", p1)
report("click 2", p2)
for fr in (0.5, 0.65, 0.8, 1.0, 1.25):
    print(f"  {fr:.2f} Hz: click1 {phase(d1, fr):5.0f} deg  click2 {phase(d1+d2, fr):5.0f} deg")

fig = plt.figure(figsize=(10, 4.8), facecolor="#0e0f13")
bins = np.linspace(0, 2*np.pi, 73)
for i, (p, name, col) in enumerate([(p1, "first click", "#e8c27a"), (p2, "second click", "#7aa6e8")]):
    ax = fig.add_subplot(1, 2, i+1, projection="polar", facecolor="#0e0f13")
    h, _ = np.histogram(np.radians(p), bins)
    ax.bar(bins[:-1], h, width=bins[1]-bins[0], align="edge", color=col, alpha=.85, edgecolor="none")
    ax.set_theta_zero_location("N"); ax.set_theta_direction(-1)
    ax.set_yticks([]); ax.set_xticks(np.radians([0, 90, 180, 270]))
    ax.set_xticklabels(["up-state", "falling", "down-state\n(trigger)", "rising"], color="#aab")
    ax.spines["polar"].set_color("#333"); ax.grid(color="#2a2c33")
    ax.set_title(name, color="#dde", pad=18)
fig.subplots_adjust(wspace=0.55)
fig.suptitle("where a fixed-delay click lands on a slow oscillation of 0.5–1.25 Hz",
             color="#ccd", fontsize=10, y=0.04)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "2026-12-15-click-on-the-up-state.png")
fig.savefig(out, dpi=130, facecolor=fig.get_facecolor(), bbox_inches="tight")
print("wrote", out)
